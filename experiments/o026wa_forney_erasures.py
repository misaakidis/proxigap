#!/usr/bin/env python3
"""Round note section 216: a defect is an erasure (Forney's modified syndromes). Exact arithmetic in Z[zeta_N] (N a power of two,
integer vectors modulo X^{N/2} + 1); no prime and no field size enters. Runtime about 10 s.

Gap form: Q_f(X) = sum_p s_p X^{R-1-p}; row j < a of the window on T is E_j(f)(T) = [X^{R-1-j}](Q_f sigma_T).
Modified word: for S, Q_{f_S} := the part of X^{-|S|} Q_f sigma_S in degrees [0, R - |S|) (Forney's modified syndromes).

CLAIMS (each an assert):
 V1 [P] for every T, every S inside T and every pencil (u, w) at redundancy R and margin a, the window matrix of T for (u, w) equals the
        window matrix of T minus S for (u_S, w_S) at redundancy R - |S| and the same margin; so T is bad with challenge gamma iff T minus S
        is bad with the same gamma for the modified pencil of the code of rate rho + |S|/N (400 random cases, N = 16 and 32, exact).
 V2 [T] lane L's 26 sporadic orbit representatives at (32, 14) (line u = d7, w = d15): with S the antipodal-free part, the bulk T minus S is
        an antipodal union that is bad, with the same challenge, for the modified pencil; so each is a coset-family set (source (A)) of an
        ordinary pencil at the rate raised by |S|/32 (|S| in {4, 6, 8, 10}).
The prize is not proved.
"""
import itertools, json, random, sys, time
import numpy as np

T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)

class Cyc:
    def __init__(self, N): self.N = N; self.H = N // 2
    def zeta(self, e):
        e %= self.N; v = np.zeros(self.H, dtype=np.int64)
        if e < self.H: v[e] = 1
        else: v[e - self.H] = -1
        return v
    def zero(self): return np.zeros(self.H, dtype=np.int64)
    def mul(self, a, b):
        c = np.convolve(a, b); r = c[:self.H].copy(); r[:self.H - 1] -= c[self.H:]; return r

def pmul(C, A, B):
    out = [C.zero() for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        if not a.any(): continue
        for j, b in enumerate(B):
            if b.any(): out[i + j] = out[i + j] + C.mul(a, b)
    return out
def locator(C, exps, step=1):
    """sigma(X) = prod (X - zeta^{step*e}) as a coefficient list (low degree first)."""
    P = [C.zeta(0)]
    for e in exps: P = pmul(C, P, [-C.zeta(step * e), C.zeta(0)])
    return P
def coef(C, P, d): return P[d] if 0 <= d < len(P) else C.zero()
def Qpoly(C, R, f):
    Q = [C.zero() for _ in range(R)]
    for p, s in f.items(): Q[R - 1 - p] = Q[R - 1 - p] + s * C.zeta(0)
    return Q

def window_direct(C, R, a, f, T):
    P = pmul(C, Qpoly(C, R, f), locator(C, T)); return [coef(C, P, R - 1 - j) for j in range(a)]
def window_descent(C, R, a, f, S, U, M):
    """U: exponents of points of mu_{N/M} written as exponents of zeta_N (multiples of M)."""
    P = pmul(C, Qpoly(C, R, f), locator(C, S)); sU = locator(C, U)          # sigma_U in the variable Y = X^M
    out = []
    for j in range(a):
        d = R - 1 - j; l, r = divmod(d, M)
        Pr = [coef(C, P, M * i + r) for i in range((len(P) - r + M - 1) // M)]
        out.append(coef(C, pmul(C, Pr, sU), l))
    return out

LINE = dict(N=32, t=14, a=2, u={7: 1}, w={15: 1})
def bad_and_gamma(C, Mu, Mw):
    """margin 2: rank <= 1 and w-row nonzero; returns (bad, gamma as (num, den) pair of Z[zeta] elements) for the column ratio."""
    minor = C.mul(Mu[0], Mw[1]) - C.mul(Mu[1], Mw[0])
    if minor.any(): return False, None
    if not (Mw[0].any() or Mw[1].any()): return False, None
    j = 0 if Mw[0].any() else 1
    return True, (tuple(-Mu[j]), tuple(Mw[j]))
def same_ratio(C, g1, g2):
    return not (C.mul(np.array(g1[0]), np.array(g2[1])) - C.mul(np.array(g2[0]), np.array(g1[1]))).any()

def split_antipodal(T, N):
    s = set(T); pairs = sorted(x for x in T if x < N // 2 and x + N // 2 in s); S = sorted(x for x in T if (x + N // 2) % N not in s)
    return pairs, S

# lane L's 26 sporadic Aff(Z/32)-orbit representatives of the window (0, 7) at t = 14 (section 198 census, classify_N32.json)
REPS = json.loads('[[0, 1, 2, 3, 4, 5, 6, 7, 10, 17, 19, 21, 22, 23], [0, 1, 2, 3, 4, 5, 6, 9, 12, 18, 20, 21, 22, 24], [0, 1, 2, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24], [0, 1, 2, 4, 6, 7, 8, 10, 11, 12, 15, 22, 23, 24], [0, 1, 2, 3, 5, 6, 7, 8, 9, 16, 18, 22, 23, 24], [0, 1, 2, 3, 4, 6, 7, 11, 12, 18, 20, 22, 23, 24], [0, 1, 3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 19, 25], [0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 16, 17, 19, 25], [0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 14, 18, 20, 25], [0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 20, 21, 25], [0, 1, 3, 4, 5, 6, 7, 8, 9, 11, 16, 21, 23, 25], [0, 1, 2, 3, 4, 6, 7, 9, 12, 17, 19, 22, 23, 25], [0, 1, 2, 3, 5, 6, 7, 11, 14, 19, 21, 22, 23, 25], [0, 1, 2, 3, 6, 11, 16, 17, 18, 19, 21, 22, 23, 25], [0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 17, 22, 24, 25], [0, 1, 2, 3, 5, 6, 8, 9, 11, 16, 18, 22, 24, 25], [0, 1, 2, 3, 7, 13, 14, 15, 17, 19, 21, 23, 24, 25], [0, 1, 2, 3, 6, 8, 9, 15, 16, 18, 22, 23, 24, 25], [0, 1, 2, 3, 6, 10, 11, 12, 13, 16, 18, 19, 20, 26], [0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 18, 22, 26], [0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26], [0, 1, 2, 3, 6, 11, 12, 16, 18, 19, 20, 22, 23, 26], [0, 2, 3, 4, 5, 6, 7, 10, 14, 19, 21, 22, 23, 26], [0, 1, 3, 5, 7, 12, 16, 17, 19, 20, 21, 22, 23, 26], [0, 1, 2, 7, 8, 12, 14, 16, 17, 20, 22, 23, 24, 26], [0, 1, 2, 3, 6, 9, 11, 12, 13, 18, 19, 23, 25, 26]]')

# lane L's 26 sporadic Aff(Z/32)-orbit representatives of the window (0, 7) at t = 14 (section 198 census)
REPS = json.loads('[[0, 1, 2, 3, 4, 5, 6, 7, 10, 17, 19, 21, 22, 23], [0, 1, 2, 3, 4, 5, 6, 9, 12, 18, 20, 21, 22, 24], [0, 1, 2, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24], [0, 1, 2, 4, 6, 7, 8, 10, 11, 12, 15, 22, 23, 24], [0, 1, 2, 3, 5, 6, 7, 8, 9, 16, 18, 22, 23, 24], [0, 1, 2, 3, 4, 6, 7, 11, 12, 18, 20, 22, 23, 24], [0, 1, 3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 19, 25], [0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 16, 17, 19, 25], [0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 14, 18, 20, 25], [0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 20, 21, 25], [0, 1, 3, 4, 5, 6, 7, 8, 9, 11, 16, 21, 23, 25], [0, 1, 2, 3, 4, 6, 7, 9, 12, 17, 19, 22, 23, 25], [0, 1, 2, 3, 5, 6, 7, 11, 14, 19, 21, 22, 23, 25], [0, 1, 2, 3, 6, 11, 16, 17, 18, 19, 21, 22, 23, 25], [0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 17, 22, 24, 25], [0, 1, 2, 3, 5, 6, 8, 9, 11, 16, 18, 22, 24, 25], [0, 1, 2, 3, 7, 13, 14, 15, 17, 19, 21, 23, 24, 25], [0, 1, 2, 3, 6, 8, 9, 15, 16, 18, 22, 23, 24, 25], [0, 1, 2, 3, 6, 10, 11, 12, 13, 16, 18, 19, 20, 26], [0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 18, 22, 26], [0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26], [0, 1, 2, 3, 6, 11, 12, 16, 18, 19, 20, 22, 23, 26], [0, 2, 3, 4, 5, 6, 7, 10, 14, 19, 21, 22, 23, 26], [0, 1, 3, 5, 7, 12, 16, 17, 19, 20, 21, 22, 23, 26], [0, 1, 2, 7, 8, 12, 14, 16, 17, 20, 22, 23, 24, 26], [0, 1, 2, 3, 6, 9, 11, 12, 13, 18, 19, 23, 25, 26]]')

def modified(C, R, f, S):
    P = pmul(C, Qpoly(C, R, f), locator(C, S)); s = len(S)
    return [coef(C, P, k + s) for k in range(R - s)]
def window_poly(C, R, a, Q, T):
    P = pmul(C, Q, locator(C, T)); return [coef(C, P, R - 1 - j) for j in range(a)]

def V1(trials=400, seed=1):
    rnd = random.Random(seed); n = 0
    for _ in range(trials):
        N = rnd.choice([16, 32]); C = Cyc(N); t = rnd.randint(2, min(12, N - 2)); a = rnd.randint(1, 4); R = t + a
        T = rnd.sample(range(N), t); S = rnd.sample(T, rnd.randint(0, t)); Tp = [x for x in T if x not in S]
        for _f in range(2):
            f = {p: rnd.choice([1, -1, 2, 3]) for p in rnd.sample(range(R), rnd.randint(1, min(4, R)))}
            A = window_poly(C, R, a, Qpoly(C, R, f), T); B = window_poly(C, R - len(S), a, modified(C, R, f, S), Tp)
            assert all(not (x - y).any() for x, y in zip(A, B)), (N, T, S, f); n += 1
    return n

def V2():
    N, t, a = LINE['N'], LINE['t'], LINE['a']; R = t + a; C = Cyc(N); sizes = []
    for T in REPS:
        bad, g = bad_and_gamma(C, *[window_poly(C, R, a, Qpoly(C, R, LINE[k]), T) for k in ('u', 'w')]); assert bad
        pairs, S = split_antipodal(T, N); bulk = sorted(pairs + [x + N // 2 for x in pairs])
        assert all((x + N // 2) % N in bulk for x in bulk)
        Rp = R - len(S)
        bad2, g2 = bad_and_gamma(C, *[window_poly(C, Rp, a, modified(C, R, LINE[k], S), bulk) for k in ('u', 'w')])
        assert bad2 and same_ratio(C, g, g2); sizes.append(len(S))
    return len(REPS), sorted(set(sizes))

if __name__ == "__main__":
    n1 = V1(); print("V1 modified syndromes: %d window matrices exact" % n1, stamp()); sys.stdout.flush()
    n2, sz = V2(); assert n2 == 26 and sz == [4, 6, 8, 10], (n2, sz)
    print("V2 the 26 sporadic representatives are bad antipodal unions of their modified pencils; defect sizes", sz, stamp())
    print("ALL CHECKS PASSED. The prize is not proved.")
