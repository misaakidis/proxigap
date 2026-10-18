"""scratch: pointed bases. For a base C (|C| = m-2) the cubic pencil V_C; base point b (common root of a basis); if pointed,
the quadratic pencil Q_C = V_C/(Y-b) and its involution: check s -> c/s with c = const/Pi_C for the bare-evaluation pencil."""
import random, itertools
exec(open("fibres.py").read().split("rng = random.Random(7)")[0])
def polydiv_linear(f, b):  # divide f by (Y - b), return quotient, remainder
    n = len(f) - 1; q = [0] * n; r = f[-1]
    for i in range(n - 1, -1, -1):
        q[i] = r; r = (f[i] + r * b) % p
    return q, r
def common_root(g1, g2, cands):
    return [x for x in cands if peval(g1, x) == 0 and peval(g2, x) == 0]
rng = random.Random(3)
alpha = pow(zeta4L, 3, p); y = pow(zeta4L, 10, p)
odd = [pow(zeta4L, 2 * k, p) for k in range(1, 2 * L, 2)]  # odd elements of mu_2L
Pi_bare = [comb(ev(0), ev_inf(), 1, alpha), ev(y)]
res = []
for _ in range(40):
    C = rng.sample(labels, m - 2)
    LC = loc(C)
    A = [[apply(phi, [0] * j + LC) for j in range(4)] for phi in Pi_bare]
    g1, g2 = kernel_2x4(A)
    bp = common_root(g1, g2, odd + labels)
    assert bp == [y], bp
    q1, r1 = polydiv_linear(g1, y); q2, r2 = polydiv_linear(g2, y)
    assert r1 == 0 and r2 == 0
    # involution of the quadratic pencil span(q1, q2): it is s -> c/s iff the pencil contains a multiple of Y and of Y^2 + c
    # find member with zero constant term: a q1 + b q2 with a q1[0] + b q2[0] = 0
    a, b = q2[0], (-q1[0]) % p
    mY = [(a * u + b * v) % p for u, v in zip(q1, q2)]   # should be multiple of Y: [0, *, 0]?
    a2, b2 = q2[1], (-q1[1]) % p
    mc = [(a2 * u + b2 * v) % p for u, v in zip(q1, q2)]   # zero Y-coefficient: c0 + c2 Y^2
    piC = 1
    for s in C: piC = piC * s % p
    c = mc[0] * pow(mc[2], -1, p) % p
    res.append((mY[2] == 0, c * piC % p))
print("bare pencil: every base pointed at y; member multiple of Y found:", all(r[0] for r in res),
      "; c * Pi_C constant over bases:", len(set(r[1] for r in res)) == 1)
# random pencil: how many bases are pointed at an odd point or a label?
cnt = 0
for _ in range(40):
    C = rng.sample(labels, m - 2); LC = loc(C)
    Pi = [[rng.randrange(p) for _ in range(K + 1)] for _ in range(2)]
    A = [[apply(phi, [0] * j + LC) for j in range(4)] for phi in Pi]
    g1, g2 = kernel_2x4(A)
    cnt += bool(common_root(g1, g2, odd + labels))
print("random pencils: pointed bases", cnt, "/ 40")
