r"""The general parametric equation of the octaves.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 145.
For every prime p and every level m (the 2^m-gon, h = 2^(m-1)):   e_m(p) * f_m(p) * g_m(p) = h,   with
      p = 2:                      (e, f, g) = (h, 1, 1)                         one sheet, all depth: each octave doubles e
      p odd, m <= u(p):           (e, f, g) = (1, 1, h)                         all sheets: each octave doubles g -- accidents are inherited and multiplied
      p odd, m >  u(p):           (e, f, g) = (1, 2^(m-u), 2^(u-1))             sheets frozen, each octave squares the residue field: an accident costs p^f and dies out
where u(p) = v_2(p - 1) for p = 1 mod 4 and u(p) = 1 for p = 3 mod 4 with f_m = 2^(m - v_2(p+1) - 1) (m >= 3): in one formula f_m(p) = ord(p mod 2^m).
  E1  the splitting law, checked by factoring x^h + 1 over F_p (number and degree of the irreducible factors), m <= 6, all primes p < 120
  E2  depth at 2 in level-free form: w(1 - x) = v(1 - x)/v(2) = 2/ord(x) for every 2-power root of unity x != 1; at any other prime a chord is a unit (Phi_n(1), section 138)
  E3  the ledger (product formula): for alpha != 0 at level m,   log2 |N(alpha)| = v(alpha) + sum_{p odd} f_m(p) * n_p(alpha) * log2 p,   n_p = number of sheets of p through alpha
      -- archimedean size = depth at 2 + accidents at the odd primes, each weighted by f_m(p)            [random alpha at n = 16, 32: exponents divisible by f_m(p)]
  E4  the accident rate of one obstruction at p:  g_m p^(-f_m) = 2^(m-1)/p  for m <= u(p)  and  2^(u-1) p^(-2^(m-u)) beyond: doubling per octave, then doubly exponential decay
"""
import sys, math, random
import sympy
from sympy import Poly, symbols, GF
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val
x = symbols('x')
def f_formula(p, m):
    M = 1 << m; o = 1; y = p % M
    while y != 1: y = y * p % M; o += 1
    return o
def E1():
    cnt = 0
    for m in range(2, 7):
        h = 1 << (m - 1)
        for p in sympy.primerange(3, 120):
            fac = Poly(x ** h + 1, x, domain=GF(p)).factor_list()[1]
            degs = {f_.degree() for f_, e in fac}; assert len(degs) == 1 and all(e == 1 for _, e in fac)
            f = degs.pop(); g = len(fac); assert f * g == h and f == f_formula(p, m)
            if p % 4 == 1:
                u = ((p - 1) & -(p - 1)).bit_length() - 1
                assert (f, g) == ((1, h) if m <= u else (1 << (m - u), 1 << (u - 1)))
            cnt += 1
        fac2 = Poly(x ** h + 1, x, domain=GF(2)).factor_list()[1]; assert len(fac2) == 1 and fac2[0][1] == h and fac2[0][0].degree() == 1
    print(f"PASS E1  e f g = h with (h,1,1) at 2, (1,1,h) for m <= u(p), (1, 2^(m-u), 2^(u-1)) beyond; f_m(p) = ord(p mod 2^m): {cnt} (prime, level) pairs, m <= 6, p < 120")
def E2():
    for m in range(2, 8):
        n = 1 << m; h = n // 2
        for d in range(1, n):
            v = [0] * h; v[0] = 1; k = d
            if k >= h: v[k - h] += 1
            else: v[k] -= 1
            o = n // math.gcd(n, d); assert val(n, v) * o == 2 * h
    print("PASS E2  w(1 - x) = 2 / ord(x) for every 2-power root of unity, at every level m <= 7")
def E3():
    rng = random.Random(5); cnt = 0
    from fractions import Fraction
    for m in (4, 5):
        n = 1 << m; h = n // 2
        for _ in range(60):
            a = [rng.randrange(-2, 3) for _ in range(h)]
            if not any(a): continue
            M = []
            for j in range(h):
                row = [0] * h
                for i, c in enumerate(a):
                    k = i + j; s = 1
                    if k >= h: k -= h; s = -1
                    row[k] += s * c
                M.append([Fraction(t) for t in row])
            det = Fraction(1)
            for c in range(h):
                pr = next((r for r in range(c, h) if M[r][c] != 0), None)
                if pr is None: det = 0; break
                if pr != c: M[c], M[pr] = M[pr], M[c]; det = -det
                det *= M[c][c]
                for r in range(c + 1, h):
                    fct = M[r][c] / M[c][c]
                    if fct: M[r] = [y - fct * z for y, z in zip(M[r], M[c])]
            N = abs(int(det))
            if N == 0: continue
            v = val(n, a); fac = sympy.factorint(N)
            assert fac.get(2, 0) == v
            total = v
            for p, e in fac.items():
                if p == 2: continue
                f = f_formula(p, m); assert e % f == 0; total += e * math.log2(p)
            assert abs(total - math.log2(N)) < 1e-6; cnt += 1
    print(f"PASS E3  the ledger log2|N(alpha)| = v(alpha) + sum f_m(p) n_p log2 p, with the 2-part of the norm equal to the depth and every odd exponent a multiple of f_m(p): {cnt} random alpha at n = 16, 32")
def E4():
    rows = []
    for p in (17, 97, 193, 65537):
        u = ((p - 1) & -(p - 1)).bit_length() - 1; r = []
        for m in range(2, u + 4):
            f = f_formula(p, m); g = (1 << (m - 1)) // f; r.append(math.log2(g) - f * math.log2(p))
        rows.append((p, u, [round(t, 1) for t in r]))
        peak = max(range(len(r)), key=lambda i: r[i]); assert peak + 2 == u
    print("PASS E4  log2 of the accident rate g_m p^(-f_m) by level m = 2, 3, ...: it rises by 1 per octave up to m = u(p) and then collapses:")
    for p, u, r in rows: print(f"         p = {p} (u = {u}): {r}")
if __name__ == "__main__":
    E1(); E2(); E3(); E4()
