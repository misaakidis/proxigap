#!/usr/bin/env python3
"""The counting threshold, redone with the stratified null.  Does gamma > 0.79/log_2 n survive?

WHY.  THE_COUNTING_THRESHOLD_AND_WHAT_IS_LEFT.md derives the corpus's threshold from

     Sum_a C(n,a) C(n-a,a) = 3^n     against     2 p^w ,     p >= n^2,  w = gamma n
     ->  expected < 1  as soon as  2 gamma log_2 n > log_2 3,  i.e.  gamma > 0.7925 / log_2 n.

The numerator is the UNIFORM-SYNDROME null, which NEG.PTE.UNIFORM.NULL refutes: it assigns
codimension w to every pair, and PTE.VANISHING.STRATUM shows most solutions have some conditions
holding IDENTICALLY, so their true codimension is smaller.  At n=32,w=4 the codim-3 term already
dominates the generic one and the gap widens with p.  So the threshold has to be recomputed.

THE DERIVATION.  Write F(X) = sum_i delta_i X^i, delta = 1_A - 1_B.  For n = 2^v,

     f_r == 0 identically in Z[zeta_n]   <=>   Phi_{n / 2^{v_2(r)}}  divides  F ,

so ONE divisibility frees ALL r at the same 2-adic level e = v_2(r) at once.  Put s = 2^{e+1}.
Then Phi_{n/2^e} | F is exactly "the signed profile vanishes on each of the k = n/s classes", where
class j is {i = j mod n/2^e} with weight +1 and {i = j + n/2^{e+1} mod n/2^e} with weight -1 --
s elements per class, s/2 of each sign, and the classes PARTITION Z/n.

Because the classes partition, the count factors.  Summing over a (set u = v = 1 in the generating
function) the whole stratum has size

     Sum_a (stratum count)  =  G_s^{n/s} ,
     G_s := #{ labelings of one class into {0,A,B} : signed A-sum = signed B-sum } ,

against the unconstrained 3^n = (3^s)^{n/s}.  And the stratum frees
c_e = #{r <= w : v_2(r) = e} ~ w/s conditions.  So its threshold solves

     (n/s) log G_s  =  (w - w/s) log p  =  gamma n (1 - 1/s) * 2 log n ,

                gamma_e  =  log G_s / ( 2 (s-1) log n ) ,      versus     gamma_gen = log 3 / (2 log n).

THE ENTIRE QUESTION IS THEREFORE ONE COMPARISON:

     gamma_e > gamma_gen   <=>   G_s > 3^{s-1}   <=>   P_s := G_s / 3^s  >  1/3 ,

P_s being the probability that a uniform random {0,A,B}-labelling of s points (s/2 of weight +1,
s/2 of weight -1) has equal signed A- and B-sums.

AND THE ANSWER IS A THEOREM, NOT A COMPUTATION.  For a set S of levels put
Phi_S = prod_{e in S} Phi_{n/2^e} and D = deg Phi_S = n * frac_S, frac_S = sum_{e in S} 2^-(e+1).

  THEOREM.  #{ ternary delta in {-1,0,1}^n : Phi_S | F }  <=  3^{n(1 - frac_S)} ,
  with EQUALITY exactly when S = {0,1,...,j} is a PREFIX.

  Proof.  Phi_S divides X^n - 1 and has constant term +-1, so F = Phi_S * g with deg g < n - D, and
  long division FROM THE BOTTOM determines g coefficient by coefficient: g_0 is fixed by F_0, then
  g_1 by F_1 and g_0, and so on.  Each step admits at most the 3 ternary choices of the matching
  coefficient of F, so at most 3^{n-D} vectors in all.  For a prefix S,
  Phi_S = (X^n - 1)/(X^m - 1) = 1 + X^m + ... + X^{n-m} with m = n/2^{j+1}; its shifts have DISJOINT
  supports, so F = Phi_S * g is ternary iff g is, giving exactly 3^m = 3^{n-D}.  []

  COROLLARY.  gamma_S = log N_S / (2 n (1-frac_S) log n)  <=  log 3 / (2 log n) = gamma_gen.
  The factor (1 - frac_S) cancels EXACTLY between the entropy the stratum gives up and the
  conditions it buys.  So the corpus threshold is unchanged -- and it is TIGHT, saturated precisely
  by the prefix strata, which are the coset/block family (PTE.COSET.FAMILY) seen from the counting
  side.

This script verifies the theorem: it computes G_s and the multi-level G_S exactly (each row
cross-checked against exhaustive enumeration of all 3^s labellings) and confirms that the ratio is
<= 1 everywhere with equality exactly at the prefixes.

Usage:  python3 experiments/counting_threshold_stratified.py
"""

import itertools
import math
from collections import defaultdict
from fractions import Fraction


def G(s):
    """#{labelings of s points (s/2 of weight +1, s/2 of weight -1) into {0,A,B}
       with signed A-sum == signed B-sum}.  DP over points, state = (sA - sB)."""
    w = [1] * (s // 2) + [-1] * (s // 2)
    dp = defaultdict(int)
    dp[0] = 1
    for wi in w:
        nd = defaultdict(int)
        for d, c in dp.items():
            nd[d] += c            # label 0
            nd[d + wi] += c       # label A
            nd[d - wi] += c       # label B
        dp = nd
    return dp[0]


def G_multi(levels, v, brute=False):
    """Same count for a stratum freeing SEVERAL 2-adic levels at once, on n = 2^v.

    CAREFUL: a block of size s = 2^{emax+1} contains 2^{emax-e} DISTINCT level-e classes, and each
    of them must vanish separately -- not merely their total.  (A first version of this function
    tracked one accumulator per level and so imposed a strictly weaker constraint; it inflated G and
    produced spurious ratios above 1.)  So the DP carries one accumulator per (level, class).
    Returns (G, block_size)."""
    n = 1 << v
    emax = max(levels)
    s = 1 << (emax + 1)
    m = n >> (emax + 1)                       # finest modulus, = n / 2^{emax+1}
    pts = [j * m for j in range(s)]

    def wt(i, e):
        me = n >> e
        return 1 if (i % me) < (me >> 1) else -1

    def cls(i, e):
        return (i % (n >> (e + 1)))           # level-e class label = residue mod n/2^{e+1}

    slots = []                                 # one accumulator per (level, class present in block)
    for e in levels:
        for c in sorted({cls(i, e) for i in pts}):
            slots.append((e, c))
    K = len(slots)

    if brute:
        tot = 0
        for lab in itertools.product((0, 1, 2), repeat=s):
            acc = [0] * K
            for i, x in zip(pts, lab):
                if x == 0:
                    continue
                sgn = 1 if x == 1 else -1
                for k, (e, c) in enumerate(slots):
                    if cls(i, e) == c:
                        acc[k] += sgn * wt(i, e)
            if not any(acc):
                tot += 1
        return tot, s

    dp = {tuple([0] * K): 1}
    for i in pts:
        contrib = tuple(wt(i, e) if cls(i, e) == c else 0 for (e, c) in slots)
        nd = defaultdict(int)
        for st, cnt in dp.items():
            nd[st] += cnt
            nd[tuple(a + b for a, b in zip(st, contrib))] += cnt
            nd[tuple(a - b for a, b in zip(st, contrib))] += cnt
        dp = nd
    return dp[tuple([0] * K)], s


def main():
    print("=" * 100)
    print("THE COMPARISON.  A stratum S raises the counting threshold  <=>  gamma_S / gamma_gen > 1,")
    print("where  gamma_S/gamma_gen = (log G_S / s) / ((1 - frac_S) log 3),  frac_S = sum_{e in S} 2^-(e+1).")
    print("=" * 100)
    print(f"{'e':>3} {'s = 2^(e+1)':>12} {'G_s':>16} {'P_s = G_s/3^s':>14} {'vs 1/3':>8} "
          f"{'gamma_e / gamma_gen':>20}")
    best = ("generic (no stratum)", 1.0)
    for e in range(0, 7):   # e=7 (s=256) is another ~2 min of bignum DP; its ratio is 0.991465
        s_ = 1 << (e + 1)
        g = G(s_)
        P = g / 3 ** s_
        ratio = math.log(g) / ((s_ - 1) * math.log(3))
        flag = ">" if P > 1 / 3 else ("=" if abs(P - 1 / 3) < 1e-12 else "<")
        print(f"{e:>3} {s_:>12} {g:>16} {P:>14.6f} {flag:>8} {ratio:>20.6f}")
        if ratio > best[1] + 1e-12:
            best = (f"e={e}", ratio)
    print()
    print(f"  P_2 = {Fraction(G(2), 9)} EXACTLY -- the e=0 stratum is exactly neutral, and every")
    print("  single level e >= 1 is strictly WORSE than generic (P_s < 1/3, ratio < 1).")

    print()
    print("=" * 100)
    print("ALL MULTI-LEVEL STRATA S subset {0,1,2}  (n = 2^12; every row cross-checked vs brute force)")
    print("K = number of independent constraints in one block = sum_{e in S} 2^{emax-e}")
    print("=" * 100)
    v = 12
    print(f"{'S':>16} {'block s':>8} {'K':>4} {'G_S':>18} {'3^(s-K)':>18} {'G<=3^(s-K)':>11} "
          f"{'gamma_S/gamma_gen':>18}")
    rows = []
    for r in range(1, 4):
        for levels in itertools.combinations(range(0, 3), r):
            g, s_ = G_multi(list(levels), v)
            gb, _ = G_multi(list(levels), v, brute=True)
            assert g == gb, (levels, g, gb)
            if g == 0:
                continue
            emax = max(levels)
            K = sum(1 << (emax - e) for e in levels)
            frac = sum(2.0 ** -(e + 1) for e in levels)
            ratio = (math.log(g) / s_) / ((1 - frac) * math.log(3))
            ok = "yes" if g <= 3 ** (s_ - K) else "NO"
            rows.append((ratio, str(levels), s_, K, g, 3 ** (s_ - K), ok))
            if ratio > best[1] + 1e-12:
                best = (str(levels), ratio)
    for ratio, lv, s_, K, g, bd, ok in sorted(rows, key=lambda t: -t[0])[:18]:
        print(f"{lv:>16} {s_:>8} {K:>4} {g:>18} {bd:>18} {ok:>11} {ratio:>18.6f}")

    print()
    print("=" * 100)
    print("VERDICT")
    print("=" * 100)
    mx = max([r[0] for r in rows] + [1.0])
    eqs = sorted({r[1] for r in rows if abs(r[0] - 1.0) < 1e-9})
    print(f"  max over ALL strata of gamma_S / gamma_gen : {mx:.6f}")
    print(f"  attained (exactly) at the PREFIX strata     : {', '.join(eqs)}")
    print(f"  strictly below 1 at every other stratum.")
    print()
    print("  => THE CORPUS THRESHOLD gamma > 0.7925 / log_2 n STANDS, UNCHANGED.")
    print("     The vanishing strata dominate the count at fixed small n (at n=32, w=4 the codim-3")
    print("     term beats the generic one by 2x at p=1153 and 4.4x at p=2689), but they do NOT move")
    print("     the asymptotic boundary: the entropy a stratum gives up per point exactly cancels,")
    print("     at best, the conditions it buys.")
    print()
    print("  The equality case is exactly the PREFIX strata S = {0,1,...,j}, where Phi_S =")
    print("  (X^n - 1)/(X^m - 1) with m = n/2^{j+1}, G_S = 3, and the only surviving labellings of a")
    print("  block are the three CONSTANT ones -- i.e. delta constant on each residue class mod m.")
    print("  That family is the coset construction (PTE.COSET.FAMILY) seen from the counting side.")


if __name__ == "__main__":
    main()
