"""Hole identity (§52): for E = pi^{-1}(I) minus {x0}, y1 = x0^M in I, I' = I minus {y1},
c_r(w) = sum_x w(x) Lambda_E(x) x^r = sum_{t<M} x0^t Phi_{I'}(W_{r+M-1-t}),  W_c(y) = sum_{x^M=y} w(x) x^c,
Phi_{I'}(f) = sum_{y not in I'} Lambda'_{I'}(y) f(y).  Hence if the 2M-vector (Phi_{I'}(W_s))_{s=1..2M} of u + z v
vanishes, every hole (y1 outside I', x0 in its coset) gives the same challenge z.  Exact mod p = 2013265921.
"""
import random, sys
sys.path.insert(0, 'experiments')
from o026zzze_defect_filter import P, root_of_unity, locator, peval

rng = random.Random(52)
for N, M in ((32, 4), (64, 8), (64, 4)):
    Np = N // M
    w0 = root_of_unity(N); dom = [pow(w0, i, P) for i in range(N)]
    ydom = [pow(dom[i], M, P) for i in range(Np)]
    fib = {j: [j + t * Np for t in range(M)] for j in range(Np)}
    a = M + 1
    for trial in range(5):
        w = [rng.randrange(P) for _ in range(N)]
        I = rng.sample(range(Np), Np // 2 - 1)
        j1 = rng.choice(I); x0 = rng.choice(fib[j1])
        E = [x for j in I for x in fib[j] if x != x0]
        lam = locator([dom[x] for x in E])
        Ip = [j for j in I if j != j1]
        lamp = locator([ydom[j] for j in Ip])
        W = lambda c: [sum(w[x] * pow(dom[x], c, P) for x in fib[j]) % P for j in range(Np)]
        Phi = lambda f: sum(peval(lamp, ydom[j]) * f[j] for j in range(Np) if j not in Ip) % P
        phis = {s: Phi(W(s)) for s in range(1, 2 * M + 1)}
        for r in range(1, a + 1):
            lhs = sum(w[x] * peval(lam, dom[x]) * pow(dom[x], r, P) for x in range(N)) % P
            rhs = sum(pow(dom[x0], t, P) * phis[r + M - 1 - t] for t in range(M)) % P
            assert lhs == rhs, (N, M, r)
    print(f"N={N} M={M}: hole identity exact for r = 1..M+1 (5 random words and supports)")
