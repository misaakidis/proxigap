#!/usr/bin/env python3
"""o026zw -- 16th-power reciprocity in Z[zeta_16] with its 2-adic defect; the Fermat evaluation as a symbol.

Harness for notes/INDEPENDENT_JACOBI_REFLECTION_20261116.md section 9.  Runtime about 10 seconds,
standard library only, seeded.  For a prime element gamma of norm q = 1 mod 16 with zeta = r mod
gamma, (x/gamma)_16 = zeta^e where x(r)^((q-1)/16) = r^e mod q.

Claims encoded by the asserts ([T], N = 16).
1. For beta of norm 17 the symbol (alpha/beta)_16 is alpha evaluated at a 16th root of unity of
   F_17: r_beta^e = alpha(r_beta) mod 17.
2. The defect H(alpha, beta) = e(alpha at beta) - e(beta at alpha) in Z/16 is unchanged when alpha
   is replaced by a prime element congruent to it modulo 32 = 2N (all sampled pairs, beta of norm
   17 and beta generic), and does change for some pairs congruent only modulo 16.

The prize is not proved.
"""
import random, itertools
from collections import defaultdict
N, d = 16, 8
rnd = random.Random(3)
def isprime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    s, t = 0, n - 1
    while t % 2 == 0: s += 1; t //= 2
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, t, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def relnorm(v):
    m = len(v); out = [0] * (m // 2)
    for i in range(m):
        if v[i]:
            for k in range(i % 2, m, 2):
                t = i + k; out[(t % m) // 2] += (-1 if t >= m else 1) * (-1) ** k * v[i] * v[k]
    return out
def norm(v):
    v = list(v)
    while len(v) > 1: v = relnorm(v)
    return abs(v[0])
def ev(v, x, q): return sum(c * pow(x, b, q) for b, c in enumerate(v)) % q
class Prime:
    def __init__(self, v):
        self.v = tuple(v); self.q = norm(v)
        g = next(a for a in range(2, self.q) if pow(a, (self.q - 1) // 2, self.q) == self.q - 1 and pow(pow(a, (self.q - 1) // 16, self.q), 8, self.q) == self.q - 1)
        z = pow(g, (self.q - 1) // 16, self.q)
        self.r = next(pow(z, t, self.q) for t in range(1, 16, 2) if ev(v, pow(z, t, self.q), self.q) == 0)
        self.log = {pow(self.r, e, self.q): e for e in range(16)}
    def sym(self, x):            # exponent e with (x / this)_16 = zeta^e
        return self.log[pow(ev(x, self.r, self.q), (self.q - 1) // 16, self.q)]
def rand_prime(B, base=None, step=1):
    while True:
        v = [rnd.randrange(-B, B + 1) for _ in range(d)]
        if base is not None: v = [b + step * x for b, x in zip(base, v)]
        q = norm(v)
        if q > 17 and q % 2 and isprime(q): return Prime(v)
def H(a, b): return (b.sym(a.v) - a.sym(b.v)) % 16


if __name__ == "__main__":
    betas = []
    for v in itertools.product((-1, 0, 1), repeat=d):
        if norm(v) == 17:
            betas.append(Prime(v))
            if len(betas) == 6:
                break
    for _ in range(20):
        a = rand_prime(3)
        for b in betas:
            assert pow(b.r, b.sym(a.v), 17) == ev(a.v, b.r, 17)
    print("1  (alpha/beta)_16 at norm 17 is the evaluation of alpha in F_17: OK")
    res = {}
    for k in (4, 5, 6):
        agree = tot = 0
        for _ in range(60):
            a = rand_prime(3)
            a2 = rand_prime(2, base=a.v, step=2 ** k)
            for b in betas + [rand_prime(3)]:
                if len({a.q, a2.q, b.q}) < 3:
                    continue
                tot += 1
                agree += H(a, b) == H(a2, b)
        res[k] = (agree, tot)
        print(f"2  alpha' = alpha mod 2^{k}: defect equal in {agree}/{tot}")
    assert res[5][0] == res[5][1] and res[6][0] == res[6][1] and res[4][0] < res[4][1]
    print("PASS")
