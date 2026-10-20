#!/usr/bin/env python3
"""
o026uq — the parity (polyphase) descent of a window equation on a 2-power evaluation domain (round note §182).

Runtime: about 1.5 min.  numpy only; exact integer arithmetic in Z[zeta_N] = Z[x]/(x^{N/2} + 1).

Setting.  N = 2^k >= 4, zeta = zeta_N, K = Q(zeta_N), K' = Q(zeta_{N/2}), [K : K'] = 2 with K'-basis {1, zeta}.  An error set
T ⊂ mu_N splits by the parity of its exponents as T = T_e ⊔ zeta·T_o with T_e, T_o ⊂ mu_{N/2} (identify zeta^{2b} = zeta_{N/2}^b).

Claims.
(1) [P] Antipodal balance.  For F in Z[X_1..X_t] and exponents a in (Z/N)^t, F(zeta^a) = 0 iff the signed exponent histogram of F at a,
    c(r) = sum_m f_m [<m, a> = r mod N], satisfies c(r) = c(r + N/2) for every r (Phi_N = x^{N/2} + 1).  In particular a sum of distinct
    N-th roots of unity vanishes iff the set is a union of antipodal pairs.
(2) [P] Polyphase descent of Schur polynomials.  E_T(z) = E_{T_e}(z)·E_{T_o}(zeta z), so by the branching rule
    s_lambda(T) = sum_{mu ⊂ lambda} zeta^{|lambda/mu|} s_mu(T_e) s_{lambda/mu}(T_o), and s_lambda(T) = 0 iff its two K'-components vanish:
    the even part sum_{|lambda/mu| even} and the odd part sum_{|lambda/mu| odd}, each a bilinear form in the Schur vectors of T_e and T_o.
(3) [P] Parity lemma for h_2 = s_(2) (the margin-2 coordinate window (j, j') = (t-1, t-1) up to the factor e_t^2 and inversion).
    For R = R_0 + zeta R_1 (R_0, R_1 in K'):  h_2(T) + R = 0  iff  p_1(T_e)·p_1(T_o) = -R_1  and  h_2(T_e) + zeta_{N/2}·h_2(T_o) = -R_0.
    With R = 0: every zero of h_2 has an antipodally closed parity class (by (1)), and the other class solves the inhomogeneous equation
    h_2(X) = -(sum of the squares of one representative per antipodal pair of the closed class), possibly times zeta_{N/2}, at level N/2.
    Checked: all 2^16 subsets of mu_16 (every zero has a closed parity class; the six exotic classes of fold-clock §82.3, e.g.
    {1, 2, 4, 7, 8, 9, 15}, included), all subsets of mu_32 of size <= 6, and the two-equation identity on 2000 random (T, R) at N = 32.
(4) [T] Counts at N = 16: 303 zeros of h_2 among the nonempty subsets, by size {3: 16, 4: 20, 7: 80, 8: 70, 11: 48, 12: 52, 15: 16,
    16: 1}; the even class alone is closed for 144, the odd class alone for 144, both for 15; 288 of the 303 are not antipodally closed
    as sets.  At N = 32, 72 zeros among the subsets of size <= 6.

(5) [T] Units among the power-basis vectors with entries in {0, ±1} (= sums of pair-free signed subsets of mu_M, by (1)):
    24 of 81 at M = 8, 304 of 6561 at M = 16, 13 920 of 43 046 721 at M = 32 (log2 4.58, 8.25, 13.76).  A unit factors only into
    units, so these bound the factorisation counts of the open step from below at s = 1: the M^{O(1)} form of the conjecture in
    §182(e) is false on this evidence; log2(units)/(M/log2 M) = 1.72, 2.06, 2.15, consistent with 2^{O(M/log M)} = 2^{o(M)}.

The prize is not proved.
"""
import itertools
import numpy as np

rng = np.random.default_rng(182)


def mul(a, b, h):
    """product in Z[x]/(x^h + 1), coefficient vectors of length h"""
    full = np.convolve(a, b)
    out = full[:h].copy()
    out[: len(full) - h] -= full[h:]
    return out


def elt(exps, N):
    """sum of zeta_N^e as a vector of length N/2"""
    h = N // 2
    v = np.zeros(h, dtype=np.int64)
    for e in exps:
        e %= N
        if e < h:
            v[e] += 1
        else:
            v[e - h] -= 1
    return v


def h2(exps, N):
    h = N // 2
    p1 = elt(exps, N)
    p2 = elt([2 * e for e in exps], N)
    s = mul(p1, p1, h) + p2
    assert np.all(s % 2 == 0)
    return s // 2


def antipodal_closed(exps, N):
    S = set(e % N for e in exps)
    return all((e + N // 2) % N in S for e in S)


def split(exps, N):
    Te = sorted((e % N) // 2 for e in exps if e % 2 == 0)       # in Z/(N/2)
    To = sorted(((e % N) - 1) // 2 for e in exps if e % 2 == 1)  # T_o with T = T_e ⊔ zeta·T_o
    return Te, To


def to_level_N(v_half, N, shift=0):
    """embed an element of K' = Q(zeta_{N/2}) (vector of length N/4) into K as a vector of length N/2, times zeta^shift"""
    h = N // 2
    out = np.zeros(h, dtype=np.int64)
    for i, c in enumerate(v_half):
        e = 2 * i + shift
        if e < h:
            out[e] += c
        else:
            out[e - h] -= c
    return out


def check_identity(N, trials):
    """(3): h_2(T) + R = 0 iff the two level-N/2 equations hold; checked as an identity of the components"""
    h = N // 2
    for _ in range(trials):
        t = int(rng.integers(1, N))
        T = sorted(rng.choice(N, size=t, replace=False).tolist())
        Te, To = split(T, N)
        H = h2(T, N)
        # level N/2 quantities as vectors of length N/4
        M = N // 2
        pe, po = elt(Te, M), elt(To, M)
        odd = mul(pe, po, M // 2)                                         # p_1(T_e) p_1(T_o)
        ev = h2(Te, M) + mul(elt([1], M), h2(To, M), M // 2)               # h_2(T_e) + zeta_{N/2} h_2(T_o)
        recon = to_level_N(ev, N, 0) + to_level_N(odd, N, 1)
        assert np.array_equal(recon, H), (T,)
    return trials


def main():
    # (1) Lam–Leung form on all subsets of mu_16
    N = 16
    for mask in range(1 << N):
        S = [e for e in range(N) if mask >> e & 1]
        assert (not elt(S, N).any()) == antipodal_closed(S, N)
    print("(1) N=16: a set's sum vanishes iff it is a union of antipodal pairs (all 65536 subsets)")

    # (3)+(4) zeros of h_2 on mu_16
    by_size = {}
    which = {'even closed': 0, 'odd closed': 0, 'both': 0}
    exotic = 0
    for mask in range(1, 1 << N):
        S = [e for e in range(N) if mask >> e & 1]
        if h2(S, N).any():
            continue
        by_size[len(S)] = by_size.get(len(S), 0) + 1
        Te, To = split(S, N)
        ce, co = antipodal_closed(Te, N // 2), antipodal_closed(To, N // 2)
        assert ce or co, S
        which['both' if ce and co else 'even closed' if ce else 'odd closed'] += 1
        if not antipodal_closed(S, N):
            exotic += 1
    assert by_size == {3: 16, 4: 20, 7: 80, 8: 70, 11: 48, 12: 52, 15: 16, 16: 1}, by_size
    assert which == {'even closed': 144, 'odd closed': 144, 'both': 15} and exotic == 288, (which, exotic)
    assert not h2([1, 2, 4, 7, 8, 9, 15], 16).any()
    print("(3) N=16: zeros of h_2 by size", dict(sorted(by_size.items())), "; closed class:", which,
          "; zeros that are not themselves antipodally closed:", exotic)
    # the example of fold-clock 82.3: odd part closed, even part {1,2,4} in Z/8 with h_2 = -(zeta_8 + zeta_8^{-1})
    Te, To = split([1, 2, 4, 7, 8, 9, 15], 16)
    assert Te == [1, 2, 4] and antipodal_closed(To, 8)
    assert np.array_equal(h2(Te, 8), -(elt([1], 8) + elt([7], 8)))
    print("    example {1,2,4,7,8,9,15}: T_o =", To, "closed; T_e =", Te, "in Z/8 with h_2(T_e) = -(zeta_8 + zeta_8^-1)")

    # (3) N = 32, all subsets of size <= 6
    N = 32
    cnt = 0
    for t in range(1, 7):
        for S in itertools.combinations(range(N), t):
            if h2(S, N).any():
                continue
            cnt += 1
            Te, To = split(S, N)
            assert antipodal_closed(Te, N // 2) or antipodal_closed(To, N // 2), S
    assert cnt == 72, cnt
    print("(3) N=32: %d zeros of h_2 among subsets of size <= 6, every one with a closed parity class" % cnt)
    print("(3) identity checked on %d random (T) at N=32 and %d at N=64" % (check_identity(32, 2000), check_identity(64, 500)))
    # (5) units among {0, ±1} power-basis vectors
    got = []
    for M in (8, 16, 32):
        h = M // 2
        ks = np.arange(1, M, 2)[: h // 2]
        E = np.exp(2j * np.pi * np.outer(np.arange(h), ks) / M)
        k_lo = min(h, 8)
        lo = np.array(list(itertools.product((0, 1, -1), repeat=k_lo)), dtype=np.float64) @ E[:k_lo]
        rest = list(itertools.product((0, 1, -1), repeat=h - k_lo)) if h > k_lo else [()]
        nunit = 0
        for r in rest:
            vals = lo + (np.array(r, dtype=np.float64) @ E[k_lo:] if r else 0)
            nm = np.exp(2 * np.sum(np.log(np.abs(vals) + 1e-300), axis=1))
            nunit += int((np.abs(nm - 1) < 1e-6).sum())
        got.append(nunit)
    assert got == [24, 304, 13920], got
    print("(5) units among {0,±1} power-basis vectors at M = 8, 16, 32:", got, "(super-polynomial in M)")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
