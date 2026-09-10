"""NS1003 §110 — THE DISPLACEMENT CALCULUS AND THE SINGLES' RANK LAW AT THE ANTIPODAL WALL.
(a) h_m(ζ^S) = Σ_l C(m+n−1, l+n−1) h_l(w_S), w_s = ζ^s − 1, n = |S| — exact in Z[ζ] (random S at h = 8, 16, 32).
(b) v_2 C(3h/2, b) = log2(h/2) − v_2(b) for 0 < b < h/2: the two-wall record mod 2^{t+1} sees exactly the layers j − b with b ∈ (h/2^{t+1})Z.
(c) e_r(ζ^{[0,h)}) ≡ 1_{2^{v_2 r} Z/h} (mod 2) for 0 < r < h: the half-circle's records are the subgroup indicators (h = 16 … 256).
(d) E_V(X) for V = [0,h)∖{0,h/2}: (1+X)^{h−2} + u^{h/2}X(1+X)^{h−3} + Σ_{a≤k−2} u^{h−2^a}X^{2^a}(1+X)^{h−2^{a+1}−2} + u^{h/2}X^{h/2}(1+X)^{h/2−2} (mod 2).
(e) the k-flip records mod 2: c_G ≡ ζ^{ΣG}[X^{j−k}] (1 + N(X)) / (Q_{W_0}(X) Q_G(X)) in F_2[u]/(u^h), N_r = e_r(ζ^{[0,h)}); crystal h_{j−k}(ζ^{W_0∪G}) ≡ h_{j−k}(w_d, w_G);
    the rank law is a crystal property: rank(crystal) = rank(full) at (32,16), (32,8), (64,16), (64,32) for k = 1, 2 and (128,64) for k = 1.
(f) the singles at d = h/2, exactly mod 2: c_s ≡ 1_{sH} + 1_{x≡s(4)} + 1_{x≡2(4)} + 1_{odd} (s odd), 1_{x≡2(4)} (s ≡ 2 mod 4), 0 (4 | s); H = odd residues in (0, h/2); h = 16 … 256.
(g) the group ring F_2[G], G = (Z/h)^× = <−1> × <5>, a = 1+[−1], b = 1+[5]: θ := θ_H + 1_{1(4)} + 1_{odd} = a·(ψ + b^{h/4−1}), ψ = Σ_{t: 5^t mod h > h/2} (1+b)^t,
    v_b(ψ) = h/8 − 1 (because 5^{h/8} ≡ 1 + h/2 mod h), hence dim F_2[G]·θ = h/8 + 1 and the singles' rank is h/8 + 2 (k = 4 … 12, i.e. h ≤ 4096).
(h) the rank over all walls d at h = 32, 64: h/8 + 2 when 4 | d, h/8 + 3 when v_2(d) ≤ 1 (amends §107's 'independent of the wall pair').
Runs in ≈ 4 min."""
import sys, os, time, random, itertools
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
# ---- exact arithmetic in Z[ζ], ζ^h = −1, vectors of length h
def unit(h): return [1] + [0] * (h - 1)
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def add(A, B): return [a + b for a, b in zip(A, B)]
def cmul(A, B, h):
    out = [0] * h
    for a, x in enumerate(A):
        if x == 0: continue
        for b, y in enumerate(B):
            if y == 0: continue
            c = a + b
            if c >= h: out[c - h] -= x * y
            else: out[c] += x * y
    return out
def hseries(S, h, rmax):
    ser = [unit(h)] + [[0] * h for _ in range(rmax)]
    for s in S:
        for r in range(1, rmax + 1): ser[r] = add(ser[r], cshift(ser[r - 1], s % (2 * h), h))
    return ser
def hser_vals(vals, h, rmax):
    ser = [unit(h)] + [[0] * h for _ in range(rmax)]
    for v in vals:
        for r in range(1, rmax + 1): ser[r] = add(ser[r], cmul(ser[r - 1], v, h))
    return ser
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def bitsv(vec): return sum(((x % 2) & 1) << i for i, x in enumerate(vec))
# ---- arithmetic mod 2 in R = F_2[ζ]/(ζ^h + 1) = F_2[u]/(u^h), elements as h-bit ints in the ζ-basis
def rot(a, s, h):
    s %= h; return ((a << s) | (a >> (h - s))) & ((1 << h) - 1)
def mulR(a, b, h):
    out = 0
    while b:
        c = b & -b; out ^= rot(a, c.bit_length() - 1, h); b ^= c
    return out
def hser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(1, rmax + 1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def hser_elems(vals, h, rmax):
    ser = [1] + [0] * rmax
    for v in vals:
        for r in range(1, rmax + 1): ser[r] ^= mulR(ser[r - 1], v, h)
    return ser
def eser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(min(rmax, len(S)), 0, -1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def upow_zeta(n, h): return sum(1 << (i % h) for i in range(n + 1) if comb(n, i) % 2) if n < h else 0   # u^n in the ζ-basis
def ind(pred, h): return sum(1 << x for x in range(h) if pred(x))
def rank_of(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
# (a) displacement identity
random.seed(3); oka = True
for h in (8, 16, 32):
    for trial in range(5):
        n = random.randint(1, 7); Sset = random.sample(range(2 * h), n); m = random.randint(0, 9)
        H = hseries(Sset, h, m)
        W = [add(cshift(unit(h), s % (2 * h), h), [-1] + [0] * (h - 1)) for s in Sset]
        Hw = hser_vals(W, h, m); rhs = [0] * h
        for l in range(m + 1): rhs = add(rhs, [comb(m + n - 1, l + n - 1) * x for x in Hw[l]])
        oka = oka and H[m] == rhs
print(f"(a) displacement identity h_m(ζ^S) = Σ_l C(m+n−1, l+n−1) h_l(w_S), exact at h = 8, 16, 32: {oka}  [{time.time()-t0:.0f}s]", flush=True)
check(oka, "displacement identity")
# (b) Kummer profile
okb = True
for k in range(5, 13):
    h = 1 << k
    for b in range(1, h // 2):
        c = comb(3 * h // 2, b); v = (c & -c).bit_length() - 1
        okb = okb and v == k - 1 - ((b & -b).bit_length() - 1)
print(f"(b) v_2 C(3h/2, b) = log2(h/2) − v_2(b) for 0 < b < h/2, h = 32 … 4096: {okb}", flush=True)
check(okb, "Kummer profile")
# (c),(d),(f): half-circle subgroup lemma, explicit E_V, singles at the antipodal wall
for h in (16, 32, 64, 128, 256):
    k = h.bit_length() - 1; j = h // 2 - 1; d = h // 2
    E = eser_bits(list(range(h)), h, h - 1)
    okc = all(E[r] == ind(lambda x, r=r: x % (r & -r) == 0, h) for r in range(1, h))
    V = [v for v in range(h) if v not in (0, d)]
    EV = eser_bits(V, h, h - 2)
    def coef(m):
        c = 1 if comb(h - 2, m) % 2 else 0
        if m >= 1 and comb(h - 3, m - 1) % 2: c ^= upow_zeta(h // 2, h)
        for a in range(k - 1):
            e = 1 << a
            if m >= e and comb(h - 2 * e - 2, m - e) % 2: c ^= upow_zeta(h - e, h)
        if m >= h // 2 and comb(h // 2 - 2, m - h // 2) % 2: c ^= upow_zeta(h // 2, h)
        return c
    okd = all(EV[m] == coef(m) for m in range(h - 1))
    one2 = ind(lambda x: x % 4 == 2, h); oneodd = ind(lambda x: x % 2 == 1, h)
    okf = True; recs = {}
    for s in V:
        c = 0
        for m in range(j): c ^= rot(EV[m], s * (j - m), h)     # c_s = ζ^s e_{j−1}(V∖{s}) = Σ_m e_m(V) ζ^{s(j−m)}  (mod 2)
        recs[s] = c
        if s % 2 == 1: pred = ind(lambda x: any((s * mm) % h == x for mm in range(1, h // 2, 2)), h) ^ ind(lambda x: x % 4 == s % 4, h) ^ one2 ^ oneodd
        elif s % 4 == 2: pred = one2
        else: pred = 0
        okf = okf and c == pred
    rk = rank_of(list(recs.values()))
    if h == 32:   # the mod-2 records used here agree with the exact records reduced mod 2
        okx = all(recs[s] == rot(bitsv(layers_packed_all([v for v in V if v != s], h, j - 1)[j - 1]), s, h) for s in V)
        check(okx, "mod-2 singles vs exact records at h=32"); print(f"    (mod-2 singles == exact records mod 2 at h=32: {okx})")
    print(f"(c,d,f) h={h}: e_r(half-circle) ≡ 1_(<r>): {okc}; E_V explicit at d=h/2: {okd}; singles ≡ 1_sH + 1_(≡s mod 4) + 1_(2 mod 4) + 1_odd / 1_(2 mod 4) / 0: {okf}; rank {rk} = h/8+2 = {h//8+2}: {rk == h//8+2}  [{time.time()-t0:.0f}s]", flush=True)
    check(okc and okd and okf and rk == h // 8 + 2, f"antipodal singles h={h}")
# (e) the k-flip records mod 2 via (1+N)/(Q_{W0} Q_G); crystal = h_{j−k}(w_d, w_G); rank(crystal) = rank(full)
for h, d, kmax in ((32, 16, 2), (32, 8, 2), (64, 16, 2), (64, 32, 2), (128, 64, 1)):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]
    E = eser_bits(list(range(h)), h, j)
    oke = True; okw = True; ranks = []
    for kk in range(1, kmax + 1):
        full = []; cry = []
        for G in itertools.combinations(V, kk):
            m = j - kk
            direct = rot(bitsv(layers_packed_all([v for v in V if v not in G], h, m)[m]), sum(G), h)
            H = hser_bits([0, d] + list(G), h, m); x = H[m]
            for r in range(1, m + 1): x ^= mulR(E[r], H[m - r], h)
            oke = oke and rot(x, sum(G), h) == direct
            W = [rot(1, d, h) ^ 1] + [rot(1, g, h) ^ 1 for g in G]        # w = ζ^g + 1
            okw = okw and hser_elems(W, h, m)[m] == H[m]
            full.append(direct); cry.append(rot(H[m], sum(G), h))
        ranks.append((rank_of(full), rank_of(cry)))
    print(f"(e) (h,d)=({h},{d}): c_G ≡ ζ^ΣG [X^(j−k)] (1+N)/(Q_W0 Q_G) for k ≤ {kmax}: {oke}; crystal ≡ h_(j−k)(w_d, w_G): {okw}; ranks (full, crystal) = {ranks}  [{time.time()-t0:.0f}s]", flush=True)
    check(oke and okw and all(a == b for a, b in ranks), f"k-flip formula ({h},{d})")
# (g) the group ring: v_b(ψ) = h/8 − 1, dim F_2[G]θ = h/8 + 1, 5^{h/8} ≡ 1 + h/2
okg = True
for k in range(4, 13):
    h = 1 << k
    U = [t for t in range(h // 4) if pow(5, t, h) > h // 2]
    vb = next((n for n in range(h // 4) if sum(1 for t in U if (n & ~t) == 0) % 2 == 1), None)
    theta = ind(lambda x: x % 2 == 1 and x < h // 2, h) ^ ind(lambda x: x % 4 == 1, h) ^ ind(lambda x: x % 2 == 1, h)
    orbit = [sum(1 << ((s * x) % h) for x in range(h) if theta >> x & 1) for s in range(1, h, 2)]
    rk = rank_of(orbit)
    okg = okg and vb == h // 8 - 1 and rk == h // 8 + 1 and pow(5, h // 8, h) == 1 + h // 2 and len(U) == h // 8
    print(f"(g) h={h:5d}: v_b(ψ) = {vb} (h/8−1 = {h//8-1}); dim F_2[G]·θ = {rk} (h/8+1 = {h//8+1}); 5^(h/8) ≡ 1 + h/2 mod h: {pow(5, h // 8, h) == 1 + h // 2}", flush=True)
check(okg, "group-ring rank")
# (h) rank over all walls d (full records mod 2, via E_{V_d})
for h in (32, 64):
    j = h // 2 - 1; table = {}
    for d in range(1, h):
        V = [v for v in range(h) if v != d and v != 0]; EV = eser_bits(V, h, j)
        recs = []
        for s in V:
            c = 0
            for m in range(j): c ^= rot(EV[m], s * (j - m), h)
            recs.append(c)
        table[d] = rank_of(recs)
    v2 = lambda d: (d & -d).bit_length() - 1
    okh = all(table[d] == h // 8 + 2 + (1 if v2(d) <= 1 else 0) for d in table)
    print(f"(h) h={h}: singles' rank over all d: 4|d → {sorted(set(table[d] for d in table if d % 4 == 0))}, v_2(d) ≤ 1 → {sorted(set(table[d] for d in table if d % 4 != 0))}; law h/8+2+[v_2 d ≤ 1]: {okh}  [{time.time()-t0:.0f}s]", flush=True)
    check(okh, f"rank over d at h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
