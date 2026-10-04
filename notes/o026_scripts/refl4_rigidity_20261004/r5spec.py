# R~_5 at a wall by exact specialisation sigma_i = t^{k_i} (generic k): W(t) = wall coefficient (dual), divided exactly by
# -t^{k1} prod_{9 pairs}(t^{ka} + t^{kb}) in Z[t, 1/t]; then invariances under k1 -> -k1 (sigma_1 -> 1/sigma_1), sigma_1 -> -sigma_1,
# and k_f -> -k_f (free point inverted).
import sys, os, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import wall_coefficient, divexact
def lp(f):  # dict -> (lo, list)
    lo = min(f); P = [0]*(max(f) - lo + 1)
    for e, c in f.items(): P[e - lo] = c
    return lo, P
def div_lp(f, g):
    """exact division of sparse Laurent polys (dicts) by a binomial g = {a: ca, b: cb}, a > b, from the top"""
    (a, ca), (b, cb) = sorted(g.items(), reverse=True); f = dict(f); q = {}
    while f:
        top = max(f); c = f[top]; assert c % ca == 0, "inexact"; c //= ca
        q[top - a] = q.get(top - a, 0) + c
        f[top] -= c * ca
        if f[top] == 0: del f[top]
        e = top - a + b; f[e] = f.get(e, 0) - c * cb
        if f[e] == 0: del f[e]
    return q
def binom(ka, sa, kb, sb):   # sa t^ka + sb t^kb
    d = {}; d[ka] = d.get(ka, 0) + sa; d[kb] = d.get(kb, 0) + sb
    return {e: c for e, c in d.items() if c}
def R5wall(k1, s1, kf, sf=(1, 1, 1)):
    pts = [(k1, s1), (k1, -s1)] + [(k, s) for k, s in zip(kf, sf)]
    W = wall_coefficient(pts, [1])
    R = {e: -c for e, c in W.items()}
    R = {e - k1: c * s1 for e, c in R.items()}                 # / sigma_1 (monomial)
    for k, s in zip(kf, sf):
        R = div_lp(R, binom(k, s, k1, s1)); R = div_lp(R, binom(k, s, k1, -s1))
    for (ka, sa), (kb, sb) in itertools.combinations(list(zip(kf, sf)), 2):
        R = div_lp(R, binom(ka, sa, kb, sb))
    return R
if __name__ == '__main__':
    k1, kf = 101, (37, 61, 89)                                   # all = 1 mod 4 (the standing convention)                                    # generic: all pair sums/differences distinct
    R0 = R5wall(k1, 1, kf)
    print("R~_5(wall) terms:", len(R0), "exponent range", min(R0), max(R0))
    print("sigma_1 -> -sigma_1:", R5wall(k1, -1, kf) == R0)
    print("free sigma_f -> -sigma_f:", R5wall(k1, 1, kf, (-1, 1, 1)) == R0)
    R1 = R5wall(k1, -1, kf); print("difference under sigma_1 -> -sigma_1, terms:", len({e for e in set(R0)|set(R1) if R0.get(e,0)!=R1.get(e,0)}))
    # the coefficient parities: shadow of R~_5(wall) and reduction mod 4
    from collections import Counter
    print("coefficient histogram:", dict(sorted(Counter(R0.values()).items())))
    # is R~_5(wall) a polynomial in c1 = sigma_1^2 + sigma_1^-2 and the free data?  exponents of t: write e = 2 a k1 + (free part); check that the
    # k1-degree of every monomial is even by reading off the generic decomposition e = x*k1 + y*37 + z*59 + w*83 with small x,y,z,w
    def decompose(e, rng=range(-6, 7)):
        sols = [(x, y, z, w) for x in rng for y in rng for z in rng for w in rng if x*k1 + y*37 + z*61 + w*89 == e]
        return sols
    degs = Counter()
    for e in R0:
        sols = decompose(e); assert len(sols) == 1, (e, sols); degs[sols[0][0]] += 1
    print("sigma_1 exponents present:", dict(sorted(degs.items())))
    
    # dependence on the pair: the odd part in sigma_1 (R0 - R1)/2 and even part (R0 + R1)/2 by sigma_1-degree parity
    odd = {e: (R0.get(e, 0) - R1.get(e, 0)) for e in set(R0) | set(R1)}; odd = {e: c for e, c in odd.items() if c}
    print("odd-in-sigma_1 part terms:", len(odd), "all with odd sigma_1 exponent:", all(decompose(e)[0][0] % 2 for e in odd))
    print("2-adic content of R0:", min((c & -c).bit_length() - 1 for c in R0.values()), " of the odd part:", min(((c & -c).bit_length() - 1 for c in odd.values()), default=None))
