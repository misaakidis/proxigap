"""Theorem A test at conductor 32: labels mu_16, pair parts S = 6-subsets (8008), W~_S(Y) = prod (Y - s) (deg 6), functionals on F[Y]_{<=7}.
Layer-1 piercing: det[[phi1(W), phi1(YW)], [phi2(W), phi2(YW)]] = 0 exactly (two ~2^25 primes = 1 mod 32 as proxy).
Pencil classes with root-of-unity weights (zeta_32 powers); count pierced S per pencil; compare with C(16,6)/16 = 500.5 and the
pi-pencil analogue C(15,5)/16 = 187.7."""
import itertools, sys, time, numpy as np
from sympy import nextprime
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
L = 16; T = 6; D = T + 2   # functionals on degree <= 7: 8 coefficients
def primes(k=2, start=2**25):
    q, out = start, []
    while len(out) < k:
        q = nextprime(q)
        if (q - 1) % 32 == 0: out.append(q)
    return out
PR = []
for p in primes():
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // 32, p)
        if pow(r, 16, p) != 1: break
    PR.append((p, r))
Ssets = list(itertools.combinations(range(L), T))
def tables(p, r):
    z = [pow(r, k, p) for k in range(32)]
    lab = [z[2 * m] for m in range(L)]          # mu_16 = squares
    A = np.zeros((len(Ssets), D), dtype=np.int64)
    for i, S in enumerate(Ssets):
        w = [1]
        for m in S:   # multiply by (Y - lab[m])
            nw = [0] * (len(w) + 1)
            for j, c in enumerate(w):
                nw[j + 1] = (nw[j + 1] + c) % p
                nw[j] = (nw[j] - c * lab[m]) % p
            w = nw
        A[i, :T + 1] = w
    B = np.zeros_like(A); B[:, 1:] = A[:, :-1]   # Y * W
    return z, A, B
TAB = [(p,) + tables(p, r) for p, r in PR]
def count(pencils):
    """pencils: list of (c1, c2) as functions z -> coefficient vectors (length D, entries in F_p given z table)."""
    ok = None
    for p, z, A, B in TAB:
        C1 = np.array([pc[0](z, p) for pc in pencils], dtype=np.int64).T % p   # D x K
        C2 = np.array([pc[1](z, p) for pc in pencils], dtype=np.int64).T % p
        a1 = (A @ C1) % p; b1 = (B @ C1) % p; a2 = (A @ C2) % p; b2 = (B @ C2) % p
        det = (a1 * b2 - a2 * b1) % p
        nz = ((a1 != 0) | (a2 != 0) | (b1 != 0) | (b2 != 0))
        z0 = (det == 0) & nz
        ok = z0 if ok is None else ok & z0
    return ok.sum(axis=0)
def coef(i, w=0):
    return lambda z, p: [z[w % 32] if k == i else 0 for k in range(D)]
def comb(f, g, w):
    return lambda z, p: [(a + z[w % 32] * b) % p for a, b in zip(f(z, p), g(z, p))]
def ev(y_exp, w=0, zero=False):
    # evaluation at y = 0 or y = zeta^y_exp (in mu_32), weight zeta^w
    def f(z, p):
        y = 0 if zero else z[y_exp % 32]
        return [(z[w % 32] * pow(y, k, p)) % p for k in range(D)]
    return f
results = {}
t0 = time.time()
# class pi: phi1 = [Y^0] + alpha [Y^7], phi2 = ev_y3 + beta ev_y4 (y3 in mu_16 labels, y4, alpha, beta in mu_32)
pens = []
for _ in range(4000):
    al, y3, y4, be = rng.integers(0, 32), 2 * rng.integers(0, 16), rng.integers(0, 32), rng.integers(0, 32)
    pens.append((comb(coef(0), coef(7), al), comb(ev(y3), ev(y4), be)))
results["pi-type"] = count(pens)
# class coefficient pairs: phi1 = [Y^i] + a[Y^j], phi2 = [Y^k] + b[Y^l]
pens = []
for _ in range(4000):
    i, j, k, l = rng.integers(0, D, 4); a, b = rng.integers(0, 32, 2)
    pens.append((comb(coef(i), coef(j), a), comb(coef(k), coef(l), b)))
results["coef-pairs"] = count(pens)
# class evaluation pairs: phi1 = ev_y1 + a ev_y2, phi2 = ev_y3 + b ev_y4 (y in mu_32 or 0)
pens = []
for _ in range(4000):
    ys = rng.integers(0, 33, 4); a, b = rng.integers(0, 32, 2)
    e = lambda y: ev(0, 0, True) if y == 32 else ev(y)
    pens.append((comb(e(ys[0]), e(ys[1]), a), comb(e(ys[2]), e(ys[3]), b)))
results["eval-pairs"] = count(pens)
# class mixed: phi1 coefficient pair, phi2 evaluation pair (general pi-type)
pens = []
for _ in range(4000):
    i, j = rng.integers(0, D, 2); a, b = rng.integers(0, 32, 2); ys = rng.integers(0, 32, 2)
    pens.append((comb(coef(i), coef(j), a), comb(ev(ys[0]), ev(ys[1]), b)))
results["mixed"] = count(pens)
# class sparse: three-term +-zeta functionals
def sparse():
    idx = rng.choice(D, 3, replace=False); ws = rng.integers(0, 32, 3)
    return lambda z, p: [sum(z[ws[t] % 32] for t in range(3) if idx[t] == k) % p for k in range(D)]
pens = [(sparse(), sparse()) for _ in range(4000)]
results["sparse3"] = count(pens)
for k, v in results.items():
    v = np.array(v)
    print(f"{k}: max pierced {v.max()}, mean {v.mean():.1f}, #pencils with > 188: {(v > 188).sum()}, > 500: {(v > 500).sum()}, top {sorted(v)[-5:]}")
print(f"time {time.time()-t0:.0f} s")
