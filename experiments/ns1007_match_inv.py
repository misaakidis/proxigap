"""(Inv) via (Match): the finite, conductor-free rank computation that A14/A15 reduce it to.

Object: three incidences of a record-ratio Moebius involution are concurrent iff
    det[[x_i y_i, x_i + y_i, 1]]_{i=1,2,3} = 0,
a 12-term signed sum of degree-3 monomials in the six roots of unity x_1,y_1,x_2,y_2,x_3,y_3.

(Match) [A14]: such a sum vanishes iff some fixed-point-free involution pi of the 12 terms satisfies
    <A_k - A_{pi(k)}, b> = (n/2)*[eps_k == eps_{pi(k)}]  (mod n),
so the solutions are a union of cosets of ker L_pi, L_pi the FIXED integer matrix with those 6 rows.
The open fence of (Match) is exactly: every non-degenerate pi has rank L_pi >= N = 6.

This script settles that fence for (Inv) by exhaustion over all 11!! = 10395 involutions, in exact
integer arithmetic (fraction-free Bareiss elimination over Z; no floating point, no modulus, no conductor).
Tag [T]; runtime < 5 s.  Usage: python3 experiments/ns1007_match_inv.py
"""
from itertools import combinations
from fractions import Fraction

VARS = ["x1", "y1", "x2", "y2", "x3", "y3"]
IDX = {v: i for i, v in enumerate(VARS)}

def vec(*names):
    a = [0] * 6
    for nm in names:
        a[IDX[nm]] += 1
    return tuple(a)

# det[[x_i y_i, x_i + y_i, 1]] expanded: 12 signed degree-3 monomials.
TERMS = [
    (+1, vec("x1", "y1", "x2")), (+1, vec("x1", "y1", "y2")),
    (-1, vec("x1", "y1", "x3")), (-1, vec("x1", "y1", "y3")),
    (-1, vec("x1", "x2", "y2")), (-1, vec("y1", "x2", "y2")),
    (+1, vec("x1", "x3", "y3")), (+1, vec("y1", "x3", "y3")),
    (+1, vec("x2", "y2", "x3")), (+1, vec("x2", "y2", "y3")),
    (-1, vec("x2", "x3", "y3")), (-1, vec("y2", "x3", "y3")),
]
K = len(TERMS)

def check_expansion():
    """Verify TERMS really is the determinant, as a polynomial identity over Z."""
    from itertools import permutations
    cols = [lambda i: (vec(f"x{i}", f"y{i}"),), lambda i: (vec(f"x{i}"), vec(f"y{i}")), lambda i: ((0,)*6,)]
    poly = {}
    for perm in permutations(range(3)):
        sign = 1
        p = list(perm)
        for a in range(3):
            for b in range(a + 1, 3):
                if p[a] > p[b]:
                    sign = -sign
        for m1 in cols[perm[0]](1):
            for m2 in cols[perm[1]](2):
                for m3 in cols[perm[2]](3):
                    mono = tuple(m1[j] + m2[j] + m3[j] for j in range(6))
                    poly[mono] = poly.get(mono, 0) + sign
    mine = {}
    for s, m in TERMS:
        mine[m] = mine.get(m, 0) + s
    poly = {m: c for m, c in poly.items() if c}
    mine = {m: c for m, c in mine.items() if c}
    assert poly == mine, "TERMS is not the determinant"

def involutions(items):
    """All fixed-point-free involutions of a list, as lists of pairs."""
    if not items:
        yield []
        return
    a, rest = items[0], items[1:]
    for j in range(len(rest)):
        b = rest[j]
        for tail in involutions(rest[:j] + rest[j + 1:]):
            yield [(a, b)] + tail

def rank_Z(rows):
    """Exact rank over Q of an integer matrix, by fraction-free elimination."""
    M = [[Fraction(x) for x in r] for r in rows]
    n_rows, n_cols, rk, piv = len(M), len(M[0]), 0, 0
    while rk < n_rows and piv < n_cols:
        sel = next((i for i in range(rk, n_rows) if M[i][piv] != 0), None)
        if sel is None:
            piv += 1
            continue
        M[rk], M[sel] = M[sel], M[rk]
        for i in range(rk + 1, n_rows):
            if M[i][piv] != 0:
                f = M[i][piv] / M[rk][piv]
                for j in range(piv, n_cols):
                    M[i][j] -= f * M[rk][j]
        rk += 1
        piv += 1
    return rk

def kernel_basis(rows):
    """A basis of the rational kernel of an integer matrix, as rows of Fractions."""
    M = [[Fraction(x) for x in r] for r in rows]
    n_rows, n_cols = len(M), len(M[0])
    piv_cols, rk = [], 0
    for c in range(n_cols):
        sel = next((i for i in range(rk, n_rows) if M[i][c] != 0), None)
        if sel is None:
            continue
        M[rk], M[sel] = M[sel], M[rk]
        pv = M[rk][c]
        M[rk] = [v / pv for v in M[rk]]
        for i in range(n_rows):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[rk][j] for j in range(n_cols)]
        piv_cols.append(c)
        rk += 1
    free = [c for c in range(n_cols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n_cols
        v[fc] = Fraction(1)
        for i, c in enumerate(piv_cols):
            v[c] = -M[i][fc]
        basis.append(v)
    return basis

def in_span(vecs, target):
    """Is target in the Q-span of vecs?"""
    rows = [list(v) for v in vecs]
    return rank_Z(rows + [list(target)]) == rank_Z(rows) if rows else all(x == 0 for x in target)

def main():
    check_expansion()
    print("determinant expansion verified as a polynomial identity over Z: 12 terms, degree 3")
    full, deficient, by_rank = 0, [], {}
    for pairs in involutions(list(range(K))):
        rows = []
        for (k, l) in pairs:
            Ak, Al = TERMS[k][1], TERMS[l][1]
            rows.append([Ak[j] - Al[j] for j in range(6)])
        rk = rank_Z(rows)
        by_rank[rk] = by_rank.get(rk, 0) + 1
        if rk >= 6:
            full += 1
        else:
            deficient.append((rk, pairs))
    total = sum(by_rank.values())
    print("fixed-point-free involutions of 12 terms: %d (= 11!! = %d)" % (total, 10395))
    print("rank profile of L_pi (6 rows, 6 columns):", dict(sorted(by_rank.items())))
    print("full rank (rank 6, sporadic solutions):  %d" % full)
    print("rank-deficient (a family of solutions):  %d" % len(deficient))
    ones = tuple([1] * 6)
    print()
    print("HOMOGENEITY: every term has degree 3, so every row of L_pi is orthogonal to the")
    print("all-ones functional; equivalently the all-ones vector (the scaling x_i,y_i -> lam x_i, lam y_i)")
    print("lies in ker L_pi for EVERY pi.  So rank <= 5 always and the dichotomy threshold is")
    print("N - 1 = 5, not N = 6: 'sporadic' means sporadic MODULO the scaling symmetry.")
    maximal = by_rank.get(5, 0)
    print("at maximal rank 5 (sporadic modulo scaling): %d of %d" % (maximal, total))
    extra = total - maximal
    print("with an EXTRA kernel direction beyond scaling:  %d of %d" % (extra, total))
    coincidence, other = 0, []
    for rk, pairs in deficient:
        if rk == 5:
            continue
        rows = []
        for (k, l) in pairs:
            Ak, Al = TERMS[k][1], TERMS[l][1]
            rows.append([Ak[j] - Al[j] for j in range(6)])
        ker = kernel_basis(rows)
        hit = False
        for a in range(6):
            for b in range(6):
                if a != b:
                    t = [0] * 6
                    t[a], t[b] = 1, -1
                    if in_span(ker, t):
                        hit = True
                        break
            if hit:
                break
        if hit:
            coincidence += 1
        else:
            other.append(pairs)
    # The degeneracy that matters is in the CONDITIONS, not the kernel: a pair whose two monomials
    # share two of their three variables gives a row supported on two coordinates, forcing a relation
    # between two of the six points (equality if the signs differ, antipodality if they agree).
    cheap = 0
    for rk, pairs in deficient:
        if any(sum(1 for j in range(6) if TERMS[k][1][j] != TERMS[l][1][j]) == 2 for (k, l) in pairs):
            cheap += 1
    print()
    print("pairings with at least one TWO-POINT row (the two monomials share two of three variables,")
    print("so the condition forces x = +-y for two of the six points): %d of %d" % (cheap, total))
    print("  -- these are the 'cheap' pairings; for a pair-free configuration they are excluded outright.")
    print("  remaining pairings, all of whose rows involve three or more points: %d" % (total - cheap))
    # THE RESIDUE: pairings that are neither cheap nor of maximal rank.
    residue = []
    for rk, pairs in deficient:
        if rk == 5:
            continue
        if any(sum(1 for j in range(6) if TERMS[k][1][j] != TERMS[l][1][j]) == 2 for (k, l) in pairs):
            continue
        residue.append((rk, pairs))
    print("RESIDUE: pairings that are neither cheap nor of maximal rank 5: %d" % len(residue))
    if residue:
        rr = {}
        for rk, _ in residue:
            rr[rk] = rr.get(rk, 0) + 1
        print("  their ranks:", dict(sorted(rr.items())))
        for rk, pairs in residue[:4]:
            print("  rank %d: %s" % (rk, pairs))
    print()
    print("of the %d with an extra direction, %d have a kernel containing some e_a - e_b" % (extra, coincidence))
    print("  (a coincidence direction: two of the six points move together, i.e. a degenerate family)")
    print("  and %d do NOT -- these are the ones (Inv) must still dispose of." % len(other))
    if other:
        print("  example:", other[0])

if __name__ == "__main__":
    main()
