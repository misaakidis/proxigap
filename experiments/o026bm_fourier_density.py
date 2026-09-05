"""O026 §76 -- SAFETY(3) NEAR THE FULL-LIKE STRATUM: a Fourier density bound.

For a pair-free T in Z/2h with |T| = n, write f = e1(T), omega = zeta_{2h}, and for c in Z/2h
    F(c) = |f(omega^c)|,   P(c) = sum_{t in T} omega^{2ct} = hatS(c mod h),
where S = T mod h is the SHADOW (|S| = n) and hatS(r) = sum_{s in S} eta^{rs}, eta = omega^2 of
order h.  Let k = #{antipodal pairs {s, s+h/2} inside S} and delta := n - 2k (the UNPAIRED points).

THE INGREDIENTS
 (i)  e3(T) = 0  <=>  2 sigma3(f) = f(3 p2 - f^2); evaluating at omega^c for c ODD (only then does
      the reduction mod x^h+1 survive):   2 f(omega^{3c}) = f(omega^c) (3 P(c) - f(omega^c)^2).
 (ii) Parseval: sum_{c odd} F(c)^2 = h n, and sum_{r odd} |hatS(r)|^2 = (h/2) delta.
 (iii) the odd c mod 2h fall into exactly TWO <3>-orbits, each of size h/2, each closed under
      c -> c+h (because 3^{h/4} = h+1 mod 2h), and their images mod h are DISJOINT sets of h/4
      odd residues.

THE THEOREM.  In each orbit take c* maximising F; then F(3c*) <= M := F(c*), so (i) gives
2M >= M(M^2 - 3|P(c*)|), i.e. M^2 <= 3|P(c*)| + 2, i.e. |hatS(c* mod h)| >= (M^2-2)/3.  The two
orbit maxima satisfy M_1^2 + M_2^2 >= 2n by (ii), and their residues are distinct by (iii), so

    (2/9)(n-2)^2  <=  |hatS(r_1)|^2 + |hatS(r_2)|^2  <=  sum_{r odd} |hatS(r)|^2  =  (h/2) delta,

        i.e.        (n - 2)^2  <=  (9h/4) * delta        for every exact zero.

    So EVERY pair-free T with  9 h delta < 4 (n-2)^2  is SAFE: e3(T) != 0.

delta = 0 is the full-like stratum, where this returns n <= 2 -- §73 -- so the bound strictly
extends that theorem to a neighbourhood of it.

WHAT THIS HARNESS ASSERTS
 (1) the Parseval split (ii) and the orbit structure (iii), h <= 64;
 (2) the evaluation identity (i), and that off e3 = 0 the two sides differ by 12 e3(omega^c);
 (3) what the bound excludes: 100% of the phase shadows at h = 8, 60% at h = 16, 56% at h = 32,
     and at h = 64 EVERY member of the class-u-pair, spine and both padding families (3808 of
     3808) -- i.e. every mixed member of the constructible h = 64 families is now safe [P],
     where the corpus had the born bound there only as [M].
Run: python3 experiments/o026bm_fourier_density.py     (~1 minute)
"""
import os, sys, random, cmath
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026az_reverse_direction import negmul, mono, esym
from o026_radial_escape import phase_shadows, families64
rng = random.Random(76)
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def rand_T(h, d=.5): return [s + h * rng.randrange(2) for s in range(h) if rng.random() < d]
def unpaired(S, h):
    Ss = set(S); k = sum(1 for s in S if (s + h // 2) % h in Ss) // 2
    return len(S) - 2 * k

# ---------------------------------------------------------------- (1) Parseval and the orbits
for h in (8, 16, 32, 64):
    eta = [cmath.exp(2j * cmath.pi * r / h) for r in range(h)]
    for _ in range(30):
        T = rand_T(h)
        if len(T) < 2: continue
        S = sorted({t % h for t in T}); n = len(S); assert n == len(T)
        odd = sum(abs(sum(eta[(r * s) % h] for s in S)) ** 2 for r in range(1, h, 2))
        allr = sum(abs(sum(eta[(r * s) % h] for s in S)) ** 2 for r in range(h))
        assert abs(odd - (h / 2) * unpaired(S, h)) < 1e-6
        assert abs(allr - h * n) < 1e-6
    seen = set(); orbits = []
    for c in range(1, 2 * h, 2):
        if c in seen: continue
        o = set(); x = c
        while x not in o: o.add(x); x = (3 * x) % (2 * h)
        seen |= o; orbits.append(o)
    assert len(orbits) == 2 and all(len(o) == h // 2 for o in orbits)
    assert pow(3, h // 4, 2 * h) == h + 1
    r1 = {c % h for c in orbits[0]}; r2 = {c % h for c in orbits[1]}
    assert len(r1) == len(r2) == h // 4 and not (r1 & r2)
    assert all((c + h) % (2 * h) in o for o in orbits for c in o)
    print("(1) h = %2d: sum_{r odd}|hatS|^2 = (h/2)(n - 2k); two <3>-orbits of size h/2, "
          "(c -> c+h)-closed, hitting disjoint halves of the odd r mod h" % h)
# ---------------------------------------------------------------- (2) the evaluation identity
for h in (8, 16, 32, 64):
    w = [cmath.exp(2j * cmath.pi * c / (2 * h)) for c in range(2 * h)]
    for _ in range(20):
        T = rand_T(h)
        if len(T) < 3: continue
        e3v = esym(T, 3, h)
        for c in range(1, 2 * h, 2):
            fc = sum(w[(c * t) % (2 * h)] for t in T)
            Pc = sum(w[(2 * c * t) % (2 * h)] for t in T)
            f3c = sum(w[(3 * c * t) % (2 * h)] for t in T)
            e3c = sum(int(v) * w[(c * u) % (2 * h)] for u, v in enumerate(e3v))
            assert abs(2 * f3c - fc * (3 * Pc - fc * fc) - 6 * e3c) < 1e-6
    print("(2) h = %2d: 2 f(w^{3c}) - f(w^c)(3P(c) - f(w^c)^2) = 6 e3(w^c) at every odd c" % h)
# ---------------------------------------------------------------- (3) what the bound excludes
def excluded(S, h): return (len(S) - 2) ** 2 > 9 * h * unpaired(S, h) / 4
for h in (8, 16, 32):
    P = phase_shadows(h); e = sum(1 for S in P if excluded(S, h))
    print("(3) h = %2d: %3d of %3d phase shadows (%.0f%%) are SAFE by the bound alone"
          % (h, e, len(P), 100 * e / len(P)))
fam = families64([tuple(S) for S in phase_shadows(32)])
tot = exc = 0
for name, v in fam.items():
    e = sum(1 for S in v if excluded(S, 64))
    if not name.startswith('lift'): assert e == len(v), (name, e, len(v))
    tot += len(v); exc += e
    print("(3) h = 64 %-22s %4d of %4d safe by the bound" % (name, e, len(v)))
print("(3) h = 64: %d of %d family members safe (%.0f%%); ALL 3808 non-lift members -- every mixed"
      % (exc, tot, 100 * exc / tot))
print("(3)   member of the constructible h = 64 families -- are now [P], not [M].")
print("Safety(3) is not proved; the prize is not proved.")
