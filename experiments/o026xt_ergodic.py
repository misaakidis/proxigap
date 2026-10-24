"""o026xt: ergodic-theory readings of the lemma, the exact parts (notes/CONDITIONAL_THEOREM_20261022.md 9.35).

Claims.
  1. [P] Ergodic decomposition = shells.  The rotation group Z/N acts on j-subsets of mu_N; the ergodic components of the uniform measure are the
     orbits, grouped by stabiliser into the shells f_v(j) of 9.27 (Burnside: number of orbits = (1/N) sum_g fix(g) = sum_v f_v(j) 2^v / N); checked
     at N = 16 for all j.  The time average over an orbit of the bad-set indicator is the space average over the shell: the count law per shell.
  2. [P] No mixing in time at fixed p: the diagonal map A = diag(a^k) has order N on F_p^h, and the level-d image set S is invariant under A^2
     (multiplication by b^k shifts the level-d exponent, with the sign wrap at the end), so the correlation c_i = |S ∩ A^i S| alternates: |S| for
     even i and the count NN for odd i (p = 97, W = {1, 3}: 81, 1, 81, 1, ...).  The lemma is the single odd step, not a limit in time.
  3. [P] Entropy ratio.  The Shannon entropy of the pushforward nu_N is at most d log 3 (equality iff injective) while the ambient group has
     log p^h = kappa d log 3 with kappa = (h/d) log_3 p; in the hard phase kappa > 1 the measure is entropy-deficient (ratio 1/kappa = 0.398 at the
     prize), the finite analogue of the zero-entropy case; at the horizon H(nu)/log 3^d is printed for p = 97, 113 (W = {1, 3}) and the easy case
     p = 17 (W = {1}).

Runtime: about 3 s.
"""
import itertools, math
import numpy as np

N, d, n = 16, 8, 4

def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x

# ---- claim 1: orbits of Z/N on j-subsets, Burnside, shells
masks = np.arange(1 << N)
bits = ((masks[:, None] >> np.arange(N)) & 1).astype(np.int64)
size = bits.sum(axis=1)
def rot(m, s):
    return ((m << s) | (m >> (N - s))) & ((1 << N) - 1)
def shell(Nn, j, v):
    if j % (1 << v) or (Nn >> v) < (j >> v):
        return 0
    return math.comb(Nn >> v, j >> v)
for j in range(N + 1):
    fixes = sum(int(np.sum((rot(masks, s) == masks) & (size == j))) for s in range(N))
    orbits_burnside = fixes // N
    assert fixes % N == 0
    orbits_shells = sum((shell(N, j, v) - (shell(N, j, v + 1) if v < n else 0)) * (1 << v) // N for v in range(n + 1))
    assert orbits_burnside == orbits_shells, (j, orbits_burnside, orbits_shells)
print("claim 1: Z/16-orbits of j-subsets = Burnside count = sum of shells weighted by 2^v/N, for all j (ergodic decomposition = shells)")

# ---- claim 2: A has order N; correlations of S with A^i S
p = 97; a = rou(p, N); b = a * a % p
W = (1, 3); h = 2
Vd = np.array([[pow(b, k * e, p) for e in range(d // 2)] for k in W], dtype=np.int64)
A = np.array([pow(a, k, p) for k in W], dtype=np.int64)
T4 = np.array(list(itertools.product((-1, 0, 1), repeat=d // 2)), dtype=np.int64)
S = set(map(tuple, ((T4 @ Vd.T) % p).tolist()))
assert all(pow(int(x), N, p) == 1 for x in A) and any(pow(int(x), N // 2, p) != 1 for x in A)
corr = []
pts = np.array(sorted(S), dtype=np.int64)
for i in range(N + 1):
    Ai = np.array([pow(int(x), i, p) for x in A], dtype=np.int64)
    moved = set(map(tuple, ((pts * Ai) % p).tolist()))
    corr.append(len(S & moved))
assert corr[0] == len(S) == corr[N]
assert all(c == len(S) for c in corr[0::2]) and all(c == 1 for c in corr[1::2])
print("claim 2: |S| = %d; |S ∩ A^i S| for i = 0..%d: %s; |S|^2/p^h = %.1f (A has order N: periodic, no mixing in time)" % (len(S), N, corr, len(S) ** 2 / p ** h))

# ---- claim 3: entropy of the pushforward
def entropy_ratio(p, W):
    a = rou(p, N)
    V = np.array([[pow(a, k * e, p) for e in range(d)] for k in W], dtype=np.int64)
    T8 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
    pts = (T8 @ V.T) % p
    _, counts = np.unique(pts, axis=0, return_counts=True)
    q = counts / counts.sum()
    H = -np.sum(q * np.log(q))
    return H / (d * math.log(3)), len(W) * math.log(p) / (d * math.log(3))
for p, W in ((97, (1, 3)), (113, (1, 3)), (17, (1,))):
    r, kappa = entropy_ratio(p, W)
    print("claim 3: p = %d, W = %s: H(nu)/log 3^d = %.3f, kappa = log p^h / log 3^d = %.3f" % (p, W, r, kappa))
    assert r <= 1 + 1e-9
print("         prize: 1/kappa = %.3f" % (1 / 2.513))
print("o026xt: all claims hold")
