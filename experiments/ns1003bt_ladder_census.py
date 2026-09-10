"""NS1003 §106 — (K1) FOR ALL SECTIONS OF EVERY TWO-WALL FAMILY AT EVERY INTERIOR LAYER, BY THE FULL-VECTOR LADDER.
For V = [0,h)∖{0,d}, layer j, sections T = V with signs ε ∈ {0,1}^{h−2} flipped, §93's Theorem 1 coefficientwise:
    e_j(T) ≡ c_∅ − 2Σ_s ε_s c_s + 4Σ_{s<s'} ε_sε_s' c_ss'  (mod 8),   c_∅ = e_j(V), c_s = ζ^s e_{j−1}(V∖{s}), c_ss' = ζ^{s+s'} e_{j−2}(V∖{s,s'}).
  D0: c_∅ ≢ 0 (mod 2) ⟹ every section ≢ 0 (mod 2).
  D1: c_∅ ≡ 0 (mod 2), γ' = (c_∅/2) mod 2 ∉ span_{F_2}{c_s mod 2} ⟹ every section ≢ 0 (mod 4).
  D2: otherwise, on the affine space A of sections ≡ 0 (mod 4), e_j(T)/4 ≡ Q(ε) (mod 2) with the explicit quadratic map
      Q = ⌊γ''/2⌋ + e_2(ε|_{S_c}) + Σ ε_s a_s + Σ ε_sε_s' c_ss' (γ'' = c_∅/2, c_s = 2a_s + b_s, S_c = {s : b_s[c] = 1}), validated against exact
      records on random points of A, and {ε ∈ A : Q(ε) = 0} decided by CryptoMiniSat (XOR-native).
Checked here: h = 32 (d = 1…16, j = 1…29): D0 452, D1 11, D2 1 — the D2 case (16, 15) UNSAT; h = 64 (d = 1…32, j = 1…61): D0 1920, D1 30, D2 2 —
(16, 31) and (32, 31), both UNSAT (re-run here if pycryptosat is installed; affine reduction ε = sol ⊕ K t first, then CryptoMiniSat on the quadratic system in t).
  h = 128 (d = 1…64, j = 1…125): D0 7920, D1 76, D2 4, all at the middle layer — (16, 63) and (48, 63) UNSAT by the affine combinations alone
  (the quadratic parts of the 128 coordinates span only 32 = h/4 dimensions, giving 96 affine combinations); (64, 63), the antipodal pair, is SAT:
  depth-3 sections exist (≥ 20 000 found, differences of rank 73, sampled valuations 384…406 = 3h…3h + 22, no zero record); (32, 63) see
  census_mod4_128.log / d2c_128_32.log.  Three-wall sets: h = 32, 465 sets, 13 020 cases, D0 12 966, D1 54, no D2; h = 64, 1 953 sets,
  117 180 cases, D0 116 862, D1 318, no D2 (census3_mod4.py); h = 128, 8 001 sets, 992 124 cases, D0 990 558 (census3_d0.py), the remaining 1 566 all D1 (census3_d1.py): no D2.
Runs in ≈ 2 min (+ the D2 SAT passes)."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import val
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
def record_packed(V, h, j): return layers_packed_all(V, h, j)[j]
def bits(vec): return sum(((c % 2) & 1) << i for i, c in enumerate(vec))
def span_basis(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return basis
def in_span(basis, v):
    while v:
        p = v.bit_length() - 1
        if p in basis: v ^= basis[p]
        else: return False
    return True
def census(h):
    tot = {'D0': 0, 'D1': 0, 'D2': 0}; d2 = []
    for d in range(1, h // 2 + 1):
        V = [v for v in range(h) if v not in (0, d)]; n = len(V)
        Lv = layers_packed_all(V, h, n); Ls = {s: layers_packed_all([v for v in V if v != s], h, n - 1) for s in V}
        for j in range(1, n):
            c0 = Lv[j]
            if any(c % 2 for c in c0): tot['D0'] += 1; continue
            gamma = bits([c // 2 for c in c0]); basis = span_basis([bits(cshift(Ls[s][j - 1], s, h)) for s in V])
            if not in_span(basis, gamma): tot['D1'] += 1
            else: tot['D2'] += 1; d2.append((d, j))
    return tot, d2
def d2_pass(h, d, j):
    """Affine reduction on A (ε = sol ⊕ K t), then CryptoMiniSat on the quadratic system in t.  Returns (validated, rank, dim A, #affine coords, sat)."""
    V = [v for v in range(h) if v not in (0, d)]; n = len(V); idx = {s: i for i, s in enumerate(V)}
    Lv = layers_packed_all(V, h, n); c0 = Lv[j]; Ls = {s: layers_packed_all([v for v in V if v != s], h, n - 1) for s in V}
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
        if r ^ (bin(m & sol & ~(1 << p)).count('1') & 1): sol |= (1 << p)
    assert all((bin(m & sol).count('1') & 1) == r for m, r in rows)
    free = [i for i in range(n) if i not in piv]; K = []
    for fi in free:
        v = 1 << fi
        for p in sorted(piv):
            m, r = piv[p]
            if bin(m & v & ~(1 << p)).count('1') & 1: v |= (1 << p)
        K.append(v)
    mdim = len(K); eps_const = {s: (sol >> idx[s]) & 1 for s in V}; eps_lin = {s: sum(1 << i for i, kv in enumerate(K) if kv >> idx[s] & 1) for s in V}
    def popc(x): return bin(x).count('1')
    forms = []
    for c in range(h):
        const = u[c]; lin = 0; M = [0] * mdim
        for s in V:
            if a[s][c]: const ^= eps_const[s]; lin ^= eps_lin[s]
        Sc = [s for s in V if b[s][c]]
        prods = [(s, sp) for i1, s in enumerate(Sc) for sp in Sc[i1 + 1:]] + [key for key, vec in cp.items() if vec[c]]
        for s, sp in prods:
            cs_, ls_, cp_, lp_ = eps_const[s], eps_lin[s], eps_const[sp], eps_lin[sp]
            const ^= cs_ & cp_
            if cs_: lin ^= lp_
            if cp_: lin ^= ls_
            x = ls_
            while x:
                i = (x & -x).bit_length() - 1; x &= x - 1; M[i] ^= lp_
        U = [0] * mdim
        for i in range(mdim):
            if M[i] >> i & 1: lin ^= (1 << i)
            x = M[i] & ~(1 << i)
            while x:
                jj = (x & -x).bit_length() - 1; x &= x - 1; lo, hi = min(i, jj), max(i, jj); U[lo] ^= (1 << hi)
        forms.append((const, lin, U))
    random.seed(4); okv = True
    for _ in range(10):
        t = random.getrandbits(mdim); eps = sol
        for i, kv in enumerate(K):
            if t >> i & 1: eps ^= kv
        e = record_packed([s + (h if eps >> idx[s] & 1 else 0) for s in V], h, j)
        qv = []
        for const, lin, U in forms:
            val_ = const ^ (popc(lin & t) & 1)
            for i in range(mdim):
                if t >> i & 1: val_ ^= popc(U[i] & t) & 1
            qv.append(val_)
        okv = okv and all(x % 4 == 0 for x in e) and [(x // 4) % 2 for x in e] == qv
    naff = sum(1 for const, lin, U in forms if not any(U))
    import pycryptosat
    from collections import Counter
    solver = pycryptosat.Solver(); nxt = [mdim + 1]; pv = {}
    def pvar(i, jj):
        key = (min(i, jj), max(i, jj))
        if key not in pv:
            pv[key] = nxt[0]; z = nxt[0]; solver.add_clause([-z, key[0] + 1]); solver.add_clause([-z, key[1] + 1]); solver.add_clause([z, -(key[0] + 1), -(key[1] + 1)]); nxt[0] += 1
        return pv[key]
    for const, lin, U in forms:
        lits = [i + 1 for i in range(mdim) if lin >> i & 1]
        for i in range(mdim):
            x = U[i]
            while x:
                jj = (x & -x).bit_length() - 1; x &= x - 1; lits.append(pvar(i, jj))
        cnt = Counter(lits); lits = [l for l, k in cnt.items() if k % 2]
        if lits: solver.add_xor_clause(lits, bool(const))
        elif const: return okv, len(piv), mdim, naff, False
    sat, model = solver.solve()
    return okv, len(piv), mdim, naff, sat
for h, exp in ((32, (452, 11, [(16, 15)])), (64, (1920, 30, [(16, 31), (32, 31)]))):
    tot, d2 = census(h)
    ok = (tot['D0'], tot['D1'], d2) == exp; check(ok, f"census h={h}")
    print(f"h={h}: all d ≤ h/2, all interior j: D0 {tot['D0']}, D1 {tot['D1']}, D2 needed {tot['D2']} at {d2}: {ok}  [{time.time()-t0:.0f}s]", flush=True)
try:
    import pycryptosat
    for h, d, j in ((32, 16, 15), (64, 16, 31), (64, 32, 31)):
        okv, rk, dimA, naff, sat = d2_pass(h, d, j); check(okv and not sat, f"D2 ({h},{d},{j})")
        print(f"D2 ({h},{d},{j}): Q validated {okv}; rank {rk}, dim A = {dimA}, affine coordinates {naff}; sections with e_j(T) ≡ 0 mod 8: {'SOME (SAT)' if sat else 'NONE (UNSAT)'}  [{time.time()-t0:.0f}s]", flush=True)
except ImportError:
    print("D2 passes SKIPPED (pycryptosat not installed): see d2_64_16.log, d2_64_32.log", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
