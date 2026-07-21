"""
Accumulation test: does seed-accumulation enhance Lambda_max beyond the top single-seed
cluster as n grows (at fixed m)?

For each (m, n) at a challenge-regime prime (A<~1), compute the full G(z), report Lambda_max,
where it sits, and the top single-seed-cluster prediction:
    top-cluster(m,n) = max over seed sizes s>=0 (s = m mod 4 minimal, giving a valid condensate)
                       of C(n/4, (m-s)/4)   [empty seed if 4|m gives the max]
Fit the growth exponent alpha in Lambda_max ~ n^alpha and compare to the top-cluster exponent
floor(m/4)-ish. If they match, accumulation adds no growing factor (benign). If Lambda_max
grows faster, accumulation is dangerous.
"""
import numpy as np, itertools, math, sympy
from crystallization_probe import roots_of_unity

def find_prime(n, m):
    thr = int(math.comb(n, m) ** 0.5)      # A ~ 1
    p = n + 1
    while not (p > thr and (p - 1) % n == 0 and sympy.isprime(p)):
        p += 1
    return p

def lambda_max(n, m, p, chunk=2_000_000):
    x = roots_of_unity(n, p); x2 = (x * x) % p
    counts = np.zeros(p * p, dtype=np.int64)
    it = itertools.combinations(range(n), m)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        a = np.array(blk, dtype=np.int64)
        counts += np.bincount((x[a].sum(1) % p) * p + (x2[a].sum(1) % p), minlength=p*p)
    L = int(counts.max()); z = int(counts.argmax())
    p1, p2 = divmod(z, p)
    cls = "z=0" if z == 0 else ("axis" if (p1 == 0 or p2 == 0) else "interior")
    return L, (p1, p2), cls, int(counts[0])

def top_cluster(n, m):
    # largest translated condensate over seed sizes s with 4 | (m-s), s>=0 minimal
    best = 0
    for s in range(0, m + 1):
        if (m - s) % 4 == 0:
            best = max(best, math.comb(n // 4, (m - s) // 4))
    return best

if __name__ == "__main__":
    NS = [16, 32, 64]
    for m in (4, 5, 6):
        print(f"\n=== m={m} ===")
        rows = []
        for n in NS:
            p = find_prime(n, m)
            L, z, cls, G0 = lambda_max(n, m, p)
            tc = top_cluster(n, m)
            print(f"  n={n:3d} p={p:6d}: Lambda_max={L:5d} at {z} [{cls}]  G(0)={G0:5d}  top-cluster={tc:5d}  ratio L/tc={L/max(1,tc):.2f}")
            rows.append((n, L, tc))
        # exponent fit
        import numpy as _np
        ln = _np.log([r[0] for r in rows]); lL = _np.log([r[1] for r in rows]); lT = _np.log([max(1,r[2]) for r in rows])
        aL = _np.polyfit(ln, lL, 1)[0]; aT = _np.polyfit(ln, lT, 1)[0]
        print(f"  exponent: Lambda_max ~ n^{aL:.2f}   top-cluster ~ n^{aT:.2f}")
    # m=7,8 at n=16,32 only (n=64 too big to brute force)
    for m in (7, 8):
        print(f"\n=== m={m} (n=16,32 only) ===")
        for n in (16, 32):
            p = find_prime(n, m)
            L, z, cls, G0 = lambda_max(n, m, p)
            tc = top_cluster(n, m)
            print(f"  n={n:3d} p={p:6d}: Lambda_max={L:5d} at {z} [{cls}]  G(0)={G0:5d}  top-cluster={tc:5d}  ratio={L/max(1,tc):.2f}")
