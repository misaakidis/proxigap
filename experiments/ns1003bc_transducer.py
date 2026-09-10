"""NS1003 §88 — THE TRANSDUCER ON THE TOWER: state = the four feeding slices of the middle record modulo 8 (what the level above
needs for its lowest layer), output = the ℤ[ζ_8]-component modulo 8.  Findings (two-point fold d = 16, middle layer):
  output alphabet: for h ≥ 64 the component mod 8 is always 4·ζ_8^a·(1+ζ_8) for a phase a ∈ ℤ/4 (2 values at conductor 128,
    4 at 256): valuation exactly 9h/4 with a phase — the certificate bit is constant, only the phase varies; at conductor 64
    (G = 2h) the component/4 is a unit mod 2, four values;
  fine state (slices mod 8, ≤ 2^16 by construction): saturates at 16 (conductor 64) and exactly 64 (conductor 128, 600 samples);
    at conductor 256 it is still growing past 170 after 240 samples — finite per level, quadrupling per level, not bounded in h;
  coarse state (per slice: valuation capped at 12 and leading digit): 10 (conductor 128), 12 (conductor 256) — stable.
Runs in ≈ 2 minutes."""
import sys, os, random, time
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, v2
from ns1003ba_decimation import mul8, add8, val8, z8pow
rng = random.Random(88); t0 = time.time()
def slices(D, h, d):
    q = h // 4; out = []
    for t in range(4):
        sl = [0] * 4
        for c in range(h):
            if (c + (d // 4) * t) % q == 0: sl = add8(sl, mul8([D[c], 0, 0, 0], z8pow((c + (d // 4) * t) // q)))
        out.append(sl)
    return out
def fine(sls): return tuple(tuple(x % 8 for x in sl) for sl in sls)
def coarse(sls):
    out = []
    for sl in sls:
        v = val8(sl)
        if v >= 12: out.append((12, 0)); continue
        i = v % 4; r = sum(sl[c] * comb(c, i) for c in range(4)) >> (v // 4); out.append((v, r % 2))
    return tuple(out)
def phase(D, h):
    """h ≥ 64: the component is 4·ζ_8^a(1+ζ_8) mod 8 (valuation 9h/4); h = 32: G = 2h and the component/4 is a unit mod 2."""
    q = h // 4; c = [D[a * q] for a in range(4)]
    assert all(x % 4 == 0 for x in c); w = tuple((x // 4) % 2 for x in c)
    if h == 32: return ('unit', w) if sum(w) % 2 == 1 else None
    for a in range(4):
        z = mul8(z8pow(a), [1, 1, 0, 0])
        if tuple(x % 2 for x in z) == w: return a
    return None
for h, N, expect in ((32, 300, (16, 16)), (64, 600, (64, 64)), (128, 100, (80, 10 ** 6))):
    d = 16; j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V); F = set(); C = set(); P = set()
    for k in range(N):
        eps = [rng.randint(0, 1) for _ in range(m)]; D = delta_exact(V, eps, h, j); sls = slices(D, h, d)
        F.add(fine(sls)); C.add(coarse(sls)); a = phase(D, h); assert a is not None; P.add(a)
    assert expect[0] <= len(F) <= expect[1] and len(C) <= 12
    print(f"conductor {2*h}: {N} sections — fine states {len(F)}, coarse states {len(C)}, outputs {sorted(P, key=str)} ({'component/4 a unit mod 2' if h == 32 else 'component ≡ 4·ζ_8^a(1+ζ_8) mod 8 in every case'})  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003bc_transducer  [{time.time()-t0:.0f}s]")
