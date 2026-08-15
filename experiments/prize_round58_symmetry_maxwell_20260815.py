#!/usr/bin/env python3
"""
ROUND 58 -- the symmetry-extended Maxwell rule (Fowler & Guest 2000) for band-vanishing
configurations.

Registered in R57 §5.  R57 verified the scalar law

    rank R = min(2w, s-1),  f = max(s-2w, 1),  ss = max(2w-s+1, 0)

exhaustively but did not prove it.  The symmetry-extended rule refines f - ss = s - C into an
equation between characters of the symmetry group.  Because the rigidity matrix R is equivariant
for the rotation group that stabilises the configuration, ker R and coker R are representations,
and the refined rule is

    Gamma(f) - Gamma(ss) = Gamma(disp) - Gamma(con)              (as virtual characters)

with Gamma(disp) the permutation representation on the s sites and Gamma(con) the representation
carried by the w complex band constraints, each contributing chi_r + chi_{-r}.

This script does four things.

  §1  PREDICT.  The multiplicity formula
          mult_j(f) - mult_j(ss) = s/m - N_m(j) - N_m(-j),   N_m(j) = #{r in [1,w] : r = j mod m}
      for the symmetry group C_m.  Specialised to a coset (m = s = d) it *proves* R57's law.

  §2  VERIFY per irrep.  Numerically decompose ker R and coker R^T into isotypic components for
      every band-vanishing coset at n = 16, 32, 64 and w = 1..8, and compare against §1.  This is
      strictly stronger than R57's dimension check.

  §3  THE MOD-p COUNT.  Over F_p there is no reality constraint: the band costs w constraints,
      not 2w.  Maxwell over F_p therefore gives ss = max(w-s+1, 0), and the window

          w+1 <= s <= 2w

      is exactly "self-stressed over R, floppy over F_p".  Check that both known sporadic
      counterexamples (R50, R51) lie in it, and that the open residue of R-C' is contained in it.

  §4  THE FLOPPY MODE AND THE FIRST MOMENT.  R51's surviving heuristic divides the naive first
      moment by n.  The floppy rotation mode is why: solutions come in 1-dimensional orbits.  This
      predicts the exponent should be w, not s-2 -- the two agree only at s = w+2, which is where
      all of R51's data lived.  Test at s = w+3, where they differ by a factor of p.
"""
import itertools
import math
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from pte_bench_20260815 import isprime, d0_of  # noqa: E402


# ---------------------------------------------------------------------------------------------
# §1  the predicted character decomposition
# ---------------------------------------------------------------------------------------------

def predict(s, w, m):
    """Predicted mult_j(f) - mult_j(ss) for j = 0..m-1, for a configuration whose symmetry group
    is the rotation group C_m acting freely on s sites (so m | s).

    Gamma(disp) = (s/m) x regular representation of C_m.
    Gamma(con)  = sum_{r=1}^{w} (chi_{r mod m} + chi_{-r mod m}).
    """
    assert s % m == 0
    per = s // m
    out = []
    for j in range(m):
        n_pos = sum(1 for r in range(1, w + 1) if r % m == j % m)
        n_neg = sum(1 for r in range(1, w + 1) if (-r) % m == j % m)
        out.append(per - n_pos - n_neg)
    return out


def predict_coset(d, w):
    """The coset case m = s = d, stated as (f, ss, irreps carrying them)."""
    v = predict(d, w, d)
    f_irreps = [j for j, x in enumerate(v) if x > 0]
    ss_irreps = [j for j, x in enumerate(v) if x < 0]
    f = sum(x for x in v if x > 0)
    ss = -sum(x for x in v if x < 0)
    return f, ss, f_irreps, ss_irreps, v


# ---------------------------------------------------------------------------------------------
# §2  the measured decomposition
# ---------------------------------------------------------------------------------------------

def rigidity_matrix(sites, n, w):
    """R[r, j] = i r z_j^r, split into real and imaginary parts.  2w rows, s columns."""
    z = np.exp(2j * np.pi * np.asarray(sites, dtype=float) / n)
    rows = []
    for r in range(1, w + 1):
        v = 1j * r * z ** r
        rows.append(v.real)
        rows.append(v.imag)
    return np.array(rows)


def isotypic_multiplicities(basis, sites, n, m, c0):
    """Decompose the real subspace spanned by `basis` (rows = vectors in R^s, indexed by site)
    into isotypic components of C_m.

    The generator g of C_m is rotation by zeta_m = exp(2 pi i / m); it permutes the sites.  Its
    action on displacement space is the permutation matrix.  The multiplicity of the complex irrep
    chi_j is  (1/m) sum_a trace(P^a | V) * conj(zeta_m^{aj}).
    """
    if basis.size == 0:
        return [0] * m
    idx = {x: i for i, x in enumerate(sites)}
    step = n // m
    perm = np.zeros((len(sites), len(sites)))
    for i, x in enumerate(sites):
        perm[idx[(x + step) % n], i] = 1.0

    # orthonormal basis for V
    q, _ = np.linalg.qr(basis.T)
    q = q[:, : np.linalg.matrix_rank(basis, tol=1e-9)]

    mults = []
    P = np.eye(len(sites))
    traces = []
    for a in range(m):
        traces.append(np.trace(q.T @ P @ q))
        P = perm @ P
    for j in range(m):
        val = sum(traces[a] * np.exp(-2j * np.pi * a * j / m) for a in range(m)) / m
        mults.append(val)
    return mults


def measure_coset(n, d, w, c0=1):
    """Measure f, ss and their isotypic decomposition for the coset c0 * mu_d inside mu_n."""
    step = n // d
    sites = [(c0 + k * step) % n for k in range(d)]
    R = rigidity_matrix(sites, n, w)
    u, sv, vt = np.linalg.svd(R, full_matrices=True)
    tol = max(R.shape) * (sv[0] if sv.size else 1.0) * 1e-10
    rank = int((sv > tol).sum())
    ker = vt[rank:]                      # floppy modes, in R^s
    f = ker.shape[0]
    ss = R.shape[0] - rank
    fm = isotypic_multiplicities(ker, sites, n, d, c0)
    return rank, f, ss, fm


# ---------------------------------------------------------------------------------------------

def section1_and_2():
    print("=" * 94)
    print("§1-2  the symmetry-extended rule for cosets: prediction vs measurement, per irrep")
    print("=" * 94)
    print(f"{'n':>4} {'d':>4} {'w':>3} | {'rank':>4} {'f':>3} {'ss':>3} | "
          f"{'pred rank':>9} {'f':>3} {'ss':>3} | {'ss irreps (predicted)':<24} | irrep check")
    bad_scalar = bad_irrep = 0
    total = 0
    for n in (16, 32, 64):
        d = 2
        while d <= n:
            for w in range(1, 9):
                if d <= w:          # band not systematically absent: not band-vanishing
                    continue
                total += 1
                pf, pss, f_irr, ss_irr, vec = predict_coset(d, w)
                prank = d - pf
                rank, f, ss, fm = measure_coset(n, d, w)
                ok_scalar = (rank == prank and f == pf and ss == pss)
                # measured floppy isotypic multiplicities vs predicted positive part
                pred_f = [max(x, 0) for x in vec]
                ok_irrep = all(abs(fm[j] - pred_f[j]) < 1e-6 for j in range(d))
                if not ok_scalar:
                    bad_scalar += 1
                if not ok_irrep:
                    bad_irrep += 1
                if w in (1, 3, 4, 5, 8) and d in (2, 4, 8, 16) and n == 32:
                    tag = ",".join(str(j) for j in ss_irr) or "-"
                    print(f"{n:>4} {d:>4} {w:>3} | {rank:>4} {f:>3} {ss:>3} | "
                          f"{prank:>9} {pf:>3} {pss:>3} | {tag:<24} | "
                          f"{'OK' if ok_irrep else 'FAIL'}")
            d *= 2
    print(f"\n  cells checked: {total}")
    print(f"  scalar-law failures : {bad_scalar}")
    print(f"  per-irrep failures  : {bad_irrep}")
    return total, bad_scalar, bad_irrep


def section1_structure():
    print()
    print("=" * 94)
    print("§1b  the structure the rule exposes")
    print("=" * 94)
    print("  claim A: the unique floppy mode of an over-braced coset is the TOTALLY SYMMETRIC one")
    print("  claim B: the self-stresses occupy exactly the contiguous irrep block [d-w, w]")
    print("  claim C: irrep d/2 (the ANTISYMMETRIC one, R-Y's screw axis) always carries a")
    print("           self-stress whenever d <= 2w")
    a = b = c = 0
    n_over = 0
    for d in (2, 4, 8, 16, 32, 64):
        for w in range(1, 33):
            if d <= w:
                continue
            f, ss, f_irr, ss_irr, vec = predict_coset(d, w)
            if d <= 2 * w:                       # over-braced
                n_over += 1
                a += (f_irr == [0])
                b += (ss_irr == list(range(d - w, w + 1)))
                c += (d // 2 in ss_irr)
    print(f"\n  over-braced cosets tested: {n_over}")
    print(f"  A holds: {a}/{n_over}   B holds: {b}/{n_over}   C holds: {c}/{n_over}")


# ---------------------------------------------------------------------------------------------
# §3  the mod-p Maxwell count and the window
# ---------------------------------------------------------------------------------------------

def section3():
    print()
    print("=" * 94)
    print("§3  Maxwell over F_p: the band costs w, not 2w -- and the window where they disagree")
    print("=" * 94)
    print("  over R : positions are real, p_r = 0 is TWO real equations  -> C = 2w")
    print("  over Fp: positions are in F_p, p_r = 0 is ONE F_p equation  -> C = w")
    print("  rotation is floppy in both, so rank <= s-1 and")
    print("      ss_R  = max(2w - s + 1, 0)      ss_Fp = max(w - s + 1, 0)")
    print("  hence  ss_R > 0 and ss_Fp = 0   <=>   w+1 <= s <= 2w       [the WINDOW]")
    print()
    wits = [
        ("R50", 256, 4, 6, "{17,58,115,164,172,245} in mu_256 < F_257^x, roots of X^6+X+111"),
        ("R51", 1 << 18, 4, 6,
         "{1,110329,185967,263059,341957,671553} in mu_2^18 < F_786433^x, X^6+10777X+775655"),
    ]
    print(f"  {'src':<5} {'n':>8} {'w':>3} {'s':>3} {'d0':>3} | {'window':<10} "
          f"{'in?':<4} {'ss_R':>5} {'ss_Fp':>6} | witness")
    for src, n, w, s, desc in wits:
        d0 = d0_of(w, n)
        lo, hi = w + 1, 2 * w
        inw = lo <= s <= hi
        ssR = max(2 * w - s + 1, 0)
        ssF = max(w - s + 1, 0)
        print(f"  {src:<5} {n:>8} {w:>3} {s:>3} {d0:>3} | [{lo},{hi}]{'':<5} "
              f"{'YES' if inw else 'no':<4} {ssR:>5} {ssF:>6} | {desc}")
    print()
    print("  and the OPEN RESIDUE of R-C' is  w+3 <= s <= d0-1.  Since d0 <= 2w always,")
    print("  d0-1 <= 2w-1, so the whole residue sits inside the window:")
    print(f"  {'w':>3} {'d0':>4} {'residue':<12} {'window':<12} contained?")
    allin = True
    for w in range(1, 33):
        n = 1 << 20
        d0 = d0_of(w, n)
        res = (w + 3, d0 - 1)
        win = (w + 1, 2 * w)
        ok = res[0] > res[1] or (res[0] >= win[0] and res[1] <= win[1])
        allin &= ok
        if w <= 12:
            r = f"[{res[0]},{res[1]}]" if res[0] <= res[1] else "empty"
            print(f"  {w:>3} {d0:>4} {r:<12} [{win[0]},{win[1]}]{'':<4} {'yes' if ok else 'NO'}")
    print(f"\n  contained for all w = 1..32: {allin}")
    return allin


# ---------------------------------------------------------------------------------------------
# §4  the floppy mode explains R51's surviving heuristic -- and corrects its exponent
# ---------------------------------------------------------------------------------------------

def count_trinomial_solutions(p, n, s):
    """Exhaustive count of s-subsets of mu_n < F_p^x that are root sets of X^s + a X + b, i.e.
    the trinomial (s = w+2) case.  Returns (#sets, #rotation orbits)."""
    g = primitive_root(p)
    mu = sorted(pow(g, (p - 1) // n, p) ** k % p for k in range(n)) if False else None
    z = pow(g, (p - 1) // n, p)
    mu = [pow(z, k, p) for k in range(n)]
    muset = set(mu)
    found = []
    for a in range(p):
        for b in range(p):
            # roots of X^s + aX + b that lie in mu_n
            roots = [x for x in mu if (pow(x, s, p) + a * x + b) % p == 0]
            if len(roots) == s:
                found.append(tuple(sorted(roots)))
    orbits = set()
    for S in found:
        best = min(tuple(sorted((x * pow(z, k, p)) % p for x in S)) for k in range(n))
        orbits.add(best)
    return len(found), len(orbits)


def primitive_root(p):
    fac = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def section4():
    print()
    print("=" * 94)
    print("§4  why R51's orbit form works, and where its exponent is wrong")
    print("=" * 94)
    print("  Naive first moment over s-subsets of mu_n with p_1..p_w = 0 in F_p:")
    print("      E[#sets]   ~ n^s / (s! p^w)")
    print("  The floppy rotation mode says solutions come in rotation ORBITS of size n, so")
    print("      E[#orbits] ~ n^(s-1) / (s! p^w).")
    print("  R51's surviving heuristic was n^(s-1)/(s! p^(s-2)).  The exponents agree exactly")
    print("  when s = w+2 -- the trinomial case, which is where every one of R51's cells lived.")
    print("  At s = w+3 they differ by a factor of p.  That is the discriminating test.")
    print()
    for (p, n, s, w) in [(257, 256, 6, 4), (12289, 4096, 6, 4), (12289, 2048, 6, 4)]:
        a = n ** (s - 1) / (math.factorial(s) * p ** w)
        b = n ** (s - 1) / (math.factorial(s) * p ** (s - 2))
        print(f"  p={p:<6} n={n:<5} s={s} w={w}:  new n^(s-1)/(s!p^w) = {a:12.4g}   "
              f"R51 n^(s-1)/(s!p^(s-2)) = {b:12.4g}   ratio = {a/b:.4g}")
    print()
    print("  s = w+3 predictions (the two forms differ by p):")
    for (p, n, w) in [(257, 256, 3), (97, 32, 3), (193, 64, 3)]:
        s = w + 3
        a = n ** (s - 1) / (math.factorial(s) * p ** w)
        b = n ** (s - 1) / (math.factorial(s) * p ** (s - 2))
        print(f"  p={p:<5} n={n:<5} s={s} w={w}:  new = {a:12.4g}   R51 = {b:12.4g}   "
              f"ratio = {a/b:12.4g}")


def section4_measure(cells):
    """Exhaustive measurement at s = w+2 (trinomial, feasible) to calibrate the constant."""
    print()
    print("  calibration at s = w+2 (exhaustive over all trinomials X^s + aX + b):")
    print(f"  {'p':>6} {'n':>6} {'s':>3} {'w':>3} | {'#sets':>7} {'#orbits':>8} | "
          f"{'pred orbits':>12} {'ratio':>8}")
    for (p, n) in cells:
        w = 4
        s = w + 2
        nsets, norb = count_trinomial_solutions(p, n, s)
        pred = n ** (s - 1) / (math.factorial(s) * p ** w)
        print(f"  {p:>6} {n:>6} {s:>3} {w:>3} | {nsets:>7} {norb:>8} | {pred:>12.4g} "
              f"{(norb/pred if pred else 0):>8.3f}")


if __name__ == "__main__":
    total, bs, bi = section1_and_2()
    section1_structure()
    section3()
    section4()
    if "--measure" in sys.argv:
        section4_measure([(257, 256), (193, 64), (97, 32)])
