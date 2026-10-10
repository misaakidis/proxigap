"""o026he -- the quadratic defect of the Pell norm product: proof of the dichotomy from "the plane's -1 is one digit from 1" (framework section 65).

Setting (o026gw, o026hd): K = Q_2(zeta_{n/2}), e = n/4, uniformiser pi = zeta_{n/2} - 1, d = zeta_{n/2} = 1 + pi, residue field F_2.  Fold plane
L = K(zeta_n), norm N(X + zeta_n Y) = X^2 - d Y^2.  Z = q~2 sigma(q_1)/zeta_n has even channel D = det and odd channel T/d (T the certificate up to a unit),
M~ = N(Z) = D^2 - T^2/d.  In the tie case (v(dD^2) = v(N(q_1)N(q~2))) put t = T/(dD) in K and m = v_K(t), so the excess over the tie is 4m.
Claims.
  (1) [P] (lemma) for t in K with 1 <= m = v_K(t) < e - 1, the unit 1 - d t^2 has quadratic defect exactly pi^(2m+1): write t = pi^m t_0; killing the
          even digit by (1 + pi^m)^2 leaves pi^(2m)(1 - t_0^2 d) + 2 pi^m + ..., and v(1 - t_0^2 d) = 1 because v(1 - t_0^2) >= 2 and v(d - 1) = 1, while
          v(2 pi^m) = e + m > 2m + 1.  An odd digit below 2e is the defect (O'Meara 63:2).  Checked on random t at levels 32, 64 (every case with m >= 1,
          m < e - 1 gives delta = 2m + 1; m = 0 is excluded because 1 - t^2 is then not a unit, which is why a tie always has excess >= 4).
  (2) [P]/[T] hence in the tie case: 1 <= m < e - 1 (excess 4 <= exc <= n - 12) => M~ is a non-square with K(sqrt M~)/K ramified of defect delta = 2m + 1,
          i.e. excess = 2(delta - 1) (the formula of o026hd / section 64, reproduced independently); m >= e + 1 (excess >= n + 4) => M~ a square (Hensel;
          correction: at m = e the unit is 1 + 4w with w a unit, Artin-Schreier, unramified and not a square; m = e is excluded by the parity law of o026hf);
          m = e - 1 (excess n - 4) is the boundary, where the two competing units cancel and the data say square.  Checked on all 1792 five-point and
          1024 seven-point configurations at level 32 and 100 + 100 at level 64: ramified <=> excess <= n - 12, square <=> excess >= n - 4, the
          unramified class never occurs, and excess = 2(delta - 1) in every ramified case.
  (3) [T] the square-class map K^x -> K^x/K^x2 = (valuation parity, odd digit positions, unramified flag) computed by the Hensel chain is multiplicative
          (random pairs), the class of -d is the first odd generator (1 + pi), and delta(M~) is the first odd position where the class vectors of
          N(q~2) and of -d N(q_1) = N(zeta_n q_1) differ: the excess over the tie is twice the collision depth of the two Pell norms in the tree of
          square classes, minus 2.  Both Pell norms have odd K-valuation in every checked case.
Runtime: about 30 s.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gw_square_class import power, to_K  # noqa: E402


def cls(CK, X):
    """(valuation parity, odd digit positions, unramified flag, defect delta) of X in K^x/K^x2; delta None for a square."""
    e = CK.n
    pi = CK.sub(CK.mono(1), CK.mono(0))
    k0 = CK.val(X)
    par = k0 % 2
    if par:
        X = CK.mul(X, pi)
        k0 += 1
    pik0 = power(CK, pi, k0)
    Xs, P = CK.mul(X, pik0), CK.mul(pik0, pik0)
    odd, unr, delta = [], 0, None
    while True:
        k = CK.val(CK.sub(Xs, P))
        if k is None:
            break
        k -= 2 * k0
        if k > 2 * e:
            break
        if k == 2 * e:
            unr, delta = 1, (2 * e if delta is None else delta)
            Xs = CK.scal(5, Xs)
            continue
        if k % 2:
            odd.append(k)
            delta = k if delta is None else delta
            Xs = CK.mul(Xs, CK.add(CK.mono(0), power(CK, pi, k)))
            continue
        s = CK.add(CK.mono(0), power(CK, pi, k // 2))
        Xs = CK.mul(Xs, CK.mul(s, s))
    return par, tuple(odd), unr, delta


def xor(a, b):
    return (a[0] ^ b[0], tuple(sorted(set(a[1]) ^ set(b[1]))), a[2] ^ b[2])


def claim_1(n, rng):
    C, CK = Cyc(n), Cyc(n // 4)
    e = CK.n
    d = to_K(C, C.mono(4))
    checked = 0
    while checked < 40:
        m = rng.randint(1, e - 2)
        t0 = [rng.randint(-5, 5) for _ in range(e)]
        if CK.val(t0) != 0:
            continue
        pi = CK.sub(CK.mono(1), CK.mono(0))
        t = CK.mul(t0, power(CK, pi, m))
        a = CK.sub(CK.mono(0), CK.mul(d, CK.mul(t, t)))
        assert cls(CK, a)[3] == 2 * m + 1, (n, m)
        checked += 1
    assert cls(CK, to_K(C, C.scal(-1, C.mono(4))))[:3] == (0, (1,), 0)
    for _ in range(20):
        a = [rng.randint(-9, 9) for _ in range(e)]
        b = [rng.randint(-9, 9) for _ in range(e)]
        if CK.val(a) is None or CK.val(b) is None:
            continue
        assert xor(cls(CK, a), cls(CK, b)) == cls(CK, CK.mul(a, b))[:3]


def claims_23(n, N, sample):
    C, CK = Cyc(n), Cyc(n // 4)
    e = CK.n
    d = C.mono(4)
    cd = cls(CK, to_K(C, C.scal(-1, d)))
    tab = Counter()
    for ks in sample:
        q1, q2 = pell_coords(C, ks)
        q2t = C.add(q2, C.scal(N - 1, q1))
        N1, N2 = C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t))
        M = C.scal(-1, C.mul(C.mul(N1, N2), C.mono(-4)))
        A1, B1 = channels(C, q1)
        A2, B2 = channels(C, q2t)
        T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
        exc = C.val(T) - C.val(q1) - C.val(q2t)
        c1, c2, cm = cls(CK, to_K(C, N1)), cls(CK, to_K(C, N2)), cls(CK, to_K(C, M))
        assert c1[0] == c2[0] == 1, ("odd valuation parity of the Pell norms", ks)
        rel = xor(xor(c1, cd), c2)
        assert rel == cm[:3], ("claim 3 linearity", ks)
        assert cm[2] == 0, ("unramified class occurs", ks)
        delta = cm[3]
        if delta is None:
            assert exc >= n - 4, ("square with small excess", ks, exc)
            tab["square"] += 1
        else:
            assert delta % 2 == 1 and delta < 2 * e and exc == 2 * (delta - 1) and exc <= n - 12, ("claim 2", ks, exc, delta)
            assert delta == min(rel[1]), ("claim 3 collision depth", ks)
            tab["ramified"] += 1
    return dict(tab)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(65)
    for n in (32, 64):
        claim_1(n, rng)
    print("(1) defect(1 - d t^2) = 2 v(t) + 1 for 1 <= v(t) < e - 1 at levels 32, 64; class(-d) = (1 + pi); class map multiplicative")
    adm = lambda n, N: [ks for ks in itertools.combinations(range(1, 2 * n, 4), N) if len({k % n for k in ks}) == N]
    out = {}
    for N in (5, 7):
        out[(32, N)] = claims_23(32, N, adm(32, N))
    for N in (5, 7):
        out[(64, N)] = claims_23(64, N, rng.sample(adm(64, N), 100))
    assert out[(32, 5)] == {"ramified": 768, "square": 1024} and out[(32, 7)] == {"ramified": 1024}, out
    print(f"(2)-(3) ramified <=> excess <= n - 12 with excess = 2(delta - 1); square <=> excess >= n - 4; unramified never; delta = collision depth of the two Pell norms: {out}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
