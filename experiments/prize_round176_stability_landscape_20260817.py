"""ROUND 176 -- the inverse-LO STABILITY LANDSCAPE, measured.

Rung 3 needs a SHARP stability statement: "nothing beats the crystal by more than one loop",
i.e. near-extremal configurations are near-crystal.  Whether that is provable depends on the
shape of the landscape:

  * a large SPECTRAL GAP below the extremum (crystal 35, everything else <= a few)
        -> stability is a discrete classification, plausibly provable;
  * a smooth decay (many configurations at 30, 25, 20, ...)
        -> stability is delicate and a sharp theorem is unlikely.

The landscape is exactly computable at n=16: for a syndrome W in F_p^8, the rung-1 count is
        count(W) = #{ T : sum_j c_j(T) W_{j+1} = 0 },   |T| = 7,
over all C(16,7) = 11440 divisors of X^16 - 1 of degree 7.  Since the criterion is LINEAR in W,
COORDINATE ASCENT IS EXACT: for a fixed coordinate i,
        count = #{T : A_T + v * B_T = 0},   A_T = sum_{j != i} c_j W_{j+1},  B_T = c_i,
so the best v is the MODE of {-A_T / B_T} over T with B_T != 0 -- one pass, no search.

This runs many random restarts of exact coordinate ascent and reports the distribution of local
maxima, and whether each maximum is a Mobius-involution crystal (R174).
"""
import numpy as np
from itertools import combinations
from math import comb

N, K = 16, 8
D = N - K - 1                      # |T| = 7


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


def modinv_arr(a, p):
    """elementwise a^(p-2) mod p, safe while p^2 < 2^63."""
    r = np.ones_like(a)
    b = a % p
    e = p - 2
    while e:
        if e & 1:
            r = (r * b) % p
        b = (b * b) % p
        e >>= 1
    return r


def build(p):
    al = rootn(p, N)
    L = [pow(al, i, p) for i in range(N)]
    Ts = list(combinations(range(N), D))
    C = np.zeros((len(Ts), D + 1), dtype=np.int64)
    for r, T in enumerate(Ts):
        c = [1]
        for i in T:
            nc = [0] * (len(c) + 1)
            for j, x in enumerate(c):
                nc[j] = (nc[j] - L[i] * x) % p
                nc[j + 1] = (nc[j + 1] + x) % p
            c = nc
        C[r] = c
    return L, Ts, C


def count(C, W, p):
    return int(((C @ W) % p == 0).sum())


def ascend(C, W, p, rounds=40):
    W = W.copy()
    best = count(C, W, p)
    for _ in range(rounds):
        improved = False
        for i in range(C.shape[1]):
            Wz = W.copy()
            Wz[i] = 0
            A = (C @ Wz) % p
            B = C[:, i] % p
            nz = B != 0
            base = int(((~nz) & (A == 0)).sum())
            v = ((-A[nz]) % p) * modinv_arr(B[nz], p) % p
            bc = np.bincount(v, minlength=p)
            j = int(bc.argmax())
            cand = int(bc[j]) + base
            if cand > best:
                best, W[i], improved = cand, j, True
        if not improved:
            break
    return best, W


def crystal_type(L, Ts, C, W, p):
    """is the surviving family symmetric under some Mobius involution of mu_N?"""
    surv = [Ts[r] for r in np.flatnonzero((C @ W) % p == 0)]
    if len(surv) < 3:
        return None
    idx = {v: i for i, v in enumerate(L)}
    cands = [("antipodal", lambda i: (i + N // 2) % N)]
    cands += [(f"inv c=a^{ce}", (lambda i, ce=ce: (ce - i) % N)) for ce in range(N)]
    for name, pair in cands:
        if all(sum(1 for i in T if pair(i) in T) >= D - 1 for T in surv):
            return name
    return "OTHER"


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    p = next(q for q in range(10 ** 5, 10 ** 5 + 50000) if q % N == 1 and is_prime(q))
    L, Ts, C = build(p)
    print(f"n={N} k={K} p={p};  {len(Ts)} divisors of X^{N}-1 of degree {D}; "
          f"random-W expectation {len(Ts)/p:.3f}")
    hist, types = {}, {}
    RESTARTS = 300
    for _ in range(RESTARTS):
        W0 = rng.integers(0, p, size=D + 1, dtype=np.int64)
        b, W = ascend(C, W0, p)
        hist[b] = hist.get(b, 0) + 1
        t = crystal_type(L, Ts, C, W, p)
        types.setdefault(b, {})
        types[b][t] = types[b].get(t, 0) + 1
    print(f"\nexact coordinate ascent, {RESTARTS} random restarts:")
    print(f"{'local max':>10} {'# restarts':>12}   symmetry of the surviving family")
    for b in sorted(hist, reverse=True):
        tt = ", ".join(f"{k}:{v}" for k, v in sorted(types[b].items(), key=lambda z: -z[1]))
        print(f"{b:>10} {hist[b]:>12}   {tt}")
    top = max(hist)
    below = sorted([b for b in hist if b < top], reverse=True)
    print(f"\nextremum {top};  next distinct level {below[0] if below else '-'}"
          f"  ->  SPECTRAL GAP = {top - below[0] if below else '-'}")
