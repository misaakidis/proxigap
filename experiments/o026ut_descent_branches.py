#!/usr/bin/env python3
"""
o026ut — the 2-adic descent for every line: the subset-sum form of a window equation, the universal kill by a closed class, the rank of
the odd component, and why the descent applies to isolated torsion points only (round note §185).

Runtime: about 30 s.  numpy only.

Setting ⟨0⟩: N = 2^k, zeta = zeta_N, an error set T ⊂ mu_N with exponent set A ⊂ Z/N, split T = T_e ⊔ zeta·T_o (T_e, T_o ⊂ mu_{N/2}).
r_j(r) := #{J ⊂ A : |J| = j, sum J = r mod N} (the j-subset-sum counting function).  A margin-2 coordinate window is the Schur
polynomial D_{j,j'} = e_j e_{j'} - e_{j-1} e_{j'+1} (two columns, |lambda| = j + j').

Claims.
(1) [P] Subset-sum form.  e_j(T) = sum_r r_j(r) zeta^r, so D_{j,j'}(T) = sum_r H(r) zeta^r with H = r_j * r_{j'} - r_{j-1} * r_{j'+1}
    (convolution on Z/N), and since Phi_N = x^{N/2} + 1:  D_{j,j'}(T) = 0  iff  H(r) = H(r + N/2) for every r.  For a general line the
    same holds with the Pluecker coordinates as weights.  Checked on 3000 random sets at N = 16 and N = 32.
(2) [P] Universal kill.  With sigma: zeta -> -zeta (the Galois element 1 + N/2), D(T) = D_even + zeta·D_odd with
    D_even = (D(T) + D(sigma T))/2, D_odd = (D(T) - D(sigma T))/(2 zeta), sigma T = T_e ⊔ (-zeta)T_o; by the branching rule D_odd collects
    the terms s_mu(T_e) s_nu(T_o) with |nu| odd (for a line with coefficients in Q(zeta_{N/2})).  A Schur polynomial of odd degree
    vanishes on an antipodally closed set (s_nu(-Y) = (-1)^{|nu|} s_nu(Y)), so **a closed odd class kills D_odd for every such line**,
    and a closed even class kills it when the line's Schur support has even degree only.  Checked: every subset of mu_16 with closed
    odd class, every coordinate window.
(3) [P] Rank.  For a coordinate window s_lambda the odd component is a bilinear form in the Schur vectors of the two classes of rank one
    iff |lambda| = 2 (h_2, e_2): for |lambda| odd >= 3 the terms (mu, nu) = (empty, lambda) and (lambda minus a corner, (1)), and for
    |lambda| even >= 4 the terms (lambda minus a corner, (1)) and (mu, nu) with |nu| = 3, have disjoint degree supports and give a
    2 x 2 diagonal minor.  Checked numerically: rank of the matrix of odd components over 40 x 40 random pairs of classes at N = 32
    is 1 for (j, j') = (0, 2), (1, 1) and at least 2 for (1, 2), (2, 2), (1, 3), (2, 3).
(4) [T] The first descent step is not exhaustive on points of positive-dimensional cosets.  Of the 76 318 zeros of margin-2 coordinate
    windows among the subsets of mu_16 (sizes 3..13), 858 have an empty class, 23 364 a closed odd class, 19 840 a closed even class,
    1 024 an odd-centre reflection graph (odd class = c - even class), and 31 232 none of these: free single points of a
    positive-dimensional coset (for instance a mu_4-coset plus two free singles) carry no fixed parity.  So the descent is the engine for
    isolated torsion points, applied after the torus engine has removed the free directions.

The prize is not proved.
"""
import numpy as np

rng = np.random.default_rng(185)


def subset_sum_counts(A, N, jmax):
    r = np.zeros((jmax + 1, N), dtype=np.int64)
    r[0, 0] = 1
    for a in A:
        r[1:] = r[1:] + np.roll(r[:-1], a, axis=1)
    return r


def conv(f, g, N):
    out = np.zeros(N, dtype=np.int64)
    for s in range(N):
        if f[s]:
            out += f[s] * np.roll(g, s)
    return out


def e_vec(A, N, jmax):
    """e_j(T) in Z[zeta_N] as vectors of length N/2"""
    r = subset_sum_counts(A, N, jmax)
    return r[:, : N // 2] - r[:, N // 2:]


def mul(a, b, h):
    full = np.convolve(a, b)
    out = full[:h].copy()
    out[: len(full) - h] -= full[h:]
    return out


def check_subset_sum_form(N, trials):
    h = N // 2
    for _ in range(trials):
        t = int(rng.integers(3, N - 2))
        A = sorted(rng.choice(N, size=t, replace=False).tolist())
        j = int(rng.integers(1, t))
        jp = int(rng.integers(j, t))
        r = subset_sum_counts(A, N, t + 1)
        H = conv(r[j], r[jp], N) - conv(r[j - 1], r[jp + 1], N)
        E = e_vec(A, N, t + 1)
        D = mul(E[j], E[jp], h) - mul(E[j - 1], E[jp + 1], h)
        assert np.array_equal(D, H[:h] - H[h:])
        assert (not D.any()) == np.array_equal(H[:h], H[h:])
    return trials


def all_subsets_e(N):
    h = N // 2
    S = np.arange(1 << N, dtype=np.int64)
    bits = ((S[:, None] >> np.arange(N)) & 1).astype(np.int8)
    hist = np.zeros((len(S), N + 1, N), dtype=np.int32)
    hist[:, 0, 0] = 1
    for a in range(N):
        m = bits[:, a].astype(bool)
        sub = hist[m]
        sub[:, 1:, :] += np.roll(sub[:, :-1, :], a, axis=2)
        hist[m] = sub
    return bits, hist[:, :, :h] - hist[:, :, h:]


def bmul(A, B, h):
    out = np.zeros(A.shape[:-1] + (h,), dtype=np.int64)
    for i in range(h):
        for k in range(h):
            v = A[..., i].astype(np.int64) * B[..., k]
            if i + k < h:
                out[..., i + k] += v
            else:
                out[..., i + k - h] -= v
    return out


def closed_rows(M, h):
    q = h // 2
    return np.all(M[:, :q] == M[:, q:2 * q], axis=1)


def branches_and_kill():
    N, h = 16, 8
    bits, E = all_subsets_e(N)
    size = bits.sum(1)
    ev, od = bits[:, 0::2], bits[:, 1::2]
    Ce, Co = closed_rows(ev, h), closed_rows(od, h)
    R = np.zeros(len(bits), bool)
    for c2 in range(h):
        R |= np.all(od == ev[:, (c2 - np.arange(h)) % h], axis=1) & (ev.sum(1) > 0)
    pure = (ev.sum(1) == 0) | (od.sum(1) == 0)
    # sigma T: flip the sign of the odd-exponent points = add N/2 to odd exponents
    perm = np.arange(N)
    perm[1::2] = (perm[1::2] + h) % N
    sig = np.zeros(len(bits), dtype=np.int64)
    for a in range(N):
        sig |= bits[:, a].astype(np.int64) << int(perm[a])
    tot = dict.fromkeys(["one class empty", "odd class closed", "even class closed", "reflection graph", "none"], 0)
    kill_checked = 0
    for t in range(3, N - 2):
        sel = np.nonzero(size == t)[0]
        for j in range(1, t):
            for jp in range(j, t):
                D = bmul(E[sel, j], E[sel, jp], h) - bmul(E[sel, j - 1], E[sel, jp + 1], h)
                Ds = bmul(E[sig[sel], j], E[sig[sel], jp], h) - bmul(E[sig[sel], j - 1], E[sig[sel], jp + 1], h)
                diff = D - Ds                       # = 2 zeta D_odd
                kc = Co[sel] & ~pure[sel]
                assert not np.any(diff[kc]), (t, j, jp)
                kill_checked += int(kc.sum())
                z = ~np.any(D, axis=1)
                idx = sel[z]
                tot["one class empty"] += int(pure[idx].sum())
                tot["odd class closed"] += int((Co & ~pure)[idx].sum())
                tot["even class closed"] += int((Ce & ~Co & ~pure)[idx].sum())
                tot["reflection graph"] += int((R & ~Ce & ~Co & ~pure)[idx].sum())
                tot["none"] += int((~(pure | Co | Ce | R))[idx].sum())
    return tot, kill_checked


def odd_rank(N, j, jp, te, to, samples=40):
    h = N // 2
    z = np.exp(2j * np.pi / N)

    def e_num(points, m):
        c = np.array([1.0 + 0j])
        for x in points:
            c = np.convolve(c, np.array([1.0, x]))
        out = np.zeros(m + 2, dtype=complex)
        out[: min(len(c), m + 2)] = c[: m + 2]
        return out

    def D(points):
        e = e_num(points, jp + 1)
        return e[j] * e[jp] - (e[j - 1] if j >= 1 else 0) * e[jp + 1]

    Xs = [rng.choice(h, size=te, replace=False) for _ in range(samples)]
    Ys = [rng.choice(h, size=to, replace=False) for _ in range(samples)]
    M = np.zeros((samples, samples), dtype=complex)
    for i, X in enumerate(Xs):
        ex = [z ** (2 * b) for b in X]
        for k, Y in enumerate(Ys):
            M[i, k] = D(ex + [z * z ** (2 * b) for b in Y]) - D(ex + [-z * z ** (2 * b) for b in Y])
    s = np.linalg.svd(M, compute_uv=False)
    return int(np.sum(s > 1e-8 * s[0]))


def main():
    print("(1) subset-sum form checked on %d sets at N=16 and %d at N=32"
          % (check_subset_sum_form(16, 3000), check_subset_sum_form(32, 3000)))
    tot, kc = branches_and_kill()
    assert tot == {"one class empty": 858, "odd class closed": 23364, "even class closed": 19840,
                   "reflection graph": 1024, "none": 31232}, tot
    print("(2) closed odd class kills the odd component: %d (set, window) pairs at N=16, no exception" % kc)
    print("(4) N=16 zeros of margin-2 coordinate windows by first-step branch:", tot, "total", sum(tot.values()))
    ranks = {}
    for (j, jp) in ((0, 2), (1, 1), (1, 2), (2, 2), (1, 3), (2, 3)):
        ranks[(j, jp)] = odd_rank(32, j, jp, 6, 6)
    assert ranks[(0, 2)] == 1 and ranks[(1, 1)] == 1, ranks
    assert all(ranks[k] >= 2 for k in ((1, 2), (2, 2), (1, 3), (2, 3))), ranks
    print("(3) rank of the odd component at N=32, classes of size 6:", ranks)
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
