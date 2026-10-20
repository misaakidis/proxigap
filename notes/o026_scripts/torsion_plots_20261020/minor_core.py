"""minor_core.py -- exact arithmetic for the margin-2 window minor on random error sets of mu_N (lane L plots).

Object (the framework's horizon minor, plots of conjB_plots_20261020 at N = 16): rate 1/2, k = N/2, margin a = 2, t = N/2 - 2,
  D(T) = D_{j,j'}(T) = e_j(T) e_{j'}(T) - e_{j-1}(T) e_{j'+1}(T),  (j, j') = (N/4 - 3, N/4)
(the framework's D_n = e_{2n} e_{2n-3} - e_{2n-4} e_{2n+1} with n = N/8; at N = 16 this is e_1 e_4 - e_5).
Z[zeta_N] = Z[x]/(x^n + 1), n = N/2, power basis; T is a set of exponents s (points zeta^s).
Exact: D(T) (Python ints), the norm N(D(T)) by the tower N_{K/K'}(alpha) = alpha(x) alpha(-x) = beta(x^2).
Embeddings sigma_k (k odd) by FFT in float64, refined with mpmath when sum_k log|sigma_k| disagrees with the exact norm."""
import math, random
import numpy as np

def window(N):
    return N // 4 - 3, N // 4

def esyms(N, T, mmax):
    """e_0..e_mmax of T as lists of Python ints (length n each); E_T(z) = prod (1 + zeta^s z)."""
    n = N // 2
    E = [[0] * n for _ in range(mmax + 1)]
    E[0][0] = 1
    deg = 0
    for s in T:
        s %= N
        sign = 1
        if s >= n: s -= n; sign = -1
        top = min(deg + 1, mmax)
        for m in range(top, 0, -1):
            prev = E[m - 1]; cur = E[m]
            # cur += sign * zeta^s * prev   (negacyclic shift by s)
            if sign == 1:
                for i in range(n - s): cur[i + s] += prev[i]
                for i in range(n - s, n): cur[i + s - n] -= prev[i]
            else:
                for i in range(n - s): cur[i + s] -= prev[i]
                for i in range(n - s, n): cur[i + s - n] += prev[i]
        deg += 1
    return E

def nmul(a, b):
    """negacyclic product in Z[x]/(x^n + 1), Python ints."""
    n = len(a); r = [0] * (2 * n)
    for i, ai in enumerate(a):
        if ai:
            for k, bk in enumerate(b):
                if bk: r[i + k] += ai * bk
    return [r[i] - r[i + n] for i in range(n)]

def minor(N, T):
    j, jp = window(N)
    E = esyms(N, T, jp + 1)
    p1 = nmul(E[j], E[jp]); p2 = nmul(E[j - 1], E[jp + 1])
    return [x - y for x, y in zip(p1, p2)]

def norm(c):
    """exact N_{Q(zeta_N)/Q} of the element with power-basis coefficients c (length n = N/2, a power of two)."""
    a = list(c)
    while len(a) > 1:
        am = [(-x if i % 2 else x) for i, x in enumerate(a)]
        p = nmul(a, am)
        a = p[0::2]          # p is even in x: p(x) = beta(x^2), beta in Z[y]/(y^{n/2} + 1)
    return a[0]

def v2(m):
    m = abs(m)
    return (m & -m).bit_length() - 1 if m else None

def log2abs_int(m):
    m = abs(m)
    if m == 0: return float('-inf')
    b = m.bit_length()
    if b <= 1000: return math.log2(m)
    return (b - 53) + math.log2(m >> (b - 53))

def embeddings_log2(c, N, exact_log2norm=None, tol=1e-6):
    """log2|sigma_k(alpha)| for the n/2 pair-class representatives k = 1, 3, ..., N/2 - 1 (each pair counted once).
    float64 FFT; mpmath refinement if 2*sum disagrees with the exact log2|N| by more than tol."""
    n = N // 2
    cf = np.array([float(x) for x in c] + [0.0] * (N - n))
    vals = N * np.fft.ifft(cf)            # sum_i c_i e^{2 pi i i k / N}
    ks = np.arange(1, N // 2, 2)
    with np.errstate(divide='ignore'):
        L = np.log2(np.abs(vals[ks]))
    if exact_log2norm is not None and (not np.all(np.isfinite(L)) or abs(2 * L.sum() - exact_log2norm) > tol):
        import mpmath as mp
        mp.mp.prec = 200
        pw = [mp.expjpi(mp.mpf(2 * m) / N) for m in range(N)]
        nz = [(i, mp.mpf(ci)) for i, ci in enumerate(c) if ci]
        L = np.array([float(mp.log(abs(mp.fsum(ci * pw[(i * int(k)) % N] for i, ci in nz)), 2)) for k in ks])
        assert abs(2 * L.sum() - exact_log2norm) < 1e-6, ("embedding refinement failed", 2 * L.sum(), exact_log2norm)
    return L

def random_T(N, t, rng):
    return sorted(rng.sample(range(N), t))

# ------------------------------------------------------------------ set types (T3)
def antipodal_bulk(N, T):
    """(A, S) with A the antipodally closed part, S the rest."""
    S = set(T); h = N // 2
    A = sorted(x for x in T if (x + h) % N in S)
    R = sorted(x for x in T if (x + h) % N not in S)
    return A, R

def is_reflection_symmetric(N, T):
    S = set(T)
    for kap in range(N):
        if all((kap - x) % N in S for x in T): return True
    return False

def set_type(N, T):
    A, R = antipodal_bulk(N, T)
    if len(R) == 2: return 'B2'
    if is_reflection_symmetric(N, T): return 'R'
    return 'G'

def rot_class(N, A):
    """canonical rotation class of a set of exponents."""
    return min(tuple(sorted((x + r) % N for x in A)) for r in range(N))

def dihedral_class(N, T):
    best = None
    for r in range(N):
        for s in (1, -1):
            img = tuple(sorted((s * x + r) % N for x in T))
            if best is None or img < best: best = img
    return best
