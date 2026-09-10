"""NS1003 §112 — THE GROUND OF EVERY WALL SET MOD 2, EXACTLY; (K1) AT THE MIDDLE LAYER FOR ALL WALL PAIRS WITH 4 ∤ d; THE QUADRUPLE LAW FOR 4 | d.
(a) e_j([0,h)∖W_0) ≡ Σ_{r=0}^{j} 1_{⟨r⟩} · h_{j−r}(ζ^{W_0})  (mod 2), 1_{⟨0⟩} := 1, for two-, three- and four-wall sets, all j (h = 32, 64, 128).
(b) at the middle layer j = h/2−1:  e_j(V_d) ≡ [h/2]_{ζ^d} + [d odd]·u^{h−1}; valuation h/2−1 (d odd), h−2 (d ≡ 2 mod 4), ∞ (4 | d): D0 holds iff 4 ∤ d
    (all d, h = 16 … 512).  Hence every section of every wall pair with 4 ∤ d has a nonvanishing middle-layer record.
(c) for every d with 4 | d (h = 32, 64, 128): the D1 kernel contains every Klein quadruple {±s, ±s+h/2} of odd positions, the singles' rank is
    h/8 + 2, and the singles at positions 4 | s vanish.
(d) rung 2 at d = h/2: the joint radical on A of the bilinear forms (pair records + carries) has dimension 7 (h = 32), 13 (h = 64); the
    quadruple, reflection-pair and octuple moves are not in it (the naive K-filtration conjecture of §111(c) is false).
Runs in ≈ 1.5 min."""
import sys, os, time, itertools, random
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def rot(a, s, h): s %= h; return ((a << s) | (a >> (h - s))) & ((1 << h) - 1)
def mulR(a, b, h):
    out = 0
    while b:
        c = b & -b; out ^= rot(a, c.bit_length() - 1, h); b ^= c
    return out
def eser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(min(rmax, len(S)), 0, -1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def hser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(1, rmax + 1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def ind(pred, h): return sum(1 << x for x in range(h) if pred(x))
def rank_of(vs):
    basis = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
def kernel(vecs, n):
    basis = {}; ker = []
    for i in range(n):
        v, tag = vecs[i], 1 << i
        while v:
            p = v.bit_length() - 1
            if p in basis: bv, bt = basis[p]; v ^= bv; tag ^= bt
            else: basis[p] = (v, tag); break
        if v == 0: ker.append(tag)
    return ker
def udig_val(a, h):
    for n in range(h):
        b = 0; aa = a
        while aa:
            c = aa & -aa; i = c.bit_length() - 1; aa ^= c
            if (n & ~i) == 0: b ^= 1
        if b: return n
    return h
def upow_zeta(n, h):
    from math import comb
    return sum(1 << (i % h) for i in range(n + 1) if comb(n, i) % 2) if n < h else 0
def singles_of(h, d):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; EV = eser_bits(V, h, j); recs = {}
    for s in V:
        c = 0
        for m in range(j): c ^= rot(EV[m], s * (j - m), h)
        recs[s] = c
    return V, EV, recs
random.seed(1)
# (a)
for h in (32, 64, 128):
    ok = True; sub = [0] + [ind(lambda x, r=r: x % (r & -r) == 0, h) for r in range(1, h)]
    for W0 in ([0, 16], [0, 6], [0, 5, 17], [0, 3, 8, 21], sorted(random.sample(range(1, h), 3) + [0])):
        V = [v for v in range(h) if v not in W0]; EV = eser_bits(V, h, h - len(W0)); Hw = hser_bits(W0, h, h - 1)
        for j in range(0, h - len(W0)):
            pred = Hw[j]
            for r in range(1, j + 1): pred ^= mulR(sub[r], Hw[j - r], h)
            ok = ok and pred == EV[j]
    print(f"(a) h={h}: e_j([0,h)∖W0) ≡ Σ_r 1_<r> h_(j−r)(ζ^W0) mod 2, 2–4 walls, all j: {ok}  [{time.time()-t0:.0f}s]", flush=True)
    check(ok, f"ground formula h={h}")
# (b)
for h in (16, 32, 64, 128, 256, 512):
    j = h // 2 - 1; okb = True; vals = {}
    for d in range(1, h):
        V = [v for v in range(h) if v not in (0, d)]; g = eser_bits(V, h, j)[j]
        # predicted: [h/2]_{ζ^d} + [d odd] u^{h-1}
        pred = 0
        for l in range(h // 2): pred ^= rot(1, d * l, h)
        if d % 2 == 1: pred ^= upow_zeta(h - 1, h)
        okb = okb and g == pred
        v = udig_val(g, h); cls = 'odd' if d % 2 else ('2mod4' if d % 4 == 2 else '4|d')
        vals.setdefault(cls, set()).add(v)
    law = vals['odd'] == {h // 2 - 1} and vals['2mod4'] == {h - 2} and vals['4|d'] == {h}
    print(f"(b) h={h}: e_j(V_d) ≡ [h/2]_(ζ^d) + [d odd]u^(h−1) for all d: {okb}; valuations by class {vals}: law (h/2−1, h−2, ∞): {law}  [{time.time()-t0:.0f}s]", flush=True)
    check(okb and law, f"D0 law h={h}")
# (c)
for h in (32, 64, 128):
    okc = True
    for d in range(4, h, 4):
        V, EV, recs = singles_of(h, d); idx = {s: i for i, s in enumerate(V)}
        rk = rank_of([recs[s] for s in V])
        seen = set(); okq = True
        for s in V:
            if s % 2 == 1 and s not in seen:
                q = {s, (-s) % h, (s + h // 2) % h, (-s + h // 2) % h}; seen |= q
                okq = okq and (recs[s] ^ recs[(-s) % h] ^ recs[(s + h // 2) % h] ^ recs[(-s + h // 2) % h]) == 0
        ok4 = all(recs[s] == 0 for s in V if s % 4 == 0)
        okc = okc and rk == h // 8 + 2 and okq and ok4
    print(f"(c) h={h}: for every 4 | d: rank h/8+2, every Klein quadruple in the D1 kernel, singles at 4 | s vanish: {okc}  [{time.time()-t0:.0f}s]", flush=True)
    check(okc, f"quadruple law h={h}")
# (d)
for h, expect in ((32, 7), (64, 13)):
    j = h // 2 - 1; d = h // 2; V, EV, recs = singles_of(h, d); n = len(V); idx = {s: i for i, s in enumerate(V)}
    def hn(nn, s, sp):
        out = 0
        for a in range(nn + 1): out ^= rot(1, s * a + sp * (nn - a), h)
        return out
    pairs = {}
    for s, sp in itertools.combinations(V, 2):
        c = 0
        for m in range(j - 1): c ^= mulR(EV[m], hn(j - 2 - m, s, sp), h)
        pairs[(s, sp)] = rot(c, s + sp, h)
    A = kernel([recs[s] for s in V], n); dimA = len(A)
    S_c = [sum(1 << idx[s] for s in V if recs[s] >> c & 1) for c in range(h)]
    Mrows = []
    for c in range(h):
        rows = [0] * n
        for (s, sp), pv in pairs.items():
            bit = (pv >> c & 1) ^ (1 if (S_c[c] >> idx[s] & 1) and (S_c[c] >> idx[sp] & 1) else 0)
            if bit: rows[idx[s]] |= 1 << idx[sp]; rows[idx[sp]] |= 1 << idx[s]
        Mrows.append(rows)
    def Bvec(c, x):
        out = 0; xx = x
        while xx:
            b = xx & -xx; i = b.bit_length() - 1; xx ^= b; out ^= Mrows[c][i]
        return out
    functionals = [Bvec(c, a) for c in range(h) for a in A]
    cond_rows = [sum(((bin(f & A[i]).count('1') & 1) << i) for i in range(dimA)) for f in functionals]
    dimRad = dimA - rank_of(cond_rows)
    def in_rad(mask): return all(bin(f & mask).count('1') % 2 == 0 for f in functionals)
    q16 = pow(5, h // 16, h); moves_out = True
    for s in (1, 3, 5):
        quad = sum(1 << idx[x] for x in {s, (-s) % h, (s + d) % h, (-s + d) % h})
        refl = (1 << idx[s]) | (1 << idx[(-s) % h]); sp = (q16 * s) % h
        octr = sum(1 << idx[x] for x in {s, (-s) % h, sp, (-sp) % h})
        moves_out = moves_out and not in_rad(quad) and not in_rad(refl) and not in_rad(octr)
    print(f"(d) h={h}: dim A = {dimA}, dim Rad = {dimRad} (expected {expect}); quadruple / reflection-pair / octuple moves outside the radical: {moves_out}  [{time.time()-t0:.0f}s]", flush=True)
    check(dimRad == expect and moves_out, f"rung-2 radical h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
