"""o026hf -- the 4*odd law proved by complex conjugation: v(G) = 4 mod 8, both Pell norms of odd K-valuation, the tie excess 4 times an odd number,
and the unramified class excluded at m = e (framework section 66).

Setting: kappa = complex conjugation zeta -> 1/zeta on Q(zeta_{2n}); K = Q(zeta_{n/2}), K+ its real subfield, [K : K+] = 2 totally ramified, so
elements of K+ have even K-valuation.  Lemma: if x in K satisfies kappa(x) = zeta_{n/2}^j x then v_K(x) = j mod 2 (for j even x = zeta^{-j/2} y with y
real; for j odd x = zeta^a (1 + zeta_{n/2}^-1) y with y real, and v_K(1 + zeta_{n/2}^-1) = 1).
The Pell coordinates are symmetric functions of eta_i = x_i + 1/x_i, so kappa(Q_j) = Q_j and kappa(q_j) = zeta_n q_j for q_j = Q_j / zeta; with
z = q~2 sigma(q_1) = T + zeta_n D:  kappa(T) = -d T,  kappa(D) = -d^2 D,  kappa(N(q_j)) = -d N(q_j),  kappa(M~) = d^4 M~,  d = zeta_{n/2}.
Since -d = zeta_{n/2}^(1 + n/4) with 1 + n/4 odd and -d^2 = zeta_{n/2}^(2 + n/4) with even exponent:
    v_K(T) odd, v_K(D) even, v_K(N(q_j)) odd, v_K(M~) even.
Claims.
  (1) [P]/[T] the four conjugation identities, exactly, on all five- and seven-point configurations at level 32 and samples at level 64.
  (2) [P]/[T] the lemma on constructed elements (random real y times zeta^a, and times (1 + zeta^-1)) at levels 32, 64, 128.
  (3) [P]/[T] consequences: v(G) = n + v(T) = 4 mod 8 for every admissible configuration (level 32 all N = 5, 7; level 64 and 128 samples of
          N = 5, 7, 9); both Pell norms have odd K-valuation; in a tie m = v_K(T) - v_K(D) is odd, so the tie excess 4m is four times an odd number
          (the law of o026gw claim 4) and the excess over the energy floor is a multiple of 8; and m = e = n/4 (even) is impossible, so the
          unramified class of M~ never occurs [P], while the boundary m = e - 1 (excess n - 4) remains a digit computation [T].
Runtime: about 15 s.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gw_square_class import to_K  # noqa: E402


def kappa(C, v):
    n = C.n
    out = [0] * n
    for e, c in enumerate(v):
        if c:
            out = C.add(out, C.scal(c, C.mono(-e)))
    return out


def claim_1(C, ks):
    n, N = C.n, len(ks)
    d = C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    assert kappa(C, q1) == C.mul(C.mono(2), q1) and kappa(C, q2t) == C.mul(C.mono(2), q2t)
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    N1, N2 = C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t))
    M = C.scal(-1, C.mul(C.mul(N1, N2), C.mono(-4)))
    assert kappa(C, T) == C.scal(-1, C.mul(d, T)), ("kappa T", ks)
    assert kappa(C, D) == C.scal(-1, C.mul(C.mul(d, d), D)), ("kappa D", ks)
    assert kappa(C, N1) == C.scal(-1, C.mul(d, N1)) and kappa(C, N2) == C.scal(-1, C.mul(d, N2)), ("kappa N", ks)
    assert kappa(C, M) == C.mul(C.mono(16), M), ("kappa M", ks)
    CK = Cyc(n // 4)
    vT, vD, vN1, vN2 = CK.val(to_K(C, T)), CK.val(to_K(C, D)), CK.val(to_K(C, N1)), CK.val(to_K(C, N2))
    assert vT % 2 == 1 and vD % 2 == 0 and vN1 % 2 == 1 and vN2 % 2 == 1, ("parities", ks, vT, vD, vN1, vN2)
    vG = C.val(C.G(list(ks)))
    assert vG == n + 4 * vT and vG % 8 == 4, ("claim 3", ks, vG)
    return vG


def claim_2(n, rng):
    CK = Cyc(n // 4)
    for _ in range(30):
        half = [rng.randint(-5, 5) for _ in range(CK.n)]
        y = CK.add(half, kappa(CK, half))          # a real element
        if CK.val(y) is None:
            continue
        a = rng.randrange(CK.n)
        x_even = CK.mul(CK.mono(a), y)
        x_odd = CK.mul(x_even, CK.add(CK.mono(0), CK.mono(-1)))
        assert CK.val(y) % 2 == 0 and CK.val(x_even) % 2 == 0 and CK.val(x_odd) % 2 == 1, (n, a)
        assert kappa(CK, x_even) == CK.mul(CK.mono(-2 * a), x_even)
        assert kappa(CK, x_odd) == CK.mul(CK.mono(1 - 2 * a), x_odd)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(66)
    for n in (32, 64, 128):
        claim_2(n, rng)
    print("(2) lemma: kappa(x) = zeta_{n/2}^j x implies v_K(x) = j mod 2, levels 32, 64, 128")
    C32 = Cyc(32)
    cnt = 0
    for N in (5, 7):
        for ks in itertools.combinations(range(1, 64, 4), N):
            if len({k % 32 for k in ks}) == N:
                claim_1(C32, ks)
                cnt += 1
    for n, Ns, reps in ((64, (5, 7, 9), 8), (128, (5, 7, 9), 4)):
        C = Cyc(n)
        for N in Ns:
            done = 0
            while done < reps:
                ks = sorted(rng.sample(range(1, 2 * n, 4), N))
                if len({k % n for k in ks}) < N:
                    continue
                claim_1(C, ks)
                done += 1
                cnt += 1
    print(f"(1),(3) conjugation identities, odd/even K-valuations and v(G) = 4 mod 8 on {cnt} configurations (all of level 32 for N = 5, 7; samples at 64, 128 for N = 5, 7, 9)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
