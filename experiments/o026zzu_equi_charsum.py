"""Character sum of one minor on mu_N, against a fold through the norm.

Exact arithmetic in Z[zeta_p]. The minor is the two-point determinant
X - 1, on mu_4, at split primes. No FFT and no floating point.

Claims asserted:
  [P] the fibre decomposition of the additive character sum;
  [P] for every prime p == 1 (mod 4), the two fibres of X - 1 on mu_4
      have squared lengths 2 + 2 cos(4 pi / p) and 2 + 2 cos(4 pi i / p),
      i^2 = -1, and these are distinct because i != +-1;
  [P] at p = 5 the sum S over mu_4 has squared length 1. Every affine
      phase on mu_2 has squared length 4, (3 - sqrt(5)) / 2, or
      (3 + sqrt(5)) / 2, and |S|^2 / |L|^2 is none of 1, 2, p;
  [P] the proportionality factor from S to the constant-norm sum 2 psi(2)
      at p = 5 is -zeta^2 / 2, of squared length 1/4;
  [P] mu_{N/2} lies in the subgroup of squares whenever 4 | N | (p - 1);
  [T] the same fibre lengths differ at every prime p == 1 (mod 4) below 200;
  [T] at p = 13 the squared length of S is not a rational number;
  [T] the quadratic sums of (x - 1) on mu_4 and of (1 - y) on mu_2 are
      -1 and -1 at p = 5, and -1 and +1 at p = 17;
  [T] at p = 5 the product of the two fibre lengths of X - 1 equals |S|^2;
  [X] at p = 13 that product is not |S|^2: the coefficient of zeta^4 in
      the canonical form is -1 for the product and 2 for |S|^2;
  [P] F_+ = zeta^{-1}(zeta + zeta^{-1}) and
      F_- = zeta^{-1}(zeta^i + zeta^{-i}), so the Hermitian product is
      the product of those two real factors and the relative phase is
      0 or pi;
  [P] at p = 5 the real factors are (sqrt(5)-1)/2 and (-sqrt(5)-1)/2,
      their product is -1, and |S| is the difference of the lengths;
  [T] at p = 13 the sums are 1 + zeta^{11} and zeta^4 + zeta^7, the root
      i = 5 lies above p/4, and the factors are opposite in psi;
  [X] at p = 17 the root i = 4 lies below p/4, both factors are positive
      in psi, and |S| is the sum of the lengths;
  [P] (zeta + zeta^{-1})^2 - 2 = zeta^2 + zeta^{-2};
  [X] the sum over mu_{2^n} of psi(x - 1) is not an iterate of that map.
      Smallest case p = 3, n = 1: the sum is 1 + zeta and the only iterate
      is -1. The same failure is the check at p = 5, n = 1 and at p = 17,
      n = 1. At p = 5, n = 2 the Gauss period of mu_4 is -1, and the two
      iterates are (sqrt(5) - 1)/2 and (-sqrt(5) - 1)/2.
Runtime: under a second.
"""

def is_prime(p):
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    d = 3
    while d * d <= p:
        if p % d == 0:
            return False
        d += 2
    return True


def canon(c):
    """Coefficient vector of length p, last entry 0, unique in Z[zeta_p]."""
    last = c[-1]
    return tuple(x - last for x in c)


def psi_of(values, p):
    c = [0] * p
    for v in values:
        c[v % p] += 1
    return c


def mul(a, b):
    p = len(a)
    c = [0] * p
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj:
                c[(i + j) % p] += ai * bj
    return c


def conj(a):
    p = len(a)
    c = [0] * p
    for i, ai in enumerate(a):
        if ai:
            c[(-i) % p] += ai
    return c


def mag2(a):
    return mul(a, conj(a))


def eq(a, b):
    return canon(a) == canon(b)


def scale(a, k):
    return [k * x for x in a]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def proportional_over_q(a, b):
    """True when the two cyclotomic integers are rational multiples."""
    ca, cb = canon(a), canon(b)
    for i in range(len(ca)):
        for j in range(i + 1, len(ca)):
            if ca[i] * cb[j] - ca[j] * cb[i] != 0:
                return False
    return True


def element(p, pairs):
    c = [0] * p
    for exp, coeff in pairs:
        c[exp % p] += coeff
    return c


def length_of_difference(delta, p):
    """2 + zeta^delta + zeta^{-delta} = |psi(u) + psi(v)|^2 for u - v = delta."""
    return element(p, [(0, 2), (delta, 1), (-delta, 1)])


def mu(p, n):
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return [pow(g, k, p) for k in range(n)]
    raise SystemExit("no element of order %s mod %s" % (n, p))


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def fibres_of_minor(p):
    """Values of x - 1 on the two fibres of squaring on mu_4."""
    g = mu(p, 4)
    i = next(x for x in g if (x * x) % p == p - 1)
    plus = [0, (-2) % p]          # x = 1 and x = -1
    minus = [(i - 1) % p, (-i - 1) % p]
    return i, plus, minus


def quadratic_gauss(p):
    return psi_of([(t * t) % p for t in range(p)], p)


# --- fibre decomposition, and the two lengths ---

checked = 0
for p in range(5, 200):
    if not is_prime(p) or (p - 1) % 4:
        continue
    i, plus, minus = fibres_of_minor(p)
    assert (i * i) % p == p - 1
    assert i % p not in (1, p - 1)
    # differences of the two values on each fibre
    d_plus = (plus[0] - plus[1]) % p
    d_minus = (minus[0] - minus[1]) % p
    assert d_plus in (2, p - 2)
    assert d_minus in ((2 * i) % p, (-2 * i) % p)
    F_plus = psi_of(plus, p)
    F_minus = psi_of(minus, p)
    S = psi_of(plus + minus, p)
    assert eq(add(F_plus, F_minus), S)
    assert eq(mag2(F_plus), length_of_difference(2, p))
    assert eq(mag2(F_minus), length_of_difference(2 * i, p))
    assert not eq(mag2(F_plus), mag2(F_minus))
    # the lower subgroup lies in the squares
    for n in (4, 8, 16):
        if (p - 1) % n:
            continue
        for y in mu(p, n // 2):
            assert legendre(y, p) == 1
    checked += 1

assert checked >= 16

# --- p = 5, the norm form 1 - y, and the constant norm 2 ---

p = 5
G = mu(p, 4)
H = mu(p, 2)
assert sorted(G) == [1, 2, 3, 4]
assert (2 * 2) % 5 == 4

S = psi_of([(x - 1) % p for x in G], p)
T = psi_of([(1 - y) % p for y in H], p)          # A^2 - y B^2 = 1 - y
Tc = psi_of([2, 2], p)                           # field norm 2, summed on mu_2
Sl = psi_of([(y - 1) % p for y in H], p)         # the same minor one level down

assert canon(S) == (1, 1, 1, 1, 0)               # -zeta^4
assert canon(T) == (1, 0, 1, 0, 0)               # 1 + zeta^2
assert canon(Sl) == (1, 0, 0, 1, 0)              # 1 + zeta^3
assert canon(mag2(S)) == (1, 0, 0, 0, 0)
assert canon(mag2(T)) == (2, 0, 1, 1, 0)         # (3 - sqrt(5)) / 2
assert canon(mag2(Sl)) == (2, 0, 1, 1, 0)
assert not proportional_over_q(mag2(S), mag2(T))
assert not proportional_over_q(mag2(S), mag2(Sl))

# explicit fibres at p = 5
i, plus, minus = fibres_of_minor(5)
assert i == 2
assert canon(mag2(psi_of(plus, 5))) == (2, 0, 1, 1, 0)     # (3 - sqrt(5)) / 2
assert canon(mag2(psi_of(minus, 5))) == (1, 0, -1, -1, 0)  # (3 + sqrt(5)) / 2

# the factor against the constant norm is -zeta^2 / 2, squared length 1/4
# S * 2 = -zeta^2 * (2 psi(2))
minus_zeta2 = element(5, [(2, -1)])
assert eq(scale(S, 2), mul(minus_zeta2, Tc))
assert canon(mag2(Tc)) == (4, 0, 0, 0, 0)

# every affine phase on mu_2: psi(alpha + beta y), the same shape one level down.
# squared lengths that occur are 4, (3-sqrt(5))/2, (3+sqrt(5))/2.
# none makes |S|^2 / |L|^2 equal to 1, 2, or p.
seen = set()
for alpha in range(5):
    for beta in range(5):
        L = psi_of([(alpha + beta * y) % 5 for y in H], 5)
        mL = mag2(L)
        seen.add(canon(mL))
        for lam in (1, 2, 5):
            assert not eq(mag2(S), scale(mL, lam))
            assert not eq(scale(mag2(S), lam), mL)
assert seen == {
    (4, 0, 0, 0, 0),          # beta = 0, length 4
    (2, 0, 1, 1, 0),          # (3 - sqrt(5)) / 2
    (1, 0, -1, -1, 0),        # (3 + sqrt(5)) / 2
}
# a quadratic Gauss sum has squared length p = 5, not 1/4
G5 = quadratic_gauss(5)
# sqrt(5) = 1 + 2 zeta + 2 zeta^4, canonical form with zeta^4 eliminated
assert eq(G5, element(5, [(0, 1), (1, 2), (4, 2)]))
assert canon(mag2(G5)) == (5, 0, 0, 0, 0)
for k in range(5):
    root = element(5, [(k, 1)])
    assert not eq(S, mul(root, mul(G5, T)))
    assert not eq(S, mul(root, mul(G5, Tc)))
    assert not eq(S, mul(root, mul(G5, Sl)))
    assert not eq(scale(S, 2), mul(root, mul(G5, Tc)))

# --- p = 13, mu_4 proper in F_p^*, constant norm ---

p = 13
G = mu(p, 4)
assert len(G) == 4 and all(pow(x, 4, p) == 1 for x in G)
assert len(set(G)) == 4
S = psi_of([(x - 1) % p for x in G], p)
Tc = psi_of([2, 2], p)
assert canon(mag2(Tc)) == (4,) + (0,) * 12
assert not proportional_over_q(mag2(S), mag2(Tc))
# coefficient of zeta^2 is the witness that |S|^2 is not rational
assert canon(mag2(S))[2] != 0
i, plus, minus = fibres_of_minor(13)
assert not eq(mag2(psi_of(plus, 13)), mag2(psi_of(minus, 13)))

# --- multiplicative character, same minor ---

def quad_sum(values, p):
    return sum(legendre(v, p) for v in values)

# p = 5: the two sums agree, and the factor is 1, whose square is not p
assert quad_sum([(x - 1) % 5 for x in mu(5, 4)], 5) == -1
assert quad_sum([(1 - y) % 5 for y in mu(5, 2)], 5) == -1
assert 2 * legendre(2, 5) == -2
assert -1 != -2

# p = 17: the norm-form sums are different integers
assert quad_sum([(x - 1) % 17 for x in mu(17, 4)], 17) == -1
assert quad_sum([(1 - y) % 17 for y in mu(17, 2)], 17) == 1

# --- product of the two fibre lengths against |S|^2 ---

def fibre_product(p, a, b):
    i = next(x for x in range(1, p) if (x * x) % p == p - 1)
    def val(x):
        return (pow(x, a, p) - pow(x, b, p)) % p
    plus = [val(1), val(p - 1)]
    minus = [val(i), val((p - i) % p)]
    fp = mag2(psi_of(plus, p))
    fm = mag2(psi_of(minus, p))
    ss = mag2(psi_of(plus + minus, p))
    return plus, minus, fp, fm, ss, mul(fp, fm)

# p = 5, minor X - 1: the check, product 1 = |S|^2
plus, minus, fp, fm, ss, prod = fibre_product(5, 1, 0)
assert plus == [0, 3] and minus == [1, 2]
assert canon(fp) == (2, 0, 1, 1, 0)
assert canon(fm) == (1, 0, -1, -1, 0)
assert canon(ss) == (1, 0, 0, 0, 0)
assert eq(prod, ss)

# p = 13, same minor: product is not |S|^2
plus, minus, fp, fm, ss, prod = fibre_product(13, 1, 0)
assert plus == [0, 11] and minus == [4, 7]
assert canon(fp) == (2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
assert canon(fm) == (2, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0)
assert canon(prod) == (3, 0, 1, 1, -1, 0, -1, -1, 0, -1, 1, 1, 0)
assert canon(ss) == (4, 0, 1, 1, 2, 0, 2, 2, 0, 2, 1, 1, 0)
assert canon(prod)[4] == -1 and canon(ss)[4] == 2
assert not eq(prod, ss)

# --- phase of the two fibre sums of X - 1 ---

def fibre_sums(p):
    """F_+, F_-, and the two real factors, for the minor X - 1."""
    i = next(x for x in range(1, (p + 1) // 2) if (x * x) % p == p - 1)
    phase = psi_of([p - 1], p)                          # zeta^{-1}
    real_plus = psi_of([1, p - 1], p)                   # zeta + zeta^{-1}
    real_minus = psi_of([i, (p - i) % p], p)            # zeta^i + zeta^{-i}
    plus = [0, (p - 2) % p]
    minus = [(i - 1) % p, (p - i - 1) % p]
    fp = psi_of(plus, p)
    fm = psi_of(minus, p)
    return i, fp, fm, real_plus, real_minus, phase

def phase_holds(p):
    i, fp, fm, real_plus, real_minus, phase = fibre_sums(p)
    assert eq(fp, mul(phase, real_plus))
    assert eq(fm, mul(phase, real_minus))
    assert not eq(fp, conj(fp)) and not eq(fm, conj(fm))
    cross = mul(fp, conj(fm))
    assert eq(cross, mul(real_plus, real_minus))
    assert eq(cross, conj(cross))
    assert eq(mul(cross, cross), mul(mag2(fp), mag2(fm)))
    signed = add(real_plus, real_minus)
    assert eq(mag2(add(fp, fm)), mul(signed, signed))
    # 0 < i < p/2, so 2 cos(2 pi i / p) < 0 iff i > p/4.
    opposite = 4 * i > p
    return i, fp, fm, cross, opposite

# p = 5: opposite, product of the real factors is the rational -1
i, fp, fm, cross, opposite = phase_holds(5)
assert i == 2 and opposite
assert canon(fp) == (1, 0, 0, 1, 0)
assert canon(fm) == (0, 1, 1, 0, 0)
assert canon(cross) == (-1, 0, 0, 0, 0)

# p = 13: same phase, opposite in psi, sums not real
i, fp, fm, cross, opposite = phase_holds(13)
assert i == 5 and opposite
assert canon(fp) == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
assert canon(fm) == (0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0)
assert canon(cross) == (0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0)

# p = 17: the sign flips. Both real factors are positive in psi.
i, fp, fm, cross, opposite = phase_holds(17)
assert i == 4 and not opposite

# --- the trace recurrence eta |-> eta^2 - 2, against the subgroup sum ---

def orbit_of_double_angle(p):
    """Canonical forms of T^k(zeta + zeta^{-1}), T(x) = x^2 - 2, until repeat."""
    t = psi_of([1, p - 1], p)
    orbit = []
    for _ in range(p):
        c = canon(t)
        if c in orbit:
            return orbit
        orbit.append(c)
        t = add(mul(t, t), element(p, [(0, -2)]))
    raise SystemExit("orbit did not repeat")

def trace_step(p):
    eta = psi_of([1, p - 1], p)
    doubled = psi_of([2, p - 2], p)
    assert eq(add(mul(eta, eta), element(p, [(0, -2)])), doubled)

# The identity, checked at the counterexample and at the two named primes.
for p in (3, 5, 17):
    trace_step(p)

# p = 3, n = 1: smallest counterexample. The sum is not real, and not the iterate.
orbit = orbit_of_double_angle(3)
assert orbit == [(-1, 0, 0)]
assert canon(psi_of([0, 1], 3)) == (1, 1, 0)
assert (1, 1, 0) not in orbit

# p = 5, n = 1: the check. Sum 1 + zeta^3, iterates the two real factors.
orbit = orbit_of_double_angle(5)
assert orbit == [(-1, 0, -1, -1, 0), (0, 0, 1, 1, 0)]
assert canon(psi_of([0, 3], 5)) == (1, 0, 0, 1, 0)
assert (1, 0, 0, 1, 0) not in orbit
# p = 5, n = 2: the Gauss period of mu_4 is -1, not an iterate.
assert canon(psi_of([1, 2, 3, 4], 5)) == (-1, 0, 0, 0, 0)
assert (-1, 0, 0, 0, 0) not in orbit
assert canon(psi_of([0, 1, 2, 3], 5)) == (1, 1, 1, 1, 0)
assert (1, 1, 1, 1, 0) not in orbit

# p = 17, n = 1: the other check. Four iterates, and the sum is not one of them.
orbit = orbit_of_double_angle(17)
assert len(orbit) == 4
sm = canon(psi_of([0, 15], 17))
assert sm == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
assert sm not in orbit

print("o026zzu_equi_charsum: PASS")
print("fibres checked at %d split primes" % checked)
print("p=5 |F_+|^2 canon", canon(mag2(psi_of([0, 3], 5))))
print("p=5 |F_-|^2 canon", canon(mag2(psi_of([1, 2], 5))))
print("p=5 S canon", canon(psi_of([0, 1, 3, 2], 5)), "T canon", canon(psi_of([0, 2], 5)))
