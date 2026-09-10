"""NS1003 §120 — RUNGS, FOLDS, AND THE MERKLE TREE.
(a) the fold acts on records as a relative norm: E_T(X)·E_{T+h}(X) = E_S^{(q)}(−X²), S = T mod h, q = ζ² (exact; random sections, h = 16, 32, 64),
    i.e. Σ_{a+b=m} (−1)^b e_a(T) e_b(T) = [2|m](−1)^{m/2} e_{m/2}(S): the folded record is a quadratic form in the level's records.
(b) the Galois-subtree norms: N_8(x) = ∏_{t ≡ 1 (8)} σ_t(x) ∈ Z[ζ_8] (support on multiples of h/4), with fine valuation (h/4)·v(x);
    N_Q(x) = ∏_{t odd} σ_t(x) ∈ Z with v_2(N_Q x) = v(x) — for the ground at h = 16, 32, 64 (at h = 16 the ground's norm is ±2^{3h/2} exactly)
    and for one stored depth-3 witness at h = 128 (v = 384).
(c) the odd part of the ground's norm at h = 64: small prime factors 257², 383², 1279², primes ≡ ±1 mod 2h, exponents multiples of ord_{2h}(p) (§99's factors);
(d) the fold as the norm of the Kummer step X ↦ −X, section-independent: E_T(X)·E_T(−X) = (1 − X^{2h})/((1 − X²)(1 − ζ^{2d}X²)) for every section T of V_d
    (d = 1, 2, 3, 4, h/2, h/2+2 at h = 16, 32), and coefficientwise e_j(T)² = (−1)^j([j+1]_{ζ^{2d}} − 2·Q_j(T)), Q_j = Σ_{a<j}(−1)^a e_a(T)e_{2j−a}(T), every layer;
(e) the D0 layer of the depth theorem (§113) from (d): v([j+1]_{ζ^{2d}}) = 2·2^{v_2 d}(2^{v_2(j+1)} − 1) for h ∤ d(j+1), all d, j at h = 16, 32, 64, and when that is < h
    every section has v(e_j(T)) = 2^{v_2 d}(2^{v_2(j+1)} − 1) (random sections); when h | d(j+1), v(e_j(T)) = h/2 + v(Q_j(T))/2;
(f) the odd part is (E4): in F_257 (the smallest prime with μ_128 ⊂ F_p^×), with ζ of order 128, exactly the dilates t = 55, 73 = −55 of the antipodal ground
    [0,64)∖{0,32} have e_31 = 0 (and for them no other layer vanishes; 14 of the 64 dilates have some vanishing layer) — the factor 257² of (c) is two
    conjugate primes of ℤ[ζ_128] above 257, each containing the ground's middle record once: a section (26 flips) with a vanishing record over F_257.
Runs in ≈ 15 s."""
import sys, os, time, random, json
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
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
def galois(A, t, h):
    out = [0] * h
    for c, x in enumerate(A):
        if x == 0: continue
        cc = (t * c) % (2 * h); sg = 1
        if cc >= h: cc -= h; sg = -1
        out[cc] += sg * x
    return out
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def val(D, h):
    best = None
    for i in range(h):
        s = sum(D[c] * comb(c, i) for c in range(h))
        if s:
            v = i + h * ((s & -s).bit_length() - 1); best = v if best is None else min(best, v)
    return best if best is not None else float('inf')
def polymul_all(A, B, h):
    out = [[0] * h for _ in range(len(A) + len(B) - 1)]
    for i, p in enumerate(A):
        if not any(p): continue
        for jj, q in enumerate(B):
            if not any(q): continue
            out[i + jj] = add(out[i + jj], cmul(p, q, h))
    return out
def E_of(exps, h):
    P = [unit(h)]
    for e in exps: P = polymul_all(P, [unit(h), cshift(unit(h), e % (2 * h), h)], h)
    return P
def order_mod(p, m):
    o = 1; x = p % m
    while x != 1: x = x * p % m; o += 1
    return o
def norms(x, h):
    N8 = unit(h)
    for t in range(1, 2 * h, 8): N8 = cmul(N8, galois(x, t, h), h)
    NZ = N8
    for t in (3, 5, 7):     # cosets of {t ≡ 1 mod 8}: multiply the conjugates σ_t(N8) for t = 1,3,5,7 (Gal(Q(ζ_8)/Q))
        NZ = cmul(NZ, galois(N8, t, h), h)
    return N8, NZ
random.seed(2)
for h in (16, 32, 64):
    j = h // 2 - 1; d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    oka = True
    for trial in range(3):
        F = [s for s in V if random.random() < 0.5]; T = [s + (h if s in F else 0) for s in V]; Th = [(s + h) % (2 * h) for s in T]
        lhs = polymul_all(E_of(T, h), E_of(Th, h), h); S = sorted(set(s % h for s in T)); rhs = [unit(h)]
        for s in S: rhs = polymul_all(rhs, [unit(h), [0] * h, [-x for x in cshift(unit(h), 2 * s, h)]], h)
        oka = oka and len(lhs) == len(rhs) and all(x == y for x, y in zip(lhs, rhs))
    G0 = layers_packed_all(V, h, j)[j]; vg = val(G0, h); N8, NZ = norms(G0, h)
    supp = all(N8[c] == 0 for c in range(h) if c % (h // 4) != 0); v8 = val(N8, h)
    integer = all(NZ[c] == 0 for c in range(1, h)); Nint = NZ[0]; v2N = (Nint & -Nint).bit_length() - 1
    odd = abs(Nint) >> v2N
    okb = supp and v8 == (h // 4) * vg and integer and v2N == vg and (h != 16 or odd == 1)
    facs = []
    if h == 64:
        for p in range(3, 200000, 2):
            if all(p % q for q in range(3, int(p ** 0.5) + 1, 2)):
                e = 0
                while odd % p == 0: odd //= p; e += 1
                if e: facs.append((p, e, order_mod(p, 2 * h)))
        okc = facs == [(257, 2, 1), (383, 2, 2), (1279, 2, 2)] and all(e % o == 0 for _, e, o in facs)
        check(okc, "odd part factors h=64")
    print(f"h={h}: (a) hash rule E_T·E_(T+h) = E_S(−X²): {oka}; (b) N_8(ground) ∈ Z[ζ_8]: {supp}, fine valuation {v8} = (h/4)·{vg}; N_Q(ground) ∈ Z with v_2 = {v2N} = v(ground) {vg}, |N| ≈ 2^{abs(Nint).bit_length()}{', odd part = 1 (a pure power of 2)' if h == 16 else ''}{'; small odd factors ' + str(facs) if h == 64 else ''}  [{time.time()-t0:.0f}s]", flush=True)
    check(oka and okb, f"merkle h={h}")
# (d), (e): the Kummer fold and the quadratic identity; the D0 layer
def polydiv_exact(N, D, h):
    N = [p[:] for p in N]; q = []; dl = D[-1]; c = [i for i in range(h) if dl[i]][0]; sg = dl[c]
    inv = [sg * x for x in cshift(unit(h), -c, h)]
    for i in range(len(N) - len(D), -1, -1):
        coef = cmul(N[i + len(D) - 1], inv, h); q.append(coef)
        for k2, dk in enumerate(D): N[i + k2] = add(N[i + k2], [-x for x in cmul(coef, dk, h)])
    check(all(not any(p) for p in N), "polynomial division not exact"); return q[::-1]
def v2(n): return (n & -n).bit_length() - 1
random.seed(5)
for h in (16, 32):
    for d in sorted(set([1, 2, 3, 4, h // 2, h // 2 + 2])):
        V = [v for v in range(h) if v not in (0, d)]; okd = True
        num = [unit(h)] + [[0] * h] * (2 * h - 1) + [[-1] + [0] * (h - 1)]
        den = polymul_all([unit(h), [0] * h, [-x for x in unit(h)]], [unit(h), [0] * h, [-x for x in cshift(unit(h), 2 * d, h)]], h)
        rhs = polydiv_exact(num, den, h)
        for trial in range(3):
            T = [s + (h if random.random() < 0.5 else 0) for s in V]
            ET = E_of(T, h); ETm = [[(-1) ** i * x for x in p] for i, p in enumerate(ET)]
            lhs = polymul_all(ET, ETm, h); okd = okd and len(lhs) == len(rhs) and all(x == y for x, y in zip(lhs, rhs))
            for jj in range(1, h - 2):
                pj = [0] * h
                for b in range(jj + 1): pj = add(pj, cshift(unit(h), 2 * d * b, h))
                Qj = [0] * h
                for a in range(jj):
                    if 2 * jj - a < len(ET): Qj = add(Qj, [(-1) ** a * x for x in cmul(ET[a], ET[2 * jj - a], h)])
                okd = okd and cmul(ET[jj], ET[jj], h) == [(-1) ** jj * (x - 2 * y) for x, y in zip(pj, Qj)]
        check(okd, f"Kummer fold / quadratic identity h={h} d={d}")
    print(f"h={h}: (d) E_T(X)E_T(−X) = (1−X^2h)/((1−X²)(1−ζ^2d X²)) and e_j² = (−1)^j([j+1]_ζ^2d − 2Q_j), d ∈ {{1,2,3,4,h/2,h/2+2}}, all layers: {not fails}  [{time.time()-t0:.0f}s]", flush=True)
for h in (16, 32, 64):
    oke = True; cnt = [0, 0]
    for d in range(1, h):
        for jj in range(1, h - 2):
            if (d * (jj + 1)) % h == 0: continue
            pj = [0] * h
            for b in range(jj + 1): pj = add(pj, cshift(unit(h), 2 * d * b, h))
            oke = oke and val(pj, h) == 2 * (2 ** v2(d)) * (2 ** v2(jj + 1) - 1)
    for d in (1, 3, 4, 6, 12, h // 4, h // 2):
        V = [v for v in range(h) if v not in (0, d)]
        for jj in (h // 2 - 1, h // 2 - 2, h // 4 - 1, 3):
            T = [s + (h if random.random() < 0.5 else 0) for s in V]; L = layers_packed_all(T, h, 2 * jj)
            ve = val(L[jj], h); pred = (2 ** v2(d)) * (2 ** v2(jj + 1) - 1)
            if (d * (jj + 1)) % h and pred < h // 2: oke = oke and ve == pred; cnt[0] += 1
            elif (d * (jj + 1)) % h == 0:
                Qj = [0] * h
                for a in range(jj): Qj = add(Qj, [(-1) ** a * x for x in cmul(L[a], L[2 * jj - a], h)])
                oke = oke and 2 * ve == h + val(Qj, h); cnt[1] += 1
    check(oke, f"D0 layer from the fold h={h}")
    print(f"h={h}: (e) v([j+1]_ζ^2d) = 2·2^v2(d)(2^v2(j+1)−1) for all d, j with h ∤ d(j+1): {oke}; domination v(e_j(T)) = 2^v2(d)(2^v2(j+1)−1) on {cnt[0]} random sections; v(e_j) = h/2 + v(Q_j)/2 on {cnt[1]} sections with h | d(j+1)  [{time.time()-t0:.0f}s]", flush=True)
# (f) the odd part is (E4): dilates of the ground vanishing in F_257 at h = 64
p = 257; h = 64; V = [v for v in range(h) if v not in (0, 32)]
g = next(g for g in range(2, p) if pow(g, 128, p) == 1 and pow(g, 64, p) != 1)
def layers_mod(exps, p, w):
    N = [0] * (len(exps) + 1); N[0] = 1
    for s in exps:
        ws = pow(w, s, p)
        for jj in range(len(exps), 0, -1): N[jj] = (N[jj] + N[jj - 1] * ws) % p
    return N
Z = {t: [a for a, x in enumerate(layers_mod(V, p, pow(g, t, p))) if x == 0] for t in range(1, 128, 2)}
zt = sorted(t for t in Z if 31 in Z[t]); nz = sum(1 for t in Z if Z[t]); okf = zt == [55, 73] and Z[55] == [31] and Z[73] == [31]
print(f"h=64 in F_257 (ζ = {g}^t of order 128): dilates t of the antipodal ground with e_31 = 0: {zt} (t = 55 and 73 = −55, and for them no other layer vanishes: {okf}); {nz} of 64 dilates have some vanishing layer  [{time.time()-t0:.0f}s]", flush=True)
check(okf, "F_257 zeros of the ground's dilates")
# a stored depth-3 witness at h = 128
wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'd3_witnesses_128_64.json')
if os.path.exists(wf):
    W = json.load(open(wf)); h = W['h']; j = W['j']; V = W['V']; eps = int(W['eps'][0], 16)
    T = [V[i] + (h if eps >> i & 1 else 0) for i in range(len(V))]
    x = layers_packed_all(T, h, j)[j]; vx = val(x, h); N8, NZ = norms(x, h)
    supp = all(N8[c] == 0 for c in range(h) if c % (h // 4) != 0); integer = all(NZ[c] == 0 for c in range(1, h)); Nint = NZ[0]; v2N = (Nint & -Nint).bit_length() - 1
    print(f"h=128 witness: v(e_j(T)) = {vx}; N_8 ∈ Z[ζ_8]: {supp}; N_Q ∈ Z: {integer}, v_2(N_Q) = {v2N}, |N_Q| ≈ 2^{abs(Nint).bit_length()}  [{time.time()-t0:.0f}s]", flush=True)
    check(supp and integer and v2N == vx == W['vals'][0], "witness norm h=128")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
