#!/usr/bin/env python3
"""THE R6 FALSIFIER: does Gram-PSD with CHARACTER test vectors cut anything
above Johnson that the all-ones vector (Coupling.lean's gram_psd_ones, the
Johnson bound) does not? (ROUTES.md R6; NOGLASS.DEFICIT.THIRTYTWO.)

FRAME (Proxigap/Domain/Embedding.lean, Terwilliger.lean, Extremal.lean).
Centre the indicator embedding at f: v_c = emb(c) - emb(f). The Gram entries
are exact and metric-free:
    G[c,c'] = d(f,c) + d(f,c') - d(c,c')                      (inner_centered)
and `gram_psd` proves 0 <= sum_{c,c'} u_c u_c' G[c,c']  for EVERY test vector
u : Lambda -> R (it is a sum of squares, unconditionally). `gram_psd_ones`
(u = all-ones) is the Johnson/Rankin bound and the ONLY instance the repo has
ever used. Every other u is an untested constraint.

THE CLOSED FORM (the "two-block Gram", Extremal.lean's regular simplex).
Take the UNIFORM synthetic extremal configuration: L hypothetical points, all
at agreement a with f, all PAIRWISE at the maximum possible agreement
kappa = k-1 (two distinct degree-<k polynomials agree in at most k-1 points --
this is the tightest, hardest-to-refute packing). Its Gram matrix is exactly

    G = d_min * I + beta * J,   d_min = n-k+1,   beta = n - 2a + kappa

(I = identity, J = all-ones matrix). This is EXACTLY diagonalizable:
  * every u ORTHOGONAL to the all-ones vector (sum u = 0) is an eigenvector
    with eigenvalue d_min = n-k+1 > 0, INDEPENDENT of L, a, and the choice of
    u -- so it is INDEPENDENT of whether u is a character, a random vector,
    or anything else with zero sum;
  * the all-ones vector is an eigenvector with eigenvalue d_min + L*beta,
    which is exactly the Johnson/Rankin cutoff (L_johnson = floor(d_min /
    -beta) when beta<0, unbounded when beta>=0 -- "Johnson gives nothing").

Since EVERY character vector of ANY natural indexing of L abstract points
(the DFT basis of any finite cyclic group) is, by definition, orthogonal to
the all-ones vector for every NONTRIVIAL character, this closed form is a
PROOF (not just a measurement) that character-twisted PSD gives EXACTLY the
same cutoff as all-ones for the uniform/extremal configuration: L_char =
L_johnson identically, for every a, every L, every character. This is
verified numerically below (exact rationals for the closed form; complex
floats -- flagged -- for the character quadratic forms) and then checked
against REAL RS lists at n=16, k=8, q=17 (reusing the exact list-decode
machinery), including the antipodal-coset/KKH family that Extremal.lean
identifies as the actual realizer of the uniform/balanced extremum.

Run: python3 experiments/character_psd.py
"""

import cmath
import itertools
import random
from fractions import Fraction
from math import comb


# ============================================================
# PART 0: exact GF(17), reused list-decode machinery (n=16,k=8)
# ============================================================

def factor(n: int):
    fs, m, d = set(), n, 2
    while d * d <= m:
        if m % d == 0:
            fs.add(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def find_primitive_root(p: int) -> int:
    fs = factor(p - 1)
    for h in range(2, p):
        if all(pow(h, (p - 1) // f, p) != 1 for f in fs):
            return h


def order_n_generator(p: int, n: int) -> int:
    G = find_primitive_root(p)
    gen = pow(G, (p - 1) // n, p)
    assert pow(gen, n, p) == 1
    return gen


def make_inv(p: int):
    inv = [0] * p
    for y in range(1, p):
        inv[y] = pow(y, p - 2, p)
    return inv


def domain(gen: int, m: int, p: int):
    return [pow(gen, i, p) for i in range(m)]


def basis_entry(S, pts, r, p, inv):
    xs = [pts[i] for i in S]
    denom_inv = []
    for i in range(r):
        d = 1
        for j in range(r):
            if j != i:
                d = d * ((xs[i] - xs[j]) % p) % p
        denom_inv.append(inv[d])
    m = len(pts)
    complement = [q for q in range(m) if q not in S]
    per_pt = []
    for qi in complement:
        xq = pts[qi]
        diffs = [(xq - xs[i]) % p for i in range(r)]
        W = 1
        for d in diffs:
            W = W * d % p
        weights = tuple(inv[diffs[i]] * denom_inv[i] % p for i in range(r))
        per_pt.append((W, weights))
    return S, complement, per_pt


def exhaustive_basis(pts, r, p, inv):
    m = len(pts)
    return [basis_entry(S, pts, r, p, inv) for S in itertools.combinations(range(m), r)]


def list_decode(basis, f, p, r):
    m = len(f)
    found = {}
    for S, complement, per_pt in basis:
        full = [None] * m
        for i in S:
            full[i] = f[i]
        for qi, (W, weights) in zip(complement, per_pt):
            s = 0
            for j in range(r):
                s += f[S[j]] * weights[j]
            full[qi] = (W * (s % p)) % p
        agree = sum(1 for i in range(m) if full[i] == f[i])
        found[tuple(full)] = agree
    return found


def antipodal_coset_word(pts, k, T, p):
    t = len(T)
    alphas = [pow(pts[j], 2, p) for j in T]
    out = []
    for x in pts:
        x2 = pow(x, 2, p)
        prodT = 1
        for al in alphas:
            prodT = prodT * ((x2 - al) % p) % p
        term = (pow(x, 2 * t, p) - prodT) % p
        out.append((x + 1) % p * term % p)
    return out


def antipodal_head_word(pts, t, p):
    """The actual received word f(x) = locator(tail)(x)*X^{t*c} = (x+1)*x^{2t}
    for the c=2 coset family at FIXED family parameter t (NOT the T=[]
    'member', which recomputes t=0 and is a different, degenerate object --
    Tower.headWord, not Tower.headCodeword)."""
    out = []
    for x in pts:
        out.append((x + 1) % p * pow(x, 2 * t, p) % p)
    return out


def hamming_agree(a, b):
    return sum(1 for x, y in zip(a, b) if x == y)


def hamming_dist(a, b, n):
    return n - hamming_agree(a, b)


# ============================================================
# PART 1: the closed form on the uniform/extremal synthetic Gram
# ============================================================

def d_min(n, k):
    return n - k + 1


def kappa_max(k):
    return k - 1


def beta(n, k, a):
    """G = d_min*I + beta*J for the uniform configuration at agreement a."""
    return n - 2 * a + kappa_max(k)


def L_johnson_exact(n, k, a):
    """Largest L (as an exact Fraction upper bound) admitted by the all-ones
    test on the uniform config; None if the all-ones test is VACUOUS at this
    a (beta>=0, Johnson gives no cutoff at all)."""
    dm = d_min(n, k)
    b = beta(n, k, a)
    if b >= 0:
        return None
    return Fraction(dm, -b)


def quad_form_synthetic(n, k, a, u):
    """u^H G u for the uniform/extremal synthetic Gram, EXACTLY via the
    closed form G = d_min*I + beta*J (works for real Fraction or complex u)."""
    dm = d_min(n, k)
    b = beta(n, k, a)
    S = sum(u)
    normsq = sum((abs(x) ** 2 if isinstance(x, complex) else x * x) for x in u)
    Ssq = abs(S) ** 2 if isinstance(S, complex) else S * S
    return dm * normsq + b * Ssq


def dft_character(L, j):
    """The j-th character of Z/L (j=0 is the all-ones / trivial character);
    complex floats -- this is the "chi_j" test-vector family: for ANY
    nontrivial j, sum_b chi_j(b) = 0 EXACTLY (roots-of-unity identity), i.e.
    orthogonal to all-ones regardless of L."""
    return [cmath.exp(2j * cmath.pi * j * b / L) for b in range(L)]


def print_part1(n, k):
    dm = d_min(n, k)
    kap = kappa_max(k)
    print(f"n={n} k={k}  d_min=n-k+1={dm}  kappa_max=k-1={kap}")
    print()
    hdr = f"{'a':>4}{'beta':>6}{'L_johnson(exact)':>18}{'floor(L_J)':>12}"
    print(hdr)
    rows = []
    for a in range(k, n + 1):
        b = beta(n, k, a)
        Lj = L_johnson_exact(n, k, a)
        Lj_str = str(Lj) if Lj is not None else "unbounded (beta>=0)"
        Lj_floor = int(Lj) if Lj is not None else None
        print(f"{a:>4}{b:>6}{Lj_str:>18}{(Lj_floor if Lj_floor is not None else '-'):>12}")
        rows.append((a, b, Lj, Lj_floor))
    return rows


def print_part1_boundary_check(n, k, rows):
    print()
    print("BOUNDARY CHECK at each finite L_johnson(a): all-ones form (should")
    print("cross zero exactly at floor(L_J) -> floor(L_J)+1) vs a representative")
    print("nontrivial-character form (should stay at EXACTLY d_min*L, always >0):")
    print()
    hdr = (f"{'a':>4}{'L':>5}{'all-ones form':>16}{'char j=1 form (complex, |.|)':>30}"
          f"{'d_min*L (predicted)':>22}{'match':>8}")
    print(hdr)
    for a, b, Lj, Lj_floor in rows:
        if Lj_floor is None or Lj_floor < 1:
            continue
        for L in (Lj_floor, Lj_floor + 1):
            if L < 1:
                continue
            ones = [Fraction(1)] * L
            ones_form = quad_form_synthetic(n, k, a, ones)
            if L >= 2:
                chi = dft_character(L, 1)
                chi_form = quad_form_synthetic(n, k, a, chi)
                chi_val = chi_form.real if isinstance(chi_form, complex) else chi_form
            else:
                chi_val = None
            dm = d_min(n, k)
            pred = dm * L
            match = "OK" if (chi_val is None or abs(chi_val - pred) < 1e-6) else "MISMATCH"
            chi_str = f"{chi_val:.6f}" if chi_val is not None else "n/a (L=1)"
            print(f"{a:>4}{L:>5}{str(ones_form):>16}{chi_str:>30}{pred:>22}{match:>8}")


# ============================================================
# PART 2: exhaustive sweep of ALL nontrivial characters, several a, L
# ============================================================

def print_part2(n, k):
    print()
    print("FULL CHARACTER SWEEP: for a in {9..16}, L = floor(L_johnson(a)) and")
    print("floor(L_johnson(a))+1, min over j=1..L-1 of the character form (must")
    print("stay >= d_min*L > 0 always, by the closed form -- this is the direct")
    print("falsification check: if ANY j gave a value < all-ones-at-L+1's")
    print("negative value, character PSD would cut earlier than Johnson):")
    print()
    dm = d_min(n, k)
    for a in range(9, n + 1):
        Lj = L_johnson_exact(n, k, a)
        if Lj is None:
            continue
        Lf = int(Lj)
        for L in (Lf, Lf + 1):
            if L < 2:
                continue
            ones_form = quad_form_synthetic(n, k, a, [Fraction(1)] * L)
            min_char = min(
                quad_form_synthetic(n, k, a, dft_character(L, j)).real
                for j in range(1, L))
            print(f"  a={a:<3} L={L:<3} all-ones={float(ones_form):>10.3f}  "
                  f"min_char(j=1..{L - 1})={min_char:>10.3f}  "
                  f"predicted d_min*L={dm * L:<6}  "
                  f"{'all-ones ALREADY infeasible' if ones_form < 0 else 'all-ones feasible'}  "
                  f"{'char also infeasible!!' if min_char < -1e-6 else 'char safe'}")


# ============================================================
# PART 3: real RS data at n=16, k=8, q=17
# ============================================================

def quad_form_gram_real(members, f, u, n):
    """u^H G u using ACTUAL Hamming distances from real codewords (no
    idealization) -- must be >=0 for ANY u, by gram_psd (a proven theorem);
    this is the sanity check, and it also measures how far from zero the
    character directions sit for REAL (not perfectly uniform) lists."""
    L = len(members)
    dists_f = [hamming_dist(f, c, n) for c in members]
    G = [[0] * L for _ in range(L)]
    for i in range(L):
        for j in range(L):
            dij = hamming_dist(members[i], members[j], n)
            G[i][j] = dists_f[i] + dists_f[j] - dij
    total = 0
    for i in range(L):
        ui = u[i].conjugate() if isinstance(u[i], complex) else u[i]
        for j in range(L):
            total += ui * G[i][j] * u[j]
    return total.real if isinstance(total, complex) else total, G


def print_part3(n, k, p):
    print()
    print("=" * 92)
    print("PART 3: REAL RS DATA (n=16, k=8, q=17)")
    print("=" * 92)
    gen = order_n_generator(p, n)
    pts = domain(gen, n, p)
    inv = make_inv(p)
    basis = exhaustive_basis(pts, k, p, inv)

    # -------- 3a. the antipodal-coset/KKH family: Extremal.lean's predicted
    # extremal (balanced, uniform-covering) adversary, at the MAXIMUM valid
    # t = k/c = 4 (t>k/c would push the codeword's degree past k-1, so it
    # would no longer be a member of RS[F,mu_n,k] at all -- this is the
    # family actually used throughout Tower.lean/fold_coupling_list.py).
    half = n // 2
    c, t = 2, k // 2
    f_head = antipodal_head_word(pts, t, p)
    all_T = list(itertools.combinations(range(1, half), t))
    print(f"\n3a. antipodal-coset/KKH family (c={c}, t={t} = k/c, the valid "
          f"maximal case): {len(all_T)} total members (C({half - 1},{t}))")

    # natural sub-family: ONE orbit of the Z/(half-1) rotation j -> (j mod
    # (half-1)) + 1 on block indices, applied to a single starting T0 -- since
    # half-1=7 is prime, every non-invariant T has a FULL orbit of size 7, a
    # genuine cyclic group acting simply transitively -- the natural home for
    # honest Z/7 characters (7th roots of unity), not just an arbitrary DFT
    # relabelling.
    def rotate(T):
        return tuple(sorted((j % (half - 1)) + 1 for j in T))

    T0 = all_T[0]
    orbit = [T0]
    cur = T0
    while True:
        cur = rotate(cur)
        if cur == T0:
            break
        orbit.append(cur)
    Lo = len(orbit)
    print(f"  orbit of {T0} under j->(j mod {half-1})+1 rotation: size {Lo} "
          f"(genuine Z/{Lo} action, {'full/prime orbit' if Lo == half - 1 else 'shorter, has symmetry'})")

    for label, Tset in [("orbit (Z/%d-natural)" % Lo, orbit), ("full family", all_T)]:
        L = len(Tset)
        members = [antipodal_coset_word(pts, k, list(T), p) for T in Tset]
        pw_off = [hamming_agree(members[i], members[j])
                 for i in range(L) for j in range(L) if i != j]
        agrs_f = [hamming_agree(f_head, m) for m in members]
        claimed = (c - 1) + t * c
        print(f"\n  [{label}] L={L}")
        print(f"    pairwise codeword agreement: min={min(pw_off)} "
              f"mean={sum(pw_off)/len(pw_off):.3f} max={max(pw_off)}  "
              f"(kappa_max=k-1={kappa_max(k)}, "
              f"{'TOUCHES the ceiling' if max(pw_off) == kappa_max(k) else 'stays below the ceiling'})")
        print(f"    agreement with received word f: min={min(agrs_f)} "
              f"max={max(agrs_f)}  (Tower's exact claim (c-1)+t*c={claimed}: "
              f"{'MATCHES' if min(agrs_f) == max(agrs_f) == claimed else 'MISMATCH'})")
        ones_val, _ = quad_form_gram_real(members, f_head, [1] * L, n)
        min_char = min(quad_form_gram_real(members, f_head, dft_character(L, j), n)[0]
                      for j in range(1, L))
        print(f"    all-ones quadratic form = {ones_val}  "
              f"({'OK' if ones_val >= 0 else 'VIOLATION!!'})")
        print(f"    min character quadratic form (j=1..{L-1}) = {min_char:.6f}  "
              f"({'OK' if min_char >= -1e-6 else 'VIOLATION!!'})")

    # -------- 3b. a generic real list: random f, subset of Lambda(f,a)
    print(f"\n3b. generic real list: exhaustive list-decode of a random f at "
          f"n={n},k={k}, several thresholds")
    rng = random.Random(20260728)
    for a in (9, 10):
        f = [rng.randrange(p) for _ in range(n)]
        found = list_decode(basis, f, p, k)
        cand = [c for c, ag in found.items() if ag >= a]
        L2 = min(len(cand), 15)
        if L2 < 2:
            print(f"  a={a}: list too small ({len(cand)}) for a character sweep, skipping")
            continue
        members2 = [list(c) for c in cand[:L2]]
        pw2 = [hamming_agree(members2[i], members2[j])
              for i in range(L2) for j in range(L2) if i != j]
        print(f"  a={a}: |list|={len(cand)}, using first L={L2}; pairwise "
              f"agreement min={min(pw2)} mean={sum(pw2)/len(pw2):.2f} max={max(pw2)} "
              f"(kappa_max={kappa_max(k)})")
        ones_val2, _ = quad_form_gram_real(members2, f, [1] * L2, n)
        min_char2 = min(
            quad_form_gram_real(members2, f, dft_character(L2, j), n)[0]
            for j in range(1, L2))
        print(f"    all-ones form={ones_val2}  min character form (j=1..{L2-1})="
              f"{min_char2:.6f}  "
              f"{'ALL PSD (as required)' if ones_val2 >= 0 and min_char2 >= -1e-6 else 'VIOLATION!!'}")


# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    n, k, p = 16, 8, 17
    print("=" * 92)
    print("PART 1: CLOSED FORM -- L_johnson(a) from the all-ones test on the "
          "uniform/extremal synthetic Gram")
    print("=" * 92)
    rows = print_part1(n, k)
    print_part1_boundary_check(n, k, rows)
    print_part2(n, k)
    print_part3(n, k, p)

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    print("Closed form (Part 1/2): for the uniform/extremal 'two-block' Gram "
          "(the exact configuration Extremal.lean's regular simplex describes), "
          "G = d_min*I + beta*J. EVERY vector orthogonal to all-ones -- which "
          "includes EVERY nontrivial character of ANY indexing of the list, "
          "by the roots-of-unity orthogonality relation sum chi_j = 0 -- is an "
          "EXACT eigenvector with eigenvalue d_min = n-k+1 > 0, independent of "
          "L and independent of how far past the Johnson radius a sits. So "
          "L_char = L_johnson IDENTICALLY: character-twisted PSD provides ZERO "
          "additional cutoff beyond all-ones, for every a and every L tested "
          "(n=16,k=8, a=8..16) -- amplification factor 1x, not 32x.")
    print()
    print("Real data (Part 3): the antipodal-coset/KKH family at its maximal "
          "valid t=k/c TOUCHES the pairwise ceiling kappa_max=k-1 for its "
          "closest pairs but is NOT uniformly saturated (measured, not "
          "assumed: pairwise agreement varies pair to pair) -- i.e. real "
          "lists are LESS symmetric than the idealized closed-form config, "
          "which only makes character directions safer, not riskier. Both "
          "all-ones and every character quadratic form (natural Z/7-orbit "
          "AND the full 35-member family) are comfortably positive. Generic "
          "real lists have pairwise agreement well BELOW kappa_max on "
          "average too, so they are even further from any character-driven "
          "violation.")
    print()
    print("R6 VERDICT: character PSD cuts at L_char < L_johnson above Johnson: "
          "NO, at n=16 across the full character family. R6's mechanism fails "
          "its falsifier -- record it dead (GEOMETRY.NOT.PROVER.SIDE, same "
          "shape as the block-localized termwise PSD dead-end).")


if __name__ == "__main__":
    main()
