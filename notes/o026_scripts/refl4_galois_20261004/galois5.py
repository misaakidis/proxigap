# Rigorous identification of Gal(S/Q) for the v-core S of the folded certificate, by Frobenius cycle types + Jordan's criterion.
# Steps: rational linear factors removed (rational root test); for each remaining factor (detected by fixed-point structure) we test:
#  transitive (a full cycle), 2-transitive/primitive (a (d-1)-cycle, or d prime), a prime cycle of length p <= d-3 (Jordan => contains A_d),
#  an odd permutation (=> S_d).  Types are reported with their Chebotarev frequencies.
import sys
from fractions import Fraction
from galois4 import core_of, ddf_type, is_prime
def rational_roots(S):
    lead = S[-1]; const = S[0]
    def divisors(n):
        n = abs(n); out = set()
        for d in range(1, int(n ** 0.5) + 1):
            if n % d == 0: out |= {d, n // d}
        return out
    roots = []
    if const == 0: roots.append(Fraction(0))
    for p in divisors(const) if const else []:
        for q in divisors(lead):
            for sgn in (1, -1):
                r = Fraction(sgn * p, q)
                if sum(c * r ** i for i, c in enumerate(S)) == 0: roots.append(r)
    return sorted(set(roots))
def deflate(S, r):      # divide by (q v - p)
    p, q = r.numerator, r.denominator
    out = [0] * (len(S) - 1); rem = S[:]
    for i in range(len(S) - 1, 0, -1):
        c = Fraction(rem[i], q); out[i - 1] = c
        rem[i] -= c * q; rem[i - 1] += c * p
    assert all(x == 0 for x in rem), rem
    import math
    den = 1
    for c in out: den = den * c.denominator // math.gcd(den, c.denominator)
    return [int(c * den) for c in out]
def classify(S, nprimes=200, start=1000003):
    d = len(S) - 1; types = {}; p = start; count = 0
    while count < nprimes:
        p += 2
        if not is_prime(p): continue
        t = ddf_type(S, p)
        if t is None: continue
        types[t] = types.get(t, 0) + 1; count += 1
    def is_odd(t): return sum(x - 1 for x in t) % 2 == 1
    def has_prime_cycle(t):   # does some power of this element yield a p-cycle with p prime <= d-3 ?  (p-cycle: all other parts coprime to p ... simpler: part p prime appearing exactly once and p divides no other part)
        for x in set(t):
            if is_prime(x) and x <= d - 3 and t.count(x) == 1 and all(y % x for y in t if y != x): return True
        return False
    transitive = (d,) in types
    two_trans = transitive and (((d - 1, 1) in types) or is_prime(d))
    jordan = any(has_prime_cycle(t) for t in types)
    odd = any(is_odd(t) for t in types)
    fixed_always = all(1 in t for t in types)
    verdict = "S_%d" % d if (transitive and two_trans and jordan and odd) else ("A_%d" % d if (transitive and two_trans and jordan) else "undetermined")
    if d == 2: verdict = "C_2" if (2,) in types else "trivial (reducible)"
    if d == 3: verdict = "S_3" if ((3,) in types and (2, 1) in types) else ("A_3" if (3,) in types else "reducible")
    if fixed_always: verdict = "reducible (every Frobenius has a fixed point)"
    return verdict, types
if __name__ == "__main__":
    n = int(sys.argv[1])
    for s in sys.argv[2:]:
        ks = eval(s); es, c, core, R, S = core_of(ks, n)
        print(f"ks={ks} n={n}: core degree {len(core)-1}, S degree {len(S)-1}, content {c}, exact (2m:e)={ {m:e for m,e in es.items() if e} }")
        rr = rational_roots(S); T = S[:]
        for r in rr: T = deflate(T, r)
        if rr: print(f"   rational roots of S: {rr}  (each = a factor t^8 - v0 t^4 + 1 of the folded certificate); remaining degree {len(T)-1}")
        v, types = classify(T)
        print(f"   Gal(remaining part) = {v}; {len(types)} cycle types; top: {sorted(types.items(), key=lambda kv: -kv[1])[:5]}")
