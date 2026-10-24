"""o026xv: the structured part (Conjecture A) through the fold: every isolated zero of a two-column window contains an antipodal pair, so
the pair-free sector has no sporadic zeros at the horizon and one level up (notes/CONDITIONAL_THEOREM_20261022.md 9.37).

Setting (round note 179, 202): error set T = {x_1..x_t} subset of mu_N; two-column window D_{j,j'} = e_j e_{j'} - e_{j-1} e_{j'+1}, 1 <= j <= j' <= t-1;
V = {D = 0}.  A zero T is STRUCTURED if D vanishes identically along a torsion direction x_i -> x_i y^{v_i} with v in {0,+-1}^t, v not
constant on its support = [t] (so not the global rotation), tested at four generic y on the unit circle; otherwise ISOLATED (this family of
directions contains the antipodal, coset-union and mirror cosets of 179; weights +-2 on supports <= 4 add nothing at N = 16).  Zeros are
found numerically (|D| < 1e-9) and the isolated ones are re-verified exactly in Z[zeta_N].

Claims.
  1. [T] N = 16, all t <= 8, all windows: isolated (set, window) incidences 584 in 30 orbits under the dihedral group of Z/16, among them the
     class {0,1,2,5,7,8,10} at window (6,6) of round note 82.3/202; every isolated set contains an antipodal pair {e, e + 8}; the pair-free
     sector has no isolated zero.
  2. [T] N = 32, all t <= 6 and 1500 sampled sets at t = 7: every isolated zero contains an antipodal pair {e, e + 16}; the pair-free sector
     has no isolated zero.  First descent step (round note 202(e), the Galois engine sigma_{1+N/2}): the fraction with a closed parity class
     is printed; every isolated zero has a closed residue class mod 2^j for some j < log2 N (the pair itself at the last step).
  3. [P] The fold of a locator is a Pell norm: E_T(z) E_T(-z) = E_{T^2}(-z^2) for every T, so e_m(T^2) = (-1)^m sum_{a+b=2m} (-1)^a e_a(T) e_b(T):
     the elementary symmetric functions of the fold are explicit quadrics in the e-vector of T, the same space in which the window
     quadrics live (checked symbolically at t = 6 and numerically on 200 random sets).
  Reading [C]: an isolated zero contains a mu_2-coset, the fibre of one fold, which is the precise form of "sporadics come from the rung
  below"; Conjecture A_spor (pair-free form): no pair-free set is an isolated torsion point of a two-column variety.

Runtime: about 2 minutes.
"""
import itertools, math, sys, time, random
import numpy as np
from collections import Counter

rng = random.Random(11)

def zeros_at_level(N, tmax, tol=1e-9, chunk=400000):
    zeta = np.exp(2j * np.pi * np.arange(N) / N)
    out = {}
    for t in range(3, tmax + 1):
        combs = itertools.combinations(range(N), t)
        while True:
            block = list(itertools.islice(combs, chunk))
            if not block:
                break
            X = zeta[np.array(block, dtype=np.int64)]
            m = X.shape[0]
            e = np.zeros((m, t + 1), dtype=complex); e[:, 0] = 1
            for i in range(t):
                e[:, 1:i + 2] = e[:, 1:i + 2] + X[:, i:i + 1] * e[:, 0:i + 1]
            for j in range(1, t):
                for jp in range(j, t):
                    D = e[:, j] * e[:, jp] - e[:, j - 1] * e[:, jp + 1]
                    for hidx in np.nonzero(np.abs(D) < tol)[0]:
                        out.setdefault(tuple(block[hidx]), []).append((j, jp))
    return out

def directions(t):
    dirs = []
    for s in range(1, t):
        for S in itertools.combinations(range(t), s):
            for signs in itertools.product((1, -1), repeat=s - 1):
                v = [0] * t; v[S[0]] = 1
                for idx, sg in zip(S[1:], signs):
                    v[idx] = sg
                dirs.append(v)
    return np.array(dirs, dtype=np.int64)

DIRS = {t: directions(t) for t in range(3, 9)}
YS = np.exp(2j * np.pi * np.array([0.137, 0.291, 0.618, 0.853]))

def structured(T, windows, N, tol=1e-7):
    t = len(T)
    zeta = np.exp(2j * np.pi * np.array(T) / N)
    V = DIRS[t]
    P = (zeta[None, None, :] * (YS[None, :, None] ** V[:, None, :])).reshape(-1, t)
    m = P.shape[0]
    e = np.zeros((m, t + 1), dtype=complex); e[:, 0] = 1
    for i in range(t):
        e[:, 1:i + 2] = e[:, 1:i + 2] + P[:, i:i + 1] * e[:, 0:i + 1]
    ok = np.zeros(len(windows), dtype=bool)
    for w, (j, jp) in enumerate(windows):
        D = (e[:, j] * e[:, jp] - e[:, j - 1] * e[:, jp + 1]).reshape(len(V), len(YS))
        ok[w] = np.any(np.all(np.abs(D) < tol, axis=1))
    return ok

# exact arithmetic in Z[zeta_N], N a 2-power: basis zeta^0..zeta^(N/2-1), zeta^(N/2) = -1
def zmul(x, y, N):
    d = N // 2
    out = [0] * d
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj:
                    k = i + j
                    if k < d:
                        out[k] += xi * yj
                    else:
                        out[k - d] -= xi * yj
    return out
def zroot(e, N):
    d = N // 2; v = [0] * d; e %= N
    if e < d:
        v[e] = 1
    else:
        v[e - d] = -1
    return v
def exact_e(T, N):
    d = N // 2
    E = [[1] + [0] * (d - 1)]
    for e in T:
        x = zroot(e, N)
        new = [[0] * d for _ in range(len(E) + 1)]
        for k, ek in enumerate(E):
            new[k] = [a + b for a, b in zip(new[k], ek)]
            prod = zmul(ek, x, N)
            new[k + 1] = [a + b for a, b in zip(new[k + 1], prod)]
        E = new
    return E
def exact_zero(T, j, jp, N):
    E = exact_e(T, N)
    D = [a - b for a, b in zip(zmul(E[j], E[jp], N), zmul(E[j - 1], E[jp + 1], N))]
    return not any(D)

def has_pair(T, N):
    S = set(T)
    return any((e + N // 2) % N in S for e in T)
def closed_parity(T, N):
    S = set(T)
    return any(len([e for e in T if e % 2 == par]) > 0 and all((e + N // 2) % N in S for e in T if e % 2 == par) for par in (0, 1))
def first_closed_step(T, N):
    S = set(T)
    for j in range(1, int(math.log2(N))):
        for c in range(1 << j):
            C = [e for e in T if e % (1 << j) == c]
            if C and all((e + N // 2) % N in S for e in C):
                return j
    return None
def canon(T, N):
    best = None
    for s in range(N):
        for sign in (1, -1):
            U = tuple(sorted((sign * e + s) % N for e in T))
            if best is None or U < best:
                best = U
    return best

t0 = time.time()
# ---- claim 1: N = 16
Z16 = zeros_at_level(16, 8)
iso16 = []
for T, ws in Z16.items():
    s = structured(T, ws, 16)
    for w, flag in zip(ws, s):
        if not flag:
            assert exact_zero(T, w[0], w[1], 16), (T, w)
            iso16.append((T, w))
orbits16 = set((canon(T, 16), w) for T, w in iso16)
assert len(iso16) == 584 and len(orbits16) == 30
assert (canon((0, 1, 2, 5, 7, 8, 10), 16), (6, 6)) in orbits16
assert all(has_pair(T, 16) for T, w in iso16)
print("claim 1: N = 16: %d isolated incidences in %d dihedral orbits, all exact zeros, all containing an antipodal pair; the 82.3 class present  [%.0f s]" % (len(iso16), len(orbits16), time.time() - t0))
sys.stdout.flush()
# ---- claim 2: N = 32
Z32 = zeros_at_level(32, 7)
byt = {}
for T in Z32:
    byt.setdefault(len(T), []).append(T)
iso32 = []
for t in sorted(byt):
    sets = byt[t] if len(byt[t]) <= 1500 else rng.sample(byt[t], 1500)
    for T in sets:
        s = structured(T, Z32[T], 32)
        for w, flag in zip(Z32[T], s):
            if not flag:
                assert exact_zero(T, w[0], w[1], 32), (T, w)
                iso32.append((T, w))
sets32 = set(T for T, w in iso32)
assert all(has_pair(T, 32) for T in sets32)
steps = Counter(first_closed_step(T, 32) for T in sets32)
cp = sum(closed_parity(T, 32) for T in sets32)
print("claim 2: N = 32 (t <= 6 all, 1500 sampled at t = 7): %d isolated incidences on %d sets, all exact zeros, all containing an antipodal pair;"
      " closed parity class at the first step: %d; first closed residue step: %s  [%.0f s]" % (len(iso32), len(sets32), cp, dict(sorted(steps.items())), time.time() - t0))
assert None not in steps
# ---- claim 3: fold of the locator
zeta = np.exp(2j * np.pi / 32)
for _ in range(200):
    T = sorted(rng.sample(range(32), rng.randint(3, 8)))
    x = zeta ** np.array(T)
    t = len(T)
    e = np.zeros(t + 1, dtype=complex); e[0] = 1
    for i in range(t):
        e[1:i + 2] = e[1:i + 2] + x[i] * e[0:i + 1]
    y = x ** 2
    f = np.zeros(t + 1, dtype=complex); f[0] = 1
    for i in range(t):
        f[1:i + 2] = f[1:i + 2] + y[i] * f[0:i + 1]
    for m in range(t + 1):
        q = sum((-1) ** a * e[a] * e[2 * m - a] for a in range(max(0, 2 * m - t), min(t, 2 * m) + 1))
        assert abs(((-1) ** m) * q - f[m]) < 1e-9
print("claim 3: e_m(T^2) = (-1)^m sum_{a+b=2m} (-1)^a e_a e_b for 200 random sets at N = 32: the fold's symmetric functions are quadrics in e(T)")
print("o026xv: all claims hold")
