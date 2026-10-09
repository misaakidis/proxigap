"""o026gu -- leading forms of the Pell coordinates (framework note, section 36).

With eta_i = x_i + 1/x_i, (a, b) the Pell vector of prod(Y - eta_i) at Y^2 = 2 (a the sqrt2-part, b the rational part), Q_1 = b + e_1 a,
Q_2 = e_2 b + e_3 a (o026gi), and eta_S = prod_{l in S} eta_l:
  (1) [P]/[T]  Q_1 = sum_{|S|=2} e_1(S)^2 eta_{S^c} + (terms at least one turn deeper relative to v(Q_1), up to a bounded loss):
               v(Q_1 - pairsum) > v(Q_1) and v(pairsum) = v(Q_1).   (Algebra: Q_1 = e_N (N - 1 + sum_{i != j} eta_i/eta_j) + 2(...),
               sum_{i != j} eta_i/eta_j = sum_{i<j} (eta_i + eta_j)^2/(eta_i eta_j) - N(N-1), and N - 1, N(N-1) are even.)
  (2) [T]      Q_2 = sum_{|S|=4} e_3(S)^2 eta_{S^c} + (deeper):  v(Q_2 - foursum) > v(Q_2).
  (3) [T]/[M]  parity rule one level down: v(Q_1) = 2N + 2 nu*, nu* the smallest chord level 2^{v_2(k_i - k_j)} occurring an odd number
               of times among the pairs, whenever the tied levels below nu* cancel completely; exceptions are tie resolutions
               (the even count of equal-level terms cancels only to a finite depth), e.g. (45, 65, 77, 81, 93) at level 64 with
               v(Q_1) = 34 < 42 and (5, 29, 89, 101, 113, 121, 125) at level 64 with v(Q_1) = 62 < 78.
  (4) [P]/[T]  chirality form of the real coordinate: eta_i = zeta^{-1} (c_i + zeta_n / c_i) with c_i = zeta_{n/2}^{-(k_i - 1)/4} exactly.
  (5) [P]/[T]  N = 3 degeneracy: Q_2 = -2 Q_1 identically, so the certificate vanishes for three points.
  (6) [P]/[T]  hole-chord structure (section 40), n >= 16: with H_m = prod_i (x_i - zeta_8^m) and X = prod x_i,
               P_+ = prod(sqrt2 - eta_i) = (-1)^N X^{-1} H_1 H_7,  P_- = prod(-sqrt2 - eta_i) = (-1)^N X^{-1} H_3 H_5;  tau fixes sqrt2 and
               tau(H_m) = i^N H_{m-2};  with A = H_1 H_5 = prod(x_i^2 - i), B = H_3 H_7 = prod(x_i^2 + i) (the folded hole chords, A B = prod(x^4+1)
               of depth 4N) and the unit u = X^{-1} tau(X^{-1}):  P_+ tau P_+ = u H_7^2 A,  P_+ tau P_- = u H_1^2 B,  P_- tau P_+ = u H_5^2 B,
               P_- tau P_- = u H_3^2 A, each with the sign (-1)^N in front (the first committed version, 93cd4b75, omitted it and was
               not gated; corrected here).  Hence, with L_1^{+-} = e_1 +- sqrt2, L_2^{+-} = e_3 +- e_2 sqrt2 and Q_j = (P_+ L_j^+ - P_- L_j^-)/(2 sqrt2),
               8 G = (-1)^N u [ A (H_7^2 S_7 + H_3^2 S_3) - B (H_1^2 S_1 + H_5^2 S_5) ]  with the bilinear forms
               S_7 = L_2^+ tL_1^+ + tL_2^+ L_1^+ + 2(N-1) L_1^+ tL_1^+,   S_3 = L_2^- tL_1^- + tL_2^- L_1^- + 2(N-1) L_1^- tL_1^-,
               S_1 = L_2^+ tL_1^- + tL_2^- L_1^+ + 2(N-1) L_1^+ tL_1^-,   S_5 = L_2^- tL_1^+ + tL_2^+ L_1^- + 2(N-1) L_1^- tL_1^+   (tL = tau L).
Runtime: seconds.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def prod(C, vs):
    r = C.mono(0)
    for v in vs:
        r = C.mul(r, v)
    return r


def pell(C, ks):
    n = C.n
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    eta = [C.add(p, q) for p, q in zip(X, Xi)]
    e = [C.mono(0)] + [[0] * n for _ in range(len(ks))]
    for v in eta:
        for r in range(len(ks), 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    a, b = [0] * n, C.mono(0)
    for et in eta:
        a, b = C.sub(b, C.mul(et, a)), C.sub(C.scal(2, a), C.mul(et, b))
    return eta, e, a, b


def check(C, ks):
    n = C.n
    N = len(ks)
    eta, e, a, b = pell(C, ks)
    Q1 = C.add(C.mul(e[1], a), b)
    Q2 = C.add(C.mul(e[3], a), C.mul(e[2], b))
    idx = range(N)
    S1 = [0] * n
    for i, j in itertools.combinations(idx, 2):
        s = C.add(eta[i], eta[j])
        S1 = C.add(S1, C.mul(C.mul(s, s), prod(C, [eta[l] for l in idx if l not in (i, j)])))
    S2 = [0] * n
    for S in itertools.combinations(idx, 4):
        e3 = [0] * n
        for T in itertools.combinations(S, 3):
            e3 = C.add(e3, prod(C, [eta[l] for l in T]))
        S2 = C.add(S2, C.mul(C.mul(e3, e3), prod(C, [eta[l] for l in idx if l not in S])))
    assert C.val(C.sub(Q1, S1)) > C.val(Q1) and C.val(S1) == C.val(Q1), ("claim 1", ks)
    assert C.val(C.sub(Q2, S2)) > C.val(Q2), ("claim 2", ks)
    for k, et in zip(ks, eta):
        c = C.mono((-(k - 1) // 4 * 4) % (2 * n))          # zeta_{n/2}^{-(k-1)/4} = zeta^{-(k-1)}
        form = C.mul(C.mono(2 * n - 1), C.add(c, C.mul(C.mono(2), C.mono((2 * n - (k - 1)) % (2 * n)))))
        # zeta^{-1} (c + zeta_n c^{-1}) with zeta_n = zeta^2 and c^{-1} = zeta^{k-1}
        form = C.mul(C.mono(2 * n - 1), C.add(C.mono((2 * n - (k - 1)) % (2 * n)), C.mono((2 + (k - 1)) % (2 * n))))
        assert form == et, ("claim 4", k)
    cnt = Counter(2 ** v2((ks[i] - ks[j]) % (2 * n)) for i, j in itertools.combinations(idx, 2))
    nu_star = next((nu for nu in sorted(cnt) if cnt[nu] % 2 == 1), None)
    return C.val(Q1), (2 * N + 2 * nu_star) if nu_star else None


def check_holes(C, ks):
    n = C.n
    H = n // 2
    N = len(ks)
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    eta = [C.add(p, q) for p, q in zip(X, Xi)]
    I = C.mono(H)
    sqrt2 = C.add(C.mono(n // 4), C.mono((2 * n - n // 4) % (2 * n)))

    def tau(v):
        out = [0] * n
        for e in range(n):
            if v[e]:
                out = C.add(out, C.scal(v[e], C.mono((e + H * e) % (2 * n))))
        return out

    assert tau(sqrt2) == sqrt2
    Hm = {m: prod(C, [C.sub(x, C.mono((m * n // 4) % (2 * n))) for x in X]) for m in (1, 3, 5, 7)}
    Pp = prod(C, [C.sub(sqrt2, e) for e in eta])
    Pm = prod(C, [C.sub(C.scal(-1, sqrt2), e) for e in eta])
    Xinv = prod(C, Xi)
    sgn = (-1) ** N
    assert Pp == C.scal(sgn, C.mul(Xinv, C.mul(Hm[1], Hm[7]))) and Pm == C.scal(sgn, C.mul(Xinv, C.mul(Hm[3], Hm[5])))
    iN = C.mono((H * N) % (2 * n))
    assert all(tau(Hm[m]) == C.mul(iN, Hm[(m - 2) % 8]) for m in Hm)
    A, B = C.mul(Hm[1], Hm[5]), C.mul(Hm[3], Hm[7])
    assert A == prod(C, [C.sub(C.mul(x, x), I) for x in X]) and B == prod(C, [C.add(C.mul(x, x), I) for x in X])
    assert C.val(C.mul(A, B)) == 4 * N
    u = C.scal((-1) ** N, C.mul(Xinv, tau(Xinv)))     # the common factor (-1)^N X^{-1} tau(X^{-1})
    tPp, tPm = tau(Pp), tau(Pm)
    assert C.mul(Pp, tPp) == C.mul(u, C.mul(C.mul(Hm[7], Hm[7]), A))
    assert C.mul(Pp, tPm) == C.mul(u, C.mul(C.mul(Hm[1], Hm[1]), B))
    assert C.mul(Pm, tPp) == C.mul(u, C.mul(C.mul(Hm[5], Hm[5]), B))
    assert C.mul(Pm, tPm) == C.mul(u, C.mul(C.mul(Hm[3], Hm[3]), A))
    e = [C.mono(0)] + [[0] * n for _ in range(N)]
    for v in eta:
        for r in range(N, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    L1p, L1m = C.add(e[1], sqrt2), C.sub(e[1], sqrt2)
    L2p, L2m = C.add(e[3], C.mul(e[2], sqrt2)), C.sub(e[3], C.mul(e[2], sqrt2))
    tL1p, tL1m, tL2p, tL2m = tau(L1p), tau(L1m), tau(L2p), tau(L2m)
    c = 2 * (N - 1)
    S7 = C.add(C.add(C.mul(L2p, tL1p), C.mul(tL2p, L1p)), C.scal(c, C.mul(L1p, tL1p)))
    S3 = C.add(C.add(C.mul(L2m, tL1m), C.mul(tL2m, L1m)), C.scal(c, C.mul(L1m, tL1m)))
    S1 = C.add(C.add(C.mul(L2p, tL1m), C.mul(tL2m, L1p)), C.scal(c, C.mul(L1p, tL1m)))
    S5 = C.add(C.add(C.mul(L2m, tL1p), C.mul(tL2p, L1m)), C.scal(c, C.mul(L1m, tL1p)))
    rhs = C.mul(u, C.sub(C.mul(A, C.add(C.mul(C.mul(Hm[7], Hm[7]), S7), C.mul(C.mul(Hm[3], Hm[3]), S3))),
                         C.mul(B, C.add(C.mul(C.mul(Hm[1], Hm[1]), S1), C.mul(C.mul(Hm[5], Hm[5]), S5)))))
    assert C.scal(8, C.G(ks)) == rhs, ("claim 6 decomposition", ks)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(3)
    hits = total = 0
    for n in (32, 64):
        C = Cyc(n)
        ks_all = list(range(1, 2 * n, 4))
        for N in (5, 7):
            for _ in range(4):
                while True:
                    ks = sorted(rng.sample(ks_all, N))
                    if len({k % n for k in ks}) == N:
                        break
                v, pred = check(C, ks)
                check_holes(C, ks)
                total += 1
                hits += v == pred
        # claim 5 at this level
        eta, e, a, b = pell(C, [1, 5, 9])
        Q1 = C.add(C.mul(e[1], a), b)
        Q2 = C.add(C.mul(e[3], a), C.mul(e[2], b))
        assert Q2 == C.scal(-2, Q1), "claim 5"
    C = Cyc(64)
    for ks, vexp, pred in (([45, 65, 77, 81, 93], 34, 42), ([5, 29, 89, 101, 113, 121, 125], 62, 78)):
        v, p = check(C, ks)
        assert (v, p) == (vexp, pred), (ks, v, p)
    print(f"claims 1, 2, 4, 6 hold on {total} configurations at levels 32 and 64; claim 5 holds; parity rule (3) exact in {hits} of {total}, the two named exceptions confirmed")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
