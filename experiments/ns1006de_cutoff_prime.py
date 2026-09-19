r"""Is there a last prime?  The archimedean cutoff.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 142.
An obstruction m != 0 in Z[zeta_n] is divisible by a prime above p only if p | N(m), and |N(m)| <= (largest embedding)^(n/2): the place at infinity pays for all the
finite ones (product formula).  So for a FIXED configuration type only finitely many primes can ever see an accident.
  Q1  chords (the base case of section 140): D is a signed sum of 12 roots of unity, |N(D)| <= 12^(n/2).  n = 16: the accident primes are 17, 97, 113, 193, far below
      the bound 12^8.  n = 32 (sample of 3000 triples, exact norms): the accident primes reach far higher -- the cutoff grows with the norm, doubly exponentially in m
  Q2  the prize prime against the cutoff: 12^(n/2) < r for n <= 128, so for every polygon up to the 128-gon NO triple of chords is falsely concurrent over the
      prize field F_r: Theorem O holds verbatim there.  [P]; sample check of D mod r at n = 64, 128.  For n = 2^20 the bound is 12^(2^19) ~ 2^(1.9 * 10^6): r lies deep
      inside the window where accidents are possible
  Q3  the place at infinity is where the transcendental constants are: prod_{p <= P} (1 - p^-2)^-1 -> pi^2 / 6; every finite truncation is rational
"""
import sys, itertools, random, math
from fractions import Fraction
import mpmath, sympy
sys.path.insert(0, 'experiments')
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
def chord_triples(n, m, rng):
    out = []
    while len(out) < m:
        v = rng.sample(range(n), 6); chs = [(v[0], v[1]), (v[2], v[3]), (v[4], v[5])]
        if len({(x + y) % n for x, y in chs}) == 3: out.append(chs)
    return out
def Q1():
    from ns1006dc_false_orthocentres import K1
    acc16 = K1(); assert acc16 == [17, 97, 113, 193] and max(acc16) < 12 ** 8
    n = 32; h = 16; mpmath.mp.dps = 60; rng = random.Random(3)
    emb = [[mpmath.expjpi(mpmath.mpf(2 * g * k) / n) for k in range(n)] for g in range(1, n, 2)]
    primes = set(); biggest = 0
    for chs in chord_triples(n, 3000, rng):
        N = mpmath.mpf(1)
        for z in emb:
            c = [z[(x + y) % n] for x, y in chs]; s = [z[x] + z[y] for x, y in chs]
            D = (c[1] * s[2] - c[2] * s[1]) - (c[0] * s[2] - c[2] * s[0]) + (c[0] * s[1] - c[1] * s[0]); N *= abs(D)
        Ni = int(mpmath.nint(N)); assert abs(N - Ni) < mpmath.mpf(10) ** -20
        if Ni == 0: continue
        assert Ni <= 12 ** h
        for q in sympy.factorint(Ni):
            if q % n == 1: primes.add(q)
    big = sorted(primes)[-5:]
    print(f"PASS Q1  n = 32, 3000 random triples of chords: {len(primes)} distinct split accident primes, the largest {big}; bound 12^16 = {12**16:.2e}")
def Q2():
    assert 12 ** 64 < R < 12 ** 128 and (R - 1) % 128 == 0
    rng = random.Random(9); tot = 0
    for n in (64, 128):
        g = next(x for x in range(2, 50) if pow(pow(x, (R - 1) // n, R), n // 2, R) == R - 1); w = pow(x := g, (R - 1) // n, R); P = [pow(w, i, R) for i in range(n)]
        z = [complex(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
        for chs in chord_triples(n, 20000, rng):
            c = [P[(x + y) % n] for x, y in chs]; s = [(P[x] + P[y]) % R for x, y in chs]
            D = ((c[1] * s[2] - c[2] * s[1]) - (c[0] * s[2] - c[2] * s[0]) + (c[0] * s[1] - c[1] * s[0])) % R
            cc = [z[(x + y) % n] for x, y in chs]; ss = [z[x] + z[y] for x, y in chs]
            Dc = (cc[1] * ss[2] - cc[2] * ss[1]) - (cc[0] * ss[2] - cc[2] * ss[0]) + (cc[0] * ss[1] - cc[1] * ss[0])
            assert (D == 0) == (abs(Dc) < 1e-9); tot += 1
    print(f"PASS Q2  12^64 < r < 12^128: over the prize field no triple of chords of the 64- or 128-gon is falsely concurrent ({tot} random triples: D = 0 mod r iff D = 0 over C)")
def Q3():
    prod = Fraction(1); out = []
    for P in (10, 100, 1000):
        prod = Fraction(1)
        for q in sympy.primerange(2, P): prod *= Fraction(q * q, q * q - 1)
        out.append(float(prod))
    assert abs(out[-1] - math.pi ** 2 / 6) < 1e-3 and out[0] < out[1] < out[2] < math.pi ** 2 / 6
    print(f"PASS Q3  prod over p < 10, 100, 1000 of (1 - p^-2)^-1 = {out[0]:.5f}, {out[1]:.5f}, {out[2]:.5f} -> pi^2/6 = {math.pi**2/6:.5f}: rational at every cutoff, transcendental only in the limit")
if __name__ == "__main__":
    Q1(); Q2(); Q3()
