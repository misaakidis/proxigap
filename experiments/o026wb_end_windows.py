#!/usr/bin/env python3
"""Round note section 218: end windows are equidistributed modulo p. Parametric statements; the checks use toy fields only
(N = 16, 64 with p = 97, 193), as instances of the identities and of the inequality. Runtime about 80 s.

Objects: p = 1 (mod N), mu_N inside F_p^*, psi(y) = exp(2 pi i y / p), X = t-subsets of mu_N, tau = t/N <= 1/2,
P(T) = (p_1(T), ..., p_d(T)) the first d power sums, f_xi(x) = sum_k xi_k x^k, w_xi(x) = psi(f_xi(x)).

CLAIMS (each an assert):
 V1 [P] amplification lemma: for unimodular w in C^N with power sums P_k, |e_t(w)| <= min_{0<r<1} r^{-t} exp(sum_k |P_k| r^k / k)
        (500 random unimodular vectors and 200 vectors w_xi, N = 16 and 64; series truncated with an explicit tail bound).
 V2 [P] the characteristic function of the power-sum vector factors: sum_{T in X} psi(xi . P(T)) = e_t(w_xi)
        (exact on all of X at N = 16, t = 6, p = 97: every xi for d = 1 and 400 xi for d = 2).
 V3 [P] the consequence: if max_{xi != 0} |sum_{mu_N} psi(f_xi)| <= eta N with eta < 1 - tau, then
        |sum_T psi(xi . P(T))| <= (N + 1) C(N, t) exp(-N (kappa(tau, eta) - eps_p)), kappa = H_e(tau) - tau ln(1 + eta/tau) - eta ln(1 + tau/eta),
        so every fibre of P has C(N, t)/p^d (1 + O(p^d (N + 1) e^{-N kappa})) members. Checked at N = 64, t = 16, p = 193, d = 1 and 2:
        the measured eta is below the Weil bound d sqrt(p)/N, the measured max |Phi| is below the bound, and the fibre sizes of P computed
        by dynamic programming deviate from C(N, t)/p^d by at most max |Phi|.
The prize is not proved.
"""
import itertools, math, random, sys, time
import numpy as np

T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)

def esym_t(w, t):
    e = np.zeros(t + 1, dtype=complex); e[0] = 1
    for x in w:
        e[1:] = e[1:] + x * e[:-1]
    return e[t]

def cauchy_bound(w, t, kmax=4000):
    N = len(w); best = float('inf')
    P = [abs(np.sum(w ** k)) for k in range(1, kmax + 1)]
    for r in np.linspace(0.02, 0.98, 97):
        s = sum(P[k - 1] * r ** k / k for k in range(1, kmax + 1)) + N * r ** (kmax + 1) / ((kmax + 1) * (1 - r))
        best = min(best, -t * math.log(r) + s)
    return math.exp(best)

def V1(seed=1):
    rnd = np.random.default_rng(seed); n = 0
    for N in (16, 64):
        for _ in range(250):
            w = np.exp(2j * np.pi * rnd.random(N)); t = int(rnd.integers(1, N // 2 + 1))
            assert abs(esym_t(w, t)) <= cauchy_bound(w, t, 600) * (1 + 1e-9); n += 1
    for (N, p) in ((16, 97), (64, 193)):
        g = primitive_root(p); om = pow(g, (p - 1) // N, p); pts = [pow(om, i, p) for i in range(N)]
        for _ in range(100):
            xi = int(rnd.integers(1, p)); w = np.exp(2j * np.pi * np.array([xi * x % p for x in pts]) / p)
            t = int(rnd.integers(1, N // 2 + 1)); assert abs(esym_t(w, t)) <= cauchy_bound(w, t, 3 * p) * (1 + 1e-9); n += 1
    return n

def primitive_root(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g

def V2():
    N, t, p = 16, 6, 97; g = primitive_root(p); om = pow(g, (p - 1) // N, p); pts = [pow(om, i, p) for i in range(N)]
    sets = list(itertools.combinations(pts, t)); P1 = np.array([sum(T) % p for T in sets]); P2 = np.array([sum(x * x for x in T) % p for T in sets])
    n = 0
    for xi in range(p):
        lhs = np.sum(np.exp(2j * np.pi * (xi * P1 % p) / p)); w = np.exp(2j * np.pi * np.array([xi * x % p for x in pts]) / p)
        assert abs(lhs - esym_t(w, t)) < 1e-6 * len(sets); n += 1
    rnd = random.Random(2)
    for _ in range(400):
        a, b = rnd.randrange(p), rnd.randrange(p)
        lhs = np.sum(np.exp(2j * np.pi * ((a * P1 + b * P2) % p) / p))
        w = np.exp(2j * np.pi * np.array([(a * x + b * x * x) % p for x in pts]) / p)
        assert abs(lhs - esym_t(w, t)) < 1e-6 * len(sets); n += 1
    return n

def kappa(tau, eta): return -tau * math.log(tau) - (1 - tau) * math.log(1 - tau) - tau * math.log(1 + eta / tau) - eta * math.log(1 + tau / eta)

def V3():
    N, t, p = 64, 16, 193; tau = t / N; g = primitive_root(p); om = pow(g, (p - 1) // N, p); pts = np.array([pow(om, i, p) for i in range(N)])
    C = math.comb(N, t); out = {}
    for d in (1, 2):
        xis = [(a,) for a in range(1, p)] if d == 1 else [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
        etas = []; phis = []
        for xi in xis:
            f = sum(c * pts ** (k + 1) for k, c in enumerate(xi)) % p; w = np.exp(2j * np.pi * f / p)
            etas.append(abs(w.sum()) / N); phis.append(abs(esym_t(w, t)))
        eta = max(etas); assert eta <= d * math.sqrt(p) / N + 1e-12 and eta < 1 - tau
        rstar = tau / (tau + eta); epsp = math.log(1 / (1 - rstar ** p)) / p
        bound = (N + 1) * C * math.exp(-N * (kappa(tau, eta) - epsp)); mphi = max(phis); assert mphi <= bound
        # fibre sizes of P by dynamic programming over the points: counts[size][value]
        if d == 1:
            cnt = np.zeros((t + 1, p), dtype=object); cnt[0, 0] = 1
            for x in pts:
                for s in range(t, 0, -1): cnt[s] = cnt[s] + np.roll(cnt[s - 1], int(x))
            fib = cnt[t].astype(float)
        else:
            cnt = np.zeros((t + 1, p, p), dtype=np.float64); cnt[0, 0, 0] = 1
            for x in pts:
                x1, x2 = int(x), int(x) * int(x) % p
                for s in range(t, 0, -1): cnt[s] += np.roll(np.roll(cnt[s - 1], x1, axis=0), x2, axis=1)
            fib = cnt[t]
        dev = float(np.max(np.abs(fib - C / p ** d))); assert dev <= mphi * (1 + 1e-6) + 1, (d, dev, mphi)
        out[d] = dict(eta=round(eta, 4), weil=round(d * math.sqrt(p) / N, 4), max_phi_over_C=mphi / C, bound_over_C=bound / C,
                      max_dev_over_mean=dev / (C / p ** d))
    return out

if __name__ == "__main__":
    n1 = V1(); print("V1 amplification lemma: %d vectors" % n1, stamp()); sys.stdout.flush()
    n2 = V2(); print("V2 characteristic function = e_t(w_xi): %d exact identities" % n2, stamp()); sys.stdout.flush()
    o3 = V3()
    for d, r in o3.items(): print("V3 d = %d:" % d, {k: (float('%.3g' % v) if isinstance(v, float) else v) for k, v in r.items()}, stamp())
    print("ALL CHECKS PASSED. The prize is not proved.")
