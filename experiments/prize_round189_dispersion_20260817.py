"""ROUND 189 -- the DISPERSION reformulation: a principal twisted ideal lattice IS a free
lattice field on Z/h, and the given-field residual becomes one inequality about negacirculant
quadratic forms.

(1) THEOREM 189-A (verified here).  Let p = (v) be principal, L = twisted p of covolume 1, and
    take the orbit basis {zeta^j v}.  Its Gram matrix is SYMMETRIC NEGACIRCULANT,
        G_{jl} = (2/h) sum_k c_k cos(pi (2k+1)(j-l)/h),
    with eigenvalues the (twisted, normalised) conjugate profile c_k = w_k |v(sigma_k)|^2 (each
    twice).  So L = the Gaussian free field on the cycle Z/h with DISPERSION RELATION c_k;
    covolume 1 = prod c_k = 1; Z^h = the flat (decoupled) dispersion; and 188-A says
    lambda_1 = 1 forces flatness.

(2) CONJECTURE 189-B (the dispersion problem -- the final elementary form of the given-field
    residual for principal p):
        for every dispersion c > 0 with prod c_k = 1 and lambda_1(G(c)) >= 1:
            Theta_G(t) <= Theta_{Z^h}(t)  for all t > 0.
    Self-duality: Poisson swaps c -> 1/c and t -> 1/t; the cube is the SELF-DUAL point.

This script verifies 189-A against the enumerated ideal lattice, then stress-tests 189-B with
random and near-wall dispersions at h = 4 and h = 8, including the cumulative-count refinement
N_G(r) <= N_I(r).
"""
import math
import cmath
import numpy as np
from itertools import product

rng = np.random.default_rng(7)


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


def negacirc(c):
    """symmetric negacirculant with eigenvalues c_k (each twice); c has length h/2."""
    h = 2 * len(c)
    G = np.zeros((h, h))
    for j in range(h):
        for l in range(h):
            G[j, l] = (2.0 / h) * sum(ck * math.cos(math.pi * (2 * k + 1) * (j - l) / h)
                                      for k, ck in enumerate(c))
    return G


def part1_verify(h=8):
    ndom = 2 * h
    p = next(q for q in range(10 ** 4, 10 ** 4 + 40000) if q % ndom == 1 and is_prime(q))
    al = rootn(p, ndom)
    pw = [pow(al, i, p) for i in range(h)]
    B = 4
    half = h // 2
    vecs = [d for d in product(range(-B, B + 1), repeat=h)
            if any(d) and sum(x * pw[i] for i, x in enumerate(d)) % p == 0]
    EMB = [cmath.exp(1j * math.pi * (2 * k + 1) / h) for k in range(half)]

    def coefnorm(d):
        return 0.25 * sum(abs(sum(x * w ** i for i, x in enumerate(d))) ** 2 for w in EMB)

    vecs.sort(key=coefnorm)
    v = vecs[0]
    prof = [abs(sum(x * w ** i for i, x in enumerate(v))) ** 2 for w in EMB]
    Nv = 1.0
    for q in prof:
        Nv *= q
    print(f"(189-A) p={p}: shortest v = {v},  prod |v(sigma)|^2 = {Nv:.1f} vs p = {p}  "
          f"-> {'PRINCIPAL, v generates' if abs(Nv - p) < 1e-3 * p else 'not a generator'}")
    # true Gram of the orbit basis: G_{jl} = (1/4) sum_k |v_k|^2 cos(pi(2k+1)(j-l)/h)
    #                                       = negacirc(c) with c_k = (h/8)|v_k|^2
    c = [q * h / 8.0 for q in prof]
    G = negacirc(c)
    ev = sorted(np.linalg.eigvalsh(G))
    tgt = sorted(c + c)
    print(f"        eigenvalues of orbit Gram = (h/8)*profile (each twice): max dev = "
          f"{max(abs(a - b) for a, b in zip(ev, tgt)):.2e}")
    print(f"        covol check: prod c = {np.prod(c):.1f}  vs p*(h/8)^(h/2) = "
          f"{p * (h/8.0)**(h//2):.1f}")
    # isometry: multisets of norms BELOW A RADIUS COVERED BY BOTH boxes must agree
    M = np.array(list(product(range(-3, 4), repeat=h)), dtype=np.float64)
    costs = np.einsum('ij,jk,ik->i', M, G, M)
    RSAFE = 18.5          # off-integer: norms are integers, so no float-boundary loss
    a = np.sort(costs[(costs > 1e-9) & (costs <= RSAFE)])
    lat = np.sort(np.array([coefnorm(d) for d in vecs]))
    b = lat[lat <= RSAFE]
    k = min(a.size, b.size)
    dev = float(np.max(np.abs(a[:k] - b[:k]))) if k else float('nan')
    ok = a.size == b.size and k and dev < 1e-8
    print(f"        norms <= {RSAFE}: G-form {a.size} vs ideal {b.size}, "
          f"max dev = {dev:.2e}  {'ISOMETRIC' if ok else 'MISMATCH'}")


def part2_stress(h, nsamp, spreads, t=1.0, box=2):
    half = h // 2
    M = np.array(list(product(range(-box, box + 1), repeat=h)), dtype=np.float64)
    nz = ~np.all(M == 0, axis=1)
    czero = np.einsum('ij,ij->i', M, M)
    thI = 1.0 + np.exp(-math.pi * t * czero[nz]).sum()
    NI = [int((czero[nz] <= r + 1e-9).sum()) for r in range(1, 9)]
    tested = viol_t = viol_n = 0
    worst = 0.0
    for s in spreads:
        for _ in range(nsamp):
            lc = rng.normal(0, s, half)
            lc -= lc.mean()
            G = negacirc(list(np.exp(lc)))
            costs = np.einsum('ij,jk,ik->i', M, G, M)[nz]
            lam = costs.min()
            if lam < 1.0 - 1e-9:
                continue
            tested += 1
            th = 1.0 + np.exp(-math.pi * t * costs).sum()
            worst = max(worst, th / thI)
            if th > thI + 1e-9:
                viol_t += 1
            NG = [int((costs <= r + 1e-9).sum()) for r in range(1, 9)]
            if any(a > b for a, b in zip(NG, NI)):
                viol_n += 1
    print(f"(189-B) h={h}: {tested} stable dispersions tested "
          f"(spreads {spreads}); Theta violations: {viol_t};  "
          f"cumulative-count N(r) violations: {viol_n};  worst Theta ratio {worst:.4f}")


if __name__ == "__main__":
    part1_verify(8)
    print()
    part2_stress(4, 4000, (0.2, 0.5, 0.9, 1.4))
    part2_stress(8, 700, (0.2, 0.5, 0.9))
