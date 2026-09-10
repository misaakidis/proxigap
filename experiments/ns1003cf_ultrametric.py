"""NS1003 §118 — THE ULTRAMETRIC READING OF TRANSVERSALITY.  Antipodal wall, middle layer.  The rung-2 map on the D1 space A (dim 7h/8−4):
Q_c(t) = u_c + e_2(ε|S_c) + Σ ε_s a_s[c] + Σ ε_sε_s' c_ss'[c]  (mod 2), ε = sol ⊕ K t  (the §106 construction, rebuilt here).
(a) h = 32: the system is inconsistent already in its affine coordinates — no section has e_j(T) ≡ 0 mod 8: the ground's residue class at
    radius 3h is a ball the flip sums never enter (§106's closure at conductor 64, mechanism named).
(b) the F_2-rank r of the h coordinate polynomials on A (independent rung-2 conditions) at h = 32, 64, and the Ax–Katz exponent ⌈(n−2r)/2⌉
    by which 2 divides the number of rung-2 survivors whenever the system is consistent.
Validated against exact records on random sections.  Runs in ≈ 1 min."""
import sys, os, time, random
from math import comb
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
def popc(x): return bin(x).count('1')
def build(h, d, j):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V); idx = {s: i for i, s in enumerate(V)}
    c0 = layers_packed_all(V, h, j)[j]; assert all(c % 2 == 0 for c in c0)
    Ls = {s: layers_packed_all([v for v in V if v != s], h, j - 1) for s in V}
    cs = {s: cshift(Ls[s][j - 1], s, h) for s in V}
    def pair_record(s, sp):
        out = [0] * h
        for k in range(j - 1):
            term = cshift(Ls[s][j - 2 - k], (k * sp) % (2 * h), h)
            out = [a + b for a, b in zip(out, term)] if k % 2 == 0 else [a - b for a, b in zip(out, term)]
        return out
    css = {(s, sp): cshift(pair_record(s, sp), (s + sp) % (2 * h), h) for i, s in enumerate(V) for sp in V[i + 1:]}
    gpp = [c // 2 for c in c0]; gam = [g % 2 for g in gpp]; u = [(g // 2) % 2 for g in gpp]
    b = {s: [c % 2 for c in cs[s]] for s in V}; a = {s: [(c // 2) % 2 for c in cs[s]] for s in V}; cp = {k: [c % 2 for c in v] for k, v in css.items()}
    rows = [(sum(1 << idx[s] for s in V if b[s][c]), gam[c]) for c in range(h)]
    piv = {}
    for m, r in rows:
        while m:
            p = m.bit_length() - 1
            if p in piv: m ^= piv[p][0]; r ^= piv[p][1]
            else: piv[p] = (m, r); break
        assert not (m == 0 and r == 1)
    sol = 0
    for p in sorted(piv):
        m, r = piv[p]
        if r ^ (popc(m & sol & ~(1 << p)) & 1): sol |= (1 << p)
    free = [i for i in range(n) if i not in piv]; K = []
    for fi in free:
        v = 1 << fi
        for p in sorted(piv):
            m, r = piv[p]
            if popc(m & v & ~(1 << p)) & 1: v |= (1 << p)
        K.append(v)
    mdim = len(K)
    eps_const = {s: (sol >> idx[s]) & 1 for s in V}
    eps_lin = {s: sum(1 << i for i, kv in enumerate(K) if kv >> idx[s] & 1) for s in V}
    forms = []
    for c in range(h):
        const = [u[c]]; lin = [0]; M = [0] * mdim
        def add_lin(s):
            const[0] ^= eps_const[s]; lin[0] ^= eps_lin[s]
        def add_prod(s, sp):
            cs_, ls_ = eps_const[s], eps_lin[s]; cp_, lp_ = eps_const[sp], eps_lin[sp]
            const[0] ^= cs_ & cp_
            if cs_: lin[0] ^= lp_
            if cp_: lin[0] ^= ls_
            x = ls_
            while x:
                i = (x & -x).bit_length() - 1; x &= x - 1; M[i] ^= lp_
        for s in V:
            if a[s][c]: add_lin(s)
        Sc = [s for s in V if b[s][c]]
        for i1, s in enumerate(Sc):
            for sp in Sc[i1 + 1:]: add_prod(s, sp)
        for key, vec in cp.items():
            if vec[c]: add_prod(*key)
        L = lin[0]; C = const[0]; U = [0] * mdim
        for i in range(mdim):
            if M[i] >> i & 1: L ^= (1 << i)
            for jj in range(mdim):
                if jj != i and M[i] >> jj & 1:
                    lo, hi = min(i, jj), max(i, jj); U[lo] ^= (1 << hi)
        forms.append((C, L, U))
    # validation against exact records
    random.seed(4); okv = True
    for _ in range(6):
        t = random.getrandbits(mdim); eps = sol
        for i, kv in enumerate(K):
            if t >> i & 1: eps ^= kv
        e = layers_packed_all([s + (h if eps >> idx[s] & 1 else 0) for s in V], h, j)[j]
        qv = []
        for C, L, U in forms:
            v_ = C ^ (popc(L & t) & 1)
            for i in range(mdim):
                if t >> i & 1: v_ ^= popc(U[i] & t) & 1
            qv.append(v_)
        okv = okv and [(x // 4) % 2 for x in e] == qv
    affine = [(L, C) for C, L, U in forms if not any(U)]
    piv2 = {}; inconsistent = False
    for L, C in affine:
        m, r = L, C
        while m:
            p = m.bit_length() - 1
            if p in piv2: m ^= piv2[p][0]; r ^= piv2[p][1]
            else: piv2[p] = (m, r); break
        if m == 0 and r == 1: inconsistent = True
    vecs = []
    for C, L, U in forms:
        vecs.append(C | (L << 1) | sum(U[i] << (1 + mdim + i * mdim) for i in range(mdim)))
    basis = {}
    for v in vecs:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    r = len(basis)
    return dict(mdim=mdim, valid=okv, n_affine=len(affine), affine_rank=len(piv2), inconsistent=inconsistent, r=r)
for h in (32, 64):
    R = build(h, h // 2, h // 2 - 1)
    ax = max(0, (R['mdim'] - 2 * R['r'] + 1) // 2)
    print(f"h={h}: D1 space dim {R['mdim']} (= 7h/8−4); rung-2 map validated on random sections: {R['valid']}; affine coordinates {R['n_affine']} of {h}, rank {R['affine_rank']}, inconsistent: {R['inconsistent']}; independent rung-2 conditions r = {R['r']}; Ax–Katz: 2^{ax} divides the survivor count when consistent  [{time.time()-t0:.0f}s]", flush=True)
    check(R['valid'], f"validation h={h}")
    if h == 32: check(R['inconsistent'], "h=32 rung 2 must be inconsistent (no section ≡ 0 mod 8)")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
