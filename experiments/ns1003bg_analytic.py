"""NS1003 §92 — THE ANALYTIC REDUCTION of (C0): the ℤ[ζ_8]-component of the ground record in terms of explicit objects.  Checked exactly:
  (a) the criterion: v_8 π_q(e_j(V)) = min_i (i + 4 v_2 r_i) with r_i = Σ_m Δ_{qm} binom(m,i); at h = 64 … 512 all four Δ_{qm} ≡ 0 mod 4 and
      r_1 ≡ 4 mod 8 (G = 9); at h = 1024, r_0 ≡ 4 mod 8 (G = 8);
  (b) the one-wall record is an explicit unit product: e_j([1,h)) = ζ^{j+j(j−1)/2} ∏_{i=1}^{j} (1 − ζ^{h/2+i})/(1 − ζ^i), anti-self-conjugate
      (Δ_0 = 0, Δ_c = Δ_{h−c}); its four component coefficients are (0, 45, 19 or 51, 45) mod 64 at every h = 64 … 512;
  (c) the smearing identity: (1−ζ^{16})^{-1} = ½ Σ_{i<h/16} ζ^{16i}, so e_j(V) = ½ Σ_i ζ^{16i}[e_j(V_0) − ζ^{16} e_j(V_{16})] and the two-wall
      component is half the alternating sum of the one-wall components over the orbit of the wall;
  (d) the plain coset counts P_c = N_c + N_{c+h} of the one-wall set are explicit by q-Lucas: P_c = h^{-1} Σ_{u∈μ_h} u^{−c} u^{j+j(j−1)/2}[h−1;j]_u
      with [h−1;j]_u = binom(h/o−1, h/(2o)−1) for ord u = o ≤ h/2 and (−1)^j u^{−j(j+1)/2} for o = h — exact in ℤ[ζ_h];
      the antipodal difference Δ_c = 2N_c − P_c, i.e. N_c mod 4, is what (C0) needs and what no expansion supplies;
  (e) the one-wall record is a cotangent product: e_j([1,h)) = ∏_{m≤j}(1+ζ^m)/(1−ζ^m) = i^j ∏_{m≤j} cot(πm/2h), so the residual parity is a
      cotangent-product sum over the dilations, Δ_c = (i^j/h) Σ_{a odd} ζ^{−ac} ∏_m cot(πam/2h);
  (f) the one-wall counts obey a mod-16 law off 4ℤ: N_c ≡ 0 (4) for c ≡ ±3, ≡ 2 for c ≡ ±5, odd for c ≡ ±1, ±2, ±7, even for c ≡ ±6 (mod 16),
      while on c ≡ 0 mod 4 — exactly the positions of the component — all residues occur (h = 32 … 256).
Runs in ≈ 3 minutes (the h = 1024 record; plus the import of ns1003ba_decimation)."""
import sys, os, time
from math import comb, gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, val, v2
from ns1003ba_decimation import mul8, add8, val8
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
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
        out[cc] += sg * x
    return out
def unit(h): return [1] + [0] * (h - 1)
def four(D, h): q = h // 4; return [D[q * m] for m in range(4)]
def rs(f): return [sum(f[m] * comb(m, i) for m in range(4)) for i in range(4)]
def record_packed(V, h, j):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in V:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; Nj = [(N[j] >> (FB * c)) & f for c in range(n)]
    return [Nj[c] - Nj[c + h] for c in range(h)], Nj
print("(a) the criterion and the residues of the four antipodal differences", flush=True)
for h in (64, 128, 256, 512, 1024):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; D, _ = record_packed(V, h, j); f = four(D, h); r = rs(f)
    G = min(i + 4 * v2(r[i]) for i in range(4)); check(G == val8(f), f"criterion h={h}")
    print(f"  h={h}: Δ_(0,q,2q,3q) mod 8 = {[x % 8 for x in f]}, r_i mod 8 = {[x % 8 for x in r]}, G = {G}  [{time.time()-t0:.0f}s]", flush=True)
    check(all(x % 4 == 0 for x in f), f"Δ ≡ 0 mod 4 h={h}")
    check((h <= 512 and r[1] % 8 == 4 and r[0] % 8 == 0 and G == 9) or (h == 1024 and r[0] % 8 == 4 and G == 8), f"digit h={h}")
print("(b) the one-wall record as a unit product, its symmetry and its stable component", flush=True)
stab = []
for h in (64, 128, 256, 512):
    j = h // 2 - 1; A, _ = record_packed(list(range(1, h)), h, j)
    check(A[0] == 0 and all(A[c] == A[h - c] for c in range(1, h)), f"one-wall symmetry h={h}")
    if h <= 256:
        num = unit(h); den = unit(h)
        for i in range(1, j + 1):
            num = cmul(num, [x - y for x, y in zip(unit(h), cshift(unit(h), h // 2 + i, h))], h)
            den = cmul(den, [x - y for x, y in zip(unit(h), cshift(unit(h), i, h))], h)
        check(cmul(A, den, h) == cshift(num, (j + j * (j - 1) // 2) % (2 * h), h), f"one-wall product h={h}")
    stab.append([x % 64 for x in four(A, h)])
print(f"  product formula exact (h ≤ 256), Δ_0 = 0 and Δ_c = Δ_(h−c) (h ≤ 512); component coefficients mod 64: {stab}  [{time.time()-t0:.0f}s]", flush=True)
check(all(s[0] == 0 and s[1] == 45 and s[3] == 45 and s[2] in (19, 51) for s in stab), "stable component")
print("(c) the smearing identity", flush=True)
for h in (64, 128, 256):
    j = h // 2 - 1; d = 16; V = [v for v in range(h) if v not in (0, d)]
    G = delta_exact(V, [0] * len(V), h, j); A = delta_exact(list(range(1, h)), [0] * (h - 1), h, j); B = delta_exact([v for v in range(h) if v != d], [0] * (h - 1), h, j)
    acc = [0] * h
    for i in range(h // 16): acc = [x + y - z for x, y, z in zip(acc, cshift(A, 16 * i, h), cshift(B, 16 * (i + 1), h))]
    ok = all(x % 2 == 0 for x in acc) and [x // 2 for x in acc] == G; check(ok, f"smearing h={h}")
    print(f"  h={h}: e_j(V) = ½ Σ_i ζ^{{16i}}[e_j(V_0) − ζ^16 e_j(V_16)] exactly: {ok}  [{time.time()-t0:.0f}s]", flush=True)
print("(d) q-Lucas closed form for the plain coset counts of the one-wall set, exact in ℤ[ζ_h]", flush=True)
for h in (64, 128, 256):
    j = h // 2 - 1; hh = h // 2   # ℤ[ζ_h] vectors of length h/2, ζ_h^{h/2} = −1
    _, N = record_packed(list(range(1, h)), h, j); ok = True
    for c in (0, h // 4, h // 2, 3 * h // 4, 1, 5, 17):
        tot = [0] * hh
        for a in range(h):
            o = h // gcd(a, h) if a else 1
            if o <= h // 2: coef = comb(h // o - 1, h // (2 * o) - 1); expo = a * (-c + j + j * (j - 1) // 2)
            else: coef = (-1) ** j; expo = a * (-c + j + j * (j - 1) // 2 - j * (j + 1) // 2)
            tot = [x + y for x, y in zip(tot, cshift([coef] + [0] * (hh - 1), expo % h, hh))]
        ok &= all(x % h == 0 for x in tot) and tot[0] // h == N[c] + N[c + h] and all(x == 0 for x in tot[1:])
    check(ok, f"q-Lucas coset counts h={h}")
    print(f"  h={h}: P_c = N_c + N_(c+h) by q-Lucas (binomials × root-of-unity sums) for 7 positions: {ok}  [{time.time()-t0:.0f}s]", flush=True)
print("(e) the cotangent form e_j([1,h)) = ∏_{m≤j}(1+ζ^m)/(1−ζ^m) = i^j ∏ cot(πm/2h), exact; (f) the mod-16 law of the one-wall counts N_c mod 4", flush=True)
import cmath, math
LAW = {1: {1, 3}, 15: {1, 3}, 7: {1, 3}, 9: {1, 3}, 2: {1, 3}, 14: {1, 3}, 3: {0}, 13: {0}, 5: {2}, 11: {2}, 6: {0, 2}, 10: {0, 2}}
for h in (32, 64, 128, 256):
    j = h // 2 - 1; A, N = record_packed(list(range(1, h)), h, j)
    if h <= 128:
        num = unit(h); den = unit(h)
        for m in range(1, j + 1):
            num = cmul(num, [x + y for x, y in zip(unit(h), cshift(unit(h), m, h))], h); den = cmul(den, [x - y for x, y in zip(unit(h), cshift(unit(h), m, h))], h)
        check(cmul(A, den, h) == num, f"cotangent product h={h}")
    emb = sum(A[c] * cmath.exp(1j * math.pi * c / h) for c in range(h)); cotp = (1j) ** j * math.prod(1 / math.tan(math.pi * m / (2 * h)) for m in range(1, j + 1))
    check(abs(emb - cotp) < 1e-9 * abs(cotp), f"cotangent embedding h={h}")
    law = all(N[c] % 4 in LAW[c % 16] for c in range(2 * h) if c % 4 != 0); check(law, f"mod-16 law h={h}")
    free = sorted(set(N[c] % 4 for c in range(0, 2 * h, 4)))
    print(f"  h={h}: product exact (h ≤ 128) and embedding = i^j ∏cot: True; N_c mod 4 obeys the mod-16 law off 4ℤ: {law}; on 4ℤ the residues {free}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
