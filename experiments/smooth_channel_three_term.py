#!/usr/bin/env python3
"""Checks for section 21 of notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

On the half group of order 16, for every pair-free A and every pair-free
3-set C, the two convolutions

    e_k(A) + eta e_2(C) e_{k-2}(A),
    e_1(C) e_{k-1}(A) + eta e_3(C) e_{k-3}(A)

are never both zero. Each vanishes alone only for a complete section, at
degrees 7 and 4 respectively: 128 times each, on 64 sections. Every
complete section satisfies P(z) P(-z) = 1 - z^16.

The lambda-valuations of coefficients two apart agree 14416 times, and
both parities agree 5568 times, so the unit-multiplier weight does not
separate the ratios.

A witness section of mu_32 has its degree-4 odd block and its degree-7
even block zero, and the resolvents match the subset-sum coefficient in
every degree.

Runtime: about a minute.
"""
import itertools

import numpy as np

M = 16
H = 8


def mul(b, a):
    out = np.zeros(H, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    a = np.asarray(a, dtype=np.int64)
    for i, bi in enumerate(b):
        if not bi:
            continue
        if i == 0:
            out += bi * a
        else:
            out[i:] += bi * a[: H - i]
            out[:i] -= bi * a[H - i :]
    return out


def mul_batch(B, a):
    out = np.zeros_like(B)
    a = np.asarray(a, dtype=np.int64)
    for i in range(H):
        bi = B[:, i : i + 1]
        if i == 0:
            out += bi * a
        else:
            out[:, i:] += bi * a[: H - i]
            out[:, :i] -= bi * a[H - i :]
    return out


def elem_seq(A):
    coeffs = [np.array([1] + [0] * (H - 1), dtype=np.int64)]
    for a in A:
        aa = a % M
        step = np.zeros(H, dtype=np.int64)
        step[aa if aa < H else aa - H] = 1 if aa < H else -1
        nxt = []
        prev = None
        for c in coeffs:
            term1 = mul(step, c)
            nxt.append(c.copy() if prev is None else c + prev)
            prev = term1
        nxt.append(prev)
        coeffs = nxt
    return coeffs


def v_lambda(x):
    x = np.array(x, dtype=np.int64).copy()
    if not np.any(x):
        return None
    v = 0
    while int(x.sum()) % 2 == 0:
        y = np.zeros(H, dtype=np.int64)
        y[H - 1] = int(x.sum()) // 2
        y[0] = int(x[0]) - int(y[H - 1])
        for j in range(1, H):
            y[j] = int(x[j]) + int(y[j - 1])
        x = y
        v += 1
        if v > 64:
            raise RuntimeError("valuation runaway")
    return v


def direct_big(N, T, k):
    half = N // 2
    acc = np.zeros(half, dtype=np.int64)
    for S in itertools.combinations(T, k):
        e = sum(S) % N
        if e < half:
            acc[e] += 1
        else:
            acc[e - half] -= 1
    return acc


def main():
    one = np.zeros(H, dtype=np.int64)
    one[0] = 1
    lam = one.copy()
    lam[1] -= 1
    power = one.copy()
    for r in range(0, 12):
        assert v_lambda(power) == r
        power = mul(lam, power)
    assert v_lambda(2 * one) == 8

    sets = []
    alphas = []
    for code in range(3**H):
        A = []
        x = code
        for p in range(H):
            d = x % 3
            x //= 3
            if d == 1:
                A.append(p)
            elif d == 2:
                A.append(p + H)
        sets.append(tuple(A))
        alphas.append(elem_seq(A))
    assert len(sets) == 6561

    # Representation agrees with subset sums on every set of size at most 4.
    checked = 0
    for A, seq in zip(sets, alphas):
        if len(A) > 4:
            continue
        for k in range(len(A) + 1):
            got = direct_big(M, A, k) if k else one.copy()
            assert np.array_equal(seq[k], got)
            checked += 1
    assert checked == sum(
        (n + 1) * (1 << n) * __import__("math").comb(H, n) for n in range(5)
    )

    eta = np.zeros(H, dtype=np.int64)
    eta[1] = 1
    Cs = []
    for A, seq in zip(sets, alphas):
        if len(A) != 3:
            continue
        beta = mul(eta, seq[2])
        gamma = mul(eta, seq[3])
        inv = tuple((-a) % M for a in A)
        psi = elem_seq(inv)[1]
        assert np.array_equal(beta, mul(gamma, psi))
        assert v_lambda(seq[1]) == 0
        assert v_lambda(beta) == 0
        assert v_lambda(gamma) == 0
        Cs.append((A, seq[1], beta, gamma))
    assert len(Cs) == 448

    gap_hist = {}
    both_parity = 0
    for seq in alphas:
        n = len(seq) - 1
        vs = [v_lambda(c) for c in seq]
        assert all(v is not None for v in vs)
        for k in range(2, n + 1):
            gap = vs[k] - vs[k - 2]
            gap_hist[gap] = gap_hist.get(gap, 0) + 1
        for k in range(3, n + 1):
            if vs[k] == vs[k - 2] and vs[k - 1] == vs[k - 3]:
                both_parity += 1
    assert gap_hist == {
        -6: 384,
        -4: 1440,
        -2: 4672,
        -1: 512,
        0: 14416,
        1: 512,
        2: 4672,
        4: 1440,
        6: 384,
    }
    assert both_parity == 5568

    betas = np.stack([c[2] for c in Cs])
    phis = np.stack([c[1] for c in Cs])
    gammas = np.stack([c[3] for c in Cs])
    buckets = {}
    joint = 0
    hits = {}
    zero = np.zeros(H, dtype=np.int64)
    for A, seq in zip(sets, alphas):
        n = len(A)

        def coeff(j, seq=seq, n=n):
            return seq[j] if 0 <= j <= n else zero

        for k in range(0, n + 4):
            Sk = coeff(k) + mul_batch(betas, coeff(k - 2))
            Tk = mul_batch(phis, coeff(k - 1)) + mul_batch(gammas, coeff(k - 3))
            sz = ~np.any(Sk, axis=1)
            tz = ~np.any(Tk, axis=1)
            joint += int(np.count_nonzero(sz & tz))
            if 3 <= k <= n:
                for i in np.where(sz ^ tz)[0]:
                    kind = "S" if sz[i] else "T"
                    buckets[(n, k, kind)] = buckets.get((n, k, kind), 0) + 1
                    hits.setdefault(A, []).append((kind, k, Cs[i][0]))
    assert joint == 0
    assert buckets == {(8, 7, "S"): 128, (8, 4, "T"): 128}
    assert len(hits) == 64
    for A, recs in hits.items():
        assert len(A) == 8
        s_sets = {C for kind, k, C in recs if kind == "S"}
        t_sets = {C for kind, k, C in recs if kind == "T"}
        assert s_sets == t_sets and len(s_sets) == 2
        c0, c1 = s_sets
        assert tuple(sorted((x + 8) % 16 for x in c0)) == tuple(sorted(c1))
        assert {k for kind, k, C in recs if kind == "S"} == {7}
        assert {k for kind, k, C in recs if kind == "T"} == {4}

    # Complete sections: one side of every antipodal pair.
    section_fail = 0
    for mask in range(1 << H):
        A = tuple(p + H if (mask >> p) & 1 else p for p in range(H))
        seq = elem_seq(A)
        assert len(seq) == 9
        for k in range(1, 16):
            acc = np.zeros(H, dtype=np.int64)
            for i in range(max(0, k - 8), min(k, 8) + 1):
                sign = -1 if (k - i) & 1 else 1
                acc += sign * mul(seq[i], seq[k - i])
            if np.any(acc):
                section_fail += 1
                break
        if not np.array_equal(mul(seq[8], seq[8]), -one):
            section_fail += 1
    assert section_fail == 0

    # Witness in mu_32: the interval section times C = {2, 12, 7}.
    A = tuple(range(8))
    C = (2, 12, 7)
    Aseq = elem_seq(A)
    Cseq = elem_seq(C)
    beta = mul(eta, Cseq[2])
    phi = Cseq[1]
    gamma = mul(eta, Cseq[3])
    evens = tuple(2 * a for a in A)
    odds = tuple(2 * c + 1 for c in C)
    T = tuple(sorted(evens + odds))
    assert T == (0, 2, 4, 5, 6, 8, 10, 12, 14, 15, 25)
    for k in range(0, 12):
        def ah(j, kseq=Aseq):
            return kseq[j] if 0 <= j <= 8 else zero

        U = ah(k) + mul(beta, ah(k - 2))
        V = mul(phi, ah(k - 1)) + mul(gamma, ah(k - 3))
        pred = np.zeros(16, dtype=np.int64)
        for i in range(H):
            pred[2 * i] += U[i]
            pred[2 * i + 1] += V[i]
        got = one_big(k) if k == 0 else direct_big(32, T, k)
        assert np.array_equal(pred, got)
        if k == 4:
            assert np.any(U) and not np.any(V)
        if k == 7:
            assert not np.any(U) and np.any(V)
        shifted = direct_big(32, tuple(sorted((t + 1) % 32 for t in T)), k)
        assert np.array_equal(shifted, mul32(pred, k))

    print("smooth_channel_three_term: PASS")


def one_big(k):
    out = np.zeros(16, dtype=np.int64)
    out[0] = 1
    return out


def mul32(b, k):
    """Multiply a Z[zeta_32] vector by zeta^k."""
    out = np.zeros(16, dtype=np.int64)
    for i, c in enumerate(b):
        if not c:
            continue
        p = i + k
        if p < 16:
            out[p] += c
        else:
            out[p - 16] -= c
    return out


if __name__ == "__main__":
    main()
