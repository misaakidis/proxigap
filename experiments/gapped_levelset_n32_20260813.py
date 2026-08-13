#!/usr/bin/env python3
r"""THE GAPPED-LEVEL-SET TEST AT n = 32.

GAPSHAPE sec 5 registered this: at n = 16, p = 97/193, the only gap shapes with
accidentals were those whose LEVEL SET SKIPS a level ({0,2}, {0,3}), while
consecutive level sets ({0,1} -- the genuine interval) had none.  On counts of
0/32/128 that was a hypothesis, not a finding.  At n = 32 the annealed
background is ~10^5 instead of ~10, so the question is decidable.

METHOD.
  N(K) by meet-in-the-middle over the two 16-element halves of mu_32: for each
  half enumerate all 2^16 subsets, record the |K|-tuple of partial moments mod
  p, then match low against -high.  Cost is independent of which K.

  char0(T) by a TREE DP.  Level-t symmetry of v_t says: writing positions as
  residues mod 2^d (a binary tree of depth b), every node at DEPTH d = b-1-t
  splits its count EVENLY between its two children.  So with
  D = {b-1-t : t in T},
      f_b(0) = f_b(1) = 1,
      f_d(c) = sum_{c1+c2=c} f_{d+1}(c1) f_{d+1}(c2)     for d not in D,
      f_d(2c') = f_{d+1}(c')^2                            for d in D,
      char0 = sum_c f_0(c).
  (Verified against the n = 16 exhaustive values 256, 16, 36 for T = {0},
  {0,1}, {0,2} before use.)

VALIDATION.  Two exact counts from the earlier tower census are reproduced:
N(K={1}) and N(K={1,2}) at n = 32, p = 12289, which were 406783 and 383
EXCLUDING the empty set.

PRE-REGISTERED.  If the n = 16 pattern is real, level sets with a gap (e.g.
{0,2}) should show a markedly larger accidental/annealed ratio than consecutive
ones ({0,1}) at the same |K|.  I am doubtful -- BALLPLUS explained accidental
ratios by the multiplicity WEIGHTS at each level, which depend on the profile
but have nothing to say about gaps between levels -- so I expect the ratios to
track the deepest level present, not the gappiness.
"""
import math
from array import array
from collections import Counter, defaultdict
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
    """For every subset of `positions`, the tuple of p_k mod p, as arrays."""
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
    """Exact #{A subset mu_n : p_k(A) = 0 for all k in K}, INCLUDING A = empty."""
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
    """#{A : v_t symmetric for all t in T} via the tree DP."""
    b = n.bit_length() - 1
    D = {b - 1 - t for t in T}
    f = [1, 1]                       # depth b: a single leaf, count 0 or 1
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


def levels(K):
    return tuple(sorted({(k & -k).bit_length() - 1 for k in K}))


def profile(K, b):
    c = Counter((k & -k).bit_length() - 1 for k in K)
    return tuple(c.get(t, 0) for t in range(b))


def gappy(T):
    return T[-1] - T[0] + 1 != len(T)


def main():
    n, b = 32, 5
    print("=" * 108)
    print("THE GAPPED-LEVEL-SET TEST AT n = 32")
    print("=" * 108)

    # --- char0 DP validated against the n = 16 exhaustive values
    checks = {(0,): 256, (0, 1): 16, (0, 2): 36, (0, 3): 70, (1,): 1296, (2,): 4900}
    bad = [(T, char0(16, T), v) for T, v in checks.items() if char0(16, T) != v]
    print(f"  char0 tree DP vs the n=16 exhaustive census: "
          f"{'MATCHES all ' + str(len(checks)) if not bad else 'MISMATCH ' + str(bad)}")

    # --- MITM validated against the earlier tower census (which excluded A = empty)
    v1 = count_K(32, 12289, (1,)) - 1
    v2 = count_K(32, 12289, (1, 2)) - 1
    print(f"  MITM vs tower census at p=12289: N({{1}}) = {v1} (expect 406783), "
          f"N({{1,2}}) = {v2} (expect 383)  "
          f"{'MATCH' if (v1, v2) == (406783, 383) else 'MISMATCH'}")

    # --- THE BASELINE QUESTION.  (2^n - char0)/p^|K| assumes every condition costs a
    # factor p.  Deep-level conditions are (nearly) char-0 FORCED: they cost a
    # combinatorial density instead, and char0({t})/2^n >> 1/p for deep t.  So that
    # baseline under-predicts exactly for shapes containing a deep level -- which are
    # exactly the "gapped" ones.  The assumption-free null is the level-independence
    # law (FLATWEIGHT sec 2): the conditions should be INDEPENDENT EVENTS, so
    #     corr := N(K) * (2^n)^{|K|-1} / prod_{k in K} N({k})   should be 1.
    for size in (2, 3):
        byprof = defaultdict(list)
        for K in combinations(range(1, n), size):
            byprof[profile(K, b)].append(K)
        for p in (97, 193, 641):
            if (p - 1) % n:
                continue
            single = {k: count_K(n, p, (k,)) for k in range(1, n)}
            tot = 2 ** n
            print(f"\n  |K| = {size},  p = {p}")
            print(f"    single-frequency marginals N({{k}})/2^n by level: " + ", ".join(
                f"t={t}: {single[1 << t] / tot:.5f}" for t in range(b)))
            print(f"    (1/p = {1/p:.5f}: levels whose marginal exceeds this are"
                  f" char-0 dominated, NOT costing a factor p)")
            print(f"    {'levels T':>12} {'gap?':>5} {'profile':>16}"
                  f" {'N(K) range over shapes':>26} {'old acc/ann':>12} {'corr (indep)':>13}")
            rows = []
            for prof in sorted(byprof, key=lambda z: tuple(-x for x in z)):
                Ks = byprof[prof][:4]
                T = levels(Ks[0])
                c0 = char0(n, T)
                vals = [count_K(n, p, K) for K in Ks]
                ann = (tot - c0) / p ** size
                old = sum((v - c0) / ann for v in vals) / len(vals)
                corr = sum(v * tot ** (size - 1) /
                           math.prod(single[k] for k in K)
                           for v, K in zip(vals, Ks)) / len(vals)
                rows.append((T, gappy(T), prof, min(vals), max(vals), old, corr))
            for T, g, prof, vmin, vmax, old, corr in rows:
                rng = f"{vmin:,}" if vmin == vmax else f"{vmin:,} .. {vmax:,}"
                print(f"    {str(T):>12} {'YES' if g else '-':>5} {str(prof):>16}"
                      f" {rng:>26} {old:>12.3f} {corr:>13.4f}")
            gp = [r for r in rows if r[1]]
            cn = [r for r in rows if not r[1]]
            if gp and cn:
                print(f"    OLD baseline  -- gapped {sum(r[5] for r in gp)/len(gp):>8.3f}"
                      f"   consecutive {sum(r[5] for r in cn)/len(cn):>8.3f}"
                      f"   ratio {(sum(r[5] for r in gp)/len(gp))/(sum(r[5] for r in cn)/len(cn)):>7.1f}x")
                print(f"    INDEPENDENCE  -- gapped {sum(r[6] for r in gp)/len(gp):>8.4f}"
                      f"   consecutive {sum(r[6] for r in cn)/len(cn):>8.4f}"
                      f"   ratio {(sum(r[6] for r in gp)/len(gp))/(sum(r[6] for r in cn)/len(cn)):>7.2f}x")


if __name__ == "__main__":
    main()
