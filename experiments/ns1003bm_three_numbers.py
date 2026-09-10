"""NS1003 §99 — √2, ±i AND π: THE ARITHMETIC OF ζ_8 = e^{iπ/4} = (1+i)/√2, THE SMALL-WALL RECORDS IN CLOSED FORM, AND THE PRODUCT FORMULA.
ζ = ζ_{2h}, i = ζ^{h/2}, ζ_8 = ζ^{h/4}, v the 𝔭-adic valuation (v(1−ζ) = 1), V_d = [0,h)∖{0,d}, j = h/2−1, u_h = e_j([1,h)) the one-wall unit,
Π_h = ∏_{a odd < h}(1 − ζ^a) the half Gauss product.  Checked exactly unless stated:
  (a) √2 = ζ_8 + ζ_8^{−1}, 1 ± i = √2·ζ_8^{±1}, (1−ζ_8)^2 = √2·(unit), 2 = −i(1+i)^2;  Π_h = ±ζ^c·√2 with |σ_b(Π_h)|^2 = 2 at every embedding (h = 8…256);
  (b) closed forms of the small-wall records relative to the interval record e_j(V_1) = e_j([2,h)) = ζ^{2j+C(j,2)}[h−2;j]_ζ:
      (R2) e_j(V_2) = −ζ^{3h/4}·Π_h/(1−ζ^{h/2+1}) · e_j(V_1)                                   [√2 and 1 − iζ]
      (R3) e_j(V_3) = −ζ^{h−1}·(1−ζ^{h/2−1})(1−ζ^{h−1}) / ((1−ζ^{h/2+1})(1−ζ^{h−3})) · e_j(V_1)      [±i]
      (R4) e_j(V_4) = −ζ^{h/4−2}·Π_h^2·(1−ζ^{h−1}) / ((1−ζ^{h/4+1})(1−ζ^{h/2+1})(1−ζ^{3h/4−1})(1−ζ^{h−3})) · e_j(V_1)   [2, ζ_8, i]
      at h = 16, 32, 64, 128, 256; corollaries v(e_j(V_d)) = h − 2, h/2 − 1, 3h/2 − 4 for d = 2, 3, 4 (§96(b)'s laws in closed form);
  (c) the product formula N(x) = ±2^{v(x)}·m, m odd: m = 1 (an S-unit) for d = 1, 2, 3, 4 at h = 32, 64 and NOT for d = 5, 6, 7 (nor d = 8 at h = 64,
      nor any of 12 random sections of V_16 at h = 32); every odd prime factor or cofactor of m found is ≡ ±1 (mod 2h);
      the band of §85 is exactly (4/h)·Tr_{ℚ(ζ_{2h})/ℚ(ζ_8)}(x) (h = 32, 64, 128);
  (d) (needs mpmath; skipped otherwise) Σ_a log2|σ_a(x)| = v(x) for the S-unit records (h = 32, 64, d = 1, 4); |u_h| = ∏_{m<h/2}cot(πm/2h) =
      e^{2hG/π}/(2√h)·(1+o(1)), the constant within 2·10^{−3} of −ln√(2π) at h = 4096.
Runs in ≈ 1 min.  Scratch: explore99*.py/.log."""
import sys, os, time, random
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
def om(a, h): return [x - y for x, y in zip(unit(h), cshift(unit(h), a % (2 * h), h))]   # 1 − ζ^a
def conj(A, a, h):
    out = [0] * h
    for c, x in enumerate(A):
        if x:
            cc = (a * c) % (2 * h); sg = 1
            if cc >= h: cc -= h; sg = -1
            out[cc] += sg * x
    return out
def norm(A, h):
    N = unit(h)
    for a in range(1, 2 * h, 2): N = cmul(N, conj(A, a, h), h)
    assert all(x == 0 for x in N[1:]); return N[0]
def torsion(A, B, h):
    for c in range(2 * h):
        for sg in (1, -1):
            if [sg * t for t in cshift(A, c, h)] == B: return (sg, c)
    return None
def record_packed(V, h, j):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in V:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in range(h)]
def qbinom(n, k, h):   # [n;k]_ζ as an element of Z[ζ], via the interval record: e_k([0,n)) = ζ^{C(k,2)}[n;k]
    r = record_packed(list(range(n)), h, k); return cshift(r, (-comb(k, 2)) % (2 * h), h)
def factor_small(n, bound=200000):
    f = []; m = abs(n)
    for p in range(3, bound, 2):
        while m % p == 0: f.append(p); m //= p
        if p * p > m: break
    if m > 1: f.append(m)
    return f
# (a) the arithmetic of ζ_8, in Z[ζ_{2h}]
oka = True
for h in (8, 16, 32, 64, 128, 256):
    z8 = cshift(unit(h), h // 4, h); z8i = cshift(unit(h), (-h // 4) % (2 * h), h); I = cshift(unit(h), h // 2, h)
    sqrt2 = [a + b for a, b in zip(z8, z8i)]
    oka = oka and cmul(sqrt2, sqrt2, h) == [2] + [0] * (h - 1)
    oka = oka and [a + b for a, b in zip(unit(h), I)] == cmul(sqrt2, z8, h) and [a - b for a, b in zip(unit(h), I)] == cmul(sqrt2, z8i, h)
    onepi = [a + b for a, b in zip(unit(h), I)]; oka = oka and cmul(cmul(onepi, onepi, h), [-x for x in I], h) == [2] + [0] * (h - 1)
    pi8sq = cmul(om(h // 4, h), om(h // 4, h), h); oka = oka and val(pi8sq, h) == val(sqrt2, h) == h // 2
    Pi = unit(h)
    for a in range(1, h, 2): Pi = cmul(Pi, om(a, h), h)
    oka = oka and torsion(sqrt2, Pi, h) is not None and all(norm(Pi, h) == 2 ** (h // 2) for _ in (0,))
check(oka, "zeta_8 arithmetic")
print(f"(a) √2 = ζ_8+ζ_8^−1, 1±i = √2ζ_8^±1, 2 = −i(1+i)^2, v(π_8^2) = v(√2) = h/2, Π_h = ±ζ^c√2, h = 8…256: {oka}  [{time.time()-t0:.0f}s]", flush=True)
# (b) closed forms
okb = True; tors = []
for h in (16, 32, 64, 128, 256):
    j = h // 2 - 1
    rec = {d: record_packed([v for v in range(h) if v not in (0, d)], h, j) for d in (1, 2, 3, 4)}
    okb = okb and rec[1] == cshift(qbinom(h - 2, j, h), (2 * j + comb(j, 2)) % (2 * h), h)
    Pi = unit(h)
    for a in range(1, h, 2): Pi = cmul(Pi, om(a, h), h)
    r2 = torsion(cmul(rec[1], Pi, h), cmul(rec[2], om(h // 2 + 1, h), h), h)
    r3 = torsion(cmul(cmul(rec[1], om(h // 2 - 1, h), h), om(h - 1, h), h), cmul(cmul(rec[3], om(h // 2 + 1, h), h), om(h - 3, h), h), h)
    num = cmul(cmul(cmul(rec[1], Pi, h), Pi, h), om(h - 1, h), h)
    den = rec[4]
    for a in (h // 4 + 1, h // 2 + 1, 3 * h // 4 - 1, h - 3): den = cmul(den, om(a, h), h)
    r4 = torsion(num, den, h); tors.append((h, r2, r3, r4))
    okb = okb and r2 == (-1, 3 * h // 4) and r3 == (-1, h - 1) and r4 == (-1, h // 4 - 2)
    vs = [val(rec[d], h) for d in (1, 2, 3, 4)]; okb = okb and vs == [h // 2 - 1, h - 2, h // 2 - 1, 3 * h // 2 - 4]
check(okb, "closed forms R2 R3 R4")
print(f"(b) e_j(V_1) = ζ^(2j+C(j,2))[h−2;j]; (R2),(R3),(R4) exact with torsion (sign, c) = {tors}; v = h/2−1, h−2, h/2−1, 3h/2−4: {okb}  [{time.time()-t0:.0f}s]", flush=True)
# (c) product formula, S-units, primes, and the band as a relative trace
okc = True; found = {}
for h in (32, 64):
    j = h // 2 - 1; sun = []
    for d in range(1, 9):
        x = record_packed([v for v in range(h) if v not in (0, d)], h, j); v = val(x, h); N = norm(x, h); m = abs(N) >> v2(abs(N))
        okc = okc and v2(abs(N)) == v
        if m == 1: sun.append(d)
        else: found[(h, d)] = factor_small(m)
    okc = okc and sun == ([1, 2, 3, 4, 8] if h == 32 else [1, 2, 3, 4])
    print(f"(c) h={h}: S-unit two-wall records at d = {sun}; odd parts at d = 5, 6, 7 have {[found[(h, d)] and sum(f.bit_length() - 1 for f in found[(h, d)]) for d in (5, 6, 7)]} bits (sum over listed factors)  [{time.time()-t0:.0f}s]", flush=True)
random.seed(7); h = 32; j = 15; V = [v for v in range(h) if v not in (0, 16)]; cnt = 0
for _ in range(12):
    T = [v + h * random.randint(0, 1) for v in V]; x = record_packed(T, h, j); N = norm(x, h); v = val(x, h)
    okc = okc and v2(abs(N)) == v; m = abs(N) >> v; cnt += m == 1; found[(h, ('section', _))] = factor_small(m)
okc = okc and cnt == 0
res_ok = all(all(f % (2 * key[0]) in (1, 2 * key[0] - 1) for f in fs) for key, fs in found.items())
okc = okc and res_ok
print(f"(c) 12 random sections of V_16 at h=32: {cnt} S-units; every odd factor/cofactor found ≡ ±1 mod 2h: {res_ok}  [{time.time()-t0:.0f}s]", flush=True)
for h in (32, 64, 128):
    j = h // 2 - 1; q = h // 4; x = record_packed([v for v in range(h) if v not in (0, 16)], h, j)
    Tr = [0] * h
    for a in range(1, 2 * h, 8): Tr = [p + r for p, r in zip(Tr, conj(x, a, h))]
    band = [0] * h
    for m in range(4): band[q * m] = x[q * m] * (h // 4)
    okc = okc and Tr == band
print(f"(c) band of §85 = (4/h)·Tr_(2h/8)(record), exact at h = 32, 64, 128: {okc}  [{time.time()-t0:.0f}s]", flush=True)
check(okc, "product formula / S-units / trace")
# (d) archimedean side (mpmath)
try:
    import mpmath as mp
    mp.mp.dps = 50; okd = True
    for h in (32, 64):
        j = h // 2 - 1
        for d in (1, 4):
            x = record_packed([v for v in range(h) if v not in (0, d)], h, j); v = val(x, h)
            tot = mp.fsum(mp.log(abs(mp.fsum(coef * mp.expjpi(mp.mpf(a * c) / h) for c, coef in enumerate(x) if coef)), 2) for a in range(1, 2 * h, 2))
            okd = okd and abs(tot - v) < mp.mpf('1e-20')
    h = 4096; s = mp.fsum(mp.log(mp.cot(mp.pi * m / (2 * h))) for m in range(1, h // 2)); const = s - 2 * h * mp.catalan / mp.pi + mp.log(4 * h) / 2
    okd = okd and abs(const) < mp.mpf('2e-3')
    check(okd, "archimedean")
    print(f"(d) Σ_a log2|σ_a(x)| = v(x) exactly for the S-unit records (h = 32, 64; d = 1, 4); log ∏cot(πm/2h) − 2hG/π + ½log(4h) = {mp.nstr(const, 6)} at h = 4096 (→ 0): {okd}  [{time.time()-t0:.0f}s]", flush=True)
except ImportError:
    print("(d) SKIPPED (mpmath not installed): the archimedean checks are recorded in explore99c.log / explore99e.log", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
