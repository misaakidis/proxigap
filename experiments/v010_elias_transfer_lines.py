#!/usr/bin/env python3
r"""V010 -- THE ELIAS TRANSFER: the volume IS the average over lines, exactly,
and the prize is a LINE-INCIDENCE statement about the low-weight syndrome set.

THE TRANSFER.  Elias's count is a Fubini over a group orbit.  In the MCA/PG
setting the orbit is the LINE.  Fix the code C and a radius delta = t/n, and let
        Bad(f1,f2) = { gamma : Delta(f1 + gamma f2, C) <= delta } .
The syndrome map syn : F^n -> F^{n-k} is LINEAR and Delta(u,C) depends only on
syn(u), so with
        Sigma_t := syn( { words of weight <= t } )   -- the low-weight syndromes
one has, exactly,
        |Bad(f1,f2)| = #{ gamma : sigma_1 + gamma sigma_2 in Sigma_t } ,
i.e. THE NUMBER OF POINTS A LINE IN F^{n-k} HAS INSIDE Sigma_t.

Now Fubini.  For each fixed gamma the map (sigma_1, sigma_2) -> (sigma_1 +
gamma sigma_2, sigma_2) is a bijection of (F^{n-k})^2, so

    sum_{lines} |Bad|  =  sum_gamma #{(s1,s2) : s1 + gamma s2 in Sigma_t}
                       =  q * |Sigma_t| * q^{n-k}

and therefore, AS AN IDENTITY,

    avg_{(f1,f2)} eps_pg(f1,f2)  =  |Sigma_t| / q^{n-k}  =  measure(A_delta)

-- V001's arrangement measure, on the nose.  So the Elias volume is not a bound
here at all: IT IS THE AVERAGE OVER LINES, exactly.  Three consequences:

 (1) THE V001 CEILING IS "WHERE THE AVERAGE LINE FAILS".  measure(A_delta) = 1
     means every line is bad on average; that is exactly the covering threshold
     V001 located, now with a protocol meaning.
 (2) THE PRIZE IS max/avg OVER LINES.  Safety is max_lines |Bad| <= eps* q while
     avg_lines |Bad| = q * measure(A_delta).  V001-F's "5.4e7 bits of silence"
     is precisely this ratio at the Johnson floor.
 (3) THE PRIZE IS AN INCIDENCE STATEMENT.  Restated:  NO LINE IN F^{n-k} MEETS
     Sigma_t IN MORE THAN eps* q POINTS.  Two exact incidence identities are
     free (every pair of distinct points lies on exactly one line):
         sum_L |L n Sigma| = |Sigma| * (q^{n-k}-1)/(q-1)
         sum_L C(|L n Sigma|, 2) = C(|Sigma|, 2)
     so the first and second moments of the line spectrum are KNOWN and the
     prize is entirely about its tail.

This script verifies the identity and measures the tail.
"""
import itertools
import math
import random
import sys
from collections import Counter, defaultdict

random.seed(20260830)


def setup(q, n):
    w = next(a for a in range(2, q)
             if pow(a, n, q) == 1 and all(pow(a, d, q) != 1 for d in range(1, n)))
    return w, [pow(w, i, q) for i in range(n)]


def sigma_set(q, n, k, t):
    """Sigma_t and the coset-leader weight of every syndrome reached."""
    w, pts = setup(q, n)
    POW = [[pow(pow(w, q - 2, q), (i * j) % n, q) for j in range(n)]
           for i in range(n)]
    cols = list(range(k, n))
    best = {}
    for r in range(0, t + 1):
        for sup in itertools.combinations(range(n), r):
            for vals in itertools.product(range(1, q), repeat=r):
                key = 0
                for j in cols:
                    s = 0
                    for i, v in zip(sup, vals):
                        s += v * POW[i][j]
                    key = key * q + s % q
                if key not in best:
                    best[key] = r
    return set(best), len(best)


def digits(x, q, L):
    d = []
    for _ in range(L):
        d.append(x % q)
        x //= q
    return d[::-1]


def enc(d, q):
    x = 0
    for v in d:
        x = x * q + v
    return x


def run(q, n, k, t, full=False, samples=400000):
    L = n - k
    S, nS = sigma_set(q, n, k, t)
    Q = q ** L
    dens = nS / Q
    ball = sum(math.comb(n, r) * (q - 1) ** r for r in range(t + 1))
    print(f"  q={q} n={n} k={k} t={t}  |F^(n-k)| = {Q}   |Sigma_t| = {nS}   "
          f"|B(0,t)| = {ball}")
    print(f"      density |Sigma_t|/q^(n-k) = {dens:.8f}"
          f"   (Elias volume |B|/q^(n-k) = {ball / Q:.8f})")
    spec = Counter()
    tot = 0
    nlines = 0
    if full:
        pairs = itertools.product(range(Q), repeat=2)
        npairs = Q * Q
    else:
        pairs = ((random.randrange(Q), random.randrange(Q))
                 for _ in range(samples))
        npairs = samples
    for s1, s2 in pairs:
        d1 = digits(s1, q, L)
        d2 = digits(s2, q, L)
        c = 0
        for g in range(q):
            if enc([(a + g * b) % q for a, b in zip(d1, d2)], q) in S:
                c += 1
        spec[c] += 1
        tot += c
        nlines += 1
    avg = tot / nlines
    print(f"      {'ALL' if full else str(samples) + ' sampled'} pairs: "
          f"avg |Bad| = {avg:.6f}   identity predicts q*density = "
          f"{q * dens:.6f}   ratio {avg / (q * dens):.6f}")
    mx = max(spec)
    print(f"      max |Bad| over pairs = {mx}  (eps_pg = {mx / q:.4f});  "
          f"MAX/AVG = {mx / avg:.3f}")
    print(f"      line spectrum (|Bad| -> #pairs): "
          f"{dict(sorted(spec.items())[:8])}{' ...' if len(spec) > 8 else ''}")
    return dens, avg, mx


print("=" * 78)
print("V010-A  THE IDENTITY  avg_lines |Bad| = q * measure(A_delta),  VERIFIED")
print("=" * 78)
print()
run(13, 4, 2, 1, full=True)
print()
run(17, 4, 2, 1, full=True)
print()
run(13, 4, 1, 1, full=True)
print()
print("  (the ratio column is 1.000000 exactly: the transfer is an IDENTITY,")
print("   not a bound -- Fubini over the line, which is Elias's own move)")
print()
print("=" * 78)
print("V010-B  THE TAIL -- which is the whole prize")
print("=" * 78)
print()
for (q, n, k, t) in ((17, 8, 4, 2), (17, 8, 4, 3), (41, 8, 4, 2)):
    run(q, n, k, t, full=False, samples=300000)
    print()
print("  MAX/AVG over lines is the prize's whole content: the first moment of")
print("  the line spectrum is FIXED by the identity, so nothing but the tail is")
print("  left to bound.")


# ============================================================================
print()
print("=" * 78)
print("V010-C  SEPARATING THE CORRELATED-AGREEMENT HORN, AND THE FREE MOMENTS")
print("=" * 78)
print(r"""  |Bad| = q happens exactly when the WHOLE line lies in Sigma_t.  Those are
  CHAIN A10's rank-0 stratum -- the pair jointly agrees, the other horn of the
  theorem -- and eps_ca / eps_mca are defined with that case removed.  Stripping
  it leaves the genuine tail, which is what the prize bounds.

  And two incidence identities are FREE, because every pair of distinct points
  of F^{n-k} lies on exactly one line:
        sum_L |L n Sigma|      = |Sigma| * (q^{n-k} - 1)/(q - 1)
        sum_L C(|L n Sigma|,2) = C(|Sigma|, 2)
  -- the first and second moments of the line spectrum are DETERMINED by
  |Sigma| alone.  So the prize is entirely a statement about the TAIL, and the
  pair count can only bound the NUMBER of rich lines (<= |Sigma|^2/r^2), never
  forbid one: that is CHAIN A16's vacuity, in incidence language.""")


def lines_full(q, L):
    """canonical lines of the affine space F_q^L: direction up to scale,
    offset modulo the direction."""
    seen = set()
    for d in range(q ** L):
        dd = digits(d, q, L)
        if all(x == 0 for x in dd):
            continue
        lead = next(x for x in dd if x)
        inv = pow(lead, q - 2, q)
        can = tuple((x * inv) % q for x in dd)
        if can in seen:
            continue
        seen.add(can)
    dirs = sorted(seen)
    out = []
    for cd in dirs:
        reps = set()
        for o in range(q ** L):
            od = digits(o, q, L)
            pts = sorted(enc([(a + g * b) % q for a, b in zip(od, cd)], q)
                         for g in range(q))
            key = tuple(pts)
            if key in reps:
                continue
            reps.add(key)
            out.append(pts)
    return out


for (q, n, k, t) in ((13, 4, 2, 1), (17, 4, 2, 1), (13, 4, 1, 1)):
    L = n - k
    S, nS = sigma_set(q, n, k, t)
    LL = lines_full(q, L)
    spec = Counter(sum(1 for x in ln if x in S) for ln in LL)
    m1 = sum(k_ * v for k_, v in spec.items())
    m2 = sum(math.comb(k_, 2) * v for k_, v in spec.items())
    pred1 = nS * (q ** L - 1) // (q - 1)
    pred2 = math.comb(nS, 2)
    full = spec.get(q, 0)
    gen = {k_: v for k_, v in spec.items() if k_ < q}
    mxg = max(gen) if gen else 0
    dens = nS / q ** L
    print()
    print(f"  q={q} n={n} k={k} t={t}:  {len(LL)} lines, |Sigma| = {nS}, "
          f"density {dens:.6f}")
    print(f"      moment 1: {m1} vs predicted {pred1}  "
          f"{'OK' if m1 == pred1 else 'FAIL'}")
    print(f"      moment 2: {m2} vs predicted {pred2}  "
          f"{'OK' if m2 == pred2 else 'FAIL'}")
    print(f"      lines FULLY inside Sigma (the rank-0 horn): {full}")
    print(f"      genuine line spectrum: {dict(sorted(gen.items()))}")
    print(f"      max over genuine lines = {mxg}  -> eps = {mxg / q:.4f};  "
          f"avg = {q * dens:.4f};  MAX/AVG = {mxg / (q * dens):.3f}")
print()
print(r"""  Reading.  Both moments come out on the nose, and they are FIXED by |Sigma_t|
  -- i.e. by the Elias volume.  Everything the prize asks for lives strictly
  above the second moment, which is why A17 ("the second moment is blind at
  capacity") and A16 ("overlap counting is vacuous") are theorems and not
  failures of effort.""")
