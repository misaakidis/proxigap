#!/usr/bin/env python3
"""batch.py — traversal helpers.

    python3 corpus/batch.py next [N]         the next N commits older than the cursor
    python3 corpus/batch.py read <sha>       THE SOURCE: the note text the commit
                                             added or changed, in full (Gate 0)
    python3 corpus/batch.py body <sha>       the commit message -- a POINTER, never
                                             a source; use it to decide where to read
    python3 corpus/batch.py anchor <sha> <file> <text>
                                             verify an anchor resolves in that blob
                                             and print the verbatim line to paste
    python3 corpus/batch.py advance <sha>    reset the backfill cursor to <sha>
    python3 corpus/batch.py where            cursor, mode, remaining

Gate 0, from PLAN.md Part III: *the commit is a pointer, never a source.* The
first 19 batches had no tool that showed a note, only `body`, which showed the
commit message -- so mining the message was the path of least resistance and 148
PROVED/THM nodes took it. `read` exists to make the note the cheap option and
`anchor` to make pinning it cheap.
"""
import json
import os
import subprocess
import sys

import corpuslib as C

STATE = os.path.join(C.ROOT, "corpus", "STATE.json")


def git(*a):
    return subprocess.run(["git", *a], cwd=C.ROOT, capture_output=True,
                          check=True).stdout.decode("utf-8", "replace")


def state():
    with open(STATE, encoding="utf-8") as fh:
        return json.load(fh)


def put(st):
    import build
    st["counts"] = build.stats(C.load())
    with open(STATE, "w", encoding="utf-8") as fh:
        json.dump(st, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def older(cursor, n):
    """The n commits immediately older than `cursor`, newest first."""
    shas = git("rev-list", f"{cursor}", "--max-count", str(n + 1)
               ).split()
    return shas[1:]


def cmd_next(n=25):
    st = state()
    out = []
    for sha in older(st["backfill"]["cursor"], n):
        subj = git("log", "-1", "--format=%s", sha).strip()
        date = git("log", "-1", "--format=%cs", sha).strip()
        files = [l for l in git("show", "--stat", "--format=", "--name-only",
                                sha).split("\n") if l.strip()]
        out.append({"sha": sha[:7], "date": date, "subject": subj,
                    "notes": [f for f in files if _is_note(f)],
                    "files": files, "n_files": len(files)})
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if out:
        print(f"\n# advance to the OLDEST of these when done: "
              f"python3 corpus/batch.py advance {out[-1]['sha']}")



NOTE_EXT = (".md", ".txt", ".tex")
SKIP_DIRS = ("corpus/", "figures/", "tex/build", ".github/")


def _is_note(path):
    """A prose source -- the thing Gate 0 says to read.  Experiment scripts and
    Lean modules are cited in an `evidence` record with their context, never
    mined for claims, so they are not notes."""
    if path.startswith(SKIP_DIRS):
        return False
    return path.endswith(NOTE_EXT)


def cmd_read(sha, maxbytes=400_000):
    """Print, in full, the note text this commit ADDED or CHANGED.

    Not the commit message. For a new file the whole blob; for a modified one the
    added lines with their surrounding hunk, so a correction is read with the
    sentence it corrects. Nothing here is truncated below `maxbytes` -- a note is
    the evidence and a summary of the evidence is what Gate 0 forbids.
    """
    subj = git("log", "-1", "--format=%h %cs  %s", sha).strip()
    print(f"# POINTER (not a source): {subj}\n")
    files = [l for l in git("show", "--stat", "--format=", "--name-only",
                            sha).split("\n") if l.strip()]
    notes = [f for f in files if _is_note(f)]
    other = [f for f in files if not _is_note(f)]
    if other:
        print(f"# non-note files in this commit ({len(other)}) — cite in an "
              f"`evidence` record, never mine for claims:")
        for f in other:
            print(f"#   {f}")
        print()
    if not notes:
        print("# NO NOTE FILES. Either this is an experiment/WIP commit (skim "
              "and move on) or the prose landed in a different commit — do NOT "
              "bank the commit message instead.")
        return
    budget = maxbytes
    for f in notes:
        print("=" * 78)
        print(f"=== {f}   @ {sha}")
        print("=" * 78)
        try:
            body = git("show", f"{sha}:{f}")
            parent = git("rev-list", "-1", f"{sha}^", "--") if False else None
        except Exception:
            print("  (deleted in this commit)")
            continue
        # is it new here?
        prev = subprocess.run(["git", "cat-file", "-e", f"{sha}^:{f}"],
                              cwd=C.ROOT, capture_output=True)
        if prev.returncode != 0:
            chunk = body
            print(f"--- NEW FILE, {len(chunk)} chars, in full ---\n")
        else:
            chunk = git("diff", "-U12", f"{sha}^", sha, "--", f)
            print(f"--- MODIFIED, unified diff with 12 lines of context ---\n")
        if len(chunk) > budget:
            print(f"!! this file is {len(chunk)} chars and the remaining budget "
                  f"is {budget}. Read it directly instead of truncating it:\n"
                  f"     git show {sha}:{f}\n"
                  f"   and note WHICH SECTION you read in the batch log.")
            continue
        budget -= len(chunk)
        print(chunk)


def cmd_anchor(sha, path, text):
    """Verify a candidate anchor resolves in a blob, and print the verbatim line.

    241 provenance tuples carry no anchor, so linter invariant 1 -- the one that
    makes provenance unrottable -- cannot run on them. The reason was cost: an
    anchor must be verbatim, and getting it verbatim by hand from a 30k-char note
    is fiddly. This does it.
    """
    try:
        body = git("show", f"{sha}:{path}")
    except Exception as e:
        print(f"NO SUCH BLOB: {sha}:{path}")
        return 2
    hits = [l for l in body.split("\n") if text in l]
    if not hits:
        loose = [l for l in body.split("\n")
                 if all(w in l for w in text.split()[:4])]
        print(f"NOT FOUND verbatim in {sha}:{path}")
        if loose:
            print("nearest lines containing the first words:")
            for l in loose[:5]:
                print(f"   {l.strip()}")
        return 1
    print(f"OK — {len(hits)} line(s) in {sha}:{path} contain it.")
    print("\nanchor (paste verbatim, shortest unique line):")
    for l in sorted(hits, key=len)[:3]:
        print(f"   {json.dumps(l.strip(), ensure_ascii=False)}")
    return 0


def cmd_body(sha):
    print("# GATE 0: a commit message is evidence that something was ASSERTED.")
    print("# It is not the content. Use it to find the note, then `read`.\n")
    print(git("log", "-1", "--format=%h %cs%n%B", sha))
    print("--- files ---")
    print(git("show", "--stat", "--format=", "--name-only", sha))


def cmd_advance(sha):
    st = state()
    bf = st["backfill"]
    total = bf["commits_total"]
    before = bf["commits_processed"]
    # A gap backfill stops at `target`, not at genesis, so "remaining" is the
    # distance from the new cursor DOWN TO the target -- not the whole ancestry.
    target = bf.get("target")
    if target and target != "d083cd1":
        left = int(git("rev-list", "--count", f"{target}..{sha}").strip()) - 1
    else:
        left = int(git("rev-list", "--count", sha).strip()) - 1
    left = max(left, 0)
    bf["cursor"] = sha[:7]
    bf["commits_processed"] = total - left
    bf["commits_remaining"] = left
    moved = (total - left) - before
    st["batch"] = st.get("batch", 0) + 1
    if left == 0:
        bf["completed"] = True
        print("  GAP CLOSED. Set mode to `incremental` and the watermark to the "
              "head this backfill started from.")
    put(st)
    if moved < 5:
        print(f"  !! WARNING: this advance moved only {moved} commit(s). "
              f"`advance` takes the batch's OLDEST sha (the LAST row of "
              f"`next`), not its newest.")
    print(f"cursor -> {sha[:7]}; processed {total - left}/{total}; "
          f"{left} remaining; batch {st['batch']}")


def cmd_where():
    st = state()
    print(json.dumps({k: st[k] for k in
                      ("mode", "backfill", "incremental", "phase", "batch",
                       "counts")}, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        cmd_where()
    elif a[0] == "next":
        cmd_next(int(a[1]) if len(a) > 1 else 25)
    elif a[0] == "body":
        cmd_body(a[1])
    elif a[0] == "read":
        cmd_read(a[1])
    elif a[0] == "anchor":
        sys.exit(cmd_anchor(a[1], a[2], " ".join(a[3:])))
    elif a[0] == "advance":
        cmd_advance(a[1])
    else:
        cmd_where()
