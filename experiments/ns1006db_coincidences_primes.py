r"""Coincidences, primes, and the two bits-x-window laws.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 139.
A set T pierces the line (u, w) iff the a x 2 matrix (L_T u, L_T w) has rank <= 1, i.e. iff its a - 1 minors m_i(T) in Z[zeta] vanish.
  C1  over Q-bar a coincidence is m_1 = ... = m_(a-1) = 0: a coincidence at EVERY prime.  An alias is a coincidence at the primes P dividing all the m_i: finitely many,
      and p sees it iff p | N(gcd ideal).  Check at (16, 8), a = 2 (one minor): for an integer line and sets T, the split primes p < 3000 at which some Galois twist of T
      pierces the line are exactly the split primes dividing N(m_1(T));  their total size obeys  sum log2 p <= log2 |N(m_1)| <= (h/2) log2 (sum of squares)   (section 124)
  C2  the price list: one window row costs log2 p bits for an accident, so E #aliases = C(n,t) (1+p)/(1+p^a) and aliases die when (a-1) log2 p > log2 C(n,t): a_0 ~ n H / log2 p;
      one certificate bit costs a - 1 domain points for an exact family, so the census fits the budget when (a-1) A > c n.  Same hyperbola, two constants, two kinds of bits.
      Prize: a_0 = 4115 < a* = 8193 (one octave), so the prime enters through A = log2(eps* p) and not through log2 p; toy (8,4,2): the crossover is between p = 17 and 41
"""
import sys, itertools, math, random
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k = 16, 8; N = 8; h = 8
def mul(a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    e = i + j
                    if e >= h: out[e - h] -= x * y
                    else: out[e] += x * y
    return out
def mono(e):
    v = [0] * h; e %= n
    if e >= h: v[e - h] = -1
    else: v[e] = 1
    return v
def norm(a):
    """N(a) = Res(x^h + 1, a(x)) via exact integer determinant of the multiplication matrix"""
    from fractions import Fraction
    M = [[Fraction(x) for x in mul(a, mono(j))] for j in range(h)]; det = Fraction(1)
    for c in range(h):
        pr = next((r for r in range(c, h) if M[r][c] != 0), None)
        if pr is None: return 0
        if pr != c: M[c], M[pr] = M[pr], M[c]; det = -det
        det *= M[c][c]
        for r in range(c + 1, h):
            f = M[r][c] / M[c][c]
            if f: M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return int(det)
def isprime(m): return m > 1 and all(m % d for d in range(2, int(m ** .5) + 1))
def C1():
    a = 2; t = N - a; rng = random.Random(4); u = [rng.randrange(-3, 4) for _ in range(N)]; w = [rng.randrange(-3, 4) for _ in range(N)]
    primes = [p for p in range(17, 3000, 16) if isprime(p)]; doms = {p: Dom(n, p, k, a) for p in primes[:14]}; tested = 0; hits = 0
    for T in [tuple(sorted(rng.sample(range(n), t))) for _ in range(12)]:
        e = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(t)]
        for x in T:
            for j in range(t, 0, -1): e[j] = [p_ + q_ for p_, q_ in zip(e[j], mul(mono(x), e[j - 1]))]
        L = lambda vec, i: [sum((-1) ** j * e[j][r] * vec[i + t - j] for j in range(t + 1)) for r in range(h)]
        m1 = [x - y for x, y in zip(mul(L(u, 0), L(w, 1)), mul(L(u, 1), L(w, 0)))]; Nm = abs(norm(m1)); assert Nm > 0
        assert math.log2(Nm) <= h / 2 * math.log2(sum(c * c for c in m1)) + 1e-9
        for p, D in doms.items():
            pierce = False
            for g in range(1, n, 2):
                Tg = tuple(sorted((g * x) % n for x in T)); i = D.Ts.index(Tg)
                Lu = D.L([x % p for x in u])[i]; Lw = D.L([x % p for x in w])[i]
                if (int(Lu[0]) * int(Lw[1]) - int(Lu[1]) * int(Lw[0])) % p == 0: pierce = True
            assert pierce == (Nm % p == 0), (T, p); tested += 1; hits += pierce
    print(f"PASS C1  (16,8), a = 2: on {tested} (set, split prime) pairs, some twist of T pierces the integer line mod p  <=>  p | N(m_1(T))  ({hits} aliases); log2|N| <= (h/2) log2(sum of squares)")
def C2():
    lg = lambda m, r: (math.lgamma(m + 1) - math.lgamma(r + 1) - math.lgamma(m - r + 1)) / math.log(2)
    nn = 1 << 20; NN = nn // 2; lp = 254.857; A = 126.857
    a0 = next(a for a in range(2, NN) if (a - 1) * lp > lg(nn, NN - a))
    c = 0.5 * math.log2(3); astar = 8193
    assert 4000 < a0 < 4200 and a0 < astar and abs((astar - 1) * A / (c * nn) - 1.25) < 0.01
    print(f"PASS C2  prize: aliases die at a_0 = {a0} ((a-1) log2 p > log2 C(n,t)); census: (a*-1) A / (c n) = {(astar-1)*A/(c*nn):.3f} (the octave rounding of c n / A = {c*nn/A:.0f} to 8192); a*/a_0 = {astar/a0:.2f}")
    exp = [round(28 * (1 + p) / (1 + p * p), 2) for p in (17, 41, 73)]; assert exp == [1.74, 0.7, 0.39]
    print(f"         toy (8,4,2): expected aliases per line at p = 17, 41, 73: {exp}; exact maxima 7, 6, 6 (section 115): alias-limited at 17, structure-limited from 41")
if __name__ == "__main__":
    C1(); C2()
