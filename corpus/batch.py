#!/usr/bin/env python3
"""batch.py — traversal helpers.

    python3 corpus/batch.py next [N]      the next N commits older than the cursor
    python3 corpus/batch.py body <sha>    one commit's full message + files
    python3 corpus/batch.py advance <sha> reset the backfill cursor to <sha>
    python3 corpus/batch.py where         cursor, mode, remaining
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
                    "files": files[:6], "n_files": len(files)})
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if out:
        print(f"\n# advance to the OLDEST of these when done: "
              f"python3 corpus/batch.py advance {out[-1]['sha']}")


def cmd_body(sha):
    print(git("log", "-1", "--format=%h %cs%n%B", sha))
    print("--- files ---")
    print(git("show", "--stat", "--format=", "--name-only", sha))


def cmd_advance(sha):
    st = state()
    total = st["backfill"]["commits_total"]
    before = st["backfill"]["commits_processed"]
    left = int(git("rev-list", "--count", sha).strip()) - 1
    st["backfill"]["cursor"] = sha[:7]
    st["backfill"]["commits_processed"] = total - left
    st["backfill"]["commits_remaining"] = left
    moved = (total - left) - before
    st["batch"] = st.get("batch", 0) + 1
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
    elif a[0] == "advance":
        cmd_advance(a[1])
    else:
        cmd_where()
