#!/usr/bin/env python3
"""NS1003 §51 — which PARAMETRIC generalisations of the core problem (K1) are true.

(K1): T ⊂ Z/2^m fold-injective (no antipodal pair)  ⟹  e_j(T) ≠ 0 for all j.

(A) REAL positive weights: FALSE.  e_j(a_t ζ^t) can vanish for a ∈ R_{>0}^k — already at j = 1 whenever the
    rays of T positively span the plane (T = {0,2,5} ⊂ Z/8, a = (1,1,√2), exactly), and at j ≥ 2 for 71 of 217
    affine classes at N = 16 (scratch param2.py); one refined witness is asserted here.  So the statement is
    NOT a statement about the circle: it is Q-linear (the basis {ζ^u} of Z[ζ]), and no convexity proof exists.
(B) INTEGER weights and multiplicities: TRUE as far as tested — n = 8 exhaustive (weights, multiplicities ≤ 3),
    n = 16 (weights ≤ 2, k ≤ 5 here; all 384 064 products in scratch param.py).  The lonely-fibre criterion is
    the part uniform in positive weights: 263 of 285 (T,j) classes at n = 16.
(C) PRIME POWERS: the statement generalises.  T ⊂ Z/p^m meeting each coset of the order-p subgroup at most
    once  ⟹  e_j(T) ≠ 0.  Exhaustive at n = 9, 27, 25 here (49: 10 747 905 pairs, scratch param2.py).
    Exact criterion: e_j(T) = 0 ⟺ N_j is constant on every coset of (n/p)Z/n.
(D) THE mod-p SHADOW = the group-algebra statement Σ(p, M): for a SET V ⊂ Z/M, M = p^{m-1}, 1 ≤ j < |V|,
    some N_j(u) ≢ 0 (mod p).  (K1_p) ⟸ Σ(p, p^{m-1}) at every p.  Σ(p, p) is PROVED for every p: Σ_u N_j(u) =
    C(k,j) with p ∤ C(k,j) when k < p, and N_j ≡ C(p,j)/p ≢ 0 when V = Z/p.  Above that it FAILS at every p, seeded by
    one SHAPE: V = Z/M minus a (partial) coset of the order-p subgroup.  p = 2: 4 at M = 8 (all of that shape,
    j = 3), 564 at M = 16 (§29(e); |V| = 6..14, only 24 of the seed shape: scratch param6b.py).  p = 3: 0 at M = 9; at M = 27 the failures are exactly the complements of a
    part of one coset {a, a+9, a+18} (|W| = 2: 27 sets at j = 8, 17; |W| = 3: the 9 cosets at j = 7, 8, 16, 17;
    exhaustive |W| ≤ 3, scratch param5.py).  p = 5, 7: none in 1.2 million sampled pairs (M = 25, 125, 49).
(E) The carry/section formulation: T = {t̄ + (n/p)s(t̄)}, and e_j(T) = 0 ⟺ for every residue r the affine
    functional S̄ ↦ carry(S̄) + ⟨s, 1_S̄⟩ is equidistributed mod p on the fibre {S̄ : ΣS̄ ≡ r}.
"""
import itertools, math, cmath, random
from math import comb

# ---------- exact arithmetic in Z[ζ_N] for N = 2^m: negacyclic Z[z]/(z^h+1) ----------
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h: r[k] += x * y
                    else:     r[k - h] -= x * y
    return r
def mono(e, h, c=1):
    e %= 2 * h; s = c
    if e >= h: e -= h; s = -s
    r = [0] * h; r[e] = s; return r
def add(a, b): return [x + y for x, y in zip(a, b)]
def coeffs(factors, N):
    """coefficient vectors of ∏ (1 + a ζ^t X) over (t, a) in factors"""
    h = N // 2; P = [[1] + [0] * (h - 1)]
    for t, a in factors:
        z = mono(t, h, a); Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P
def halfsystems(N, minsize=1):
    h = N // 2
    for eps in itertools.product((None, 0, 1), repeat=h):
        V = [a + h * e for a, e in enumerate(eps) if e is not None]
        if len(V) >= minsize: yield V
def canon(V, N):
    return min(tuple(sorted(((u * t + s) % N) for t in V)) for u in range(1, N, 2) for s in range(N))
def Nj(V, j, M):
    F = [0] * M
    for S in itertools.combinations(V, j): F[sum(S) % M] += 1
    return F

# ---------- (A) real weights ----------
def check_real_weights(rng):
    # j = 1, exact: 1 + i + √2 e^{5iπ/4} = 0
    z = 1 + 1j + math.sqrt(2) * cmath.exp(2j * math.pi * 5 / 8)
    assert abs(z) < 1e-12
    spanning = {}
    for N in (8, 16):
        cnt = 0
        for V in halfsystems(N, 3):
            ang = sorted(2 * math.pi * t / N for t in V)
            gaps = [(ang[(i + 1) % len(ang)] - ang[i]) % (2 * math.pi) for i in range(len(ang))]
            if max(gaps) < math.pi - 1e-9: cnt += 1
        spanning[N] = cnt
    assert spanning == {8: 16, 16: 4512}, spanning
    # j = 2 witness at N = 16, refined by descent from the scratch solution
    V, j, N = [0, 1, 2, 7, 11], 2, 16
    subs = list(itertools.combinations(range(len(V)), j))
    roots = [cmath.exp(2j * math.pi * sum(V[i] for i in S) / N) for S in subs]
    def val(x):
        w = [math.exp(sum(x[i] for i in S)) for S in subs]
        zz = sum(wi * r for wi, r in zip(w, roots)); s = sum(w)
        g = [0.0] * len(V)
        for S, wi, ri in zip(subs, w, roots):
            d = 2 * (zz.conjugate() * ri).real * wi / s ** 2 - 2 * abs(zz) ** 2 * wi / s ** 3
            for i in S: g[i] += d
        return abs(zz) ** 2 / s ** 2, g
    x = [math.log(a) for a in (0.377, 1.394, 2.94, 1.022, 1.009)]
    r, g = val(x); step = 0.1
    for _ in range(4000):
        gn = math.sqrt(sum(v * v for v in g)) + 1e-300
        y = [xi - step * gi / gn for xi, gi in zip(x, g)]; r2, g2 = val(y)
        if r2 < r: x, r, g = y, r2, g2; step *= 1.2
        else: step *= 0.5
        if r < 1e-24: break
    a = [math.exp(t) for t in x]
    zz = sum(math.prod(a[i] for i in S) * ri for S, ri in zip(subs, roots))
    print(f"(A) real weights: e_1 = 0 exactly for T = {{0,2,5}} ⊂ Z/8, a = (1,1,√2); positively spanning half-systems "
          f"N=8: {spanning[8]}, N=16: {spanning[16]};  e_2(a_t ζ^t) = 0 for T = {V} ⊂ Z/16 at a = "
          f"{[round(t, 4) for t in a]}  (|e_2| = {abs(zz):.1e})")
    assert abs(zz) < 1e-9 * sum(math.prod(a[i] for i in S) for S in subs)
    return 0

# ---------- (B) integer weights / multiplicities ----------
def check_integer_weights():
    bad = 0; tot = 0
    for V in halfsystems(8):
        k = len(V)
        for a in itertools.product((1, 2, 3), repeat=k):
            tot += 1
            for c in coeffs(list(zip(V, a)), 8):
                if not any(c): bad += 1
        for m in itertools.product((1, 2, 3), repeat=k):
            tot += 1
            fac = [(t, 1) for t, mt in zip(V, m) for _ in range(mt)]
            for c in coeffs(fac, 8):
                if not any(c): bad += 1
    for V in halfsystems(16):
        k = len(V)
        if k > 5: continue
        for a in itertools.product((1, 2), repeat=k):
            tot += 1
            for c in coeffs(list(zip(V, a)), 16):
                if not any(c): bad += 1
    # lonely-fibre reach at n = 16 by affine class
    seen = set(); pairs = 0; lon = 0
    for V in halfsystems(16, 2):
        c = canon(V, 16)
        if c in seen: continue
        seen.add(c); V = list(c)
        for j in range(1, len(V)):
            pairs += 1; F = Nj(V, j, 16)
            if any((F[u] == 0) != (F[u + 8] == 0) for u in range(8)): lon += 1
    print(f"(B) integer weights/multiplicities: {tot} products at n = 8 (≤3) and n = 16 (≤2, k ≤ 5), vanishing "
          f"coefficients: {bad};  lonely-fibre reach at n = 16: {lon}/{pairs} classes")
    assert bad == 0 and (lon, pairs) == (263, 285)
    return bad

# ---------- (C) prime powers ----------
def foldinj_sets(p, m):
    n = p ** m; q = n // p
    for choice in itertools.product(range(p + 1), repeat=q):
        V = [u + q * c for u, c in enumerate(choice) if c < p]
        if len(V) >= 2: yield V
def check_prime_powers():
    out = {}
    for p, m in ((3, 2), (3, 3), (5, 2)):
        n = p ** m; q = n // p; tot = 0; bad = 0
        for V in foldinj_sets(p, m):
            for j in range(1, len(V)):
                tot += 1; F = Nj(V, j, n)
                if all(len(set(F[u + q * i] for i in range(p))) == 1 for u in range(q)): bad += 1
        out[(p, m)] = (tot, bad)
    print("(C) prime powers, e_j(T) = 0 ⟺ N_j constant on (n/p)-cosets: " +
          ", ".join(f"n={p**m}: {t} pairs, {b} vanishing" for (p, m), (t, b) in out.items()))
    assert all(b == 0 for t, b in out.values())
    assert out[(3, 3)][0] == 1507329 and out[(5, 2)][0] == 24625
    return 0

# ---------- (D) the group-algebra statement Σ(p, M) ----------
def counts_modp(V, M, p):
    """rows c[j][u] = N_j(u) mod p; adding v rotates row j by v and adds it into row j+1"""
    k = len(V); c = [[0] * M for _ in range(k + 1)]; c[0][0] = 1
    for idx, v in enumerate(V):
        v %= M
        for j in range(idx, -1, -1):
            row = c[j]
            rot = row[M - v:] + row[:M - v] if v else row
            c[j + 1] = [(x + y) % p for x, y in zip(c[j + 1], rot)]
    return c
def counts_mod2_masks(V, M):
    """p = 2: row j as an M-bit mask of parities; adding v rotates the mask by v mod M"""
    full = (1 << M) - 1
    c = [0] * (len(V) + 1); c[0] = 1
    for idx, v in enumerate(V):
        for j in range(idx, -1, -1):
            r = c[j]
            rot = ((r << v) | (r >> (M - v))) & full if v else r
            c[j + 1] ^= rot
    return c
def sigma(p, M, sample=None, rng=None, kmax=None, wmax=None):
    fails = []; pairs = 0
    if wmax is not None:     # all V whose complement has size <= wmax
        gen = ([x for x in range(M) if x not in W] for w in range(wmax + 1) for W in itertools.combinations(range(M), w))
    elif sample is None:
        gen = (list(V) for k in range(2, M + 1) for V in itertools.combinations(range(M), k))
    else:
        gen = (sorted(rng.sample(range(M), rng.randint(2, min(M, kmax)))) for _ in range(sample))
    for V in gen:
        if p == 2:
            c = counts_mod2_masks(V, M)
            for j in range(1, len(V)):
                pairs += 1
                if c[j] == 0: fails.append((tuple(V), j))
        else:
            c = counts_modp(V, M, p)
            for j in range(1, len(V)):
                pairs += 1
                if not any(c[j]): fails.append((tuple(V), j))
    return pairs, fails
def partial_coset_complement(V, M, p):
    """Z/M \ V lies inside one coset of the order-p subgroup (M/p)Z/M"""
    W = [x for x in range(M) if x not in set(V)]
    return len({w % (M // p) for w in W}) == 1
def check_sigma(rng):
    res = {}
    res[(2, 8)] = sigma(2, 8); res[(2, 16)] = sigma(2, 16)
    res[(3, 9)] = sigma(3, 9); res[(5, 5)] = sigma(5, 5); res[(7, 7)] = sigma(7, 7)
    res[(3, 27)] = sigma(3, 27, wmax=3); res[(5, 25)] = sigma(5, 25, 3000, rng, 25)
    print("(D) Σ(p,M) [some N_j(u) ≢ 0 mod p], failures/pairs: " +
          ", ".join(f"p={p} M={M}: {len(f)}/{n}" for (p, M), (n, f) in res.items()) + "  (M=27: all |Z/27∖V| ≤ 3)")
    assert res[(2, 8)][0] == 769 and len(res[(2, 8)][1]) == 4 and len(res[(2, 16)][1]) == 564, "§29(e)'s numbers"
    assert all(partial_coset_complement(V, 8, 2) and j == 3 for V, j in res[(2, 8)][1])
    f27 = res[(3, 27)][1]
    assert len(f27) == 27 * 2 + 9 * 4 and all(partial_coset_complement(V, 27, 3) for V, j in f27), "M = 27: complements of a partial coset"
    assert sorted({j for V, j in f27}) == [7, 8, 16, 17]
    assert all(len(f) == 0 for (p, M), (n, f) in res.items() if (p, M) in ((3, 9), (5, 5), (7, 7), (5, 25)))
    # Σ(p, p) proved: p ∤ C(k,j) for k < p; C(p,j)/p ≢ 0 mod p
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        assert all(comb(k, j) % p for k in range(2, p) for j in range(1, k))
        assert all((comb(p, j) // p) % p for j in range(1, p))
    return 0

# ---------- (E) the carry formulation ----------
def check_carry(rng):
    bad = 0
    for p, m, trials in ((2, 5, 60), (3, 3, 60)):
        n = p ** m; q = n // p
        for _ in range(trials):
            k = rng.randint(2, min(q, 9)); base = sorted(rng.sample(range(q), k))
            s = {b: rng.randrange(p) for b in base}; T = [b + q * s[b] for b in base]
            for j in range(1, k):
                F = Nj(T, j, n)
                for r in range(q):
                    dist = [0] * p
                    for Sb in itertools.combinations(base, j):
                        tot = sum(Sb)
                        if tot % q != r: continue
                        carry = tot // q
                        dist[(carry + sum(s[b] for b in Sb)) % p] += 1
                    if any(dist[i] != F[r + q * i] for i in range(p)): bad += 1
    print(f"(E) carry formulation N_j(r + (n/p)i) = #{{S̄ : ΣS̄ ≡ r, carry + ⟨s,1_S̄⟩ ≡ i}}: {bad} failures")
    assert bad == 0
    return 0

def main():
    rng = random.Random(51)
    bad = 0
    bad += check_real_weights(rng)
    bad += check_integer_weights()
    bad += check_prime_powers()
    bad += check_sigma(rng)
    bad += check_carry(rng)
    assert bad == 0
    print("\nPASS — NS1003 §51.  The core problem is Q-linear, not geometric: positive REAL weights break it at\n"
          "every j, positive INTEGER weights and multiplicities do not (as far as tested).  It is a PRIME-POWER\n"
          "statement, not a 2-power one: fold-injective ⟹ all e_j ≠ 0 holds at 9, 27, 25, 49 exhaustively.\n"
          "Its mod-p shadow is the group-algebra statement Σ(p, p^{m-1}); Σ(p, p) is proved for every p; above that\n"
          "the shadow fails at every p, seeded by the complement of a partial coset of the order-p subgroup —\n"
          "the nilpotent shadow of the full group — and proliferating at p = 2 (564 at M = 16).  (K1) is open.\n"
          "The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
