"""NS1003 §104 — THE DEPTH OF THE TREE.  For the two-wall family V_d at level h (conductor 2h), with s = v(1 − ζ^d) = 2^{v_2 d}:
  (a) the chain (d, h) = (odd·2^k, 16·2^k), k = 0..4, has valuation v = 7, 30, 92, 194, 394 and band digit v_8 = 1, 3, 5, 7, 9 for every
      odd ∈ {1, 3, 5, 7}: the band depends only on the depth k = v_2(d) (the number of folds above the odd horizon), and
      band = 1 + 2k for k ≤ 4 — one half-octave per fold;
  (b) the different floor ⌊4v/h⌋ along the chain is 1, 3, 5, 6, 6: the first three folds sit ON the floor, the fourth and fifth rise above it
      by 1 and 3 (the trunk's i√2 per fold), because v/h saturates at 3/2 (the simple-zero law) while the trunk keeps rising;
  (c) at fixed level h = 128, 256 every d = 16·odd has band 9 (the prize family is 'four folds above an odd horizon');
  (d) the fifth fold (32, 512) has band 14 ≥ 12: the trunk (11) is cancelled by the residual (11); the certificate holds for depth ≤ 4.
Runs in ≈ 1 min."""
import sys, os, time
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
oka = True; okb = True
for odd in (1, 3, 5, 7):
    for k in range(5):
        d = odd << k; h = 16 << k
        x = record_packed([v for v in range(h) if v not in (0, d)], h, h // 2 - 1); v = val(x, h); b = band(x, h)
        oka = oka and v == [7, 30, 92, 194, 394][k] and b == 1 + 2 * k
        okb = okb and 4 * v // h == [1, 3, 5, 6, 6][k]
check(oka, "chain"); check(okb, "floor")
print(f"(a) chains d = odd·2^k, h = 16·2^k, odd = 1,3,5,7: v = 7, 30, 92, 194, 394 and band = 1 + 2k: {oka}  [{time.time()-t0:.0f}s]", flush=True)
print(f"(b) different floor ⌊4v/h⌋ = 1, 3, 5, 6, 6 along the chain: {okb}", flush=True)
okc = True
for h in (128, 256):
    okc = okc and all(band(record_packed([v for v in range(h) if v not in (0, d)], h, h // 2 - 1), h) == 9 for d in (16, 48, 80, 112))
check(okc, "16·odd"); print(f"(c) d = 16·odd at h = 128, 256: band 9: {okc}  [{time.time()-t0:.0f}s]", flush=True)
x = record_packed([v for v in range(512) if v not in (0, 32)], 512, 255); b5 = band(x, 512)
check(b5 == 14, "fifth fold"); print(f"(d) fifth fold (32, 512): band {b5} ≥ 12: {b5 >= 12}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
