"""o026nu -- the answer-point rung, in binary: the two-term pencil at rung a = 2M on coset unions, its certificates as subset sums of roots
of unity read on the bit matrix, the fold-invariance of the extremal patterns (they are the index sets fixed by their low bits), the FRI
fold of a pencil word staying a pencil word one rung down, and the core certificate at the budget horizon n = 128 with the maximal chiral
configuration (framework section 207).

Binary means: every ring element is an integer vector in Z[x]/(x^n + 1) = Z[zeta_2n] (the wound counts), the fold mu_2n -> mu_n drops the top
bit of every index (a -> a_lo - a_hi on the vector), the depth is Theorem C's Pascal transform (o026gi's Cyc.val: v = n * v2(c_j) + j minimised
over the binomial moments c_j), and the carry-free layer is F2[pi]/pi^M with x = 1 + pi, x^k = prod over bits of k of (1 + pi^(2^i)).

Claims.
  (1) [P] (section 115 of the round note, recomputed in binary).  RS[mu_n, k], rung a = 2M, T a union of cosets of mu_M, Y the base set of
          representatives in mu_(n/M).  The syndrome rows of the line c1 = x^(k+M) - x^(n-M), c2 = x^k vanish on T iff zeta^(sum T) = (-1)^t,
          and the certificate is gamma = -(-1)^M e_M(T) = e_1(Y), a subset sum of roots of unity in Z[zeta_(n/M)].  Checked in
          Z[zeta_64] (n = 64, M = 4, a = 8, k = 32; and M = 8, a = 16) on 100 random coset unions (M = 4) and all 28 (M = 8): pierced iff the sign condition.
  (2) [P] in bits: a coset union of mu_M in mu_n is an index set determined by its low log2(n/M) bits, so the fold (drop the top bit) maps it
          onto a coset union of mu_(M/2) in mu_(n/2) of half the size; the agreement set folds the same way, and the rung halves: a = 2M -> M.
          The pencil word folds to a pencil word of the same two-term shape (checked over F_65537 with the fri.rs rule: the folded word is
          c1' + gamma' c2' agreeing with a codeword of degree < k/2 on exactly k/2 + M points, for every challenge).  So the extremal attack
          patterns of the answer point are the fold-invariant harmonic combs of section 206, and an attack at rung 2M is one at every rung
          below it along the whole tower.
  (3) [T] the certificate's 2-adic depth is the Pascal row of Y: v(gamma) = n v2(content) + (x+1)-order of the parity polynomial of Y
          (Theorem C), computed for every Y at n = 64, M = 4 (|Y| = 2 .. 14): distinct certificates = Lam--Leung's distinct subset sums; the
          depth distribution and the maximal depth are recorded.
  (4) [T] the core at the budget horizon: n = 128 (conductor 256), the maximal chiral configurations (N = 31 of the 32 chiral classes mod 128,
          and N = 29, 27): v(G) by Cyc(128), the carry-free order j0 in F2[pi], the floor 4N + n + E_min; the twist-free law v(G) = n + j0 holds
          on every sample, with the excess recorded; the fold to 64 leaves at most 32 - N survivors (one for N = 31, at most three for N = 29),
          fewer than five, so the folded certificate is zero: at the horizon's top the whole chain is one step and the depth is decided at
          birth, every such configuration being a seed.
Runtime: about 2 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


# ---------------------------------------------------------------- claim 1: the pencil in Z[zeta_n]
def esym_ring(C, vals, r):
    e = [C.mono(0)] + [[0] * C.n for _ in range(r)]
    for v in vals:
        for j in range(r, 0, -1):
            e[j] = C.add(e[j], C.mul(v, e[j - 1]))
    return e


def claim_1(rng):
    n, k = 64, 32
    C = Cyc(n // 2)  # Z[x]/(x^32 + 1) = Z[zeta_64]; the point zeta_64^i is C.mono(i)
    zero = [0] * C.n
    for M in (4, 8):
        a = 2 * M
        t = n - k - a
        base = n // M  # mu_(n/M) has n/M points; cosets of mu_M are indexed by residues mod n/M
        assert t % M == 0
        count = Counter()
        allY = list(itertools.combinations(range(base), t // M))
        Ys = allY if len(allY) <= 100 else rng.sample(allY, 100)
        for Y in Ys:
            T = [y + base * j for y in Y for j in range(M)]  # the coset union: indices = y mod n/M (low bits fixed)
            e = esym_ring(C, [C.mono(i) for i in T], t)
            # c1 = x^(k+M) - x^(n-M): coefficients c_(k+M) = 1, c_(n-M) = -1; c2 = x^k.
            # row r: s_r = sum_i (-1)^i e_i c_(k+a-1-r+i)  with c the word's coefficients; gamma enters only through c_k in the last row.
            def coeff(m):
                return (1 if m == k + M else 0) - (1 if m == n - M else 0)
            upper_zero = True
            for r in range(a - 1):
                s = zero
                for i in range(t + 1):
                    c = coeff(k + a - 1 - r + i)
                    if c:
                        s = C.add(s, C.scal((-1) ** i * c, e[i]))
                if s != zero:
                    upper_zero = False
                    break
            sign = C.mono(sum(T))
            cond = sign == C.scal((-1) ** t, C.mono(0))  # zeta^(sum T) = -eps (-1)^t with eps = -1
            assert upper_zero == cond, (M, Y)
            if upper_zero:
                # last row: gamma + sum_i (-1)^i e_i c_(k+i) = gamma + (-1)^M e_M(T) (the only hit is i = M, c_(k+M) = 1)
                last = zero
                for i in range(t + 1):
                    c = coeff(k + i)
                    if c:
                        last = C.add(last, C.scal((-1) ** i * c, e[i]))
                gamma = C.scal(-1, last)
                e1Y = esym_ring(C, [C.mono(M * y) for y in Y], 1)[1]  # zeta_(n/M)^y = zeta_n^(My)
                assert gamma == e1Y, (M, Y)  # e_M(T) = -(-1)^M e_1(Y) for a coset union, so gamma = e_1(Y)
                count[tuple(gamma)] += 1
        print(f"claim 1: n = {n}, k = {k}, M = {M}, rung a = {a}: pierced <=> sign condition on {len(Ys)} of C({base},{t // M}) coset unions; "
              f"{sum(count.values())} pierced, {len(count)} distinct certificates = subset sums of mu_{base} (3^{base//2}/{base} = {3 ** (base // 2) / base:.0f})")


# ---------------------------------------------------------------- claim 2: bits and the fold
P = 65537


def inv(a):
    return pow(a, P - 2, P)


def root(logm):
    g = 3
    assert pow(g, (P - 1) // 2, P) != 1
    return pow(g, (P - 1) >> logm, P)


def fold_fp(layer, gamma, logm):
    m, w, half, i2 = 1 << logm, root(logm), 1 << (logm - 1), inv(2)
    return [((layer[i] + layer[i + half]) * i2 + gamma * (layer[i] - layer[i + half]) * i2 * inv(pow(w, i, P))) % P for i in range(half)]


def evaluate_fp(coeffs, logm):
    m, w = 1 << logm, root(logm)
    return [sum(c * pow(w, i * j, P) for j, c in enumerate(coeffs) if c) % P for i in range(m)]


def interpolate_fp(xs, ys):
    k = len(xs)
    coeffs = [0] * k
    for i in range(k):
        num, den = [1], 1
        for j in range(k):
            if j != i:
                new = [0] * (len(num) + 1)
                for d, c in enumerate(num):
                    new[d] = (new[d] - xs[j] * c) % P
                    new[d + 1] = (new[d + 1] + c) % P
                num, den = new, den * (xs[i] - xs[j]) % P
        s = ys[i] * inv(den) % P
        for d in range(k):
            coeffs[d] = (coeffs[d] + s * num[d]) % P
    return coeffs


def agreement(word, logm, degree, K):
    """does `word` agree with some polynomial of degree < `degree` on the whole index set K (|K| >= degree)?  Interpolate on the first
    `degree` points of K and check the rest; return the agreement count on all of mu_m of that polynomial."""
    m, w = 1 << logm, root(logm)
    xs = [pow(w, i, P) for i in range(m)]
    K = sorted(K)
    coeffs = interpolate_fp([xs[i] for i in K[:degree]], [word[i] for i in K[:degree]])
    vals = evaluate_fp(coeffs, logm)
    return sum(1 for i in range(m) if vals[i] == word[i]), all(vals[i] == word[i] for i in K)


def claim_2(rng):
    logn, n, k, M = 6, 64, 32, 4
    a, t, base = 2 * M, n - 32 - 8, 16
    w = root(logn)
    # a pierced coset union and its pencil word over F_p (the certificate gamma computed in F_p: -(-1)^M e_1(Y))
    hits = 0
    for Y in itertools.combinations(range(base), t // M):
        T = sorted(y + base * j for y in Y for j in range(M))
        if pow(w, sum(T), P) != (P - 1 if t % 2 else 1):
            continue
        hits += 1
        gamma = sum(pow(w, M * y, P) for y in Y) % P
        coeffs = [0] * n
        coeffs[k + M] = 1
        coeffs[n - M] = (coeffs[n - M] - 1) % P
        coeffs[k] = (coeffs[k] + gamma) % P
        word = evaluate_fp(coeffs, logn)
        K = [i for i in range(n) if i not in T]
        agree, onK = agreement(word, logn, k, K)
        assert onK and agree == k + a, (Y, agree)                      # the word is at rung a: agreement k + a, no more
        # bits: T is determined by its low log2(base) = 4 bits; the fold drops the top bit
        assert all(i % base in Y for i in T) and all(i // base in range(M) for i in T)
        T1 = sorted({i % (n // 2) for i in T})
        assert len(T1) == t // 2 and T1 == sorted(y + base * j for y in Y for j in range(M // 2))  # a coset union of mu_(M/2)
        K1 = [i for i in range(n // 2) if i not in T1]
        for _ in range(3):
            g1 = rng.randrange(P)
            w1 = fold_fp(word, g1, logn)
            agree1, onK1 = agreement(w1, logn - 1, k // 2, K1)
            assert onK1 and agree1 == k // 2 + M, (Y, g1, agree1)        # rung a/2 = M on mu_32, for every challenge
            # and the folded word is again a two-term pencil word: spectrum supported on {k/2, k/2 + M/2, n/2 - M/2}
            spec = interpolate_fp([pow(root(logn - 1), i, P) for i in range(n // 2)], w1)
            support = {j for j, c in enumerate(spec) if c}
            assert support <= {k // 2, k // 2 + M // 2, n // 2 - M // 2}, (Y, support)
        if hits >= 12:
            break
    print(f"claim 2: pencil words at rung {a} on mu_{n} fold, under every challenge, to two-term pencil words at rung {M} on mu_{n // 2}; "
          f"T = indices with fixed low 4 bits, fold = drop the top bit")


# ---------------------------------------------------------------- claim 3: the certificate's depth is the Pascal row of Y
def claim_3():
    n, M = 64, 4
    base = n // M  # 16: certificates are subset sums of mu_16 = Z[zeta_16] = Z[x]/(x^8 + 1)
    C = Cyc(8)
    depths = Counter()
    distinct = set()
    for size in range(1, base):
        for Y in itertools.combinations(range(base), size):
            s = [0] * 8
            for y in Y:
                s = C.add(s, C.mono(y))
            distinct.add(tuple(s))
            v = C.val(s)
            depths[(size, v if v is not None else "zero")] += 1
    maxfinite = max(v for (_, v) in depths if v != "zero")
    zeros = sum(c for (_, v), c in depths.items() if v == "zero")
    print(f"claim 3: subset sums of mu_16 in binary: {len(distinct)} distinct nonzero-or-zero values (Lam-Leung 3^8 = {3 ** 8} with the empty set); "
          f"{zeros} subsets sum to 0 (antipodal unions), maximal finite depth {maxfinite} in units v(1 - zeta_16) = 1 (one turn = 8)")
    assert len(distinct) == 3 ** 8 - 1 + 1  # all nonempty subsets, plus the zero value already among them; Lam-Leung count of sums incl. empty = 3^8
    assert maxfinite < 3 * 8


# ---------------------------------------------------------------- claim 4: the core at the budget horizon
def carry_free_order(ks, M):
    """j0 = ord_pi of Psi mod 2 along the ray, via sum_a x_a^-1 d_a(q1 q2) in F2[pi]/pi^M (section 204)."""
    mask = (1 << M) - 1

    def clmul(a, b):
        r = 0
        while b:
            lsb = b & -b
            r ^= (a << (lsb.bit_length() - 1)) & mask
            b ^= lsb
        return r

    def xk(k):  # (1 + pi)^k mod 2, truncated
        r, i = 1, 0
        while (1 << i) <= k:
            if k >> i & 1:
                r = clmul(r, (1 | (1 << (1 << i))) & mask)
            i += 1
        return r

    def xinv(k):  # (1 + pi)^(-k) = (1 + pi)^(2^L - k) for 2^L > k, M
        L = 1
        while (1 << L) <= max(k, M):
            L += 1
        return xk((1 << L) - k)

    N = len(ks)
    etas = [xk(k) ^ xinv(k) for k in ks]

    def esym(vals, r):
        e = [1] + [0] * r
        for v in vals:
            for j in range(r, 0, -1):
                e[j] ^= clmul(v, e[j - 1])
        return e

    e = esym(etas, N)
    q1, q2 = clmul(e[1], e[N - 1]) ^ e[N], clmul(e[3], e[N - 1]) ^ clmul(e[2], e[N])
    out = 0
    for a in range(N):
        f = esym([x for i, x in enumerate(etas) if i != a], N - 1)
        dq1 = e[N - 1] ^ clmul(e[1], f[N - 2]) ^ f[N - 1]
        dq2 = clmul(f[2], e[N - 1]) ^ clmul(e[3], f[N - 2]) ^ clmul(f[1], e[N]) ^ clmul(e[2], f[N - 1])
        out ^= clmul(xinv(ks[a]), clmul(q2, dq1) ^ clmul(q1, dq2))
    return (out & -out).bit_length() - 1 if out else None


def claim_4(rng):
    n = 128
    C = Cyc(n)
    classes = list(range(1, 2 * n, 4))  # 64 chiral classes mod 256; distinct mod 128 means at most one of k, k + 128
    rows = []
    for N in (31, 29, 27):
        for _ in range(2):
            picks = rng.sample(range(32), N)
            ks = sorted(classes[c] + 128 * rng.randint(0, 1) for c in picks)  # one representative per chiral class mod 128, random lift
            assert len({k % n for k in ks}) == N
            vG = C.val(C.G([k % (2 * n) for k in ks]))
            j0 = carry_free_order(ks, 1600)
            Emin = min(sum(2 ** v2(a - b) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(ks, 5))
            floor = 4 * N + n + Emin
            assert vG is not None and vG >= floor and j0 is not None
            assert vG == n + j0, (N, ks, vG, j0)                           # the twist-free law at the horizon's top
            survivors = Counter(k % (n // 2) for k in ks)
            lone = sum(1 for c in survivors.values() if c == 1)
            assert lone <= 32 - N and lone <= 3 + 2 * (N <= 27)           # 16 residues mod 64: at most 32 - N survivors; N >= 29 dies at once
            rows.append((N, vG, j0, Emin, vG - floor, lone))
    print("claim 4: n = 128, maximal chiral configurations: (N, v(G), j0, E_min, excess, survivors at 64) =", rows)


if __name__ == "__main__":
    rng = random.Random(207)
    claim_1(rng)
    claim_2(rng)
    claim_3()
    claim_4(rng)
    print("o026nu: all claims hold. The prize is not proved.")
