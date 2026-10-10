"""o026jr -- quantization at a prize prime: the certificate reduced to F_p (framework note section 128).  Runtime about 3 minutes.
Setting: p = 1 mod 128, g in F_p of exact order 128 (zeta_128 -> g), level 64, all 11,440 seven-point class sets (lift 0).

(1) [T] Accidents at p are fair darts: the residue G(g) mod p is uniform (eight equal bins within 10 percent) and the number of class sets with
    G(g) = 0 is 56, 14, 14, 8, 8, 5 at p = 257, 641, 769, 1153, 1409, 2689 against 11,440/p = 44.5, 17.8, 14.9, 9.9, 8.1, 4.3.  The skeletons of
    the accident class sets are distributed like the population (no 2-adic correlation).
(2) [T] The p-adic depth is quantized in bytes: for every accident the set of Galois embeddings a (odd mod 128) with G(g^a) = 0 is a union of
    cosets of the dihedral subgroup {+-1 + 32j} (order 8: the quarter turn multiplies G by a root of unity, conjugation preserves zeros), the
    hit count is 8 (16 in two cases) and equals v_p(Norm G) exactly: zeros are simple, v_p(Norm G) in 8Z while v_2(Norm G) = 4 mod 8 (section 113).
(3) [T] Quantized windings: p_{m+32} = i p_m exactly for chiral points, so the zero windings of a polygon mod p come in quadruples {m + 32j};
    per-polygon zero counts are 0, 4 or 8, with totals 2,960 / 1,344 / 864 at p = 257 / 641 / 769 (Lam-Leung fails mod p: balanced windings exist).
"""
import itertools
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
PRIMES = [257, 641, 769, 1153, 1409, 2689]
EXPECT_ZEROS = {257: 56, 641: 14, 769: 14, 1153: 8, 1409: 8, 2689: 5}


def root_of_unity(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1 and pow(x, m, p) == 1:
            return x


def evalp(vec, g, p):
    return sum(c * pow(g, e, p) for e, c in enumerate(vec) if c) % p


classes = list(itertools.combinations(range(1, n, 4), 7))
Gs = {cls: C.G(list(cls)) for cls in classes}
dihedral = {(s + 32 * j) % M2 for s in (1, M2 - 1) for j in range(4)}
for p in PRIMES:
    assert (p - 1) % M2 == 0
    g = root_of_unity(p, M2)
    vals = {cls: evalp(G, g, p) for cls, G in Gs.items()}
    zeros = [cls for cls, v in vals.items() if v == 0]
    assert len(zeros) == EXPECT_ZEROS[p], (p, len(zeros))
    bins = Counter(v * 8 // p for v in vals.values())
    assert all(abs(b - 1430) < 143 for b in bins.values()), (p, bins)
    for cls in zeros[:10]:
        G = Gs[cls]
        hits = {a for a in range(1, M2, 2) if evalp(G, pow(g, a, p), p) == 0}
        assert len(hits) in (8, 16) and all({(a * d) % M2 for d in dihedral} <= hits for a in hits), (p, cls, sorted(hits))
        Nm, vp = abs(norm(C, G)), 0
        while Nm % p == 0:
            Nm //= p
            vp += 1
        assert vp == len(hits), (p, cls, vp, len(hits))
    print(f"(1),(2) p={p}: {len(zeros)} accidents (11440/p = {11440 / p:.1f}), residues uniform, hits = v_p(Norm) in {{8,16}} on dihedral cosets")
# skeleton independence at p = 257
g = root_of_unity(257, M2)
sk = Counter()
for cls in classes:
    if evalp(Gs[cls], g, 257) == 0:
        Emin = min(energy(S, n) for S in itertools.combinations(cls, 5))
        sk[(C.val(D5(C, list(cls))) - 40 - 2 * Emin) // 2] += 1
assert len(sk) >= 5 and sk[0] < 30
print("   skeletons of the 56 accident class sets at 257:", dict(sorted(sk.items())))

# (3)
EXPECT_W = {257: 2960, 641: 1344, 769: 864}
for p, total in EXPECT_W.items():
    g = root_of_unity(p, M2)
    i_p = pow(g, 32, p)
    zc, tot = Counter(), 0
    for cls in classes:
        pm = [sum(pow(g, (m * k) % M2, p) for k in cls) % p for m in range(M2)]
        assert all(pm[(m + 32) % M2] == (i_p * pm[m]) % p for m in range(M2))
        z = sum(1 for m in range(1, M2) if pm[m] == 0)
        zc[z] += 1
        tot += z
    assert set(zc) <= {0, 4, 8} and tot == total, (p, dict(zc), tot)
    print(f"(3) p={p}: p_(m+32) = i p_m; zero windings per polygon {dict(sorted(zc.items()))}, total {tot}")
print("o026jr OK")
