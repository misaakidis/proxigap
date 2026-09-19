r"""Two classical lenses.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 99.
RAMANUJAN.  (R1) For n = 2^m the Ramanujan sums c_{2^k}(c) are the Haar wavelets of the 2-adic tree, so the DFT of a set at a frequency of 2-adic valuation k reads only its octave-k detail
coefficients; at k = 0 these are the balanced-ternary letters 1_T(a) - 1_T(a + n/2), and the sums 1_T(a) + 1_T(a + n/2) in {0,1,2} are what is passed down: ternary -> binary -> ternary is the Haar transform.
(R2) The number of t-subsets of Z/n with exponent sum s is  (1/n) sum_{d | gcd(n,t)} (-1)^(t + t/d) c_d(s) C(n/d, t/d)   -- an explicit formula: main term C(n,t)/n, plus one oscillating term
per level d of the tower, each a census of the folded circle, weighted by a Ramanujan sum.  This is the census of a root-of-unity row (section 67): 497 at (n,t,s) = (16,6,8).
RIEMANN.   (Z) The fold is the doubling map; its dynamical zeta function is exp sum_k (2^k - 1) t^k / k = (1 - t)/(1 - 2t): pole at 1/2 (entropy log 2), periodic points = roots of unity of ODD
order (the coprime part), pre-periodic points = the 2-power tree."""
import itertools, math, cmath
def ramanujan(q, s): return sum(cmath.exp(2j * math.pi * g * s / q) for g in range(1, q + 1) if math.gcd(g, q) == 1).real
if __name__ == "__main__":
    n = 16
    # R1: Haar structure
    print("R1  c_{2^k}(c), c = 0..15:")
    for k in range(0, 5): print(f"      k={k}: {[round(ramanujan(2 ** k, c)) for c in range(n)]}")
    import random; rng = random.Random(2); ok = True
    for _ in range(200):
        T = set(rng.sample(range(n), rng.randrange(1, 12))); h = n // 2
        tern = [(a in T) - ((a + h) in T) for a in range(h)]
        for g in range(1, n, 2):
            full = sum(cmath.exp(2j * math.pi * g * e / n) for e in T); top = sum(tern[a] * cmath.exp(2j * math.pi * g * a / n) for a in range(h))
            ok &= abs(full - top) < 1e-9
    print(f"    PASS {ok}: at every odd frequency the DFT of a set equals the DFT of its ternary (top-octave Haar) word")
    # R2: explicit formula for subsets with given exponent sum
    bad = 0; rows = []
    for t in range(1, 9):
        cnt = [0] * n
        for T in itertools.combinations(range(n), t): cnt[sum(T) % n] += 1
        for s in range(n):
            f = sum((-1) ** (t + t // d) * ramanujan(d, s) * math.comb(n // d, t // d) for d in range(1, n + 1) if n % d == 0 and t % d == 0) / n
            bad += round(f) != cnt[s]
        rows.append((t, cnt[0], cnt[n // 2], cnt[1]))
    print(f"R2  explicit formula checked for n = 16, t = 1..8, all s: mismatches = {bad};   (t, #sum=0, #sum=8, #sum=1): {rows}")
    N, t = 128, 62; terms = [(d, (-1) ** (t + t // d) * math.comb(N // d, t // d)) for d in (1, 2)]
    print(f"    on mu_128, t = 62: main term C(128,62)/128 = 2^{math.log2(math.comb(128, 62) / 128):.2f}; the level-2 term C(64,31)/128 = 2^{math.log2(math.comb(64, 31) / 128):.2f} (a census of mu_64), sign {'+' if terms[1][1] > 0 else '-'} c_2(s)")
    # Z: dynamical zeta of the doubling map
    series = [sum((2 ** k - 1) / k * x for k, x in [(k, 1)]) for k in range(1, 6)]
    print("Z   fixed points of z -> z^(2^k) on the circle: 2^k - 1 =", [2 ** k - 1 for k in range(1, 8)], " => zeta(t) = (1 - t)/(1 - 2t); the periodic points are the roots of unity of odd order")
