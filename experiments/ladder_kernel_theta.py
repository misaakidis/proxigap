#!/usr/bin/env python3
"""LADDER-KERNEL THETA VECTORS (DEEP.md's last section, commit bcc721e) --
repairs the S/T isotypic negative from st_modular_relations.py by testing
whether the discrete ladder operator's kernel, rather than a raw coset
indicator, is the true finite-Gaussian/theta eigenvector.

a = (X - X^-1) + i*(Z - Z^-1)
  X    = cyclic shift permutation, X_{j,j+1 mod n} = 1
  Z    = diag(zeta_n^j)  (the T_linear generator from st_modular_relations.py)
  i    = zeta_4, realized EXACTLY as zeta_n^{n/4} (a genuine power of zeta_n
         whenever 4 | n, true for both n=16 and n=32 -- no need to extend
         to Z[zeta_{8n}] here, unlike the Weil-generator section)

a is a cyclic-tridiagonal matrix over Z[zeta_n]: super/subdiagonal +-1
(plain integers), diagonal i*(zeta_n^j - zeta_n^{-j}).

EXACT ARITHMETIC: Z[zeta_n] = Z[X]/(X^{n/2}+1) (n a power of 2, standard
fact, same reduction as st_modular_relations.py), elements represented as
length-n/2 Fraction vectors (Fraction needed for Gaussian elimination /
field inverses, not just the ring). Field inversion via the norm trick
(product of ALL Galois conjugates gives a rational, hence invertible,
norm; alpha^-1 = coinverse/N(alpha)) -- same technique as
rung2_complete_n16.py's cyc_inverse, generalized to any power-of-2 n.
Exact Gaussian elimination over this field computes ker(a) as an exact
Q(zeta_n)-basis.

TESTS:
  (i)   dim ker(a), and whether each kernel basis vector is an EXACT
        S-eigenvector (S from st_modular_relations.py).
  (ii)  do the crystal-atom indicators / classical-cousin count vectors
        lie exactly IN ker(a) (a*v = 0)? (a literal in/out test, chosen
        over a full eigenbasis expansion of a, which is out of scope for
        this pass -- reported honestly.)
  (iii) graded index: dim ker(a restricted to the even-index principal
        submatrix) - dim ker(a restricted to the odd-index principal
        submatrix), a literal reading of "kernel dimension under the
        even/odd fold split", reported as a Dirac-index PROBE (not a
        claim that a is literally chiral/off-diagonal in this splitting
        -- it is not, since a's diagonal term does not vanish within a
        parity sector).

House conventions (exact rational/cyclotomic arithmetic throughout,
Fraction is not a "float" -- the only float use, if any, is an
explicitly flagged complex128 cross-check).
Run: python3 experiments/ladder_kernel_theta.py
"""

import sys
from fractions import Fraction

sys.path.insert(0, "/home/user/proxigap")
from experiments.st_modular_relations import (  # noqa: E402
    build_S, mat_apply, gr_scalar, crystal_atom_vector, gas_atom_vector,
    classical_N_vector)


# ============================================================
# exact Z[zeta_n] / Q(zeta_n) arithmetic, Fraction-coefficient, generic
# for any power-of-2 n (half = n/2 = deg Phi_n)
# ============================================================

def cyc_zero(half):
    return [Fraction(0)] * half


def cyc_from_int(half, c):
    v = cyc_zero(half)
    v[0] = Fraction(c)
    return v


def cyc_add(a, b):
    return [x + y for x, y in zip(a, b)]


def cyc_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def cyc_scale(a, c):
    c = Fraction(c)
    return [x * c for x in a]


def cyc_mul(a, b, half):
    conv = [Fraction(0)] * (2 * half - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    conv[i + j] += x * y
    out = cyc_zero(half)
    for k, c in enumerate(conv):
        if c == 0:
            continue
        if k < half:
            out[k] += c
        else:
            out[k - half] -= c
    return out


def cyc_is_zero(a):
    return all(x == 0 for x in a)


def cyc_power_of_zeta(half, n, k):
    """the element zeta_n^k, exactly, in the length-half basis."""
    v = cyc_zero(half)
    kk = k % n
    if kk < half:
        v[kk] = Fraction(1)
    else:
        v[kk - half] = Fraction(-1)
    return v


def cyc_galois_conj(a, n, half, u):
    """apply sigma_u: zeta_n -> zeta_n^u to a (u odd, coprime to n)."""
    full = [Fraction(0)] * n
    for k, c in enumerate(a):
        if c:
            full[(k * u) % n] += c
    out = cyc_zero(half)
    for k, c in enumerate(full):
        if c == 0:
            continue
        if k < half:
            out[k] += c
        else:
            out[k - half] -= c
    return out


def cyc_inverse(a, n, half):
    """exact field inverse via norm: N(alpha) = product of ALL Galois
    conjugates (a rational number); alpha^-1 = (product of the OTHER
    conjugates) / N(alpha)."""
    units = [u for u in range(1, n) if u % 2 == 1]
    assert len(units) == half
    conjs = {u: cyc_galois_conj(a, n, half, u) for u in units}
    prod_all = cyc_from_int(half, 1)
    for u in units:
        prod_all = cyc_mul(prod_all, conjs[u], half)
    assert all(x == 0 for x in prod_all[1:]), f"norm not rational: {prod_all}"
    N = prod_all[0]
    if N == 0:
        return None
    coinv = cyc_from_int(half, 1)
    for u in units:
        if u == 1:
            continue
        coinv = cyc_mul(coinv, conjs[u], half)
    return cyc_scale(coinv, Fraction(1) / N)


def cyc_eval_complex(a, n):
    import cmath
    zeta = cmath.exp(2j * cmath.pi / n)
    return sum(float(c) * zeta ** k for k, c in enumerate(a))


# ============================================================
# build the ladder operator a
# ============================================================

def build_ladder_operator(n):
    half = n // 2
    i_elt = cyc_power_of_zeta(half, n, n // 4)  # zeta_n^{n/4} = i, exact
    A = [[cyc_zero(half) for _ in range(n)] for _ in range(n)]
    for j in range(n):
        A[j][(j + 1) % n] = cyc_add(A[j][(j + 1) % n], cyc_from_int(half, 1))
        A[j][(j - 1) % n] = cyc_add(A[j][(j - 1) % n], cyc_from_int(half, -1))
        zj = cyc_power_of_zeta(half, n, j)
        zjinv = cyc_power_of_zeta(half, n, -j)
        diag = cyc_mul(i_elt, cyc_sub(zj, zjinv), half)
        A[j][j] = cyc_add(A[j][j], diag)
    return A, half


# ============================================================
# exact Gaussian elimination over Q(zeta_n) -> kernel basis
# ============================================================

def gaussian_kernel(M_in, dim, root_n, half):
    """M_in: dim x dim matrix of length-half Fraction-cyc elements (a COPY
    is made), entries living in the field Q(zeta_{root_n}) (root_n is the
    cyclotomic root order -- NOT necessarily equal to dim, e.g. for a
    principal submatrix dim < root_n). Returns a list of kernel basis
    vectors (each a length-dim list of cyc elements), via exact row
    reduction + free-variable back-substitution."""
    M = [row[:] for row in M_in]
    rows, cols = dim, dim
    pivot_cols = []
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if not cyc_is_zero(M[i][c]):
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = cyc_inverse(M[r][c], root_n, half)
        M[r] = [cyc_mul(x, inv, half) for x in M[r]]
        for i in range(rows):
            if i != r and not cyc_is_zero(M[i][c]):
                factor = M[i][c]
                M[i] = [cyc_sub(M[i][k], cyc_mul(factor, M[r][k], half)) for k in range(cols)]
        pivot_cols.append(c)
        r += 1
        if r == rows:
            break
    rank = r
    free_cols = [c for c in range(cols) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        vec = [cyc_zero(half) for _ in range(dim)]
        vec[fc] = cyc_from_int(half, 1)
        for ridx, pc in enumerate(pivot_cols):
            vec[pc] = cyc_scale(M[ridx][fc], -1)
        basis.append(vec)
    return basis, rank


# ============================================================
# tests
# ============================================================

def is_S_eigenvector(S, v, n, half):
    """v: length-n list of cyc (Fraction) elements. Sv = lambda*v exact?"""
    Sv = [cyc_zero(half) for _ in range(n)]
    for j in range(n):
        for k in range(n):
            sjk = S[j][k]
            if all(x == 0 for x in sjk):
                continue
            # S entries are plain-integer group-ring vectors of length n
            # (root order n); promote to a cyc-basis (half=n/2) element
            # via the same fold used elsewhere.
            sjk_folded = cyc_zero(half)
            for k2, c in enumerate(sjk):
                if c == 0:
                    continue
                if k2 < half:
                    sjk_folded[k2] += c
                else:
                    sjk_folded[k2 - half] -= c
            Sv[j] = cyc_add(Sv[j], cyc_mul(sjk_folded, v[k], half))
    lam = None
    for j in range(n):
        vj, svj = v[j], Sv[j]
        if cyc_is_zero(vj):
            if not cyc_is_zero(svj):
                return None
            continue
        inv_vj = cyc_inverse(vj, len(vj) * 2, len(vj))
        cand = cyc_mul(svj, inv_vj, len(vj))
        if lam is None:
            lam = cand
        elif lam != cand:
            return None
    return lam


def apply_ladder(A, v, n, half):
    out = [cyc_zero(half) for _ in range(n)]
    for j in range(n):
        for k in range(n):
            if not cyc_is_zero(A[j][k]):
                out[j] = cyc_add(out[j], cyc_mul(A[j][k], v[k], half))
    return out


def kernel_of_submatrix(A, indices, n, half):
    m = len(indices)
    sub = [[A[indices[i]][indices[j]] for j in range(m)] for i in range(m)]
    basis, rank = gaussian_kernel(sub, m, n, half)
    return len(basis), rank


def run_for_n(n):
    print(f"\n{'='*92}\nn = {n}\n{'='*92}")
    half = n // 2
    A, half2 = build_ladder_operator(n)
    assert half == half2

    basis, rank = gaussian_kernel(A, n, n, half)
    dim_ker = len(basis)
    print(f"  dim ker(a) = {dim_ker}   (rank(a) = {rank}, n = {n})")

    S = build_S(n)
    print("  (i) is each kernel basis vector an exact S-eigenvector?")
    for idx, v in enumerate(basis):
        lam = is_S_eigenvector(S, v, n, half)
        lam_c = cyc_eval_complex(lam, n) if lam is not None else None
        print(f"    basis vector {idx}: exact S-eigenvector? {lam is not None}"
              + (f"  lambda ~= {lam_c:.4f}  |lambda| ~= {abs(lam_c):.4f}" if lam is not None else ""))
        nz = [j for j, c in enumerate(v) if not cyc_is_zero(c)]
        print(f"      support (nonzero coords): {nz}")

    print("  (ii) do crystal atoms / classical-cousin N lie exactly in ker(a)?")
    from math import gcd
    divs = [d for d in range(2, n) if n % d == 0]
    for E in divs:
        v_int = crystal_atom_vector(n, E)
        v_cyc = [cyc_from_int(half, x) for x in v_int]
        av = apply_ladder(A, v_cyc, n, half)
        in_kernel = all(cyc_is_zero(x) for x in av)
        print(f"    crystal atom E={E}: a*v = 0 exactly? {in_kernel}")
    v_gas = [cyc_from_int(half, x) for x in gas_atom_vector(n)]
    av_gas = apply_ladder(A, v_gas, n, half)
    print(f"    gas vector (QR indicator): a*v = 0 exactly? "
          f"{all(cyc_is_zero(x) for x in av_gas)}")
    for m_cc in sorted({d for d in divs} | {n // 2 + 1 if n // 2 + 1 < n else n - 1}):
        v_cc = [cyc_from_int(half, x) for x in classical_N_vector(n, m_cc)]
        av_cc = apply_ladder(A, v_cc, n, half)
        print(f"    classical-cousin N (m={m_cc}): a*v = 0 exactly? "
              f"{all(cyc_is_zero(x) for x in av_cc)}")

    print("  (iii) graded index (even/odd principal-submatrix kernel dims):")
    evens = [j for j in range(n) if j % 2 == 0]
    odds = [j for j in range(n) if j % 2 == 1]
    dim_even, rank_even = kernel_of_submatrix(A, evens, n, half)
    dim_odd, rank_odd = kernel_of_submatrix(A, odds, n, half)
    index = dim_even - dim_odd
    print(f"    dim ker(a|even) = {dim_even}   dim ker(a|odd) = {dim_odd}   "
          f"INDEX = {index}")

    return dict(n=n, dim_ker=dim_ker, rank=rank, dim_even=dim_even,
                dim_odd=dim_odd, index=index)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    results = []
    for n in (16, 32):
        results.append(run_for_n(n))
    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    for r in results:
        print(f"  n={r['n']}: dim ker(a)={r['dim_ker']}  index(even-odd)={r['index']}")


if __name__ == "__main__":
    main()
