"""NS1003 §107 — THE RANK LAW OF THE DIGIT LADDER.  For V = [0,h)∖{0,d} at the middle layer j = h/2−1, the k-flip records
c_F = ζ^{ΣF} e_{j−k}(V∖F) (|F| = k) reduced mod 2 (coefficientwise) span an F_2-subspace of F_2^h whose dimension is INDEPENDENT of d:
   k = 1: h/8 + 2;   k = 2: 3h/8 + 3;   k = 3: 20 (h = 32), 36 (h = 64);   k = 4: 21 (h = 32) — saturating far below h.
On the affine space A of sections ≡ 0 (mod 4) (the D2 cases), the quadratic parts of the 128 (resp. 64, 32) coordinate maps span exactly h/4
dimensions, equal to the span of the pairs' parities restricted to A; the carry terms e_2(ε|_{S_c}) add nothing beyond the pairs
(their own span is the singles' span, h/8 + 2, contained in the pairs').  Checked at (h,d,j) = (32,16,15), (64,16,31), (64,32,31) for the
quadratic data, and at h = 32 (d = 8, 16; k ≤ 4), h = 64 (d = 16; k ≤ 3) for the k-flip spans.  Runs in ≈ 3 min."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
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
def bitsv(vec): return sum(((x % 2) & 1) << i for i, x in enumerate(vec))
def rank_of(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
def in_span(basis, v):
    while v:
        p = v.bit_length() - 1
        if p in basis: v ^= basis[p]
        else: return False
    return True
def span_basis(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return basis
# (a) k-flip spans mod 2 (parity arithmetic: ζ^s acts as an index shift, signs irrelevant)
def shift_bits(vb, s, h):
    s %= (2 * h); out = 0
    for c in range(h):
        if vb >> c & 1:
            cc = (c + s) % (2 * h)
            if cc >= h: cc -= h
            out ^= (1 << cc)
    return out
def kflip_ranks(h, d, kmax):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    LvB = [bitsv(x) for x in layers_packed_all(V, h, n)]
    def layers_minus(base, s, mmax):
        return [sum(0 for _ in ()) or __import__('functools').reduce(lambda a, b: a ^ b, [shift_bits(base[m - k], k * s, h) for k in range(m + 1)], 0) for m in range(mmax + 1)]
    ranks = []; level = {(): LvB}
    for k in range(1, kmax + 1):
        new = {}
        for F, tab in level.items():
            last = F[-1] if F else -1
            for s in V:
                if s > last: new[F + (s,)] = layers_minus(tab, s, j - k)
        ranks.append(rank_of([shift_bits(tab[j - k], sum(F), h) for F, tab in new.items()])); level = new
    return ranks
oka = True
for h, d, kmax, expect in ((32, 16, 4, [6, 15, 20, 21]), (32, 8, 4, [6, 15, 20, 21]), (64, 16, 3, [10, 27, 36])):
    r = kflip_ranks(h, d, kmax); oka = oka and r == expect
    print(f"(a) h={h} d={d}: F_2-rank of the k-flip records mod 2, k = 1..{kmax}: {r} (h/8+2 = {h//8+2}, 3h/8+3 = {3*h//8+3})  [{time.time()-t0:.0f}s]", flush=True)
check(oka, "k-flip spans")
# (b) quadratic parts on A: rank h/4 = pairs-only; carries add nothing
okb = True
for h, d in ((32, 16), (64, 16), (64, 32)):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; n = len(V); idx = {s: i for i, s in enumerate(V)}
    Lv = layers_packed_all(V, h, n); c0 = Lv[j]; Ls = {s: layers_packed_all([v for v in V if v != s], h, n - 1) for s in V}
    cs = {s: cshift(Ls[s][j - 1], s, h) for s in V}
    def pair_record(s, sp):
        out = [0] * h
        for k in range(j - 1):
            term = cshift(Ls[s][j - 2 - k], (k * sp) % (2 * h), h)
            out = [a + b for a, b in zip(out, term)] if k % 2 == 0 else [a - b for a, b in zip(out, term)]
        return out
    css = {(s, sp): cshift(pair_record(s, sp), (s + sp) % (2 * h), h) for i, s in enumerate(V) for sp in V[i + 1:]}
    b = {s: [c % 2 for c in cs[s]] for s in V}; cp = {k: [c % 2 for c in v] for k, v in css.items()}
    gam = [(c // 2) % 2 for c in c0]
    rows = [(sum(1 << idx[s] for s in V if b[s][c]), gam[c]) for c in range(h)]
    piv = {}
    for m, r in rows:
        while m:
            p = m.bit_length() - 1
            if p in piv: m ^= piv[p][0]; r ^= piv[p][1]
            else: piv[p] = (m, r); break
    K = []
    for fi in [i for i in range(n) if i not in piv]:
        v = 1 << fi
        for p in sorted(piv):
            m, r = piv[p]
            if bin(m & v & ~(1 << p)).count('1') & 1: v |= (1 << p)
        K.append(v)
    mdim = len(K); eps_lin = {s: sum(1 << i for i, kv in enumerate(K) if kv >> idx[s] & 1) for s in V}
    def quad_rank(use_pairs, use_carry):
        vecs = []
        for c in range(h):
            M = [0] * mdim; Sc = [s for s in V if b[s][c]]
            prods = ([(s, sp) for i1, s in enumerate(Sc) for sp in Sc[i1 + 1:]] if use_carry else []) + ([key for key, vec in cp.items() if vec[c]] if use_pairs else [])
            for s, sp in prods:
                x = eps_lin[s]
                while x:
                    i = (x & -x).bit_length() - 1; x &= x - 1; M[i] ^= eps_lin[sp]
            vb = 0; pos = 0
            for i in range(mdim):
                x = M[i] & ~(1 << i)
                for jj in range(i + 1, mdim):
                    bit = ((M[i] >> jj) ^ (M[jj] >> i)) & 1
                    if bit: vb |= (1 << pos)
                    pos += 1
            vecs.append(vb)
        return rank_of(vecs)
    rt, rp, rc = quad_rank(True, True), quad_rank(True, False), quad_rank(False, True)
    rb = rank_of([bitsv(b[s]) for s in V]); rpairs = rank_of([bitsv(v) for v in cp.values()])
    ok = rt == h // 4 and rp == h // 4 and rc == rb and rb == h // 8 + 2 and rpairs == 3 * h // 8 + 3; okb = okb and ok
    print(f"(b) (h,d)=({h},{d}): dim A = {mdim}; singles mod 2 rank {rb} (= h/8+2), pairs mod 2 rank {rpairs} (= 3h/8+3); quadratic parts on A: total {rt}, pairs-only {rp}, carries-only {rc} (= h/4, h/4, singles' rank): {ok}  [{time.time()-t0:.0f}s]", flush=True)
check(okb, "quadratic rank law")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
