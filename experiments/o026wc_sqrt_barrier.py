#!/usr/bin/env python3
"""Round note section 219: the square-root barrier. Parametric statement; the check uses a toy field (N = 16, t = 6, p = 97 and 17).
Runtime about 10 s.

For a word g and a margin a, the window is the linear map T -> y(T) = H_g v(T) in F_p^a, with H_g the a x (t + 1) Hankel matrix of the
syndromes of g and v(T) the locator coefficients of T. S(lambda) = sum_T psi(lambda . y(T)), Coll = #{(T, T'): y(T) = y(T')}.

CLAIMS (each an assert):
 V1 [P] Parseval: sum_{lambda} |S(lambda)|^2 = p^a Coll, hence max_{lambda != 0} |S(lambda)|^2 >= |X| (1 - |X| p^{-a}) (Coll >= |X|).
        At N = 16, t = 6, a = 2, p = 97 (p^a > |X| = 8008) for 5 random words: the identity holds, max |S| exceeds sqrt(|X|(1 - |X|/p^a)),
        and it exceeds the largest fibre's deviation from the mean |X|/p^a by more than 3x, so a bound through individual sums is lossy there.
        At p = 17 (p^a < |X|) the identity holds as well.
 V2 [D] the threshold lies past the barrier: p^a > |X| at the threshold margin iff c* b/(2(b - lambda)) > H(rho), which holds whenever
        c*(rho) > 2 H(rho); with section 189's c* values (3.96, 3.25, 2.22, 1.41 at rho = 1/2, 1/4, 1/8, 1/16) it holds at every rate.
The prize is not proved.
"""
import itertools, math, random, sys, time
import numpy as np

T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)

def primitive_root(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g

def locator(T, p):
    c = [1]
    for x in T:
        c = [(a - x * b) % p for a, b in zip([0] + c, c + [0])]      # multiply by (X - x); low degree first
    return c

def V1():
    N, t, a = 16, 6, 2; out = {}
    for p in (97, 17):
        g = primitive_root(p); om = pow(g, (p - 1) // N, p); pts = [pow(om, i, p) for i in range(N)]
        sets = list(itertools.combinations(pts, t)); X = len(sets)
        V = np.array([locator(T, p) for T in sets], dtype=np.int64)            # X x (t + 1)
        rnd = random.Random(p); rows = []
        for trial in range(5):
            s = [rnd.randrange(p) for _ in range(t + a)]
            Hm = np.array([[s[i + m] for m in range(t + 1)] for i in range(a)], dtype=np.int64)
            Y = (V @ Hm.T) % p
            fib = np.zeros((p, p)); np.add.at(fib, (Y[:, 0], Y[:, 1]), 1)
            coll = float((fib ** 2).sum())
            S = np.fft.fft2(fib)                                               # S(lambda) up to conjugation of psi
            lhs = float((np.abs(S) ** 2).sum()); assert abs(lhs - p ** a * coll) < 1e-6 * lhs
            Sn = np.abs(S).copy(); Sn[0, 0] = 0; mx = float(Sn.max())
            lower = math.sqrt(X * max(0.0, 1 - X / p ** a)); assert mx >= lower - 1e-9
            dev = float(np.abs(fib - X / p ** a).max())
            rows.append((round(mx, 1), round(lower, 1), round(dev, 1)))
        out[p] = rows
    for mx, lower, dev in out[97]: assert mx > 3 * dev, out[97]
    return out

def V2():
    H = lambda x: -x * math.log2(x) - (1 - x) * math.log2(1 - x)
    cstar = {0.5: 3.96, 0.25: 3.25, 0.125: 2.22, 0.0625: 1.41}
    for rho, c in cstar.items(): assert c > 2 * H(rho), (rho, c, 2 * H(rho))
    return {rho: (c, round(2 * H(rho), 3)) for rho, c in cstar.items()}

if __name__ == "__main__":
    o1 = V1()
    print("V1 Parseval and the barrier: (max|S|, sqrt(|X|(1-|X|/p^a)), max fibre deviation) per word:", o1, stamp())
    print("V2 c* against 2H(rho):", V2())
    print("ALL CHECKS PASSED. The prize is not proved.")
