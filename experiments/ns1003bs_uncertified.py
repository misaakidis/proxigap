"""NS1003 §105 — UNCERTIFIED IS NOT A COLLISION.  Conductor 256 (h = 128, j = 63), the two-wall families by depth v_2(d):
  d = 16 (depth 4): ground band 9; for 40 random sections the band is 9 every time (certificate never fails);
  d = 32, 96 (depth 5): ground band 11; the certificate (band < 12) FAILS for a large fraction of random sections (bands 13…25);
  d = 64 (depth 6, the antipodal pair): ground band 12 (fails); sections fail in a large fraction;
  and in every case the record's valuation v(e_j(T)) is finite and in the same range 190…206 as the safe family's — the deep families'
  records are exactly as nonzero as the safe family's; what is lost past depth 4 is the three-digit band test, not the keystone.
Runs in ≈ 1 min."""
import sys, os, time, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import val
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(x): return (x & -x).bit_length() - 1
def record_packed(V, h, j):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in V:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in range(h)]
def band(x, h):
    q = h // 4; comp = [x[q * m] for m in range(4)]
    r = [sum(comp[m] * comb(m, i) for m in range(4)) for i in range(4)]
    return min((i + 4 * v2(r[i]) if r[i] else 10**6) for i in range(4))
random.seed(5); h = 128; j = 63; ok = True
for d, depth in ((16, 4), (32, 5), (96, 5), (64, 6)):
    V = [v for v in range(h) if v not in (0, d)]; g = record_packed(V, h, j); bg = band(g, h)
    nf = 0; vs = []; bs = []
    for _ in range(40):
        T = [v + h * random.randint(0, 1) for v in V]; x = record_packed(T, h, j)
        if not any(x): vs.append(None); nf += 1; continue
        b = band(x, h); bs.append(b); vs.append(val(x, h)); nf += b >= 12
    finite = all(v is not None and 186 <= v <= 210 for v in vs)
    if depth == 4: ok = ok and bg == 9 and nf == 0 and set(bs) == {9} and finite
    elif depth == 5: ok = ok and bg == 11 and nf >= 10 and finite
    else: ok = ok and bg == 12 and nf >= 10 and finite
    print(f"d={d:3d} depth {depth}: ground band {bg}; sections: certificate fails {nf}/40, bands {sorted(set(bs))}, valuations {min(v for v in vs if v)}…{max(v for v in vs if v)}, all finite: {finite}  [{time.time()-t0:.0f}s]", flush=True)
check(ok, "uncertified ≠ collision")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
