"""NS1003 §116 — THE HOPF READING: what the group algebra of the Galois group says about the first rung.
(a) equivariance mod 2: σ_t(c_x^{(d)}) = c_{tx}^{(td)} for odd t (positions mod h; the antipodal signs are invisible mod 2), h = 32, 64 —
    so the walls of one depth form one orbit and the Klein-quadruple law of §112(c) need only be proved for d = 2^a, one wall per depth.
(b) the first rung's image (odd singles) at d = h/2 over G = ⟨−1, 5⟩, and at d = h/4 over the stabiliser ⟨−3, 5⟩ ≅ {t ≡ 1 mod 4}, is a
    UNISERIAL cyclic module of length h/8 + 1 (Loewy layers all of dimension 1, socle of dimension 1): one Jordan block of the generator 5
    with −1 acting trivially; the even singles add one more simple summand.  h = 32, 64.
Runs in seconds."""
import sys, os, time
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def rot(a, s, h): s %= h; return ((a << s) | (a >> (h - s))) & ((1 << h) - 1)
def eser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(min(rmax, len(S)), 0, -1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def galois(a, t, h):
    out = 0
    for x in range(h):
        if a >> x & 1: out ^= 1 << ((t * x) % h)
    return out
def span_basis(vs):
    basis = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return list(basis.values())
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
def singles(h, d):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; EV = eser_bits(V, h, j); recs = {}
    for s in V:
        c = 0
        for m in range(j): c ^= rot(EV[m], s * (j - m), h)
        recs[s] = c
    return V, recs
def closure(gens, act):
    M = span_basis(gens); changed = True
    while changed:
        changed = False; new = span_basis(M + [f(v) for v in M for f in act])
        if len(new) > len(M): M = new; changed = True
    return M
def loewy(M, act):
    layers = []; cur = M
    while cur:
        nxt = span_basis([f(v) ^ v for v in cur for f in act]); layers.append(len(cur) - len(nxt)); cur = nxt
    return layers
def socle_dim(M, act, h):
    n = len(M)
    def img(i):
        v = M[i]; return sum(((f(v) ^ v) << (k * h)) for k, f in enumerate(act))
    return len(kernel([img(i) for i in range(n)], n))
for h in (32, 64):
    # (a) equivariance
    oka = True
    for d in (h // 2, h // 4, 4, 12):
        V, recs = singles(h, d)
        for t in (3, 5, 7):
            Vt, rect = singles(h, (t * d) % h)
            oka = oka and all(galois(recs[x], t, h) == rect[(t * x) % h] for x in V)
    print(f"(a) h={h}: σ_t(c_x^(d)) = c_(tx)^(td) mod 2 for t = 3, 5, 7 and d = h/2, h/4, 4, 12: {oka}", flush=True)
    check(oka, f"equivariance h={h}")
    # (b) module structure
    for d, gens_t, name in ((h // 2, (3, 5, -1), "G = <-1, 5>"), (h // 4, (5, -3), "Stab = <-3, 5>")):
        V, recs = singles(h, d)
        act = [lambda v, t=t: galois(v, t % h, h) for t in gens_t]
        M = closure([recs[s] for s in V if s % 2 == 1], act)
        cyc = len(closure([recs[1]], act)) == len(M)
        L = loewy(M, act); soc = socle_dim(M, act, h)
        Mall = closure([recs[s] for s in V], act); Lall = loewy(Mall, act)
        ok = len(M) == h // 8 + 1 and all(x == 1 for x in L) and soc == 1 and cyc and len(Mall) == h // 8 + 2 and Lall[0] == 2 and all(x == 1 for x in Lall[1:])
        print(f"(b) h={h} d={d} over {name}: odd singles' module dim {len(M)}, Loewy layers {L}, socle {soc}, cyclic {cyc}; all singles: dim {len(Mall)}, layers {Lall}: uniserial of length h/8+1 (+1 simple): {ok}  [{time.time()-t0:.0f}s]", flush=True)
        check(ok, f"uniserial h={h} d={d}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
