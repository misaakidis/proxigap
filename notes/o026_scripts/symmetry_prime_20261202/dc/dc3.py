"""Structured adversaries for (DC+): pencils forced through m near-CA sets drawn from structured families."""
import sys, random, json, itertools
sys.argv = [sys.argv[0]] + sys.argv[1:3] + ["0", "0", "0"]
exec(open("dc2.py").read().split("rng = random.Random(7)")[0])
rng = random.Random(11)
index = {U: k for k, U in enumerate(Us)}
def rot(U, c): return tuple(sorted((x + c) % n for x in U))
def refl(U, c): return tuple(sorted((c - x) % n for x in U))
fams = {}
# rotation orbit of one set
def fam_rot():
    U = tuple(sorted(rng.sample(range(n), m + 1))); return [rot(U, c) for c in range(n)]
def fam_dihedral():
    U = tuple(sorted(rng.sample(range(n), m + 1))); return list({rot(U, c) for c in range(n)} | {refl(U, c) for c in range(n)})
def fam_core():   # all sets containing a fixed (m-1)-core: sunflower-ish
    C = rng.sample(range(n), m - 1); rest = [x for x in range(n) if x not in C]
    return [tuple(sorted(C + list(pr))) for pr in itertools.combinations(rest, 2)]
def fam_prod():   # product coset: sum of exponents fixed mod n
    c = rng.randrange(n); return [U for U in Us if sum(U) % n == c]
def fam_antipodal():  # contain many antipodal pairs
    return [U for U in Us if sum(1 for x in U if (x + n // 2) % n in U) >= m - 1]
out = {}
for name, fam in [("rot", fam_rot), ("dihedral", fam_dihedral), ("core", fam_core), ("prod", fam_prod), ("antipodal", fam_antipodal)]:
    res = []
    for _ in range(60):
        F = fam()
        if len(F) < m: continue
        pick = rng.sample(F, m); Pi = pencil([index[U] for U in pick])
        if Pi is None: continue
        res.append((count(Pi), degenerate(Pi)))
    nd = [c for c, d in res if not d]; dg = [c for c, d in res if d]
    out[name] = {"nondeg_max": max(nd) if nd else None, "nondeg_n": len(nd), "deg_max": max(dg) if dg else None, "deg_n": len(dg)}
print(json.dumps({"n": n, "m": m, "structured": out}), flush=True)
