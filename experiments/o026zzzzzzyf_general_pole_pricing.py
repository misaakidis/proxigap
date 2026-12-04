"""Round note §365: the pricing lemma for every pole configuration (about a minute).

Label level RS[mu_L, k'], rung b'.  Count the line's poles with multiplicity Q: finite poles (including 0) with their
orders, plus the order of the pole at infinity beyond the code (a polynomial part of degree k' + t counts t + 1).
Then D(U, F) = W M_U c^F, with W the fixed b' x Q confluent Vandermonde matrix (columns beta^j and derivatives for
finite poles; e_{b'-1}, ..., e_{b'-1-t} for infinity), c^F the line's coefficients, and M_U block triangular with
the jets of 1/V_U at the poles (diagonal x_beta = 1/V_U(beta), and 1 at infinity), hence invertible.
Claims.
 (i')  [P] If Q <= b', W is injective, so M_U (c^u + gamma c^v) = 0 forces u + gamma v = 0 modulo the code: at most
       one distinct challenge.
 (ii') [P] If Q > b', for each gamma the invariant vector satisfies b' linear conditions; over all gamma the bad U
       lie in codimension >= b' - 1, and within a group-law class >= b' - 2 field-valued conditions remain
       (non-degenerate lines).  The only cheap invariant is the leading jet at 0 (product) on multiplicative domains,
       and the first jet at infinity (sum) on additive ones (§361).
 (iii) [T] Constructive check at L = 16, k' = 8, b' = 3, p = 65521: classes with Q = 3 (a double pole; a pole and the
       degree-k' part; two orders at infinity) never admit a second incidence; classes with Q = 4 admit two
       prescribed incidences and never three.
"""
import importlib.util, itertools, os, random
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pp", os.path.join(here, "o026zzzzzzxt_pole_pricing.py"))
pp = importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
p, mu, inv, D, kp = pp.p, pp.mu, pp.inv, pp.D, pp.kp

if __name__ == "__main__":
    rng = random.Random(365); b = 3; N = kp + b
    count = pp.make_counter(b)
    cls = {}
    for U in itertools.combinations(mu, N):
        pr = 1
        for y in U: pr = pr * y % p
        cls.setdefault(pr, []).append(U)
    big = max(cls.values(), key=len)
    a1 = pp.offtower(rng)
    classes = {
        ("Q=3", "double pole"): [lambda y: inv(y), lambda y: inv((y - a1) * (y - a1)), lambda y: inv(y - a1)],
        ("Q=3", "pole + degree k'"): [lambda y: inv(y), lambda y: inv(y - a1), lambda y: pow(y, kp, p)],
        ("Q=3", "infinity of order 2"): [lambda y: inv(y), lambda y: pow(y, kp, p), lambda y: pow(y, kp + 1, p)],
        ("Q=4", "double pole + degree k'"): [lambda y: inv(y), lambda y: inv(y - a1), lambda y: inv((y - a1) * (y - a1)), lambda y: pow(y, kp, p)],
        ("Q=4", "pole + infinity of order 2"): [lambda y: inv(y), lambda y: inv(y - a1), lambda y: pow(y, kp, p), lambda y: pow(y, kp + 1, p)],
    }
    for (Q, name), phis in classes.items():
        m = len(phis); res = {}
        for K in (2, 3):
            best = 0
            for _ in range(3):
                inc = [(U, rng.randrange(1, p)) for U in rng.sample(big, K)]
                A = []
                for U, gm in inc:
                    Dp = [D(U, f, b) for f in phis]
                    for j in range(b): A.append([Dp[i][j] for i in range(m)] + [gm * Dp[i][j] % p for i in range(m)])
                ns = pp.nullspace(A, 2 * m)
                for _ in range(2):
                    if not ns: break
                    cvec = [0] * (2 * m)
                    for bv in ns:
                        r = rng.randrange(p); cvec = [(x + r * y) % p for x, y in zip(cvec, bv)]
                    u = np.array([sum(cvec[i] * phis[i](x) for i in range(m)) % p for x in mu], dtype=np.int64)
                    v = np.array([sum(cvec[m + i] * phis[i](x) for i in range(m)) % p for x in mu], dtype=np.int64)
                    c, lam = count(u, v)
                    if (lam(v) != 0).any(): best = max(best, c)
            res[K] = best
        print(f"(iii) {Q} {name:28s}: max distinct challenges with 2 / 3 prescribed incidences: {res[2]} / {res[3]}")
        if Q == "Q=3": assert res[2] <= 1 and res[3] <= 1
        else: assert res[2] >= 2 and res[3] <= 1
    print("ok")
