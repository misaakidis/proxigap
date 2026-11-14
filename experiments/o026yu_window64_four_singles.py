"""o026yu -- N = 64, four singles: odd codimension-three windows reduce to two-column minors of the pair set at
level 32, which never vanish on pair-free sets; every zero needs antipodal pairs one level down (round note 237).

Setting: 30-subsets T of mu_64 (t = 30), window e_15. T = S u {u, u+32 : u in U}: four singles S (pair-free,
classes disjoint from U) and 13 pairs whose squares form U subset mu_32. q_k = (-1)^k e_k(U).

Claims. Runtime of this harness: about 1 s, stdlib only.
1. [P]+[T] Descent (dyadic note 32.1): e_{2k+1}(T) = e_1(S) q_k + e_3(S) q_{k-1}. Checked exactly on random T.
2. [P] Reduction: for the window (e_15, e_{2m+1}, e_{29-2m}) (codimension three by reciprocity), a zero with
   q_6 != 0 needs D_m(U) = q_7 q_{m-1} - q_m q_6 = 0 and e_3(S)/e_1(S) = -q_7/q_6; otherwise q_6 = q_7 = 0.
   m = 0 has no zeros (e_1(T) = e_1(S) != 0).
3. [T] Census (experiments/o026yu_window64_census.c, run 2026-11-14, about 20 min, all 347 373 600 sets U and
   all 575 360 pair-free 4-sets S, modulo P = 2305843009213692737 with zeta_64 -> 472627668455216993):
   - pair-free U: D_m(U) != 0 for every m = 1..6 and no double gap (a nonzero residue is a nonzero algebraic
     integer, so this is exact in characteristic 0);
   - U with level-32 pairs: double gaps 173 088; D_m = 0 for 152 320 (m = 1), 1 194 240 (m = 3), 152 320 (m = 5),
     none for m = 2, 4, 6;
   - matches with S (pairs (U, S)): m = 1 and m = 5: 4 083 712 one-parity S + 3 662 848 mixed S;
     m = 3: 11 009 024 one-parity + 8 735 744 mixed; m = 2, 4, 6: none;
   - 120 sampled matches verified exactly in Z[zeta_64] (all zero).
   The counts are counts modulo P, hence upper bounds for the characteristic-0 counts. A second run modulo
   P' = 2305843009213692097 (zeta_64 -> 143180300729964007) gave identical counts on every line, so they are exact
   unless the same accident occurs at both primes.
   This harness re-checks a random sample of 2000 pair-free U exactly, and the example zeros below.
4. [T] Example: U = {0,1,2,3,4,5,6,8,9,16,17,20,24} (level-32 pairs {0,16},{1,17},{4,20},{8,24}) has D_3(U) = 0, and
   with S = {7,11,31,51} (or {31,39,43,51}, {7,11,19,63}, {19,39,43,63}) gives e_15 = e_7 = e_23 = 0 exactly.

The prize is not proved.
"""
import random

D64, D32 = 32, 16


def coeffs(T, d, J):
    poly = [[1] + [0] * (d - 1)]
    for t in T:
        s, r = (-1 if (t % (2 * d)) >= d else 1), t % d
        new = [c[:] for c in poly] + ([[0] * d] if len(poly) <= J else [])
        for k in range(min(len(poly), J)):
            c, tgt = poly[k], new[k + 1]
            for i, a in enumerate(c):
                if a:
                    kk = i + r
                    if kk >= d:
                        tgt[kk - d] -= s * a
                    else:
                        tgt[kk] += s * a
        poly = new
    return poly


def mul(a, b, d):
    out = [0] * d
    for i, u in enumerate(a):
        if u:
            for k, w in enumerate(b):
                if w:
                    tt = i + k
                    if tt >= d:
                        out[tt - d] -= u * w
                    else:
                        out[tt] += u * w
    return out


def embed32_to_64(v):
    """element of Z[zeta_32] (basis zeta_32^i, i < 16) -> Z[zeta_64] (zeta_32 = zeta_64^2)."""
    out = [0] * D64
    for i, a in enumerate(v):
        out[2 * i] += a
    return out


def q_seq(U, J):
    E = coeffs(U, D32, J)
    E = E + [[0] * D32 for _ in range(J + 1 - len(E))]      # e_k(U) = 0 for k > |U|
    return [[(-1) ** k * a for a in E[k]] for k in range(J + 1)]


def claim_descent():
    rng = random.Random(237)
    for _ in range(12):
        classes = rng.sample(range(32), 17)
        S = [c + 32 * rng.randint(0, 1) for c in classes[:4]]
        U = classes[4:]
        T = S + U + [u + 32 for u in U]
        P = coeffs(T, D64, 30)
        ES = coeffs(S, D64, 4)
        q = q_seq(U, 14)
        for k in range(15):
            lhs = P[2 * k + 1]
            rhs = mul(ES[1], embed32_to_64(q[k]), D64)
            if k >= 1:
                rhs = [x + y for x, y in zip(rhs, mul(ES[3], embed32_to_64(q[k - 1]), D64))]
            assert lhs == rhs, k
    print("claim 1: descent identity e_{2k+1}(T) = e_1(S) q_k + e_3(S) q_{k-1} exact on 12 random T")


def claim_pairfree_sample():
    rng = random.Random(64)
    n = 0
    while n < 2000:
        classes = rng.sample(range(16), 13)
        U = [c + 16 * rng.randint(0, 1) for c in classes]       # pair-free at level 32
        q = q_seq(U, 7)
        assert any(q[6]) or any(q[7])                            # no double gap
        for m in range(1, 7):
            D = [x - y for x, y in zip(mul(q[7], q[m - 1], D32), mul(q[m], q[6], D32))]
            assert any(D), (U, m)
        n += 1
    print("claim 3 (re-check): 2000 random pair-free 13-subsets of mu_32: D_m != 0 for m = 1..6, no double gap")


def claim_examples():
    U = [0, 1, 2, 3, 4, 5, 6, 8, 9, 16, 17, 20, 24]
    q = q_seq(U, 7)
    D3 = [x - y for x, y in zip(mul(q[7], q[2], D32), mul(q[3], q[6], D32))]
    assert not any(D3) and any(q[6])
    for S in ([7, 11, 31, 51], [31, 39, 43, 51], [7, 11, 19, 63], [19, 39, 43, 63]):
        T = S + U + [u + 32 for u in U]
        P = coeffs(T, D64, 30)
        assert not any(P[15]) and not any(P[7]) and not any(P[23])
    print("claim 4: example U has D_3 = 0; four S give e_15 = e_7 = e_23 = 0 exactly")


if __name__ == "__main__":
    claim_descent()
    claim_pairfree_sample()
    claim_examples()
    print("o026yu: all claims hold. The prize is not proved.")
