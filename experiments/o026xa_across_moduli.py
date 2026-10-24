"""o026xa: across moduli at the horizon.  For a ternary vector the accidents at all primes together are the factorization of one integer, its
norm; at conductor N = 16 the norms are at most 2401, so the complete across-moduli table is computable and exact
(notes/CONDITIONAL_THEOREM_20261022.md 9.22).

Setting: pair-free ternary t in {0,+-1}^8, T(x) = sum t_e x^e, alpha = T(zeta_16), N(alpha) = Res(T, x^8 + 1); contact c_q(t) = deg gcd(T, x^8 + 1)
mod q; f_q = ord_16(q) the residue degree of an odd prime q (rung 4 - log2 f_q), 8/f_q primes above q, each of norm q^f_q.

Claims.
  1. [P]/[T] Orbits.  Gal(Q(zeta_16)/Q) x <zeta> (order 8 x 16 = 128) acts on the 6560 vectors preserving the norm and every contact; the
     69 orbits have sizes 128 (37 free orbits), 64 (26), 32 (4), 16 (2); the norm takes 41 distinct values.  Split-prime accidents live on
     orbits of size 128 and 64, and on every orbit the number of accident pairs (t, k) at a split prime, sum over the orbit of the contact,
     is a multiple of 128 (a stabiliser of order 2 pairs the frequencies), which is why every per-prime count is a multiple of 128.
  2. [P]/[T] Product formula across moduli.  For every t, N(alpha) = 2^depth x prod over odd q of q^(v_q) with v_q >= c_q(t) and v_q a multiple
     of f_q; v_q > c_q means a prime ideal above q divides alpha at least twice (a higher-order accident, the window condition vanishing to
     second order), which happens at split primes for the stated number of vectors (only at 17).  So the accident structure of t at every
     prime at once is the factorization of its norm, and sum_q c_q log2 q + depth = log2 N(alpha) exactly for every t that is squarefree in
     prime ideals (count stated), with the deficit at the others being the repeated prime ideals.
  3. [T] Every rung at once.  Accidents by residue degree: split primes (f = 1) up to 881; f = 2 primes 7, 23, 31 (squares); f = 4 only 3
     (fourth power 81); 5^4 = 625, 41^2 = 1681, 47^2 = 2209 fit the budget but their rates are below one orbit and they do not occur; counts
     of vectors with q^f | N(alpha) are tabulated against the Frobenius descent rate 6560 x (8/f) x q^(-f), within 20% in total for the
     primes with q^f <= 2401/8; the budget q^f <= 2401 is the knife edge of each rung.
  4. [T] Joint accidents and the size law.  The only pair of odd primes dividing one norm is (17, 97), one orbit of 128 vectors; no vector has
     accidents at three odd primes; every pair whose product of q^f exceeds 2401 is excluded exactly.  Within the budget, naive independence
     predicts about 200 vectors for each of (17, 97), (17, 113) and 175 for (7, 17); the data has 128, 0, 0, because most norms are small
     (median 128; the stated number of vectors have norm >= 1649; the AM-GM defect 4 log2 s - log2 N has the stated mean): the across-moduli
     model is a size law first and local independence given the size, and at the horizon it can be checked only to one orbit.
  5. [T] Depth x prime.  Within the budget 2^m q <= 2401 the joint counts of (depth m, q | N) are printed against independence for
     q = 17, 97, 113: the same size suppression at the large-depth, large-prime corner.

Runtime: about 5 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8
vectors = np.array([v for v in itertools.product((-1, 0, 1), repeat=d) if any(v)], dtype=np.int64)
M = len(vectors)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def order(l, m):
    o, x = 1, l % m
    while x != 1:
        x = x * l % m; o += 1
    return o

def mult_matrix(t):
    A = np.zeros((d, d))
    for e, te in enumerate(t):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    A[k, j] += te
                else:
                    A[k - d, j] -= te
    return A

norms = np.array([abs(round(np.linalg.det(mult_matrix(t)))) for t in vectors], dtype=np.int64)

def factor(n):
    out, q = {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1; n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out

def poly_mod(a, b, q):
    a = [x % q for x in a]
    while len(a) >= len(b) and any(a):
        if a[-1] == 0:
            a.pop(); continue
        coef = a[-1] * pow(b[-1], -1, q) % q
        shift = len(a) - len(b)
        for i, bi in enumerate(b):
            a[shift + i] = (a[shift + i] - coef * bi) % q
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a

def poly_gcd_deg(a, b, q):
    while b:
        a, b = b, poly_mod(a, b, q)
    return len(a) - 1

PHI = [1] + [0] * 7 + [1]

def contact(t, q):
    b = [int(x) % q for x in t]
    while b and b[-1] == 0:
        b.pop()
    return poly_gcd_deg(PHI, b, q)

# ----------------------------------------------------------------------------------------------------------------------- claim 1
def galois(t, u):
    """zeta -> zeta^u on T(zeta) = sum t_e zeta^e, exponents reduced to e < 8 with sign."""
    out = [0] * d
    for e, te in enumerate(t):
        if te:
            k = (u * e) % N
            if k < d:
                out[k] += te
            else:
                out[k - d] -= te
    return tuple(out)

def unit(t, j):
    """multiply by zeta^j."""
    out = [0] * d
    for e, te in enumerate(t):
        if te:
            k = (e + j) % N
            if k < d:
                out[k] += te
            else:
                out[k - d] -= te
    return tuple(out)

index = {tuple(int(x) for x in t): i for i, t in enumerate(vectors)}
seen = np.zeros(M, dtype=bool)
orbits = []
for i, t in enumerate(vectors):
    if seen[i]:
        continue
    orb = set()
    for u in (1, 3, 5, 7, 9, 11, 13, 15):
        g = galois(tuple(int(x) for x in t), u)
        for j in range(N):
            orb.add(index[unit(g, j)])
    for k in orb:
        seen[k] = True
    orbits.append(sorted(orb))
sizes = {}
for o in orbits:
    sizes[len(o)] = sizes.get(len(o), 0) + 1
    assert len(set(norms[o])) == 1                                              # norm constant on orbits
print("claim 1: %d orbits of Gal x <zeta> on %d vectors, sizes %s; %d distinct norm values" % (len(orbits), M, sizes, len(set(norms.tolist()))))
assert len(orbits) == 69 and sizes == {128: 37, 64: 26, 32: 4, 16: 2} and len(set(norms.tolist())) == 41
split_orbit_sizes = set()
for o in orbits:
    n = int(norms[o[0]])
    for q in factor(n):
        if q != 2 and q % 16 == 1:
            split_orbit_sizes.add(len(o))
            pairs_qk = sum(contact(vectors[i], q) for i in o)
            assert pairs_qk % 128 == 0 and pairs_qk // len(o) in (1, 2), (len(o), q, pairs_qk)
print("         orbits carrying a split-prime accident have sizes %s; accident pairs per orbit and prime are multiples of 128" % sorted(split_orbit_sizes))
assert split_orbit_sizes == {64, 128}

# ----------------------------------------------------------------------------------------------------------------------- claim 2
split_double = {}
exact_product = 0
by_rung = {}
for t, n in zip(vectors, norms):
    fac = factor(int(n))
    dep = contact(t, 2)
    assert fac.get(2, 0) == dep
    total = dep
    squarefree = True
    for q, vq in fac.items():
        if q == 2:
            continue
        f = order(q, N)
        c = contact(t, q)
        assert vq % f == 0 and c % f == 0 and f <= c <= vq
        if vq > c:
            squarefree = False
            if f == 1:
                split_double[q] = split_double.get(q, 0) + 1
        total += c * math.log2(q)
        by_rung.setdefault(f, {}).setdefault(q, 0)
        by_rung[f][q] += 1
    if squarefree:
        assert abs(total - math.log2(int(n))) < 1e-9
        exact_product += 1
print("claim 2: sum_q c_q log2 q + depth = log2 N exactly for %d of %d vectors; split prime ideals dividing alpha twice: %s"
      % (exact_product, M, split_double))
assert list(split_double) == [17]

# ----------------------------------------------------------------------------------------------------------------------- claim 3
print("claim 3: vectors with q^f | N(alpha), by residue degree f, against the descent rate 6560 (8/f) q^-f:")
expect = {}
for f in sorted(by_rung):
    for q in sorted(by_rung[f]):
        rate = M * (8 / f) * q ** (-f)
        expect[q] = rate
        print("         f = %d  q = %4d  q^f = %5d  observed %5d  rate %7.1f" % (f, q, q ** f, by_rung[f][q], rate))
assert sorted(by_rung[4]) == [3] and sorted(by_rung[2]) == [7, 23, 31]                      # 5^4, 41^2, 47^2 fit the budget, rate < 1 orbit
assert max(by_rung[1]) == 881 and all(q ** f <= 2401 for f in by_rung for q in by_rung[f])
small = (3, 7, 17, 97, 113)
ratio_small = sum(by_rung[order(q, N)][q] for q in small) / sum(expect[q] for q in small)
print("         primes with q^f <= 2401/8 (3, 7, 17, 97, 113): observed/rate = %.3f" % ratio_small)
assert 0.8 < ratio_small < 1.2

# ----------------------------------------------------------------------------------------------------------------------- claim 4
odd_div = {}
for i, n in enumerate(norms):
    odd_div[i] = [q for q in factor(int(n)) if q != 2]
pairs = {}
triples = 0
for i, qs in odd_div.items():
    if len(qs) >= 3:
        triples += 1
    for a, b in itertools.combinations(sorted(qs), 2):
        pairs[(a, b)] = pairs.get((a, b), 0) + 1
print("claim 4: pairs of odd primes dividing one norm:", dict(sorted(pairs.items())), "; triples:", triples)
assert triples == 0
assert all(a ** order(a, N) * b ** order(b, N) <= 2401 for a, b in pairs)
marg = {q: sum(1 for i in odd_div if q in odd_div[i]) for q in (17, 97, 113)}
for a, b in ((17, 97), (17, 113)):
    joint = pairs.get((a, b), 0)
    indep = marg[a] * marg[b] / M
    print("         (%d, %d): joint %d, independence %.1f, ratio %.2f" % (a, b, joint, indep, joint / indep))
assert pairs == {(17, 97): 128}
weights = np.count_nonzero(vectors, axis=1)
defect = 4 * np.log2(weights) - np.log2(norms)
n_big = int(np.sum(norms >= 1649))
print("         norms >= 1649: %d vectors; AM-GM defect 4 log2 s - log2 N: mean %.2f bits, median norm %d" % (n_big, defect.mean(), int(np.median(norms))))
print("         (7, 17): joint %d, independence %.1f" % (pairs.get((7, 17), 0), by_rung[2][7] * marg[17] / M))
assert n_big == 320 and abs(defect.mean() - 2.85) < 0.01

# ----------------------------------------------------------------------------------------------------------------------- claim 5
depths = np.array([contact(t, 2) for t in vectors])
print("claim 5: depth x prime within the budget 2^m q <= 2401 (observed / independence):")
for q in (17, 97, 113):
    has = np.array([q in odd_div[i] for i in range(M)])
    row = []
    for m in range(8):
        if 2 ** m * q > 2401:
            break
        obs = int(np.sum(has & (depths == m)))
        ind = has.sum() * np.sum(depths == m) / M
        row.append("m=%d: %d/%.0f" % (m, obs, ind))
    print("         q = %d: %s" % (q, ", ".join(row)))
print("o026xa: all claims hold")
