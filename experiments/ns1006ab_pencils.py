"""The pencil statement, measured.  A pencil <L_R0, L_R1> of monic degree-r polynomials (R0, R1 r-subsets of mu_n): how many r-subsets R
have L_R in the pencil?  R is in the pencil through R0 of direction d iff (e_1..e_r)(R) - (e_1..e_r)(R0) is proportional to d.
Computed mod a 31-bit split prime (an accidental coincidence needs r-1 >= 2 simultaneous accidents at p ~ 2^31: negligible), for every
base R0 containing the vertex 0.  Reported: histogram of pencil sizes, and the members of the largest pencils, classified:
  rot  = all members are rotations of one another (R = c R0: the pencil X^r - c after a shift - a period-type family)
  pair = every member is a union of antipodal pairs (r even)      mir = every member is mirror-symmetric about a common axis."""
import itertools, sys, collections
import numpy as np
def prime_1_mod(n, start):
    p = start - start % n + 1
    while True:
        if all(p % q for q in range(3, int(p ** .5) + 1, 2)) and p % 2: return p
        p += n
def run(n, r, show=4):
    p = prime_1_mod(n, 2 ** 31 - 2 ** 24)
    g = next(x for x in range(2, 200) if pow(x, (p - 1) // 2, p) != 1); w = pow(g, (p - 1) // n, p)
    X = np.array([pow(w, i, p) for i in range(n)], dtype=np.int64)
    sets = list(itertools.combinations(range(n), r)); S = np.array(sets)
    E = np.zeros((len(sets), r + 1), dtype=np.int64); E[:, 0] = 1
    for c in range(r):
        x = X[S[:, c]]
        for k in range(r, 0, -1): E[:, k] = (E[:, k] + x * E[:, k - 1]) % p
    V = E[:, 1:]
    hist = collections.Counter(); best = []
    inv_cache = {}
    for b, R0 in enumerate(sets):
        if R0[0] != 0: break
        D = (V - V[b]) % p
        nz = (D != 0); first = nz.argmax(axis=1); ok = nz.any(axis=1)
        piv = D[np.arange(len(sets)), first]
        inv = np.array([pow(int(v), p - 2, p) if v else 0 for v in piv], dtype=np.int64)
        Dn = (D * inv[:, None]) % p
        keys = collections.defaultdict(list)
        for i in np.nonzero(ok)[0]: keys[(int(first[i]),) + tuple(int(v) for v in Dn[i])].append(i)
        for k, mem in keys.items():
            size = len(mem) + 1; hist[size] += 1
            if size >= 3: best.append((size, R0, [sets[i] for i in mem]))
    # each pencil of size s through a base with 0 is seen once per member containing 0; just report sizes
    print(f"n={n} r={r} p={p}: pencil sizes seen from bases containing 0: {dict(sorted(hist.items()))}")
    best.sort(key=lambda t: -t[0]); seen = set(); out = 0
    h = n // 2
    for size, R0, mem in best:
        fam = [R0] + mem; key = frozenset(fam)
        if key in seen: continue
        seen.add(key)
        rot = all(any(tuple(sorted((x + c) % n for x in R0)) == tuple(sorted(R)) for c in range(n)) for R in fam)
        pair = all(all((x + h) % n in R for x in R) for R in fam)
        mir = any(all({(c - x) % n for x in R} == set(R) for R in fam) for c in range(n))
        tag = "rot" if rot else "pair" if pair else "mir" if mir else "OTHER"
        if out < show or tag == "OTHER" and out < show + 6:
            print(f"    size {size:3d} [{tag}]  {fam[:5]}{' ...' if len(fam) > 5 else ''}"); out += 1
    other = collections.Counter()
    seen = set()
    for size, R0, mem in best:
        fam = [R0] + mem; key = frozenset(fam)
        if key in seen: continue
        seen.add(key)
        rot = all(any(tuple(sorted((x + c) % n for x in R0)) == tuple(sorted(R)) for c in range(n)) for R in fam)
        pair = all(all((x + h) % n in R for x in R) for R in fam)
        mir = any(all({(c - x) % n for x in R} == set(R) for R in fam) for c in range(n))
        other["rot" if rot else "pair" if pair else "mir" if mir else "OTHER", size] += 1
    print("    pencils of size >= 3 by class and size:", dict(sorted(other.items())))
if __name__ == "__main__":
    for n, r in ((16, 3), (32, 3), (16, 4), (32, 4)): run(n, r)
