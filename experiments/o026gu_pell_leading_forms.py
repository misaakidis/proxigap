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
    print(f"claims 1, 2, 4 hold on {total} configurations at levels 32 and 64; claim 5 holds; parity rule (3) exact in {hits} of {total}, the two named exceptions confirmed")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
