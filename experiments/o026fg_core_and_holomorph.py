#!/usr/bin/env python3
r"""O026fg -- THE CORE ON THE ERROR SIDE, AND THE HOLOMORPH: a hole-completed structured line is the pull-back pi^* of a horizon
line; a certificate is a polynomial of degree <= N - M agreeing with the fibre-constant word pi^* rho_gamma off S; the certificates
of one gamma are stars over the exact error supports (cores) of a short list of codewords; every core at M = 4, 8 is a union of
cosets of mu_{M/2}; the affine maps s -> zeta^c s^k fixing the folded point act on the twist defect theta = j - m' e' by
theta -> k theta   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 90.  Runtime ~5 min (engine runs at (32,16), q = 1179649).
rho_gamma(w) = sum_i h_i(gamma) w^{n'-1-i} (the factor 1/n dropped), h_i = x^i + gamma (delta_{i0} + zeta^j delta_{i m'}),
Theta(P) = sum_i h_i P_{M-1+Mi}; the core of a certificate S (a set) is {s in S : Theta(P_S/(z - s)) != 0}; defect_P(E) is the
number of points of E outside full cosets of mu_P.

 (a) [P]+[T] THE HOLOMORPH.  A_{c,k}: a -> k a + c with c = -(k-1)e/2 mod n/M fixes the folded point and sends the twist j to
     j + (k-1) theta.  For k = 3, 5, 7, 15 and the lines M = 4 (j = 6, 3, 2), M = 2 (j = 7, 4), M = 8 (j = 1) at rung M+1, the image
     of the certificate set of the line with holes R is exactly the certificate set of the line (x, j + (k-1) theta) with holes
     A R: 24 maps.  #Bad agrees except at M = 2, j = 7 (6271 -> 6270, 6270, 6270, 6269: collisions of the reductions).  The same
     gamma on every certificate only at M = 4, j = 6, k = 15.
 (b) [P]+[T] THE PULL-BACK.  On 300 sampled set-certificates per line (all 58 at M = 8), pi^* rho_gamma agrees on the complement of S
     with the polynomial of degree < N interpolating it at N of those points.
 (c) [T] CORES AND LISTS, every certificate that is a set, by (|E|, defect_M, defect_{M/2}) (defect_{M/2} := 0 at M = 2):
       M = 4, j = 3, rung 5:   505 sets;  (12,0,0) 505;  one codeword for each of the 46 gamma
       M = 4, j = 6, rung 5: 43969 sets;  (8,0,0) 43624, (12,0,0) 172, (12,12,0) 172, (14,10,0) 1;  codewords per gamma 1:10 2:18 3:1 4:3
       M = 4, j = 6, rung 4: 142737 sets; (8,0,0) 139251, (12,0,0) 1732, (12,12,0) 1732, (14,10,0) 22;  1:4 2:24 4:1 5:1 6:2
       M = 8, j = 1, rung 9:    58 sets;  (8,0,0) 58;  one codeword for each of the 4 gamma
       M = 2, j = 7, rung 3: 50687 sets;  (12,0) 41895, (14,0) 2800, (14,6) 3192, (14,10) 2352, (14,14) 448;  lists up to 16
     Every core at M = 4 and M = 8 has defect_{M/2} = 0.
     SCOPE: certificates with a hole inside T (multisets; Lane A's hole-blind case, A1, A8.3) are NOT covered by (b), (c); they
     number 108, 38902, 166444, 21, 4623 on the five lines above, and their error supports were not computed.
 (d) [P] (lane R, R20.5) FOLD ON THE ERROR SIDE: for P | M and c of degree <= N - M with error support E, |E| <= N - 1, E is a union
     of cosets of mu_P iff c is a polynomial in z^P.  So (c) says: every codeword of a set certificate at M = 4, 8 is a polynomial
     in z^{M/2}.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649; n = 32; h = 16

def census(M, R, j, a):
    g = ns.order_n_elt(n, q); gl, red = line(n, h, M, R, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl); assert len(C) == nc; return g, nb, C

def defect(S, P):
    Sc = Counter(S); K = Counter(Sc)
    for s in range(n // P):
        m = min(Sc[(s + t * (n // P)) % n] for t in range(P))
        for t in range(P): K[(s + t * (n // P)) % n] -= m
    return sum((+K).values())

if __name__ == "__main__":
    t0 = time.time(); inv = lambda v: pow(v, q - 2, q); rng = random.Random(14)
    # (a)
    badw = {(2, 7): {3: 6270, 5: 6270, 7: 6270, 15: 6269}}; maps = 0
    for M, j, a in ((4, 6, 5), (4, 3, 5), (4, 2, 5), (2, 7, 3), (2, 4, 3), (8, 1, 9)):
        mp = h // M - 1; e2 = M // 2; theta = (j - mp * e2) % n; R = list(range(M - 1)); g, nb, C = census(M, R, j, a)
        for k in (3, 5, 7, 15):
            c = (-(k - 1) // 2) % (n // M); f = lambda s: (k * s + c) % n; j2 = (j + (k - 1) * theta) % n
            assert (k * e2 + c * M) % n == e2 and (k * j + c * M * mp) % n == j2
            g2, nb2, C2 = census(M, [f(r) for r in R], j2, a); img = {frozenset(f(s) for s in T): gm for T, gm in C.items()}
            assert set(img) == set(C2) and nb2 == badw.get((M, j), {}).get(k, nb), (M, j, k, nb, nb2)
            same = sum(C2[T] == gm for T, gm in img.items()); assert same == (len(C) if (M, j, k) == (4, 6, 15) else 0), (M, j, k, same); maps += 1
        print(f"(a) M = {M}, j = {j}, theta = {theta}: four affine maps carry the {len(C)} certificates onto those of the predicted lines  [{time.time()-t0:.0f}s]", flush=True)
    assert maps == 24
    # (b), (c)
    want = {(4, 3, 5): ({(12, 0, 0): 505}, {1: 46}),
            (4, 6, 5): ({(8, 0, 0): 43624, (12, 0, 0): 172, (12, 12, 0): 172, (14, 10, 0): 1}, {1: 10, 2: 18, 3: 1, 4: 3}),
            (4, 6, 4): ({(8, 0, 0): 139251, (12, 0, 0): 1732, (12, 12, 0): 1732, (14, 10, 0): 22}, {1: 4, 2: 24, 4: 1, 5: 1, 6: 2}),
            (8, 1, 9): ({(8, 0, 0): 58}, {1: 4}),
            (2, 7, 3): ({(12, 0, 0): 41895, (14, 0, 0): 2800, (14, 6, 0): 3192, (14, 10, 0): 2352, (14, 14, 0): 448}, None)}
    blind = {(4, 3, 5): 108, (4, 6, 5): 38902, (4, 6, 4): 166444, (8, 1, 9): 21, (2, 7, 3): 4623}
    for (M, j, a), (shw, lw) in want.items():
        mp = h // M - 1; R = list(range(M - 1)); g, nb, C = census(M, R, j, a); z = lambda k: pow(g, k % n, q); x = z(M // 2); zj = z(j); npr = n // M
        shapes = Counter(); lists = defaultdict(set); items = [(T, gm) for T, gm in sorted(C.items(), key=lambda kv: sorted(kv[0])) if not (set(R) & T)]
        sample = set(map(lambda kv: kv[0], rng.sample(items, min(300, len(items))))); ok = 0
        assert len(C) - len(items) == blind[(M, j, a)], (M, j, a, len(C) - len(items))
        for T, gm in items:
            S = sorted(T) + R; hv = [(pow(x, i, q) + gm * ((1 if i == 0 else 0) + (zj if i == mp else 0))) % q for i in range(mp + 1)]; P = poly_from_roots(S, g, q); core = []
            for s in S:
                zs = z(s); Qc = [0] * (len(P) - 1); carry = 0
                for d in range(len(P) - 1, 0, -1): carry = (P[d] + carry * zs) % q; Qc[d - 1] = carry
                if sum(hv[i] * (Qc[M - 1 + M * i] if M - 1 + M * i < len(Qc) else 0) for i in range(mp + 1)) % q: core.append(s)
            lists[gm].add(tuple(core)); shapes[(len(core), defect(core, M), defect(core, M // 2) if M > 2 else 0)] += 1
            if T in sample:
                comp = [s for s in range(n) if s not in S]; rho = lambda s: sum(hv[i] * pow(z(M * s), npr - 1 - i, q) for i in range(mp + 1)) % q; base = comp[:h]; good = True
                for s in comp[h:]:
                    v = 0
                    for b in base:
                        num = den = 1
                        for b2 in base:
                            if b2 != b: num = num * (z(s) - z(b2)) % q; den = den * (z(b) - z(b2)) % q
                        v = (v + rho(b) * num * inv(den)) % q
                    good &= v == rho(s)
                ok += good
        ls = dict(Counter(len(v) for v in lists.values()))
        assert ok == len(sample) and dict(shapes) == shw and (lw is None or ls == lw) and (M == 2 or all(k[2] == 0 for k in shapes)), (M, j, a, ok, dict(shapes), ls)
        if lw is None: assert max(ls) == 16 and ls[1] == 3640 and ls[2] == 1858
        print(f"(b,c) M = {M}, j = {j}, rung {a}: {len(items)} sets ({len(C) - len(items)} hole-blind multisets excluded); pull-back agreement on {ok} sampled; cores {dict(sorted(shapes.items()))}; codewords per gamma {dict(sorted(ls.items()))}  [{time.time()-t0:.0f}s]", flush=True)
    print("OK -- the prize is not proved")
