#!/usr/bin/env python3
"""Analysis quarantine lint for Proxigap/Domain/.

AUDIT NOTE (2026-07-29).  `NormBound`'s original docstring claimed "nothing in
`Domain/` imports `ℂ` except this file".  That was already false when written:
`Crystal` builds `complexSmooth : Smooth ℂ`, and `Moment`/`Weyl` state the
Plancherel/large-deviation material over `AddChar _ ℂ`.  The claim is replaced by
one that is true and mechanically checkable.

THE INVARIANT (see Proxigap/Domain/NormBound.lean's header):

  1. The set of modules whose CODE mentions `ℂ` / `Complex` is exactly the
     ALLOWLIST below, per perimeter — `Proxigap/Domain/` and `Proxigap/univ/`.  Adding a fifth analytic module is a lint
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
UNIV = ROOT / "Proxigap" / "univ"
HOST = "NormBound.lean"
# Modules permitted to mention ℂ at all, per perimeter.  Edit deliberately.
#   Domain/: Crystal builds complexSmooth for char-0 arguments; Moment and Weyl
#   state Plancherel / large deviations over AddChar _ ℂ; NormBound is the
#   archimedean norm bound and additionally satisfies the strong INTERFACE form.
#   univ/:   Hamiltonian defines H(M) = Σ ‖p_r(M)‖², which needs a genuine norm,
#   and Vacuum composes it into the char-0 vacuum classification over ℂ.
#   (Perimeter widened to univ/ in task #75, explicitly sanctioned; it was
#   declined during the task-#73 review to avoid silently widening an invariant.)
#   Uncertainty states the Donoho-Stark bound |supp f|*|supp DFT f| >= N on
#   ZMod N: statement combinatorial, proof analytic; ℂ is confined to the
#   proof layer and to the transform itself (task #91).
#   PAdicChar builds the standard additive character of ℚ_[p], χ(x) = exp(2πi{x}),
#   as an `AddChar ℚ_[p] Circle`.  `Circle` is a submonoid of ℂ, so ℂ is in the
#   *statement* and cannot be confined to the proof layer: the character is the
#   content.  Added deliberately (§1.1 of Blanco Cabanillas, TFG UB 2022).
ALLOWLIST = {"NormBound.lean", "Crystal.lean", "Moment.lean", "Weyl.lean",
             "Uncertainty.lean", "PAdicChar.lean"}
#   univ/:   Completeness states the fold's ℓ²-contraction bound ‖T f‖² ≤ 2‖f‖²,
#            which is the metric statement Domain/FoldNetwork.lean's header
#            explicitly defers ("needs ℂ, or at least a square root of 2 …
#            belongs with NormBound/univ.Hamiltonian, not here").  A norm is the
#            content, so ℂ cannot be confined to the proof layer here.  Added
#            deliberately, per this script's own instruction that a new analytic
#            module is a lint failure until the allowlist is edited.
UNIV_ALLOWLIST = {"Hamiltonian.lean", "Vacuum.lean", "Completeness.lean"}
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

    def scan(directory, allowed, label):
        seen = set()
        for path in sorted(directory.glob("*.lean")):
            code = strip_comments(path.read_text(encoding="utf-8"))
            hits = [(n, line) for n, line in enumerate(code.splitlines(), 1)
                    if any(mark in line for mark in MARKS)]
            if not hits:
                continue
            seen.add(path.name)
            if path.name not in allowed:
                n, line = hits[0]
                bad.append(f"{label}/{path.name}:{n}: mentions ℂ but is not on the "
                           f"{label} allowlist: {line.strip()}")
        stale = allowed - seen
        if stale:
            bad.append(f"{label} allowlist is stale — these no longer mention ℂ and "
                       "should be removed: " + ", ".join(sorted(stale)))

    scan(DOMAIN, ALLOWLIST, "Domain")
    if UNIV.is_dir():
        scan(UNIV, UNIV_ALLOWLIST, "univ")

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
    print("analysis quarantine clean: ℂ confined to Domain/{"
          + ", ".join(sorted(ALLOWLIST)) + "} and univ/{"
          + ", ".join(sorted(UNIV_ALLOWLIST))
          + "}; every NormBound interface statement is ℂ-free")
    return 0


if __name__ == "__main__":
    sys.exit(main())
