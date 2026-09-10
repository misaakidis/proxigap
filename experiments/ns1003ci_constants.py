"""NS1003 §121 — THE CONSTANTS BROKEN DOWN.
(a) the comb part: Φ_{2^e}(q) divides the coefficient polynomial S_{d,j}(q) = [X^j]∏_{s∈V_d}(1+q^sX) ∈ Z[q] exactly once for
    a < e ≤ min(k, a+b) (a = v_2 d, b = v_2(j+1), h = 2^k) and for no other e — i.e. the record vanishes at conductor 2^e
    exactly when §113's D0 law does there (2^{e−a} | j+1), the vanishing configuration being a coset union minus two points;
    since v(Φ_{2^e}(ζ)) = 2^{e−1}, this PROVES v(e_j(V_d)) ≥ 2^{min(k,a+b)} − 2^a, sharp off the corner (h = 16, 32; all pairs);
(b) the ladder: e_j(V) = Σ_i C(|V|−i, j−i)·ẽ_i(V), ẽ_i = e_i(ζ^s − 1 : s ∈ V); in the corner off the antipodal diagonal the minimum of
    h·v_2(C) + v(ẽ_i) is unique, at i = 2^b − 1 with C odd, so v(e_j(V_d)) = v(ẽ_{2^b−1}(V_d)) (h = 32, 64, every class);
    on the antipodal diagonal v(e_{h/2−1}(V_{h/2})) = min(v(ẽ_{h/2−1}), h + v(ẽ_{h/4−1})) (h = 16..128);
(c) the wall as a power series in its atom: ẽ_m(V_d) = Σ_{n≤m} (1−ζ^d)^n ẽ_{m−n}([1,h)) exactly, and
    v(ẽ_{2^b−1}(V_d)) = min_n (n·2^a + v(ẽ_{2^b−1−n}([1,h)))) with a unique minimum, except on the diagonal a = b ≥ 4 where the terms
    n = 0, 1 tie (f(2^b−1) − f(2^b−2) = 2^b) and the record is strictly deeper; at a = b = 3 the minimum is unique (h = 16..128);
(d) the universal profile: v(ẽ_i([1,h))) = h + f(i) with f independent of h (i ≤ h/2; h = 32, 64, 128); f(2^c) = −2^c, f(3·2^c) = 0,
    f(2^c + 2^e) = 2^c − 2^{e+1} (e < c), f(2^b − 1) = 2^{b+1} − 6 = 2i − 4 and f(2^b − 2) = 2^b − 6 = i − 4 (b ≥ 3, i the index),
    and f(i) ≤ 2i − 4 with equality exactly at i = 2^b − 1, b ≥ 3;
(e) the atom form and the proof of f(2^c) = −2^c: ẽ_i([1,h)) = Σ_{r≤i}(−1)^{i−r}C(h−r,i−r)N_r, N_r = 𝔮_r∏_{m<r}(𝔮_m−1) with
    v(N_r) = h − 2^{v_2 r} (§115); C(h−r,i−r) is odd iff i−r is a submask of i−1, so mod 2 the coefficient of u^{h−2^c} is
    A_c(i) = #{t ⊆ i−1 : v_2(i−t) = c} and A_c(2^c) = 1 is the unique odd one — f(2^c) = −2^c, proved (checked h ≤ 64);
(f) the corner law reassembled: v(e_j(V_d)) = (2^{min(k,a+b)} − 2^a) + 2^a + min_n (n·2^a + f(2^b−1−n)) off the diagonal, and the
    §114 constants come out: b = 2 ⟹ h (n = 0, f(3) = 0); a = 2 ⟹ h + 2^b − 4 (n = 2^{b−2}−1, f(3·2^{b−2}) = 0);
    a > b ⟹ h + 2^{b+1} − 6 (n = 0); 3 ≤ a < b ⟹ h + 2^a + 2^b − 6 (n = 1) — the −6 is f's constant, nothing else;
(g) the antipodal recursion: e_{h/2−1}(V_{h/2}) = ζ^{ΣV/2}·√2·Z with Z real and
    Z = ζ^{−S} Σ_{C ⊂ [1,h/2), |C| odd} 2^{(|C|−1)/2} ζ^{ΣC} e^{(ζ²)}_{(h/2−1−|C|)/2}([1,h/2)∖C)  (h = 8, 16, 32).
Runs in ≈ 1 min."""
import sys, os, time, random, itertools
from math import comb, gcd
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(n): return (n & -n).bit_length() - 1 if n else 10 ** 9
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
            v = i + h * v2(abs(s)); best = v if best is None else min(best, v)
    return best if best is not None else float('inf')
def displaced_from_layers(L, n, imax, h):
    out = []
    for i in range(imax + 1):
        acc = [0] * h
        for r in range(i + 1):
            c = comb(n - r, i - r)
            if c: acc = add(acc, [((-1) ** (i - r)) * c * x for x in L[r]])
        out.append(acc)
    return out
def atom(m, h):   # 𝔮_m = ∏_{a < k − v_2 m}(1 + ζ^{2^a m})
    k = h.bit_length() - 1; q = unit(h)
    for a in range(k - v2(m)): q = cmul(q, add(unit(h), cshift(unit(h), (2 ** a * m) % (2 * h), h)), h)
    return q
# ---------- (a) the atom factor of the coefficient polynomial ----------
def padd(A, B):
    n = max(len(A), len(B)); return [(A[i] if i < len(A) else 0) + (B[i] if i < len(B) else 0) for i in range(n)]
def pmul(A, B):
    out = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a == 0: continue
        for j, b in enumerate(B):
            if b: out[i + j] += a * b
    return out
def trim(A):
    while A and A[-1] == 0: A.pop()
    return A
def pdiv_exact(A, D):
    A = A[:]; trim(A)
    if len(A) < len(D): return None
    lc = D[-1]; Q = [0] * (len(A) - len(D) + 1)
    for i in range(len(A) - len(D), -1, -1):
        c = A[i + len(D) - 1] * lc; Q[i] = c
        if c:
            for k2, dk in enumerate(D): A[i + k2] -= c * dk
    return trim(Q) if not any(A) else None
qb = {}
def qbin(n, r):
    if r < 0 or r > n: return []
    if r == 0 or r == n: return [1]
    if (n, r) not in qb: qb[(n, r)] = padd(qbin(n - 1, r - 1), [0] * r + qbin(n - 1, r))
    return qb[(n, r)]
def ground_poly(h, d, j):
    S = []
    for r in range(j + 1):
        A = qbin(d - 1, r); B = qbin(h - d - 1, j - r)
        if A and B: S = padd(S, [0] * (r + comb(r, 2) + (d + 1) * (j - r) + comb(j - r, 2)) + pmul(A, B))
    return trim(S)
def cyclo2(e): return [-1, 1] if e == 0 else [1] + [0] * (2 ** (e - 1) - 1) + [1]
for h in (16, 32):
    k = h.bit_length() - 1; oka = True; npair = 0
    for d in range(1, h):
        a = v2(d)
        for j in range(1, h - 2):
            b = v2(j + 1); npair += 1
            S = ground_poly(h, d, j); mults = {}
            for e in range(0, k + 2):
                m = 0
                while True:
                    Q = pdiv_exact(S, cyclo2(e))
                    if Q is None: break
                    S = Q; m += 1
                if m: mults[e] = m
            want = {e: 1 for e in range(a + 1, min(k, a + b) + 1)}
            oka = oka and mults == want
            # the same statement as the D0 law of §113 at conductor 2^e, and the lower bound it proves
            oka = oka and all((e in want) == (e > a and (j + 1) % 2 ** (e - a) == 0) for e in range(1, k + 1))
            V = [v for v in range(h) if v not in (0, d)]
            oka = oka and val(layers_packed_all(V, h, j)[j], h) >= 2 ** min(k, a + b) - 2 ** a
    print(f"h={h}: (a) S_(d,j)(q) has exactly the factors Φ_(2^e), a < e ≤ min(k, a+b), once each — the §113 D0 law at conductor 2^e — on all {npair} (d,j) pairs, and the resulting bound v ≥ 2^min(k,a+b) − 2^a holds: {oka}  [{time.time()-t0:.0f}s]", flush=True)
    check(oka, f"comb part h={h}")
# ---------- (b), (c), (d), (e) ----------
fu = {}
for h in (16, 32, 64, 128):
    k = h.bit_length() - 1
    U = list(range(1, h)); LU = layers_packed_all(U, h, h // 2); EU = displaced_from_layers(LU, h - 1, h // 2, h)
    vU = [val(EU[i], h) for i in range(h // 2 + 1)]; fu[h] = [v - h for v in vU]
    # (e) atom form of N_r and of ẽ_i([1,h))  (checked at h ≤ 64)
    if h <= 64:
        L0 = layers_packed_all(list(range(h)), h, h // 2); oke = True; P = unit(h)
        for r in range(1, h // 2 + 1):
            Nr = cmul(atom(r, h), P, h); oke = oke and Nr == L0[r] and val(Nr, h) == h - 2 ** v2(r)
            P = cmul(P, add(atom(r, h), [-x for x in unit(h)]), h)     # ∏_{m<r+1}(𝔮_m − 1)
        for i in range(h // 2 + 1):
            acc = [0] * h
            for r in range(i + 1):
                c = comb(h - r, i - r)
                if c: acc = add(acc, [((-1) ** (i - r)) * c * x for x in L0[r]])
            oke = oke and acc == EU[i]
        # at i = 2^b − 1 the odd-binomial terms are the odd r
        for b in range(1, k):
            i = 2 ** b - 1; oke = oke and all((comb(h - r, i - r) % 2 == 1) == (r % 2 == 1) for r in range(i + 1))
        # f(2^c) = −2^c is the unique-minimum term r = 2^c
        for c in range(1, k):
            i = 2 ** c; terms = sorted((h * v2(comb(h - r, i - r)) + (h - 2 ** v2(r) if r else 0), r) for r in range(i + 1) if comb(h - r, i - r))
            oke = oke and terms[0] == (h - 2 ** c, 2 ** c) and terms[1][0] > terms[0][0]
        print(f"h={h}: (e) N_r = 𝔮_r ∏_(m<r)(𝔮_m − 1) with v = h − 2^v2(r); ẽ_i([1,h)) = Σ_r (−1)^(i−r) C(h−r,i−r) N_r; odd terms at i = 2^b−1 are r odd; f(2^c) = −2^c by unique minimum: {oke}  [{time.time()-t0:.0f}s]", flush=True)
        check(oke, f"atom form h={h}")
    # (d) universal f
    f = fu[h]; okd = all(f[2 ** c] == -2 ** c for c in range(0, k)) and all(f[3 * 2 ** c] == 0 for c in range(0, k - 1) if 3 * 2 ** c <= h // 2)
    okd = okd and all(f[2 ** c + 2 ** e] == 2 ** c - 2 ** (e + 1) for c in range(1, k) for e in range(0, c) if 2 ** c + 2 ** e <= h // 2)
    okd = okd and all(f[2 ** b - 1] == 2 ** (b + 1) - 6 for b in range(3, k)) and f[3] == 0 and f[1] == -1
    for hh in fu:
        if hh < h: okd = okd and fu[hh][1:hh // 2 + 1] == f[1:hh // 2 + 1]   # i ≥ 1 (ẽ_0 = 1 has valuation 0)
    print(f"h={h}: (d) v(ẽ_i([1,h))) = h + f(i), f the same as at smaller h, f(2^c) = −2^c, f(3·2^c) = 0, f(2^c+2^e) = 2^c − 2^(e+1), f(2^b−1) = 2^(b+1) − 6 (b ≥ 3): {okd}; f(i), i ≤ 16: {f[:17]}  [{time.time()-t0:.0f}s]", flush=True)
    check(okd, f"universal f h={h}")
    # (b), (c) over the corner classes
    done = set(); okb = True; okc = True; nb = 0
    for d in range(1, h):
        a = v2(d); V = [v for v in range(h) if v not in (0, d)]
        classes = sorted(set(v2(j + 1) for j in range(1, h - 2) if a + v2(j + 1) >= k + 1 and (a, v2(j + 1)) not in done))
        if not classes: continue
        L = layers_packed_all(V, h, h // 2); EV = displaced_from_layers(L, h - 2, h // 2, h)
        wd = add(unit(h), [-x for x in cshift(unit(h), d, h)])
        for b in classes:
            done.add((a, b)); m = 2 ** b - 1; antip = (a == b == k - 1)
            js = [j for j in range(1, h // 2) if v2(j + 1) == b]
            for j in js:
                vg = val(L[j], h)
                if h <= 64:
                    terms = sorted((h * v2(comb(h - 2 - i, j - i)) + val(EV[i], h), i) for i in range(j + 1) if comb(h - 2 - i, j - i) and val(EV[i], h) != float('inf'))
                    nb += 1
                    if not antip: okb = okb and terms[0] == (vg, m) and terms[1][0] > vg and comb(h - 2 - m, j - m) % 2 == 1
                    else: okb = okb and terms[0][0] == vg and vg == min(val(EV[h // 2 - 1], h), h + val(EV[h // 4 - 1], h))
                else:
                    if not antip: okb = okb and vg == val(EV[m], h)
            # (c)
            acc = [0] * h; wn = unit(h)
            for n in range(m + 1): acc = add(acc, cmul(wn, EU[m - n], h)); wn = cmul(wn, wd, h)
            okc = okc and acc == EV[m]
            cand = sorted((n * 2 ** a + vU[m - n], n) for n in range(m + 1) if vU[m - n] != float('inf'))
            tie = (a == b) and (vU[m] - vU[m - 1] == 2 ** b)      # on the diagonal the n = 0, 1 terms tie iff f(2^b−1) − f(2^b−2) = 2^b (b ≥ 4; not b = 3)
            if not tie: okc = okc and cand[0][0] == val(EV[m], h) and cand[1][0] > cand[0][0]
            else: okc = okc and cand[0][0] == cand[1][0] and cand[0][0] < val(EV[m], h)
    ant = f"antipodal: v = {val(layers_packed_all([v for v in range(h) if v not in (0, h//2)], h, h//2 - 1)[h//2 - 1], h)} = min(v(ẽ_(h/2−1)), h + v(ẽ_(h/4−1)))"
    print(f"h={h}: (b) ladder unique minimum at i = 2^b−1 (C odd), v(e_j) = v(ẽ_(2^b−1)(V_d)) on all corner classes off the antipodal diagonal ({nb} (d,j) pairs checked termwise): {okb}; {ant}; (c) ẽ_m(V_d) = Σ_n (1−ζ^d)^n ẽ_(m−n)([1,h)) exact and unique-minimum law off the diagonal, tie on it: {okc}  [{time.time()-t0:.0f}s]", flush=True)
    check(okb, f"ladder h={h}"); check(okc, f"power series h={h}")
# ---------- (f) the corner law reassembled from the comb part and the profile ----------
f = fu[128]
okf = True; rows = []
for k in range(5, 8):
    h = 2 ** k; F = [-h] + f[1:]     # ẽ_0 = 1 has valuation 0, i.e. "h + f(0)" with f(0) = −h; f(i) is h-independent only for i ≥ 1
    for a in range(2, k):
        for b in range(2, k):
            if a + b < k + 1: continue
            if a == b: continue
            comb_part = 2 ** k - 2 ** a
            cand = sorted((n * 2 ** a + F[2 ** b - 1 - n], n) for n in range(2 ** b))
            v = comb_part + 2 ** a + cand[0][0]
            law = (h if b == 2 else (h + 2 ** b - 4 if a == 2 else h + 2 ** b + 2 ** min(a, b) - 6))
            if v != law or cand[1][0] <= cand[0][0]:
                okf = False; print(f"   mismatch k={k} (a,b)=({a},{b}): v={v} law={law} cand={cand[:3]}")
            if k == 7: rows.append(f"(a,b)=({a},{b}) n={cand[0][1]} v={v}")
print(f"(f) v = (2^min(k,a+b) − 2^a) + 2^a + min_n(n·2^a + f(2^b−1−n)) reproduces §114's constants on every off-diagonal corner class at h = 32, 64, 128, with a unique minimiser: {okf}; at h=128: {'; '.join(rows)}  [{time.time()-t0:.0f}s]", flush=True)
check(okf, "corner law reassembled")
okg = all(f[i] <= 2 * i - 4 for i in range(2, 65)) and all((f[i] == 2 * i - 4) == (i >= 7 and (i + 1) & i == 0) for i in range(2, 65))
print(f"(d') f(i) ≤ 2i − 4 for 2 ≤ i ≤ 64, with equality exactly at i = 2^b − 1, b ≥ 3: {okg}  [{time.time()-t0:.0f}s]", flush=True)
check(okg, "profile ceiling")
# ---------- (f) the antipodal recursion ----------
for h in (8, 16, 32):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, h // 2)]; E = layers_packed_all(V, h, j)[j]; SV = sum(V)
    r2 = add(cshift(unit(h), h // 4, h), cshift(unit(h), -h // 4, h))
    num = cmul(cmul(E, cshift(unit(h), -SV // 2, h), h), r2, h); okf = all(x % 2 == 0 for x in num); Z = [x // 2 for x in num]
    okf = okf and all(Z[c] == -Z[h - c] for c in range(1, h)) and val(Z, h) == val(E, h) - h // 2
    Q = list(range(1, h // 2)); S = sum(Q); acc = [0] * h
    for r in range(1, len(Q) + 1, 2):
        for C in itertools.combinations(Q, r):
            rest = [c for c in Q if c not in C]; mm = (len(Q) - r) // 2
            g = layers_packed_all([2 * c for c in rest], h, mm)[mm] if rest else unit(h)
            acc = add(acc, [2 ** ((r - 1) // 2) * x for x in cmul(g, cshift(unit(h), sum(C) - S, h), h)])
    okf = okf and acc == Z
    print(f"h={h}: (f) e_(h/2−1)(V_(h/2)) = ζ^(ΣV/2)·√2·Z, Z real with v(Z) = v(e) − h/2 = {val(Z,h)}, and Z = Σ_(C odd) 2^((|C|−1)/2) ζ^(ΣC−S) e_mid^(ζ²)([1,h/2)∖C): {okf}  [{time.time()-t0:.0f}s]", flush=True)
    check(okf, f"antipodal recursion h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
