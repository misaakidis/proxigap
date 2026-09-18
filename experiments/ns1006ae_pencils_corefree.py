"""Core-free pencils of locators: members of <L_R0, L_R1> that split over mu_n, keeping only pencils whose members have NO common point
(a common point is a common factor: the pencil is then a pencil of smaller degree).  Same method as ns1006ab (31-bit split prime).
Classes:  pair = every member is a union of antipodal pairs;  mir = all members symmetric about one common axis;
          par  = all members have the same product e_r (the norm / 'parallel' family);  OTHER."""
import itertools, sys, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006ab_pencils import prime_1_mod
def run(n, r):
    p = prime_1_mod(n, 2 ** 31 - 2 ** 24); h = n // 2
    g = next(x for x in range(2, 200) if pow(x, (p - 1) // 2, p) != 1); w = pow(g, (p - 1) // n, p)
    X = np.array([pow(w, i, p) for i in range(n)], dtype=np.int64)
    sets = list(itertools.combinations(range(n), r)); S = np.array(sets)
    E = np.zeros((len(sets), r + 1), dtype=np.int64); E[:, 0] = 1
    for c in range(r):
        x = X[S[:, c]]
        for k in range(r, 0, -1): E[:, k] = (E[:, k] + x * E[:, k - 1]) % p
    V = E[:, 1:]; seen = set(); stats = collections.Counter(); ex = {}
    for b, R0 in enumerate(sets):
        if R0[0] != 0: break
        D = (V - V[b]) % p; nz = D != 0; first = nz.argmax(axis=1); ok = nz.any(axis=1)
        piv = D[np.arange(len(sets)), first]
        inv = np.array([pow(int(v), p - 2, p) if v else 0 for v in piv], dtype=np.int64)
        Dn = (D * inv[:, None]) % p
        keys = collections.defaultdict(list)
        for i in np.nonzero(ok)[0]: keys[(int(first[i]),) + tuple(int(v) for v in Dn[i])].append(i)
        for mem in keys.values():
            if len(mem) < 2: continue
            fam = [R0] + [sets[i] for i in mem]; key = frozenset(fam)
            if key in seen: continue
            seen.add(key)
            if set.intersection(*map(set, fam)): continue                      # common core
            pair = all(all((x + h) % n in R for x in R) for R in fam)
            mir = any(all({(c - x) % n for x in R} == set(R) for R in fam) for c in range(n))
            par = len({sum(R) % n for R in fam}) == 1
            tag = "pair" if pair else "mir" if mir else "par" if par else "OTHER"
            stats[(tag, len(fam))] += 1; ex.setdefault((tag, len(fam)), fam)
    print(f"n={n} r={r}: core-free pencils with >= 3 members, by class and size:", dict(sorted(stats.items())))
    for k, fam in sorted(ex.items()):
        if k[0] == "OTHER" or k[1] >= 5: print(f"      {k}: {fam[:6]}{' ...' if len(fam) > 6 else ''}")
if __name__ == "__main__":
    run(16, 3); run(32, 3); run(16, 4)
