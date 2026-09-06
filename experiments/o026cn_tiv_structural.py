"""O026 §104 — TIV-freeness, structurally: the residue at the arena is a short-vector statement in a prime ideal lattice.

For p = 1 (mod 2L), g of order 2L in F_p, the kernel lattice  Lambda = {v in Z^L : sum v_i g^i = 0 (mod p)}  is the prime
ideal P = (p, zeta - g) of Z[zeta_{2L}] written in the power basis (index p, determinant p).  A TIV is a nonzero ternary
vector of Lambda.  Facts asserted here:
(a) AM-GM / Parseval: every nonzero x in P has |N(x)| >= p and sum_c |x(zeta^c)|^2 = L * sum x_i^2, so
    lambda_1(Lambda)^2 >= p^{2/L}.  Certified TIV-freeness iff p^{2/L} > L, i.e. p > L^{L/2} (the corpus's 448-bit certificate
    at L = 128).  Computed at L = 8, p ~ 2^16 (p^{2/L} = 16 > L = 8): lambda_1^2 in [16, 27] found, no TIV.
(b) 2-adic refinement: v_2(N(v)) = v_q(v) (N(q) = 2), so a TIV needs p <= w^{L/2} / 2^{v_q(v)}; asserted on all ternary v at L = 8.
(c) The arena (L = 128, p ~ 2^256): p^{2/L} = 16 < L, so the certificate fails by a factor 8 in squared length; the Gaussian
    heuristic puts lambda_1^2 at (L/(2 pi e)) p^{2/L} = 0.94 L < L, so short non-ternary vectors are expected to exist and
    TIV-freeness is the statement that none of them is ternary — an ideal-SVP-type certification for one specific prime ideal.
(d) Small-L reality check: at L = 8 and p ~ 10^3 (not certified: L^{L/2} = 4096 > p) the heuristic 3^L/p predicts ~6 TIVs and
    there are none for every prime tested — the norms of ternary vectors are typically far below their AM-GM maximum, which
    is R534's "Poisson heuristic is locally meaningless" and R630's typical floor.
"""
import numpy as np, itertools, math
isprime = lambda n: n > 1 and all(n % d for d in range(2, int(n**0.5)+1))
def order_elem(N, p):
    for g in range(2, p):
        if pow(g, N, p) == 1 and pow(g, N//2, p) != 1: return g
L, N = 8, 16
w = np.exp(2j*np.pi/N); cs = np.arange(1, N, 2)
# (a) lattice = ideal, AM-GM bound, lambda_1 at p ~ 2^16
box = np.array(list(itertools.product(range(-3, 4), repeat=L)), dtype=np.int64); box = box[(box != 0).any(1)]; sq = (box*box).sum(1)
for p in [q for q in range(65000, 66000) if isprime(q) and q % N == 1][:6]:
    g = order_elem(N, p); xs = np.array([pow(g, i, p) for i in range(L)], dtype=np.int64)
    inlat = ((box@xs) % p == 0); sqs = sq[inlat]
    lam1 = int(sqs.min()) if len(sqs) else 28    # no vector in the box => a coordinate >= 4 => |v|^2 >= 16+... > 27
    assert lam1 >= p**(2/L) - 1e-9 and lam1 > L
    tern = ((np.abs(box[inlat]) <= 1).all(1)).sum(); assert tern == 0
    # ideal check: the lattice vectors are exactly multiples... verify a few: x in Lambda  <=>  x(g) = 0 mod p (by construction);
    # and the norm of a lattice vector is divisible by p (it lies in P)
    for v in box[inlat][:20]:
        vals = np.array([sum(int(a)*w**(c*i) for i, a in enumerate(v)) for c in cs]); nrm = np.prod(vals).real
        assert abs(nrm - round(nrm)) < 1e-3 and round(nrm) % p == 0
    print(f"(a) L=8 p={p}: lambda_1^2 = {lam1 if lam1 < 28 else '>27'} >= p^(2/L) = {p**(2/L):.2f} > L = 8: certified; TIVs 0; norms of lattice vectors divisible by p")
# (b) v_2(N(v)) = v_q(v) on all ternary v
def vq(v):   # 2-adic depth of v(zeta): least j with #{i : j subset of i (bits), v_i odd} odd  (in F_2[w]/(w^L) via zeta -> 1+w)
    for j in range(L):
        if sum(1 for i, a in enumerate(v) if a % 2 and (i & j) == j) % 2: return j
    return L
for v in itertools.product((-1, 0, 1), repeat=L):
    if not any(v): continue
    vals = np.array([sum(a*w**(c*i) for i, a in enumerate(v)) for c in cs]); nrm = round(np.prod(vals).real)
    assert nrm != 0
    a = vq(v)
    if a < L: assert (nrm >> a) & 1 == 1 and nrm % (1 << a) == 0, (v, nrm, a)
    else: assert nrm % (1 << L) == 0
print("(b) v_2(N(v)) = v_q(v) for every nonzero ternary v at L = 8: the 2-part of the norm is the depth of the vector")
# (c) arena numbers
for name, lp in (("BabyBear", 31), ("Goldilocks", 64), ("Stark252", 251), ("BLS12-381", 254.9)):
    Lr = lp/2; ratio = 2**(2*lp/Lr); gh = Lr/(2*math.pi*math.e)*ratio
    print(f"(c) {name:10s}: L = {Lr:5.1f}, p^(2/L) = {ratio:.1f} vs L (certified iff > L): {'yes' if ratio > Lr else 'no'}; Gaussian lambda_1^2 ~ {gh:.1f} = {gh/Lr:.2f} L")
# (d) L = 8, p ~ 10^3: heuristic vs reality
for p in [q for q in range(900, 1300) if isprime(q) and q % N == 1]:
    g = order_elem(N, p); xs = [pow(g, i, p) for i in range(L)]
    cnt = sum(1 for v in itertools.product((-1, 0, 1), repeat=L) if any(v) and sum(a*b for a, b in zip(v, xs)) % p == 0)
    assert cnt == 0 and p < L**(L/2)
print("(d) L=8, p in [900,1300] (uncertified: p < L^(L/2) = 4096): heuristic 3^L/p ~ 5-7 TIVs, actual 0 for every prime")
print("OK")
