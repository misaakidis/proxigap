"""Retrofit: run the ORIGINAL buggy converse configuration through the harness.

experiments/converse_condensate_verify.py tested the converse of half (a) at
s in {8,16,32}, w = 1..5, j = 1..6.  For w >= 4 the least 2-power exceeding w is
d = 8, and with j <= 6 there are NO mu_8-invariant j-subsets and no subsets with
p_1..p_w = 0 -- both sides empty.  The script printed nothing for those rows
(`if A or B`) and concluded "MISMATCHES: none".  The second induction step, the
only non-base case, had never been tested.

This reruns that exact configuration through the harness.  Expected: VACUOUS or
a visible vacuous-row count, rather than a clean-looking pass.
"""
import sys
sys.path.insert(0, "experiments")
from itertools import combinations
from vacuity import Harness

def vanishes(c, s):
    h = s // 2
    return all(c[k] == c[k + h] for k in range(h))

def psum_zero(M, i, s):
    c = [0] * s
    for a in M: c[(i * a) % s] += 1
    return vanishes(c, s)

def least_pow2_gt(w):
    d = 1
    while d <= w: d *= 2
    return d

def invariant(M, d, s):
    step = s // d; S = set(M)
    return all(((a + step) % s) in S for a in S)

H = Harness("converse of (a) -- ORIGINAL configuration",
            informative="at least one side nonempty (some j-subset to compare)")
# the calibration is the base case, whose answer is known independently
H.expect("s=16,w=1,j=4")

for s in (8, 16, 32):
    for w in range(1, 6):
        d = least_pow2_gt(w)
        for j in range(1, 7):
            A = {M for M in combinations(range(s), j)
                 if all(psum_zero(M, i, s) for i in range(1, w + 1))}
            B = {M for M in combinations(range(s), j) if invariant(M, d, s)}
            H.row(f"s={s},w={w},j={j}", informative=bool(A or B), ok=(A == B),
                  got=None, data={"|A|": len(A), "|B|": len(B), "d": d},
                  stratum=f"w={w}")

code = H.report(verbose=False)
n_inf = sum(r.informative for r in H._rows)
by_w = {}
for r in H._rows:
    w = int(r.label.split("w=")[1].split(",")[0])
    by_w.setdefault(w, [0, 0])
    by_w[w][0] += 1; by_w[w][1] += r.informative
print("\n  informative rows per w  (this is what the original run never showed):")
for w in sorted(by_w):
    tot, inf = by_w[w]
    flag = "   <-- ENTIRE w SLICE VACUOUS" if inf == 0 else ""
    print(f"    w={w}: {inf}/{tot} informative{flag}")
raise SystemExit(code)
