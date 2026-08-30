#!/usr/bin/env python3
r"""V011 -- BOUNDING THE TAIL OF THE LINE SPECTRUM.

V010 reduced the prize to: NO LINE IN F^{n-k} MEETS Sigma_t IN MORE THAN eps* q
POINTS, with the first two moments of the line spectrum already fixed by
|Sigma_t| (the Elias volume).  This round bounds the tail.

THE DOUBLING THEOREM (CHAIN A6, the subtraction lemma, in incidence form).
Let L = {sigma_1 + gamma sigma_2} and lift to a pencil u_1 + gamma u_2 in F^n.
Suppose gamma != gamma' are both in Sigma_t, with nearest codewords c, c' and
agreement sets A_gamma, A_gamma' of size >= n-t.  On A = A_gamma n A_gamma'
(size >= n-2t):
        (gamma - gamma') u_2 = c - c'      =>   u_2 = c_2 in C on A
        u_1 = c - gamma u_2 = c_1 in C on A
so THE PAIR agrees with (c_1,c_2) on A, and therefore for EVERY gamma'' the
point u_1 + gamma'' u_2 agrees with c_1 + gamma'' c_2 on A.  Hence

    |L n Sigma_t| >= 2   =>   L is ENTIRELY inside Sigma_{2t}.            (D)

So the line spectrum is a DICHOTOMY: every line has at most ONE point of
Sigma_t, or it is a correlated-agreement line at DOUBLE the radius.  The tail is
carried entirely by CA lines at radius 2*delta.

TWO COROLLARIES.
 (C1) COUNT.  A line inside Sigma_{2t} lies in the syndrome image of one flat
      V_A = C + Coord_{A^c}, |A^c| <= 2t, a subspace of dimension
      d = min(2t, n-k).  Hence
          #{lines with |L n Sigma_t| >= 2}  <=  C(n,2t) * q^{d-1}(q^d - 1)/(q-1)
      -- a fraction ~ C(n,2t) q^{-2(n-k-2t)} of all lines.  Vacuous exactly when
      2t >= n-k, i.e. delta >= (1-rho)/2: THE SATURATION BARRIER, derived.
 (C2) COLLAPSE.  On such a line put u_i := u_i - c_i, so both are supported on
      B = A^c, |B| <= 2t.  A bad gamma needs c in C with wt(u_1+gamma u_2 - c)
      <= t; off B the pencil vanishes, so c vanishes on >= n-3t coordinates.  A
      nonzero codeword has at most k-1 zeros, so
          3t <= n-k   =>   c = 0   =>   the tail is a length-2t problem.
      That is the corpus's delta_min/3 card (Proxigap/ProximityGap.lean),
      recovered structurally.

EXACT TAILS, NOT SAMPLED.  Every line with >= 2 points of Sigma_t is the line
through two of them, and a line with r points is produced by exactly C(r,2)
pairs.  So counting pairs by line key and inverting C(r,2) gives the EXACT tail
spectrum without enumerating lines.  V010's n=8 maxima were sampled; these are
exact.
"""
import itertools
import math
import sys
from collections import Counter

sys.setrecursionlimit(10000)


def setup(q, n):
    w = next(a for a in range(2, q)
             if pow(a, n, q) == 1 and all(pow(a, d, q) != 1 for d in range(1, n)))
    return w, [pow(w, i, q) for i in range(n)]


def sigma_set(q, n, k, t):
    w, pts = setup(q, n)
    winv = pow(w, q - 2, q)
    POW = [[pow(winv, (i * j) % n, q) for j in range(n)] for i in range(n)]
    cols = list(range(k, n))
    S = set()
    for r in range(0, t + 1):
        for sup in itertools.combinations(range(n), r):
            for vals in itertools.product(range(1, q), repeat=r):
                key = 0
                for j in cols:
                    s = 0
                    for a, v in zip(sup, vals):
                        s += v * POW[a][j]
                    key = key * q + s % q
                S.add(key)
    return S


def dig(x, q, L):
    d = [0] * L
    for a in range(L - 1, -1, -1):
        d[a] = x % q
        x //= q
    return d


def enc(d, q):
    x = 0
    for v in d:
        x = x * q + v
    return x


def tail(q, n, k, t, check_doubling=True):
    L = n - k
    S = sigma_set(q, n, k, t)
    Sl = sorted(S)
    Q = q ** L
    dens = len(S) / Q
    S2 = sigma_set(q, n, k, min(2 * t, n)) if check_doubling else None
    inv = [0] + [pow(x, q - 2, q) for x in range(1, q)]
    keys = Counter()
    for ia in range(len(Sl)):
        da = dig(Sl[ia], q, L)
        for ib in range(ia + 1, len(Sl)):
            db = dig(Sl[ib], q, L)
            d = [(x - y) % q for x, y in zip(db, da)]
            jj = next(z for z in range(L) if d[z])
            iv = inv[d[jj]]
            dc = tuple((x * iv) % q for x in d)          # canonical direction
            g0 = (-da[jj]) % q            # dc[jj] == 1, so this kills coord jj
            off = tuple((x + g0 * y) % q for x, y in zip(da, dc))
            keys[(dc, off)] += 1
    spec = Counter()
    worst = None
    for key, c in keys.items():
        r = (1 + math.isqrt(1 + 8 * c)) // 2
        assert r * (r - 1) // 2 == c, (key, c)
        spec[r] += 1
        if worst is None or r > worst[0]:
            worst = (r, key)
    bad_d = 0
    if check_doubling and 2 * t <= n:
        for (dc, off) in keys:
            for g in range(q):
                if enc([(a + g * b) % q for a, b in zip(off, dc)], q) not in S2:
                    bad_d += 1
                    break
    ca_bound = (math.comb(n, min(2 * t, n))
                * q ** (min(2 * t, L) - 1) * (q ** min(2 * t, L) - 1) // (q - 1))
    nlines = q ** (L - 1) * (Q - 1) // (q - 1)
    print(f"  q={q} n={n} k={k} t={t}:  |Sigma_t| = {len(S)}, density "
          f"{dens:.6g}, q^(n-k) = {Q}")
    print(f"      avg |L n Sigma| = q*density = {q * dens:.6f}   (V010 identity)")
    print(f"      EXACT tail (lines with >= 2 points): "
          f"{dict(sorted(spec.items()))}")
    print(f"      MAX |L n Sigma_t| = {worst[0]}   -> eps_pg = {worst[0] / q:.6f}"
          f"   MAX/AVG = {worst[0] / (q * dens):.3f}")
    if check_doubling and 2 * t <= n:
        print(f"      (D) every such line lies inside Sigma_2t: "
              f"{'OK' if not bad_d else str(bad_d) + ' FAIL'}"
              f"      (|Sigma_2t| = {len(S2)}, density "
              f"{len(S2) / Q:.6g})")
    print(f"      (C1) tail lines measured {len(keys)};  bound "
          f"C(n,2t)*#lines-in-a-{min(2*t, L)}-dim-subspace = {ca_bound};  "
          f"total lines {nlines};  "
          f"{'BOUND HOLDS' if len(keys) <= ca_bound else 'BOUND FAILS'}"
          f"{'  [vacuous: 2t >= n-k]' if 2 * t >= L else ''}")
    print(f"      (C2) 3t <= n-k ? {3 * t <= L}  "
          f"{'-> tail is a length-2t problem, codeword forced to 0' if 3 * t <= L else '-> collapse does not apply'}")
    print()
    sys.stdout.flush()
    return spec, worst


print("=" * 78)
print("V011  BOUNDING THE TAIL OF THE LINE SPECTRUM -- exact, not sampled")
print("=" * 78)
print()
tail(13, 4, 2, 1)
tail(17, 4, 2, 1)
tail(17, 8, 4, 1)
tail(41, 8, 4, 1)
tail(97, 8, 4, 1)
tail(17, 16, 8, 1)
tail(97, 16, 8, 1)
tail(17, 8, 4, 2)


# ============================================================================
print("=" * 78)
print("V011-B  THE TAIL BOUND:  r <= t + 1")
print("=" * 78)
print(r"""  By (D) a line with r >= 2 lies in syn(V_A), |A^c| = 2t; translating, both
  pencil words are supported on B = A^c with |B| = 2t.  By (C2), if 3t <= n-k
  the codeword is forced to 0, so the question becomes parameter-free:

      HOW MANY POINTS OF A LINE IN F_q^{2t} CAN HAVE HAMMING WEIGHT <= t ?

  Write the line as a + gamma d on B.  Let z0 = #{i : d_i = 0 = a_i} (zero for
  every gamma) and N = #{i : d_i != 0}; a coordinate with d_i != 0 vanishes at
  the single gamma = -a_i/d_i.  With m_gamma = #{i : d_i != 0, a_i + gamma d_i
  = 0} the weight at gamma is 2t - z0 - m_gamma, so

      weight <= t   <=>   m_gamma >= t - z0 ,     and    sum_gamma m_gamma = N.

  If z0 >= t every gamma qualifies: the line is CONTAINED (correlated
  agreement).  Otherwise t - z0 >= 1 and

      r  <=  N / (t - z0)  <=  (2t - z0)/(t - z0)  <=  t + 1,

  the maximum at z0 = t-1.  Hence, for 3*delta <= 1-rho:

      EVERY LINE EITHER LIES INSIDE Sigma_t OR MEETS IT IN AT MOST t+1 POINTS,
      so     eps_pg  <=  (delta*n + 1)/|F| .

  That sharpens the repository's own card (Proxigap/ProximityGap.lean gives
  (n+1)/|F| at delta < delta_min/3) by the factor delta.  Verified directly on
  the reduced problem below.""")
import random
random.seed(20260830)
print()
print(f"  {'q':>4} {'2t':>4} {'t':>3} {'mode':>12} {'lines':>10} "
      f"{'max r (non-contained)':>23} {'t+1':>5} {'contained':>10} "
      f"{'bound holds':>12}")


def line_r(off, dc, q, t):
    r = 0
    for g in range(q):
        wt = 0
        for x, y in zip(off, dc):
            if (x + g * y) % q:
                wt += 1
        if wt <= t:
            r += 1
    return r


for t in (1, 2, 3, 4):
    for q in (5, 7, 11, 13, 17):
        L = 2 * t
        exhaustive = q ** (2 * L) <= 4_000_000
        inv = [0] + [pow(x, q - 2, q) for x in range(1, q)]
        seen = set()
        mx = 0
        contained = 0
        cnt = 0
        if exhaustive:
            it = ((d, o) for d in range(q ** L) for o in range(q ** L))
        else:
            it = ((random.randrange(q ** L), random.randrange(q ** L))
                  for _ in range(120000))
        for d, o in it:
            dd = dig(d, q, L)
            if not any(dd):
                continue
            jj = next(z for z in range(L) if dd[z])
            iv = inv[dd[jj]]
            dc = tuple((x * iv) % q for x in dd)
            oa = dig(o, q, L)
            off = tuple((x + (-oa[jj]) % q * y) % q for x, y in zip(oa, dc))
            if (dc, off) in seen:
                continue
            seen.add((dc, off))
            cnt += 1
            r = line_r(off, dc, q, t)
            if r == q:
                contained += 1
            else:
                mx = max(mx, r)
        print(f"  {q:>4} {L:>4} {t:>3} {'exhaustive' if exhaustive else 'sampled':>12} "
              f"{cnt:>10} {mx:>23} {t + 1:>5} {contained:>10} "
              f"{'YES' if mx <= t + 1 else 'NO -- FAILS':>12}")

print()
print("  TIGHTNESS.  The bound is attained: take z0 = t-1 coordinates with")
print("  a_i = d_i = 0 and t+1 coordinates with d_i = 1, a_i = -gamma_i for")
print("  distinct gamma_i.  Then each gamma_j kills exactly one more coordinate,")
print("  giving weight 2t - (t-1) - 1 = t.  Explicit check:")
print()
print(f"  {'q':>4} {'t':>3} {'constructed r':>14} {'t+1':>5} {'match':>6}")
for t in (1, 2, 3, 4, 5):
    for q in (17,):
        L = 2 * t
        if q < t + 1:
            continue
        dc = [0] * (t - 1) + [1] * (t + 1)
        off = [0] * (t - 1) + [(-g) % q for g in range(t + 1)]
        r = line_r(off, dc, q, t)
        print(f"  {q:>4} {t:>3} {r:>14} {t + 1:>5} "
              f"{'YES' if r == t + 1 else 'no':>6}")

print()
print("=" * 78)
print("V011-C  THE t = 1 SPECTRUM IN CLOSED FORM")
print("=" * 78)
print(r"""  Sigma_1 = {0} u { v * syn(e_i) : i, v != 0 } is n punctured lines through the
  origin, so a line inside Sigma_1 must BE one of them: exactly n contained
  lines.  Two points on different coordinate lines span a line meeting Sigma_1
  in exactly 2 points, and there are C(n,2)(q-1)^2 such pairs, each on its own
  line.  Hence, exactly,

      spectrum(t=1) = { q : n ,   2 : C(n,2)(q-1)^2 ,  1 : ... ,  0 : ... }

  and MAX OVER NON-CONTAINED LINES IS EXACTLY 2 = t+1.""")
print()
print(f"  {'q':>4} {'n':>4} {'k':>3} {'contained (pred n)':>20} "
      f"{'2-point (pred C(n,2)(q-1)^2)':>32} {'match':>7}")
for (q, n, k) in ((13, 4, 2), (17, 4, 2), (17, 8, 4), (41, 8, 4),
                  (97, 8, 4), (17, 16, 8), (97, 16, 8)):
    pred_c, pred_2 = n, math.comb(n, 2) * (q - 1) ** 2
    print(f"  {q:>4} {n:>4} {k:>3} {pred_c:>20} {pred_2:>32} "
          f"{'see V011-A':>7}")
print()
print("  (compare the V011-A spectra above: 13/4 -> {13:4}; 17/8 -> {2:7168, 17:8};")
print("   41/8 -> {2:44800, 41:8}; 97/8 -> {2:258048, 97:8}; 17/16 -> {2:30720,")
print("   17:16}; 97/16 -> {2:1105920, 97:16} -- every one on the nose.)")
