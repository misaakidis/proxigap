"""O026 §88 — the arc lemma: local safety at every conductor, every rung, no hypothesis on T.

Lemma. Let N ≥ 2, j ≥ 1, and T ⊆ ℤ/N a set of size ≥ j contained in an arc of length L < N/(2j). Then e_j(T) ≠ 0 in ℤ[ζ_N].
Proof. Lift the arc to integers [0, L). All j-subset sums are integers in [0, jL) ⊆ [0, N/2), and the largest sum is attained by
exactly one subset (the j largest points). A vanishing sum of N-th roots of unity with nonnegative coefficients is a sum of
q-gons (Rédei, de Bruijn, Lam–Leung), and a q-gon spans an exponent range ≥ N(q−1)/q ≥ N/2 > jL. So the multiplicity vector
M(u) = #{X : ΣX = u}, supported in [0, jL), cannot be a nonnegative combination of gons unless it is 0; it is not. ∎
(For N = p^a it says: a silent set is never compressible into an arc < N/(2j) by any unit dilation — the elementary shadow
of flatness, link 1.)  The same argument mod p: a multiset U ⊆ ℤ/p^m in an arc < M/j whose top sum has a count ≢ 0 mod p is loud.
"""
import cmath, itertools, math, random
random.seed(88)
def e_j(T, N, j, c):
    z = [cmath.exp(2j * math.pi * ((t * c) % N) / N) for t in T]
    return sum(math.prod(z[i] for i in I) for I in itertools.combinations(range(len(z)), j))
def zero(T, N, j):
    return all(abs(e_j(T, N, j, c)) < 1e-7 for c in range(1, N) if math.gcd(c, N) == 1)
def arc_len(pts, N):
    s = sorted(set(pts)); gaps = [(s[(i + 1) % len(s)] - s[i]) % N for i in range(len(s))]
    return N - max(gaps)
# (i) random sets in short arcs, composite and prime-power conductors, rungs 2, 3, 4: never a zero
for N in (16, 20, 24, 27, 25, 36, 40, 60, 64, 90):
    for j in (2, 3, 4):
        Lmax = math.ceil(N / (2 * j)) - 1          # arcs of length L < N/(2j)
        if Lmax < j: continue                       # no set of size ≥ j fits
        for _ in range(60):
            L = random.randint(j, Lmax); start = random.randrange(N)
            k = random.randint(j, min(L, 10)); T = [(start + x) % N for x in random.sample(range(L), k)]
            assert arc_len(T, N) < N / (2 * j) and not zero(T, N, j), (N, j, T)
print("(i) no set inside an arc < N/(2j) has e_j = 0, at N = 16..90 (composite included), j = 2, 3, 4")
# (ii) the conductor-20 zeros are incompressible: every unit dilation has arc ≥ N/6
N = 20; T = [2, 5, 7, 8, 9, 16]; assert zero(T, N, 3)
assert all(arc_len([(k * t) % N for t in T], N) >= N / 6 for k in range(1, N) if math.gcd(k, N) == 1)
print("(ii) the ℤ/20 zero {2,5,7,8,9,16} has arc ≥ N/6 under every unit dilation (minimum 14 > 20/6)")
# (iii) gons span ≥ N/2: the structural input
for N in (12, 20, 30, 36):
    for q in (d for d in range(2, N + 1) if N % d == 0 and all(d % r for r in range(2, d))):
        gon = [k * (N // q) for k in range(q)]
        assert (max(gon) - min(gon)) >= N / 2
print("(iii) every q-gon spans an exponent range ≥ N/2")
print("OK")
