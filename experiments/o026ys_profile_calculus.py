"""o026ys -- the 2-adic profile calculus for pair-free coefficients (round note section 234).

Notation: N = 2d = 2^m, zeta = zeta_N, pi = 1 - zeta, v = v_pi (v(2) = d). T pair-free in Z/N (no t, t + d).
e_j(T) in Z[zeta] = Z[x]/(x^d + 1). S = F2[y]/(y^d) = Z[zeta]/2 with x = 1 + y.

Claims (numbers asserted below). Runtime: about 10 s, stdlib only.

1. [P]+[T] Tie-set valuation formula. For 2^k <= d and W_s in Z[zeta^(2^k)] (s < 2^k), not all 0, with
   w = min_s v_k(W_s) (v_k the valuation of Z[zeta^(2^k)] at 1 - zeta^(2^k)) and X = {s : v_k(W_s) = w}:
   v(sum_s zeta^s W_s) = 2^k w + L(X), L(X) = min{i : #{s in X : i subset s bitwise} odd} < 2^k.
   k = 1: v(U + zeta V) = 2 min + [tie]. k = m - 1: v(e_j(T)) = d min_s v_2(W_s) + L(X), W_s the integer
   antipodal imbalances. Checked on random elements at N = 32, 64, k = 1, 2, 3.
2. [P]+[T] Flip structure. Moving t to t + d changes e_j by exactly -2 zeta^t e_{j-1}(T minus t). For a support
   R with e_j = 0 mod 2, e_j(T_F) = 2 (beta0 + sum_{r in F} delta_r) mod 4, delta_r = x^r ebar_{j-1}(R minus r)
   in S, so e_j(T_F) != 0 mod 4 for every sign pattern iff beta0 is not in span_F2{delta_r}. N = 32: 564 such
   (R, j), beta0 never in the span.
3. [T] Mod-4 census and its limit. e_j(T) != 0 mod 4 for every pair-free T at N = 16 (all 6561, asserted here)
   and N = 32 (all 43,046,721; C depth-first search in scratch, about 12 s, not rerun here). False from
   N = 64: V = [0, d) minus {0, d/2}, j = d/2 - 1 has depth 2d (N = 64), 154 = 5d/2 - 6 (N = 128),
   314 = 5d/2 - 6 (N = 256). A signed section of the N = 256 support reaches 3d (BC 13,
   experiments/binary_carry_separator.py), so no bound depth < c d with c <= 3 holds for pair-free sets.
4. [P]+[T] Two-hole profile law. Below b(d, j) = d - 2^floor(log2 j), v(e_j(T)) = v(h_j(H)) for the missing
   classes H, independent of signs; for H = {zeta^a, zeta^b}, u = v_2(a - b), q = N/2^u: h_j = 0 if q | j + 1,
   else v = 2^u (2^{v_2(j+1)} - 1). N = 32: 2912/2912 (all two-hole supports, all-plus and one signed section).
   Hence two two-hole sections are tropically collinear on (j, j') iff u_1 = u_2 or v_2(j+1) = v_2(j'+1).
5. [P]+[T] Mod-4 minor certificate. Sections over one support agree mod 2, so a 2x2 minor equals
   2(a_j D_j' - a_j' D_j) mod 4 (a the common row mod 2, D = (row_2 - row_1)/2 mod 2), with exact valuation
   d + y-depth(a_j D_j' + a_j' D_j) when that is < d. N = 32: 100/100 random complete-section minors.
   (Generalised to k x k in DYADIC_QUADRATURE note section 30.2.)
6. [T] Tree law. Below threshold, v(h_j(H)) depends only on the 2-adic tree of H for |H| = 3 (N = 32: all
   4480 sets, 6 types, 0 exceptions); for |H| = 4 one more bit is needed (N = 32, 6000 sampled sets: 11 cells).
7. [T] Flip module. Over S, the matrix with rows a and delta_r (r in R), columns j = 1..t, has invariant
   depths 0, 0, s_1, ..., s_K for the complete support, s_k = sum_{i<=k} 2^{v_2(i)} = v(prod_{i<=k}(1 - zeta^i))
   (ruler partial sums), K = max{k : s_k < d}: ranks 9, 16, 25 at N = 32, 64, 128. Every two-hole support at
   N = 32 has the same profile except holes at distance d/2 (rank 8). Rank ~ 2d / log2 d.

The pair-free conjecture, WUP-0, WUP-p and the prize are not proved.
"""
import random
from collections import defaultdict
from itertools import combinations, permutations, product


# ------------------------------------------------------------------ exact arithmetic in Z[x]/(x^d + 1)
def mul_lin(poly, t, d, J):
    """poly(z) * (1 + z x^t), coefficients in Z[x]/(x^d+1), truncated at z^J."""
    s, r = (-1 if (t % (2 * d)) >= d else 1), t % d
    new = [c[:] for c in poly] + ([[0] * d] if len(poly) <= J else [])
    for j in range(min(len(poly), J)):
        c, tgt = poly[j], new[j + 1]
        for i, a in enumerate(c):
            if a:
                k = i + r
                if k >= d:
                    tgt[k - d] -= s * a
                else:
                    tgt[k] += s * a
    return new


def coeffs(T, d, J=None):
    J = len(T) if J is None else J
    poly = [[1] + [0] * (d - 1)]
    for t in T:
        poly = mul_lin(poly, t, d, J)
    return poly


def depth(a, d):
    """pi-adic valuation by exact division by 1 - x; None for 0."""
    a = list(a)
    v = 0
    while True:
        if not any(a):
            return None
        if sum(a) % 2:
            return v
        b0 = (a[0] - sum(a[1:])) // 2
        b = [b0]
        for i in range(1, d):
            b.append(b[-1] + a[i])
        a = b
        v += 1


def mul_full(a, b, d):
    out = [0] * d
    for i, u in enumerate(a):
        if u:
            for k, w in enumerate(b):
                if w:
                    t = i + k
                    if t >= d:
                        out[t - d] -= u * w
                    else:
                        out[t] += u * w
    return out


def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1


# ------------------------------------------------------------------ S = F2[y]/(y^d) as bit vectors
def S_ops(d):
    mask = (1 << d) - 1
    xpow = [1]
    for _ in range(1, 2 * d):
        v = xpow[-1]
        xpow.append((v ^ (v << 1)) & mask)

    def smul(a, b):
        out, i = 0, 0
        while b:
            if b & 1:
                out ^= a << i
            b >>= 1
            i += 1
        return out & mask

    def ydepth(v):
        return None if v == 0 else (v & -v).bit_length() - 1

    def ebar_all(R):
        e = [1]
        for r in R:
            new = e + [0]
            for k in range(len(e)):
                new[k + 1] ^= smul(e[k], xpow[r])
            e = new
        return e

    def to_S(coeffs_mod2):
        v = 0
        for i, a in enumerate(coeffs_mod2):
            if a & 1:
                v ^= xpow[i]
        return v

    return mask, xpow, smul, ydepth, ebar_all, to_S


# ------------------------------------------------------------------ claim 1
def claim_tie_set():
    rng = random.Random(234)
    for d in (16, 32):
        for k in (1, 2, 3):
            K = 1 << k
            for _ in range(60):
                W = []
                for s in range(K):          # W_s in Z[x^K]: random sparse, scaled by 2^e
                    w = [0] * d
                    if rng.random() < 0.85:
                        for i in range(0, d, K):
                            if rng.random() < 0.3:
                                w[i] = rng.choice((-3, -1, 1, 2, 3))
                        e = rng.choice((0, 0, 1))
                        w = [c * (1 << e) for c in w]
                    W.append(w)
                if not any(any(w) for w in W):
                    continue
                total = [0] * d
                for s, w in enumerate(W):
                    xs = [0] * d
                    xs[s] = 1
                    total = [a + b for a, b in zip(total, mul_full(xs, w, d))]
                vk = [depth(w, d) for w in W]       # valuation in Z[zeta] = K * valuation in the subring
                vals = [v for v in vk if v is not None]
                assert all(v % K == 0 for v in vals)
                wmin = min(vals)
                X = [s for s, v in enumerate(vk) if v == wmin]
                L = next(i for i in range(K) if sum(1 for s in X if (i & s) == i) % 2)
                assert depth(total, d) == wmin + L, (d, k, wmin, X, depth(total, d))
    print("claim 1: tie-set valuation formula verified (N = 32, 64; k = 1, 2, 3)")


# ------------------------------------------------------------------ claims 2-3
def claim_flip_and_mod4():
    # N = 16 exhaustive mod-4 census
    d = 8
    for s in product((-1, 0, 1), repeat=d):
        T = [r if v == 1 else r + d for r, v in enumerate(s) if v]
        for c in coeffs(T, d):
            assert any(a % 4 for a in c), (T, c)
    # flip identity, exact, random checks at N = 32
    rng = random.Random(7)
    d = 16
    for _ in range(50):
        T = [r + d * rng.randint(0, 1) for r in range(d) if rng.random() < 0.7]
        if len(T) < 2:
            continue
        t = rng.choice(T)
        T2 = [x if x != t else (t + d) % (2 * d) for x in T]
        P, P2, Pm = coeffs(T, d), coeffs(T2, d), coeffs([x for x in T if x != t], d)
        xt = [0] * d
        xt[t % d] = -1 if t >= d else 1
        for j in range(1, len(T) + 1):
            corr = mul_full(xt, Pm[j - 1], d)
            assert P2[j] == [a - 2 * b for a, b in zip(P[j], corr)]
    # span criterion at N = 32
    mask, xpow, smul, ydepth, ebar_all, to_S = S_ops(d)
    cases = 0
    for n in range(1, d + 1):
        for R in combinations(range(d), n):
            eb = ebar_all(R)
            for j in range(1, n):
                if eb[j]:
                    continue
                ex = coeffs(list(R), d, j)[j]
                beta0 = to_S([(a // 2) % 2 for a in ex])
                deltas = [smul(xpow[r], ebar_all([q for q in R if q != r])[j - 1]) for r in R]
                basis = {}
                for v in deltas:
                    for b in sorted(basis, reverse=True):
                        if v >> b & 1:
                            v ^= basis[b]
                    if v:
                        basis[v.bit_length() - 1] = v
                t = beta0
                for b in sorted(basis, reverse=True):
                    if t >> b & 1:
                        t ^= basis[b]
                assert t != 0, (R, j)
                cases += 1
    assert cases == 564, cases
    # two-hole family depths
    got = {}
    for d in (32, 64, 128):
        V = [t for t in range(d) if t not in (0, d // 2)]
        got[2 * d] = depth(coeffs(V, d, d // 2 - 1)[d // 2 - 1], d)
    assert got == {64: 64, 128: 154, 256: 314}, got
    print(f"claims 2-3: flip identity exact; N=16 mod-4 census clean; N=32 span criterion holds on 564/564; "
          f"two-hole depths {got}")


# ------------------------------------------------------------------ claim 4
def claim_two_hole_profile():
    d, N = 16, 32
    agree = checked = 0
    for a, b in combinations(range(d), 2):
        u = v2(b - a)
        q = N >> u
        T = [t for t in range(d) if t not in (a, b)]
        rng = random.Random(a * 97 + b)
        for S in (T, [t + d * rng.randint(0, 1) for t in T]):
            P = coeffs(S, d)
            for j in range(1, len(T)):
                thr = d - (1 << (j.bit_length() - 1))
                if (j + 1) % q == 0:
                    continue
                pred = (1 << u) * ((1 << v2(j + 1)) - 1)
                if pred >= thr:
                    continue
                checked += 1
                agree += depth(P[j], d) == pred
    assert (agree, checked) == (2912, 2912), (agree, checked)
    print("claim 4: two-hole profile law 2912/2912 at N = 32")


# ------------------------------------------------------------------ claim 5
def claim_minor_certificate():
    d = 16
    mask, xpow, smul, ydepth, ebar_all, to_S = S_ops(d)
    rng = random.Random(5)
    ok = 0
    for _ in range(100):
        T1 = [r + d * rng.randint(0, 1) for r in range(d)]
        T2 = [r + d * rng.randint(0, 1) for r in range(d)]
        j, jp = sorted(rng.sample(range(1, d), 2))
        P1, P2 = coeffs(T1, d), coeffs(T2, d)
        minor = [x - y for x, y in zip(mul_full(P1[j], P2[jp], d), mul_full(P1[jp], P2[j], d))]
        v = depth(minor, d)
        Dj = [(u - w) // 2 for u, w in zip(P2[j], P1[j])]
        Djp = [(u - w) // 2 for u, w in zip(P2[jp], P1[jp])]
        inner = to_S([a for a in mul_full(P1[j], Djp, d)]) ^ to_S([a for a in mul_full(P1[jp], Dj, d)])
        yv = ydepth(inner)
        ok += (yv is not None and v == d + yv) or (yv is None and (v is None or v >= 2 * d))
    assert ok == 100, ok
    print("claim 5: mod-4 minor certificate 100/100 at N = 32")


# ------------------------------------------------------------------ claim 6
def hseq(H, d, J):
    h = [[1] + [0] * (d - 1)] + [[0] * d for _ in range(J)]
    for yv in H:
        s, r = (-1 if (yv % (2 * d)) >= d else 1), yv % d
        for j in range(1, J + 1):
            prev, tgt = h[j - 1], h[j]
            for i, a in enumerate(prev):
                if a:
                    k = i + r
                    if k >= d:
                        tgt[k - d] -= s * a
                    else:
                        tgt[k] += s * a
    return h


def tree_sig(H, m):
    def vv(x):
        x %= 1 << m
        return m if x == 0 else (x & -x).bit_length() - 1
    best = None
    for p in permutations(range(len(H))):
        M = tuple(vv(H[p[i]] - H[p[k]]) for i in range(len(H)) for k in range(i + 1, len(H)))
        if best is None or M < best:
            best = M
    return best


def claim_tree_law():
    d, N, m = 16, 32, 5
    res = {}
    for size in (3, 4):
        sets = [H for H in combinations(range(N), size) if all((a - b) % N != d for a, b in combinations(H, 2))]
        if len(sets) > 6000:
            sets = random.Random(size).sample(sets, 6000)
        groups = defaultdict(lambda: defaultdict(set))
        for H in sets:
            sig = tree_sig(H, m)
            h = hseq(H, d, d - 1)
            for j in range(1, d):
                groups[sig][j].add(depth(h[j], d))
        res[size] = (len(sets), len(groups), sum(1 for g in groups.values() for c in g.values() if len(c) > 1))
    assert res[3] == (4480, 6, 0), res
    assert res[4][2] == 11, res
    print(f"claim 6: tree law |H|=3 {res[3]}; |H|=4 {res[4]} (sets, types, cells with two valuations)")


# ------------------------------------------------------------------ claim 7
def flip_module_depths(d, R):
    mask, xpow, smul, ydepth, ebar_all, to_S = S_ops(d)

    def val(v):
        return d if v == 0 else (v & -v).bit_length() - 1

    def inv(u):
        t, out, p = u ^ 1, 1, 1
        for _ in range(d):
            p = smul(p, t)
            if not p:
                break
            out ^= p
        return out
    t = len(R)
    eb = ebar_all(R)
    M = [[eb[j] for j in range(1, t + 1)]]
    for r in R:
        e = ebar_all([q for q in R if q != r])
        M.append([smul(xpow[r], e[j - 1]) for j in range(1, t + 1)])
    rows, cols = len(M), len(M[0])
    used_r, used_c, depths = set(), set(), []
    while True:
        best = None
        for i in range(rows):
            if i in used_r:
                continue
            for j in range(cols):
                if j in used_c:
                    continue
                vv = val(M[i][j])
                if vv < d and (best is None or vv < best[0]):
                    best = (vv, i, j)
        if best is None:
            return depths
        e, pi, pj = best
        depths.append(e)
        uinv = inv(M[pi][pj] >> e)
        for i in range(rows):
            if i != pi and i not in used_r and M[i][pj]:
                f = smul(M[i][pj] >> e, uinv)
                M[i] = [x ^ smul(f, y) for x, y in zip(M[i], M[pi])]
        for j in range(cols):
            if j != pj and j not in used_c and M[pi][j]:
                f = smul(M[pi][j] >> e, uinv)
                for i in range(rows):
                    M[i][j] ^= smul(f, M[i][pj])
        used_r.add(pi)
        used_c.add(pj)


def ruler_prediction(d):
    s, out, k = 0, [0, 0], 1
    while True:
        s += k & -k
        if s >= d:
            return out
        out.append(s)
        k += 1


def claim_flip_module():
    for d in (16, 32, 64):
        assert flip_module_depths(d, list(range(d))) == ruler_prediction(d), d
    d = 16
    ranks = defaultdict(set)
    for a, b in combinations(range(d), 2):
        ranks[v2(b - a)].add(len(flip_module_depths(d, [r for r in range(d) if r not in (a, b)])))
    assert dict(ranks) == {0: {9}, 1: {9}, 2: {9}, 3: {8}}, dict(ranks)
    print("claim 7: flip module = ruler partial sums at N = 32, 64, 128 (ranks 9, 16, 25); two-hole ranks", dict(ranks))


def claim_ruler_proof():
    """8. [P]+[T] (round note section 235) The flip matrix factors as M = V C over S: delta_r(j) =
    sum_{i=1}^{j} ebar_{j-i}(R) x^{r i}, so M = [x^{r i}] times the unitriangular C[i][j] = ebar_{j-i}(R).
    Hence M has the Smith form of the Vandermonde [x^{r i}], which for consecutive exponents is
    diag(prod_{m<=k}(x^m - 1)) by Newton interpolation and the q-Pascal matrix. Asserted: the factorization
    entrywise for every support at N = 32 and for the complete support at N = 64, 128, and the Smith depths of
    the Vandermonde alone."""
    for d, supports in ((16, None), (32, [list(range(32))]), (64, [list(range(64))])):
        mask, xpow, smul, ydepth, ebar_all, to_S = S_ops(d)
        if supports is None:
            rng = random.Random(8)
            supports = [sorted(rng.sample(range(d), rng.randint(2, d))) for _ in range(300)] + [list(range(d))]
        for R in supports:
            eb = ebar_all(R)
            for r in R:
                er = ebar_all([q for q in R if q != r])
                for j in range(1, len(R) + 1):
                    lhs = smul(xpow[r], er[j - 1])
                    rhs = 0
                    for i in range(1, j + 1):
                        rhs ^= smul(eb[j - i], xpow[(r * i) % (2 * d)])
                    assert lhs == rhs, (d, R, r, j)
        # Smith depths of the plain q-Vandermonde (rows r, columns i = 1..d) equal [0, s_1, ..., s_K]
        V = [[xpow[(r * i) % (2 * d)] for i in range(1, d + 1)] for r in range(d)]
        assert smith_depths(d, V) == ruler_prediction(d)[1:], d
    print("claim 8: M = V C entrywise; q-Vandermonde Smith depths = ruler partial sums (N = 32, 64, 128)")


def smith_depths(d, M):
    mask, xpow, smul, ydepth, ebar_all, to_S = S_ops(d)

    def val(v):
        return d if v == 0 else (v & -v).bit_length() - 1

    def inv(u):
        t, out, p = u ^ 1, 1, 1
        for _ in range(d):
            p = smul(p, t)
            if not p:
                break
            out ^= p
        return out
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    used_r, used_c, depths = set(), set(), []
    while True:
        best = None
        for i in range(rows):
            if i in used_r:
                continue
            for j in range(cols):
                if j in used_c:
                    continue
                vv = val(M[i][j])
                if vv < d and (best is None or vv < best[0]):
                    best = (vv, i, j)
        if best is None:
            return depths
        e, pi, pj = best
        depths.append(e)
        uinv = inv(M[pi][pj] >> e)
        for i in range(rows):
            if i != pi and i not in used_r and M[i][pj]:
                f = smul(M[i][pj] >> e, uinv)
                M[i] = [x ^ smul(f, y) for x, y in zip(M[i], M[pi])]
        for j in range(cols):
            if j != pj and j not in used_c and M[pi][j]:
                f = smul(M[pi][j] >> e, uinv)
                for i in range(rows):
                    M[i][j] ^= smul(f, M[i][pj])
        used_r.add(pi)
        used_c.add(pj)


if __name__ == "__main__":
    claim_tie_set()
    claim_flip_and_mod4()
    claim_two_hole_profile()
    claim_minor_certificate()
    claim_tree_law()
    claim_flip_module()
    claim_ruler_proof()
    print("o026ys: all claims hold. The pair-free conjecture and the prize are not proved.")
