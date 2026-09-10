"""NS1003 §111 — THE OPEN MECHANISMS AT THE ANTIPODAL WALL, IN THE DISPLACEMENT CALCULUS.
(a) D1 in closed form at d = h/2: the kernel of ε ↦ Σ_s ε_s c_s (singles mod 2) is exactly
      { every Klein quadruple {±s, ±s+h/2} of odd positions has even flip parity }  ∩  { Σ_{t ≥ h/8} μ_t = 0, μ_t = ε_{5^t} + ε_{−5^t} }
      ∩ { Σ_{s odd} ε_s + Σ_{s ≡ 2 (4)} ε_s = 0 }   — h/8 + 2 independent conditions (h = 32 … 256);  the singles satisfy
      c_s + c_{−s} + c_{s+h/2} + c_{−s+h/2} = 0.
(b) the Galois structure of the pair records mod 2: σ_t(c_{ss'}) = c_{ts,ts'} and c_{ss'} = σ_s(c_{1,s'/s}) for s odd (h = 32, 64);
    the pairs' span by type: odd–odd h/4 + 2, odd–even 3h/8 + 3 (= everything), even–even 2; each even partner e gives h/4 + 2.
(c) the affine content: the exact ground e_j(V) at d = h/2 is ≡ 0 mod 2 (D0 fails, §108); γ' = e_j(V)/2 mod 2 is Galois-invariant,
    supported on the odd and ≡ 2 (4) positions (so D1 is solvable), with its two constants (c, c') reported (h = 32, 64, 128).
Runs in ≈ 1 min."""
import sys, os, time, itertools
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
def galois(a, t, h):
    out = 0
    for x in range(h):
        if a >> x & 1: out ^= 1 << ((t * x) % h)
    return out
def rank_of(vs):
    basis = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
def in_span(vs, w):
    return rank_of(list(vs) + [w]) == rank_of(list(vs))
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
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def singles(h):
    j = h // 2 - 1; d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    EV = eser_bits(V, h, j); recs = {}
    for s in V:
        c = 0
        for m in range(j): c ^= rot(EV[m], s * (j - m), h)
        recs[s] = c
    return V, EV, recs
# (a)
for h in (32, 64, 128, 256):
    d = h // 2; V, EV, recs = singles(h); idx = {s: i for i, s in enumerate(V)}
    K = kernel([recs[s] for s in V], len(V))
    conds = []; seen = set()
    for s in V:
        if s % 2 == 1 and s not in seen:
            quad = {s, (-s) % h, (s + d) % h, (-s + d) % h}; seen |= quad
            conds.append(sum(1 << idx[x] for x in quad))
    m2 = 0
    for t in range(h // 8, h // 4):
        s5 = pow(5, t, h); m2 ^= (1 << idx[s5]) ^ (1 << idx[(-s5) % h])
    conds.append(m2); conds.append(sum(1 << idx[s] for s in V if s % 2 == 1 or s % 4 == 2))
    ok = all(bin(kv & c).count('1') % 2 == 0 for kv in K for c in conds) and len(K) == len(V) - (h // 8 + 2) and rank_of(conds) == h // 8 + 2
    okq = all((recs[s] ^ recs[(-s) % h] ^ recs[(s + d) % h] ^ recs[(-s + d) % h]) == 0 for s in V if s % 2 == 1)
    print(f"(a) h={h}: dim ker {len(K)} = h−2−(h/8+2); kernel = quadruple parities ∩ two global parities: {ok}; quadruple sums of the singles vanish: {okq}  [{time.time()-t0:.0f}s]", flush=True)
    check(ok and okq, f"D1 closed form h={h}")
# (b)
for h in (32, 64):
    j = h // 2 - 1; d = h // 2; V, EV, recs = singles(h)
    def hn(n, s, sp):
        out = 0
        for a in range(n + 1): out ^= rot(1, s * a + sp * (n - a), h)
        return out
    pairs = {}
    for s, sp in itertools.combinations(V, 2):
        c = 0
        for m in range(j - 1): c ^= mulR(EV[m], hn(j - 2 - m, s, sp), h)
        pairs[(s, sp)] = rot(c, s + sp, h)
    def P(s, sp): return pairs[(s, sp)] if s < sp else pairs[(sp, s)]
    inv = {s: pow(s, -1, h) for s in V if s % 2 == 1}
    okg = True
    for s, sp in itertools.combinations(V, 2):
        if s % 2 == 1:
            r = (sp * inv[s]) % h
            if r not in (0, 1, d): okg = okg and P(s, sp) == galois(P(1, r), s, h)
        for t in (3, 5):
            ts, tsp = (t * s) % h, (t * sp) % h
            if ts != tsp and ts not in (0, d) and tsp not in (0, d): okg = okg and galois(P(s, sp), t, h) == P(ts, tsp)
    oo = [c for (s, sp), c in pairs.items() if s % 2 == 1 and sp % 2 == 1]
    oe = [c for (s, sp), c in pairs.items() if (s % 2) != (sp % 2)]
    ee = [c for (s, sp), c in pairs.items() if s % 2 == 0 and sp % 2 == 0]
    per_e = {e: rank_of([P(o, e) for o in V if o % 2 == 1]) for e in V if e % 2 == 0}
    r_all, r_oo, r_oe, r_ee = rank_of(list(pairs.values())), rank_of(oo), rank_of(oe), rank_of(ee)
    okr = r_all == 3 * h // 8 + 3 and r_oo == h // 4 + 2 and r_oe == 3 * h // 8 + 3 and r_ee == 2 and all(v == h // 4 + 2 for v in per_e.values())
    print(f"(b) h={h}: Galois structure of pairs: {okg}; ranks all {r_all} (3h/8+3), odd–odd {r_oo} (h/4+2), odd–even {r_oe}, even–even {r_ee}; per even partner {sorted(set(per_e.values()))} (h/4+2 = {h//4+2}): {okr}  [{time.time()-t0:.0f}s]", flush=True)
    check(okg and okr, f"pairs' Galois structure h={h}")
# (c) the affine content at h = 32, 64, 128: exact ground, γ'
for h in (32, 64, 128):
    j = h // 2 - 1; d = h // 2; V, EV, recs = singles(h)
    ground = layers_packed_all(V, h, j)[j]
    ok0 = all(x % 2 == 0 for x in ground)
    gp = sum(((x // 2) % 2) << i for i, x in enumerate(ground))     # γ' = e_j(V)/2 mod 2 (coefficientwise)
    # Galois invariance and support
    inv_ok = all(galois(gp, t, h) == gp for t in (3, 5, 7))
    supp4 = any(gp >> x & 1 for x in range(h) if x % 4 == 0)
    c_odd = gp >> 1 & 1; c_2 = gp >> 2 & 1
    solvable = in_span([recs[s] for s in V], gp)
    print(f"(c) h={h}: e_j(V) ≡ 0 mod 2: {ok0}; γ' Galois-invariant: {inv_ok}; γ' on 4Z/h: {supp4}; constants (c_odd, c_2) = ({c_odd}, {c_2}); γ' ∈ span of singles (D1 solvable): {solvable}  [{time.time()-t0:.0f}s]", flush=True)
    check(ok0 and inv_ok and (solvable == (not supp4)), f"affine content h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
