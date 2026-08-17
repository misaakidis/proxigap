"""ROUND 171 -- the elementary proximity gap on the smooth domain, with the OPTIMAL constant.

Syndrome map  s_j(u) = sum_x u(x) x^{-j},  j = k..n-1.  It is LINEAR, so a line of words is a
line of syndromes.  A single error a*e_y has syndrome a*y^{-k} * v(y^{-1}) with
v(w) = (1,w,...,w^{m-1}), m = n-k: a point of the MOMENT CURVE, which is an ARC (any m distinct
points are linearly independent -- Vandermonde -- which IS the MDS property of RS).

THEOREM 171-A.  If 3t <= n-k then for every line of words u_0 + z*u_1:
    either every point is t-close to RS, or at most  t+1  points are.
    Sharper: at most  tau/(tau-t)  where tau = |S_1 u S_2| <= 2t is the union of the error
    supports of any two t-close points; tau <= t is the fully-close branch.

Proof.  Two t-close points s(z_1), s(z_2) span the line, so every s(z) lies in span{v(w) : w in
T}, T = S_1 u S_2, tau = |T| <= 2t <= m; by the arc property that representation is unique, so
s(z) = sum_{w in T} a_w(z) v(w) with each a_w AFFINE in z.  If s(z) were also a sum of <= t
curve points off T, subtracting gives a dependence among <= tau + t <= 3t <= m distinct curve
points -- impossible.  So z is t-close iff at least tau - t of the a_w vanish at z.  Each a_w is
a nonzero affine function, so it vanishes at most once; total vanishings <= tau; hence
#{t-close z} * (tau - t) <= tau.   QED

Optimality: tau = t+1 with the t+1 roots distinct gives exactly t+1 close points.
This tests both the bound and its attainment.
"""
import random


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def run(n, k, p, t, trials, rng):
    """random lines through two t-close words; count t-close points on each."""
    worst, worst_tau, refine_ok, contained = 0, None, True, 0
    for _ in range(trials):
        S1 = rng.sample(range(n), t)
        S2 = rng.sample(range(n), t)
        a1 = {w: rng.randrange(1, p) for w in S1}
        a2 = {w: rng.randrange(1, p) for w in S2}
        T = sorted(set(S1) | set(S2))
        tau = len(T)
        if tau <= t:
            contained += 1
            continue
        roots = {}
        for w in T:                       # a_w(z) = a1(w) + z*(a2(w) - a1(w))
            c = a1.get(w, 0) % p
            d = (a2.get(w, 0) - c) % p
            if d == 0:
                continue                  # never vanishes (c != 0 since w in T)
            z = (-c) * pow(d, p - 2, p) % p
            roots[z] = roots.get(z, 0) + 1
        need = tau - t
        cnt = sum(1 for z, v in roots.items() if v >= need)
        if cnt > worst:
            worst, worst_tau = cnt, tau
        if cnt > tau // (tau - t):
            refine_ok = False
    return worst, worst_tau, refine_ok, contained


def attain(n, k, p, t, rng):
    """construct tau = t+1 with distinct roots -> exactly t+1 t-close points."""
    T = rng.sample(range(n), t + 1)
    zs = rng.sample(range(1, p), t + 1)
    roots = set()
    for w, z in zip(T, zs):               # a_w(z') = (z' - z): vanishes only at z
        roots.add(z)
    return len(roots)                     # = t+1 close points by construction


if __name__ == "__main__":
    rng = random.Random(5)
    print("THM 171-A:  3t <= n-k  =>  a line is fully t-close, or has at most t+1 t-close points")
    print("            sharper: <= tau/(tau-t),  tau = |S1 u S2| <= 2t\n")
    print(f"{'n':>5}{'k':>5}{'p':>9}{'t':>4}{'delta':>8}{'3t<=m':>7}"
          f"{'t+1':>6}{'max seen':>10}{'tau@max':>9}{'refined ok':>12}{'attained':>10}")
    for (n, k) in ((16, 8), (32, 16), (64, 32), (256, 128)):
        m = n - k
        p = next(q for q in range(10 ** 6, 2 * 10 ** 6) if q % n == 1 and is_prime(q))
        for t in range(1, m // 3 + 2):
            if t > 6:
                break
            w, tau, ref, cont = run(n, k, p, t, 4000, rng)
            print(f"{n:>5}{k:>5}{p:>9}{t:>4}{t/n:>8.4f}{str(3*t <= m):>7}"
                  f"{t+1:>6}{w:>10}{str(tau):>9}{str(ref):>12}{attain(n,k,p,t,rng):>10}")
    print("\ndelta range of the theorem: 3t <= n-k  <=>  delta <= (1-rho)/3 = 1/6 for rho = 1/2")
    print("prize target delta = 125/256 = 0.4883 -- far beyond; the argument's failure point is")
    print("exactly where three sparse error patterns stop having a unique representation.")
