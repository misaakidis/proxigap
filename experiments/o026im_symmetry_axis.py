"""o026im -- the symmetry axis in both absolute values: what the Riemann hypothesis becomes in the 2-power tower
(framework note section 97).  Runtime about 90 s.

(1) [P] The 2-adic base of the exp/log symmetry is 5 = 1 + 4, not 2: v_2(log 5) = 2 and 5 generates 1 + 4 Z_2 (Iwasawa's variable
    T = 5^s - 1); 5 is also the generator of the chiral Galois group.  Checked: v_2(log(1 + 4)) = 2 by the series mod 2^40, and the
    powers of 5 exhaust the residues 1 mod 4 modulo 2^m for m <= 10.
(2) [P] Gauss sums sit on the half axis in both absolute values: tau(chi) tau(chibar) = f exactly in Q(zeta_f), so |tau|^2 = f and
    v(tau) = v(f)/2, for every even primitive chi at f = 16, 32, 64 (the Riemann hypothesis for the DFT of a character).
(3) [T] No zeros across the octaves: v(L_2(1 - k, chi)) = v(-B_{k,chi}/k) is constant in k for every even primitive chi, k = 2, 4, ..., 32:
    equal to 4 at f = 16 and 12 at f = 32 (pi-units, v(2) = f/2).  The trivial character has the pole: v_2(zeta_2(1 - k)) = -1 - v_2(k).
(4) [T] The moment determinant D_5 = sum_S Vand(eta_S) Vand(xi_S) over the 21 five-point committees of a seven-point configuration at level 64
    is not a positive sum archimedeanly: on 40 random configurations the number of positive terms ranged over 7..21 of 21 and the
    archimedean cancellation (log2 of max term over |sum|) was below 3 bits in 39 cases and 8.4 bits in one, while the 2-adic skeleton excess
    was 16 in all 40 (the generic level-64 value).  Weil positivity has no fold-plane counterpart: the plane's -1 is d.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import comb
from mpmath import mp, mpf, cos, sin, pi, log, fabs
from sympy import bernoulli as sb, Rational
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, coords  # noqa: E402
mp.dps = 30


class Cyc2:
    """Q(zeta_f), f = 2^j, degree f/2, Fraction coefficients; v(1 - zeta) = 1, v(2) = f/2."""
    def __init__(self, f):
        self.f, self.d = f, f // 2
        from math import comb
        self.B = [[comb(i, j) for j in range(self.d)] for i in range(self.d)]
    def mono(self, e, c=1):
        e %= self.f; v = [Fr(0)] * self.d
        if e < self.d: v[e] += c
        else: v[e - self.d] -= c
        return v
    def add(self, a, b): return [p + q for p, q in zip(a, b)]
    def sub(self, a, b): return [p - q for p, q in zip(a, b)]
    def scal(self, c, a): return [c * p for p in a]
    def mul(self, a, b):
        d = self.d; r = [Fr(0)] * (2 * d)
        for i, p in enumerate(a):
            if p:
                for j, q in enumerate(b):
                    if q: r[i + j] += p * q
        return [r[i] - r[i + d] for i in range(d)]
    @staticmethod
    def v2(x):
        if x == 0: return None
        p, q = abs(x.numerator), x.denominator
        return ((p & -p).bit_length() - 1) - ((q & -q).bit_length() - 1)
    def val(self, a):
        best = None
        for j in range(self.d):
            cj = sum((a[i] * self.B[i][j] for i in range(j, self.d)), Fr(0))
            if cj:
                vv = self.d * self.v2(cj) + j
                best = vv if best is None else min(best, vv)
        return best
    def log(self, u, P):
        """2-adic log of a unit u = 1 mod pi, to valuation > P."""
        x = self.sub(u, self.mono(0))
        if self.val(x) is None: return [Fr(0)] * self.d
        assert self.val(x) >= 1
        s = [Fr(0)] * self.d; pw = x[:]; j = 1
        while True:
            term = self.scal(Fr((-1) ** (j + 1), j), pw)
            s = self.add(s, term)
            # bound on remaining terms: v(x^j / j) >= j*v(x) - d*log2(j)
            j += 1; pw = self.mul(pw, x)
            vx = self.val(x)
            if j * vx - self.d * (j.bit_length()) > P: break
        return s

def chars(f):
    """even primitive characters mod f = 2^j, as dicts a -> exponent t with chi(a) = zeta_f^t (or None if chi(a)=0)."""
    g = 5; order = f // 4
    dlog = {}; x = 1
    for e in range(order): dlog[x % f] = e; x = x * 5 % f
    out = []
    for r in range(order):            # chi(5) = zeta_order^r = zeta_f^{4r}
        from math import gcd
        if gcd(r, order) != 1: continue  # primitive <=> faithful on <5>
        chi = {}
        for a in range(f):
            if a % 2 == 0: chi[a] = None
            else:
                b = a if a in dlog else (-a) % f
                chi[a] = (4 * r * dlog[b]) % f   # chi(-1) = 1 : even
        out.append((r, chi))
    return out


# (1)
M = 2 ** 40
x, s, pw = 4, 0, 4
for j in range(1, 60):
    s = (s + (-1) ** (j + 1) * (pw // j if j & (j - 1) == 0 or True else 0)) if False else s
# exact rational partial sums of log(1+4) = sum (-1)^{j+1} 4^j / j, valuation stabilises at 2
acc = Fr(0)
for j in range(1, 40):
    acc += Fr((-1) ** (j + 1) * 4 ** j, j)
p, q = abs(acc.numerator), acc.denominator
assert ((p & -p).bit_length() - 1) - ((q & -q).bit_length() - 1) == 2
for m in range(3, 11):
    assert sorted(pow(5, e, 2 ** m) for e in range(2 ** (m - 2))) == list(range(1, 2 ** m, 4))
print("(1) v2(log 5) = 2; 5 generates 1 + 4 Z_2: the 2-adic base of the symmetry is 5")

# (2)
for f in (16, 32, 64):
    C = Cyc2(f); d = f // 2
    for r, chi in chars(f):
        tau = [Fr(0)] * d
        taubar = [Fr(0)] * d
        for a in range(1, f, 2):
            tau = C.add(tau, C.mono(chi[a] + a))
            taubar = C.add(taubar, C.mono(-chi[a] + a))
        assert C.mul(tau, taubar) == C.mono(0, f)
        assert 2 * C.val(tau) == d * (f.bit_length() - 1)
print("(2) tau(chi) tau(chibar) = f exactly; v(tau) = v(f)/2 at f = 16, 32, 64")

# (3)
for f, expect in ((16, 4), (32, 12)):
    C = Cyc2(f); d = f // 2
    for r, chi in chars(f):
        for k in range(2, 34, 2):
            Bk = [Fr(0)] * d
            for a in range(1, f, 2):
                b = sb(k, Rational(a, f))
                Bk = C.add(Bk, C.mono(chi[a], Fr(int(b.p), int(b.q))))
            assert C.val(C.scal(Fr(f) ** (k - 1) / k, Bk)) == expect, (f, r, k)
for k in range(2, 34, 2):
    x = (1 - Rational(2) ** (k - 1)) * sb(k) / k
    p, q = abs(int(x.p)), int(x.q)
    assert ((p & -p).bit_length() - 1) - ((q & -q).bit_length() - 1) == -1 - ((k & -k).bit_length() - 1)
print("(3) v(L2(1-k, chi)) constant in k (4 at f=16, 12 at f=32); trivial character pole -1 - v2(k)")

# (4)
def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


n = 64
Cn = Cyc(n)
chir = list(range(1, 2 * n, 4))
classes = sorted(set(klein(k, n) for k in chir))
rng = random.Random(3)
arch, npos_set = [], set()
for _ in range(40):
    cls = rng.sample(classes, 7)
    ks = [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]
    eta = [2 * cos(pi * k / n) for k in ks]
    xi = [2 * sin(pi * k / n) for k in ks]
    terms = []
    for S in itertools.combinations(range(7), 5):
        ve, vx = mpf(1), mpf(1)
        for i, j in itertools.combinations(S, 2):
            ve *= eta[i] - eta[j]
            vx *= xi[i] - xi[j]
        terms.append(ve * vx)
    arch.append(float(log(max(fabs(t) for t in terms) / fabs(sum(terms)), 2)))
    npos_set.add(sum(1 for t in terms if t > 0))
    e2, x2 = coords(Cn, ks)

    def vand(co, S):
        r = Cn.mono(0)
        for i, j in itertools.combinations(S, 2):
            r = Cn.mul(r, Cn.sub(co[i], co[j]))
        return r
    vmin = min(Cn.val(Cn.mul(vand(e2, S), vand(x2, S))) for S in itertools.combinations(range(7), 5))
    assert (Cn.val(D5(Cn, ks)) - vmin) // 2 == 16, ks
assert min(npos_set) <= 7 and max(npos_set) == 21 and sum(1 for a in arch if a < 3) == 39 and 8 < max(arch) < 9
print("(4) archimedean D5 sum has mixed signs (positive terms %d..%d of 21), cancellation < 3 bits in 39/40, max %.1f; 2-adic skeleton 16 in all"
      % (min(npos_set), max(npos_set), max(arch)))
print("o026im OK")
