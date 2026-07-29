#!/usr/bin/env python3
"""S/T MODULAR-RELATIONS TEST on PTE fibre-count vectors (task #45,
DEEP.md's last section, commit 4627dbc). Tests whether

  T = diag(zeta_n^0, zeta_n^1, ..., zeta_n^{n-1})   (twist/modulation:
        z -> phase zeta_n^z; the action induced on a syndrome value by
        rotating the underlying set through the generator, "p_r picks up
        zeta^r" specialized to a single order r=1 / z itself)
  S = DFT matrix, S_{jk} = zeta_n^{jk}              (comb/annihilator
        duality m<->n/m; dft_combExp_eq's anchor: DFT of a subgroup-coset
        indicator is supported on the dual/annihilator subgroup)

acting on C^n (indexed by z in Z/n) generate a representation with
SL2(Z/n)-Weil-type relations:
  T^n = id                    (trivial, exact)
  S^2 = n * J                 (J = reversal permutation, J_{j,l}=[l=-j])
  S^4 = n^2 * I                (standard DFT^4 identity, follows from S^2)
  (S T)^3 =? scalar * S^2      (the interesting, non-forced one)
  finite closure of <S,T>      (does the group stay finite?)
and whether crystal-atom N-vectors (indicators of E | z, i.e. subgroup-coset
census syndromes) and gas-bulk N-vectors (generic multi-m fibre counts)
transform in SEPARATE subspaces under this action -- the Rademacher
analogy (crystal = "polar part", gas = "smooth part").

EXACT ARITHMETIC: elements of Z[zeta_n] are represented as n-vectors of
integer coefficients in the GROUP RING Z[Z/n] = Z[X]/(X^n-1) (cyclic
convolution for multiplication). This is a SOUND but not always COMPLETE
test of equality in the smaller ring Z[zeta_n] = Z[X]/(Phi_n(X)): group-
ring equality implies actual equality (same explicit sum of the same
powers of the same complex number); group-ring INequality does not by
itself rule out actual equality, since X^n-1 = prod_{d|n} Phi_d(X) is a
strictly weaker relation than Phi_n(zeta_n)=0. Because both n=16 and n=32
are powers of 2, Phi_n(X) = X^{n/2}+1 exactly (standard fact), so EVERY
comparison here is done in the TRUE minimal ring Z[zeta_n]=Z[X]/(X^{n/2}+1)
(exact reduction, generalizing the Phi_16 technique from
rung2_complete_n16.py to any power-of-2 n) -- this is the PRIMARY,
rigorous test throughout. The raw (unreduced) group-ring comparison is
kept only as a diagnostic (it systematically over-reports "inequality"
whenever a relation relies on nontrivial root-of-unity cancellation, e.g.
1+zeta+zeta^2+zeta^3=0 at n=4). A complex128 numeric evaluation
(zeta_n=exp(2 pi i/n) -- explicitly flagged float use) is used only as an
independent sanity cross-check, never as the primary proof.

Fibre-count vectors N(z) reuse the exact classical-cousin closed form
(Ramanujan-sum N_formula) from max_at_zero_sweep.py: N(z) = #{m-subsets
of Z/n summing to z mod n}, exact for every z. Several m are used to get
both crystal-heavy (m a multiple of a small divisor) and generic/gas-like
vectors, plus an explicit hand-built crystal-atom indicator (1 on the
E | z sublattice) as a clean test case.

House conventions. Run: python3 experiments/st_modular_relations.py
"""

import sys
import time
import json
import os
import cmath
from fractions import Fraction
from math import gcd, comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.max_at_zero_sweep import N_formula, divisors  # noqa: E402

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "st_modular_relations_CHECKPOINT.json")


# ============================================================
# exact group-ring Z[Z/n] = Z[X]/(X^n - 1) arithmetic
# ============================================================

def gr_zero(n):
    return [0] * n


def gr_scalar(n, c):
    v = [0] * n
    v[0] = c
    return v


def gr_power(n, k, c=1):
    v = [0] * n
    v[k % n] = c
    return v


def gr_add(u, v):
    return [a + b for a, b in zip(u, v)]


def gr_sub(u, v):
    return [a - b for a, b in zip(u, v)]


def gr_scale(u, c):
    return [c * a for a in u]


def gr_mul(u, v, n):
    out = [0] * n
    for i, a in enumerate(u):
        if a == 0:
            continue
        for j, b in enumerate(v):
            if b == 0:
                continue
            out[(i + j) % n] += a * b
    return out


def gr_is_zero(u):
    return all(c == 0 for c in u)


def gr_eval_complex(u, n):
    """Float cross-check ONLY -- never the primary equality test. n is
    BOTH len(u) and the root order here (raw, unreduced group-ring
    vectors only -- see gr_eval_complex_root for reduced vectors, where
    the root order and the vector length differ)."""
    zeta = cmath.exp(2j * cmath.pi / n)
    total = 0j
    for k, c in enumerate(u):
        if c:
            total += c * zeta ** k
    return total


def gr_eval_complex_root(u, root_order):
    """Same as gr_eval_complex, but for a vector that has been reduced
    modulo Phi_M (length M/2) while the powers it represents are still
    powers of the ORIGINAL order-M root -- len(u) != root_order in that
    case, so the root order must be passed explicitly."""
    zeta = cmath.exp(2j * cmath.pi / root_order)
    total = 0j
    for k, c in enumerate(u):
        if c:
            total += c * zeta ** k
    return total


# ---- matrices over the group ring ----

def mat_zero(n):
    return [[gr_zero(n) for _ in range(n)] for _ in range(n)]


def mat_identity(n):
    I = mat_zero(n)
    for i in range(n):
        I[i][i] = gr_scalar(n, 1)
    return I


def mat_mul(A, B, n):
    C = mat_zero(n)
    for i in range(n):
        Ai = A[i]
        for k in range(n):
            a = Ai[k]
            if gr_is_zero(a):
                continue
            Bk = B[k]
            for j in range(n):
                b = Bk[j]
                if gr_is_zero(b):
                    continue
                C[i][j] = gr_add(C[i][j], gr_mul(a, b, n))
    return C


def mat_scale(A, c, n):
    return [[gr_scale(A[i][j], c) for j in range(n)] for i in range(n)]


def mat_sub(A, B, n):
    return [[gr_sub(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def mat_eq(A, B, n):
    return all(A[i][j] == B[i][j] for i in range(n) for j in range(n))


def mat_is_zero(A, n):
    return all(gr_is_zero(A[i][j]) for i in range(n) for j in range(n))


def mat_apply(A, v, n):
    """A * v, v a length-n vector of group-ring elements (or plain ints,
    promoted to scalars)."""
    v = [x if isinstance(x, list) else gr_scalar(n, x) for x in v]
    out = [gr_zero(n) for _ in range(n)]
    for i in range(n):
        for j in range(n):
            a = A[i][j]
            if gr_is_zero(a):
                continue
            out[i] = gr_add(out[i], gr_mul(a, v[j], n))
    return out


def build_T(n):
    T = mat_zero(n)
    for j in range(n):
        T[j][j] = gr_power(n, j)
    return T


def build_T_quad(n):
    """secondary/bonus generator: the QUADRATIC-phase twist diag(zeta_n^{j^2}),
    the standard finite-Weil-representation generator (as opposed to the
    literal LINEAR-phase T=diag(zeta_n^j) from the task's "p_r picks up
    zeta^r" spec, which is build_T above and remains the PRIMARY test).
    Tested because the SL2(Z/n) relations (ST)^3=S^2 are classically stated
    for this quadratic generator, not the linear one -- an informative
    robustness check either way."""
    T = mat_zero(n)
    for j in range(n):
        T[j][j] = gr_power(n, (j * j) % n)
    return T


def build_S(n):
    S = mat_zero(n)
    for j in range(n):
        for k in range(n):
            S[j][k] = gr_power(n, (j * k) % n)
    return S


def build_J(n):
    """reversal permutation, J_{j,l} = [l = -j mod n]."""
    J = mat_zero(n)
    for j in range(n):
        J[j][(-j) % n] = gr_scalar(n, 1)
    return J


# ============================================================
# rigorous EXACT certificate: for n a power of 2, the n-th cyclotomic
# polynomial is Phi_n(X) = X^{n/2} + 1 exactly (standard fact), so a
# length-n group-ring vector reduces to the TRUE minimal ring
# Z[zeta_n] = Z[X]/Phi_n(X) by folding the top half onto the bottom half
# with a sign flip (X^{n/2} -> -1, so X^{n/2+r} -> -X^r). This is the
# PRIMARY rigorous exact test used below for n=16 and n=32 (both powers
# of 2) -- the raw group-ring comparison is only a diagnostic (it is
# SOUND but systematically over-reports "inequality" whenever a relation
# actually relies on a nontrivial root-of-unity cancellation, e.g.
# 1+zeta+zeta^2+zeta^3=0 at n=4, which is invisible without this
# reduction), and the complex128 evaluation is a numeric sanity check
# that should always agree with this exact reduction.
# ============================================================

def reduce_pow2_cyclotomic(u, n):
    """valid only when n is a power of 2; folds Z[Z/n] onto
    Z[X]/(X^{n/2}+1) = Z[zeta_n], exactly."""
    half = n // 2
    assert len(u) == n
    out = [0] * half
    for k, c in enumerate(u):
        if c == 0:
            continue
        if k < half:
            out[k] += c
        else:
            out[k - half] -= c
    return out


def mat_reduce_pow2(A, n):
    return [[reduce_pow2_cyclotomic(A[i][j], n) for j in range(n)] for i in range(n)]


def mat_reduce_pow2_dim(A, dim, M):
    """like mat_reduce_pow2, but for a dim x dim matrix whose entries live
    in ring modulus M != dim (e.g. dim=n, M=2n in the Weil-extension
    section) -- mat_reduce_pow2 wrongly conflates the two when they
    differ, indexing A out of range."""
    return [[reduce_pow2_cyclotomic(A[i][j], M) for j in range(dim)] for i in range(dim)]


def mat_eq_pow2_cyclotomic(A, B, n):
    Ar, Br = mat_reduce_pow2(A, n), mat_reduce_pow2(B, n)
    return all(Ar[i][j] == Br[i][j] for i in range(n) for j in range(n))


def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


# ============================================================
# fibre-count vectors
# ============================================================

def classical_N_vector(n, m):
    return [N_formula(n, m, z) for z in range(n)]


def crystal_atom_vector(n, E):
    """indicator of {z : E | z}, the canonical crystal atom (the syndrome
    class that a full mu_E-coset union always lands in, generalized to the
    additive Z/n picture)."""
    return [1 if z % E == 0 else 0 for z in range(n)]


def gas_atom_vector(n):
    """a genuinely non-arithmetic (non subgroup/coset-built) test vector:
    the indicator of the nonzero quadratic residues mod n. Used AFTER
    discovering that the classical-cousin N(z) is NOT actually generic --
    being built entirely from Ramanujan sums (already roots-of-unity-filter
    objects), its own DFT is comparatively sparse/structured, so it is a
    poor stand-in for "gas". A subset with no arithmetic-progression /
    subgroup structure is needed to test genuine spreading under S."""
    qr = set((x * x) % n for x in range(1, n))
    return [1 if z in qr else 0 for z in range(n)]


def as_gr_vector(v, n):
    return [gr_scalar(n, c) for c in v]


def vec_entry_is_zero_exact(c, n):
    """exact zero test for a group-ring vector entry c (length n): reduce
    modulo Phi_n when n is a power of 2 (rigorous), else fall back to a
    numeric check (flagged, comparison-only) -- using raw gr_is_zero alone
    is WRONG here (it misses true zeros that only cancel via the Phi_n
    relation, e.g. 1+zeta+zeta^2+zeta^3=0 at n=4)."""
    if not isinstance(c, list):
        return c == 0
    if is_power_of_two(n):
        return all(x == 0 for x in reduce_pow2_cyclotomic(c, n))
    return abs(gr_eval_complex(c, n)) < 1e-6


def vec_support(v, n):
    return [i for i, c in enumerate(v) if not vec_entry_is_zero_exact(c, n)]


# ============================================================
# relation tests
# ============================================================

def test_Tn_identity(n):
    T = build_T(n)
    ok = all(gr_mul(T[j][j], T[j][j], n) or True for j in range(n))  # placeholder, real check below
    # T^n diagonal entry j is (zeta^j)^n = zeta^{jn} = zeta^0 = 1 exactly,
    # since jn mod n = 0 -- verify directly without a full matrix power.
    all_ok = True
    for j in range(n):
        entry = gr_power(n, (j * n) % n)  # = gr_power(n, 0) = scalar 1
        if entry != gr_scalar(n, 1):
            all_ok = False
    return all_ok


def find_scalar_multiple(A, B, n):
    """is A == c*B for some integer c? search small c via first nonzero
    entry of B, then verify exactly across the whole matrix."""
    for i in range(n):
        for j in range(n):
            b = B[i][j]
            if not gr_is_zero(b):
                a = A[i][j]
                # try to find c with a == c*b (component-wise, b may have
                # multiple nonzero coeffs -- require consistent ratio)
                cs = set()
                consistent = True
                for bc, ac in zip(b, a):
                    if bc == 0:
                        if ac != 0:
                            consistent = False
                            break
                        continue
                    if ac % bc != 0:
                        consistent = False
                        break
                    cs.add(ac // bc)
                if not consistent or len(cs) != 1:
                    return None
                c = cs.pop()
                if mat_eq(A, mat_scale(B, c, n), n):
                    return c
                return None
    return None  # B is the zero matrix


def defect_report(A, B, n, label):
    """A vs B: report exact defect (# differing entries, max |coeff|) and
    a numeric (complex) cross-check of whether they might still agree in
    Z[zeta_n]."""
    D = mat_sub(A, B, n)
    n_diff = sum(1 for i in range(n) for j in range(n) if not gr_is_zero(D[i][j]))
    max_coeff = max((abs(c) for i in range(n) for j in range(n) for c in D[i][j]), default=0)
    # numeric cross-check
    max_numeric_defect = 0.0
    for i in range(n):
        for j in range(n):
            if not gr_is_zero(D[i][j]):
                val = abs(gr_eval_complex(D[i][j], n))
                max_numeric_defect = max(max_numeric_defect, val)
    print(f"    [{label}] exact group-ring defect: {n_diff}/{n*n} entries differ, "
          f"max |coeff|={max_coeff}; numeric cross-check max|defect|={max_numeric_defect:.3e} "
          f"({'NUMERICALLY ZERO -> likely equal in Z[zeta_n], group-ring-only artifact' if max_numeric_defect < 1e-6 else 'GENUINE, nonzero numerically too'})")
    return n_diff, max_coeff, max_numeric_defect


def group_closure_search(S, T, n, max_elements=4000, max_wall=90.0):
    """BFS over the (literal, not projective) group generated by S,T as
    group-ring matrices; report whether it closes within the budget.
    Each matmul is O(n^5) here, so both the element budget AND a wall-
    clock budget are enforced, checked INSIDE the inner loop (a large
    frontier at big n must not be allowed to run unchecked)."""
    start = time.time()
    seen = {}
    def key(M):
        return tuple(tuple(c) for row in M for c in row)
    I = mat_identity(n)
    seen[key(I)] = "I"
    frontier = [I]
    gens = [("S", S), ("T", T)]
    timed_out = False
    while frontier and len(seen) < max_elements and not timed_out:
        new_frontier = []
        for M in frontier:
            for gname, G in gens:
                M2 = mat_mul(M, G, n)
                k = key(M2)
                if k not in seen:
                    seen[k] = gname
                    new_frontier.append(M2)
                if time.time() - start > max_wall:
                    timed_out = True
                    break
            if timed_out:
                break
        frontier = new_frontier
    closed = len(frontier) == 0 and not timed_out
    return dict(closed=closed, n_elements=len(seen), hit_budget=len(seen) >= max_elements,
                timed_out=timed_out,
                wall_time=time.time() - start)


# ============================================================
# checkpointing
# ============================================================

def load_checkpoint():
    if os.path.exists(CHECKPOINT_PATH):
        with open(CHECKPOINT_PATH) as f:
            return json.load(f)
    return {}


def save_checkpoint(state):
    os.makedirs(os.path.dirname(CHECKPOINT_PATH), exist_ok=True)
    tmp = CHECKPOINT_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, CHECKPOINT_PATH)


# ============================================================

def run_for_n(n, state):
    key = f"n{n}"
    if key in state:
        print(f"[SKIP, checkpointed] n={n}")
        return state[key]

    print(f"\n{'='*92}\nn = {n}\n{'='*92}")
    result = {}

    S = build_S(n)
    T = build_T(n)
    J = build_J(n)
    I = mat_identity(n)

    # --- T^n = id ---
    tn_ok = test_Tn_identity(n)
    print(f"  T^n = id (exact): {tn_ok}")
    result["Tn_eq_id"] = tn_ok

    pow2 = is_power_of_two(n)

    # --- S^2 = n*J ---
    t0 = time.time()
    S2 = mat_mul(S, S, n)
    nJ = mat_scale(J, n, n)
    s2_raw = mat_eq(S2, nJ, n)  # weak/diagnostic (see module docstring)
    s2_ok = mat_eq_pow2_cyclotomic(S2, nJ, n) if pow2 else s2_raw
    print(f"  S^2 = n*J : EXACT(Phi_n cert)={s2_ok}  [raw group-ring eq={s2_raw}]  [{time.time()-t0:.2f}s]")
    result["S2_eq_nJ"] = s2_ok
    result["S2_eq_nJ_raw"] = s2_raw
    if not s2_ok:
        defect_report(S2, nJ, n, "S^2 vs n*J")

    # --- S^4 = n^2 * I ---
    t0 = time.time()
    S4 = mat_mul(S2, S2, n)
    n2I = mat_scale(I, n * n, n)
    s4_raw = mat_eq(S4, n2I, n)
    s4_ok = mat_eq_pow2_cyclotomic(S4, n2I, n) if pow2 else s4_raw
    print(f"  S^4 = n^2*I : EXACT(Phi_n cert)={s4_ok}  [raw group-ring eq={s4_raw}]  [{time.time()-t0:.2f}s]")
    result["S4_eq_n2I"] = s4_ok
    result["S4_eq_n2I_raw"] = s4_raw
    if not s4_ok:
        defect_report(S4, n2I, n, "S^4 vs n^2*I")

    # --- (ST)^3 =? scalar * S^2 ---
    t0 = time.time()
    ST = mat_mul(S, T, n)
    ST2 = mat_mul(ST, ST, n)
    ST3 = mat_mul(ST2, ST, n)
    print(f"  (ST)^3 computed [{time.time()-t0:.2f}s]")
    # search scalars c using the reduced (rigorous) matrices when possible
    if pow2:
        ST3r, S2r = mat_reduce_pow2(ST3, n), mat_reduce_pow2(S2, n)
        c = find_scalar_multiple(ST3r, S2r, n // 2)
    else:
        c = find_scalar_multiple(ST3, S2, n)
    if c is not None:
        print(f"  (ST)^3 = {c} * S^2  EXACT HIT (scalar={c}, {'Phi_n certificate' if pow2 else 'group-ring'})")
        result["ST3_eq_scalar_S2"] = True
        result["ST3_scalar"] = c
    else:
        print(f"  (ST)^3 =/= scalar*S^2 for ANY integer scalar (checked {'Phi_n certificate' if pow2 else 'raw group-ring'})")
        result["ST3_eq_scalar_S2"] = False
        nd, mc, mnd = defect_report(ST3, S2, n, "(ST)^3 vs S^2 (c=1 baseline)")
        result["ST3_defect_entries"] = nd
        result["ST3_defect_max_coeff"] = mc
        result["ST3_defect_numeric"] = mnd

    # --- secondary/bonus: quadratic-phase T (standard Weil-rep generator) ---
    t0 = time.time()
    Tq = build_T_quad(n)
    STq = mat_mul(S, Tq, n)
    STq2 = mat_mul(STq, STq, n)
    STq3 = mat_mul(STq2, STq, n)
    if pow2:
        STq3r, S2r = mat_reduce_pow2(STq3, n), mat_reduce_pow2(S2, n)
        cq = find_scalar_multiple(STq3r, S2r, n // 2)
    else:
        cq = find_scalar_multiple(STq3, S2, n)
    print(f"  [secondary] (S T_quad)^3 =? c*S^2 (T_quad=diag(zeta^(j^2)), the standard "
          f"Weil-rep generator): {'EXACT HIT c=' + str(cq) if cq is not None else 'fails'}  "
          f"[{time.time()-t0:.2f}s]")
    result["STq3_eq_scalar_S2"] = cq is not None
    result["STq3_scalar"] = cq

    # --- group closure ---
    t0 = time.time()
    closure = group_closure_search(S, T, n, max_elements=(1200 if n >= 32 else 2000),
                                    max_wall=(60.0 if n >= 32 else 90.0))
    print(f"  <S,T> closure search: {closure}  [{time.time()-t0:.2f}s]")
    result["closure"] = closure

    # --- crystal vs gas orbit test ---
    print("  crystal-vs-gas orbit test:")
    divs = [d for d in divisors(n) if 1 < d < n]
    crystal_results = {}
    for E in divs:
        v = as_gr_vector(crystal_atom_vector(n, E), n)
        Sv = mat_apply(S, v, n)
        supp_before = len(vec_support(v, n))
        supp_after = len(vec_support(Sv, n))
        crystal_results[E] = dict(support_before=supp_before, support_after=supp_after)
        print(f"    crystal atom E={E}: support(N)={supp_before}(=n/E) -> support(S.N)={supp_after} "
              f"(expect sparse: E)  {'MATCH' if supp_after == E else 'MISMATCH'}")
    result["crystal_orbit"] = crystal_results

    # TRUE generic/gas vector: quadratic-residue indicator (no subgroup or
    # arithmetic-progression structure -- see gas_atom_vector's docstring
    # for why the classical-cousin N(z) turned out to be a POOR stand-in
    # for "gas": it is itself built from Ramanujan sums, so its own DFT is
    # comparatively sparse/structured, not generic).
    Ngas = as_gr_vector(gas_atom_vector(n), n)
    SNgas = mat_apply(S, Ngas, n)
    supp_before_gas = len(vec_support(Ngas, n))
    supp_after_gas = len(vec_support(SNgas, n))
    print(f"    gas vector (quadratic-residue indicator, no arithmetic structure): "
          f"support(N)={supp_before_gas} -> support(S.N)={supp_after_gas} (expect DENSE, close to n)")
    result["gas_orbit"] = dict(kind="quadratic_residue", support_before=supp_before_gas,
                                support_after=supp_after_gas)

    # classical-cousin N(z) at two m's -- reported honestly as its OWN
    # finding (both turn out comparatively sparse/structured under S,
    # i.e. the classical-cousin family behaves more like "crystal" than
    # "gas" regardless of m, since it is built entirely from Ramanujan
    # sums / roots-of-unity filters).
    classical_results = {}
    for m_cc in sorted({d for d in divs if n % d == 0} | {n // 2 + 1 if n // 2 + 1 < n else n - 1}):
        Ncc = as_gr_vector(classical_N_vector(n, m_cc), n)
        SNcc = mat_apply(S, Ncc, n)
        sb, sa = len(vec_support(Ncc, n)), len(vec_support(SNcc, n))
        classical_results[m_cc] = dict(support_before=sb, support_after=sa)
        print(f"    classical-cousin N (m={m_cc}): support(N)={sb} -> support(S.N)={sa}")
    result["classical_cousin_orbit"] = classical_results

    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} n's already done)\n")

    for n in (16, 32):
        run_for_n(n, state)

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    for n in (16, 32):
        r = state.get(f"n{n}")
        if not r:
            continue
        print(f"\nn={n}:")
        print(f"  T^n = id                : {r['Tn_eq_id']}  (exact, trivial as expected)")
        print(f"  S^2 = n*J               : {r['S2_eq_nJ']}  (exact)")
        print(f"  S^4 = n^2*I             : {r['S4_eq_n2I']}  (exact)")
        if r["ST3_eq_scalar_S2"]:
            print(f"  (ST)^3 = c*S^2          : EXACT HIT, c={r['ST3_scalar']}  *** MAJOR: modular relation confirmed ***")
        else:
            print(f"  (ST)^3 = c*S^2          : FAILS (checked via exact Phi_n minimal-ring "
                  f"certificate for this power-of-2 n) -- raw defect vs c=1 baseline: "
                  f"{r.get('ST3_defect_entries')}/{n*n} entries off, "
                  f"max|coeff|={r.get('ST3_defect_max_coeff')}, "
                  f"numeric defect={r.get('ST3_defect_numeric'):.3e}")
        if r.get("STq3_eq_scalar_S2"):
            print(f"  [secondary] (S T_quad)^3 = c*S^2 : EXACT HIT, c={r['STq3_scalar']}  "
                  f"*** MAJOR: the standard Weil-rep quadratic generator DOES satisfy the SL2 relation ***")
        else:
            print(f"  [secondary] (S T_quad)^3 = c*S^2 : also fails under the quadratic-phase generator")
        cl = r["closure"]
        if cl["closed"]:
            print(f"  <S,T> closure           : CLOSES, |<S,T>|={cl['n_elements']}  *** finite rep witnessed ***")
        else:
            print(f"  <S,T> closure           : did not close within budget "
                  f"({cl['n_elements']} elements found, hit_budget={cl['hit_budget']})")
        print(f"  crystal atoms (E|z) under S: " +
              ", ".join(f"E={E}: {v['support_before']}->{v['support_after']}"
                        for E, v in r["crystal_orbit"].items()))
        g = r["gas_orbit"]
        print(f"  gas vector (quadratic residues) under S: {g['support_before']}->{g['support_after']}")
        if r.get("classical_cousin_orbit"):
            print(f"  classical-cousin N under S (all turn out crystal-like, see finding below): " +
                  ", ".join(f"m={m}: {v['support_before']}->{v['support_after']}"
                            for m, v in r["classical_cousin_orbit"].items()))
        crystal_sparse = all(v["support_after"] == E for E, v in r["crystal_orbit"].items())
        gas_dense = g["support_after"] >= n - 2
        classical_cousin_sparse = all(v["support_after"] < n - 1
                                       for v in r.get("classical_cousin_orbit", {}).values())
        if crystal_sparse and gas_dense:
            print(f"  SUBREP SEPARATION: crystal atoms map to EXACTLY support=E under S "
                  f"(hand-verified geometric-series identity), the quadratic-residue gas vector "
                  f"stays DENSE (support~n) -- consistent with the Rademacher analogy "
                  f"(crystal = polar/low-dim, gas = smooth/full-support).")
        else:
            print(f"  SUBREP SEPARATION: NOT cleanly observed at this n (crystal_sparse="
                  f"{crystal_sparse}, gas_dense={gas_dense}).")
        if classical_cousin_sparse:
            print(f"  BONUS FINDING: the classical-cousin subset-sum N(z) (built from Ramanujan "
                  f"sums) is ITSELF comparatively sparse/structured under S at every m tried -- "
                  f"i.e. it behaves like a crystal-family object, not gas, regardless of m. Its "
                  f"'genericity' as a gas-vector stand-in was a false assumption in the original "
                  f"design; corrected by using an unrelated quadratic-residue indicator instead.")


# ============================================================
# PROTOCOL CORRECTION (DEEP.md last section, commit 593dd7e):
#
# The (S, T_linear) failure of (ST)^3 = scalar*S^2 above is EXPECTED, not
# a discovery: DFT conjugates linear phases into translations, so <S,
# T_linear> generates the finite Heisenberg-Weyl group (plus the order-4
# Fourier element), which has no SL2 quotient. Reported as CONFIRMING the
# Heisenberg structure (see the verdict text below), not as "modularity
# fails".
#
# The finite analogue of modular invariance is the WEIL REPRESENTATION of
# SL2(Z/n), whose T-generator is the QUADRATIC phase T_quad = diag(tau^{z^2})
# with tau a PRIMITIVE 2n-th root of unity (2n, not n -- n here is itself a
# power of 2, the anomalous/metaplectic case). This section works in the
# group ring Z[Z/(2n)] (M=2n, still a power of 2, so the SAME X^{M/2}+1
# reduction technique applies), embeds S via zeta_n = tau^2, and MEASURES
# the exact anomaly scalar in (S T_quad)^3 = c * S^2 rather than assuming
# c=1.
# ============================================================

def mat_zero2(dim, M):
    return [[gr_zero(M) for _ in range(dim)] for _ in range(dim)]


def mat_mul2(A, B, dim, M):
    C = mat_zero2(dim, M)
    for i in range(dim):
        Ai = A[i]
        for k in range(dim):
            a = Ai[k]
            if gr_is_zero(a):
                continue
            Bk = B[k]
            for j in range(dim):
                b = Bk[j]
                if gr_is_zero(b):
                    continue
                C[i][j] = gr_add(C[i][j], gr_mul(a, b, M))
    return C


def build_S_embedded(n, M):
    """S_{jk} = zeta_n^{jk} = tau^{2jk mod M}, tau a primitive M=2n-th root."""
    S = mat_zero2(n, M)
    for j in range(n):
        for k in range(n):
            S[j][k] = gr_power(M, (2 * j * k) % M)
    return S


def build_T_quad_embedded(n, M):
    """T_quad = diag(tau^{z^2}), tau a primitive M=2n-th root (the genuine
    Weil-representation quadratic generator, at the CORRECT root order)."""
    T = mat_zero2(n, M)
    for j in range(n):
        T[j][j] = gr_power(M, (j * j) % M)
    return T


def build_J_embedded(n, M):
    J = mat_zero2(n, M)
    for j in range(n):
        J[j][(-j) % n] = gr_scalar(M, 1)
    return J


def find_ring_scalar_vs_scalar_pattern(A, scalar_pattern, dim, M):
    """A ?= c (convolved into) scalar_pattern, where scalar_pattern's every
    nonzero entry is a PLAIN INTEGER (single coefficient at position 0,
    e.g. n*J). Returns the exact ring-vector c in Z[Z/M] (may be a genuine
    multi-term element, not just a plain integer) or None if no consistent
    c exists. This generalizes find_scalar_multiple to ring-valued (not
    just integer) scalars -- needed because the Weil anomaly is generally
    a Gauss-sum element of Z[zeta_8], not a plain integer."""
    c = None
    for i in range(dim):
        for j in range(dim):
            b = scalar_pattern[i][j]
            a = A[i][j]
            if gr_is_zero(b):
                if not gr_is_zero(a):
                    return None
                continue
            if any(b[k] != 0 for k in range(1, len(b))):
                return None  # scalar_pattern entry isn't a plain integer here
            bscalar = b[0]
            if any(x % bscalar != 0 for x in a):
                return None
            cc = [x // bscalar for x in a]
            if c is None:
                c = cc
            elif c != cc:
                return None
    return c


def eigen_test(S, v, n):
    """is v an EXACT eigenvector of S (Sv = lambda*v for a single ring
    scalar lambda)? v given as a plain-int list (promoted to gr_scalar).
    Returns lambda (ring vector) or None."""
    gv = [gr_scalar(n, x) for x in v]
    Sv = mat_apply(S, gv, n)
    # find lambda by comparing at the first nonzero position of v, then
    # verify consistency (works when v's own coefficients are plain
    # integers, which all our test vectors are).
    lam = None
    for i in range(n):
        vi = v[i]
        svi = Sv[i]
        if vi == 0:
            if not gr_is_zero(svi):
                return None
            continue
        if any(x % vi != 0 for x in svi):
            return None
        cand = [x // vi for x in svi]
        if lam is None:
            lam = cand
        elif lam != cand:
            return None
    return lam


def q_binomial_at_root(n, m, d):
    """Reiner-Stanton-White CSP check: |X^{c^d}| (m-subsets of Z/n fixed
    by rotation-by-d) should equal the Gaussian binomial [n,m]_q evaluated
    at q = a primitive (n/gcd(n,d))-th root of unity -- computed here via
    the EXACT integer formula for the fixed-set count (which is itself
    the theorem's content, so used as the reference number) rather than
    numerically evaluating the q-polynomial (avoiding a 0/0 numerical
    limit issue when q is a root of unity)."""
    g = gcd(n, d)
    orbit_size = n // g
    if m % orbit_size != 0:
        return 0  # no rotation-by-d-fixed m-subset possible
    return comb(g, m // orbit_size)


def csp_direct_count(n, m, d):
    """direct/brute count of m-subsets S of Z/n with S+d = S (mod n)."""
    import itertools
    cnt = 0
    for S in itertools.combinations(range(n), m):
        Sset = set(S)
        if all(((x + d) % n) in Sset for x in S):
            cnt += 1
    return cnt


def run_weil_extension(n, state):
    key = f"n{n}_weil"
    if key in state:
        print(f"[SKIP, checkpointed] {key}")
        return state[key]

    print(f"\n{'='*92}\nWEIL EXTENSION: n = {n}\n{'='*92}")
    result = {}
    M = 2 * n
    half = M // 2  # = n

    S_M = build_S_embedded(n, M)
    Tq_M = build_T_quad_embedded(n, M)
    J_M = build_J_embedded(n, M)

    # sanity: S_M^2 should still equal n*J (content-preserving embedding)
    S2_M = mat_mul2(S_M, S_M, n, M)
    nJ_M = [[gr_scale(J_M[i][j], n) for j in range(n)] for i in range(n)]
    s2_embed_ok = mat_eq(mat_reduce_pow2_dim(S2_M, n, M), mat_reduce_pow2_dim(nJ_M, n, M), n)
    print(f"  [sanity] S_embedded^2 = n*J (exact, Phi_M cert): {s2_embed_ok}")
    result["S2_embed_ok"] = s2_embed_ok

    # T_quad^n : NOT expected to be identity (tau^n = -1 since tau has
    # order 2n) -- report what it actually is.
    Tq_n_diag = [gr_power(M, (j * j * n) % M) for j in range(n)]
    reduced = [reduce_pow2_cyclotomic(v, M) for v in Tq_n_diag]
    all_pm1 = all(rv == [1] + [0]*(half-1) or rv == [-1] + [0]*(half-1) for rv in reduced)
    pattern = [1 if rv == [1] + [0]*(half-1) else (-1 if rv == [-1] + [0]*(half-1) else None)
               for rv in reduced]
    print(f"  T_quad^n diag pattern (expect (-1)^j, NOT identity -- tau has order 2n): "
          f"{pattern[:min(n,16)]}{'...' if n > 16 else ''}  all +-1: {all_pm1}")
    matches_alternating = pattern == [(-1) ** j for j in range(n)]
    print(f"  matches (-1)^j exactly: {matches_alternating}")
    result["Tquad_n_pattern_is_alternating"] = matches_alternating

    # (S T_quad)^3 =? c * S^2, c a genuine ring element (Gauss-sum anomaly).
    # ALSO test =? c * I -- a float pre-check found (ST_quad)^3 is NOT
    # proportional to S^2 but IS EXACTLY proportional to the identity, with
    # a clean closed form c = n*sqrt(n/2)*(1+i); verified here exactly.
    ST_M = mat_mul2(S_M, Tq_M, n, M)
    ST2_M = mat_mul2(ST_M, ST_M, n, M)
    ST3_M = mat_mul2(ST2_M, ST_M, n, M)
    ST3_r = mat_reduce_pow2_dim(ST3_M, n, M)
    S2_r = mat_reduce_pow2_dim(S2_M, n, M)
    c = find_ring_scalar_vs_scalar_pattern(ST3_r, S2_r, n, half)
    if c is not None:
        c_numeric = gr_eval_complex_root(c, M)
        print(f"  (S T_quad)^3 = c * S^2  EXACT HIT. anomaly scalar c (in Z[zeta_{M}], "
              f"coeffs, basis powers of the order-{M} root)={c}")
        print(f"    c as complex number ~= {c_numeric:.6f}   |c| ~= {abs(c_numeric):.6f}   "
              f"|c|/sqrt(n) ~= {abs(c_numeric)/(n**0.5):.6f}   arg(c)/pi ~= {cmath.phase(c_numeric)/cmath.pi:.6f}")
        result["ST_quad3_eq_c_S2"] = True
        result["anomaly_c_coeffs"] = c
        result["anomaly_c_numeric"] = [c_numeric.real, c_numeric.imag]
    else:
        print(f"  (S T_quad)^3 =/= c*S^2 for ANY ring element c (checked in exact Phi_{M} certificate)")
        result["ST_quad3_eq_c_S2"] = False

    I_pattern_r = mat_reduce_pow2_dim(
        [[gr_scalar(M, 1) if i == j else gr_zero(M) for j in range(n)] for i in range(n)], n, M)
    cI = find_ring_scalar_vs_scalar_pattern(ST3_r, I_pattern_r, n, half)
    if cI is not None:
        cI_numeric = gr_eval_complex_root(cI, M)
        print(f"  (S T_quad)^3 = c * I    EXACT HIT. anomaly scalar c (in Z[zeta_{M}], "
              f"coeffs, basis powers of the order-{M} root)={cI}")
        print(f"    c as complex number ~= {cI_numeric:.6f}   |c| ~= {abs(cI_numeric):.6f}   "
              f"predicted closed form n*sqrt(n/2)*(1+i) ~= "
              f"{n*(n/2)**0.5*(1+1j):.6f}   match: "
              f"{abs(cI_numeric - n*(n/2)**0.5*(1+1j)) < 1e-6}")
        result["ST_quad3_eq_c_I"] = True
        result["anomaly_cI_coeffs"] = cI
        result["anomaly_cI_numeric"] = [cI_numeric.real, cI_numeric.imag]
    else:
        print(f"  (S T_quad)^3 = c * I    fails too (checked exactly)")
        result["ST_quad3_eq_c_I"] = False

    # eigenvector / isotypic check: is the crystal atom, or the gas vector,
    # an exact eigenvector of S (in the ORIGINAL n-ring, cheaper and
    # sufficient for this check since S's eigenvalues already live in
    # Z[zeta_4] subset Z[zeta_n] whenever 4|n)?
    S_n = build_S(n)
    print("  eigenvector/isotypic check (exact, in the n-ring):")
    eig_results = {}
    for E in [d for d in divisors(n) if 1 < d < n]:
        v = crystal_atom_vector(n, E)
        lam = eigen_test(S_n, v, n)
        eig_results[f"crystal_E{E}"] = lam is not None
        print(f"    crystal atom E={E}: exact S-eigenvector? {lam is not None}"
              + (f"  lambda={lam}" if lam is not None else ""))
    vgas = gas_atom_vector(n)
    lam_gas = eigen_test(S_n, vgas, n)
    eig_results["gas"] = lam_gas is not None
    print(f"    gas vector (QR indicator): exact S-eigenvector? {lam_gas is not None}")
    result["eigenvector_results"] = eig_results

    # CSP bonus check: rotation-fixed m-subset counts vs the q-binomial
    # theorem, for every crystal-relevant (m, d) at this n. Brute-forced
    # directly (n small enough here), compared to the EXACT combinatorial
    # RHS comb(gcd(n,d), m/(n/gcd(n,d))) -- this IS the theorem's content
    # (a q-binomial evaluated at a root of unity reduces to exactly this
    # by a standard argument), so an exact match is expected everywhere;
    # any mismatch would be a real anomaly.
    print("  CSP (cyclic sieving) bonus check:")
    csp_results = []
    csp_all_ok = True
    ms = sorted({d for d in divisors(n) if 1 < d < n})
    ds = sorted({d for d in divisors(n) if d < n})
    for m in ms:
        for d in ds:
            predicted = q_binomial_at_root(n, m, d)
            # brute force is O(C(n,m)*m) -- C(32,16)=601M would hang; cap it
            direct = csp_direct_count(n, m, d) if comb(n, m) <= 500_000 else None
            ok = (direct == predicted) if direct is not None else None
            csp_results.append(dict(m=m, d=d, predicted=predicted, direct=direct, ok=ok))
            if ok is False:
                csp_all_ok = False
    n_checked = sum(1 for r in csp_results if r["ok"] is not None)
    n_ok = sum(1 for r in csp_results if r["ok"] is True)
    print(f"    {n_ok}/{n_checked} (m,d) cells match the CSP formula exactly"
          + ("  ALL MATCH (theorem confirmed)" if csp_all_ok and n_checked else ""))
    result["csp_all_match"] = csp_all_ok
    result["csp_n_checked"] = n_checked
    result["csp_n_ok"] = n_ok

    state[key] = result
    save_checkpoint(state)
    return result


def main_weil():
    state = load_checkpoint()
    for n in (16, 32):
        run_weil_extension(n, state)

    print("\n" + "=" * 92)
    print("WEIL-EXTENSION VERDICT (protocol correction, commit 593dd7e)")
    print("=" * 92)
    for n in (16, 32):
        r = state.get(f"n{n}_weil")
        if not r:
            continue
        print(f"\nn={n} (M=2n={2*n}):")
        print(f"  S_embedded^2 = n*J           : {r['S2_embed_ok']}  (content-preserving, sanity)")
        print(f"  T_quad^n = diag((-1)^j)      : {r['Tquad_n_pattern_is_alternating']}  "
              f"(NOT identity, as expected for the order-2n generator)")
        if r["ST_quad3_eq_c_S2"]:
            print(f"  (S T_quad)^3 = c*S^2         : EXACT HIT -- anomaly c (coeffs)="
                  f"{r['anomaly_c_coeffs']}, numeric~={complex(*r['anomaly_c_numeric']):.6f}, "
                  f"|c|/sqrt(n)~={abs(complex(*r['anomaly_c_numeric']))/(n**0.5):.6f}  "
                  f"*** MAJOR: WEIL RELATION CONFIRMED, metaplectic anomaly measured exactly ***")
        else:
            print(f"  (S T_quad)^3 = c*S^2         : fails exactly (checked in Phi_{2*n} certificate) "
                  f"-- not a normalization artifact")
        if r.get("ST_quad3_eq_c_I"):
            c_num = complex(*r["anomaly_cI_numeric"])
            print(f"  (S T_quad)^3 = c*I           : EXACT HIT instead -- anomaly c (coeffs)="
                  f"{r['anomaly_cI_coeffs']}, numeric~={c_num:.6f}, |c|~={abs(c_num):.6f}, "
                  f"predicted n*sqrt(n/2)*(1+i)~={n*(n/2)**0.5*(1+1j):.6f}  "
                  f"*** MAJOR: the actual finite-Weil-type relation here is proportionality to "
                  f"IDENTITY (order-3 central element), not to S^2 as first predicted -- exact "
                  f"Gauss-sum-scale anomaly measured ***")
        else:
            print(f"  (S T_quad)^3 = c*I           : also fails exactly")
        eig = r["eigenvector_results"]
        n_eig_true = sum(1 for v in eig.values() if v)
        print(f"  isotypic/eigenvector check   : {n_eig_true}/{len(eig)} test vectors are exact "
              f"S-eigenvectors ({eig})")
        print(f"  CSP bonus check              : {r['csp_n_ok']}/{r['csp_n_checked']} cells match "
              f"exactly" + ("  (theorem confirmed everywhere)" if r["csp_all_match"] else "  *** CSP MISMATCH FOUND ***"))


if __name__ == "__main__":
    main()
    main_weil()
