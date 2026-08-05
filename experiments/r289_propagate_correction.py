#!/usr/bin/env python3
"""R289 -- propagate R288's correction: sweep, repair, and one method rule."""

import json
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<52} got={str(got):<19} want={str(want):<19} "
          f"CONSISTENT={got == want}")


def blob(cid):
    c = L[cid]
    return " ".join(str(c.get(k, "")) for k in
                    ("statement", "fence", "note", "payoff"))


# ---------------------------------------------------------------------------
rule("A  THE SWEEP -- every row carrying the conflated quantity")

pat = re.compile(r"38,?658|38,?40[0-9]|16,?30[0-9]|22,?351|15,?238|"
                 r"C\(2\^20, ?4096\)")
hits = sorted(cid for cid in L if pat.search(blob(cid)))
print(f"  rows matching the conflated figures: {len(hits)}")
for cid in hits:
    print(f"    {cid[:72]}")
row("the sweep finds five rows (four legacy + R289's own)", len(hits), 5)
print("  NOTE: the fifth is R289's OWN method row, which quotes the figure")
print("  to explain the error.  A row that names a withdrawn number AS")
print("  withdrawn is the cure, not the disease -- as is R288's.")
print()
print("  DISPOSITION, one line each:")
disp = [
    ("THE.ANNEALED.OVERCOUNT", "R284", "CORRECTED IN PLACE + scope collapse"),
    ("THE.DISTINCT.VALUE.COUNT", "R287", "CORRECTED IN PLACE (inherited error)"),
    ("THE.LARGE.SIEVE.BRIDGE", "R283", "NOTED, NOT corrected -- harmless here"),
    ("THE.SUPPRESSION.LEDGER", "R288", "the correcting row; quotes to withdraw"),
    ("A.TARGET.QUANTITY", "R289", "the method row; quotes to explain"),
]
for key, rnd, what in disp:
    cid = next(c for c in hits if c.startswith(key))
    banner = ("CORRECTED IN PLACE" in L[cid].get("fence", "")
              or "NOTED IN PLACE" in L[cid].get("fence", ""))
    need = rnd not in ("R288", "R289")
    print(f"    {rnd}: {what}")
    row(f"      {rnd} carries a banner", banner, need)

# ---------------------------------------------------------------------------
rule("B  THE REPAIRS VERIFIED -- each row now readable standalone")

for cid in hits:
    if cid.startswith("THE.SUPPRESSION") or cid.startswith("A.TARGET"):
        continue
    f = L[cid]["fence"]
    row(f"{cid[:34]}: banner is FIRST in the fence",
        f.lstrip().startswith("***"), True)
    row(f"  ... states the correct family size 1,109,482",
        "1,109,482" in f, True)
    row(f"  ... names the t/q conflation explicitly",
        "SUBSET SIZE" in f, True)

# ---------------------------------------------------------------------------
rule("C  THE R283 HARMLESSNESS CLAIM, VERIFIED RATHER THAN ASSERTED")

n, t, q, lgp = 2 ** 20, 520192, 4096, 256


def lg2binom(n_, k_):
    return (math.lgamma(n_ + 1) - math.lgamma(k_ + 1)
            - math.lgamma(n_ - k_ + 1)) / math.log(2)


lgM = lg2binom(n, t) + lg2binom(n - t, t)
lgM_wrong = lg2binom(n, q)
row("wrong family size log2 C(n,q)", round(lgM_wrong, 1), 38658.4)
row("correct family size log2 C(n,t)C(n-t,t)", round(lgM), 1109482)
row("margin over Q^2 = 2^512, AS WRITTEN", round(lgM_wrong - 512), 38146)
row("margin over Q^2, CORRECTED", round(lgM - 512), 1108970)
row("the corrected margin is LARGER (verdict unchanged)",
    lgM - 512 > lgM_wrong - 512, True)
row("  by a factor of about", round((lgM - 512) / (lgM_wrong - 512)), 29)
print("  R283's ARGUMENT IS 'M SO EXCEEDS Q^2 THAT THE BOUND RETURNS M'.")
print("  The correction moves M UP by 1,070,824 bits, so the margin grows")
print("  ~29-fold and the verdict is unchanged in kind and in direction.")
print("  The thin-subfamily rescue is likewise further from the threshold,")
print("  not nearer it.  HARMLESS AND STRENGTHENING -- CONFIRMED, and the")
print("  row now says so in its own fence rather than leaving a reader to")
print("  wonder why one row was corrected and another was not.")

# ---------------------------------------------------------------------------
rule("D  THE SCOPE COLLAPSE, AND WHAT R288 ALREADY BANKS")

R288 = ("THE.SUPPRESSION.LEDGER.TOTALS.ZERO.AT.THE.PRIZE.AND.THE.TWO."
        "TARGETS.DIFFER.BY.THE.DISCARDED.BAND")
row("R288's row already banks the positive residue",
    "toy-scale or prime-selecting" in blob(R288).lower()
    or "either toy-scale or prime-SELECTING" in blob(R288), True)
row("R288's row already banks the two correlated pairs",
    "principal-ideal instance" in blob(R288)
    and "both bound V" in blob(R288).replace("BOTH bound V", "both bound V"),
    True)
print("  SO (c) AND (d) ARE NOT DUPLICATED INTO NEW ROWS.  R288's statement")
print("  already carries the positive residue -- every banked structural")
print("  fact is toy-scale or prime-SELECTING and none is a prize-scale")
print("  count REDUCTION -- and the two correlated pairs of the")
print("  double-counting audit.  Minting second rows for them would be the")
print("  restatement-family error the corpus catalogues.  WHAT R289 ADDS is")
print("  to put the SCOPE COLLAPSE where it belongs: inside R284's own")
print("  fence, since it is R284's scope that collapsed.")
r284f = L["THE.ANNEALED.OVERCOUNT.IS.THE.PAIR.TO.VALUE.MULTIPLICITY.AND.THE."
          "MISSING.OBSTRUCTION.IS.A.BOUND.ON.V"]["fence"]
row("R284's fence now carries 'ITS SCOPE IS ONE CELL WIDE'",
    "ITS SCOPE IS ONE CELL WIDE" in r284f, True)
row("  and the 580,451-bit figure", "580,451" in r284f, True)

# ---------------------------------------------------------------------------
rule("E  THE METHOD RULE -- prior art checked before minting")

_R249 = "THE.GATE.RESWEEP.CONFIRMS.R224.EXACTLY.AND.FINDS.TWO.BOOKKEEPING.FAILURES.A.LOST.DECLARATION.AND.A.FROZEN.TALLY"
row("R249 banks GATE COUNTS ARE DERIVED, NEVER CARRIED",
    "GATE COUNTS ARE DERIVED, NEVER CARRIED" in blob(_R249), True)
print("  THE CLOSEST RELATIVE, AND IT IS A SIBLING RATHER THAN A PARENT.")
print("  R249's rule protects a number that DRIFTS: a gate count changes as")
print("  the ledger grows, so a carried value goes STALE.  Its remedy is to")
print("  re-run the sweep.")
print("  THE FAILURE HERE IS DIFFERENT IN KIND: log2 M never drifts -- it")
print("  was WRONG AT BIRTH, and three rounds inherited it because each")
print("  took it from the previous round rather than from the source that")
print("  DEFINES it (R247's prize cell).  Staleness and misdefinition are")
print("  different faults with the same remedy shape.")
print()
print("  MINTED, AS A SIBLING: A QUANTITY USED AS A TARGET OR BASELINE MUST")
print("  BE RE-DERIVED FROM ITS DEFINING ROW AT EVERY INHERITANCE, NOT")
print("  CARRIED FROM THE ROUND THAT LAST USED IT.  Together with R249:")
print("  NO NUMBER CROSSES A ROUND BOUNDARY WITHOUT BEING RE-DERIVED --")
print("  whether it drifts (R249) or was wrong at birth (this row).")
print()
print("  THE INSTANCE THAT FORCED IT: R284 -> R287 -> the R288 brief")
print("  inherited one binomial THREE TIMES WITH NO RE-DERIVATION, and the")
print("  error survived a builder round, an adjudication round and a")
print("  coordinator brief.  It was caught only when a round was asked to")
print("  reconcile the quantity against a SECOND target -- i.e. when it was")
print("  finally forced back to its definition.")
print()
print("  COUNTING LAW AT FULL STRENGTH: a sweep, three repairs and a method")
print("  rule supply no constraint, bound or computation on harith.")
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
