"""ROUND 418: measure the Keystone's K1/K2 gap at one small instance. n=16, j=3 (the middle
odd pencil, d=8), restricted to the "1 doubled cell + 4 single cells" multiplicity pattern
(budget m=6 spent as 2*1+4).

Three counts, by exhaustive search (no sampling):
  (1) all cell-POSITION patterns (ignoring which sign each single cell uses): C(8,1)*C(7,4).
  (2) K1 -- horizon-passing: Ebar_j(C) == 0 in F_2[x]/(x^d-1), the necessary Block-1 condition
      from LANDING_DIGITAL.md Sec 10.1 (sign-blind: doubles contribute x^(2c) at z^2, singles
      contribute x^c at z^1, product's z^j coefficient mod 2).
  (3) actually realized: some sign choice (2^4 per pattern) gives an exact e_j(T) = 0 over Z.

(3) subset (2) subset (1) always, by construction; the gaps measure exactly how much work
K1 (Block 1) and K2 (Block 2, the rank condition) each do. No closed form for either count is
derived here -- this is a measurement, not a proof.
"""
import itertools

n = 16
d = n // 2      # 8
m = n // 2 - 2  # 6
j = 3


def e_poly2(cells_with_mult):
    """F2[x]/(x^d-1) generating-polynomial coefficients. cells_with_mult: list of
    (cell_index, multiplicity in {1,2}). Returns polys[i] = coeff-of-z^i, each a length-d
    0/1 vector (a polynomial in x mod x^d-1 over F_2)."""
    def mul2(a, b):
        out = [0]*d
        for i, u in enumerate(a):
            if u:
                for k, v in enumerate(b):
                    if v:
                        out[(i+k) % d] ^= 1
        return out

    def add2(a, b):
        return [x ^ y for x, y in zip(a, b)]

    polys = [[1] + [0]*(d-1)]
    for c, mu in cells_with_mult:
        step = 1 if mu == 1 else 2
        xc = [0]*d
        xc[(step*c) % d] = 1
        newpolys = [[0]*d for _ in range(len(polys)+step)]
        for i, p in enumerate(polys):
            newpolys[i] = add2(newpolys[i], p)
            newpolys[i+step] = add2(newpolys[i+step], mul2(p, xc))
        polys = newpolys
    return polys


def e_all_exact(points):
    """Exact e_j(T) over Z, T = {zeta^a : a in points}, in the power basis of Z[zeta_n]."""
    def red(c):
        out = [0]*d
        for i, v in enumerate(c):
            k = i % d
            sign = -1 if (i // d) % 2 else 1
            out[k] += sign*v
        return out

    def zeta_pow(a):
        c = [0]*d
        a %= n
        s = 1
        if a >= d:
            a -= d
            s = -1
        c[a] = s
        return c

    es = [[0]*d for _ in range(len(points)+1)]
    es[0] = [1] + [0]*(d-1)
    for a in points:
        z = zeta_pow(a)
        for r in range(len(es)-1, 0, -1):
            prod = [0]*(2*d-1)
            for i, u in enumerate(es[r-1]):
                if u:
                    for k2, v in enumerate(z):
                        if v:
                            prod[i+k2] += u*v
            prod = red(prod)
            es[r] = [x+y for x, y in zip(es[r], prod)]
    return es


def cell_profile(T):
    prof = [0]*d
    for a in T:
        prof[a % d] += 1
    return prof


def main():
    domain = list(range(n))
    actual_Fj = [T for T in itertools.combinations(domain, m)
                 if all(x == 0 for x in e_all_exact(list(T))[j])]

    realized = set()
    for T in actual_Fj:
        prof = cell_profile(T)
        if prof.count(2) == 1 and prof.count(1) == 4:
            cells = tuple(sorted((c, mu) for c, mu in enumerate(prof) if mu > 0))
            realized.add(cells)

    horizon = set()
    total = 0
    for dbl in range(d):
        for singles in itertools.combinations([c for c in range(d) if c != dbl], 4):
            cells = tuple(sorted([(dbl, 2)] + [(s, 1) for s in singles]))
            total += 1
            if all(x == 0 for x in e_poly2(list(cells))[j]):
                horizon.add(cells)

    print(f"n={n} j={j}: total cell-position patterns = {total}")
    print(f"K1 (horizon-passing) = {len(horizon)}")
    print(f"actually realized = {len(realized)}")
    print("realized subset of horizon?", realized <= horizon)
    print("horizon-passing but never realized:", len(horizon - realized))


if __name__ == "__main__":
    main()
