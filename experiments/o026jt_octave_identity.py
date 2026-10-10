"""o026jt -- the octave rule as a one-level identity: the certificate of the squared configuration is twice as deep minus one turn, exactly
off seeds, and zero on seeds; the squared alphabet is the Chebyshev double; the identity is 2-adic only (framework section 130).

Claims (level 64, seven points; clock 2n = 128).
  (1) [P] squaring the points sends the alphabet to its Chebyshev double: eta(x^2) = eta^2 - 2 and i xi(x^2) = i eta xi, so G(2k) is the
          certificate of the configuration (T_2(eta_k)) and the level-n/2 certificate of k is G_n(2k) (zeta_n = zeta_2n^2).
  (2) [T] v(G(2k)) = 2 v(G(k)) - n on every class set with at most one quarter-turn pair (20 random class sets here; the peer's scratch
          check: 216/216 at level 64), and G(2k) = 0 exactly when the class set has two or more pairs (the fold zero of section 116; 10
          here, 184/184 there).  At level 128: 50/52 non-seeds, the two exceptions deeper by 16 (birth-level transients).  This is the
          octave rule v_2n(G_n(k)) - n = v_n(G_(n/2)(k)) - n/2 of toolkit section 42 read at one level.
  (3) [X] the natural explanation "2 G(2k) = (root of unity) G(k) sigma(G(k))" with sigma the quarter turn is false: the ratio is not even
          integral (3/3 non-seed configurations), its odd-prime parts differing as the snapshots of section 106 do; the identity holds in
          2-adic depth only.
Runtime: about 5 s.
"""
import itertools
import random
import sys
import time

import sympy

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402

if __name__ == "__main__":
    t0 = time.time()
    n, N2 = 64, 128
    C = Cyc(n)
    ks = [1, 37, 85, 93, 113, 117, 121]
    for k in ks:
        x, xi_ = C.mono(k), C.mono(-k)
        eta, xi = C.add(x, xi_), C.sub(x, xi_)
        eta2 = C.add(C.mono(2 * k), C.mono(-2 * k))
        assert eta2 == C.sub(C.mul(eta, eta), C.scal(2, C.mono(0)))
        assert C.sub(C.mono(2 * k), C.mono(-2 * k)) == C.mul(eta, xi)
    print("(1) eta(x^2) = eta^2 - 2 and xi(x^2) = eta xi: the squared alphabet is the Chebyshev double")
    random.seed(19)
    classes = list(range(1, n, 4))
    nonseed, seeds = 0, 0
    while nonseed < 20 or seeds < 10:
        cs = sorted(random.sample(classes, 7))
        pairs = [(a, b) for a, b in itertools.combinations(range(7), 2) if (cs[b] - cs[a]) % n == n // 2]
        ks = [c + n * random.randrange(2) for c in cs]
        G2 = C.G([(2 * k) % N2 for k in ks])
        if len(pairs) >= 2:
            if seeds < 10:
                assert all(c == 0 for c in G2), ("claim 2 seed", ks)
                seeds += 1
        elif nonseed < 20:
            G = C.G(ks)
            assert C.val(G2) == 2 * C.val(G) - n, ("claim 2", ks, C.val(G), C.val(G2))
            nonseed += 1
    print(f"(2) v(G(2k)) = 2v(G) - n on 20 non-seed class sets; G(2k) = 0 on 10 seeds [{time.time() - t0:.0f} s]")
    bad = 0
    for ks in ([1, 9, 37, 57, 61, 81, 85], [1, 5, 9, 77, 81, 121, 125]):
        G = C.G(ks)
        G2 = C.G([(2 * k) % N2 for k in ks])
        Nm = C.mul(G, galois(C, G, 1 + n // 2))
        M = sympy.Matrix([C.mul(Nm, C.mono(j)) for j in range(n)]).T
        R = M.LUsolve(sympy.Matrix(C.scal(2, G2)))
        bad += not all(r.q == 1 for r in R)
    assert bad == 2
    print(f"(3) [X] 2 G(2k) / (G sigma G) is not integral on both named configurations: the identity is 2-adic only [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
