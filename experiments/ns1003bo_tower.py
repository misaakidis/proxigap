"""NS1003 §101 — THE TOWER FORM OF THE MASTER EQUATION, THE TOWER LEMMA FOR THE q-BINOMIALS, AND THE SHELLS.
ζ = ζ_{2h}, i = ζ^{h/2}, ζ_8 = ζ^{h/4}, q = ζ_{4h} (the next level), Q_h(x) = ∏_{s<h}(x − ζ^s), Λ = x^{−h/2}[Q_h]_{deg>h/2} (the master polynomial
of §100 at the middle layer), V_d = [0,h)∖{0,d}, j = h/2−1.  Checked exactly:
  (a) the tower recursion  Q_{2h}(x) = i·Q_h(x)·Q_h(x/ζ_{4h})                                         (h = 4, 8, 16, 32);
  (b) the tower lemma  [2h;2t]_q = [h;t]_{q²} · q^{−t²} ∏_{m odd<2t} (1+q^m)/(1−q^m)  (exact, all t ≤ h; h = 16, 32), hence
      [2h;2t]_q ≡ q^{−t²}[h;t]_{q²} (mod 𝔭_{4h}^{v + 2h − 1}) — a q-binomial is tower-invariant to within one octave less one digit
      (the congruence exponent measured: v + 2h − 1 for t odd, v + 2h + 2^{a+2} − 6 for v_2 t = a ≥ 1; h = 16, 32);
  (c) the twist lemma  Δ_{0,d}[x^n] = (1 − ζ^{dn})/(1 − ζ^d): for d = 16 the shells t ≡ 0 (mod h/8) of Λ are killed, the shell
      t ∈ (h/16)(2ℤ+1) carries the factor 2, the shell t ∈ (h/32)(2ℤ+1) the factor 1 ∓ i = √2·ζ_8^{∓1}, the shell (h/64)(2ℤ+1) the
      factor 1 − ζ_8^{∓u} (one digit)                                                                                (h = 64…256);
  (d) shells: Λ = Σ_a Λ^{(a)}, Λ^{(a)} = Σ_{v_2 t = a}(−1)^t p_t x^{h/2−t}; for the prize family d = 16 the odd shell a = 0 alone carries the
      valuation 3h/2 − 6 + 16 of e_j(V_16), and the band digit (v_8 = 9, (r_0,r_1) ≡ (0,4) mod 8) is carried by the single shell
      a = log_2(h/32) (8 terms, t = (h/32)·u, u odd < 16), every other shell having v_8 ≥ 10                          (h = 64, 128, 256);
  (e) p_t(1 − ζ^t) = 2ζ^{C(t,2)}[h−1;t−1]_ζ with [h−1;t−1] a unit, for odd t                                            (h = 64);
  (f) the singles c_s = ζ^sΔ_{0,16,s}[Λ] (the phase ζ^s rotates the band) are NOT carried by one shell: at h = 128, for s = 1..8 at least
      two shells sit at v_8 ≤ 8.
Runs in ≈ 1 min.  Scratch: explore101*.py/.log (explore101b.log: h = 512, 1024)."""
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
def om(a, h): return sub(unit(h), cshift(unit(h), a % (2 * h), h))
def op(a, h): return add(unit(h), cshift(unit(h), a % (2 * h), h))
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def qbin(n, k, H): r = layers_packed_all(list(range(n)), H, k)[k]; return cshift(r, (-comb(k, 2)) % (2 * H), H)
def inv_one_minus(m, h):
    m %= 2 * h; g = 1
    while (m * g) % (2 * h): g += 1
    S = [0] * h
    for i in range(g // 2): S = add(S, cshift(unit(h), (i * m) % (2 * h), h))
    return S
def div_one_minus(y, m, h):
    z = cmul(y, inv_one_minus(m, h), h); assert all(c % 2 == 0 for c in z); return [c // 2 for c in z]
def band_info(x, h):
    q = h // 4; comp = [x[q * m] for m in range(4)]
    r = [sum(comp[m] * comb(m, i) for m in range(4)) for i in range(4)]
    return min((i + 4 * v2(r[i]) if r[i] else 10**6) for i in range(4)), [ri % 8 for ri in r[:2]]
# (a) tower recursion
def polymul_roots(roots, H):
    P = [unit(H)]
    for r in roots:
        newP = [[0] * H for _ in range(len(P) + 1)]
        for d, c in enumerate(P): newP[d + 1] = add(newP[d + 1], c); newP[d] = sub(newP[d], cshift(c, r, H))
        P = newP
    return P
oka = True
for h in (4, 8, 16, 32):
    H = 2 * h; Q2h = polymul_roots(list(range(H)), H); Qe = polymul_roots([2 * u for u in range(h)], H)
    Qr = [cshift(c, (-d) % (2 * H), H) for d, c in enumerate(Qe)]; prod = [[0] * H for _ in range(H + 1)]
    for d1, c1 in enumerate(Qe):
        for d2, c2 in enumerate(Qr): prod[d1 + d2] = add(prod[d1 + d2], cmul(c1, c2, H))
    oka = oka and [cshift(c, h, H) for c in prod] == Q2h
check(oka, "tower recursion"); print(f"(a) Q_2h(x) = i·Q_h(x)·Q_h(x/ζ_4h), h = 4…32: {oka}  [{time.time()-t0:.0f}s]", flush=True)
# (b) tower lemma
okb = True; expo = {}
for h in (16, 32):
    H = 2 * h
    for t in range(1, h + 1):
        A = qbin(2 * h, 2 * t, H); b = qbin(h, t, h); B = [0] * H
        for c, x in enumerate(b): B[2 * c] += x
        R = cshift(B, (-t * t) % (2 * H), H)
        for m in range(1, 2 * t, 2): R = cmul(R, op(m, H), H)
        Lft = A
        for m in range(1, 2 * t, 2): Lft = cmul(Lft, om(m, H), H)
        okb = okb and Lft == R
        Bp = cshift(B, (-t * t) % (2 * H), H); D = sub(A, Bp); N = val(D, H) if any(D) else 10**6; vA = val(A, H)
        okb = okb and N >= vA + 2 * h - 1
        D2 = add(A, Bp); N2 = val(D2, H) if any(D2) else 10**6
        if max(N, N2) < 10**6: expo.setdefault(v2(t), set()).add(max(N, N2) - vA - 2 * h)
check(okb, "tower lemma"); print(f"(b) [2h;2t]_q = [h;t]_q² · q^(−t²) ∏_(m odd<2t)(1+q^m)/(1−q^m) exact, and ≡ q^(−t²)[h;t] mod 𝔭^(v+2h−1): {okb}; measured N − v − 2h by shell a = {dict(sorted(expo.items()))}  [{time.time()-t0:.0f}s]", flush=True)
# (c),(d) shells of the ground record
okc = True; okd = True
for h in (64, 128, 256):
    j = h // 2 - 1; k = h.bit_length() - 1; d = 16; P = layers_packed_all(list(range(h)), h, j)
    full = [0] * h; rows = {}
    for a in range(k):
        ts = [t for t in range(1, j + 1) if v2(t) == a]
        if not ts: continue
        num = [0] * h
        for t in ts:
            n = h // 2 - t
            tw = sub(unit(h), cshift(unit(h), (d * n) % (2 * h), h))           # 1 − ζ^{dn}
            # (c) twist lemma: Δ_{0,d}[x^n] = (1−ζ^{dn})/(1−ζ^d) = h_{n−1}(1, ζ^d) = Σ_{b<n} ζ^{db}
            if t == ts[0]:
                hn = [0] * h
                for bb in range(n): hn = add(hn, cshift(unit(h), (d * bb) % (2 * h), h))
                okc = okc and cmul(hn, om(d, h), h) == tw
            term = cmul(P[t], tw, h); num = add(num, term) if t % 2 == 0 else sub(num, term)
        if any(num):
            dd = [-c for c in div_one_minus(num, d, h)]; full = add(full, dd); rows[a] = (val(dd, h), band_info(dd, h))
        else: rows[a] = 'zero'
    okc = okc and all(rows[a] == 'zero' for a in (k - 3, k - 2, k - 1) if a in rows)
    vfull = val(full, h); bfull = band_info(full, h)
    okd = okd and vfull == 3 * h // 2 + 10 and rows[0][0] == vfull and all(rows[a][0] > vfull for a in rows if a != 0 and rows[a] != 'zero')
    okd = okd and bfull == (9, [0, 4]) and rows[k - 5][1] == (9, [0, 4]) and all(rows[a][1][0] >= 10 for a in rows if a != k - 5 and rows[a] != 'zero')
    print(f"(c),(d) h={h} d=16: v(e_j)={vfull}, band={bfull}; shells a → (v, band): {rows}; killed shells a ≥ k−3; valuation from a = 0; digit from a = k−5 = {k-5} only  [{time.time()-t0:.0f}s]", flush=True)
check(okc, "twist lemma / killed shells"); check(okd, "shells")
# (e) odd-t identity
h = 64; P = layers_packed_all(list(range(h)), h, h); Pm = layers_packed_all(list(range(h - 1)), h, h - 1); oke = True
for t in range(1, h, 2):
    lhs = cmul(P[t], om(t, h), h); rhs = cshift([2 * c for c in Pm[t - 1]], (comb(t, 2) - comb(t - 1, 2)) % (2 * h), h)
    oke = oke and lhs == rhs and val(Pm[t - 1], h) == 0
check(oke, "odd shell identity"); print(f"(e) p_t(1−ζ^t) = 2ζ^(C(t,2))[h−1;t−1], [h−1;t−1] a unit, odd t, h=64: {oke}  [{time.time()-t0:.0f}s]", flush=True)
# (f) singles are spread over shells
def div_node(y, b, a, h):
    z = cmul(y, inv_one_minus(a - b, h), h); z = cshift(z, (-b) % (2 * h), h); assert all(c % 2 == 0 for c in z); return [c // 2 for c in z]
def divdiff(vals, nodes, h):
    tab = list(vals); n = len(nodes)
    for level in range(1, n): tab = [div_node(sub(tab[i + 1], tab[i]), nodes[i + level], nodes[i], h) for i in range(n - level)]
    return tab[0]
h = 128; j = 63; k = 7; P = layers_packed_all(list(range(h)), h, j); okf = True
for s in range(1, 9):
    nodes = [0, 16, s]; low = 0
    for a in range(k):
        ts = [t for t in range(1, j + 1) if v2(t) == a]
        vals = []
        for w in nodes:
            v = [0] * h
            for t in ts:
                term = cshift(P[t], (w * (h // 2 - t)) % (2 * h), h); v = add(v, term) if t % 2 == 0 else sub(v, term)
            vals.append(v)
        cs = cshift(divdiff(vals, nodes, h), s, h)          # c_s = (−1)^j ζ^s Δ_{0,16,s}[Λ^{(a)}]: the phase ζ^s rotates the band
        if any(cs) and band_info(cs, h)[0] <= 8: low += 1
    okf = okf and low >= 2
check(okf, "singles spread"); print(f"(f) h=128: for every single s = 1..8 at least two shells have band v_8 ≤ 8 (no digit shell): {okf}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
