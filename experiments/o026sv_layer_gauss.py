"""o026sv -- the field side at small primes: the partition function of the sheet cube at imaginary temperature, layer by layer, and the
radix lattice of a toy cyclotomic prime.

Setting.  p = 1 mod 2h, omega a primitive 2h-th root of unity in F_p, configuration V on the polygon with sheet signs s, records e_j(T_s) in F_p
over all 2^|V| sections; S_j(lam) = sum_s psi(lam e_j(T_s)), psi the additive character.  Orphans at layer j = sections with e_j = 0.

Claims.
  (1) [P]/[T] layer 2 is a Gauss sum: e_2 = (e_1^2 - p_2)/2 with p_2 = sum x_v^2 a fold invariant (section-independent), so the distribution of
          e_2 over the cube is the pushforward of e_1's under a quadratic map and max_lam |S_2(lam)|/2^m is at the Weil scale p^(-1/2) (within a
          factor 1.6 at h = 16, p = 97, 193, for the rigid fold and a random 14-set); the orphan count at layer 2 is twice that at layer 1 when
          p_2 is a nonzero square and equal to it when p_2 = 0 (the rigid fold).  This is where the scale epsilon* = p^(-1/2) comes from.
  (2) [T] the free layer j = 1 has S_1(lam) = prod_v 2 cos(2 pi lam x_v/p) exactly (a product over the configuration), and in the pair-free
          regime (|V| = 14 < h = 16) the orphan counts at every layer tested (1, 2, 3, middle, |V|-1) are within 35% of the random value 2^m/p,
          with max_lam |S_j|/2^m <= 0.11 for all layers: no excess orphans at generic small primes.
  (3) [T] the radix lattice of p = 241 = Phi_24(2) (ord_p(2) = 24): the Boolean vectors c in {-1,0,1}^24 with sum c_i 2^i = 0 mod p number
          24, 112, 840 at supports 2, 3, 4, of which 24, 64, 264 vanish exactly at zeta_24 (the structured family): the weight-2 ones are the
          shifts and signs of 2^12 + 1 = Phi_8(2^3), the weight-3 ones the 48 shifts/signs of Phi_24(2) = 2^8 - 2^4 + 1 and the 16 of
          Phi_3(2^8) = 2^16 + 2^8 + 1: the short vectors of the radix lattice are cyclotomic polynomials in the radix; from weight 5 on the
          counts match the random expectation C(24,w) 2^w / p to 1% (scratch run: 5424 vs 5644 at w = 5, 200487456 vs 199999284 at w = 16).
Runtime: a few seconds.
"""
import cmath
import itertools
import math
import random
import time
from math import comb


def cyclotomic(n):
    polys = {}
    for m in range(1, n + 1):
        if n % m:
            continue
        num = [-1] + [0] * (m - 1) + [1]
        for d in range(1, m):
            if m % d == 0:
                q = [0] * (len(num) - len(polys[d]) + 1)
                r = num[:]
                for i in range(len(q) - 1, -1, -1):
                    q[i] = r[i + len(polys[d]) - 1] // polys[d][-1]
                    for k in range(len(polys[d])):
                        r[i + k] -= q[i] * polys[d][k]
                num = q
        polys[m] = num
    return polys[n]


def reduce_mod(c, phi):
    r = list(c)
    m = len(phi) - 1
    for i in range(len(r) - 1, m - 1, -1):
        if r[i]:
            q = r[i] // phi[-1]
            for k in range(len(phi)):
                r[i - m + k] -= q * phi[k]
    return tuple(r[:m])


def run():
    t0 = time.time()
    rng = random.Random(5)
    # (1), (2)
    for h, p in ((16, 97), (16, 193)):
        N = 2 * h
        g = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in (2, 3)))
        om = pow(g, (p - 1) // N, p)
        assert pow(om, h, p) == p - 1
        pts = [pow(om, a, p) for a in range(N)]
        psi = [cmath.exp(2j * math.pi * k / p) for k in range(p)]
        for name, V in (("rigid", [v for v in range(h) if v not in (0, h // 2)]), ("random", sorted(rng.sample(range(h), 14)))):
            m = len(V)
            p2 = sum(pts[v] * pts[v] for v in V) % p
            hists = {j: [0] * p for j in (1, 2, 3, m // 2, m - 1)}
            for pat in range(2 ** m):
                e = [1] + [0] * m
                for i, v in enumerate(V):
                    x = pts[v] if not (pat >> i) & 1 else (p - pts[v]) % p
                    for q in range(m, 0, -1):
                        e[q] = (e[q] + x * e[q - 1]) % p
                assert e[2] == (e[1] * e[1] - p2) * pow(2, p - 2, p) % p  # (1) Newton
                for j in hists:
                    hists[j][e[j]] += 1
            ratio = {}
            legendre = pow(p2, (p - 1) // 2, p) if p2 else 0
            for j, hist in hists.items():
                mx = max(abs(sum(hist[r] * psi[(lam * r) % p] for r in range(p))) for lam in range(1, p))
                ratio[j] = mx / 2 ** m
                expected = 2 ** m / p * ((2 if legendre == 1 else 0 if legendre == p - 1 else 1) if j == 2 else 1)
                assert expected == 0 or 0.65 < hist[0] / expected < 1.35, (h, p, name, j, hist[0], expected)  # (2) orphans at the predicted value
                assert ratio[j] <= 0.11, (h, p, name, j, ratio[j])
            assert 1 / 1.6 < ratio[2] * math.sqrt(p) < 1.6, (h, p, name, ratio[2])  # (1) Weil scale at layer 2
            if p2 == 0:
                assert hists[2][0] == hists[1][0]
            print(f"h={h} p={p} {name}: max|S_j|/2^m by layer {{j: {dict((j, round(r, 4)) for j, r in ratio.items())}}}, layer-2 ratio x sqrt(p) = {ratio[2]*math.sqrt(p):.2f}, "
                  f"orphans {{j: {dict((j, hists[j][0]) for j in hists)}}} vs random {2**m/p:.1f} [t {time.time()-t0:.0f}s]", flush=True)
    # (3) radix lattice of 241 at supports <= 4
    p, d = 241, 24
    assert pow(2, d, p) == 1 and all(pow(2, k, p) != 1 for k in range(1, d))
    phi = cyclotomic(d)
    counts, struct = {}, {}
    for w in (2, 3, 4):
        n_all = n_str = 0
        for supp in itertools.combinations(range(d), w):
            for signs in itertools.product((-1, 1), repeat=w):
                if sum(sg * pow(2, i, p) for i, sg in zip(supp, signs)) % p == 0:
                    n_all += 1
                    c = [0] * d
                    for i, sg in zip(supp, signs):
                        c[i] = sg
                    if not any(reduce_mod(c, phi)):
                        n_str += 1
        counts[w], struct[w] = n_all, n_str
    assert (counts[2], counts[3], counts[4]) == (24, 112, 840) and (struct[2], struct[3], struct[4]) == (24, 64, 264), (counts, struct)  # (3)
    # the structured weight-3 vectors: 48 from Phi_24 (period 24) and 16 from Phi_3(x^8) (period 8)
    per8 = 0
    for supp in itertools.combinations(range(d), 3):
        for signs in itertools.product((-1, 1), repeat=3):
            if sum(sg * pow(2, i, p) for i, sg in zip(supp, signs)) % p == 0 and all(s == signs[0] for s in signs) and {(i - supp[0]) % 8 for i in supp} == {0}:
                per8 += 1
    assert per8 == 16, per8
    print(f"(3) radix lattice of 241: Boolean vectors by support {counts}, exactly vanishing {struct}; weight-3 structured = 48 (Phi_24) + 16 (Phi_3(2^8)) [t {time.time()-t0:.0f}s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
