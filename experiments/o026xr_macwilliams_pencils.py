"""MacWilliams identity for pencils (scroll note, section 24).  Exact; N = 8, p = 17, t = 1; w = 2 and 3; M = 3 and 4.

Claims asserted:
  [P] #{(a, b) in F^{2w} : a + z_i b is the syndrome of a word of weight <= t, i = 1..M}
        = p^{-(M-2)w} * sum over M-tuples (c_i) of dual codewords with sum c_i = 0 and sum z_i c_i = 0 of prod_i Khat(wt c_i),
      Khat(j) = sum_{l<=t} K_l(j) the Krawtchouk sum (the Fourier transform of the ball depends only on the weight).
  [P] the M-tuples are the combinations alpha_i c + beta_i c' of M - 2 free dual codewords; for M = 4 the weight of the
      i-th is N minus the size of the fibre of the rational function c/c' over one point of P^1 (plus common zeros).
  [T] both sides agree exactly on mu_8 and on 8 random points, for w = 2, 3 and M = 3, 4 (values printed).
  [P] the dual tuples form the tensor code RS-dual(X) (x) GRS_{M-2}(z) (scroll note, section 26; last block).
Runtime: about 2.5 minutes.
"""
import itertools, math, random
import numpy as np
random.seed(4); p, N, t = 17, 8, 1
def khat(j): return sum(sum((-1) ** s * (p - 1) ** (l - s) * math.comb(j, s) * math.comb(N - j, l - s) for s in range(l + 1)) for l in range(t + 1))
KH = np.array([khat(j) for j in range(N + 1)], dtype=object)
def run(X, w, zs):
    M = len(zs); inv = lambda a: pow(a % p, -1, p)
    ball = {tuple([0] * w)}
    for i in range(N):
        for e in range(1, p): ball.add(tuple(e * pow(X[i], j, p) % p for j in range(1, w + 1)))
    assert len(ball) == 1 + N * (p - 1)                                   # syndromes of the ball are distinct
    z1, z2 = zs[0], zs[1]; d = inv(z2 - z1); lhs = 0
    for s1 in ball:
        for s2 in ball:                                                   # b = (s2 - s1)/(z2 - z1), a = s1 - z1 b
            b = [(y - x) * d % p for x, y in zip(s1, s2)]; a = [(x - z1 * bb) % p for x, bb in zip(s1, b)]
            lhs += all(tuple((x + z * y) % p for x, y in zip(a, b)) in ball for z in zs[2:])
    # dual side: psi_3..psi_M free in F^w, psi_1, psi_2 solved from sum psi_i = 0, sum z_i psi_i = 0
    free = np.array(list(itertools.product(range(p), repeat=w)), dtype=np.int64)          # p^w vectors
    V = np.array([[pow(x, j, p) for x in X] for j in range(1, w + 1)], dtype=np.int64)    # w x N
    def wt(psi): return ((psi @ V) % p != 0).sum(axis=1)
    idx = np.array(list(itertools.product(range(len(free)), repeat=M - 2)))
    ps = [free[idx[:, i]] for i in range(M - 2)]
    S0 = sum(ps) % p; S1 = sum(z * q for z, q in zip(zs[2:], ps)) % p
    psi2 = (-(S1 - z1 * S0) * d) % p; psi1 = (-S0 - psi2) % p
    tot = 0; prod = np.ones(len(idx), dtype=object)
    for q in [psi1, psi2] + ps: prod = prod * KH[wt(q)]
    tot = int(prod.sum()); assert tot % p ** ((M - 2) * w) == 0
    return lhs, tot // p ** ((M - 2) * w)
if __name__ == "__main__":
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
    doms = {"mu_8": [pow(om, i, p) for i in range(N)], "random": random.sample(range(1, p), N)}
    for name, X in doms.items():
        for w, M in ((2, 3), (2, 4), (3, 3), (3, 4)):
            zs = random.sample(range(p), M); l, r = run(X, w, zs)
            print(f"{name:<7} w={w} M={M}: pencils with all M challenges bad = {l}, dual Krawtchouk sum = {r}"); assert l == r
    # section 26: the challenge factor {lambda : sum lambda_i = 0, sum z_i lambda_i = 0} is the generalised RS code
    # {(v_i g(z_i)) : deg g < M - 2}, v_i = 1/prod_{j != i}(z_i - z_j); so the dual tuples are a tensor code.
    for M in (4, 5, 7):
        zs = random.sample(range(p), M)
        v = [pow(math.prod((zs[i] - zs[j]) % p for j in range(M) if j != i) % p, -1, p) for i in range(M)]
        for e in range(M - 2):
            lam = [v[i] * pow(zs[i], e, p) % p for i in range(M)]
            assert sum(lam) % p == 0 and sum(z * l for z, l in zip(zs, lam)) % p == 0
    print("PASS")
