#!/usr/bin/env python3
r"""V006 -- THE FIBRE CONCENTRATION: what absorbs the volume, and does it scale?

V005-E found the certificate's fibre spectrum at n=32, rho=3/4, j*=3 to be
    size : 2    4   6   8  378
    count: 176 272  48   8    8
-- eight values carrying fibre 378 while everything else carries 2..8.  This
round asks what those eight are, how much of the volume they absorb, and
whether the concentration survives growing n.

FIRST, A THEOREM THAT ORGANIZES THE SPECTRUM.  CHAIN B7: cert(zeta T) =
zeta^{j+a-1} cert(T).  So for any zeta in mu_n, T -> zeta T is a BIJECTION
    cert^{-1}(gamma)  ->  cert^{-1}(zeta^{j+a-1} gamma) ,
hence THE FIBRE IS CONSTANT ON mu_{n/g}-ORBITS OF VALUES, g = gcd(j+a-1, n).
Consequently, with r = n/g the orbit length,
    |Bad_j| = r * #orbits ,      |F_j| = r * sum_orbits fibre(orbit) ,
so every multiplicity in the spectrum above must be a multiple of r (176, 272,
48, 8, 8 are all multiples of r = 8 -- and 8 outliers is exactly ONE ORBIT).

The prize, in these coordinates, is: BOUND THE NUMBER OF GRAIN ORBITS OF
CERTIFICATE VALUES.  Safety needs r * #orbits <= 2^A.
"""
import itertools
import math
import sys
import time
from collections import Counter, defaultdict


def bigprime(n, floor_):
    c = floor_ + (-floor_) % n + 1
    while True:
        if c > 2 and all(c % d for d in range(2, int(c ** .5) + 1)):
            return c
        c += n


def setup(p, n):
    w = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)))
    return w, [pow(w, i, p) for i in range(n)]


def carry_grade(T, h):
    """t = |U|/2 with U the unpaired points (CHAIN B13)."""
    S = set(T)
    u = sum(1 for i in T if (i + h) % (2 * h) not in S)
    return u // 2


def run(n, m, jlist=None, verbose=True):
    kappa = n - m - 2
    h = n // 2
    Xi0 = math.comb(h, m // 2)
    p = bigprime(n, 120 * Xi0)
    w, pts = setup(p, n)
    jmax = m - 1
    t0 = time.time()
    # one pass: for each T collect (e_j, e_{j+1}) for all j
    fam = defaultdict(list)
    for T in itertools.combinations(range(n), m):
        e = [0] * (m + 1)
        e[0] = 1
        for i in T:
            v = pts[i]
            for q in range(m, 0, -1):
                e[q] = (e[q] + v * e[q - 1]) % p
        for j in range(1, jmax + 1):
            if e[j] == 0:
                fam[j].append((T, (-1) ** j * e[j + 1] % p))
    print()
    print("=" * 78)
    print(f"  n = {n}, m = {m}, kappa = {kappa}, rho = {kappa}/{n} = "
          f"{kappa / n:.4f}, h = {h}, p = {p}")
    print(f"  C(n,m) = {math.comb(n, m)},  Xi0 = C({h},{m // 2}) = {Xi0}"
          f"   [{time.time() - t0:.1f}s]")
    print("=" * 78)
    print(f"  {'j':>3} {'g':>3} {'r=n/g':>6} {'|F_j|':>9} {'|Bad_j|':>8} "
          f"{'#orbits':>8} {'max orbit fibre':>16} {'vol in max':>11} "
          f"{'orbit fibre spectrum':>34}")
    out = []
    for j in sorted(fam):
        mem = fam[j]
        if not mem:
            continue
        g = math.gcd(j + 1, n)
        r = n // g
        byval = Counter(v for _, v in mem)
        # group values into mu_r orbits: gamma ~ zeta^{j+1} gamma
        mult = pts[(j + 1) % n]
        seen, orbits = set(), []
        for v in byval:
            if v in seen:
                continue
            orb, cur = [], v
            for _ in range(n):
                if cur in seen:
                    break
                seen.add(cur)
                orb.append(cur)
                cur = cur * mult % p
            orbits.append(orb)
        fibres = Counter()
        for orb in orbits:
            fs = set(byval[v] for v in orb)
            assert len(fs) == 1, "fibre not constant on a grain orbit"
            fibres[fs.pop()] += 1
        mx = max(fibres)
        volmax = mx * len(orbits[0]) if False else mx * max(
            len(o) for o in orbits if byval[o[0]] == mx)
        out.append((j, g, r, len(mem), len(byval), len(orbits), fibres, volmax))
        spec = dict(sorted(fibres.items()))
        s = str(spec)
        print(f"  {j:>3} {g:>3} {r:>6} {len(mem):>9} {len(byval):>8} "
              f"{len(orbits):>8} {mx:>16} {volmax / len(mem):>10.1%} "
              f"{s[:34]:>34}")
    return out, fam, p, pts, Xi0


print("=" * 78)
print("V006-A  THE FIBRE IS CONSTANT ON GRAIN ORBITS  (asserted every row)")
print("=" * 78)
print("  The assert inside the loop IS the theorem: if any grain orbit carried")
print("  two different fibre sizes the run would abort.")

RES = {}
for (n, m) in ((16, 4), (32, 4), (64, 4), (16, 6), (32, 6)):
    RES[(n, m)] = run(n, m)
    sys.stdout.flush()

print()
print("=" * 78)
print("V006-B  DOES THE CONCENTRATION SCALE?   fixed m, growing n")
print("=" * 78)
print(f"  {'m':>3} {'n':>4} {'j*':>3} {'r':>4} {'|F|':>10} {'|Bad|':>8} "
      f"{'#orbits':>8} {'max fibre':>10} {'vol in max orbit':>17} "
      f"{'#orbits w/ fibre<=4':>20}")
for (n, m), (out, fam, p, pts, Xi0) in sorted(RES.items(), key=lambda x: (x[0][1], x[0][0])):
    if not out:
        continue
    j, g, r, F, B, nor, fib, volmax = max(out, key=lambda z: z[4])
    thin = sum(c for f, c in fib.items() if f <= 4)
    print(f"  {m:>3} {n:>4} {j:>3} {r:>4} {F:>10} {B:>8} {nor:>8} "
          f"{max(fib):>10} {volmax / F:>16.1%} {thin:>20}")


# ============================================================================
print()
print("=" * 78)
print("V006-C  WHAT THE CONCENTRATION IS FOR: it absorbs the family excess")
print("=" * 78)
print(r"""  CHAIN's budget worry is the FAMILY EXCESS over the crystal, |F_j| / Xi0.
  CHAIN B23's measured law is that the IMAGE tracks the enumerator anyway.
  Those two facts are the same fact, and this is the mechanism: the excess is
  absorbed by the fibre concentration.""")
print()
print(f"  {'m':>3} {'n':>4} {'rho':>7} {'j':>3} {'Xi0':>7} {'|F_j|':>9} "
      f"{'excess |F|/Xi0':>15} {'|Bad_j|':>8} {'|Bad|/Xi0':>10} "
      f"{'vol in top orbit':>17}")
for (n, m), (out, fam, p, pts, Xi0) in sorted(RES.items(),
                                              key=lambda x: (x[0][1], x[0][0])):
    for (j, g, r, F, B, nor, fib, volmax) in out:
        print(f"  {m:>3} {n:>4} {(n - m - 2) / n:>7.4f} {j:>3} {Xi0:>7} "
              f"{F:>9} {F / Xi0:>15.3f}x {B:>8} {B / Xi0:>10.3f}x "
              f"{volmax / F:>16.1%}")
print()
print("  Wherever the family excess is large the image is BELOW the enumerator:")
print("  the two columns move in opposite directions.  That is K6's mechanism,")
print("  measured -- and it says the excess is not the thing to bound.")

print()
print("=" * 78)
print("V006-D  TWO EXACT ENDPOINTS OF THE PENCIL RANGE")
print("=" * 78)
print(r"""  j = m-1 (the TOP pencil).  cert = (-1)^{m-1} e_m(T) = the PRODUCT of the
  error support, which is a product of n-th roots of unity, hence lies in mu_n.
  So |Bad_{m-1}| <= n unconditionally -- the top pencil is safe for free.
  Measured: one grain orbit, |Bad| = 8 (n=16), 16 (n=32), and the image is
  contained in mu_n.

  j = 1 (the BOTTOM pencil).  Measured |F_1| = Xi0 EXACTLY at every instance:
  the bottom family IS the antipodal family, with no excess at all.  At m = 4 it
  is completely solvable: T = {a,-a,b,-b}, e_1 = 0, cert = -e_2 = a^2 + b^2, so
      Bad_1 = { u + v : u != v in mu_h }
  and by the 2-power classification of vanishing sums of roots of unity the only
  coincidence is u + v = 0, on exactly h/2 pairs.  Hence, EXACTLY,
      |Bad_1| = C(h,2) - h/2 + 1 .""")
print()
print(f"  {'n':>4} {'h':>4} {'C(h,2)':>8} {'-h/2 +1':>9} {'predicted':>10} "
      f"{'measured |Bad_1|':>17} {'ok':>4}")
for (n, m), (out, fam, p, pts, Xi0) in sorted(RES.items()):
    if m != 4:
        continue
    h = n // 2
    pred = math.comb(h, 2) - h // 2 + 1
    meas = [z for z in out if z[0] == 1][0][4]
    print(f"  {n:>4} {h:>4} {math.comb(h, 2):>8} {-(h // 2) + 1:>9} "
          f"{pred:>10} {meas:>17} {'YES' if pred == meas else 'NO':>4}")

print()
print("  Check that the top-pencil image really lies in mu_n:")
for (n, m), (out, fam, p, pts, Xi0) in sorted(RES.items()):
    j = m - 1
    if j not in fam or not fam[j]:
        continue
    mu = set(pts)
    vals = set(v for _, v in fam[j])
    print(f"    n = {n:>3}, m = {m}, j = {j}:  |Bad| = {len(vals):>4},  "
          f"contained in mu_n?  "
          f"{'YES' if vals <= mu else 'NO'}   (n = {n})")


# ============================================================================
print()
print("=" * 78)
print("V006-E  THE SPLIT: certificates that are ROOTS OF UNITY carry the volume")
print("=" * 78)
print(r"""  The fat grain orbit is identified: its certificate values lie in mu_n, and
  its preimage is almost entirely CHAIN B13's carry grade t = 1 -- the DESCENT
  stratum of B17.  Since |mu_n| = n, that whole block of volume maps into at
  most n values FOR FREE.  So the image splits

        |Bad_j|  =  |Bad_j n mu_n|  +  |Bad_j off mu_n|
                    <= n  (free)       the real object

  and the second term is (volume off mu_n) / (its fibre).  Measured:""")
print()
print(f"  {'m':>3} {'n':>4} {'j':>3} {'|F_j|':>9} {'|Bad|':>7} "
      f"{'|Bad n mu_n|':>13} {'vol over mu_n':>14} {'%vol':>6} "
      f"{'|Bad off mu_n|':>14} {'fibre off mu_n':>15}")
for (n, m), (out, fam, p, pts, Xi0) in sorted(RES.items(),
                                              key=lambda x: (x[0][1], x[0][0])):
    mu = set(pts)
    for (j, g, r, F, B, nor, fib, volmax) in out:
        byval = Counter(v for _, v in fam[j])
        inmu = [v for v in byval if v in mu]
        volmu = sum(byval[v] for v in inmu)
        off = [v for v in byval if v not in mu]
        voloff = sum(byval[v] for v in off)
        fo = voloff / len(off) if off else float('nan')
        print(f"  {m:>3} {n:>4} {j:>3} {F:>9} {B:>7} {len(inmu):>13} "
              f"{volmu:>14} {volmu / F:>5.0%} {len(off):>14} {fo:>15.2f}")
print()
print(r"""  Reading.  At the middle pencil the mu_n part is a handful of values holding
  60%+ of the volume; the off-mu_n part holds the rest at a small, slowly
  growing fibre.  So the census target is not |F_j| and not |Bad_j| but

        |Bad_j off mu_n|  =  (volume off mu_n) / (fibre off mu_n)

  -- and BOTH of its factors are level-down objects: the volume off mu_n is the
  family minus its descent stratum, and the fibre off mu_n is what CHAIN K6
  calls the tie multiplicity of the length-2 mid-index window.""")
