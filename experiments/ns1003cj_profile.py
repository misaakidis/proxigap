"""NS1003 §122 — THE PROFILE FROM THE FOLD, THE QUANTUM-INTEGER CALCULUS, AND THE MIRROR.
(a) the displaced fold identity (proved from A(Z)A(−Z) = Z^{2h} − 1; checked exactly at h = 8, 16, 32):
    (2Y − 1)·G(Y)·Ĝ(Y) = (Y − 1)^{2h} − Y^{2h},  G(Y) = ∏_{s∈[0,h)}(1 + (ζ^s − 1)Y),  Ĝ(Y) = (2Y − 1)^{h−1}G(Y/(2Y−1)),
    the Möbius involution Y ↦ Y/(2Y−1) being the fold X ↦ −X of §120 in the displaced variable Y = X/(1+X);
(b) the quantum-integer calculus in 𝔽_2[[u]], y = 1+u, [j] = (1 + y^j)/u = Σ_i C(j,i+1)u^i (the Pascal row):
    1 + y^{2^i} = u^{2^i} exactly (Frobenius), [x+y] = [x] + y^x[y], [2a] = u[a]², ord_u(1 + y^j) = lowbit(j) (Lucas);
(c) the reduction of the profile to 𝔽_2[[u]] (proved): for odd m the odd binomials of the displacement ladder are exactly
    r = m − t with t a submask of m−1, all such r odd, all N_r of valuation h−1, and their number 2^{popcount(m−1)} even, so
    the leading order cancels; with N_r = N_1·U_r and U_r ≡ 1/[r] to precision h/2,   f(m) = ord_u(Σ_{s ⊆ m−1} 1/[s+1]) − 1
    (checked against the exact cyclotomic records at h = 64 and 128);
(d) the mirror: complementary submasks of m−1 pair to a + a* = m+1, with 1/[a] + 1/[a*] = y^a[m+1−2a]/([a][a*]) (proved, checked);
    writing the sum as Φ'(1)/Φ(1), Φ(W) = ∏_{s⊆m−1}(W + y^{1+s}), the evaluations are exact for one and two bits:
    Φ'(1) = y·u^{m−1} (τ = 1) and y·u^{m−1}(1 + y^{m+1}) (τ = 2);
(e) hence the closed form f(m) = m + lowbit(m+1) − 5 for odd m ≥ 5 (f(1) = −1, f(3) = 0), verified for all odd m ≤ 511;
    for τ ≥ 3 the cofactor has order exactly 2^τ − 4, which cancels the denominator's 2^τ — the answer is free of τ, but that
    order statement is not yet proved, and it is the one open step;
(f) the even step is the fold: f(2i) = min(2f(i), f(2i−1)), the two terms being the Frobenius square and the odd neighbour that
    the factor (2Y−1) brings in; the whole profile so obtained matches the exact cyclotomic valuations at h = 128 for i ≤ 32;
(g) §114's four corner constants follow from the closed form for k = 5 … 20, with a unique minimiser;
(h) the theorem with a free base point: Ψ(a,B) = Σ_{s⊆M} 1/[a+s] = u^{M−2}·[M+2a]·(unit) for odd a, checked at a = 1,3,5,7,9 on ten bit sets;
    its induction step: [x+b] = [x](1 + ε_x) with ε_x = u^b + u^{b−1}/[x], and the EVEN number of submasks gives Σ_S ε_S = u^{b−1}·Ψ(a,B)
    (the perturbation of the product is the object itself), forcing ord(U(a,B) + U(a+b,B)) = b exactly (150 instances); in the carry case
    lowbit(M+2a) = b, Lucas gives κ = [M+2a]/u^{b−1} ≡ 1 mod u^b and the units agree, V ≡ U(a+b,B) mod u^b, so the new unit is a unit;
(i) the even step from one exact identity in ℤ[ζ]: c_s² = c_{2s} − 2c_s, i.e. [2s] = 2[s] − π[s]², whose reduction mod 2 is the same
    Frobenius identity [2a] = u[a]² used throughout; on one integer v([2s]) = min(h + v[s], 1 + 2v[s]); on records the fold gives
    G(Y)G(−Y) = ∏(1 − (c_{2s} − 2c_s)Y²) whose unperturbed part is the full circle, ∏_{w∈μ_h}(1 + (w−1)Y) = (1−Y)^h − Y^h with records
    ±C(h,i); the first-order perturbation D_i = Σ_t c_t e_{i−1}({c_{2s} : s≠t}) has the valuation of ẽ_{2i−1}; hence f(2i) = min(2f(i), f(2i−1)).
Runs in ≈ 35 s."""
import time, itertools
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(n): return (n & -n).bit_length() - 1 if n else 10 ** 9
lowbit = lambda x: x & -x
# ---------- exact Z[zeta] arithmetic ----------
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
def cmulz(A, B, h):
    out = [0] * h
    for a, x in enumerate(A):
        if x == 0: continue
        for b, y in enumerate(B):
            if y == 0: continue
            c = a + b
            if c >= h: out[c - h] -= x * y
            else: out[c] += x * y
    return out
def pmulZ(A, B, h):
    out = [[0] * h for _ in range(len(A) + len(B) - 1)]
    for i, p in enumerate(A):
        if not any(p): continue
        for j, q in enumerate(B):
            if not any(q): continue
            out[i + j] = add(out[i + j], cmulz(p, q, h))
    return out
def layers_packed_all(T, h, jmax):
    FB = h + 10; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1
    return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def val(D, h):
    best = None
    for i in range(h):
        s = 0
        for c in range(i, h):
            if D[c]: s += D[c] * comb(c, i)
        if s:
            v = i + h * v2(abs(s)); best = v if best is None else min(best, v)
            if best <= i: break
    return best if best is not None else float('inf')
# ---------- (a) the displaced fold identity ----------
for h in (8, 16, 32):
    G = [unit(h)]
    for s in range(h):
        w = add(cshift(unit(h), s, h), [-x for x in unit(h)]); G = pmulZ(G, [unit(h), w], h)
    while len(G) > 1 and not any(G[-1]): G.pop()
    Gh = [[0] * h for _ in range(h)]
    for i, p in enumerate(G):
        term = [p]
        for _ in range(h - 1 - i): term = pmulZ(term, [[-1] + [0] * (h - 1), [2] + [0] * (h - 1)], h)
        term = [[0] * h] * i + term
        for t2, q in enumerate(term): Gh[t2] = add(Gh[t2], q)
    lhs = pmulZ(pmulZ([[-1] + [0] * (h - 1), [2] + [0] * (h - 1)], G, h), Gh, h)
    rhs = [[((-1) ** m) * comb(2 * h, m)] + [0] * (h - 1) for m in range(2 * h)]
    while len(lhs) < len(rhs): lhs.append([0] * h)
    oka = len(G) - 1 == h - 1 and all(a == b for a, b in zip(lhs, rhs))
    print(f"h={h}: (a) deg G = h−1 and (2Y−1)·G·Ĝ = (Y−1)^2h − Y^2h exactly: {oka}  [{time.time()-t0:.0f}s]", flush=True)
    check(oka, f"displaced fold identity h={h}")
# ---------- F_2[[u]] arithmetic ----------
NB = 2400; MASK = (1 << NB) - 1
def cm(a, b):
    r = 0
    while b:
        i = (b & -b).bit_length() - 1; r ^= a << i; b ^= 1 << i
    return r & MASK
def finv(f):
    g = 1; k = 1
    while k < NB: k = min(2 * k, NB); g = g ^ cm(g, cm(f, g) ^ 1)
    return g & MASK
def ordu(x): return None if x == 0 else (x & -x).bit_length() - 1
def sdiv(x, y):
    oy = ordu(y); return cm(x, finv(y >> oy)) >> oy
def qi(j):
    v = 0
    for i in range(j):
        if (j - (i + 1)) & (i + 1) == 0: v |= 1 << i
    return v
def yp(j):
    v = 0
    for i in range(j + 1):
        if (j - i) & i == 0: v |= 1 << i
    return v & MASK
# ---------- (b) the calculus ----------
okb = all((yp(1 << i) ^ 1) == (1 << (1 << i)) for i in range(0, 10))
okb = okb and all(qi(x + y) == (qi(x) ^ cm(yp(x), qi(y))) for x in range(1, 30) for y in range(1, 30))
okb = okb and all(qi(2 * a) == (cm(qi(a), qi(a)) << 1) for a in range(1, 40))
okb = okb and all(ordu(yp(j) ^ 1) == lowbit(j) for j in range(1, 200))
print(f"(b) 1 + y^(2^i) = u^(2^i), [x+y] = [x] + y^x[y], [2a] = u[a]^2, ord(1+y^j) = lowbit(j): {okb}  [{time.time()-t0:.0f}s]", flush=True)
check(okb, "quantum-integer calculus")
# ---------- (d) the mirror and the exact evaluations ----------
okd = True
for bits in [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (1, 2, 3), (2, 3, 4)]:
    B = [1 << i for i in bits]; M = sum(B)
    for s in [sum(x) for r in range(len(B) + 1) for x in itertools.combinations(B, r)]:
        a = 1 + s; asr = M + 2 - a
        if a >= asr: continue
        okd = okd and (finv(qi(a)) ^ finv(qi(asr))) == cm(cm(yp(a), qi(M + 2 - 2 * a)), finv(cm(qi(a), qi(asr))))
oke = True; cof = []
for bits in [(1,), (2,), (3,), (4,), (1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4), (1, 2, 3), (2, 3, 4), (1, 2, 3, 4)]:
    B = [1 << i for i in bits]; M = sum(B); tau = len(B)
    subs = [sum(x) for r in range(tau + 1) for x in itertools.combinations(B, r)]
    fac = [yp(1 + s) ^ 1 for s in subs]; d1 = 0
    for i in range(len(subs)):
        p = 1
        for j2 in range(len(subs)):
            if j2 != i: p = cm(p, fac[j2])
        d1 ^= p
    if tau == 1: oke = oke and d1 == cm(yp(1), 1 << M)
    elif tau == 2: oke = oke and d1 == cm(cm(yp(1), 1 << M), yp(M + 2) ^ 1)
    else:
        D = sdiv(d1, cm(cm(yp(1), 1 << M), yp(M + 2) ^ 1)); cof.append((tau, ordu(D), 2 ** tau - 4)); oke = oke and ordu(D) == 2 ** tau - 4
print(f"(d) mirror identity 1/[a] + 1/[a*] = y^a[m+1−2a]/([a][a*]), a + a* = m+1: {okd}; Φ'(1) = y·u^(m−1) (τ=1) and y·u^(m−1)(1+y^(m+1)) (τ=2) exactly, and for τ ≥ 3 the cofactor has order 2^τ − 4 {cof}: {oke}  [{time.time()-t0:.0f}s]", flush=True)
check(okd and oke, "mirror and exact evaluations")
# ---------- (e) the closed form ----------
MAXM = 511
IV = {j: finv(qi(j)) for j in range(1, MAXM + 1, 2)}
def prof_odd(m):
    M = m - 1; S = 0; s = M
    while True:
        S ^= IV[s + 1]
        if s == 0: break
        s = (s - 1) & M
    return ordu(S) - 1
okf = all(prof_odd(m) == m + lowbit(m + 1) - 5 for m in range(5, MAXM + 1, 2)) and prof_odd(3) == 0
print(f"(e) f(m) = ord_u(Σ_(s ⊆ m−1) 1/[s+1]) − 1 = m + lowbit(m+1) − 5 for every odd m, 5 ≤ m ≤ {MAXM} (and f(3) = 0): {okf}  [{time.time()-t0:.0f}s]", flush=True)
check(okf, "closed form on odd indices")
# ---------- (c), (f) against the exact cyclotomic records ----------
def prof(i):
    if i == 1: return -1
    if i % 2: return 0 if i == 3 else i + lowbit(i + 1) - 5
    return min(2 * prof(i // 2), prof(i - 1))
for h in (64, 128):
    imax = h // 4
    L = layers_packed_all(list(range(h)), h, imax); E = []
    for i in range(imax + 1):
        acc = [0] * h
        for r in range(i + 1):
            c = comb(h - r, i - r)
            if c: acc = add(acc, [((-1) ** (i - r)) * c * x for x in L[r]])
        E.append(acc)
    meas = [val(E[i], h) - h for i in range(1, imax + 1)]
    okg = all(meas[i - 1] == prof(i) for i in range(1, imax + 1))
    print(f"h={h}: (c),(f) exact valuations v(ẽ_i([0,h))) − h for i = 1..{imax} match f(1) = −1, f(3) = 0, f odd = m + lowbit(m+1) − 5, f(2i) = min(2f(i), f(2i−1)): {okg}  [{time.time()-t0:.0f}s]", flush=True)
    check(okg, f"profile against exact records h={h}")
# ---------- (g) the corner constants ----------
okh = True
for k in range(5, 21):
    h = 2 ** k; F = lambda i: (-h if i == 0 else prof(i))
    for a in range(2, k):
        for b in range(2, k):
            if a + b < k + 1 or a == b: continue
            cand = sorted((n * 2 ** a + F(2 ** b - 1 - n), n) for n in range(2 ** b))
            v = (2 ** min(k, a + b) - 2 ** a) + 2 ** a + cand[0][0]
            law = h if b == 2 else (h + 2 ** b - 4 if a == 2 else h + 2 ** b + 2 ** min(a, b) - 6)
            okh = okh and v == law and cand[1][0] > cand[0][0]
print(f"(g) §114's four corner constants from the closed form, k = 5..20, every off-diagonal class, unique minimiser: {okh}  [{time.time()-t0:.0f}s]", flush=True)
check(okh, "corner constants from the closed form")

# ---------- (h) the shifted sum, the step lemma, and the carry ----------
import itertools as _it
def subs_of(B): return [sum(x) for r in range(len(B) + 1) for x in _it.combinations(B, r)]
def uPsi(a, B):                       # Psi(a,B) = sum_{s subset M} 1/[a+s]   (this is u * Phi)
    r = 0
    for s in subs_of(B): r ^= finv(qi(a + s))
    return r
def Uunit(a, B):                      # Psi = u^{M-2}[M+2a] U ;  for tau >= 2, U = y^a / prod_S [a+sigma S]
    d = 1
    for s in subs_of(B): d = cm(d, qi(a + s))
    return cm(yp(a), finv(d))
SETS = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (1, 2, 3), (1, 2, 4), (2, 3, 4), (1, 3, 4), (1, 2, 3, 4)]
okA = okB = okC = okD = okE = True; ndel = 0; nstep = 0
for bits in SETS:
    B = [1 << i for i in bits]; M = sum(B); tau = len(B)
    for a in (1, 3, 5, 7, 9):
        # (A) the theorem with a free base point:  ord Psi(a,B) = (M-2) + ord[M+2a]
        okA = okA and ordu(uPsi(a, B)) == (M - 2) + lowbit(M + 2 * a) - 1
        okA = okA and ordu(Uunit(a, B)) == 0
        for e in range(bits[-1] + 1, bits[-1] + 4):
            b = 1 << e; X = [a + s for s in subs_of(B)]
            # (B) the perturbation of one quantum integer, and the even count
            eps = [((1 << b) ^ ((finv(qi(x)) << (b - 1)) & MASK)) & MASK for x in X]
            okB = okB and all(qi(X[i] + b) == cm(qi(X[i]), 1 ^ eps[i]) for i in range(len(X)))
            se = 0
            for z in eps: se ^= z
            okB = okB and se == ((uPsi(a, B) << (b - 1)) & MASK)
            # (C) the step lemma
            u0 = Uunit(a, B); u1 = Uunit(a + b, B); nstep += 1
            okC = okC and ordu(u0 ^ u1) == b
            # (D) the carry case
            if lowbit(M + 2 * a) == b:
                ndel += 1
                okD = okD and ((qi(M + 2 * a) >> (b - 1)) & ((1 << b) - 1)) == 1     # kappa = 1 mod u^b (Lucas)
                V = (u0 ^ u1) >> b
                okD = okD and (V ^ u1) != 0 and ordu(V ^ u1) >= b                    # V = U(a+b) mod u^b
            # (E) ord e_2(w) >= 2 with w_S = u + 1/[x_S]  (another even count)
            w = [(1 << 1) ^ finv(qi(x)) for x in X]; e2 = 0
            for i2 in range(len(w)):
                for j2 in range(i2 + 1, len(w)): e2 ^= cm(w[i2], w[j2])
            okE = okE and (e2 == 0 or ordu(e2) >= 2)
print(f"(h) Psi(a,B) = u^(M-2)[M+2a]*unit for base points a = 1,3,5,7,9 on {len(SETS)} bit sets: {okA}; [x+b] = [x](1+eps) with eps_x = u^b + u^(b-1)/[x] and sum_S eps_S = u^(b-1) Psi(a,B): {okB}; step lemma ord(U(a,B)+U(a+b,B)) = b on {nstep} instances: {okC}; carry case ({ndel}): kappa = 1 mod u^b and V = U(a+b) mod u^b: {okD}; ord e_2(w) >= 2: {okE}  [{time.time()-t0:.0f}s]", flush=True)
check(okA and okB and okC and okD and okE, "shifted sum, step lemma, carry")
# ---------- (i) the even step ----------
def cvec(s, h): return add(cshift(unit(h), s % (2 * h), h), [-x for x in unit(h)])
def mulin(P, w, h):
    Q = [p[:] for p in P] + [[0] * h]
    for i in range(len(P)): Q[i + 1] = add(Q[i + 1], cmulz(P[i], w, h))
    return Q
for h in (16, 32):
    oki = all(cmulz(cvec(s, h), cvec(s, h), h) == add(cvec(2 * s, h), [-2 * x for x in cvec(s, h)]) for s in range(h))
    okj = all((2 ** v2(2 * s)) - 1 == min(h + (2 ** v2(s)) - 1, 1 + 2 * ((2 ** v2(s)) - 1)) for s in range(1, h))
    P = [unit(h)]
    for s in range(h): P = mulin(P, cvec(2 * s, h), h)
    okk = len(P) == h + 1 and all(P[i] == [((-1) ** i) * comb(h, i)] + [0] * (h - 1) for i in range(h)) and P[h] == [0] * h
    G = [unit(h)]
    for s in range(h): G = mulin(G, cvec(s, h), h)
    fex = [val(G[i], h) - h for i in range(1, h // 2 + 1)]
    okl = all(fex[2 * i - 1] == min(2 * fex[i - 1], fex[2 * i - 2]) for i in range(2, h // 4 + 1))
    okm = True; rows = []
    for i in range(2, min(6, h // 4) + 1):
        D = [0] * h
        for tt in range(h):
            Q = [unit(h)]
            for s in range(h):
                if s != tt: Q = mulin(Q, cvec(2 * s, h), h)
            D = add(D, cmulz(cvec(tt, h), Q[i - 1], h))
        rows.append((i, val(D, h))); okm = okm and val(D, h) == val(G[2 * i - 1], h)
    print(f"h={h}: (i) c_s^2 = c_2s - 2c_s exactly: {oki}; v([2s]) = min(h + v[s], 1 + 2v[s]): {okj}; full circle prod_(w in mu_h)(1+(w-1)Y) = (1-Y)^h - Y^h, records +-C(h,i): {okk}; f(2i) = min(2f(i), f(2i-1)) on the exact records: {okl}; v(D_i) = v(e~_(2i-1)) {rows}: {okm}  [{time.time()-t0:.0f}s]", flush=True)
    check(oki and okj and okk and okl and okm, f"even step h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
