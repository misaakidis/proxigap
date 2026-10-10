"""o026ii -- the functional equation as the bridge between the two faces of the accident area
(framework note section 93).  Runtime about 25 s.

The accident area at a chiral angle is a cyclotomic logarithm, log sec(pi k/f) = log 2 - log|1 - zeta_f^{k(1+f/2)}|,
so over the Galois orbit it has an archimedean face (real logs) and a 2-adic face (2-adic logs of the same units).
The functional equation s <-> 1 - s moves the archimedean L-value at s = 1 to the Bernoulli side, where the
2-adic L-function interpolates; Dirichlet's and Leopoldt's formulas are the two ends.

Claims, for every even primitive character chi mod f = 16 and f = 32 (2 and 4 characters):
(1) [P] Dirichlet: sum_a conj(chi(a)) log|1 - zeta^a| = -(f/tau(chi)) L(1, chi), to 1e-28 (L(1,chi) from digamma).
(2) [P] Accident-area components: sum_{k odd} chi(k) log|sec(pi k/f)| = chi(1 + f/2) (f/conj(tau)) L(1, conj chi), to 1e-28.
(3) [P] Trivial character: sum_{k odd < f} log|sec(pi k/f)| = (f/2 - 1) log 2 exactly, and the product of the secants
    has norm a pure power of 2 (prod_{a odd} (1 + zeta^a) = Norm(1 + zeta) = 2, valuation f/2 in pi-units): the orbit total of the
    archimedean area in bits equals the 2-adic depth, with no odd accidents.
(4) [T] Leopoldt in the fold plane: L2(1,chi) := -(tau(chi)/f) sum_a conj(chi(a)) log_2((1 - zeta^a)/(1 - zeta)) computed with
    the 2-adic log series in Q(zeta_f) agrees with the Bernoulli values L2(1 - 2^m, chi) = -B_{2^m, chi}/2^m:
    v(L2(1) - L2(1 - 2^m)) = 8m + 16 at f = 16 (m = 1..5) and 16m + 40 at f = 32 (m = 1..4), in pi-units with v(2) = f/2:
    one bit per octave of the step.  v(L2(1, chi)) = 4 at f = 16 and 12 at f = 32 (nonzero: Leopoldt/Brumer).
"""
import sys, time
from fractions import Fraction as Fr
from mpmath import mp, mpf, mpc, pi, log, exp, cos, fabs, sec, digamma
def dirichlet(s, ch):
    assert s == 1 and abs(sum(ch)) < 1e-20
    f = len(ch); return -sum(ch[a] * digamma(mpf(a) / f) for a in range(1, f)) / f
from sympy import bernoulli as sb, Rational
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

def run(f, P, ms):
    C = Cyc2(f); d = f // 2
    zeta = lambda t: exp(2j * pi * t / f)
    cz = lambda t: mpc(cos(2 * pi * t / f), __import__('mpmath').sin(2 * pi * t / f))
    for r, chi in chars(f):
        chiC = lambda a: 0 if chi[a] is None else cz(chi[a])
        # --- archimedean: Dirichlet's formula  sum_a conj(chi(a)) log|1 - zeta^a| = -(f/tau(chi)) L(1,chi)
        tau = sum(chiC(a) * cz(a) for a in range(f))
        S_inf = sum(chiC(a).conjugate() * log(fabs(1 - cz(a))) for a in range(1, f) if chi[a] is not None)
        L1 = dirichlet(1, [chiC(a) for a in range(f)])
        err_D = abs(S_inf + (f / tau) * L1)
        # accident area components: sum_{k odd} chi(k) log|sec(pi k / f)|  vs  chi(1+f/2) * (f/conj(tau)) * L(1, conj chi)
        A = sum(chiC(k) * log(fabs(sec(pi * k / f))) for k in range(1, f, 2))
        L1bar = dirichlet(1, [chiC(a).conjugate() for a in range(f)])
        pred = chiC((1 + f // 2) % f) * (f / tau.conjugate()) * L1bar
        err_A = abs(A - pred)
        # --- 2-adic: Leopoldt  L2(1,chi) = -(tau/f) sum_a conj(chi(a)) log2((1-zeta^a)/(1-zeta))
        t0 = time.time()
        tau2 = [Fr(0)] * d
        for a in range(1, f, 2): tau2 = C.add(tau2, C.mono(chi[a] + a))
        S2 = [Fr(0)] * d
        for a in range(1, f, 2):
            u = [Fr(0)] * d
            for i in range(a): u = C.add(u, C.mono(i))          # (1 - z^a)/(1 - z)
            S2 = C.add(S2, C.mul(C.mono(-chi[a]), C.log(u, P)))
        L2 = C.scal(Fr(-1, f), C.mul(tau2, S2))
        vL2 = C.val(L2)
        # Bernoulli side: L2(1 - k, chi) = -B_{k,chi}/k, k = 2^m;  B_{k,chi} = f^{k-1} sum_a chi(a) B_k(a/f)
        vdiff = []
        for m in ms:
            k = 2 ** m
            Bk = [Fr(0)] * d
            for a in range(1, f, 2):
                b = sb(k, Rational(a, f)); Bk = C.add(Bk, C.mono(chi[a], Fr(int(b.p), int(b.q))))
            Bk = C.scal(Fr(f) ** (k - 1), Bk)
            L2k = C.scal(Fr(-1, k), Bk)
            vdiff.append(C.val(C.sub(L2, L2k)))
        assert err_D < 1e-28 and err_A < 1e-28, (f, r, err_D, err_A)
        assert vL2 == {16: 4, 32: 12}[f] and vdiff == [{16: 8, 32: 16}[f] * m + {16: 16, 32: 40}[f] for m in ms], (f, r, vL2, vdiff)
        print(f"  f={f} chi(5)=zeta^{4*r}: Dirichlet and area components to 1e-28; v(L2(1))={vL2}; Kummer steps {vdiff}")

def trivial(f):
    C = Cyc2(f); d = f // 2
    S = sum(log(fabs(sec(pi * k / f))) for k in range(1, f, 2))
    assert abs(S - (d - 1) * log(2)) < mpf(10) ** -25
    P = C.mono(0)
    for a in range(1, f, 2): P = C.mul(P, C.add(C.mono(0), C.mono(a)))
    assert P == C.mono(0, 2) and C.val(P) == d
    print(f"  f={f}: orbit area ({d - 1}) log 2 = 2-adic depth of the secant product, no odd part")

for f in (8, 16, 32, 64, 128): trivial(f)
print("(3) trivial character face")
run(16, 60, [1, 2, 3, 4, 5])
run(32, 90, [1, 2, 3, 4])
print("(1),(2),(4) Dirichlet, area components, Leopoldt/Kummer at f = 16, 32")
print("o026ii OK")
