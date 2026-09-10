"""NS1003 §98 — THE INCOMPLETE q-BINOMIAL SUM: ONE EQUATION FOR THE TWO-WALL RECORD AND ITS NEWTON POLYGON AT y = −1.
P_h(y) = ∏_{s<h}(1+ζ^s y) = Σ_t p_t y^t, p_t = ζ^{C(t,2)}[h;t]_ζ, ζ = ζ_{2h}; L(y) = Σ_{t≤j} p_t y^t its lower half (j = h/2−1);
V_d = [0,h)∖{0,d}; s = v(1−ζ^d) = 2^{v_2 d}; i = ζ^{h/2}.  Checked exactly (v = 𝔭-adic valuation, v(1−ζ) = 1):
  (a) (1 − ζ^d)·e_j(V_d) = i^d·L(−ζ^{−d}) − L(−1)                              (h = 64, 128; d = 1,2,3,4,6,8,16,24);
  (b) v(p_t) = h − 2^{v_2 t} for 0 < t < h (Kummer form of §91's q-Legendre)      (h = 32, 64, 128);
  (c) the Newton polygon at y = −1, L(−y) = Σ_n c_n (y−1)^n, c_n = Σ_{t≤j}(−1)^t C(t,n) p_t:  v(c_0) = 0, v(c_1) = 2h − 6,
      v(c_n) = 3h/2 − 6 − δ_n for 2 ≤ n < 5h/16, n ≠ h/8, with the universal closed form
        δ_n = n − 1 − 2^{v_2(n−1)}  (n odd),   δ_n = n + 2^{v_2 n + 1} − 6 + [bit v_2(n)+1 of n]·2^{v_2 n}  (n even),
      and the vertices v(c_{h/8}) = h, v(c_{h/4}) = 3h/4, v(c_{3h/8}) = 7h/8, v(c_{h/2−1}) = h − 1         (h = 64, 128, 256);
  (d) every two-wall law of §96(b) is one feature of the polygon: v(e_j(V_d)) = h/2 − 1 (d odd), h − 2 (d ≡ 2 mod 4) from the
      twist (i^d − 1)L(−ζ^{−d}); for 4 | d, d ≠ h/2, v(e_j(V_d)) = min_n (v(c_n) + n s) − s with a unique minimising term
      (n = 2 for 8 ≤ s ≤ h/4: the simple zero; n = h/8 for s = 4); at d = h/2 the terms n = 1, 2 tie at 5h/2 − 6 and the
      record sits at 5h/2 − 6 (the sum at 3h − 6)                                                      (h = 64, 128, 256);
  (e) the full product is flat at y = −1: F_n := [u^n]P_h(−1+u) has v(F_n) ≥ kh/2 − W_{n−1} (W_m = sum of the m largest weights
      2^{v_2 s}, 0 < s < h), with equality iff n is a power of two, v(F_{2^a}) = (k−a)h/2; and the reflection
      c_n = i·R_n + (−1)^n F_n with R_n = Σ_{t≤h/2} C(h−t,n) ζ^t p_t (the q-binomial symmetry p_{h−t} = −i(−ζ)^t p_t)   (h = 64, 128; n ≤ 11);
  (f) the moments of §96(f): v(M_n) = 3h/2 − 6 − δ_{n+1} (M_n ↔ c_{n+1}); in particular δ^M_7 = 26 = h/2 − 6 at h = 64 (the vertex
      c_{h/8}) and 18 at h = 128, 256 — §96(f)'s "universal 26" corrected in place;
  (g) the one-wall records are cyclotomic units with N_{ℚ(ζ_{4h})/ℚ(ζ_{2h})}(u_{2h}) = u_h², u_h = e_{h/2−1}([1,h))   (h = 16, 32).
Runs in ≈ 1 min.  Scratch: explore98f.py/.log (+ explore98f_512.log for h = 512), explore98g.py."""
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
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def record_packed(V, h, j): return layers_packed_all(V, h, j)[j]
def delta_closed(n):
    if n % 2: return n - 1 - (1 << v2(n - 1))
    b = v2(n); return n + (1 << (b + 1)) - 6 + ((1 << b) if (n >> (b + 1)) & 1 else 0)
def vv(A, h): return val(A, h) if any(A) else None
def Lvalue(P, y, h, j):
    L = [0] * h; pw = unit(h)
    for t in range(j + 1):
        L = [a + b for a, b in zip(L, cmul(P[t], pw, h))]; pw = cmul(pw, y, h)
    return L
for h in (64, 128, 256):
    k = h.bit_length() - 1; j = h // 2 - 1; P = layers_packed_all(list(range(h)), h, j)
    cs = []
    for n in range(j + 1):
        c = [0] * h
        for t in range(n, j + 1):
            w = comb(t, n) * (1 if t % 2 == 0 else -1); c = [a + w * b for a, b in zip(c, P[t])]
        cs.append(c)
    vc = [val(c, h) for c in cs]; base = 3 * h // 2 - 6
    okc = vc[0] == 0 and vc[1] == 2 * h - 6 and all(vc[n] == base - delta_closed(n) for n in range(2, 5 * h // 16) if n != h // 8) \
        and vc[h // 8] == h and vc[h // 4] == 3 * h // 4 and vc[3 * h // 8] == 7 * h // 8 and vc[j] == h - 1
    check(okc, f"polygon h={h}")
    print(f"(c) h={h}: v(c_n) = {vc[:12]}…; unit, 2h−6, closed form on 2 ≤ n < 5h/16 ∖ {{h/8}}, vertices h, 3h/4, 7h/8, h−1: {okc}  [{time.time()-t0:.0f}s]", flush=True)
    # (d) the laws from the polygon
    ds = sorted(set([1, 2, 3, 4, 6, 8, 12, 16, 20, 24, 32, 48, 64, 96, 128, 192]) & set(range(1, h)))
    okd = True; used = []
    for d in ds:
        s = 1 << v2(d); meas = val(record_packed([v for v in range(h) if v not in (0, d)], h, j), h)
        terms = sorted((vc[n] + n * s, n) for n in range(1, j + 1)); m0, n0 = terms[0]; tie = terms[1][0] == m0
        if d == h // 2: pred = 5 * h // 2 - 6; ok = tie and {terms[0][1], terms[1][1]} == {1, 2} and m0 == pred and meas == pred; used.append("tie")
        elif d % 4 == 0: pred = m0 - s; ok = (not tie) and meas == pred; used.append(n0)
        elif d % 2 == 0: pred = h - 2; ok = meas == pred and vc[1] + s > h; used.append("2")
        else: pred = h // 2 - 1; ok = meas == pred; used.append("i")
        okd = okd and ok
    check(okd, f"laws h={h}")
    print(f"(d) h={h}: measured = polygon prediction at d = {ds}: {okd}; dominant term: {used}  [{time.time()-t0:.0f}s]", flush=True)
    # (f) moments ↔ c_{n+1}
    Ms = []
    for n in range(1, 9):
        M = [0] * h
        for kk in range(j + 1):
            w = comb(kk + 1, n + 1) * (1 if kk % 2 == 0 else -1)
            if w: M = [a + w * b for a, b in zip(M, P[j - kk])]
        Ms.append(val(M, h))
    okm = all(Ms[n - 1] == vc[n + 1] for n in range(1, 9)) and Ms[6] == base - (26 if h == 64 else 18)
    check(okm, f"moments h={h}")
    print(f"(f) h={h}: v(M_n), n=1..8 = {Ms} = v(c_{{n+1}}): {okm}; δ^M_7 = {base - Ms[6]}  [{time.time()-t0:.0f}s]", flush=True)
    if h <= 128:
        # (a) the equation, general d
        oka = True
        for d in (1, 2, 3, 4, 6, 8, 16, 24):
            G = record_packed([v for v in range(h) if v not in (0, d)], h, j)
            L = Lvalue(P, [-x for x in cshift(unit(h), (-d) % (2 * h), h)], h, j)
            lhs = cmul([x - z for x, z in zip(unit(h), cshift(unit(h), d, h))], G, h)
            rhs = [a - b for a, b in zip(cshift(L, (d * h // 2) % (2 * h), h), cs[0])]
            oka = oka and lhs == rhs
        check(oka, f"equation h={h}")
        print(f"(a) h={h}: (1−ζ^d)e_j(V_d) = i^d L(−ζ^−d) − L(−1) exactly, d = 1,2,3,4,6,8,16,24: {oka}  [{time.time()-t0:.0f}s]", flush=True)
        # (e) flatness and reflection
        PA = layers_packed_all(list(range(h)), h, h)
        W = sorted([1 << v2(s) for s in range(1, h)], reverse=True); tot = sum(W); oke = tot == k * h // 2
        for n in range(1, 12):
            F = [0] * h
            for t in range(n, h + 1):
                w = comb(t, n) * (1 if (t - n) % 2 == 0 else -1); F = [a + w * b for a, b in zip(F, PA[t])]
            R = [0] * h
            for t in range(h // 2 + 1):
                w = comb(h - t, n); R = [a + w * b for a, b in zip(R, cshift(PA[t], t, h))]
            R = cshift(R, h // 2, h)
            bound = tot - sum(W[:n - 1]); vf = vv(F, h); pow2 = n & (n - 1) == 0
            oke = oke and (vf == bound if pow2 else vf > bound) and (not pow2 or vf == (k - v2(n)) * h // 2)
            oke = oke and cs[n] == [x + (1 if n % 2 == 0 else -1) * f for x, f in zip(R, F)]
        check(oke, f"flatness h={h}")
        print(f"(e) h={h}: v(F_n) ≥ kh/2 − W_(n−1), equality iff n = 2^a with v(F_2^a) = (k−a)h/2; c_n = i R_n + (−1)^n F_n, n ≤ 11: {oke}  [{time.time()-t0:.0f}s]", flush=True)
# (b) v(p_t) = h − 2^{v_2 t}
okb = True
for h in (32, 64, 128):
    PA = layers_packed_all(list(range(h)), h, h)
    okb = okb and all(val(PA[t], h) == h - (1 << v2(t)) for t in range(1, h)) and val(PA[0], h) == 0 and val(PA[h], h) == 0
check(okb, "v(p_t)")
print(f"(b) v(p_t) = h − 2^(v_2 t) for 0 < t < h, h = 32, 64, 128: {okb}  [{time.time()-t0:.0f}s]", flush=True)
# (g) the one-wall records are norm-compatible cyclotomic units: N_{4h/2h}(u_{2h}) = u_h^2
okg = True
for h in (16, 32):
    H = 2 * h; u = record_packed(list(range(1, H)), H, H // 2 - 1)               # level 2h, ζ_{4h}
    conj = [(-x if c % 2 else x) for c, x in enumerate(u)]                        # ζ_{4h} ↦ −ζ_{4h}
    N = cmul(u, conj, H)
    uh = record_packed(list(range(1, h)), h, h // 2 - 1); sq = cmul(uh, uh, h)
    emb = [0] * H
    for c, x in enumerate(sq): emb[2 * c] += x                                    # ζ_{2h} = ζ_{4h}^2
    okg = okg and N == emb
check(okg, "norm compatibility")
print(f"(g) N_(4h/2h)(u_2h) = u_h^2 for the one-wall records, h = 16, 32: {okg}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
