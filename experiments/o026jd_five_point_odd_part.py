"""o026jd -- the five-point odd-part lemma, proved: lifting one point of a committee changes the certificate at depth v(G_5) + n minus the
point's deepest chord of odd multiplicity (framework section 114).

Setting: committee S of five chiral points at level n, eta_b = x_b + 1/x_b, V = Vand(eta_S) = prod_{b<c} (eta_b - eta_c), G_5 the five-point
certificate, lift of a: x_a -> -x_a (k_a -> k_a + n), eta_a -> -eta_a.  delta_b = eta_a - eta_b for b != a, of depth d_b = E(a,b) + 2.
The lemma: v(G_5 - G_5^(a)) = v(G_5) + n - e*(a), e*(a) the largest pair energy of a with odd multiplicity (lower bound when all even).
Proof steps, each checked here.
  (1) [P] G_5 = V * U with U integral and v(U) = n: a chord 1 - zeta^d is pi^(2^v2(d)) times a unit in the 2-power cyclotomic field, so V is
          pi^(E+20) times a unit and divisibility is the depth inequality v(G_5) = n + 20 + E >= E + 20.  Checked by solving V U = G_5
          (rational linear algebra) on 6 committees at level 32: U integral, v(U) = n.
  (2) [P] the lift is the identity modulo 2 on integral elements (x_a -> -x_a = x_a + 2 x_a), so v(U - U^(a)) >= v(U) + n = 2n.  Checked:
          v(G V^(a) - G^(a) V) - 2 v(V) >= 2n on 550 point-committee pairs (minimum exactly 2n at levels 64 and 128).
  (3) [P] the lifted chord product: prod_b (eta_a - eta_b) - prod_b (-eta_a - eta_b) = sum_{k=0..3} (2 eta_a)^(4-k) (-1)^(k+1) e_k(delta), since
          -eta_a - eta_b = -(2 eta_a - delta_b); v(eta_a) = 2 for a chiral point; the k = 3 term 2 eta_a e_3(delta) has depth n + 2 + v(e_3) and
          strictly dominates (400/400 point-committee pairs at level 64).
  (4) [P]/[T] v(e_3(delta)) = sum d_b - d_max when the deepest chord is unique; with the deepest depth d of multiplicity mu the mu triples
          omitting one of them have equal depth and leading digit 1 in F_2, so they cancel iff mu is even: e* is the deepest chord of odd
          multiplicity [P]; that the even top group cancels below the next odd group is [T] (320 exact, 80 all-even cases >= at level 64).
  (5) hence v(V - V^(a)) = v(V) + n - e*(a).  In G - G^(a) = (V - V^(a)) U + V^(a) (U - U^(a)) the first term has depth v(G_5) + n - e*(a)
          and the second at least v(G_5) + n by (2); with an odd multiplicity the first is strictly shallower and the lemma holds with
          equality (400 + 150 cases, levels 64 and 128); with every multiplicity even both terms sit at depth >= v(G_5) + n and only the
          bound v(G_5 - G_5^(a)) >= v(G_5) + n survives (e.g. (41, 57, 61, 65, 101), point 65: Vandermonde excess 4, certificate excess 24).
Runtime: about 10 s.
"""
import sys
import time
from collections import Counter

import sympy

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402
from o026ij_gram_skeleton import alphabets, vand  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def esym(C, vs, m):
    e = [C.mono(0)] + [[0] * C.n for _ in range(m)]
    for v in vs:
        for r in range(m, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return e


def lifted(ks, a, n):
    kk = list(ks)
    kk[a] = (kk[a] + n) % (2 * n)
    return kk


def e_star(d):
    odd = [x for x, c in Counter(d).items() if c % 2]
    return max(odd) if odd else None


if __name__ == "__main__":
    t0 = time.time()
    C32 = Cyc(32)
    for ks in random_configs(32, 5, 6, 61):
        ks = list(ks)
        G = C32.G(ks)
        eta, _ = alphabets(C32, ks)
        V = vand(C32, eta)
        M = sympy.Matrix([C32.mul(V, C32.mono(j)) for j in range(32)]).T
        U = M.LUsolve(sympy.Matrix(G))
        assert all(u.q == 1 for u in U) and C32.val([int(u) for u in U]) == 32, ("claim 1", ks)
    print(f"(1) G_5 = V U with U integral and v(U) = n on 6 committees at level 32 [{time.time() - t0:.0f} s]")
    stats = Counter()
    for n, cnt in ((64, 80), (128, 30)):
        C = Cyc(n)
        for ks in random_configs(n, 5, cnt, 51):
            ks = list(ks)
            G = C.G(ks)
            eta, _ = alphabets(C, ks)
            V = vand(C, eta)
            vV = C.val(V)
            for a in range(5):
                kk = lifted(ks, a, n)
                Ga = C.G(kk)
                etaa, _ = alphabets(C, kk)
                Va = vand(C, etaa)
                num = C.val(C.sub(C.mul(G, Va), C.mul(Ga, V)))
                assert num - 2 * vV >= 2 * n, ("claim 2", n, ks, a)
                stats[(n, num - 2 * vV == 2 * n)] += 1
                d = sorted(C.val(C.sub(eta[a], eta[b])) for b in range(5) if b != a)
                e = e_star([x - 2 for x in d])
                dV = C.val(C.sub(V, Va)) - vV - n
                assert (e is not None and dV == -e) or (e is None and dV >= 0), ("claim 5 Vandermonde", n, ks, a, dV, e)
                dG = C.val(C.sub(G, Ga)) - C.val(G) - n
                if e is not None:
                    assert dG == dV == -e, ("claim 5 lemma", n, ks, a, dG, dV)
                else:
                    assert dG >= 0 and dV >= 0, ("claim 5 tie", n, ks, a, dG, dV)       # both terms at depth >= v(G_5) + n
    assert stats[(64, True)] > 0 and stats[(128, True)] > 0
    print(f"(2),(5) v(U - U^(a)) >= 2n on 550 pairs (equality occurs); v(G_5 - G_5^(a)) = v(V - V^(a)) = v + n - e*(a) [{time.time() - t0:.0f} s]")
    C = Cyc(64)
    res, dom = Counter(), 0
    for ks in random_configs(64, 5, 80, 71):
        ks = list(ks)
        eta, _ = alphabets(C, ks)
        for a in range(5):
            assert C.val(eta[a]) == 2
            delta = [C.sub(eta[a], eta[b]) for b in range(5) if b != a]
            d = sorted(C.val(x) for x in delta)
            e = esym(C, delta, 4)
            two_eta = C.scal(2, eta[a])
            terms = []
            for k in range(4):
                t = e[k]
                for _ in range(4 - k):
                    t = C.mul(t, two_eta)
                terms.append(C.val(t))
            dom += terms[3] < min(terms[:3])
            odd = [x for x, c in Counter(d).items() if c % 2]
            v3 = C.val(e[3])
            if odd:
                assert v3 == sum(d) - max(odd), ("claim 4", ks, a)
                res["exact"] += 1
            else:
                assert v3 >= sum(d) - max(d) + 1
                res["even"] += 1
    assert dom == 400 and res == {"exact": 320, "even": 80}, (dom, res)
    print(f"(3),(4) v(eta_a) = 2, the k = 3 term dominates (400/400), v(e_3(delta)) = sum d - d(odd multiplicity) (320 exact, 80 even) "
          f"[{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
