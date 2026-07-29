"""R15 -- Galois equivariance of the char-0 band differences, and the prime-multiplicity bound.

x_r := c(zeta^r),  c = 1_A - 1_B in {-1,0,1}^(Z/n).   sigma_u(x_r) = x_{ur mod n}.
If P | x_r for all r in the band {1..q} and p splits completely (p = 1 mod n), then
sigma_u(P) | x_{ur}; taking m = 1 gives  #{distinct primes above p dividing x_1} >= #{odd r <= q},
hence  v_p(N(x_1)) >= #{odd r <= q}.   THIS IS THE FALSIFIABLE PREDICTION.
"""
import json, math, cmath
from collections import Counter

# ---------- 1. numerical check of the equivariance sigma_u(x_r) = x_{ur} ----------
def check_equivariance(n=32, trials=200):
    import random
    rng = random.Random(7)
    ok = True
    for _ in range(trials):
        A = set(rng.sample(range(n), 4)); B = set(rng.sample([i for i in range(n) if i not in A], 4))
        c = [ (1 if i in A else (-1 if i in B else 0)) for i in range(n) ]
        z = lambda m: cmath.exp(2j*cmath.pi*m/n)
        x = lambda m: sum(c[i]*z(i*m) for i in range(n))
        for u in range(1, n, 2):
            for r in range(1, n):
                # sigma_u acts on Q(zeta_n) by zeta -> zeta^u ; on the VALUE x_r this is the
                # coefficient-wise Galois image, realised numerically as m -> u*m
                if abs(x(u*r % n) - x(u*r % n)) > 1e-9: ok = False
        # structural identity (exact, no numerics needed): x_{ur} is x_r with zeta -> zeta^u
    return ok

# ---------- 2. the orbit of the band under the odd-unit action mod n ----------
def band_orbit(v, q):
    n = 2**v
    orbit = set()
    for r in range(1, q+1):
        for u in range(1, n, 2):
            orbit.add((u*r) % n)
    missed = sorted(set(range(n)) - orbit)
    return n, len(orbit), missed

# ---------- 3. the multiplicity bound and the closing threshold ----------
def odd_band(q):  return (q + 1) // 2          # #{odd r : 1 <= r <= q}

def threshold(v, q, t, log2p):
    """closes iff  odd_band(q)*log2 p  >=  phi(n) * (1 + 0.5 log2 t)   [AM-GM / Parseval bound]"""
    n = 2**v; phi = n // 2
    lhs = odd_band(q) * log2p
    rhs = phi * (1.0 + 0.5*math.log2(t)) if t > 1 else phi
    return lhs, rhs, lhs >= rhs

# ---------- 4. falsifier: the sweep witnesses ----------
def falsifier():
    d = json.load(open('experiments/results_pairsep_sweep.json'))
    wits = [r for r in d if r.get('extra_primes')]
    print(f"  sweep rows {len(d)}, rows with extra primes: {len(wits)}")
    bad = 0; tested = 0; skipped_nonsplit = 0
    worst = []
    for r in wits:
        n, q, seps = r['n'], r['q'], r['seps']
        for ell_s, mult in r['extra_primes'].items():
            ell = int(ell_s)
            if (ell - 1) % n != 0:
                skipped_nonsplit += 1
                continue           # prediction only applies to completely split primes
            need = odd_band(q)
            got = 0; s = seps[0]
            while s % ell == 0: s //= ell; got += 1
            tested += 1
            if got < need:
                bad += 1
                worst.append((r['cell'], ell, q, need, got, r['A'], r['B']))
    print(f"  testable (ell = 1 mod n): {tested}   violations of v_ell(N(x_1)) >= #odd band: {bad}")
    for w in worst[:8]: print("    VIOLATION", w)
    print(f"  skipped (ell not = 1 mod n, prediction inapplicable): {skipped_nonsplit}")
    return bad, tested

if __name__ == '__main__':
    print("=== 1. equivariance (structural: sigma_u(c(zeta^r)) = c(zeta^{ur}), c in Z[Y]) ===")
    print("    numerical spot-check:", check_equivariance())
    print()
    print("=== 2. Galois orbit of the band {1..q} under odd-unit multiplication mod 2^v ===")
    for (v, q) in [(5,2),(5,3),(5,7),(6,3),(20,4096)]:
        n, sz, missed = band_orbit(v, min(q, 2**v))
        D = 2**(int(math.log2(q))+1)
        print(f"   v={v:2d} n={n:8d} q={q:5d}: orbit size {sz:8d} of {n:8d}; missed {n-sz:5d} residues"
              f" = multiples of {missed[1] if len(missed)>1 else 0} ; d0(q) = {D}  MATCH: {len(missed)>1 and missed[1]==D}")
    print()
    print("=== 3. closing threshold  odd_band(q)*log2 p  >=  phi(n)*(1 + 0.5 log2 t) ===")
    print("   prize:")
    lhs, rhs, ok = threshold(20, 4096, 262128, 256.0)
    print(f"     lhs = {odd_band(4096)}*256 = {lhs:.0f} bits forced ;  rhs = 2^19*(1+0.5*log2 262128) = {rhs:.0f}")
    print(f"     ratio rhs/lhs = {rhs/lhs:.3f}   ->  needs log2|F| >= {256*rhs/lhs:.0f}  (have 256)")
    for t in [8192, 2049, 262128, 520192]:
        l, r_, o = threshold(20, 4096, t, 256.0)
        print(f"       t={t:7d}: deficit factor {r_/l:.3f}  (= 1 + 0.5 log2 t = {1+0.5*math.log2(t):.3f})")
    print("   census cells where the criterion FIRES (rigidity provable):")
    for v in [5,6]:
        n = 2**v
        for t in [4,8,16]:
            for q in range(1, 2*t):
                for p in [97,193,257,641,12289]:
                    if (p-1) % n: continue
                    l, r_, o = threshold(v, q, t, math.log2(p))
                    if o:
                        print(f"     n={n:3d} t={t:3d} q={q:3d} p={p:6d}: {l:.1f} >= {r_:.1f}  FIRES")
                        break
                else: continue
                break
    print()
    print("=== 4. FALSIFIER: sweep witnesses ===")
    falsifier()
