"""Round note §348: Galois averaging of accidents over the primes above p (about 10 seconds).

Claims.
 (a) [P] Let p = 1 mod n (n = 2^k) and let a family of configurations C in mu_n be closed under the power maps
     x -> x^t (t odd), with an integer-coefficient determinant alpha_C in Z[zeta_n] such that sigma_t(alpha_C) =
     alpha_{C^t}.  Then the number of C with alpha_C = 0 mod P is the same for every prime P above p, and equals
     (2/n) sum_C #{P | p : P | alpha_C}.  Each alpha_C != 0 is divisible by at most k_C = log|Norm alpha_C| / log p of
     the n/2 primes, and |Norm alpha_C| <= S_C^(n/4) with S_C the trace energy (sum of squared reduced coefficients).
 (b) [T] For three disjoint 3-sets of mu_n with non-collinear cubic locators in characteristic 0 and unequal products
     (the non-product case of §347(b)), the number of odd t in [1, n) for which the locators are collinear under the
     embedding zeta -> z^t mod p is at most floor((n/4) log2(min(S_013, S_023)) / log2 p).  Checked on random samples
     at n = 16 (p = 17, 97, 113, 193), n = 32 (p = 97, 193, 353) and n = 64 (p = 193, 257). The bound is attained
     (n = 16, p = 97: two configurations; n = 32, p = 353: one).
 (c) [T] Equivariance: the collinear configurations through T1 under the root z^s are those through s.T1 under z
     (n = 16, p = 17, s = 3, 5, 7), so every prime above p sees the same total.
 (d) [P] Consequence at r (BLS12-381), S <= 108: k < 1 at level <= 128 (no accidents, §347), k < 2 at level 256 (at
     most one accidental member in every power-map orbit of 128 configurations), and a density at most
     log 108 / (2 log r) = 1.33 % of every orbit at any level.  The bound is linear in log S / log r and never
     exponentially small, so it does not reach births (H1).
"""
import itertools, math, random

SIGNS = [(1, 2, 1), (2, 0, 1), (0, 1, 1), (2, 1, -1), (0, 2, -1), (1, 0, -1)]

def energy(T, row, n):
    h = n // 2; a = [0] * h
    for i, j, s in SIGNS:
        b = sum(T[j])
        terms = list(T[i]) if row == 1 else [T[i][0] + T[i][1], T[i][0] + T[i][2], T[i][1] + T[i][2]]
        for x in terms:
            e = (x + b) % n
            if e >= h: a[e - h] -= s
            else: a[e] += s
    return sum(v * v for v in a)

def prim(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) != 1: return z

def collinear(T, Z, p):
    pts = []
    for t in T:
        x = [Z[i] for i in t]
        pts.append(((x[0] + x[1] + x[2]) % p, (x[0] * x[1] + x[0] * x[2] + x[1] * x[2]) % p, x[0] * x[1] * x[2] % p))
    u = [(pts[1][i] - pts[0][i]) % p for i in range(3)]; v = [(pts[2][i] - pts[0][i]) % p for i in range(3)]
    return all((u[i] * v[j] - u[j] * v[i]) % p == 0 for i, j in ((0, 1), (0, 2), (1, 2)))

def check_bound(n, p, samples, rng):
    z = prim(p, n); trip = list(itertools.combinations(range(n), 3))
    embs = {t: [pow(z, t * i, p) for i in range(n)] for t in range(1, n, 2)}
    big = 2147483777; Zb = [pow(prim(big, n), i, big) for i in range(n)]  # characteristic-0 proxy (§347(c))
    hits = tight = 0
    for _ in range(samples):
        T = rng.sample(trip, 3)
        if len(set(T[0]) | set(T[1]) | set(T[2])) < 9: continue
        prods = {sum(t) % n for t in T}
        if len(prods) == 1 or collinear(T, Zb, big): continue
        c = sum(collinear(T, embs[t], p) for t in embs)
        S = min(energy(T, 1, n), energy(T, 2, n))
        k = math.floor((n / 4) * math.log2(S) / math.log2(p)) if S > 1 else 0
        assert c <= k, (n, p, T, c, k)
        hits += c > 0; tight += c == k and c > 0
    return hits, tight

def census_through(T1, n, p, s):
    z = prim(p, n); Z = [pow(z, s * i, p) for i in range(n)]
    rest = [t for t in itertools.combinations(range(n), 3) if not set(t) & set(T1)]
    return sum(collinear((T1, a, b), Z, p) for a, b in itertools.combinations(rest, 2) if not set(a) & set(b))

if __name__ == "__main__":
    rng = random.Random(348)
    for n, ps in ((16, (17, 97, 113, 193)), (32, (97, 193, 353)), (64, (193, 257))):
        for p in ps:
            assert (p - 1) % n == 0
            h, t = check_bound(n, p, 20000, rng)
            print(f"(b) n={n} p={p}: configurations with accidents {h}, at the bound {t}; bound holds")
    # (c) equivariance: accidents through T1 under the root z^s equal accidents through s.T1 under z
    n, p = 16, 17
    for s_ in (3, 5, 7):
        T1s = tuple(sorted(i * s_ % n for i in (0, 1, 2)))
        lhs = census_through((0, 1, 2), n, p, s_); rhs = census_through(T1s, n, p, 1)
        assert lhs == rhs, (s_, lhs, rhs)
        print(f"(c) n=16 p=17: collinear configurations through {{0,1,2}} at root z^{s_} = through {T1s} at root z = {lhs}")
    # (d)
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; lr = math.log2(r)
    k = lambda n: (n / 4) * math.log2(108) / lr
    assert k(128) < 1 < k(256) < 2
    dens = math.log2(108) / (2 * lr); assert 0.0132 < dens < 0.0133
    print(f"(d) k(128) = {k(128):.2f}, k(256) = {k(256):.2f}, k(2^20) = {k(2**20):.0f}, density bound {100*dens:.2f} %")
    print("ok")
