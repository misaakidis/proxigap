"""o026wy: can the wrap be controlled 2-adically through the depth?  The cyclotomic contact at every prime, the resultant budget, and the parity
of the wrap as a maximal-degree functional (notes/CONDITIONAL_THEOREM_20261022.md 9.20).

Setting: conductor N = 16, d = 8, pair-free ternary t (exponents e < 8), T(x) = sum t_e x^e, alpha = T(zeta_16), norm N(alpha) = Res(T, x^8 + 1).
For a prime p = 1 mod 16 and odd k, A_(ke) is the symmetric lift of a^(ke); the window sum S_k(t) = sum t_e A_(ke) is an accident iff S_k = m p.

Claims.
  1. [P] Contact.  For every prime q define c_q(t) = deg gcd(T mod q, x^8 + 1 mod q).  At q = 2, x^8 + 1 = (1 + x)^8 and c_2(t) is the
     multiplicity of the root 1, the depth, equal to v_2 N(alpha) (checked for all 6560 vectors; depth <= 7).  At q = 1 mod 16, c_q(t) is the
     number of accidents k in (Z/16)^x (distinct simple roots a^k).  At other odd q, c_q(t) is a multiple of f_q = ord_16(q) (Frobenius orbits).
     Checked for every prime dividing every norm: v_q N(alpha) >= c_q(t) >= f_q whenever q | N(alpha).
  2. [P] Budget.  depth(t) + sum over accidents of log2 p <= log2 N(alpha) <= log2 2401 = 11.23.  Hence a vector of depth m has no accident at any
     prime p > 2401/2^m: the knife edge of 9.2 (heights plus one 2-adic bit) in miniature.  Checked: the largest prime with an accident at each
     depth m is below 2401/2^m (table in the output); depth >= 1 (even support) already excludes every p > 1200.
  3. [P] Parity of the wrap.  m_k = S_k mod 2 = <s, lambda_(p,k)> over F_2 with s the support indicator of t and lambda_(p,k)(e) the least
     significant bit of A_(ke); in the Moebius (ANF) basis, m_k = sum_j c_j mu_j with mu_j = sum_(e contains j) s_e (the j-th binomial moment,
     Lucas) and c the ANF of lambda.  depth(t) >= m iff mu_j = 0 for all j < m (Hasse derivatives), so the depth controls the parity of the wrap
     iff the ANF of the LSB pattern of the orbit is supported on j < m.  Checked [T]: identity for all (t, p, k); over the 648 windows (p, k)
     the ANF of the LSB pattern is that of a random Boolean function of the three exponent bits: the top coefficient c_7 is present in 53.1%
     (random: 50%) and the support lies inside j < 4 in 24 windows (random expectation 6.25% = 40.5), so the depth controls the parity of
     the wrap only in those few windows and never below depth 4.
  4. [M] Among the 5376 accidents the parity of m is not a function of the depth (cross-table printed); the m = 0 share by depth is printed.

Runtime: about 15 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8
vectors = np.array([v for v in itertools.product((-1, 0, 1), repeat=d) if any(v)], dtype=np.int64)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def order(l, m):
    o, x = 1, l % m
    while x != 1:
        x = x * l % m; o += 1
    return o

def mult_matrix(t):
    M = np.zeros((d, d))
    for e, te in enumerate(t):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    M[k, j] += te
                else:
                    M[k - d, j] -= te
    return M

norms = np.array([abs(round(np.linalg.det(mult_matrix(t)))) for t in vectors], dtype=np.int64)
assert norms.max() == 2401

def v(q, n):
    c = 0
    while n % q == 0:
        n //= q; c += 1
    return c

def factor(n):
    out, q = {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1; n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out

# polynomial arithmetic over F_q (lists of coefficients, low degree first)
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

PHI = [1] + [0] * 7 + [1]                                                        # x^8 + 1

def contact(t, q):
    b = [int(x) % q for x in t]
    while b and b[-1] == 0:
        b.pop()
    return poly_gcd_deg(PHI, b, q)

# ----------------------------------------------------------------------------------------------------------------------- claim 1
depths = np.array([contact(t, 2) for t in vectors])
assert np.array_equal(depths, np.array([v(2, int(n)) for n in norms]))
assert depths.max() == 7
checked = 0
for t, n in zip(vectors, norms):
    for q, vq in factor(int(n)).items():
        if q == 2:
            continue
        f = order(q, N)
        c = contact(t, q)
        assert c >= f and c % f == 0 and vq >= c, (t, q, f, c, vq)
        checked += 1
print("claim 1: depth = contact at 2 = v_2(norm) for all %d vectors (max 7); contact at %d odd prime divisors is a multiple of f_q and <= v_q"
      % (len(vectors), checked))

# ----------------------------------------------------------------------------------------------------------------------- claims 2-4
def root_of_unity(p):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) != 1:
            return a

def moebius(s):
    """mu_j = sum over e containing j (bitwise) of s_e, mod 2."""
    return [sum(s[e] for e in range(d) if e & j == j) % 2 for j in range(d)]

def anf(lam):
    """ANF coefficients c_j of a Boolean function on 3 bits: lam(e) = sum_(j subset e) c_j."""
    return [sum(lam[e] for e in range(d) if e & j == e) % 2 for j in range(d)]

primes = [p for p in range(17, 5000, 16) if is_prime(p)]
supports = (vectors != 0).astype(np.int64)
mu = np.array([moebius(s) for s in supports])                                    # binomial moments mod 2
for t, m_t, dep in zip(vectors, mu, depths):
    assert dep == next((j for j in range(d) if m_t[j]), d)                        # depth = smallest j with mu_j odd
largest_by_depth = {}
anf_max, anf_low = [], 0
acc_table = {}
m0_by_depth = {}
n_windows = 0
for p in primes:
    a = root_of_unity(p)
    for k in range(1, N, 2):
        lifts = np.array([pow(a, k * e, p) for e in range(d)], dtype=np.int64)
        lifts = np.where(lifts > p // 2, lifts - p, lifts)
        S = vectors @ lifts
        lam = [int(x) & 1 for x in lifts]
        c = anf(lam)
        n_windows += 1
        hi = max((j for j in range(d) if c[j]), default=-1)
        anf_max.append(hi)
        if hi < 4:
            anf_low += 1
        # parity identity for all t
        assert np.array_equal(S & 1, (supports @ np.array(lam)) & 1)
        assert np.array_equal(S & 1, (mu @ np.array(c)) & 1)
        acc = np.nonzero(S % p == 0)[0]
        for i in acc:
            m = int(S[i]) // p
            dep = int(depths[i])
            largest_by_depth[dep] = max(largest_by_depth.get(dep, 0), p)
            acc_table[(dep, m & 1)] = acc_table.get((dep, m & 1), 0) + 1
            m0_by_depth.setdefault(dep, [0, 0])
            m0_by_depth[dep][0] += (m == 0); m0_by_depth[dep][1] += 1
print("claim 2: largest prime with an accident by depth m, against 2401/2^m:")
for m in sorted(largest_by_depth):
    print("         depth %d: %d  (bound %.0f)" % (m, largest_by_depth[m], 2401 / 2 ** m))
    assert largest_by_depth[m] <= 2401 / 2 ** m
assert all(largest_by_depth[m] <= 1200 for m in largest_by_depth if m >= 1)
frac_full = anf_max.count(7) / n_windows
print("claim 3: parity identities hold for all (t, p, k); ANF of the LSB pattern has c_7 in %.3f of %d windows (random 0.5); support inside j < 4: %d (random 40.5)"
      % (frac_full, n_windows, anf_low))
assert n_windows == 648 and anf_low == 24 and abs(frac_full - 0.531) < 0.002
print("claim 4: accidents by (depth, m mod 2):", dict(sorted(acc_table.items())))
print("         m = 0 share by depth:", {k: "%d/%d" % tuple(v) for k, v in sorted(m0_by_depth.items())})
tot = sum(acc_table.values())
assert tot == 5376
# parity of m is not a function of depth: every depth with accidents has both parities, except where the budget forbids
mixed = sum(1 for dep in set(k[0] for k in acc_table) if (dep, 0) in acc_table and (dep, 1) in acc_table)
print("         depths with both parities of m present: %d of %d" % (mixed, len(set(k[0] for k in acc_table))))
print("o026wy: all claims hold")
