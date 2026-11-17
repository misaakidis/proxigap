"""The fold puts the challenge line on the domain line (scroll note, section 20).  Exact, N = 16, p = 97, 200 random words.

Claims asserted:
  [P] Fold_z U(y) = (U(x) + U(-x))/2 + z (U(x) - U(-x))/(2x), y = x^2, is the value at z of the line through
      (x, U(x)) and (-x, U(-x)); on the diagonal z = x it returns U(x).
  [P] multilinear dictionary: U(x) = sum_e c_e x^e equals Uhat(x, x^2, x^4, x^8) with Uhat = sum_e c_e prod_j z_j^(e_j)
      (binary digits e_j); folding with z is evaluating the lowest variable at z; U lies in RS[2^m] iff Uhat does not
      involve z_{m+1}, ..., z_n.
  [P] rows of the fold differ by one function: Fold_z U - Fold_z' U = (z - z') v with v = (U(x) - U(-x))/(2x).
  [P] spin of an error: see the last block (scroll note, section 23).
Runtime: under a second.
"""
import random
random.seed(2); p, N, n = 97, 16, 4
g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
X = [pow(om, i, p) for i in range(N)]; inv = lambda a: pow(a % p, -1, p)
for _ in range(200):
    c = [random.randrange(p) for _ in range(N)]
    U = lambda x: sum(ce * pow(x, e, p) for e, ce in enumerate(c)) % p
    hat = lambda zs: sum(ce * eval_mono(e, zs) for e, ce in enumerate(c)) % p
    def eval_mono(e, zs):
        r = 1
        for j in range(n):
            if e >> j & 1: r = r * zs[j] % p
        return r
    fold = lambda z, x: ((U(x) + U(-x)) * inv(2) + z * (U(x) - U(-x)) * inv(2 * x)) % p
    z, z2 = random.sample(range(p), 2)
    for x in X:
        assert fold(x, x) == U(x) and fold(-x % p, x) == U(-x % p)
        assert hat([x, x * x % p, pow(x, 4, p), pow(x, 8, p)]) == U(x)
        assert hat([z, x * x % p, pow(x, 4, p), pow(x, 8, p)]) == fold(z, x)
        assert (fold(z, x) - fold(z2, x)) % p == (z - z2) * (U(x) - U(-x)) * inv(2 * x) % p
# section 23: the spin of an error.  An error (e, e') on the fibre {x, -x} folds to zero exactly at the challenge
# z = -x (e + e')/(e - e'); a single error at x has spin -x, a single error at -x has spin +x, both on the domain.
for _ in range(200):
    x = random.choice(X); e, e2 = random.randrange(1, p), random.randrange(p)
    if e == e2: continue
    foldE = lambda z: ((e + e2) * inv(2) + z * (e - e2) * inv(2 * x)) % p
    spin = -x * (e + e2) * inv(e - e2) % p
    assert [z for z in range(p) if foldE(z) == 0] == [spin]
    assert (e2 != 0) or spin == -x % p
    assert (spin in X) == (e2 == 0 or (e + e2) * inv(e - e2) % p in X)
print("PASS")
