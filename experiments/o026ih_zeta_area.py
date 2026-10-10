"""o026ih -- the accident zone as a zeta series (framework note section 92).

Claims (runtime about 20 s, pure sympy/mpmath):

(1) [P] Euler's coefficient identities, checked to 30 digits at z = 0.7 and at a chiral
    angle: tan z = (2/pi) sum_k (4^k - 1) zeta(2k) (z/pi)^(2k-1), cot z = 1/z - (2/pi)
    sum_k zeta(2k) (z/pi)^(2k-1), and the accident area log sec z = sum_k (4^k - 1)
    zeta(2k) (z/pi)^(2k) / k.  With the odd zeta lambda(s) = (1 - 2^-s) zeta(s) the tangent
    coefficient is 2 * 4^k * lambda(2k) / pi^2k: tan is zeta with the Euler factor at 2
    removed, and the glue tan = cot - 2 cot 2z is the identity lambda = (1 - 2^-s) zeta at s = 2k.
(2) [P] The Basel term of the accident area is exactly phi^2/2 (3 zeta(2)/pi^2 = 1/2), the
    lower bound of the squeeze in section 91; the next term is phi^4/12 (15 zeta(4)/(2 pi^4)).
(3) [P] The fold series telescopes because sum_{j<J} 4^{jk} = (4^{Jk} - 1)/(4^k - 1): the
    coefficient of sum_{j<J} 2^j tan 2^j z is (4^{Jk} - 1) zeta(2k); 2-adically the full
    series is the geometric series of the Euler factor, (1 - 4^k) sum_{j<J} 4^{jk} = 1 - 4^{Jk}
    -> 1, and truncated at the horizon J = M it leaves n^2k - 1.
(4) [P] The area coefficients c_k = (4^k - 1) 2^(2k-1) |B_2k| / (k (2k)!) are rational with
    v_2(c_k) = s_2(k) - 2 - v_2(k) (von Staudt-Clausen and Legendre), checked k <= 40.
(5) [P]/[T] The tangent coefficient (4^k - 1)|B_2k|/2k agrees with the Kubota-Leopoldt value
    (1 - 2^(2k-1)) B_2k / 2k up to sign to exactly 2k - 3 - v_2(k) bits (k <= 40), and the
    Kubota-Leopoldt values satisfy v_2(KL(k) - KL(k + 2^m)) = m - 2 - 2 v_2(k) for
    m >= v_2(k) + 2 (k <= 16, m <= 9): one bit per octave of the step for odd k.
(6) [P] Cauchy's grid sums at the horizon: sum_{j odd < 2n} csc^2(pi j / 2n) = n^2 and the
    chiral quarter j = 1 mod 4 carries exactly n^2/2, for n = 4 .. 128.
"""
from mpmath import mp, mpf, zeta, pi, tan, cot, log, cos, csc
from sympy import bernoulli as sb, Rational, factorial
mp.dps = 40
K = 80
v2 = lambda k: (k & -k).bit_length() - 1
s2 = lambda k: bin(k).count('1')
def v2q(r):
    if r == 0:
        return 999
    r = Rational(r); p, q = abs(int(r.p)), int(r.q)
    return v2(p) - v2(q)

# (1)
lam = lambda s: (1 - mpf(2) ** (-s)) * zeta(s)
for z in [mpf('0.7'), pi * 13 / 64]:
    t = (2 / pi) * sum((4 ** k - 1) * zeta(2 * k) * (z / pi) ** (2 * k - 1) for k in range(1, K))
    c = 1 / z - (2 / pi) * sum(zeta(2 * k) * (z / pi) ** (2 * k - 1) for k in range(1, K))
    a = sum((4 ** k - 1) * zeta(2 * k) * (z / pi) ** (2 * k) / k for k in range(1, K))
    t2 = (2 / pi) * sum(4 ** k * lam(2 * k) * (z / pi) ** (2 * k - 1) for k in range(1, K))
    assert abs(t - tan(z)) < mpf(10) ** -30 and abs(c - cot(z)) < mpf(10) ** -30
    assert abs(a + log(cos(z))) < mpf(10) ** -30 and abs(t2 - tan(z)) < mpf(10) ** -30
    assert abs((cot(z) - 2 * cot(2 * z)) - tan(z)) < mpf(10) ** -30
print("(1) tan, cot, log sec are zeta(2k) series; tan = odd zeta; glue = Euler factor at 2")

# (2)
assert abs(3 * zeta(2) / pi ** 2 - mpf(1) / 2) < mpf(10) ** -35
assert abs(15 * zeta(4) / (2 * pi ** 4) - mpf(1) / 12) < mpf(10) ** -35
print("(2) Basel term = phi^2/2 (the squeeze's lower bound), next term phi^4/12")

# (3)
th = mpf('0.0123')
for J in range(1, 6):
    assert abs(sum(2 ** j * tan(2 ** j * th) for j in range(J)) - (cot(th) - 2 ** J * cot(2 ** J * th))) < mpf(10) ** -30
for k in range(1, 6):
    for J in range(1, 8):
        assert (1 - 4 ** k) * sum(4 ** (j * k) for j in range(J)) == 1 - 4 ** (J * k)
M = 6; n = 2 ** M
assert (4 ** k - 1) * sum(4 ** (j * k) for j in range(M)) == n ** (2 * k) - 1
print("(3) fold series = geometric series of the Euler factor; horizon truncation leaves n^2k - 1")

# (4)
C = lambda k: (4 ** k - 1) * Rational(2) ** (2 * k - 1) * abs(sb(2 * k)) / (k * factorial(2 * k))
assert all(v2q(C(k)) == s2(k) - 2 - v2(k) for k in range(1, 41))
print("(4) v2(c_k) = s2(k) - 2 - v2(k) for k <= 40")

# (5)
KL = lambda k: (1 - Rational(2) ** (2 * k - 1)) * sb(2 * k) / (2 * k)
TAN = lambda k: (4 ** k - 1) * abs(sb(2 * k)) / (2 * k)
assert all(v2q(TAN(k) + (-1) ** (k + 1) * KL(k)) == 2 * k - 3 - v2(k) for k in range(1, 41))
for k in range(1, 17):
    for m in range(v2(k) + 2, 10):
        assert v2q(KL(k) - KL(k + 2 ** m)) == m - 2 - 2 * v2(k), (k, m)
print("(5) tangent coefficients = Kubota-Leopoldt values to 2k - 3 - v2(k) bits; Kummer gain m - 2 - 2 v2(k)")

# (6)
for M in range(2, 8):
    n = 2 ** M
    s_odd = sum(csc(pi * j / (2 * n)) ** 2 for j in range(1, 2 * n, 2))
    s_chi = sum(csc(pi * j / (2 * n)) ** 2 for j in range(1, 2 * n) if j % 4 == 1)
    assert abs(s_odd - n * n) < mpf(10) ** -20 and abs(s_chi - n * n / 2) < mpf(10) ** -20
print("(6) odd grid csc^2 sum = n^2, chiral quarter = n^2/2, n = 4..128")
print("o026ih OK")
