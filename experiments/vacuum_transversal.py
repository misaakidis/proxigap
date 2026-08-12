"""The vacuum crystal, pressed on three points.

SEED A -- WHAT THE CUBE ACTUALLY IS.  {0,+-1} is the BALANCED RESIDUE SYSTEM
mod 3.  So the ternary cube is not an arbitrary l-infinity box: it is a complete
set of coset representatives for O/3O, O = Z[zeta_u].  |cube u {0}| = 3^m = |O/3O|
exactly.  If true this (i) explains why l=3 is the atom, (ii) gives Thm 152's
non-closure its exact mechanism (a transversal of a quotient ring is not closed
because the balanced lift of a product is not the product of balanced lifts),
and (iii) makes a SHARP FALSIFIABLE PREDICTION:

  3 is unramified in Q(zeta_u); with f = ord_u(3) it splits into g = m/f primes
  of degree f, so O/3O = (F_{3^f})^g.  Then 3 | N(v) iff the image of v has a
  vanishing component, so
        #{v in cube, v != 0 : 3 | N(v)}  =  g*3^{m-f} - (g choose 2)*3^{m-2f} + ... - 1
  by inclusion-exclusion.  At u=16: f = ord_16(3) = 4, g = 2, so the count is
  2*81 - 1 - 1 = 160 out of 6560.  EXACT, and cheap to check.

SEED B -- THE NON-WINDOW UNITS.  ORCH_the_vacuum_crystal reports 96 of the 304
units at m=8 are NOT in a window orbit, and calls them "products/combinations
that happen to land back in the cube".  But M149 measured unit-product closure
at 0/2016 ternary.  Those two cannot both be casually true.  Resolve it.

SEED C -- validate the stratification counts the note reports.
"""
import math, itertools
from fractions import Fraction

M, U = 8, 16
PRIM = [a for a in range(U) if math.gcd(a, U) == 1]     # (Z/16)^*, size 8

def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i*c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

def factor(n):
    n = abs(n); f = {}
    d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d, 0)+1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0)+1
    return f

# ---------------- exhaustive census ----------------
cube = [v for v in itertools.product((0, 1, -1), repeat=M) if any(v)]
print(f"cube: {len(cube)} nonzero ternary vectors at u={U}, m={M}  (3^m - 1 = {3**M-1})")

norms = {v: tnorm(list(v)) for v in cube}

print("\n" + "="*72)
print("SEED C -- the stratification (validating the note's table)")
print("="*72)
strat = {"vacuum": 0, "prime": 0, "prime-power": 0, "composite": 0, "zero": 0}
for v, N in norms.items():
    a = abs(N)
    if a == 0: strat["zero"] += 1
    elif a == 1: strat["vacuum"] += 1
    else:
        f = factor(a)
        if len(f) == 1: strat["prime" if sum(f.values()) == 1 else "prime-power"] += 1
        else: strat["composite"] += 1
tot = len(cube)
for k in ("vacuum", "prime", "prime-power", "composite", "zero"):
    print(f"   {k:<12} {strat[k]:>6}   {100*strat[k]/tot:6.2f}%")
print(f"   note reports:  304 / 2304 / 1328 / 2624  =  4.63 / 35.12 / 20.24 / 40.00 %")

print("\n" + "="*72)
print("SEED A -- is the cube the balanced transversal of O/3O?")
print("="*72)
f = 1; x = 3 % U
while x != 1: x = x*3 % U; f += 1
g = M // f
print(f"   f = ord_{U}(3) = {f}   g = m/f = {g}   so O/3O = (F_3^{f})^{g} = (F_{3**f})^{g}")
pred = 0
for k in range(1, g+1):
    pred += (-1)**(k+1) * math.comb(g, k) * 3**(M - k*f)
pred -= 1                                  # drop v = 0
obs = sum(1 for v, N in norms.items() if N % 3 == 0)
print(f"   PREDICTED #{{v != 0 : 3 | N(v)}} = {pred}")
print(f"   OBSERVED                        = {obs}")
print(f"   -> {'CONFIRMED' if pred == obs else '*** REFUTED ***'}")

# stronger: the induced map cube -> O/3O should be a BIJECTION onto O/3O.
# Test a necessary consequence: N(v) mod 3 should depend only on v mod 3, which
# is automatic here; instead test that N mod 3 hits both nonzero classes and
# that the multiset of N mod 3 matches the norm-map on (F_{3^f})^g.
from collections import Counter
cnt = Counter(N % 3 for N in norms.values())
# norm on F_{3^f}^* is surjective onto F_3^*, fibres equal size
print(f"   N mod 3 distribution over the cube: {dict(cnt)}")
exp_nonzero = (3**M - 1 - pred) // 2
print(f"   predicted count for each nonzero class = {exp_nonzero} each "
      f"(equidistribution of the norm map)")

print("\n" + "="*72)
print("SEED B -- the 96 non-window units")
print("="*72)
units = [v for v, N in norms.items() if abs(N) == 1]
print(f"   units in the cube: {len(units)}")

def shift(v):                       # negacyclic x*v
    return tuple([-v[M-1]] + list(v[:M-1]))
def galois(v, b):                   # v(x) -> v(x^b) mod x^m+1
    out = [0]*M
    for j, c in enumerate(v):
        if not c: continue
        k = (j*b) % U
        if k < M: out[k] += c
        else:     out[k-M] -= c
    return tuple(out)

def orbit(v):
    seen = set(); frontier = [v]
    while frontier:
        w = frontier.pop()
        for cand in [shift(w), tuple(-c for c in w)] + [galois(w, b) for b in PRIM]:
            if cand not in seen:
                seen.add(cand); frontier.append(cand)
    return seen

windows = []
for a in range(1, M+1):
    if math.gcd(a, U) == 1:
        windows.append(tuple([1]*a + [0]*(M-a)))
print(f"   window units eta_a (a coprime to {U}, a <= m): a = "
      f"{[sum(w) for w in windows]}")

covered = set()
for w in windows:
    covered |= orbit(w)
covered &= set(units)
nonwin = [u for u in units if u not in covered]
print(f"   window-orbit units: {len(covered)}   non-window units: {len(nonwin)}")
print(f"   note reports: 208 window-orbit, 96 non-window")

if nonwin:
    print(f"\n   a few non-window units (support/signs, weight):")
    for u_ in nonwin[:6]:
        supp = [i for i, c in enumerate(u_) if c]
        print(f"      {u_}  w={len(supp)}")
    ws = Counter(sum(1 for c in u_ if c) for u_ in nonwin)
    wc = Counter(sum(1 for c in u_ if c) for u_ in covered)
    print(f"\n   weight profile, non-window: {dict(sorted(ws.items()))}")
    print(f"   weight profile, window-orbit: {dict(sorted(wc.items()))}")

    # Are the non-window units PRODUCTS of window units (M149's question)?
    print(f"\n   testing M149's claim on THIS set: are any pairwise products of")
    print(f"   window-orbit units ternary?")
    cov = sorted(covered)
    hits = 0; tested = 0
    for i in range(0, len(cov), 7):
        for j in range(0, len(cov), 11):
            pr = negmul(list(cov[i]), list(cov[j]), M); tested += 1
            if all(abs(c) <= 1 for c in pr): hits += 1
    print(f"      ternary products found: {hits} / {tested} sampled pairs")

    # Do the non-window units lie in the LATTICE generated by the window logs?
    print(f"\n   log-embedding test: is the non-window unit in the cyclotomic-unit")
    print(f"   lattice?  (rank m/2 - 1 = {M//2-1}; if yes, they are products after all)")
    reps = PRIM[:len(PRIM)//2]          # one per conjugate pair
    def logvec(v):
        out = []
        for a in reps:
            s = sum(v[j]*complex(math.cos(2*math.pi*a*j/U), math.sin(2*math.pi*a*j/U))
                    for j in range(M))
            out.append(math.log(abs(s)))
        return out
    import numpy as np
    B = np.array([logvec(w) for w in windows if sum(w) > 1]).T   # drop eta_1 = 1
    inlat = 0
    for u_ in nonwin[:40]:
        y = np.array(logvec(u_))
        sol, *_ = np.linalg.lstsq(B, y, rcond=None)
        if np.allclose(B @ sol, y, atol=1e-8) and np.allclose(sol, np.round(sol), atol=1e-6):
            inlat += 1
    print(f"      of 40 non-window units, integer combinations of window logs: {inlat}")
    print(f"      (integer combination => the unit IS a product of windows times")
    print(f"       torsion, so 'non-window' means non-window-ORBIT, not non-product)")
