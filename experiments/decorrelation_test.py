"""Test the DECORRELATION LEMMA directly: after removing structural (coset)
subsets, is every E_2 fiber Poisson-scale (annealed), i.e. is the GAS max small?

The lemma says the only poly-large fibers are the coset condensate. Equivalent
combinatorial form: X_{(z1,z2)} = sum_T N(T,z1) M(T,z2) telescopes to annealed
off the condensate, where N = signed-sum (sign layer), M = profile subset-sum.

For each z, split the fiber into structural (subset is a mu_d-coset union) and
gas. Report:
  Lambda_max      = max_z X_z            (dominated by condensate at z=0-orbit)
  Lambda_gas      = max_z (X_z - struct) (the decorrelation target)
  A               = C(s,m)/p^2           (annealed)
  Poisson tail k* = least k with p^2 * P(Pois(A) >= k) < 1  (expected max)
If Lambda_gas ~ k* (Poisson tail, polylog), the lemma is TRUE and the max is
purely the structural condensate.
"""
import itertools, math
from math import comb
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def poisson_tail_max(A, cells):
    # least k with cells * P(Pois(A) >= k) < 1
    if A <= 0: return 1
    k = 0; term = math.exp(-A); cdf = term
    while True:
        k += 1
        term *= A / k
        cdf += term
        tail = 1 - cdf + term  # P(X>=k) approx; use survival
        surv = 1 - (cdf - term)
        if cells * surv < 1:
            return k
        if k > 200: return k


def run(p, s, mlist):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    roots = [powmod(zeta, i, p) for i in range(s)]
    divs = [d for d in range(2, s) if s % d == 0]

    def is_coset(idx):
        st = set(idx)
        for d in divs:
            step = s // d
            if all(((i + step) % s) in st for i in idx): return True
        return False

    print(f"=== mu_{s} in F_{p} ===")
    for m in mlist:
        if comb(s, m) > 3_000_000:
            print(f"  m={m}: C={comb(s,m)} skip"); continue
        fib = defaultdict(int); fibs = defaultdict(int)
        for M in itertools.combinations(range(s), m):
            z1 = sum(roots[i] for i in M) % p
            z2 = sum(roots[i] * roots[i] for i in M) % p
            fib[(z1, z2)] += 1
            if is_coset(M): fibs[(z1, z2)] += 1
        Lmax = max(fib.values())
        Lgas = 0; gasZ = None
        for z, v in fib.items():
            gas = v - fibs.get(z, 0)
            if gas > Lgas: Lgas = gas; gasZ = z
        A = comb(s, m) / p ** 2
        kstar = poisson_tail_max(A, p * p)
        struct_at_max = fibs.get(max(fib, key=lambda k: fib[k]), 0)
        print(f"  m={m:2d}  C={comb(s,m):>7}  A={A:8.4f}  "
              f"Lambda_max={Lmax:>4} (struct there={struct_at_max})  "
              f"Lambda_GAS={Lgas:>3} at {'0' if gasZ==(0,0) else gasZ}  "
              f"Poisson k*={kstar}")
    print(flush=True)


if __name__ == "__main__":
    run(17, 16, [4, 6, 8])
    run(97, 16, [4, 6, 8])
    run(97, 32, [5, 6, 7])
    run(193, 32, [6, 7])
    print()
    print("Lemma TRUE if Lambda_GAS ~ Poisson k* (polylog) while Lambda_max carries")
    print("the structural condensate. Then only cosets give large fibers.")
