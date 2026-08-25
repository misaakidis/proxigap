# R527 — extremality scan: for every monomial pair (x^{d0}, x^{d1}) and random pairs, count the
# adversary's bad challenges at rung a, WITH the correlated-agreement filter (a pair having any
# rank-0 configuration provides correlated agreement => not an attack).
# Result: bracket structure confirmed (winner spread = 2^ceil(log2 a) at 4/6 points; same census
# across a bracket), but extremality FALSIFIED as a general claim (2/6 points: winner is a
# non-coordinate section).
from itertools import combinations
import random
def scan(p, n, k, a, nrand=10, seed=5):
    g = next(c for c in range(2, p) if pow(c, n, p) == 1 and all(pow(c, d, p) != 1 for d in range(1, n)))
    D = [pow(g, j, p) for j in range(n)]
    tsz = n - k - a
    Ts = []
    for Tidx in combinations(range(n), tsz):
        v = [1] + [0]*tsz
        for i in Tidx:
            t = D[i]
            for j in range(tsz, 0, -1): v[j] = (v[j] - t*v[j-1]) % p
        Ts.append(v)
    def attack_count(c0, c1):
        gam = set()
        for v in Ts:
            L0 = [sum(c0[k+t+j]*v[j] for j in range(min(tsz, n-k-t-1)+1)) % p for t in range(a)]
            L1 = [sum(c1[k+t+j]*v[j] for j in range(min(tsz, n-k-t-1)+1)) % p for t in range(a)]
            z0 = not any(L0); z1 = not any(L1)
            if z0 and z1: return None                       # rank 0 => correlated agreement
            if any((L0[i]*L1[j2]-L0[j2]*L1[i]) % p for i in range(a) for j2 in range(i+1, a)): continue
            if z1: continue
            nz = next(i for i in range(a) if L1[i] % p)
            gam.add((-L0[nz]*pow(L1[nz], p-2, p)) % p)
        return len(gam)
    def mono(d):
        c = [0]*n; c[d] = 1; return c
    res = {(d0, d1): attack_count(mono(d0), mono(d1))
           for d1 in range(k, n) for d0 in range(d1+1, n)}
    live = {q: v for q, v in res.items() if v is not None}
    random.seed(seed)
    rnd = [x for x in (attack_count([random.randrange(p) for _ in range(n)],
                                    [random.randrange(p) for _ in range(n)]) for _ in range(nrand)) if x is not None]
    best = max(live.values()) if live else 0
    spreads = sorted({d0-d1 for (d0, d1), v in live.items() if v == best})
    print(f"n={n} k={k} a={a} |T|={tsz} rho={k/n}: MAX attack={best}  winner spreads={spreads}  "
          f"(bracket modulus 2^ceil(log2 a)={1 << (a-1).bit_length()})  random max={max(rnd) if rnd else 0}  CA-pairs={len(res)-len(live)}")
if __name__ == "__main__":
    for args in [(97,16,8,3), (97,16,8,4), (97,16,12,2), (97,32,24,4), (97,16,4,4), (97,32,25,3)]:
        scan(*args)
