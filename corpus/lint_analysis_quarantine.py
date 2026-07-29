#!/usr/bin/env python3
"""Analysis quarantine lint for Proxigap/Domain/.

AUDIT NOTE (2026-07-29).  `NormBound`'s original docstring claimed "nothing in
`Domain/` imports `ℂ` except this file".  That was already false when written:
`Crystal` builds `complexSmooth : Smooth ℂ`, and `Moment`/`Weyl` state the
Plancherel/large-deviation material over `AddChar _ ℂ`.  The claim is replaced by
one that is true and mechanically checkable.

THE INVARIANT (see Proxigap/Domain/NormBound.lean's header):

  1. The set of `Proxigap/Domain/` modules whose CODE mentions `ℂ` / `Complex`
     is exactly the ALLOWLIST below.  Adding a fifth analytic module is a lint
     failure until the allowlist is edited deliberately — that is the whole
     point: the quarantine is a decision, not an accident.
  2. `NormBound.lean` additionally declares an `INTERFACE:` line in its module
     docstring naming the theorems downstream modules may use, and no interface
     theorem's *statement* may mention `ℂ`.  Proofs may; statements may not.
     This is the property `PhasePlane` actually depends on, and it is the strong
     form the other three allowlisted modules do NOT satisfy (their statements
     are genuinely about characters valued in `ℂ`).

Run:  python3 corpus/lint_analysis_quarantine.py
Exit: 0 clean, 1 violation.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = ROOT / "Proxigap" / "Domain"
HOST = "NormBound.lean"
# Domain modules permitted to mention ℂ at all.  Edit deliberately.
ALLOWLIST = {"NormBound.lean", "Crystal.lean", "Moment.lean", "Weyl.lean"}
MARKS = ("ℂ", "Complex.", "Complex ")


def strip_comments(text: str) -> str:
    """Remove `/- ... -/` blocks (incl. docstrings) and `--` line comments."""
    out, i, depth = [], 0, 0
    while i < len(text):
        if text.startswith("/-", i):
            depth += 1
            i += 2
        elif text.startswith("-/", i) and depth:
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif text.startswith("--", i):
            j = text.find("\n", i)
            i = len(text) if j < 0 else j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def statement_of(code: str, name: str):
    """The text of `theorem name ... ` up to the proof marker, or None."""
    m = re.search(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?(?:theorem|lemma|def)\s+"
                  + re.escape(name) + r"\b", code, re.M)
    if not m:
        return None
    tail = code[m.start():]
    cut = len(tail)
    for marker in (":= by", ":=\n", ":= ", "\n\ntheorem", "\n\nlemma"):
        k = tail.find(marker)
        if 0 <= k < cut:
            cut = k
    return tail[:cut]


def main() -> int:
    bad = []

    seen = set()
    for path in sorted(DOMAIN.glob("*.lean")):
        code = strip_comments(path.read_text(encoding="utf-8"))
        hits = [(n, line) for n, line in enumerate(code.splitlines(), 1)
                if any(mark in line for mark in MARKS)]
        if not hits:
            continue
        seen.add(path.name)
        if path.name not in ALLOWLIST:
            n, line = hits[0]
            bad.append(f"{path.name}:{n}: mentions ℂ but is not on the allowlist: {line.strip()}")
    stale = ALLOWLIST - seen
    if stale:
        bad.append("allowlist is stale — these no longer mention ℂ and should be removed: "
                   + ", ".join(sorted(stale)))

    host = DOMAIN / HOST
    raw = host.read_text(encoding="utf-8")
    decl = re.search(r"^INTERFACE:\s*(.+)$", raw, re.M)
    if not decl:
        bad.append(f"{HOST}: no `INTERFACE:` line in the module docstring")
    else:
        names = [x.strip().strip("`,") for x in decl.group(1).split() if x.strip().strip("`,")]
        code = strip_comments(raw)
        for name in names:
            stmt = statement_of(code, name)
            if stmt is None:
                bad.append(f"{HOST}: interface theorem `{name}` not found")
            elif any(mark in stmt for mark in MARKS):
                bad.append(f"{HOST}: interface theorem `{name}` mentions ℂ in its STATEMENT")

    if bad:
        print("ANALYSIS QUARANTINE VIOLATED:")
        for b in bad:
            print("  " + b)
        return 1
    print("analysis quarantine clean: ℂ confined to " + ", ".join(sorted(ALLOWLIST))
          + "; every NormBound interface statement is ℂ-free")
    return 0


if __name__ == "__main__":
    sys.exit(main())
