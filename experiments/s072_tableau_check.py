#!/usr/bin/env python3
"""S072/S074 owed assert: the stabilizer tableau of the spin state.

Per lemma-scope state Z at conductor H: K = ker A' (index words on the n points),
m_i = number of middle-band triples through index i, winding weight
W(k) = sum_{i in k} m_i (integer; the diagonal form -- S068), q = W mod 4,
rho_i = m_i mod 2.  Claim (S072 PQ-3): |psi_Z> = sum_{k in K} i^{q(k)} |k> is
stabilized by g_a = i^{alpha(a)} X(a) Z(rho AND a), alpha(a) = -q(a) - 2<rho,a>,
for a in a basis of K, together with Z(d) for d in K-perp.

Zero-failure checks:
 (a) polarization: W(k xor k') = W(k) + W(k') - 2 W(k and k')  [S066 law, diagonal form]
 (b) mod-2 diagonal: W(x) == <rho, x> mod 2; and b(k,k') = W(k and k') mod 2 == par(rho&k, k')
 (c) q(J) == 3 * #mid mod 4 for J = all-ones (the S067 axis input, definition pin)
 (d) tableau phase: for a in K-basis, c = rho & a: for ALL enumerated k in K,
     q(k xor a) + 2*par(c, k xor a) + alpha(a) == q(k)  (mod 4)
     -- coefficient-wise g_a |psi> = |psi>.
 (e) involution: 2*alpha(a) + 2*par(rho, a) == 0 mod 4  (g_a^2 = +I)
 (f) commutation: par(rho & a, a') == par(rho & a', a) on basis pairs (abelian group)
 (g) Z(K-perp): perp basis annihilates every enumerated k in K.
"""
import random
from collections import defaultdict

exec(open("experiments/s052_gap_coordinates.py").read().split("tally = ")[0])
import itertools as it


def par(a, b):
    return bin(a & b).count("1") & 1


def perp_of(vecs, m):
    basis = []
    for v0 in vecs:
        v = v0
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    for i in range(len(basis) - 1, -1, -1):
        p = 1 << (basis[i].bit_length() - 1)
        for j in range(i):
            if basis[j] & p:
                basis[j] ^= basis[i]
    pivs = [b.bit_length() - 1 for b in basis]
    pivset = set(pivs)
    out = []
    for j in range(m):
        if j in pivset:
            continue
        lam = 1 << j
        for b, pj in zip(basis, pivs):
            if (b >> j) & 1:
                lam ^= 1 << pj
        out.append(lam)
    return out


random.seed(72)
cnt = defaultdict(int)
for H, Z in state_iter():
    cols, R, Q1, c = bands(Z, H)
    if any(x % 2 for x in c):
        continue
    bP = span_basis(cols)
    if not in_span(bP, Q1):
        continue
    n = len(Z)
    # middle-band incidence counts (integer) per index
    m_cnt = [0] * n
    nmid = 0
    for (i, j, l) in it.combinations(range(n), 3):
        if (Z[i] + Z[j] + Z[l]) // H == 1:
            nmid += 1
            m_cnt[i] += 1
            m_cnt[j] += 1
            m_cnt[l] += 1
    rho = 0
    for i in range(n):
        if m_cnt[i] & 1:
            rho |= 1 << i

    def W(k):
        s = 0
        for i in range(n):
            if (k >> i) & 1:
                s += m_cnt[i]
        return s

    q = lambda k: W(k) & 3
    J = (1 << n) - 1
    assert q(J) == (3 * nmid) & 3, ("c-axis", H, Z)

    kern = span_basis(kernel_basis(cols, n))
    if not kern:
        continue
    cnt["states"] += 1
    cnt[f"H={H} states"] += 1
    # enumerate K (capped)
    if len(kern) <= 12:
        pop = [0]
        for bits in range(1, 1 << len(kern)):
            v = 0
            for idx in range(len(kern)):
                if (bits >> idx) & 1:
                    v ^= kern[idx]
            pop.append(v)
    else:
        pop = [0] + kern[:]
        for _ in range(4096):
            v = 0
            for b in kern:
                if random.getrandbits(1):
                    v ^= b
            pop.append(v)
    # (a),(b) on sampled pairs
    for _ in range(60):
        k1 = random.choice(pop)
        k2 = random.choice(pop)
        assert W(k1 ^ k2) == W(k1) + W(k2) - 2 * W(k1 & k2), ("a-polar", H, Z)
        assert (W(k1 & k2) & 1) == par(rho & k1, k2), ("b-diag", H, Z)
        assert (W(k1) & 1) == par(rho, k1), ("b-mod2", H, Z)
    # (d),(e) tableau
    for a in kern:
        cA = rho & a
        alpha = (-q(a) - 2 * par(rho, a)) & 3
        assert (2 * alpha + 2 * par(rho, a)) & 3 == 0, ("e-involution", H, Z)
        for k in pop:
            lhs = (q(k ^ a) + 2 * par(cA, k ^ a) + alpha) & 3
            assert lhs == q(k), ("d-phase", H, Z, a, k)
        cnt["generators checked"] += 1
    # (f) commutation on basis pairs
    for a in kern:
        for a2 in kern:
            assert par(rho & a, a2) == par(rho & a2, a), ("f-commute", H, Z)
    # (g) Z(K-perp)
    for d in perp_of(kern, n):
        for k in pop[: min(len(pop), 200)]:
            assert par(d, k) == 0, ("g-perp", H, Z)
    cnt["kernel vectors phase-checked"] += len(pop) * len(kern)

print("tableau check:", dict(cnt))
print("ALL ASSERTS PASSED")
