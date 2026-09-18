"""Trigonometry in the ultrametric, beyond the circle.  Points of the plane attached to the polygon (vertices x, doubled midpoints x+y,
orthocentres x+y+z, and k-fold sums) are read modulo powers of pi = 1 - zeta, i.e. in F_2[w]/(w^r), zeta = 1 + w.  Two points lie in the
same 2-adic disc of radius r iff they agree mod w^r; discs are nested or disjoint, so each family of points is a TREE.
Farey-style questions: how many discs does a family occupy at each level (its 'Farey count'), and how large is the largest cluster?
n = 32 (h = 16): everything mod 2 is an element of F_2[w]/w^16."""
import itertools, collections
n = 32; h = 16
def vert(a):                      # (1+w)^a mod (2, w^h) as a bitmask (Lucas)
    a %= n; m = 0
    for j in range(h):
        if (a & j) == j: m |= 1 << j
    return m
V = [vert(a) for a in range(n)]
def profile(vals, name):
    rows = []
    for r in (1, 2, 3, 4, 6, 8, 12, 16):
        c = collections.Counter(v & ((1 << r) - 1) for v in vals)
        rows.append((r, len(c), max(c.values())))
    print(f"{name:34s} {len(vals):6d} points | level r: discs (largest cluster): " + "  ".join(f"{r}:{d}({m})" for r, d, m in rows))
if __name__ == "__main__":
    profile(V, "vertices x")
    profile([V[a] ^ V[b] for a, b in itertools.combinations(range(n), 2)], "doubled midpoints x+y")
    tri = [(a, b, c) for a, b, c in itertools.combinations(range(n), 3)]
    profile([V[a] ^ V[b] ^ V[c] for a, b, c in tri], "all e_1 of 3-sets")
    scal = [(a, b, c) for a, b, c in tri if not any((y - x) % n == h for x, y in ((a, b), (b, c), (a, c)))
            and not any((2 * x - y - z) % n == 0 for x, y, z in ((a, b, c), (b, a, c), (c, a, b)))]
    profile([V[a] ^ V[b] ^ V[c] for a, b, c in scal], "orthocentres (scalene, pair-free)")
    profile([V[a] ^ V[b] ^ V[c] ^ V[d] for a, b, c, d in itertools.combinations(range(n), 4)], "e_1 of 4-sets")
    # collisions mod 2: distinct triangles with the same orthocentre mod 2 (exactly distinct over Q-bar, by Theorem O's uniqueness)
    c = collections.Counter(V[a] ^ V[b] ^ V[c] for a, b, c in scal)
    print("orthocentres: distinct mod 2:", len(c), "of", len(scal), "; multiplicities:", dict(sorted(collections.Counter(c.values()).items())))
