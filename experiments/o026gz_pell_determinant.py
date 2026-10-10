"""o026gz -- the certificate as a determinant of Pell vectors: real alphabet at the hole +2, imaginary alphabet at the hole -2 (framework section 60).

Pell coordinates as power series in the turn.  With P(Y) = prod(Y - eta_i), e_m the elementary symmetric functions of the real coordinates,
F_j = e_1 e_{j-1} - e_j and K_m = e_3 e_m - e_2 e_{m+1}, the Y-coefficient of P(Y)(Y + e_1) and of P(Y)((e_2 + N - 1)Y + e_3 + (N-1)e_1) modulo Y^2 = 2 are
    Q_1 = sum_{j odd} 2^{(N-j)/2} F_j,        Q~2 = sum_{m even} 2^{(N-1-m)/2} (K_m + (N-1) F_{m+1}) = Q_2 + (N-1) Q_1.
The quarter turn tau (x -> ix) sends eta_i to i xi_i (xi_i = x_i - 1/x_i), hence e_m to i^m e_m(xi), and the series acquire the sign (-1)^{(j-1)/2},
(-1)^{m/2}: the same series at the hole Y^2 = -2, in the imaginary alphabet, with the shear reversed:
    tau Q_1 = i Q_1^-(xi),  tau Q~2 = -i (Q_2^-(xi) - (N-1) Q_1^-(xi)),   Q^- := the series with 2 replaced by -2.
So  G_N = i * (-1)^{(N-1)/2} * [ Q~2(eta) Q_1^-(xi) - Q~2^-(xi) Q_1(eta) ] = i (-1)^{(N-1)/2} ( det [[Q_2, Q_1], [Q_2^-, Q_1^-]] + 2(N-1) Q_1 Q_1^- ):
the overall sign is the handedness N mod 4 of section 56 (the sign (-1)^{(N-j)/2} of the (-2)-series against (-1)^{(j-1)/2} of i^j).
Claims.
  (1) [P]/[T] the determinant formula is exact: all 1792 five-point and all 1024 seven-point configurations at level 32, and 20 random five-,
          seven- and nine-point configurations at level 64.
  (2) [T] five points.  Write u = F_5 = e_1 e_4 - e_5 (pair form), v = F_3 = e_1 e_2 - e_3, w = K_4 = e_3 e_4 - e_2 e_5 (four-set form); then
          Q_1 = u + 2v, Q~2 = w + 4u + 4v, and G_5 / i = det(w, u) + 12 det(v, u) - 2 (w_eta v_xi + w_xi v_eta) + 8 u_eta u_xi - 16 v_eta v_xi, where
          det(a, b) = a_eta b_xi - a_xi b_eta.  On all 1792 level-32 configurations:
            v(G_5) = min( v(det(w, u)),  2n + v(w) + v(v) )   (the other three terms never matter; 768 cases determinant, 1024 cases cross term);
            v(v) = v(u) - 4;   v(u_xi - u_eta) = v(u) + n - 2;   v(w_xi - w_eta) = v(w) + n - 2   (xi_i = eta_i - 2/eta_i + ..., so the imaginary
            alphabet differs from the real one by one turn minus a chord, and det(w, u) is a Wronskian along the quarter turn).
  (3) [T] correction to o026gy claim 2 / section 59: eta_i + eta_j vanishes only for antipodal points, which are inadmissible; on the admissible
          family v(eta_i + eta_j) = E_ij + 2 everywhere, and the pair-sum product is a candidate leading term on the whole family (its match to the
          certificate is still only six digits).  Checked: no admissible level-32 five-point configuration has a vanishing pair sum.
Runtime: about 1 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def esym(C, vs):
    e = [C.mono(0)] + [[0] * C.n for _ in vs]
    for v in vs:
        for r in range(len(vs), 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return e


def pell_series(C, coords, N, two):
    """(Q_1, Q_2) of the alphabet `coords` with 2 replaced by `two` (2 or -2)."""
    e = esym(C, coords)
    F = lambda j: C.sub(C.mul(e[1], e[j - 1]), e[j])
    K = lambda m: C.sub(C.mul(e[3], e[m]), C.mul(e[2], e[m + 1]))
    Q1, Q2 = [0] * C.n, [0] * C.n
    for j in range(1, N + 1, 2):
        Q1 = C.add(Q1, C.scal(two ** ((N - j) // 2), F(j)))
    for m in range(0, N, 2):
        Q2 = C.add(Q2, C.scal(two ** ((N - 1 - m) // 2), K(m)))
    return Q1, Q2


def det_formula(C, ks):
    n, N = C.n, len(ks)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    Q1, Q2 = pell_series(C, eta, N, 2)
    Q1m, Q2m = pell_series(C, xi, N, -2)
    Q2t = C.add(Q2, C.scal(N - 1, Q1))
    Q2tm = C.sub(Q2m, C.scal(N - 1, Q1m))
    return C.scal((-1) ** ((N - 1) // 2), C.mul(C.mono(n // 2), C.sub(C.mul(Q2t, Q1m), C.mul(Q2tm, Q1))))


def five_point(C, ks):
    n = C.n
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    out = {}
    for name, co in (("eta", eta), ("xi", xi)):
        e = esym(C, co)
        out[name] = (C.sub(C.mul(e[1], e[4]), e[5]), C.sub(C.mul(e[1], e[2]), e[3]), C.sub(C.mul(e[3], e[4]), C.mul(e[2], e[5])))
    (uE, vE, wE), (uX, vX, wX) = out["eta"], out["xi"]
    det = lambda aE, aX, bE, bX: C.sub(C.mul(aE, bX), C.mul(aX, bE))
    G_over_i = C.add(C.add(det(wE, wX, uE, uX), C.scal(12, det(vE, vX, uE, uX))), C.scal(-2, C.add(C.mul(wE, vX), C.mul(wX, vE))))
    G_over_i = C.add(G_over_i, C.add(C.scal(8, C.mul(uE, uX)), C.scal(-16, C.mul(vE, vX))))
    G = C.G(list(ks))
    assert C.mul(C.mono(n // 2), G_over_i) == G, ("claim 2 formula", ks)
    vdet, vcross = C.val(det(wE, wX, uE, uX)), 2 * n + C.val(wE) + C.val(vE)
    assert C.val(C.scal(-2, C.add(C.mul(wE, vX), C.mul(wX, vE)))) == vcross, ks
    assert C.val(G) == min(vdet, vcross), ("claim 2 min law", ks, C.val(G), vdet, vcross)
    assert C.val(vE) == C.val(uE) - 4 and C.val(C.sub(uX, uE)) == C.val(uE) + n - 2 and C.val(C.sub(wX, wE)) == C.val(wE) + n - 2, ks
    assert all(C.val(C.add(a, b)) is not None for a, b in itertools.combinations(eta, 2)), ("claim 3", ks)
    return "det" if vdet < vcross else "cross"


if __name__ == "__main__":
    import time
    from collections import Counter

    t0 = time.time()
    C32 = Cyc(32)
    adm = lambda N: [ks for ks in itertools.combinations(range(1, 64, 4), N) if len({k % 32 for k in ks}) == N]
    for N in (5, 7):
        for ks in adm(N):
            assert det_formula(C32, ks) == C32.G(list(ks)), ("claim 1", ks)
    C64 = Cyc(64)
    rng = random.Random(60)
    for N in (5, 7, 9):
        done = 0
        while done < 7:
            ks = sorted(rng.sample(range(1, 128, 4), N))
            if len({k % 64 for k in ks}) < N:
                continue
            done += 1
            assert det_formula(C64, ks) == C64.G(list(ks)), ("claim 1", ks)
    print("(1) G_N = i (-1)^((N-1)/2) [Q~2(eta) Q_1^-(xi) - Q~2^-(xi) Q_1(eta)] exactly: all 1792 five- and 1024 seven-point configurations at level 32, 21 at level 64 (N = 5, 7, 9)")
    regimes = Counter(five_point(C32, ks) for ks in adm(5))
    assert regimes == {"det": 768, "cross": 1024}, regimes
    print(f"(2)-(3) five points, level 32: v(G_5) = min(v(det(w,u)), 2n + v(w) + v(v)) on all 1792 ({dict(regimes)}); v(v) = v(u) - 4; xi-shift = one turn minus 2; no vanishing pair sums")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
