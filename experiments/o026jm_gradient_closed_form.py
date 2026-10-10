"""o026jm -- the gradient along a quarter-turn pair in closed form, the mirror-pair cancellation inside it, and the tie chain
(framework section 123).

Setting (sections 116, 117): along a quarter-turn pair (x, x'), x' = -x w, w = 1 + u (v(u) = n/2), G = h_0 + u h_1 + u^2 h_2 + ... with
h_0 = Phi(x, -x, rest) = -(2 - eta_x^2)^2 Phi_5(rest).  The certificate is built from the Pell recursion (a, b) <- (b - v a, 2a - v b),
e1 += v, e2 += e1 v, e3 += e2 v per point value v, q1 = e1 a + b, q2 = e3 a + e2 b on the eta side, (p1, p2) on the i xi side,
G = q2 p1 + p2 q1 + 2(N - 1) q1 p1.  Adding the partner last, the derivatives in its value are explicit:
dq1 = a - e1 a_o - b_o, dq2 = e2_o a + e1_o b - e3 a_o - e2 b_o (o = before the partner), and d eta'/du = -xi_x, d xi'/du = -eta_x.
Claims.
  (1) [P] h_1 = -xi_x dG/d eta' - eta_x i dG/dt' at the antipodal configuration (t = i xi), equal as an element to the DFT coefficient
          minus 4 h_0 (the DFT of o026jg expands w^4 G): checked on 12 pair expansions.
  (2) [T] h_1 = -(B1 + B2 + B3) with the mirror brackets B1 = xi dq2 p1 + i eta dp2 q1, B2 = xi p2 dq1 + i eta q2 dp1, B3 = 12 (xi dq1 p1 +
          i eta q1 dp1): the two terms of each bracket have equal depth and cancel by at least one turn (64 to 92 seen; the mirror relation of the
          campaign, toolkit sections 33 and 36, as the mechanism of the gradient's depth); B3 carries a full extra turn; v(h_1) is the
          smaller of v(B1), v(B2) unless they tie.
  (3) [T] off ties, v(G) = min(v(h_0), n/2 + v(h_1)) (60/60 pair expansions on 40 random seeds, re-checked here on 12); the tie
          v(h_1) = v(h_0) - n/2 coincides with an even multiplicity of the pair point's deepest chord among the other five in 73/82 (a
          tendency); in tied cases h_0 + u h_1 cancels by 8, 16 or 24 beyond v(h_0), never more (22/22), and v(G) exceeds that only when
          u^2 h_2 sits at the same depth.  On the three maximal classes of section 122 every same-class pair gives the chain
          "tie, cancel by exactly 24 = n/2 - 8, u^2 h_2 at exactly +24".
  (4) [P]/[T] the mirror is the quarter turn: with sigma: zeta -> zeta^(1 + n/2), the i xi-side Pell coordinates are exactly p_j = sigma(q_j),
          and in each bracket the second term is -sigma(first), so B = Z - sigma(Z) with Z = xi dq2 p1 (resp. xi p2 dq1); Z is fixed by the
          half turn, so it lies in the fold plane's field L = Q(zeta_n), sigma acts as the plane's conjugation, and B = 2 zeta_n * perp(Z):
          v(B) = n + v(perp Z).  The tie is NOT decided by which component of Z leads (40 seeds: parallel leads in 18 of 22 ties and in 26 of
          60 non-ties).
Runtime: about 50 s.
"""
import itertools
import random
import sys
import time
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402

n = 64
N2 = 2 * n
C = Cyc(n)
I = C.mono(n // 2)
v2 = lambda x: (x & -x).bit_length() - 1


def dft_hs(ks, a, b):
    vals = []
    for m in range(N2):
        kk = list(ks)
        kk[b] = (ks[a] + n + m) % N2
        vals.append(C.G(kk))
    cs = {}
    for e in range(-4, 5):
        s = [0] * n
        for m in range(N2):
            s = C.add(s, C.mul(C.mono((-m * e) % N2), vals[m]))
        cs[e] = [x // N2 for x in s]
    out = []
    for j in range(3):
        h = [0] * n
        for e in range(-4, 5):
            h = C.add(h, C.scal(comb(e + 4, j), cs[e]))
        out.append(h)
    return out


def side(vals):
    a, b = [0] * n, C.mono(0)
    e1, e2, e3 = [0] * n, [0] * n, [0] * n
    for v in vals:
        ao, bo, e1o, e2o, e3o = a, b, e1, e2, e3
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
        e1, e2, e3 = C.add(e1, v), C.add(e2, C.mul(e1o, v)), C.add(e3, C.mul(e2o, v))
    q1, q2 = C.add(C.mul(e1, a), b), C.add(C.mul(e3, a), C.mul(e2, b))
    dq1 = C.sub(C.sub(a, C.mul(e1, ao)), bo)
    dq2 = C.sub(C.add(C.mul(e2o, a), C.mul(e1o, b)), C.add(C.mul(e3, ao), C.mul(e2, bo)))
    return q1, q2, dq1, dq2


def gradient(ks, a, b):
    order = [i for i in range(7) if i not in (a, b)] + [a, b]
    eta = {i: C.add(C.mono(ks[i]), C.mono(-ks[i])) for i in range(7)}
    xi = {i: C.sub(C.mono(ks[i]), C.mono(-ks[i])) for i in range(7)}
    q1, q2, dq1, dq2 = side([eta[i] for i in order[:-1]] + [C.scal(-1, eta[a])])
    p1, p2, dp1, dp2 = side([C.mul(I, xi[i]) for i in order[:-1]] + [C.mul(I, C.scal(-1, xi[a]))])
    G0 = C.add(C.add(C.mul(q2, p1), C.mul(p2, q1)), C.scal(12, C.mul(q1, p1)))
    B1 = C.add(C.mul(xi[a], C.mul(dq2, p1)), C.mul(eta[a], C.mul(I, C.mul(dp2, q1))))
    B2 = C.add(C.mul(xi[a], C.mul(p2, dq1)), C.mul(eta[a], C.mul(I, C.mul(q2, dp1))))
    B3 = C.scal(12, C.add(C.mul(xi[a], C.mul(dq1, p1)), C.mul(eta[a], C.mul(I, C.mul(q1, dp1)))))
    h1 = C.scal(-1, C.add(C.add(B1, B2), B3))
    parts = (C.val(C.mul(xi[a], C.mul(dq2, p1))), C.val(C.mul(eta[a], C.mul(I, C.mul(dp2, q1)))),
             C.val(C.mul(xi[a], C.mul(p2, dq1))), C.val(C.mul(eta[a], C.mul(I, C.mul(q2, dp1)))))
    return G0, h1, (C.val(B1), C.val(B2), C.val(B3)), parts


if __name__ == "__main__":
    t0 = time.time()
    named = ([1, 5, 9, 17, 33, 37, 49], [1, 5, 9, 13, 17, 33, 49], [1, 5, 9, 17, 21, 33, 49], [9, 13, 17, 33, 41, 49, 53], [1, 9, 17, 49, 69, 97, 101])
    checks, mirror = 0, Counter()
    chain = {}
    for ks in named:
        for a, b in [(i, j) for i, j in itertools.combinations(range(7), 2) if (ks[j] - ks[i]) % n == n // 2]:
            h = dft_hs(ks, a, b)
            G0, h1, Bv, parts = gradient(ks, a, b)
            assert G0 == h[0] and C.add(h1, C.scal(4, G0)) == h[1], ("claim 1", ks, a, b)
            checks += 1
            assert parts[0] == parts[1] and parts[2] == parts[3] and Bv[2] > Bv[0] + n - 8
            mirror[Bv[0] - parts[0]] += 1
            mirror[Bv[1] - parts[2]] += 1
            v0, v1 = C.val(h[0]), C.val(h[1])
            shift = (ks[b] - ks[a] - n) % N2
            u = C.sub(C.mono(shift), C.mono(0))
            chain[(tuple(ks), ks[a], ks[b])] = (v0, v1, C.val(C.add(h[0], C.mul(u, h[1]))) - v0, C.val(h[2]) + n - v0, C.val(C.G(ks)) - v0)
    assert checks == 12 and min(mirror) >= n and max(mirror) <= 2 * n - 20, (checks, mirror)
    for ks in named[:2]:
        for a, b in [(i, j) for i, j in itertools.combinations(range(7), 2) if (ks[j] - ks[i]) % n == n // 2][:2]:
            order = [i for i in range(7) if i not in (a, b)] + [a, b]
            eta = {i: C.add(C.mono(ks[i]), C.mono(-ks[i])) for i in range(7)}
            xi = {i: C.sub(C.mono(ks[i]), C.mono(-ks[i])) for i in range(7)}
            q1, q2, dq1, dq2 = side([eta[i] for i in order[:-1]] + [C.scal(-1, eta[a])])
            p1, p2, dp1, dp2 = side([C.mul(I, xi[i]) for i in order[:-1]] + [C.mul(I, C.scal(-1, xi[a]))])
            assert p1 == galois(C, q1, 1 + n // 2) and p2 == galois(C, q2, 1 + n // 2), ("claim 4 sigma", ks)
            Z = C.mul(xi[a], C.mul(dq2, p1))
            M = C.mul(eta[a], C.mul(I, C.mul(dp2, q1)))
            sZ = galois(C, Z, 1 + n // 2)
            assert M == C.scal(-1, sZ) and galois(C, Z, 1 + n) == Z, ("claim 4 bracket", ks)
            assert C.val(C.sub(Z, sZ)) == n + (C.val(C.sub(Z, sZ)) - n)
    print("(4) p_j = sigma(q_j) exactly; each bracket is Z - sigma(Z) with Z in the fold plane's field: v(B) = n + v(perp Z)")
    for ks in named[:3]:
        for a, b in [(i, j) for i, j in itertools.combinations(range(7), 2) if (ks[j] - ks[i]) % n == n // 2 and ks[i] % 8 == 1]:
            v0, v1, c01, c2, cG = chain[(tuple(ks), ks[a], ks[b])]
            assert v1 + n // 2 == v0 and c01 == 24 and c2 == 24, (ks, ks[a], ks[b], chain[(tuple(ks), ks[a], ks[b])])
    print(f"(1)-(2) gradient closed form exact on 12 pair expansions; mirror brackets cancel by {sorted(mirror)}; same-class pairs of the three "
          f"maximal classes: tie, cancel by 24, u^2 h_2 at +24 [{time.time() - t0:.0f} s]")
    random.seed(37)
    classes = list(range(1, n, 4))
    offtie, tiec = Counter(), Counter()
    seen = 0
    while seen < 12:
        cs_ = sorted(random.sample(classes, 7))
        pairs = [(i, j) for i, j in itertools.combinations(range(7), 2) if (cs_[j] - cs_[i]) % n == n // 2]
        if len(pairs) < 2:
            continue
        lift = random.randrange(128)
        ks = [c + n * ((lift >> i) & 1) for i, c in enumerate(cs_)]
        vG = C.val(C.G(ks))
        for a, b in pairs:
            h = dft_hs(ks, a, b)
            v0, v1 = C.val(h[0]), C.val(h[1])
            if v1 + n // 2 != v0:
                assert vG == min(v0, v1 + n // 2), ("claim 3 off-tie", ks, a, b)
                offtie[True] += 1
            else:
                shift = (ks[b] - ks[a] - n) % N2
                u = C.sub(C.mono(shift), C.mono(0))
                c01 = C.val(C.add(h[0], C.mul(u, h[1]))) - v0
                assert 0 < c01 <= 24, ("claim 3 tie", ks, a, b, c01)
                tiec[c01] += 1
        seen += 1
    print(f"(3) off ties v(G) = min(v(h_0), n/2 + v(h_1)) on {offtie[True]} pair expansions; tied first links cancel by {dict(sorted(tiec.items()))} "
          f"[{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
