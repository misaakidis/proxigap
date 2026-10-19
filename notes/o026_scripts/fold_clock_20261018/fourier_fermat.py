"""Fourier property of the polygon at Fermat-factor primes, where the polygon is the doubling orbit:
p | 2^(N/2) + 1 makes 2 a primitive N-th root of unity in F_p, so H = mu_N = {2^j} and
   |F(xi)| / 2^N = prod_{j<N} |cos(pi xi 2^j / p)|  = the Mauduit-Rivat product over the binary expansion of xi/p.
Reports max over xi (exhaustive when p < 2^22, else 2^20 random xi plus all xi < 2^16) and the per-point saving c = -log2(max)/N.
Primes: 65537 = F_4 (N = 32); 641, 6700417 | F_5 (N = 64); 274177 | F_6 (N = 128); F_7 = 2^128+1 factors (N = 256, sampled)."""
import math, random, sys
def doubling_product(p, N, xi):
    lg = 0.0; x = xi % p            # log2 of the product, no clipping
    for _ in range(N):
        c = abs(math.cos(math.pi * x / p)); lg += math.log2(c) if c > 0 else -1e9
        x = 2*x % p
    return lg
def run(p, N, exhaustive):
    assert pow(2, N, p) == 1 and pow(2, N//2, p) == p-1
    best = -1e18; arg = None
    xis = range(1, p) if exhaustive else list(range(1, 1 << 16)) + [random.randrange(1, p) for _ in range(1 << 20)]
    for xi in xis:
        v = doubling_product(p, N, xi)
        if v > best: best, arg = v, xi
    return best, arg
if __name__ == '__main__':
  random.seed(2)
  cases = [(65537, 32, True), (641, 64, True), (6700417, 64, False), (274177, 128, True), (59649589127497217, 256, False), (5704689200685129054721, 256, False)]
  for p, N, ex in cases:
    b, xi = run(p, N, ex)
    print("p %d (N = %d, %s): max prod|cos| = 2^%.2f, c = %.3f per point, worst xi = %d (xi/p = %.3g)" % (p, N, "exhaustive" if ex else "sampled", b, -b/N, xi, xi/p), flush=True)
