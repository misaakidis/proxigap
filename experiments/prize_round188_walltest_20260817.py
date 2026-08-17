"""ROUND 188 -- backtrack test for the guessed upstairs proof: MAX-ON-WALL.

Guessed proof (wall descent): on the log-unit torus, Theta(u) is log-convex, so its max over the
stable region sits on a stability wall; there a det-1 sublattice splits off (Grayson-Stuhler),
Banaszczyk factorises Theta_L <= Theta_M * Theta_{pi(L)}, both factors are smaller cyclotomic
ideal lattices, induct; rank-1 base has C = 1.  The load-bearing hole is MAX-ON-WALL.

Test at h = 8 (K = Q(zeta_16)): twist the fixed ideal lattice p~ by u on the log-unit directions
(4 conjugate-pair weights, sum 0), scan the stable slice {lambda_1^2(u) >= 1}, and ask:
  (i)  is the Theta-argmax ON the wall lambda_1^2 = 1 (within grid resolution)?
  (ii) is Theta log-convex along random segments (midpoint test)?
  (iii) is the balanced point u = 0 an interior local min?
"""
import math
import cmath
import random
from itertools import product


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


def rootn(p, n):
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


H, NDOM, B = 8, 16, 6
p = next(q for q in range(10 ** 4, 10 ** 4 + 40000) if q % NDOM == 1 and is_prime(q))
al = rootn(p, NDOM)
pw = [pow(al, i, p) for i in range(H)]

# enumerate p cap [-B..B]^8 by MITM
half = H // 2
tab = {}
for vals in product(range(-B, B + 1), repeat=half):
    s = sum(pw[i] * v for i, v in zip(range(half), vals)) % p
    tab.setdefault(s, []).append(vals)
vecs = []
for vals in product(range(-B, B + 1), repeat=half):
    s = sum(pw[half + i] * v for i, v in zip(range(half), vals)) % p
    for lo in tab.get((-s) % p, []):
        d = lo + vals
        if any(d):
            vecs.append(d)
print(f"p={p}: enumerated {len(vecs)} nonzero vectors of p in [-{B},{B}]^8")

# conjugate-pair norms: embeddings zeta_16 -> exp(i pi (2k+1)/8), reps k = 0..3
EMB = [cmath.exp(1j * math.pi * (2 * k + 1) / 8) for k in range(4)]
PN = []
for d in vecs:
    row = []
    for w in EMB:
        z = sum(c * w ** i for i, c in enumerate(d))
        row.append(abs(z) ** 2)
    PN.append(row)
SCALE = p ** 0.25                                    # covolume-1 normalisation of the metric


def lam_theta(u, t):
    """(normalised lambda_1^2, normalised Theta) for twist u (len 4, sum 0)."""
    w = [math.exp(x) for x in u]
    best, th = None, 1.0
    for row in PN:
        m = 0.25 * sum(wk * rk for wk, rk in zip(w, row)) / SCALE
        th += math.exp(-math.pi * t * m)
        if best is None or m < best:
            best = m
    return best, th


if __name__ == "__main__":
    t = 1.0
    rng = random.Random(3)
    # (iii) balanced point
    l0, th0 = lam_theta([0, 0, 0, 0], t)
    print(f"u = 0 (balanced): lambda~1^2 = {l0:.3f}, Theta~ = {th0:.6f}")
    # scan grid over 3 free params
    G = [x / 10.0 for x in range(-12, 13, 2)]
    stable = []
    for u0 in G:
        for u1 in G:
            for u2 in G:
                u = [u0, u1, u2, -(u0 + u1 + u2)]
                lam, th = lam_theta(u, t)
                if lam >= 1.0:
                    stable.append((th, lam, tuple(u)))
    stable.sort(reverse=True)
    print(f"\nstable grid points (lambda~1^2 >= 1): {len(stable)}")
    print(f"{'rank':>5} {'Theta~':>10} {'lambda~1^2':>11}  u")
    for r, (th, lam, u) in enumerate(stable[:5]):
        print(f"{r:>5} {th:>10.6f} {lam:>11.4f}  {[round(x,1) for x in u]}")
    thmin = min(stable)
    print(f"  min: {thmin[0]:.6f} at lambda~1^2 = {thmin[1]:.4f}, u = {[round(x,1) for x in thmin[2]]}")
    wall = [s for s in stable if s[1] < 1.15]
    inner = [s for s in stable if s[1] > 1.4]
    if wall and inner:
        print(f"\nmean Theta~ near wall (lam<1.15): {sum(s[0] for s in wall)/len(wall):.6f}  "
              f"vs interior (lam>1.4): {sum(s[0] for s in inner)/len(inner):.6f}")
    argmax = stable[0]
    print(f"\n(i) MAX-ON-WALL: argmax has lambda~1^2 = {argmax[1]:.4f}  "
          f"-> {'ON the wall' if argmax[1] < 1.15 else 'INTERIOR (guess fails)'}")
    # (ii) log-convexity midpoint test on random segments
    bad = 0
    for _ in range(400):
        a = [rng.uniform(-1.2, 1.2) for _ in range(3)]
        b = [rng.uniform(-1.2, 1.2) for _ in range(3)]
        ua = a + [-sum(a)]
        ub = b + [-sum(b)]
        um = [(x + y) / 2 for x, y in zip(ua, ub)]
        _, ta = lam_theta(ua, t)
        _, tb = lam_theta(ub, t)
        _, tm = lam_theta(um, t)
        if math.log(tm) > (math.log(ta) + math.log(tb)) / 2 + 1e-12:
            bad += 1
    print(f"(ii) log-convexity midpoint violations: {bad}/400")
