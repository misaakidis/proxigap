"""O026 §103 — the audit: the prize's residue (THE_PROOF.md §9, R537–R538) against §§101–102.

R537 states the free-strata count as  (1/p) sum_lambda prod_{i<L} (1 + 2 cos(2 pi lambda w^i / p)),  main term 3^L/p,
error "governed entirely by exponential sums over mu_N".  That sum is exactly the rung-1 instance of the class-product
formula of §101: G(lambda,0,0) = prod_s (1 + 2 cos(2 pi lambda x_s/p)), and the count is #{v in {-1,0,1}^L : sum v_i w^i = 0}.

(a) IDENTITY [P]: R537's sum = the rung-1 class product = the enumeration (p = 17, L = 8).
(b) DENSE REGIME [P as marked]: |G(lambda,0,0)| <= 3^L exp(-(1/3)(L - (1/2) Re sum_{x in mu_N} psi(lambda x))), so with
    Bourgain-Glibichuk-Konyagin (h > p^eps, p^-delta <= 1/2) the count is (3^L/p)(1 + theta), |theta| <= p e^{-L/4}:
    nontrivial iff L > 4 ln p.  At p = 257, L = 128 the exact count is 3^128/257 to 16 digits.
(c) SPARSE REGIME — STRUCTURAL LIMIT [P]: Parseval gives sum_lambda |G(lambda)|^2 = p * #{(v,v') : same value} >= p * 3^L,
    so the average |G| over lambda is >= 3^{L/2}; the zero fibre is 1 + (#TIV) = (1/p) sum_lambda G(lambda), and when
    3^L < p the "main term" 3^L/p is below 1 while the fibre is >= 1: the error term carries the count and no sup-norm
    bound can certify TIV-freeness.  Demonstrated at p = 257, L = 4 (3^4 = 81 < 257): the enumerated TIV count and the
    Fourier error term (= 1 + #TIV - 3^L/p).
(d) THE ARENA: the prize's census forces 3^L <= eps* p (L = (1/2) log2 p at the menu row), i.e. the sparse regime;
    the dense boundary L > 4 ln p is never reached by a deployed field at the prize's arena.  Table printed.
"""
import numpy as np, itertools, math

def order_elem(N, p):
    for g in range(2, p):
        if pow(g, N, p) == 1 and all(pow(g, N//q, p) != 1 for q in range(2, N+1) if N % q == 0 and all(q % d for d in range(2, q))): return g

def rung1(p, L):
    N = 2*L; g = order_elem(N, p); xs = np.array([pow(g, i, p) for i in range(L)])      # w^i, i < L: class representatives
    lam = np.arange(p)
    G = np.prod(1 + 2*np.cos(2*np.pi*((lam[:, None]*xs[None, :]) % p)/p), axis=1)       # R537's product = G(lambda,0,0)
    return xs, G

# (a) identity at p = 17, L = 8
p, L = 17, 8; xs, G = rung1(p, L)
enum = sum(1 for v in itertools.product((-1, 0, 1), repeat=L) if int(np.dot(v, xs)) % p == 0)
assert abs(G.sum()/p - enum) < 1e-9, (G.sum()/p, enum)
print(f"(a) p=17 L=8: R537's sum = {G.sum()/p:.6f} = enumeration {enum} (zero fibre, v = 0 included); main term 3^L/p = {3**L/p:.2f}")

# (b) dense regime: bound chain and the p = 257, L = 128 count
for p, L in ((17, 8), (97, 16), (257, 128)):
    xs, G = rung1(p, L); N = 2*L; g = order_elem(N, p); H = np.array([pow(g, i, p) for i in range(N)])
    for lam in range(1, p):
        sub = np.exp(2j*np.pi*((lam*H) % p)/p).sum().real
        assert abs(G[lam]) <= 3**L*math.exp(-(1/3)*(L - 0.5*sub)) + 1e-9
    count = G.sum()/p; main = 3**L/p
    print(f"(b) p={p} L={L}: count = main × (1 {count/main-1:+.2e}); dense boundary L > 4 ln p = {4*math.log(p):.1f}: {'dense' if L > 4*math.log(p) else 'not dense'}")

# (c) sparse regime: Parseval and the O(1) error term
p, L = 257, 4; xs, G = rung1(p, L)
pars = (np.abs(G)**2).sum()/p; coll = sum(1 for v in itertools.product((-1, 0, 1), repeat=L) for u in itertools.product((-1, 0, 1), repeat=L) if (int(np.dot(v, xs)) - int(np.dot(u, xs))) % p == 0)
assert abs(pars - coll) < 1e-6 and pars >= 3**L
enum = sum(1 for v in itertools.product((-1, 0, 1), repeat=L) if int(np.dot(v, xs)) % p == 0)
err = enum - 3**L/p
print(f"(c) p=257 L=4 (3^L = {3**L} < p): Parseval sum|G|^2/p = {pars:.0f} = collision count, >= 3^L; zero fibre {enum} (TIVs: {enum-1}); main term {3**L/p:.3f}; Fourier error term {err:+.3f} — O(1), carries the count")

# (d) the arena
print("(d) arena: prize menu row L = log2(p)/2 versus the dense boundary 4 ln p")
for name, lp in (("BabyBear", 31), ("Goldilocks", 64), ("Stark252", 251), ("BN254", 253.6), ("BLS12-381", 254.9)):
    print(f"    {name:10s}: L_arena = {lp/2:6.1f}, dense needs L > {4*lp*math.log(2):7.1f}, 3^L_arena/p = 2^{lp/2*math.log2(3)-lp:+.1f}")
print("OK")
