"""Is the origin excess on NON-mirror windows a small-prime artifact?  n = 32, t = 6 (no mirror window), all pair-free sets,
every split prime p = 1 mod 32 below a bound; windows (1,2) and (2,3) (the other two are their mirror images).
Observed origin sets against N/p^2, per prime and cumulated by range."""
import itertools, sys
n = 32; h = 16; t = 6
SETS = [T for T in itertools.combinations(range(n), t) if not any((a + h) % n in T for a in T)]
def count(p):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]; c = [0, 0]
    for T in SETS:
        e1 = e2 = e3 = 0
        for i in T:
            x = X[i]; e3 = (e3 + x * e2) % p; e2 = (e2 + x * e1) % p; e1 = (e1 + x) % p
        if e2 == 0:
            if e1 == 0: c[0] += 1
            if e3 == 0: c[1] += 1
    return c
if __name__ == "__main__":
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    ps = [p for p in range(97, bound, 32) if all(p % q for q in range(2, int(p ** .5) + 1))]
    tot = {}
    for p in ps:
        c = count(p); ex = len(SETS) / p / p
        print(f"p={p:5d}: origin sets (1,2): {c[0]:4d}  (2,3): {c[1]:4d}   expected each {ex:6.2f}", flush=True)
        k = "p<300" if p < 300 else "300<p<1000" if p < 1000 else "p>1000"
        o, e_ = tot.get(k, (0, 0.0)); tot[k] = (o + c[0] + c[1], e_ + 2 * ex)
    for k, (o, e_) in tot.items(): print(f"   {k:12s}: observed {o:5d}  expected {e_:7.1f}   ratio {o / e_:4.2f}   (orbits: {o // 32} vs {e_ / 32:.1f})")
