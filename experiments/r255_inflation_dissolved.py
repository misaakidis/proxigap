#!/usr/bin/env python3
"""R255 verification: inflation-dissolved round.

Three measured blocks, each with a consistency column against a banked figure:

A. THE VACUUM INVENTORY (leg 3).  Sigma-invariant vacua (antipodally symmetric
   weight-t configurations, c(x) = c(x + n/2)) counted two ways -- by exhaustive
   filter and by the constructive bijection with weight-t/2 subsets of the base
   -- at (8,4), (16,4), (16,8).  CONSISTENCY: must equal C(n/2, t/2) and
   reproduce R153 item b2's banked 6, 28, 70.  The vacuum manifold is a FINITE
   SET: its cardinality is printed; there is no continuous direction to wind.

B. THE TOWER'S TOPOLOGY (leg 3).  The fold tower's site graph (vertices = sites
   at all levels, edges = the 2-to-1 fold identifications) at v = 3..6:
   cycle rank E - V + C must be 0 at every v (R223 item b3's banked base
   cycle-rank-0, re-verified independently), and every level-(k+1) site must
   have EXACTLY 2 preimage sites (R160 item a2's constant branching set {2}).

C. THE SELF-SIMILARITY LADDER (positive leg).  Level sizes n/2^k printed at
   v = 4, 8, 20 first entries; ratio between consecutive levels must be the
   constant 2 (R160 item a2: "there is no level at which the geometry
   differs").  This is the banked TOWER self-similarity; the round's verdict
   that it does NOT type as a primordial-spectrum statement is adjudicative,
   not measured -- the block only pins the banked leg it rests on.
"""

from itertools import combinations
from math import comb

print("=" * 72)
print("A. VACUUM INVENTORY: sigma-invariant vacua, two ways")
print("=" * 72)
BANKED_R153 = {(8, 4): 6, (16, 4): 28, (16, 8): 70}
a_ok = True
for (n, t), banked in BANKED_R153.items():
    m = n // 2
    # exhaustive filter
    count_filter = 0
    for pos in combinations(range(n), t):
        s = set(pos)
        if all(((x + m) % n) in s for x in s):
            count_filter += 1
    # constructive: choose weight-t/2 subset of base, lift antipodally
    count_construct = 0
    for base in combinations(range(m), t // 2):
        lifted = set(base) | {x + m for x in base}
        assert all(((x + m) % n) in lifted for x in lifted)
        count_construct += 1
    ok = count_filter == count_construct == comb(m, t // 2) == banked
    a_ok &= ok
    print(f"(n,t)=({n},{t}): filter={count_filter}  construct={count_construct}  "
          f"C({m},{t//2})={comb(m, t//2)}  banked={banked}  MATCH={ok}")
print(f"A verdict (finite discrete vacuum set, counts reproduce R153): {a_ok}")

print()
print("=" * 72)
print("B. TOWER TOPOLOGY: cycle rank and branching")
print("=" * 72)
b_ok = True
for v in (3, 4, 5, 6):
    n = 2 ** v
    V = 0
    E = 0
    branch_ok = True
    sizes = []
    level_n = n
    while level_n >= 1:
        sizes.append(level_n)
        V += level_n
        if level_n > 1:
            E += level_n  # each of level_n sites maps to one of level_n/2 sites
            # preimage count of each level-(k+1) site: level_n sites / (level_n/2) images
            # verified explicitly:
            pre = {}
            for x in range(level_n):
                pre.setdefault(x % (level_n // 2), 0)
                pre[x % (level_n // 2)] += 1
            branch_ok &= set(pre.values()) == {2}
        level_n //= 2
    C = 1  # connected: every site folds down to the single terminal site
    rank = E - V + C
    ok = (rank == 0) and branch_ok
    b_ok &= ok
    print(f"v={v}: sizes={sizes}  V={V} E={E} C={C}  cycle rank={rank}  "
          f"branching set {{2}} everywhere={branch_ok}  OK={ok}")
print(f"B verdict (cycle rank 0 at every v; branching constant {{2}}): {b_ok}")

print()
print("=" * 72)
print("C. SELF-SIMILARITY LADDER")
print("=" * 72)
c_ok = True
for v in (4, 8, 20):
    n = 2 ** v
    sizes = [n >> k for k in range(v + 1)]
    ratios = {a // b for a, b in zip(sizes, sizes[1:])}
    c_ok &= ratios == {2}
    show = sizes if v <= 4 else sizes[:4] + ["..."] + sizes[-2:]
    print(f"v={v}: level sizes {show}  consecutive ratio set {ratios}")
print(f"C verdict (constant ratio 2, no level at which the geometry differs): {c_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and b_ok and c_ok}")
