#!/usr/bin/env python3
r"""O026ey -- STEP 0, THE PERIODIC PART: a line whose undefected periodic sets over all m'-subsets of some (m'+2)-point subset
of the horizon are rung-M certificates is a carrier line at level M (or its two words are dependent modulo the code)   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 85.  Runtime ~30 s.  For a line (sigma^u, sigma^w) in F^D x F^D
and a level M | D put m' = D/M - 1 and sigma^{(r)}_i = sigma_{Mi+r} (the polyphase components, r < M, i <= m').  For a horizon set B,
|B| = m', with locator G_B, the periodic set T_B = pi^{-1}(B) has V_T = G_B(z^M) and rows (H v_T)_r = <G_B, sigma^{(r)}>, r < M.

 (a) [P] THEOREM.  char F > 2, Omega a set of >= m'+2 points, and for every m'-subset B of Omega the M x 2 matrix
     N(G_B) = [<G_B, sigma^{u,(r)}>, <G_B, sigma^{w,(r)}>]_r has rank <= 1.  Then sigma^{u,(r)} = c_r s^u, sigma^{w,(r)} = c_r s^w
     for one c in F^M (a carrier), or sigma^u, sigma^w are proportional.  Proof: each 2 x 2 minor is a quadratic form vanishing on
     the locators, hence zero (round note section 147, degree 2); a matrix of linear forms of rank <= 1 has proportional rows or
     proportional columns (unique factorisation).
 (b) [T] The input of (a): the squares of the m'-subset locators of an (m'+2)-subset of the horizon are a basis of Sym^2
     (rank 10 of 10 for m' = 3, 36 of 36 for m' = 7), at (n, M) = (16, 2), (32, 4), (32, 2), (64, 4).
 (c) [T] At (16, 8), rung 2 = M: a carrier line with random carrier and random folded words has 56 certificates, exactly the
     56 periodic sets, with 56 distinct gamma; a line that is a carrier in u only, a line with two different carriers, and a
     random line have 0 certificates.  At (32, 16), rung 4 = M (M = 4): the same, 56 certificates = the 56 periodic sets, and 0.

This is the complete-family case of step 0.  Lines with many certificates and no complete sub-family are not covered (the
round note's (IB')).  Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); rng = random.Random(8); inv = lambda v: pow(v, q - 2, q)
    def rank_mod(rows):
        rows = [r[:] for r in rows]; rk = 0
        for c in range(len(rows[0])):
            p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if p is None: continue
            rows[rk], rows[p] = rows[p], rows[rk]; iv = inv(rows[rk][c]); rows[rk] = [v * iv % q for v in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][c]: f = rows[i][c]; rows[i] = [(v - f * w) % q for v, w in zip(rows[i], rows[rk])]
            rk += 1
        return rk
    def loc(pts):
        P = [1]
        for s in pts: P = [((P[i - 1] if i else 0) - s * (P[i] if i < len(P) else 0)) % q for i in range(len(P) + 1)]
        return P
    # (b)
    for n, M in ((16, 2), (32, 4), (32, 2), (64, 4)):
        g = ns.order_n_elt(n, q); hor = [pow(g, M * k, q) for k in range(n // M)]; mp = n // (2 * M) - 1; Om = rng.sample(hor, mp + 2); rows = []
        for B in itertools.combinations(Om, mp):
            G = loc(B); rows.append([G[i] * G[j] % q * (1 if i == j else 2) % q for i in range(mp + 1) for j in range(i, mp + 1)])
        assert len(rows) == rank_mod(rows) == (mp + 1) * (mp + 2) // 2
    print(f"(b) squares of the m'-subset locators of an (m'+2)-set: a basis of Sym^2 at four (n, M)  [{time.time()-t0:.0f}s]")
    # (c)
    for n, N, M in ((16, 8, 2), (32, 16, 4)):
        a = M; g = ns.order_n_elt(n, q); D = n - N; mp = D // M - 1; npr = n // M
        per = [frozenset((b + t * npr) % n for b in B for t in range(M)) for B in itertools.combinations(range(npr), mp)]
        car = lambda c, s: [c[l % M] * s[l // M] % q for l in range(D)]; rv = lambda m: [rng.randrange(1, q) for _ in range(m)]
        c1, c2 = rv(M), rv(M)
        lines = (("carrier", (car(c1, rv(mp + 1)), car(c1, rv(mp + 1)))), ("carrier in u only", (car(c1, rv(mp + 1)), rv(D))),
                 ("two carriers", (car(c1, rv(mp + 1)), car(c2, rv(mp + 1)))), ("random", (rv(D), rv(D))))
        for name, (su, sw) in lines:
            res, certs = ns.run(n, N, a, q, [(su, sw)], dump=True, g=g); (nb, nc) = res[0]
            C = {frozenset(i for i in range(n) if m >> i & 1): gm for m, gm in certs[0]}; assert len(C) == nc; pc = sum(T in C for T in per)
            if name == "carrier":
                assert pc == len(per) == 56 and len({C[T] for T in per}) == 56 and nc == 56, (n, nc, pc)
            else:
                assert nc == 0 and pc == 0, (n, name, nc)
            print(f"(c) ({n},{N}) rung {a}, {name}: {nc} certificates, #Bad {nb}, periodic sets among them {pc} / {len(per)}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
