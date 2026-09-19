r"""The general formula for the residual frequencies: which frequencies a set rings at, from the horizon (odd frequencies) to the singularity (DC).
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 104.    T = disjoint union of maximal 2-adic balls B (section 85), |B| = 2^b, label c_B = x^{|B|}.
      p_j(T) = sum_{x in T} x^j  =  sum over balls with |B| dividing j of  |B| * c_B^(j/|B|)            (a ball rings exactly on the multiples of its size)
  so for j = 2^v g, g odd:   p_j(T) = sigma_g( CG_v(T) ),   CG_v(T) := sum_x x^(2^v) = centre of gravity of the v-times folded multiset = sum_{|B| <= 2^v} |B| c_B^(2^v/|B|).
  V1  the formula, exactly, on random sets with planted balls in mu_64 (complex arithmetic, tolerance 1e-9)
  V2  a window of N consecutive frequencies contains N/2^(v+1) frequencies of valuation v: the geometric series 1/2 + 1/4 + ... ; a period-M set is audible on N/M of them"""
import sys, cmath, math, random, collections
sys.path.insert(0, 'experiments')
from ns1006bo_ball_packing import balls
n = 64
if __name__ == "__main__":
    rng = random.Random(8); z = cmath.exp(2j * math.pi / n); bad = 0; cases = 0; prof = collections.Counter()
    for _ in range(400):
        T = set(rng.sample(range(n), rng.randrange(2, 14)))
        for e in list(T)[:rng.randrange(0, 4)]:
            M = rng.choice((2, 4, 8)); T |= {(e + k * n // M) % n for k in range(M)}
        T = sorted(T); B = balls(T, n)
        for size, x in B: prof[size] += 1
        for j in range(n):
            lhs = sum(z ** (e * j) for e in T); rhs = 0
            for size, x in B:
                if j % size == 0:
                    rep = next(e for e in T if e % (n // size) == x % (n // size)); rhs += size * z ** (rep * size * (j // size))
            cases += 1; bad += abs(lhs - rhs) > 1e-9
    print(f"V1  p_j(T) = sum_(|B| divides j) |B| c_B^(j/|B|): {cases} (set, frequency) pairs, mismatches {bad};  balls planted by size: {dict(sorted(prof.items()))}")
    Nw, k = 32, 32; vals = collections.Counter(((j & -j).bit_length() - 1) for j in range(k, k + Nw))
    print(f"V2  window [{k},{k + Nw}) of N = {Nw} frequencies by 2-adic valuation: {dict(sorted(vals.items()))}   (N/2, N/4, ..., and the last one)")
    n_p, N_p, M = 2 ** 20, 2 ** 19, 2 ** 13
    print(f"    prize: window N = 2^19; a set of period M = 2^13 rings on N/M = {N_p // M} of them = the check band of mu_{n_p // M} (N^ = {n_p // M // 2}); a pair-free defect rings on all 2^19")
