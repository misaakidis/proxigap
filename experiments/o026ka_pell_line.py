"""o026ka -- the line in the tan-cot plot: the diagonal as the null line of the Pell form, the Pell norm of the Pell product, and the primes of
Pell form (framework note section 137).  Runtime about 60 s.  Conventions of o026ig; eta_k = zeta^k + zeta^-k = 2 cos(pi k/n), xi_k = zeta^k - zeta^-k.

(1) [P] sqrt 2 = eta_{n/4} (the diagonal theta = pi/4, tan = 1); the Pell form 2 - eta^2 = (sqrt2 - eta)(sqrt2 + eta) vanishes exactly on the
    diagonal; 2 - eta_k^2 = -eta_{2k} (Chebyshev), so the diagonal is the preimage of the hole under one fold (eta_{2k} = 0 at k = n/4).
(2) [P]/[T] Pell norm of the Pell product: P(sqrt2) P(-sqrt2) = prod_k (eta_k^2 - 2) = prod_k eta_{2k} exactly, of depth 4N (each folded cosine has depth
    exactly 4, one K-digit) and absolute norm exactly 2^(4N) with no odd part: the only prime the Pell norm meets is 2 (checked N = 5, 7, 9).
(3) [T] Depths on the diagonal and the subharmonics: v(eta_{n/4}) = v(xi_{n/4}) = n/2 (half a turn, tan = 1 a unit); at theta = pi/2^j both legs have
    depth n/2^(j-1) and tan(pi/2^j) is a unit; tan(pi/8) = sqrt2 - 1 has norm 1 (a Pell unit).
(4) [P] Odd primes of Pell form x^2 - 2y^2 are exactly p = +-1 mod 8, i.e. those with sqrt2 in F_p; every prize prime (1 mod 2^M, M >= 3) is one.
"""
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
eta = lambda k: C.add(C.mono(k), C.mono(-k))
xi = lambda k: C.sub(C.mono(k), C.mono(-k))
two = C.scal(2, C.mono(0))
sqrt2 = eta(n // 4)
rng = random.Random(137)
# (1)
assert C.mul(sqrt2, sqrt2) == two
for k in range(1, M2, 2):
    assert C.sub(two, C.mul(eta(k), eta(k))) == C.scal(-1, eta(2 * k))
    assert C.mul(C.sub(sqrt2, eta(k)), C.add(sqrt2, eta(k))) == C.sub(two, C.mul(eta(k), eta(k)))
assert all(c == 0 for c in eta(2 * (n // 4)))
print("(1) 2 - eta^2 = (sqrt2 - eta)(sqrt2 + eta) = -eta_2k; the diagonal folds to the hole")
# (2)
for N in (5, 7, 9):
    ks = sorted(rng.sample(range(1, n, 4), N))
    Ps, Pm, Q = C.mono(0), C.mono(0), C.mono(0)
    for k in ks:
        Ps, Pm, Q = C.mul(Ps, C.sub(sqrt2, eta(k))), C.mul(Pm, C.sub(C.scal(-1, sqrt2), eta(k))), C.mul(Q, eta(2 * k))
        assert C.val(eta(2 * k)) == 4
    assert C.mul(Ps, Pm) == Q and C.val(Q) == 4 * N and abs(norm(C, Q)) == 2 ** (4 * N)
print("(2) P(sqrt2) P(-sqrt2) = prod eta_2k, depth 4N, norm exactly 2^(4N)")
# (3)
assert C.val(eta(n // 4)) == C.val(xi(n // 4)) == n // 2
for j in range(2, 7):
    k = n // 2 ** j
    assert C.val(eta(k)) == C.val(xi(k)) == n // 2 ** (j - 1)
t8 = C.sub(sqrt2, C.mono(0))
assert C.val(t8) == 0 and abs(norm(C, t8)) == 1
print("(3) diagonal legs at half a turn; subharmonic tangents are units; tan(pi/8) = sqrt2 - 1 has norm 1")
# (4)
pell_rep = lambda p: any(math.isqrt(p + 2 * y * y) ** 2 == p + 2 * y * y for y in range(0, math.isqrt(p) + 2))
primes = [p for p in range(3, 600) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
assert all(pell_rep(p) == (p % 8 in (1, 7)) == (pow(2, (p - 1) // 2, p) == 1) for p in primes)
print("(4) primes of Pell form <=> +-1 mod 8 <=> sqrt2 in F_p")
print("o026ka OK")
