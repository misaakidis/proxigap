#!/usr/bin/env python3
r"""V005 -- THE VOLUME OF THE CHAIN'S OBJECTS, AND VOLUME-OVER-ORBIT AS A SAFETY BOUND.

CHAIN.md A7: "cert : Wit_s(f1,f2) -> F is a partial FUNCTION, and Bad_s = im(cert).
MCA IS AN IMAGE COUNT."  So the grand MCA challenge |Bad| <= eps*|F| is, exactly,

        |Bad|  =  |Wit| / (average fibre)                                    (VOL)

-- a volume divided by an average fibre.  That is the same first-moment shape as
V001/V002, moved off the space of received words and onto the space of WITNESSES.
V002-C's exactness theorem says when such a count is EXACT: when the fibres are
the orbits of a group.  CHAIN B7 supplies exactly such a group.

THE OBJECTS (CHAIN B6, rung a, binomial line (x^{s-1+j}, x^kappa)):
    family      F_j = { T subset mu_n, |T| = m :  e_j(T) = ... = e_{j+a-2}(T) = 0 }
    certificate cert(T) = (-1)^{j+a} e_{j+a-1}(T)
    image       Bad_j = cert(F_j)                              <- the prize's object
    volume      |F_j|                                          <- CHAIN's "census"
At rung a = 2: witness iff e_j(T) = 0, cert(T) = (-1)^j e_{j+1}(T).

THE GROUP (CHAIN B7, "grain"):  cert(zeta*T) = zeta^{j+a-1} cert(T).  So for
zeta in mu_g with g = gcd(j+a-1, n), cert is INVARIANT: the mu_g-orbit of T lies
in a single fibre.  Hence

        |Bad_j|  <=  #orbits of mu_g on F_j  =  (1/g) sum_{zeta in mu_g} |Fix(zeta)|
                                                                      (BURNSIDE)

and this is a RIGOROUS SAFETY BOUND -- the volume divided by the orbit.  It is
also SELF-SIMILAR: Fix(zeta_d) = the members that are unions of mu_d-cosets, i.e.
a family one level down.  This script computes all of it exactly.

THE QUESTION V005 ANSWERS: how much of the prize's budget does volume-over-orbit
supply, and can the rest be a group at all?
"""
import itertools
import math
import sys
from collections import Counter, defaultdict


def setup(p, n):
    w = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)))
    return w, [pow(w, i, p) % p for i in range(n)]


def esym_all(vals, p, upto):
    """elementary symmetric e_0..e_upto of a list, mod p"""
    e = [0] * (upto + 1)
    e[0] = 1
    for v in vals:
        for i in range(min(upto, len(e) - 1), 0, -1):
            e[i] = (e[i] + v * e[i - 1]) % p
    return e


def families(p, n, m, jmax, pts):
    """for every j: F_j (as index-tuples) with cert values.  One pass over all T."""
    fam = defaultdict(list)
    idx = range(n)
    for T in itertools.combinations(idx, m):
        e = esym_all([pts[i] for i in T], p, jmax + 1)
        for j in range(1, jmax + 1):
            if e[j] == 0:
                fam[j].append((T, (e[j + 1] if j + 1 <= m else 0) * (-1) ** j % p))
    return fam


def rotate(T, r, n):
    return tuple(sorted((i + r) % n for i in T))


def orbit_stats(members, g, n):
    """mu_g acts by index shift n/g;  returns (#orbits, orbit-size histogram)"""
    step = n // g
    seen = set()
    sizes = []
    S = set(T for T, _ in members)
    for T, _ in members:
        if T in seen:
            continue
        orb = set()
        cur = T
        for _ in range(g):
            orb.add(cur)
            cur = rotate(cur, step, n)
        seen |= orb
        sizes.append(len(orb))
    return len(sizes), Counter(sizes)


def run(p, n, rho_num, rho_den, a=2, verbose=True):
    kappa = n * rho_num // rho_den
    m = n - kappa - a
    if m <= 0 or m % 2:
        return None
    h = n // 2
    w, pts = setup(p, n)
    jmax = m - 1
    fam = families(p, n, m, jmax, pts)
    Xi0 = math.comb(h, m // 2)
    print()
    print("=" * 78)
    print(f"  p = {p}, n = {n}, rho = {rho_num}/{rho_den}, kappa = {kappa}, "
          f"a = {a}, m = {m}, h = {h}")
    print(f"  configurations C(n,m) = {math.comb(n, m)};  "
          f"antipodal enumerator Xi0 = C({h},{m // 2}) = {Xi0};  "
          f"ladder (3^{h//2}-1)/2 = {(3 ** (h // 2) - 1) // 2}")
    print("=" * 78)
    print(f"  {'j':>3} {'g':>3} {'|F_j| (VOLUME)':>15} {'|Bad_j| (IMAGE)':>16} "
          f"{'|F|/|Bad| fibre':>16} {'|F_j|/g':>10} {'#orbits':>9} "
          f"{'Burnside ok?':>13} {'tie = fibre/g':>14}")
    rows = []
    for j in sorted(fam):
        mem = fam[j]
        if not mem:
            continue
        g = math.gcd(j + a - 1, n)
        bad = set(v for _, v in mem)
        norb, hist = orbit_stats(mem, g, n)
        fibre = len(mem) / len(bad)
        ok = "YES" if len(bad) <= norb else "VIOLATED"
        rows.append((j, g, len(mem), len(bad), fibre, norb, hist))
        print(f"  {j:>3} {g:>3} {len(mem):>15} {len(bad):>16} {fibre:>16.3f} "
              f"{len(mem) / g:>10.1f} {norb:>9} {ok:>13} {fibre / g:>14.3f}")
    if rows:
        jstar = max(rows, key=lambda r: r[3])
        print(f"  peak image at j = {jstar[0]}:  |Bad| = {jstar[3]}"
              f"   = {jstar[3] / Xi0:.4f} x Xi0"
              f"   ({math.log2(jstar[3] / Xi0):+.3f} bits over the enumerator)")
    return rows


print("=" * 78)
print("V005-A  THE OBJECTS, THEIR VOLUMES AND THEIR IMAGES  (exact, all j)")
print("=" * 78)
allrows = {}
for (p, n, rn, rd) in ((17, 8, 1, 2), (41, 8, 1, 2), (17, 8, 1, 4),
                       (17, 16, 1, 2), (97, 16, 1, 2), (17, 16, 1, 4)):
    r = run(p, n, rn, rd)
    if r:
        allrows[(p, n, rn, rd)] = r
    sys.stdout.flush()


# ============================================================================
def bigprime(n, floor_):
    c = floor_ + (-floor_) % n + 1
    while True:
        if all(c % d for d in range(2, int(c ** .5) + 1)):
            return c
        c += n


print()
print("=" * 78)
print("V005-B  NON-SATURATING INSTANCES ONLY  (need p > |Bad|, else eps_mca = 1)")
print("=" * 78)
print("  p = 17 above saturates at n = 16 (|Bad| = 17 = p: every challenge bad).")
print("  Rerunning with p chosen well above the antipodal enumerator Xi0.")
S2 = {}
for (n, rn, rd) in ((16, 1, 2), (32, 3, 4)):
    kappa = n * rn // rd
    m = n - kappa - 2
    Xi0 = math.comb(n // 2, m // 2)
    p = bigprime(n, 40 * Xi0)
    r = run(p, n, rn, rd)
    if r:
        S2[(n, rn, rd)] = (p, r, Xi0)
    sys.stdout.flush()

print()
print("=" * 78)
print("V005-C  THE FIBRE DECOMPOSITION  fibre = g (rotation) x tie (K6)")
print("=" * 78)
print("  Volume-over-orbit supplies the factor g and nothing else.  Everything")
print("  beyond it is the tie multiplicity -- CHAIN's K6.")
print()
print(f"  {'n':>4} {'rho':>6} {'p':>8} {'j*':>3} {'g':>3} {'|F_j*|':>9} "
      f"{'|Bad_j*|':>9} {'fibre':>8} {'from rotation':>14} {'from ties':>10}")
for key, (p, rows, Xi0) in sorted(S2.items()):
    n, rn, rd = key
    jstar = max(rows, key=lambda r: r[3])
    j, g, F, B, fib, norb, hist = jstar
    print(f"  {n:>4} {f'{rn}/{rd}':>6} {p:>8} {j:>3} {g:>3} {F:>9} {B:>9} "
          f"{fib:>8.3f} {g:>14} {fib / g:>10.3f}")

print()
print("=" * 78)
print("V005-D  CAN THE RESIDUAL BE A GROUP?  the fibre-size distribution")
print("=" * 78)
print(r"""  If the fibres of cert were the orbits of ANY group G acting on F_j, then
  every fibre size would divide |G| -- in particular the fibre sizes would be a
  small set of divisors of one number.  A spread-out fibre spectrum rules that
  out, and with it any exact volume-over-orbit formula for the image.""")
for key, (p, rows, Xi0) in sorted(S2.items()):
    n, rn, rd = key
    kappa = n * rn // rd
    m = n - kappa - 2
    w, pts = setup(p, n)
    fam = families(p, n, m, m - 1, pts)
    jstar = max(rows, key=lambda r: r[3])[0]
    mem = fam[jstar]
    fib = Counter()
    byval = defaultdict(int)
    for T, v in mem:
        byval[v] += 1
    for v, c in byval.items():
        fib[c] += 1
    g = math.gcd(jstar + 1, n)
    sizes = sorted(fib)
    print(f"\n  n = {n}, rho = {rn}/{rd}, p = {p}, j* = {jstar}, g = {g}")
    print(f"    distinct fibre sizes: {sizes}")
    print(f"    histogram (size: #values): "
          f"{dict(sorted(fib.items()))}")
    L = sizes[-1]
    divs = [s for s in sizes if L % s == 0]
    print(f"    all sizes divide the largest ({L})?  "
          f"{'YES' if len(divs) == len(sizes) else 'NO -- so no group action'}")
    print(f"    all sizes divisible by g = {g}?  "
          f"{'YES' if all(s % g == 0 for s in sizes) else 'NO'}")

print()
print("=" * 78)
print("V005-E  THE t = 0 (ANTIPODAL) STRATUM AT n = 32, rate 1/2 -- CHAIN B15/B23")
print("=" * 78)
print("  B15: t = 0  <=>  E_T in F[z^2]  <=>  e_j(T) = 0 for every ODD j.  Its")
print("  size is Xi0 = C(h, m/2), so it sits inside every odd family and the")
print("  family census is tight from below.  Its IMAGE is computable directly.")
n, kappa, a = 32, 16, 2
m = n - kappa - a
h = n // 2
Xi0 = math.comb(h, m // 2)
print(f"  n = {n}, kappa = {kappa}, m = {m}, h = {h}, "
      f"Xi0 = C({h},{m // 2}) = {Xi0}   (CHAIN R436 banks 11440)")
p = bigprime(n, 200 * Xi0)
w, pts = setup(p, n)
print(f"  p = {p}")
print(f"  {'j':>3} {'g':>3} {'|stratum 0|':>12} {'|cert(stratum 0)|':>18} "
      f"{'fibre':>8} {'fibre/g':>9}")
cells = [(i, i + h) for i in range(h)]
for j in (1, 3, 5, 7, 9, 11, 13):
    vals = Counter()
    for chosen in itertools.combinations(range(h), m // 2):
        T = []
        for c in chosen:
            T += [cells[c][0], cells[c][1]]
        e = esym_all([pts[i] for i in T], p, j + 1)
        assert e[j] == 0, "B15 says every odd j vanishes on t=0"
        vals[(-1) ** j * e[j + 1] % p] += 1
    g = math.gcd(j + 1, n)
    tot = sum(vals.values())
    print(f"  {j:>3} {g:>3} {tot:>12} {len(vals):>18} "
          f"{tot / len(vals):>8.3f} {tot / len(vals) / g:>9.3f}")
print("  (the assert is B15 itself, machine-checked on every one of the "
      f"{Xi0} antipodal configurations, for every odd j)")


# ============================================================================
print()
print("=" * 78)
print("V005-F  WHY VOLUME-OVER-ORBIT GAINS NOTHING WHERE THE VOLUME LIVES")
print("=" * 78)
print(r"""  For ODD j the group is mu_g with g = gcd(j+1, n), and g is EVEN, so
  -1 = zeta_2 lies in mu_g.  Its fixed-point set is exactly the set of
  antipodally-closed configurations -- which is CHAIN B15's t = 0 stratum, the
  antipodal family Xi0, and by B15 that stratum is CONTAINED IN every odd
  family.  So the element of the group that was supposed to supply the fibre
  acts TRIVIALLY on the stratum that supplies the volume, and Burnside

        #orbits = (1/g) sum_{zeta in mu_g} |Fix(zeta)|  >=  (|F_j| + Xi0)/g

  degrades to |F_j| exactly when the family is dominated by its antipodal
  stratum.  Measured, as the Burnside GAIN |F_j| / #orbits:""")
print()
print(f"  {'n':>4} {'rho':>6} {'j':>3} {'g':>3} {'|F_j|':>8} {'Xi0':>7} "
      f"{'|Fix(-1)|':>10} {'#orbits':>8} {'Burnside gain':>14} {'|Bad_j|':>8}")
for key, (p, rows, Xi0) in sorted(S2.items()):
    n, rn, rd = key
    kappa = n * rn // rd
    m = n - kappa - 2
    w, pts = setup(p, n)
    fam = families(p, n, m, m - 1, pts)
    h = n // 2
    for j in sorted(fam):
        mem = fam[j]
        if not mem:
            continue
        g = math.gcd(j + 1, n)
        S = set(T for T, _ in mem)
        fixneg = sum(1 for T in S if rotate(T, h, n) == T)
        norb, _ = orbit_stats(mem, g, n)
        bad = len(set(v for _, v in mem))
        print(f"  {n:>4} {f'{rn}/{rd}':>6} {j:>3} {g:>3} {len(mem):>8} "
              f"{Xi0:>7} {fixneg:>10} {norb:>8} "
              f"{len(mem) / norb:>14.3f} {bad:>8}")
print()
print("  A Burnside gain of 1.000 means the group action is TRIVIAL on the")
print("  whole family: volume-over-orbit supplies nothing at all there.")
print()
print("  BUDGET ARITHMETIC.  Safety needs |Bad| <= eps*|F| = 2^A, A = Q - E.")
print("  The chain's own bar (CHAIN.md O1): at n = 256 the family excess is")
print("  ~2^15.6 over the crystal against a 2.85-bit allowance, with rotation")
print("  credited 2^6.  Measured here, the rotation credit at the peak pencil")
print("  is the Burnside gain above -- at most g, and exactly 1 wherever the")
print("  antipodal stratum dominates.  So the credit is an OVERESTIMATE at odd")
print("  j with g = 2, and the shortfall is at least the full 2^15.6 - 2.85")
print("  bits there, not 2^6.75.")
