"""
Target measurement for sharpening the fixed-w constants (fixed_w_constants.md).

The fixed-w bound Lambda_max <= C_{w,rho}(p^w/s)max(1,A) rests on rho_tilt <= 32/s^2
(from the diagonal-exact R_2 via a 4th-moment layer cake). Question: is the TRUE
rho_tilt ~ 1/s^2 (bound tight) or ~ 1/p^2 (annealed, bound ~s^2 loose)?

Measured at the boundary s ~ sqrt(p), rate 1/2, w=2:
  rho_tilt * p^2  is O(1) and NOT growing  -> true rho_tilt ~ annealed 1/p^2.
  Lambda_max/max(1,A) is O(1)-O(10)         -> true Lambda_max condensate-driven.
So the 32/s^2 bound is a factor ~s^2 loose; that s^2 is the 4th-moment (R_2)
barrier, not a constant -- closing it to annealed needs the higher energies (V).
"""
import itertools, math
import numpy as np

def primitive_root(p):
    fac = {}; n = p - 1; d = 2
    while d * d <= n:
        while n % d == 0: fac[d] = 1; n //= d
        d += 1
    if n > 1: fac[n] = 1
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g

def subgroup(p, s):
    g = primitive_root(p); h = pow(g, (p - 1) // s, p)
    return [pow(h, i, p) for i in range(s)]

def rho_tilt(p, s, q):
    G = subgroup(p, s); a = np.array(G); a2 = (a * a) % p
    x1 = np.arange(p).reshape(p, 1); x2 = np.arange(p).reshape(1, p)
    ph = np.ones((p, p), dtype=complex)
    for j in range(s):
        e = np.exp(2j * math.pi * ((x1 * int(a[j]) + x2 * int(a2[j])) % p) / p)
        ph *= (1 - q + q * e)
    return np.fft.ifft2(ph).real.max()

def lmax_ratio(p, s, m):
    G = subgroup(p, s); a = np.array(G); a2 = (a * a) % p
    X = np.zeros((p, p))
    for c in itertools.combinations(range(s), m):
        X[int(a[list(c)].sum() % p), int(a2[list(c)].sum() % p)] += 1
    A = math.comb(s, m) / p ** 2
    return X.max() / max(1.0, A), A

if __name__ == "__main__":
    print("Boundary s~sqrt(p), rate 1/2, w=2:")
    print(f"{'s':>3} {'p':>5} {'rho*p^2':>8} {'rho*s^2':>8} {'32(bound)':>9} {'Lmax/max(1,A)':>13}")
    for s, p in [(16, 257), (20, 401), (24, 577), (30, 991), (36, 1297)]:
        r = rho_tilt(p, s, 0.5); m = s // 2
        lr = f"{lmax_ratio(p, s, m)[0]:.2f}" if s <= 24 else "-"
        print(f"{s:>3} {p:>5} {r*p**2:>8.2f} {r*s**2:>8.4f} {'32':>9} {lr:>13}")
