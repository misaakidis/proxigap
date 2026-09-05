"""O026 §100 — the transfer technique: three places in one inequality.

For h = 2^m, p = 1 (mod 2h), P a degree-1 prime of Z[zeta] over p (zeta -> g in F_p), and the family 𝒯_n of pair-free
n-sets (dilation-invariant):
(a) TRANSFER [P]:  #{T : P | e3(T)} / |𝒯_n|  =  (1/h) · avg_T #{P' | p : P' | e3(T)}      (Galois symmetry: cT silent at P
    <=> T silent at P_c) — exact, asserted at N = 16 for every n and p = 17, 97, 257;
(b) PRODUCT FORMULA [P]: since e3(T) != 0 over Z (safety(3)), #{P' | e3(T)} <= v_p(N(e3(T))) <= log_p N(e3(T)), and by
    AM-GM over the h/2 conjugate pairs and Jensen over T:
       fraction of P-silent T  <=  (1/h) avg_T log_p N(e3(T))  <=  (1/2) log_p( avg_T mean_c |e3(T)_c|^2 )  <=  (5/2) log_p n,
    the last from mean_c |e3|^2 = (1/2) sum_s (M_s - M_{s+h})^2 <= C(n,3) * max_s M_s and M_s <= C(n,2)/3;
(c) measured: the fraction is ~ 1/p (the equidistribution heuristic), the bound is a constant ~ (3/2) log_p n: TIV proper is
    the statement that the p-part of the norm of the record is small on average, avg_T v_p(N(e3(T))) ~ h/p  [C].
"""
import numpy as np, itertools, math, random
random.seed(100)

def gen_of_order(N, p):
    for g in range(2, p):
        if pow(g, N, p) == 1 and pow(g, N//2, p) != 1: return g

def e3_modp(T, g, p):
    x = [pow(g, t, p) for t in T]
    return sum(a*b*c for a, b, c in itertools.combinations(x, 3)) % p

def study(N, p, n, samples=None):
    h = N//2; cs = list(range(1, N, 2)); w = np.exp(2j*np.pi/N); g = gen_of_order(N, p)
    if samples is None:
        sets = [[s + h*e for s, e in zip(S, eps)] for S in itertools.combinations(range(h), n) for eps in itertools.product((0, 1), repeat=n)]
    else:
        sets = [[s + h*random.randint(0, 1) for s in random.sample(range(h), n)] for _ in range(samples)]
    silent = multi = 0; sumE = sumlog = 0.0
    for T in sets:
        silent += (e3_modp(T, g, p) == 0)
        multi += sum(e3_modp([c*t % N for t in T], g, p) == 0 for c in cs)
        Z = w**np.outer(cs, T); f = Z.sum(1); p2 = (w**np.outer(cs, [2*t % N for t in T])).sum(1); p3 = (w**np.outer(cs, [3*t % N for t in T])).sum(1)
        e3 = (f**3 - 3*f*p2 + 2*p3)/6
        assert abs(e3).min() > 1e-9                       # safety(3): the norm is a positive integer
        # mean_c |e3|^2 = (1/2) sum_s (M_s - M_{s+h})^2
        M = [0]*N
        for X in itertools.combinations(T, 3): M[sum(X) % N] += 1
        assert max(M) <= math.comb(n, 2)/3 + 1e-9
        E = np.mean(abs(e3)**2); assert abs(E - 0.5*sum((M[s] - M[(s+h) % N])**2 for s in range(N))) < 1e-6
        sumE += E; sumlog += math.log(np.prod(abs(e3[:h//2])**2))
    m = len(sets); frac = silent/m; transfer = multi/(m*h)
    b1 = sumlog/(m*h*math.log(p)); b2 = 0.5*math.log(sumE/m)/math.log(p); b3 = 2.5*math.log(n)/math.log(p)
    if samples is None: assert abs(frac - transfer) < 1e-12
    assert frac <= b1 + 1e-9 <= b2 + 1e-9 <= b3 + 1e-9, (frac, b1, b2, b3)
    print(f"N={N} p={p} n={n}: silent {frac:.4f} (1/p = {1/p:.4f}) | transfer {transfer:.4f} | bounds {b1:.3f} <= {b2:.3f} <= {b3:.3f}")

for p in (17, 97, 257):
    for n in (4, 5, 6, 7, 8): study(16, p, n)
for p in (97, 257):
    for n in (6, 9, 12): study(32, p, n, samples=6000)
print("OK")
