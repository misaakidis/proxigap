#!/usr/bin/env python3
r"""THE SAME-LEVEL CORRELATION AS A FUNCTION OF t AND p -- and the model behind it.

GAPPED_LEVELSET sec 5.1 registered this: within-level correlation is the only
factor that does not trivially factorize, and it is the regime the prize's gap
actually lives in (c_t ~ h/2^{t+1} conditions PER level).

THE MODEL.  By P1 (GAPSHAPE) the char-0 solution set depends only on the LEVEL
SET, so all r conditions at level t share the SAME char-0 population: extra
conditions at one level cut only the ACCIDENTAL part.  Hence for a single level

    N(K) ~ char0({t})  +  (2^n - char0({t})) * p^{-r}        [TWO-TERM MODEL]

and the "correlation" corr = N(K) (2^n)^{r-1} / prod N({k}) is not an
independent phenomenon at all -- it is the char-0 atom, seen through a
multiplicative null.  Prediction: corr = 1 while p^{-r} dominates alpha_t, and
corr -> alpha_t^{1-r} once the atom takes over.  Crossover at

    r*(t,p) = log(1/alpha_t) / log p,     alpha_t := char0({t}) / 2^n.

GENERAL SHAPES.  Split A by WHICH levels are char-0 (d_t = 0) and which are only
accidentally satisfied:

    N(K) ~ sum_{S subset T} char0_ne(S) * prod_{t in T \ S} p^{-c_t},
    char0_ne(S) = sum_{S' superset S} (-1)^{|S'|-|S|} char0(S')   [Moebius]

which reduces to the two-term model for |T| = 1 and predicts every mixed shape.

A CLOSED FORM, verified: char0({t}) = C(2^{t+1}, 2^t)^{n/2^{t+1}}.  (Level-t
symmetry pairs each level-t fibre with its antipode; the 2^{t+1} positions of a
pair must split evenly, C(2^{t+1},2^t) ways, independently over the n/2^{t+1}
pairs.)  At n = 32 this gives 2^16, 6^8, 70^4, 12870^2, C(32,16).

PRE-REGISTERED: the two-term model should hold to a few percent everywhere
except at r = capacity_t, where the r conditions span the whole d_t space and
force d_t = 0 exactly -- there N = char0 exactly and the model slightly
over-predicts.
"""
import math
from array import array
from collections import defaultdict
from itertools import combinations


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def half_moments(positions, w, p, ks):
    H = len(positions)
    out = []
    for k in ks:
        pw = [pow(pow(w, e, p), k, p) for e in positions]
        arr = array('i', [0]) * (1 << H)
        for mask in range(1, 1 << H):
            low = mask & -mask
            v = arr[mask ^ low] + pw[low.bit_length() - 1]
            arr[mask] = v - p if v >= p else v
        out.append(arr)
    return out


def count_K(n, p, K):
    w = gen(p, n)
    H = n // 2
    lo = half_moments(list(range(H)), w, p, K)
    hi = half_moments(list(range(H, n)), w, p, K)
    r = len(K)
    tab = defaultdict(int)
    for mask in range(1 << H):
        key = 0
        for q in range(r):
            key = key * p + lo[q][mask]
        tab[key] += 1
    tot = 0
    for mask in range(1 << H):
        key = 0
        for q in range(r):
            key = key * p + (p - hi[q][mask]) % p
        c = tab.get(key)
        if c:
            tot += c
    return tot


def char0(n, T):
    b = n.bit_length() - 1
    D = {b - 1 - t for t in T}
    f = [1, 1]
    for d in range(b - 1, -1, -1):
        if d in D:
            g = [0] * (2 * len(f) - 1)
            for c, v in enumerate(f):
                if v:
                    g[2 * c] = v * v
            f = g
        else:
            g = [0] * (2 * len(f) - 1)
            for c1, v1 in enumerate(f):
                if v1:
                    for c2, v2 in enumerate(f):
                        if v2:
                            g[c1 + c2] += v1 * v2
            f = g
    return sum(f)


def main():
    n, b = 32, 5
    tot = 2 ** n
    print("=" * 106)
    print("SAME-LEVEL CORRELATION AS A FUNCTION OF t AND p   (n = 32)")
    print("=" * 106)

    # closed form check
    cf = {t: math.comb(1 << (t + 1), 1 << t) ** (n >> (t + 1)) for t in range(b)}
    ok = all(cf[t] == char0(n, (t,)) for t in range(b))
    print(f"  closed form char0({{t}}) = C(2^(t+1), 2^t)^(n/2^(t+1)):"
          f" {'MATCHES the tree DP at all 5 levels' if ok else 'MISMATCH'}")
    print(f"    alpha_t = char0({{t}})/2^n:  " + ",  ".join(
        f"t={t}: 2^{math.log2(cf[t] / tot):.2f}" for t in range(b)))

    freqs = {t: [k for k in range(1, n) if ((k & -k).bit_length() - 1) == t]
             for t in range(b)}
    for p in (97, 193, 641, 12289):
        if (p - 1) % n:
            continue
        print(f"\n  p = {p}   (log2 p = {math.log2(p):.2f})")
        print(f"    {'t':>3} {'cap':>4} {'r':>3} {'N(K) exact':>14} {'two-term model':>16}"
              f" {'model/exact':>12} {'corr':>11} {'alpha^(1-r)':>12} {'r*':>6}")
        for t in range(b):
            cap = len(freqs[t])
            a = cf[t] / tot
            rstar = math.log(1 / a) / math.log(p)
            n1 = count_K(n, p, (freqs[t][0],))
            for r in range(1, cap + 1):
                K = tuple(freqs[t][:r])
                N = count_K(n, p, K)
                pred = cf[t] + (tot - cf[t]) / p ** r
                corr = N * tot ** (r - 1) / n1 ** r
                print(f"    {t:>3} {cap:>4} {r:>3} {N:>14,} {pred:>16,.0f}"
                      f" {pred / N:>12.4f} {corr:>11.3g} {a ** (1 - r):>12.3g}"
                      f" {rstar:>6.2f}")

    # --- the general model on mixed shapes
    print("\n" + "=" * 106)
    print("THE GENERAL MODEL ON MIXED SHAPES:  N ~ sum_S char0_ne(S) prod_{t not in S} p^-c_t")
    print("=" * 106)
    p = 97
    print(f"  p = {p}")
    print(f"    {'K':>18} {'levels':>12} {'N exact':>14} {'model':>16} {'model/exact':>12}")
    shapes = [(1, 2), (1, 4), (1, 8), (1, 16), (2, 4), (2, 16), (8, 24), (1, 3),
              (1, 2, 4), (1, 2, 8), (1, 4, 16), (1, 3, 2), (1, 3, 5), (2, 6, 4)]
    for K in shapes:
        K = tuple(sorted(set(K)))
        T = sorted({(k & -k).bit_length() - 1 for k in K})
        c = {t: sum(1 for k in K if ((k & -k).bit_length() - 1) == t) for t in T}
        c0 = {}
        for rr in range(len(T) + 1):
            for S in combinations(T, rr):
                c0[S] = char0(n, S) if S else tot
        pred = 0.0
        for rr in range(len(T) + 1):
            for S in combinations(T, rr):
                ne = 0
                for r2 in range(len(T) + 1):
                    for S2 in combinations(T, r2):
                        if set(S) <= set(S2):
                            ne += (-1) ** (len(S2) - len(S)) * c0[S2]
                pred += ne * math.prod(p ** -c[t] for t in T if t not in S)
        N = count_K(n, p, K)
        print(f"    {str(K):>18} {str(tuple(T)):>12} {N:>14,} {pred:>16,.0f}"
              f" {pred / N:>12.4f}")

    # --- prize scale: where does the tower cross over?
    print("\n" + "=" * 106)
    print("AT THE PRIZE: WHICH LEVELS ARE CRYSTAL AND WHICH ARE ANNEALED")
    print("=" * 106)
    N, bb = 2 ** 20, 255
    print(f"  char-0 dominates level t iff  alpha_t > p^-c_t, i.e."
          f"  (n/2^(t+2)) log2 C(2^(t+1),2^t)-deficit  <  c_t * b")
    print(f"  {'rho':>7} {'delta':>8} {'h':>7} {'crossover depth t*':>20} {'levels':>22}")
    for rho, dlo, dhi in ((0.5, 0.46296, 0.49608), (0.25, 0.71433, 0.74680),
                          (0.125, 0.84099, 0.87284), (0.0625, 0.90494, 0.93616)):
        for name, delta in (("delta_B", dlo), ("mid", (dlo + dhi) / 2), ("r_E", dhi)):
            h = round(N * (1 - rho - delta))
            L = int(math.log2(h))
            tstar = None
            for t in range(L + 1):
                M = 1 << t
                # log2 alpha_t = (N/2^{t+1}) * (log2 C(2M,M) - 2M)
                lgC = (math.lgamma(2 * M + 1) - 2 * math.lgamma(M + 1)) / math.log(2)
                la = (N >> (t + 1)) * (lgC - 2 * M)
                ct = sum(1 for kk in (1,) if False) or max(1, h >> (t + 1))
                if la < -ct * bb:          # annealed beats the crystal atom
                    tstar = t
                    break
            print(f"  {rho:>7.4f} {delta:>8.5f} {h:>7} {str(tstar):>20}"
                  f" {f'0..{tstar-1} crystal, {tstar}..{L} annealed' if tstar else 'all crystal':>22}")
    print("\n  Reading: the tower SPLITS.  Shallow levels are char-0 (crystal) dominated -- their")
    print("  conditions are nearly free, contributing structure not suppression.  Deep levels are")
    print("  annealed dominated -- they contribute the p^-c_t suppression.  The prize's count is")
    print("  the crystal of the shallow half times the annealed weight of the deep half.")


if __name__ == "__main__":
    main()
