"""Octaves of the accidents.  n = 32, t = 6, all pair-free sets, split primes p < 1000, one sheet.
An accident is a record e_j(T) = 0 in F_p (it is never 0 over Q-bar for these sets).  For each: the index j (octave v2(j)), the 2-adic
depth v(e_j(T)) over Q-bar, the octave of the prime s = v2(p-1).  Baseline: the depth distribution of ALL records at the same j."""
import itertools, sys, collections, random
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es
from ns1006g_two_metrics import val
n = 32; h = 16; t = 6
SETS = [T for T in itertools.combinations(range(n), t) if not any((a + h) % n in T for a in T)]
def v2(k): return (k & -k).bit_length() - 1
if __name__ == "__main__":
    ps = [p for p in range(97, 1000, 32) if all(p % q for q in range(2, int(p ** .5) + 1))]
    acc = collections.defaultdict(collections.Counter); byp = collections.Counter(); tot = collections.Counter()
    for p in ps:
        g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
        w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]
        for T in SETS:
            e = [1] + [0] * t
            for i in T:
                x = X[i]
                for k in range(t, 0, -1): e[k] = (e[k] + x * e[k - 1]) % p
            for j in range(1, t):
                if e[j] == 0:
                    d = val(n, es(n, T)[j]); acc[j][d] += 1; byp[(p, v2(p - 1))] += 1; tot[j] += 1
    random.seed(1); base = collections.defaultdict(collections.Counter)
    for T in random.sample(SETS, 20000):
        e = es(n, T)
        for j in range(1, t): base[j][val(n, e[j])] += 1
    exp = sum(len(SETS) / p for p in ps)
    print(f"{len(SETS)} sets, {len(ps)} primes; expected accidents per index at rate 1/p: {exp:.0f}")
    for j in range(1, t):
        B = base[j]; nb = sum(B.values()); A = acc[j]; na = sum(A.values())
        md_a = sum(d * c for d, c in A.items()) / na; md_b = sum(d * c for d, c in B.items()) / nb
        print(f"j={j} (octave {v2(j)}): accidents {na:6d} (ratio to 1/p: {na/exp:4.2f});  mean depth of accidental records {md_a:5.2f} vs all records {md_b:5.2f}")
        print(f"      depth histogram  accidents: { {d: round(c/na, 3) for d, c in sorted(A.items())} }")
        print(f"                       all      : { {d: round(c/nb, 3) for d, c in sorted(B.items())} }")
    print("by prime (p, v2(p-1)) -> accidents / expected:", {k: round(v / (5 * len(SETS) / k[0]), 2) for k, v in sorted(byp.items())})
