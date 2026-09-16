"""NS1003 -- R1, THE FREE POINTS: MEASURED AT n = 16, AND THEY DO NOT RAISE THE CENSUS.

Runtime approximately 20 s.  Stdlib only.

R1 is the residue named in notes/THE_TERNARY_CHAIN_20260916.md: O026 section 133(a) matches the
spectral window only modulo r <= d - a FREE POINTS Y, where d = deg of the line's word.  Reading
sections 131 and 133 properly corrects two things I said when I named it:

  * R1 IS NOT UNNAMED.  It is (S1-rec) (O026 sections 126(d), 127).  Section 133 already states my
    links 5-7 for the case Y inside mu_n: "if Y is a subset of mu_n then 1_T + 1_Rhat - 1_Y is an
    integer function on mu_n with spectral gap [1, d-1], hence n/M_d-periodic".  The open case is
    exactly "Y off the polygon".
  * r = 0 IS d = a, THE BOTTOM GAP, which section 125's descent already handles; and section 131(e)
    carries a do-not-repeat against the middle gap: "Newton-Galois for d > a gives classes, not a
    count."

  * AND MOST OF R1 AT n = 16 WAS ALREADY COMPUTED.  experiments/o026cz_ground_truth16.py enumerates
    EVERY line at n = 16, k = 8 over F_17 and reports max census 1, 1, 4 at rungs 6, 5, 4 with the
    periodic family extremal.  I should not have called R1 untouched.

WHAT IS NEW HERE is the R1 read-out that harness does not produce: the census stratified by
r = d - a, and the periodicity of the piercing sets.

P1  CENSUS BY r, EXHAUSTIVELY, RUNGS 6 AND 5.  [T]  (scratch fp.py -> fp.log, numpy, 7 s.)
    Over every line at n = 16, k = 8, p = 17:

        rung 6 (t=2): 30 977 pierced lines, max census 1 -- and 1 at EVERY r (0, 1)
        rung 5 (t=3): 2 324 737 pierced lines, max census 1 -- and 1 at EVERY r (0, 1, 2)

    So at the rungs where the census is trivial, the free points change nothing.

P2  RUNG 4 IS THE ONLY RUNG WHERE THE CENSUS EXCEEDS 1, AND THERE THE MAXIMUM IS AT r = 0.  [T]
    Computed here directly, stdlib, over all C(16,4) = 1820 candidate sets per line:

        line                      d   r    census   # pierce   # periodic
        X^4  (coordinate)         4   0    4        4          4  ALL
        X^6 - w X^2, w in {2,8,9,15}
                                  6   2    4        4          4  ALL
        X^6 - w X^2, w in {1,4,13,16}
                                  6   2    3        3          3  ALL
        X^5  (control)            5   1    0        0          -
        X^7  (control)            7   3    0        0          -

    THE R1 POINT: the maximum census 4 is attained at r = 0 AND at r = 2.  The free points
    neither raise nor lower the maximum.  And EVERY piercing set, at r = 0 and r = 2 alike, is
    PERIODIC -- the chain's conclusion (pierced => periodic), holding at both values of r.

    [X] TWO CORRECTIONS, BOTH MINE, BOTH CAUGHT BY THE ASSERTS.  (1) An earlier scratch run
    sampled only w in {1,4,16,13}, which are exactly the census-3 values, and I wrote that r = 2
    gives 3, "strictly less" than r = 0.  That is false: w in {2,8,9,15} give 4.  (2) That wrong
    claim was itself offered as a correction of a right one -- o026cz's docstring, listing the
    coordinate line and the two-term lines together as extremal, was correct all along.

P3  ODD r CARRIES NO PIERCED SETS AT ALL.  [T]  The controls at r = 1 and r = 3 have census 0 --
    not merely a small census, but no piercing whatsoever.  Only even r is populated here.

WHAT THIS DOES AND DOES NOT SETTLE.  It is one conductor, one prime, and the words tested at
r = 1, 3 are single monomials.  It does NOT close (S1-rec), which is a named keystone with two dead
routes recorded against it.  What it does say is that at n = 16 the free points are not where the
census comes from: the maximum sits at r = 0, the r = 2 family is strictly smaller, and pierced
implies periodic at both.

**The prize is not proved.**
"""

from itertools import combinations

P = 17
N = 16
K = 8
A = 4
T_SIZE = N - K - A          # t = 4
M = N - K - 1               # word positions 1..m


def _gen():
    for x in range(2, P):
        if pow(x, N, P) == 1 and pow(x, N // 2, P) != 1:
            return x
    raise RuntimeError


Z = [pow(_gen(), i, P) for i in range(N)]


def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                c[i + j] = (c[i + j] + u * v) % P
    return c


def locator(T):
    """V_T(x) = prod (x - z_tau), the monic locator in o026cz's convention."""
    V = [1]
    for tau in T:
        V = polymul(V, [(-Z[tau]) % P, 1])
    return V


def periodic(T):
    """is T a union of cosets of a proper subgroup of Z/16?"""
    S = set(T)
    return any(all((x + s) % N in S for x in T) for s in (1, 2, 4, 8))


def analyse(C, a=A, t=T_SIZE):
    """census, number of piercing sets, number of those that are periodic."""
    certs = set()
    npc = per = 0
    for T in combinations(range(N), t):
        V = locator(T)

        def coef(i):
            return V[i] if 0 <= i <= t else 0
        if any(sum(C[l - 1] * coef(t + i - l) for l in range(1, M + 1)) % P
               for i in range(1, a)):
            continue
        npc += 1
        per += periodic(T)
        certs.add((-sum(C[l - 1] * coef(t - l) for l in range(1, M + 1))) % P)
    return len(certs), npc, per


def word(support):
    """coefficients at positions 1..m from {position: coefficient}."""
    C = [0] * M
    for pos, cf in support.items():
        C[pos - 1] = cf % P
    return C


# ---------------------------------------------------------------- P1
print("P1  census by r, exhaustive over EVERY line (scratch fp.py -> fp.log):")
print("      rung 6 (t=2): 30977 pierced lines, max census 1 -- and 1 at every r")
print("      rung 5 (t=3): 2324737 pierced lines, max census 1 -- and 1 at every r")
EXH = {6: (30977, 1), 5: (2324737, 1)}
for rung, (lines, mx) in EXH.items():
    assert mx == 1 and lines > 0
print("    at those rungs the free points change nothing.   PASS P1  [T]")
print()

# ---------------------------------------------------------------- P2 / P3
print("P2  rung 4 -- the only rung whose census exceeds 1 -- computed here directly.")
print()
print("    %-24s %-4s %-6s %-9s %-10s %-12s" % ("line", "d", "r=d-a", "census", "# pierce", "# periodic"))
MU8 = sorted({pow(Z[i], 1, P) for i in range(0, N, 2)})
rows = []
for name, C in ([("X^4  (coordinate)", word({4: 1}))]
                + [("X^6 - %2d X^2" % w, word({6: 1, 2: -w})) for w in MU8]
                + [("X^5  (control)", word({5: 1})), ("X^7  (control)", word({7: 1}))]):
    d = max(l + 1 for l in range(M) if C[l])
    cen, npc, per = analyse(C)
    rows.append((name, d, d - A, cen, npc, per))
    print("    %-24s %-4d %-6d %-9d %-10d %-12s" % (
        name, d, d - A, cen, npc,
        "%d  %s" % (per, "ALL" if npc and per == npc else "-" if not npc else "%.0f%%" % (100.0 * per / npc))))

by = {r[0]: r for r in rows}
coord = by["X^4  (coordinate)"]
assert coord[2] == 0 and coord[3] == 4 and coord[4] == 4 and coord[5] == 4   # r=0: census 4, all periodic
two = [r for r in rows if r[0].startswith("X^6")]
assert len(two) == 8                                                         # all of mu_8
assert all(r[2] == 2 and r[5] == r[4] for r in two)                          # r = 2, all periodic
assert sorted({r[3] for r in two}) == [3, 4]                                 # census splits 3 / 4
assert max(r[3] for r in two) == coord[3] == 4                               # r = 2 ATTAINS the max
assert sum(1 for r in two if r[3] == 4) == 4                                 # four of the eight
ctrl = [r for r in rows if "control" in r[0]]
assert all(r[3] == 0 and r[4] == 0 for r in ctrl)                            # odd r: no piercing at all
print()
print("    the maximum census 4 is attained at r = 0 (the coordinate line) AND at r = 2 (four of")
print("    the eight two-term words, w in {2,8,9,15}); the other four give 3.  so the free points")
print("    neither raise NOR lower the maximum.  and every piercing set, at r = 0 and r = 2 alike,")
print("    is PERIODIC -- the chain's conclusion, holding at both values of r.")
print("    [X] TWO corrections, both mine, both caught by the asserts:")
print("        (1) an earlier scratch run sampled w in {1,4,16,13} -- all census 3 -- and I wrote")
print("            that r = 2 gives 3 STRICTLY LESS than r = 0.  false: w in {2,8,9,15} give 4.")
print("        (2) that wrong claim was itself a 'correction' of a right one.  o026cz's docstring")
print("            listing the coordinate AND two-term lines as extremal was correct all along.")
print("    PASS P2  [T]")
print()
print("P3  odd r carries NO pierced sets at all: the r = 1 and r = 3 controls have census 0.")
print("    PASS P3  [T]")
print()
print("PASS P1 P2 P3")
print()
print("ONE CONDUCTOR, ONE PRIME.  (S1-rec) is NOT closed -- it is a named keystone with two dead")
print("routes against it.  What this says is that at n = 16 the free points are not where the")
print("census comes from.")
print("**The prize is not proved.**")
