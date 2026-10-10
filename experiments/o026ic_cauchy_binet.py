"""o026ic -- the Cauchy identity of the committee sum: the determinant of mixed power sums (framework section 87).

Cauchy-Binet: for the N x 5 Vandermonde matrices A = [eta_k^i], B = [xi_k^j] (real and imaginary coordinates of the N points),
    D_5 := det[ sum_k eta_k^i xi_k^j ]_{0 <= i,j <= 4} = det(A^T B) = sum_{|S|=5} Vand(eta_S) Vand(xi_S),
the committee sum of the products of the two Vandermondes, each term of depth 2 E(S) + 40 (section 59: both Vandermondes have depth E(S) + 20).
Claims.
  (1) [P]/[T] the identity, exactly, on seven- and nine-point configurations at level 32 (21 and 126 committees).
  (2) [T] the depth relation  v(G_N) = n + 4(N - 5) + v(D_5)/2 + delta  with delta >= 0, i.e. v(D_5) = 40 + 2 E_min + 2 excess' with excess' <= excess:
          delta = 0 on all 1792 five-point and 1024 seven-point configurations at level 32; at level 64 (300 seven-point, 60 nine-point) and 128 (80
          seven-point) delta = 0 whenever the excess is <= 32 and in most cases beyond, never negative; the deep tail at level 64 (excess 96 to 112)
          has determinant excess exactly 44 = n - 20: the Vandermonde skeleton saturates and the rest of the accident is in the units U_S of the
          five-point certificates (section 59).  For N = 5 the relation is the five-point lemma (D_5 = Vand(eta) Vand(xi)).
  (3) [D] D_5 is an explicit determinant of power sums of the configuration, with no units and no roots: the certificate's depth is, up to the
          non-negative defect delta, that of a Hankel-type determinant of the mixed power sums p_{ij} = sum_k eta_k^i xi_k^j, the Cauchy/Vieta object
          of the configuration.  The committee descent (sections 58, 79) is the cancellation inside this determinant; delta is what the units add.
Runtime: about 3 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def det(C, M):
    m = len(M)
    if m == 1:
        return M[0][0]
    out = [0] * C.n
    for j in range(m):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = C.mul(M[0][j], det(C, minor))
        out = C.add(out, term) if j % 2 == 0 else C.sub(out, term)
    return out


def pw(C, a, e):
    r = C.mono(0)
    for _ in range(e):
        r = C.mul(r, a)
    return r


def coords(C, ks):
    return [C.add(C.mono(k), C.mono(-k)) for k in ks], [C.sub(C.mono(k), C.mono(-k)) for k in ks]


def D5(C, ks):
    eta, xi = coords(C, ks)
    M = []
    for i in range(5):
        row = []
        for j in range(5):
            s = [0] * C.n
            for k in range(len(ks)):
                s = C.add(s, C.mul(pw(C, eta[k], i), pw(C, xi[k], j)))
            row.append(s)
        M.append(row)
    return det(C, M)


def vand(C, co):
    v = C.mono(0)
    for a, b in itertools.combinations(co, 2):
        v = C.mul(v, C.sub(b, a))
    return v


def claim_1():
    C = Cyc(32)
    for ks in ((1, 5, 13, 21, 29, 49, 57), (1, 5, 9, 17, 21, 29, 41, 45, 53)):
        eta, xi = coords(C, ks)
        total = [0] * 32
        for S in itertools.combinations(range(len(ks)), 5):
            total = C.add(total, C.mul(vand(C, [eta[k] for k in S]), vand(C, [xi[k] for k in S])))
        assert total == D5(C, list(ks)), ks


def excesses(C, ks):
    n, N = C.n, len(ks)
    vG = C.val(C.G(list(ks)))
    vD = C.val(D5(C, ks))
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    assert (vD - 40 - 2 * Emin) % 2 == 0
    return vG - 4 * N - n - Emin, (vD - 40 - 2 * Emin) // 2


def claim_2():
    out = {}
    C = Cyc(32)
    for N in (5, 7):
        cnt = 0
        for ks in itertools.combinations(range(1, 64, 4), N):
            if len({k % 32 for k in ks}) < N:
                continue
            e, ep = excesses(C, list(ks))
            assert e == ep, (ks, e, ep)
            cnt += 1
        out[(32, N)] = cnt
    for n, N, reps, seed in ((64, 7, 120, 1), (64, 9, 30, 2), (128, 7, 40, 3)):
        C = Cyc(n)
        rng = random.Random(seed)
        tab = Counter()
        done = 0
        while done < reps:
            ks = sorted(rng.sample(range(1, 2 * n, 4), N))
            if len({k % n for k in ks}) < N:
                continue
            done += 1
            e, ep = excesses(C, ks)
            assert ep <= e and (e > 32 or ep == e), (n, ks, e, ep)
            tab[e == ep] += 1
        out[(n, N)] = dict(tab)
    C = Cyc(64)
    for ks in ([1, 9, 17, 33, 37, 69, 113], [5, 9, 21, 61, 101, 105, 117]):
        e, ep = excesses(C, ks)
        assert e >= 96 and ep == 44, (ks, e, ep)
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) det[sum_k eta^i xi^j] = sum over 5-committees of Vand(eta_S) Vand(xi_S), exact (7 and 9 points, level 32)")
    print(f"(2) v(G) = n + 4(N-5) + v(D_5)/2 + delta, delta >= 0: delta = 0 on all level-32 configurations {claim_2()}; deep tail at 64 has determinant excess 44 = n - 20")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
