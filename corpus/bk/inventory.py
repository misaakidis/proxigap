#!/usr/bin/env python3
"""Generate views/INVENTORY.md from inventory.psv — the file-level catalogue.

The ledger (ledger.json) is claim-level and curated. This is the complementary
exhaustive layer: one row per file in notes/ and the repo root, so nothing is
invisible even before it has been promoted to a claim.

    python3 corpus/inventory.py
"""

import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "corpus", "inventory.psv")
OUT = os.path.join(ROOT, "corpus", "views", "INVENTORY.md")

FIELDS = ["file", "date", "claim", "status", "objects", "cluster",
          "supersession", "code"]

# Raw statuses are normalised into the ledger's vocabulary. Compound tags
# ("THM+MEASURED") resolve to their weakest component: a claim that is partly
# measured is measured.
NORM = {
    "THM": "THM", "THEOREM": "THM", "PROVED": "THM", "THM(judged)": "THM",
    "THM+VERIFIED": "THM", "VERIFIEDatsource": "THM",
    "THM+MEASURED": "MEASURED", "DERIV+MEASURED": "MEASURED",
    "MEASURED": "MEASURED", "MEASURED+CORRECTION": "MEASURED",
    "GROUNDED": "MEASURED",
    "EMP": "EMP",
    "DERIV": "DERIV", "DERIV(negative)": "DERIV", "OBSTRUCTION": "DERIV",
    "OPEN": "OPEN",
    "REFUTED": "REFUTED", "SUPERSEDED": "SUPERSEDED",
    "NARRATIVE": "NARRATIVE", "INDEX": "INDEX", "LIT": "LIT",
    "ARTIFACT": "ARTIFACT", "SPECULATIVE": "SPECULATIVE",
    "ANALOGY": "SPECULATIVE", "NO-BRIDGE": "SPECULATIVE",
}

# Raw cluster labels from four independent scanners, unified onto the tracks the
# paper actually uses. Order matters: first matching substring wins.
TRACK = [
    ("conj:sa", "Conj:SA — the live frontier"),
    ("c1-", "Conj:SA — the live frontier"),
    ("c1_", "Conj:SA — the live frontier"),
    ("self-averaging", "Conj:SA — the live frontier"),
    ("target-e", "Target-E — R_3 / excess"),
    ("targete", "Target-E — R_3 / excess"),
    ("fold", "fold / tower descent"),
    ("gas", "fold / tower descent"),
    ("monodromy", "monodromy — the (V) programme"),
    ("layer1", "monodromy — the (V) programme"),
    ("layer2", "monodromy — the (V) programme"),
    ("vinogradov", "monodromy — the (V) programme"),
    ("mca", "MCA ladder — early scaffolding"),
    ("list", "list size / Lambda_max"),
    ("lambda", "list size / Lambda_max"),
    ("crystal", "information crystals — narrative"),
    ("info-crystal", "information crystals — narrative"),
    ("narrative", "information crystals — narrative"),
    ("machine", "post-SA — machines & crystalware"),
    ("holograph", "post-SA — machines & crystalware"),
    ("physics", "physics analogies (fenced)"),
    ("entropy", "the IT lens"),
    ("it-lens", "the IT lens"),
    ("condenser", "the IT lens"),
    ("lit", "literature sweeps"),
    ("deployment", "deployment & field design"),
    ("field", "deployment & field design"),
    ("stark", "deployment & field design"),
    ("fri", "deployment & field design"),
    ("circle", "deployment & field design"),
    ("judge", "adversarial review"),
    ("audit", "adversarial review"),
    ("g-ledger", "Conj:SA — the live frontier"),
    ("h_max", "Conj:SA — the live frontier"),
    ("r3", "Target-E — R_3 / excess"),
    ("r_k", "Target-E — R_3 / excess"),
    ("excess", "Target-E — R_3 / excess"),
    ("energy", "Target-E — R_3 / excess"),
    ("conic", "Target-E — R_3 / excess"),
    ("lean", "Lean formalization"),
    ("capacity", "list size / Lambda_max"),
    ("compressor", "the IT lens"),
    ("hash", "the IT lens"),
    ("descent", "fold / tower descent"),
    ("rung", "fold / tower descent"),
    ("jo", "concurrent work"),
    ("certify", "deployment & field design"),
    ("meta", "indexes & handoffs"),
    ("handoff", "indexes & handoffs"),
    ("synthesis", "indexes & handoffs"),
    ("paper", "indexes & handoffs"),
]


def md(text):
    """Escape a markdown table cell; claims contain literal `|` (divisibility)."""
    return str(text).replace("|", "\\|").replace("\n", " ")


def norm_status(raw):
    """Normalise a scanner's free-form status onto the ledger vocabulary.

    Compound tags resolve to their WEAKEST component — a result that is partly
    measured is measured, and one with a refuted component is refuted. That
    direction is deliberate: the failure mode this whole system exists to catch
    is a mixed-status result being carried downstream at its strongest reading.
    """
    key = raw.replace(" ", "")
    if key in NORM:
        return NORM[key]
    upper = raw.upper()
    # weakest-first, so REFUTED wins over a co-occurring THM
    for needle, val in (("REFUT", "REFUTED"), ("RETRACT", "REFUTED"),
                        ("WITHDRAW", "REFUTED"), ("SUPERSED", "SUPERSEDED"),
                        ("CORRECTION", "MEASURED"), ("OPEN", "OPEN"),
                        ("EMP", "EMP"), ("MEASURED", "MEASURED"),
                        ("EXACT", "THM"), ("DERIV", "DERIV"),
                        ("NOTFOUND", "LIT"), ("NOT FOUND", "LIT"),
                        ("LIT", "LIT"), ("NARRATIVE", "NARRATIVE"),
                        ("INDEX", "INDEX"), ("SPECULATIVE", "SPECULATIVE"),
                        ("CLOSED", "THM"), ("VERIFIED", "THM"),
                        ("THM", "THM"), ("ARTIFACT", "ARTIFACT")):
        if needle in upper:
            return val
    return "OTHER"


def track_of(cluster):
    c = (cluster or "").lower()
    for key, name in TRACK:
        if key in c:
            return name
    return "unsorted"


def split_row(line):
    r"""Split a PSV row on unescaped pipes.

    `|` is legitimate mathematical notation in this corpus (`n | p-1`, `|Surv|`,
    `|W+|`) and several authors already wrote it escaped as `\|`. The old reader
    split on EVERY pipe and then padded or TRUNCATED to eight fields, so those
    rows had their status and objects read out of the wrong columns with no
    error — silent corruption of correctly-written data. The convention is `\|`
    for a literal pipe in any field; readers unescape, and a row that does not
    yield exactly eight fields is now a hard error rather than a silent reshape.
    """
    parts = re.split(r"(?<!\\)\|", line.rstrip("\n"))
    return [p.replace("\\|", "|") for p in parts]


def load():
    rows = []
    with open(SRC) as fh:
        next(fh)
        for lineno, line in enumerate(fh, start=2):
            if not line.strip():
                continue
            parts = split_row(line)
            if len(parts) != len(FIELDS):
                raise SystemExit(
                    f"{SRC}:{lineno}: {len(parts)} fields, expected "
                    f"{len(FIELDS)} — a literal '|' in free text must be "
                    f"written '\\|'. Row starts: {parts[0][:60]!r}")
            r = dict(zip(FIELDS, parts))
            r["status_raw"] = r["status"].strip()
            r["status"] = norm_status(r["status_raw"])
            r["track"] = track_of(r["cluster"])
            rows.append(r)
    return rows


def main():
    rows = load()
    by_track = defaultdict(list)
    for r in rows:
        by_track[r["track"]].append(r)

    status_ct = defaultdict(int)
    for r in rows:
        status_ct[r["status"]] += 1

    out = ["# INVENTORY — every file, catalogued", "",
           "*Generated by `corpus/inventory.py` from `corpus/inventory.psv`. Do not edit.*",
           "",
           f"{len(rows)} files across `notes/` and the repository root. This is the "
           "exhaustive layer; `ledger.json` is the curated claim-level one. A file "
           "appears here whether or not any of its claims has been promoted to the "
           "ledger, so nothing is invisible.", "",
           "## Status distribution", "",
           "| status | files |", "|---|---|"]
    for st, ct in sorted(status_ct.items(), key=lambda kv: -kv[1]):
        out.append(f"| `{st}` | {ct} |")

    dead = status_ct["REFUTED"] + status_ct["SUPERSEDED"]
    out += ["",
            f"**{dead} files ({100*dead//len(rows)}%) carry a claim that was later "
            "corrected.** They are listed below under *Closed — tried, and settled*, "
            "and marked in place in the per-track catalogue. They stay on the map: a "
            "closed route is a result, and the record of it is what stops the next "
            "person rediscovering it. Read them; never cite them forward.", "",
            "## Tracks", "", "| track | files |", "|---|---|"]
    for tr in sorted(by_track, key=lambda t: -len(by_track[t])):
        out.append(f"| {tr} | {len(by_track[tr])} |")
    out.append("")

    out += ["```mermaid", "mindmap", "  root((corpus))"]
    for tr in sorted(by_track, key=lambda t: -len(by_track[t])):
        sub = defaultdict(int)
        for r in by_track[tr]:
            sub[r["status"]] += 1
        out.append(f"    {tr.replace('—', '-')}")
        for st, ct in sorted(sub.items(), key=lambda kv: -kv[1])[:5]:
            out.append(f"      {st} {ct}")
    out += ["```", ""]

    out += ["---", "", "## Closed — tried, and settled", "",
            "These carried a claim later found wrong or replaced. **They stay on the "
            "map deliberately.** A refuted route is a result: it is the record that "
            "stops the next person spending a week rediscovering it. The rule is "
            "*visible everywhere, citable nowhere* — read them, never cite them "
            "forward as support.", "",
            "| file | the claim as it stood | what happened |", "|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["file"]):
        if r["status"] not in ("REFUTED", "SUPERSEDED"):
            continue
        tag = "✗ REFUTED" if r["status"] == "REFUTED" else "↦ SUPERSEDED"
        fate = r["supersession"] if r["supersession"] not in ("-", "") else "—"
        out.append(f'| `{r["file"]}` | {md(r["claim"])} | {tag} — {md(fate)} |')
    out.append("")

    out += ["---", "", "## Full catalogue by track", "",
            "Closed rows are marked in place rather than removed, so the dead ends "
            "sit next to the live work they were an attempt at.", ""]
    for tr in sorted(by_track, key=lambda t: -len(by_track[t])):
        n_closed = sum(1 for r in by_track[tr]
                       if r["status"] in ("REFUTED", "SUPERSEDED"))
        out += [f"### {tr}", "",
                f"{len(by_track[tr])} files, {n_closed} closed.", "",
                "| file | claim | status | objects | code |", "|---|---|---|---|---|"]
        for r in sorted(by_track[tr], key=lambda r: r["file"]):
            code = r["code"] if r["code"] not in ("-", "") else "—"
            if r["status"] == "REFUTED":
                st = "✗ REFUTED — do not retry"
            elif r["status"] == "SUPERSEDED":
                st = "↦ SUPERSEDED"
            else:
                st = r["status"]
            out.append(f'| `{r["file"]}` | {md(r["claim"])} | {st} | '
                       f'{md(r["objects"])} | {code} |')
        out.append("")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        fh.write("\n".join(out))
    print(f"wrote {os.path.relpath(OUT, ROOT)} — {len(rows)} files, "
          f"{len(by_track)} tracks, {dead} corrected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
