#!/usr/bin/env python3
"""deep_hole_hunt.py -- try to BREAK C1: hunt a deep-hole glass instance on mu_n.
(2026-07-23, Track-A adversarial hat, for notes/deep_hole_counterexample_attempt.md.)

C1 = worst-case bad-parameter count |Gamma|=N-bar on the high-degree fold line is
poly (self-averaging).  Crites-Stewart broke UP-TO-CAPACITY using deep holes
u=1/(x-a) (crites_stewart.md sec 3).  A counterexample to C1 = a deep-hole line
whose |Gamma| grows SUPER-poly IN THE COVERED STRIP (past Johnson, below capacity).

Deep-hole battery on mu_n (dom):
  dh1(a)   : 1/(x-a),  a NOT in mu_n           -- single deep hole (full degree n-1)
  dhSum(m) : sum_{i=1..m} 1/(x-a_i)            -- engineered sum (transformed gen. deg m-1)
  monomial : x^{n-1}   (= 1/x on mu_n)         -- the a=0 clean-monomial deep hole
Baselines (the 'annealed'/typical open family):
  rand high-degree coset leaders (the C1 worst-case candidate family).

Objects (reuse the machine-cross-validated open_family_gamma core):
  |Gamma|(a) = #{z : exists c in RS_<k, agr(c, f1+z*f2) >= a}   [Jo/CS bad-parameter count]
  agreement a swept from Johnson a_J=floor sqrt(n(k-1)) DOWN toward capacity a=k
  (a large = near Johnson; a small = near capacity).  Covered strip = a in (k, a_J).

GROWTH SIGNATURE (the only thing n<=64 can show): fix a strip radius, grow n,
compare worst deep-hole |Gamma| to the random baseline.  Super-poly growth of the
deep-hole worst case OVER the baseline = glass candidate.

Run: python3 experiments/deep_hole_hunt.py
"""
import sys, os, random
from math import isqrt, log2, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_family_gamma import (
    mu_n, find_prime_1modn, gamma_nbar_multi, poly_degree, cheap_coset_rep,
    rand_codeword_fast, nearest_codeword, primefactors,
)

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

def deep_hole(dom, p, a):
    """1/(x-a) on dom, a not in dom."""
    return [pow((x - a) % p, -1, p) for x in dom]

def deep_hole_sum(dom, p, alist):
    return [sum(pow((x - a) % p, -1, p) for a in alist) % p for x in dom]

def pick_a_outside(dom, p, rnd, count):
    S = set(int(x) for x in dom); out = []
    while len(out) < count:
        a = rnd.randrange(1, p)
        if a not in S and a not in out:
            out.append(a)
    return out

def build_battery(dom, k, p, rnd, n):
    """deep-hole f2 battery (reduced to coset leaders so |Gamma| is the intrinsic count)
    + random-baseline open family."""
    bat = []
    A = pick_a_outside(dom, p, rnd, 12)
    # single deep holes (a few a's)
    for i in range(3):
        f2 = deep_hole(dom, p, A[i])
        bat.append((f"dh1(a{i})", "DEEP", cheap_coset_rep(dom, k, p, f2)))
    # engineered sums of m deep holes (transformed generator degree m-1)
    for m in (2, 4, 8):
        if m <= len(A):
            f2 = deep_hole_sum(dom, p, A[:m])
            bat.append((f"dhSum(m={m})", "DEEP", cheap_coset_rep(dom, k, p, f2)))
    # the clean-monomial deep hole x^{n-1} (=1/x on mu_n)
    mono = [pow(x, n-1, p) for x in dom]
    bat.append(("mono x^{n-1}", "DEEP", cheap_coset_rep(dom, k, p, mono)))
    # BASELINE: random high-degree coset leaders (the typical C1 open family)
    for i in range(3):
        v = [rnd.randrange(p) for _ in range(n)]
        bat.append((f"rand_open_{i}", "BASE", cheap_coset_rep(dom, k, p, v)))
    return bat, A

def f1_pool(dom, k, p, rnd, n, A):
    """line base points.  Include CS-style deep-hole-aligned bases (the u^{(0)} 'pointwise
    scaling') to MAXIMIZE |Gamma| for the deep-hole lines, plus random far words."""
    pool = []
    # random far
    for i in range(2):
        pool.append((f"f1_rand{i}", [rnd.randrange(p) for _ in range(n)]))
    # deep-hole-aligned: f1 = another deep hole (CS pair u0,u1 both deep-hole structured)
    pool.append(("f1_dh", cheap_coset_rep(dom, k, p, deep_hole(dom, p, A[9]))))
    # f1 = codeword * pointwise scaling near a deep hole (CS 'pointwise scaling')
    cw = rand_codeword_fast(dom, k, p, rnd)
    scaled = [(cw[x] * pow((int(dom[x]) - A[10]) % p, -1, p)) % p for x in range(n)]
    pool.append(("f1_dhscale", cheap_coset_rep(dom, k, p, scaled)))
    return pool

def run_cell(n, k, p, seed=1):
    rho = k/n
    a_J = isqrt(n*(k-1))                  # Johnson agreement threshold
    rnd = random.Random(seed)
    dom = mu_n(n, p)
    bat, A = build_battery(dom, k, p, rnd, n)
    f1s = [f1 for _, f1 in f1_pool(dom, k, p, rnd, n, A)]
    pr("#"*96)
    pr(f"# CELL n={n} k={k} rho={rho:.3f} p=2^{log2(p):.1f}  Johnson a_J={a_J}  "
       f"strip a in (k={k}, a_J={a_J}]  capacity a->k")
    pr("#"*96)
    # sweep agreement a in the STRIP region only (Johnson down a few steps); the near-capacity
    # floor a->k is combinatorially saturated + slow and is ABOVE the strip anyway.
    a_grid = [a_J - j for j in range(0, 4) if a_J - j > k]
    hdr = "  {:<16} {:>4}".format("f2 (kind)", "deg")
    for a in a_grid: hdr += f"  a={a:>2}"
    pr(hdr + "   [|Gamma| across radii; a_J=Johnson ... a=k+1 near capacity]")
    worst = {}  # a -> (max DEEP |Gamma|, max BASE |Gamma|)
    for name, kind, f2 in bat:
        d2 = poly_degree(dom, f2, p)
        row = "  {:<16} {:>4}".format(f"{name}", d2)
        for a in a_grid:
            if a < k:  # need a>=k for exact method
                row += "     -"; continue
            res = gamma_nbar_multi(dom, k, a, p, f1s, f2)
            g = max((r['nGamma'] if not (r['blow_tot'] or r['blow_sp']) else -1) for r in res)
            row += f"  {g:>4}"
            dk, bk = worst.get(a, (0, 0))
            if kind == "DEEP": worst[a] = (max(dk, g), bk)
            else: worst[a] = (dk, max(bk, g))
        pr(row + f"   [{kind}]")
    pr("  " + "-"*90)
    pr("  {:<16} {:>4}".format("WORST DEEP", "") +
       "".join(f"  {worst.get(a,(0,0))[0]:>4}" for a in a_grid) + "   <- deep-hole worst-case")
    pr("  {:<16} {:>4}".format("WORST BASE", "") +
       "".join(f"  {worst.get(a,(0,0))[1]:>4}" for a in a_grid) + "   <- random baseline")
    pr("  {:<16} {:>4}".format("DEEP/BASE ratio", "") +
       "".join(f"  {(worst.get(a,(0,0))[0]/max(1,worst.get(a,(0,0))[1])):>4.1f}" for a in a_grid))
    pr("")
    return {a: worst.get(a, (0, 0)) for a in a_grid}, a_J

def main():
    pr("DEEP-HOLE GLASS HUNT on smooth mu_n: does 1/(x-a) (and sums) give super-poly |Gamma|")
    pr("IN THE COVERED STRIP (past Johnson, below capacity)?  [n<=64: growth signature only]\n")
    results = {}
    # fixed low rate (k=2): widest strip; grow n for the growth signature
    ns = (16, 32, 48)
    for n in ns:
        p = find_prime_1modn(n, 2**16)
        results[n], aJ = run_cell(n, 2, p)
    # growth signature: worst DEEP |Gamma| one step past Johnson (a = a_J - 1), vs baseline, vs n
    pr("="*96)
    pr("GROWTH SIGNATURE (k=2): worst |Gamma| at ONE STEP past Johnson (a=a_J-1), vs n")
    pr("  (glass candidate <=> DEEP grows super-poly AND faster than BASE; else no glass)")
    pr("="*96)
    pr(f"  {'n':>4} {'a_J':>4} {'a':>3} | {'DEEP |G|':>9} {'BASE |G|':>9} {'ratio':>6} | "
       f"{'DEEP/n':>7} {'DEEP/n^2':>9}")
    for n in ns:
        aJ = isqrt(n*(2-1))
        a = aJ - 1
        dk, bk = results[n].get(a, (0, 0))
        pr(f"  {n:>4} {aJ:>4} {a:>3} | {dk:>9} {bk:>9} {dk/max(1,bk):>6.1f} | "
           f"{dk/n:>7.2f} {dk/n**2:>9.3f}")
    pr("\n  READ: if DEEP/BASE ratio ~ O(1) and DEEP/n^2 flat/falling => NO glass (deep holes")
    pr("  collapse to the poly [THM] slice in the strip).  If DEEP grows super-linearly and")
    pr("  DEEP>>BASE growing => CANDIDATE (needs adversarial re-verification).")

if __name__ == "__main__":
    main()
