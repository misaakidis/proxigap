"""NS1003 §102 — THE HORIZON AND THE CENTRE OF GRAVITY IN THE TOWER FORM.  ζ = ζ_{2h}, i = ζ^{h/2}, ζ_8 = ζ^{h/4}, √2 = ζ_8 + ζ_8^{−1},
p_m = ζ^{C(m,2)}[h;m]_ζ, V_d = [0,h)∖{0,d}, band_h = the ℤ[ζ_8]-component = (4/h)·Tr_{ℚ(ζ_{2h})/ℚ(ζ_8)}, v_8 = its digit valuation.
The fold: the prize family (16, 2h) folds to (8, h), (4, h/2), (2, h/4), (1, h/8) — the horizon, a q-binomial.  Checked exactly:
  (a) band_{2h}(x) = ½·band_h(x + σx), σ: ζ_{4h} ↦ −ζ_{4h}  (the centre of gravity of the Galois pair; the trace normalisation), and
      x + σx = 2 Σ_{m even ≥ 2} ζ_h^{m/2} p_m^{(h)} e_{h−1−m}^{(h)}(V_{d′}) for x = e_{h−1}(V_{2d′}) at level 2h   (chain steps up to (8,128)→(16,256));
  (b) the central q-binomial: v([h;h/2]_ζ − i√2) = 5h/4 exactly and v([h;h/2]² + 2) = 5h/2 exactly — [h;h/2]_ζ = i√2·(1 + O(𝔭^{3h/4}))   (h = 16…128);
  (c) the horizon d = 1: e_j([2,h)) = ζ^{2j+C(j,2)}[h−2;j]_ζ, band v_8 = 1 with leading residue r_1 ≡ 5 (mod 8)                (h = 16…256);
  (d) the chain of bands v_8 = 1, 3, 5, 7, 9 at (d,h) = (1,16), (2,32), (4,64), (8,128), (16,256): one half-octave per fold; at each of the four
      folds the central term 2ζ_8 p_{h/2} e_{h/2−1}(V_{d′}) carries the leading digit of band_h(x + σx) and the residual (all m ≠ h/2, whose
      phases ζ^{m/2} lie outside ℚ(ζ_8)) sits strictly above it; at the fifth fold (16,256)→(32,512) the residual reaches the leading digit
      and the law breaks (band of V_32 at h = 512: v_8 = 14 ≥ 12).
Runs in ≈ 1 min."""
import sys, os, time
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import val
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(x): return (x & -x).bit_length() - 1
def unit(h): return [1] + [0] * (h - 1)
def cmul(A, B, h):
    C = [0] * h
    for i, a in enumerate(A):
        if a == 0: continue
        for k, b in enumerate(B):
            if b == 0: continue
            s = i + k
            if s >= h: C[s - h] -= a * b
            else: C[s] += a * b
    return C
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def add(A, B): return [a + b for a, b in zip(A, B)]
def sub(A, B): return [a - b for a, b in zip(A, B)]
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def record_packed(V, h, j): return layers_packed_all(V, h, j)[j]
def qbin(n, k, h): return cshift(record_packed(list(range(n)), h, k), (-comb(k, 2)) % (2 * h), h)
def band(x, h):
    q = h // 4; comp = [x[q * m] for m in range(4)]
    r = [sum(comp[m] * comb(m, i) for m in range(4)) for i in range(4)]
    v8 = min((i + 4 * v2(r[i]) if r[i] else 10**6) for i in range(4))
    return v8, comp, [ri % 8 for ri in r]
# (b) the central q-binomial
okb = True
for h in (16, 32, 64, 128):
    C = qbin(h, h // 2, h); s2 = add(cshift(unit(h), h // 4, h), cshift(unit(h), (-h // 4) % (2 * h), h))
    D = sub(C, cshift(s2, h // 2, h)); okb = okb and val(D, h) == 5 * h // 4
    D2 = add(cmul(C, C, h), [2] + [0] * (h - 1)); okb = okb and val(D2, h) == 5 * h // 2 and val(C, h) == h // 2
check(okb, "central q-binomial"); print(f"(b) [h;h/2]_ζ = i√2·(1 + O(𝔭^(3h/4))): v([h;h/2] − i√2) = 5h/4 and v([h;h/2]² + 2) = 5h/2 exactly, h = 16…128: {okb}  [{time.time()-t0:.0f}s]", flush=True)
# (c) the horizon
okc = True
for h in (16, 32, 64, 128, 256):
    j = h // 2 - 1; x = record_packed(list(range(2, h)), h, j); b = band(x, h)
    okc = okc and x == cshift(qbin(h - 2, j, h), (2 * j + comb(j, 2)) % (2 * h), h) and b[0] == 1 and b[2][1] % 8 == 5
check(okc, "horizon"); print(f"(c) horizon d=1: e_j([2,h)) = ζ^(2j+C(j,2))[h−2;j], band v_8 = 1, r_1 ≡ 5 mod 8, h = 16…256: {okc}  [{time.time()-t0:.0f}s]", flush=True)
# (a),(d) the fold
oka = True; okd = True; chain = []
for dp, h in [(1, 16), (2, 32), (4, 64), (8, 128), (16, 256)]:
    H = 2 * h; J = H // 2 - 1; d = 2 * dp
    x = record_packed([v for v in range(H) if v not in (0, d)], H, J)
    sx = [(-c if k % 2 else c) for k, c in enumerate(x)]; tr = add(x, sx); trh = [tr[2 * k] for k in range(h)]
    b2h = band(x, H); bh = band(trh, h)
    oka = oka and [2 * c for c in b2h[1]] == bh[1]                                   # 2·band_{2h}(x) = band_h(Tr x), exactly
    if dp <= 8:
        Ph = layers_packed_all(list(range(h)), h, h); Lv = layers_packed_all([v for v in range(h) if v not in (0, dp)], h, h - 2)
        conv = [0] * h
        for m in range(2, h, 2): conv = add(conv, cmul(cshift(Ph[m], m // 2, h), Lv[h - 1 - m], h))
        oka = oka and [2 * c for c in conv] == trh
        y0 = [2 * c for c in cmul(cshift(Ph[h // 2], h // 4, h), Lv[h // 2 - 1], h)]
        by0 = band(y0, h); bres = band(sub(trh, y0), h)
        lead = (bh[0] == by0[0]) and (bres[0] > bh[0])
        okd = okd and lead and b2h[0] == 2 * v2(d) + 1
        chain.append((d, H, b2h[0], "central carries leading digit" if lead else "residual reaches leading digit"))
    else:
        chain.append((d, H, b2h[0], "fifth fold: band ≥ 12" if b2h[0] >= 12 else "?"))
        okd = okd and b2h[0] >= 12
    x0 = record_packed([v for v in range(h) if v not in (0, dp)], h, h // 2 - 1)
    if dp == 1: chain.insert(0, (dp, h, band(x0, h)[0], "horizon"))
check(oka, "fold identities"); check(okd, "chain")
print(f"(a) 2·band_2h(x) = band_h(x + σx) and x + σx = 2Σ_(m even) ζ^(m/2) p_m e_(h−1−m)(V_d′), exact: {oka}  [{time.time()-t0:.0f}s]", flush=True)
print(f"(d) chain (d, h, v_8, who carries the leading digit): {chain}: {okd}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
