r"""Pythagoras' theorem on a root of unity.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 124.
  Y1  |a + b zeta|^2 = a^2 + b^2 + ab (zeta + conj zeta): Pythagoras (no cross term) iff the trace vanishes iff zeta = +-i; at omega the cross term is -ab (law of cosines at 120 degrees)
  Y2  the power basis 1, zeta, ..., zeta^(d-1) of Z[zeta_n] is orthogonal for the trace form (Gram matrix = d * identity: the lattice is cubic, Pythagoras holds for the whole
      basis) iff n is a power of 2   (3 <= n <= 64);  at n = 3 the Gram matrix is [[2,-1],[-1,2]]: the hexagonal lattice A_2
  Y3  Thales = Pythagoras = the antipodal relation: sum_{x in T} |y - x|^2 = 2t - 2 Re(conj(y) e_1(T)) (parallel-axis theorem); constant in y iff e_1(T) = 0:
      4 for an antipodal pair, 6 for an equilateral triangle
  Y4  Pythagoras for a record: (1/h) sum_{g odd} |sigma_g e_j(T)|^2 = sum_r M_r^2 (M_r = signed number of j-subsets with sum r), hence |N e_j| <= (sum M_r^2)^(h/2)
  Y5  the ternary fold: vanishing subsets of mu_9 are exactly the unions of triangles {x, wx, w^2 x}; a fibre has 1 + 3 + 3 + 1 states, 7 of them carry-free
"""
import cmath, math, random, itertools
from math import gcd
def Y1():
    for n in range(3, 65):
        for k in range(1, n):
            if gcd(k, n) == 1:
                z = cmath.exp(2j * math.pi * k / n); assert (abs(z + z.conjugate()) < 1e-12) == (n == 4)
    w = cmath.exp(2j * math.pi / 3)
    for a, b in itertools.product(range(-5, 6), repeat=2):
        assert abs(abs(a + b * w) ** 2 - (a * a - a * b + b * b)) < 1e-9 and abs(abs(a + 1j * b) ** 2 - (a * a + b * b)) < 1e-9
    print("PASS Y1  the cross term of |a + b zeta|^2 vanishes only for zeta = +-i; |a + b omega|^2 = a^2 - ab + b^2")
def Y2():
    cubic = []
    for n in range(3, 65):
        d = sum(1 for k in range(n) if gcd(k, n) == 1)
        tr = lambda k: round(sum(cmath.exp(2j * math.pi * g * k / n) for g in range(n) if gcd(g, n) == 1).real)
        if all(tr(a - b) == (d if a == b else 0) for a in range(d) for b in range(d)): cubic.append(n)
    assert cubic == [4, 8, 16, 32, 64], cubic
    print("PASS Y2  the power basis of Z[zeta_n] is orthogonal (cubic lattice) exactly for n =", cubic, "in 3 <= n <= 64")
def Y3():
    rng = random.Random(3); n = 48; z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    for _ in range(300):
        T = rng.sample(range(n), rng.randrange(1, 9)); e1 = sum(z[x] for x in T)
        for y in range(n): assert abs(sum(abs(z[y] - z[x]) ** 2 for x in T) - (2 * len(T) - 2 * (z[y].conjugate() * e1).real)) < 1e-9
    assert all(abs(sum(abs(z[y] - z[x]) ** 2 for x in (0, 24)) - 4) < 1e-9 and abs(sum(abs(z[y] - z[x]) ** 2 for x in (0, 16, 32)) - 6) < 1e-9 for y in range(n))
    print("PASS Y3  parallel-axis identity on 300 random subsets of mu_48; antipodal pair: 4 (Thales), equilateral triangle: 6, for every y")
def Y4():
    rng = random.Random(4); n = 32; h = 16; cnt = 0
    for _ in range(200):
        t = rng.randrange(2, 9); T = [a + h * rng.randrange(2) for a in rng.sample(range(h), t)]
        E = [[0] * h for _ in range(t + 1)]; E[0][0] = 1
        for x in T:
            for j in range(t, 0, -1):
                for r, c in enumerate(E[j - 1]):
                    if c:
                        k = r + x; s = 1
                        while k >= h: k -= h; s = -s
                        E[j][k] += s * c
        for j in range(1, t):
            vals = [abs(sum(E[j][r] * cmath.exp(2j * math.pi * g * r / n) for r in range(h))) for g in range(1, n, 2)]
            q = sum(c * c for c in E[j]); assert abs(sum(v * v for v in vals) / h - q) < 1e-6 * max(1, q)
            assert math.prod(vals) <= q ** (h / 2) * (1 + 1e-9); cnt += 1
    print(f"PASS Y4  mean square of a record over the windings = sum M_r^2, and |N e_j| <= (sum M_r^2)^(h/2): {cnt} records in mu_32")
def Y5():
    n = 9; z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; cnt = 0
    for m in range(1, 1 << n):
        if abs(sum(z[k] for k in range(n) if m >> k & 1)) < 1e-9:
            assert all((m >> k & 1) == (m >> ((k + 3) % 9) & 1) for k in range(9)); cnt += 1
    assert cnt == 2 ** 3 - 1
    print("PASS Y5  the 7 non-empty vanishing subsets of mu_9 are the unions of triangles; a fibre of the ternary fold has 1 + 3 + 3 carry-free states and one full state")
if __name__ == "__main__":
    Y1(); Y2(); Y3(); Y4(); Y5()
