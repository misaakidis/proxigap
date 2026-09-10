"""NS1003 §114 — THE GROUND IN THE CORNER, IN CHARACTERISTIC ZERO.
(a) fold factorization (exact in Z[ζ]): for d = 2^a d' (d' odd), h' = h/2^a, q = ζ^{2^a}:
      E_{V_d}(X) = E^{(q)}_{V'_{d'}}(X) · ∏_{c=1}^{2^a−1} P^{(q)}_{h'}(ζ^c X)    (checked at (h,d) = (16,4), (16,8), (32,8), (32,12), (32,16), (64,16), (64,48)).
(b) the valuation law of the ground in the corner 2h | d(j+1), a = v_2 d, b = v_2(j+1), h = 2^k ≥ 64 (the corner of §113):
      v(e_j(V_d)) = h + 2^b + 2^{min(a,b)} − 6 − 2[min(a,b) = 2] + [a = b](2^a − 2) + 2[a = b = k−1]
    (all classes at h = 64, 128; sampled walls at 256; at h = 32 the classes with min(a,b) ≥ 3 and a ≠ b also obey it).
(c) valuation domination: for v_2(d) = 2 at the middle layer the ground has v = 3h/2 − 4 and every flip term has v ≥ 3h/2 − 2, so every section has
      v(e_j(T)) = 3h/2 − 4 exactly (random sections at h = 32, 64, 128).
(d) D1 at the middle layer is solvable iff 16 | d (h = 32, 64, 128, 256): for v_2(d) ∈ {2, 3} no section has e_j(T) ≡ 0 mod 4.
Runs in ≈ 3 min."""
import sys, os, time, random
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def rot(a, s, h): s %= h; return ((a << s) | (a >> (h - s))) & ((1 << h) - 1)
def eser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(min(rmax, len(S)), 0, -1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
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
    return best
def rank_of(vs):
    basis = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
def v2(x): return (x & -x).bit_length() - 1
def law(a, b, k):
    h = 1 << k; m = min(a, b)
    return h + (1 << b) + (1 << m) - 6 - (2 if m == 2 else 0) + ((1 << a) - 2 if a == b else 0) + (2 if a == b == k - 1 else 0)
# (a) fold factorization, exact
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
def polymul(P, Q, h):
    out = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, p in enumerate(P):
        if not any(p): continue
        for jj, qv in enumerate(Q):
            if not any(qv): continue
            prod = [0] * h
            for c1, x in enumerate(p):
                if x == 0: continue
                for c2, y in enumerate(qv):
                    if y == 0: continue
                    cc = c1 + c2; sg = 1
                    while cc >= h: cc -= h; sg = -sg
                    prod[cc] += sg * x * y
            out[i + jj] = add(out[i + jj], prod)
    return out
def E_of(exps, h):
    P = [unit(h)]
    for e in exps: P = polymul(P, [unit(h), cshift(unit(h), e % (2 * h), h)], h)
    return P
oka = True
for h, d in ((16, 4), (16, 8), (32, 8), (32, 12), (32, 16), (64, 16), (64, 48)):
    a = v2(d); dp = d >> a; hp = h >> a
    lhs = E_of([v for v in range(h) if v not in (0, d)], h)
    rhs = E_of([(1 << a) * t for t in range(hp) if t not in (0, dp)], h)
    for c in range(1, 1 << a): rhs = polymul(rhs, E_of([(1 << a) * t + c for t in range(hp)], h), h)
    oka = oka and len(lhs) == len(rhs) and all(x == y for x, y in zip(lhs, rhs))
print(f"(a) fold factorization E_(V_d) = E^(q)_(V'_d') · ∏_c P^(q)_(h')(ζ^c X), exact at seven (h,d): {oka}  [{time.time()-t0:.0f}s]", flush=True)
check(oka, "fold factorization")
# (b) the valuation law in the corner
random.seed(11)
for h in (32, 64, 128, 256):
    k = h.bit_length() - 1
    ds = [d for d in range(4, h, 4)] if h <= 128 else sorted(set([4, 8, 16, 32, 64, 96, 128, 192, 240, 224]))
    okb = True; n = 0
    for d in ds:
        a = v2(d)
        corner = {}
        for j in range(0, h - 2):
            if (d * (j + 1)) % (2 * h) == 0: corner.setdefault(v2(j + 1), j)
        if not corner: continue
        L = layers_packed_all([v for v in range(h) if v not in (0, d)], h, max(corner.values()))
        for b, j in corner.items():
            if h == 32 and (min(a, b) < 3 or a == b): continue      # small-h exceptions excluded at h = 32
            v = val(L[j], h); n += 1
            if v != law(a, b, k): okb = False; print(f"   mismatch h={h} d={d} j={j} a={a} b={b}: v={v} law={law(a,b,k)}")
    print(f"(b) h={h}: ground valuation law in the corner on {n} (d,b)-classes: {okb}  [{time.time()-t0:.0f}s]", flush=True)
    check(okb, f"valuation law h={h}")
# (c) valuation domination for v_2(d) = 2 at the middle layer
for h in (32, 64, 128):
    j = h // 2 - 1; okc = True
    for d in (4, 12, h - 4):
        V = [v for v in range(h) if v not in (0, d)]
        for trial in range(3):
            F = [s for s in V if random.random() < 0.5]
            T = [s + (h if s in F else 0) for s in V]
            v = val(layers_packed_all(T, h, j)[j], h)
            okc = okc and v == 3 * h // 2 - 4
    print(f"(c) h={h}: every section of walls with v_2(d)=2 has v(e_j(T)) = 3h/2 − 4 = {3*h//2-4} at the middle layer (9 random sections): {okc}  [{time.time()-t0:.0f}s]", flush=True)
    check(okc, f"domination h={h}")
# (d) D1 solvable iff 16 | d
for h in (32, 64, 128, 256):
    j = h // 2 - 1; okd = True
    for d in range(4, h, 4):
        V = [v for v in range(h) if v not in (0, d)]; EV = eser_bits(V, h, j)
        recs = []
        for s in V:
            c = 0
            for m in range(j): c ^= rot(EV[m], s * (j - m), h)
            recs.append(c)
        g = layers_packed_all(V, h, j)[j]
        gp = sum(((x // 2) % 2) << i for i, x in enumerate(g))
        solvable = rank_of(recs + [gp]) == rank_of(recs)
        okd = okd and solvable == (d % 16 == 0)
    print(f"(d) h={h}: D1 at the middle layer solvable iff 16 | d: {okd}  [{time.time()-t0:.0f}s]", flush=True)
    check(okd, f"D1 solvability h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
