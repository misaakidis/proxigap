r"""p = kappa 2^v: the flat case is the prime 2.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 131.
Between p - 1 = kappa 2^v (hyperbola) and p + 1 = kappa 2^v (circle) sits p = kappa 2^v (the line, the additive group): for a prime this forces p = 2, and for a field q = 2^v.
  Z1  at q = 2^v the three orders are q - 1 = 2^v - 1 (a Mersenne number: odd, the fold x -> x^2 is Frobenius, a PERMUTATION with cycle lengths dividing v),
      q = 2^v (the additive group, elementary abelian) and q + 1 = 2^v + 1 (odd): all the 2-power structure is on the flat side
  Z2  the flat domain has 2^v - 1 folds, one for each non-zero beta: q_beta(x) = x^2 + beta x is F_2-linear and 2-to-1 with fibres {x, x + beta}; the locator of a
      saturated set is a polynomial in q_beta(Y) (the pullback, with q_beta(Y) in place of Y^2)
  Z3  the fundamental vanishing sum of the flat world has THREE terms: x + y + (x + y) = 0 (a line of P^(v-1)(F_2)); every subspace of dimension >= 2 sums to zero and its
      locator is linearised -- e_j(W) = 0 unless |W| - j is a power of 2 -- so the (K1)-statement "pair-free => no record vanishes" is FALSE in the flat case
      (W pair-free for every beta outside W), and the exact structures are all subspaces: Gaussian-binomially many, against one subgroup per order on the polygon
"""
import itertools
def field(v, mod):
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a >> v & 1: a ^= mod
            b >>= 1
        return r
    return mul
def esym(T, mul):
    e = [1] + [0] * len(T)
    for x in T:
        for j in range(len(T), 0, -1): e[j] ^= mul(x, e[j - 1])
    return e
def main():
    for v, mod in ((4, 0b10011), (6, 0b1000011)):
        q = 1 << v; mul = field(v, mod)
        sq = [mul(x, x) for x in range(q)]; assert sorted(sq) == list(range(q))                   # Frobenius is a permutation
        seen = set(); lens = []
        for x in range(1, q):
            if x in seen: continue
            y, L = x, 0
            while y not in seen: seen.add(y); y = sq[y]; L += 1
            lens.append(L)
        assert all(v % L == 0 for L in lens) and (q - 1) % 2 == 1 and (q + 1) % 2 == 1
        for beta in range(1, q):                                                                 # the 2^v - 1 folds
            qb = [sq[x] ^ mul(beta, x) for x in range(q)]
            assert all(qb[x ^ y] == qb[x] ^ qb[y] for x in (1, 2, 5, 7) for y in (3, 4, 6, 9))   # linear
            fib = {}
            for x in range(q): fib.setdefault(qb[x], []).append(x)
            assert all(len(f) == 2 and f[0] ^ f[1] == beta for f in fib.values())
        # pullback: the locator of {x, x + beta} is q_beta(Y) + q_beta(x)
        beta, x = 3, 5; e = esym([x, x ^ beta], mul); assert e[1] == beta and e[2] == sq[x] ^ mul(beta, x)
        print(f"PASS Z1/Z2  q = 2^{v}: Frobenius is a permutation of the {q-1} units (cycle lengths {sorted(set(lens))}), q + 1 = {q+1} is odd; {q-1} folds x^2 + beta x, each linear and 2-to-1")
    v, mod = 6, 0b1000011; q = 64; mul = field(v, mod); cnt = 0
    import random; rng = random.Random(5)
    for d in (2, 3, 4):
        for _ in range(60):
            while True:
                basis = [rng.randrange(1, q) for _ in range(d)]
                W = {0}
                for b in basis: W |= {w ^ b for w in W}
                if len(W) == 1 << d: break
            W = sorted(W); e = esym(W, mul); t = len(W)
            s = 0
            for w in W: s ^= w
            assert s == 0
            for j in range(1, t):
                if (t - j) & (t - j - 1): assert e[j] == 0                                       # only Y^(2^i) survive
            beta = next(b for b in range(1, q) if b not in W)                                    # W is pair-free for this fold, yet almost all its records vanish
            assert all((w ^ beta) not in W for w in W); cnt += 1
    gauss = lambda n, k: 1 if k == 0 else gauss(n - 1, k - 1) * (2 ** n - 1) // (2 ** k - 1)
    print(f"PASS Z3  {cnt} random subspaces of F_64 (dim 2, 3, 4): sum zero, linearised locator (e_j = 0 unless |W| - j is a power of 2), pair-free for a fold outside W;")
    print(f"         number of subspaces of F_2^6 by dimension: {[gauss(6, k) for k in range(7)]}  (the polygon mu_64 has one subgroup of each order)")
if __name__ == "__main__":
    main()
