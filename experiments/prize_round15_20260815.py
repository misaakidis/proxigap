#!/usr/bin/env python3
"""PRIZE ROUND 15 -- the support obstruction to every weight-enumerator route.

Exact, exhaustive engine over the shortening lattice of a 2-dimensional extension
W = C + <f1,f2> of RS[F,L,k], L = mu_n.

For every subset T of the n coordinates we compute

    W(T) := { c in W : supp(c) subseteq T },      dim W(T) in {0,1,2}

(the bound dim <= 2 is forced by d(C) = n-k+1 > t).  Everything the round needs is a
functional of the map T |-> dim W(T):

  * B          -- the MCA count: # directions [alpha:beta] of W/C witnessed by some
                  T, |T| <= t, with dim W(T) = 1   (dim 2 = joint explanation = excluded)
  * Btil       -- the *un-excluded* count of the handoff's (star): # directions whose
                  coset contains a word of weight <= t  (dim W(T) >= 1 suffices)
  * a_i        -- #{ |T| = t : dim W(T) = i }
  * A_w(W)     -- the weight enumerator of W below the radius, by Moebius inversion of
                  n_T = q^{dim W(T)} - 1 over the subset lattice.

Checks performed (see notes/PRIZE_PROOF_ROUND15_20260815.md):

  C1  the shortening identity   a_1 (q-1) + a_2 (q^2-1) = sum_w A_w(W) C(n-w, t-w)
  C2  the counterexample        (f1,f2) = (e_1,e_2):  Btil = q+1 and N = q^2-1 while
                                B = 2 (registered prediction B = 0 was FALSE: the two
                                coordinate directions are bad)
  C3  the common-support family (f1,f2) supported on one t-set: Btil = q+1, N > q^2-1
                                concentrated at w = t, while B stays at the floor
  C4  a weight-enumerator collision with different B  (B does not factor through A_w)

Stdlib + numpy only.  Run:  python3 experiments/prize_round15_20260815.py
"""

import itertools
import sys
from math import comb

import numpy as np

# ----------------------------------------------------------------- GF(p) linear algebra


def rref(mat, p):
    """Row-reduce a matrix over GF(p) in place.  Returns (rref, pivot columns)."""
    A = [row[:] for row in mat]
    rows, cols = len(A), (len(A[0]) if A else 0)
    piv = []
    r = 0
    for c in range(cols):
        sel = None
        for i in range(r, rows):
            if A[i][c] % p:
                sel = i
                break
        if sel is None:
            continue
        A[r], A[sel] = A[sel], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(v * inv) % p for v in A[r]]
        for i in range(rows):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(cols)]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return A, piv


def left_nullspace(mat, p):
    """Basis of { u : u @ mat = 0 } over GF(p)."""
    rows = len(mat)
    cols = len(mat[0]) if rows and mat[0] else 0
    if cols == 0:
        return [[1 if i == j else 0 for j in range(rows)] for i in range(rows)]
    # nullspace of mat^T
    T = [[mat[i][j] for i in range(rows)] for j in range(cols)]
    R, piv = rref(T, p)
    free = [j for j in range(rows) if j not in piv]
    basis = []
    for f in free:
        v = [0] * rows
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % p
        basis.append(v)
    return basis


# ----------------------------------------------------------------- the cell


class Cell:
    """RS[F_q, mu_n, k] with surplus s, radius t = n - k - s."""

    def __init__(self, q, n, k, s):
        assert (q - 1) % n == 0, "mu_n must live in F_q^*"
        self.q, self.n, self.k, self.s = q, n, k, s
        self.t = n - k - s
        self.L = n - k
        # a generator of mu_n
        g = None
        for a in range(2, q):
            w = pow(a, (q - 1) // n, q)
            if all(pow(w, d, q) != 1 for d in range(1, n)):
                g = w
                break
        assert g is not None
        self.dom = [pow(g, i, q) for i in range(n)]
        self.G = [[pow(x, j, q) for x in self.dom] for j in range(k)]  # k x n

    def extension(self, f1, f2):
        """Generator matrix of W = C + <f1,f2> as a (k+2) x n list of lists."""
        return [row[:] for row in self.G] + [list(f1), list(f2)]

    def shortening_profile(self, M, max_size=None):
        """dim W(T) and the witnessed direction, for every T with |T| <= max_size.

        Returns dict: frozenset-index (int bitmask) -> (dim, direction or None).
        Direction is the projective point [alpha:beta] of W/C, normalised.
        """
        q, n = self.q, self.n
        if max_size is None:
            max_size = self.t
        out = {}
        cols = list(range(n))
        for size in range(0, max_size + 1):
            for T in itertools.combinations(cols, size):
                mask = 0
                for i in T:
                    mask |= 1 << i
                comp = [c for c in cols if not (mask >> c) & 1]
                sub = [[row[c] for c in comp] for row in M]
                ns = left_nullspace(sub, q)
                d = len(ns)
                direction = None
                if d == 1:
                    u = ns[0]
                    al, be = u[-2] % q, u[-1] % q
                    assert (al, be) != (0, 0), "word of C with weight <= t: impossible"
                    direction = normalise_dir(al, be, q)
                out[mask] = (d, direction)
        return out

    def counts(self, prof):
        """(B, Btil, a0, a1, a2, A_w) from a shortening profile over |T| <= t."""
        q, n, t = self.q, self.n, self.t
        bad, seen_all = set(), False
        a = [0, 0, 0]
        for mask, (d, direction) in prof.items():
            size = bin(mask).count("1")
            if size == t:
                a[d] += 1
            if d == 1:
                bad.add(direction)
            elif d == 2:
                seen_all = True
        Btil = q + 1 if seen_all else len(bad)
        # weight enumerator below the radius: Moebius inversion of n_T over subsets
        nT = {m: (q ** d - 1) for m, (d, _) in prof.items()}
        exact = {}
        for mask in sorted(nT, key=lambda m: bin(m).count("1")):
            v = nT[mask]
            sub = mask
            while sub:
                sub = (sub - 1) & mask
                if sub in exact:
                    v -= exact[sub]
            exact[mask] = v
        A = [0] * (t + 1)
        for mask, v in exact.items():
            A[bin(mask).count("1")] += v
        return len(bad), Btil, a[0], a[1], a[2], A


def normalise_dir(al, be, q):
    if be % q:
        return (pow(be, q - 2, q) * al % q, 1)
    return (1, 0)


# ----------------------------------------------------------------- checks


def check_identity(cell, prof, A, a1, a2):
    """C1: a_1(q-1) + a_2(q^2-1) = sum_w A_w C(n-w, t-w)."""
    q, n, t = cell.q, cell.n, cell.t
    lhs = a1 * (q - 1) + a2 * (q * q - 1)
    rhs = sum(A[w] * comb(n - w, t - w) for w in range(1, t + 1))
    return lhs, rhs


def brute_weight_enumerator(cell, M):
    """A_w(W) for w <= t by exhaustive enumeration of W (small cells only)."""
    q, n, t = cell.q, cell.n, cell.t
    dim = len(M)
    A = [0] * (t + 1)
    Marr = np.array(M, dtype=np.int64)
    for coeffs in itertools.product(range(q), repeat=dim):
        if not any(coeffs):
            continue
        w = int(np.count_nonzero((np.array(coeffs) @ Marr) % q))
        if w <= t:
            A[w] += 1
    return A


def syndrome_series(cell, f):
    """sigma in F_q[X]/X^L: the reversed top-L coefficients of f interpolated on mu_n.

    f(x) = sum_j c_j x^j on mu_n;  c_j = n^{-1} sum_x f(x) x^{-j};  sigma_j = c_{n-1-j}.
    """
    q, n, L = cell.q, cell.n, cell.L
    ninv = pow(n % q, q - 2, q)
    c = []
    for j in range(n):
        acc = 0
        for x, fx in zip(cell.dom, f):
            acc = (acc + fx * pow(x, (-j) % (q - 1), q)) % q
        c.append(acc * ninv % q)
    return [c[n - 1 - j] for j in range(L)]


def locator(cell, U):
    """Lambda_U(X) = prod_{x in U} (1 - x X), as a coefficient list of length t+1."""
    q = cell.q
    poly = [1]
    for i in U:
        x = cell.dom[i]
        new = poly + [0]
        for d in range(len(poly)):
            new[d + 1] = (new[d + 1] - x * poly[d]) % q
        poly = new
    return poly


def key_equation_tail(cell, sigma, lam):
    """Coefficients of X^t .. X^{L-1} in sigma * lam  (mod X^L)."""
    q, t, L = cell.q, cell.t, cell.L
    out = []
    for i in range(t, L):
        acc = 0
        for r in range(min(i, len(lam) - 1) + 1):
            if i - r < len(sigma):
                acc = (acc + lam[r] * sigma[i - r]) % q
        out.append(acc)
    return out


def check_locator_form(cell, f1, f2):
    """C5: dim W(T) = 2 - rank[ a ; b ] for every T of size t, with
       a = tail(sigma_1 * Lambda_T), b = tail(sigma_2 * Lambda_T);
       and the locator form reproduces B."""
    q, n, t = cell.q, cell.n, cell.t
    M = cell.extension(f1, f2)
    prof = cell.shortening_profile(M)
    s1, s2 = syndrome_series(cell, f1), syndrome_series(cell, f2)
    bad, mismatches = set(), 0
    for T in itertools.combinations(range(n), t):
        lam = locator(cell, T)
        a = key_equation_tail(cell, s1, lam)
        b = key_equation_tail(cell, s2, lam)
        rank = len(rref([a, b], q)[1])
        mask = 0
        for i in T:
            mask |= 1 << i
        if prof[mask][0] != 2 - rank:
            mismatches += 1
        if rank == 1:
            u = left_nullspace([a, b], q)
            bad.add(normalise_dir(u[0][0], u[0][1], q))
    return mismatches, len(bad)


def report(tag, cell, M, verbose=True, show_A=False):
    prof = cell.shortening_profile(M)
    B, Btil, a0, a1, a2, A = cell.counts(prof)
    N = sum(A[1:])
    if verbose:
        print(
            f"  {tag:<34s} B={B:<5d} Btil={Btil:<5d} N=sum A_w={N:<8d} "
            f"a1={a1:<7d} a2={a2:<7d}"
        )
        if show_A:
            print(f"  {'':34s} A_w(w<=t) = {A}   (q^2-1 = {cell.q**2 - 1})")
    return B, Btil, N, a1, a2, A


def main():
    print("PRIZE ROUND 15 -- the support obstruction (exact, exhaustive)")
    print()

    cells = [
        Cell(q=17, n=8, k=2, s=2),
        Cell(q=97, n=16, k=8, s=2),
    ]

    for cell in cells:
        q, n, k, s, t = cell.q, cell.n, cell.k, cell.s, cell.t
        mu = comb(n, t) * q ** (-s) if s else 0
        print(f"CELL q={q} n={n} k={k} s={s} t={t}  L={cell.L}  "
              f"entropy floor q*mu = {comb(n,t)*q**(1-s):.3f}  (q+1 = {q+1})")

        # --- C2: the counterexample (e_1, e_2)
        e1 = [1] + [0] * (n - 1)
        e2 = [0, 1] + [0] * (n - 2)
        M = cell.extension(e1, e2)
        B, Btil, N, a1, a2, A = report("C2  (f1,f2) = (e_1,e_2)", cell, M,
                                       show_A=True)
        # REGISTERED PREDICTION was B = 0; it is FALSE.  The two coordinate
        # directions [1:0], [0:1] are bad (e_1 is (S,delta)-close on any S missing
        # coordinate 1, while e_2 is not) -- every mixed direction is jointly
        # explained and excluded.  Corrected prediction: B = 2 exactly.
        assert B == 2, f"expected B = 2 (the two coordinate directions), got {B}"
        assert Btil == q + 1, "counterexample must have every class low-weight"
        assert N == q * q - 1, f"expected q^2-1 = {q*q-1} words, got {N}"
        assert a2 == comb(n - 2, t - 2) and a1 == 2 * comb(n - 2, t - 1)

        # --- C3: both members supported on one common t-set
        rng = np.random.default_rng(20260815)
        for trial in range(3):
            f1 = [0] * n
            f2 = [0] * n
            supp = list(range(t))
            for i in supp:
                f1[i] = int(rng.integers(1, q))
                f2[i] = int(rng.integers(1, q))
            M = cell.extension(f1, f2)
            B, Btil, N, a1, a2, A = report(
                f"C3  common t-set support #{trial}", cell, M, show_A=(trial == 0))
            # every direction is (S,delta)-close (Btil = q+1), but the mixed
            # directions are all jointly explained by T_0 and excluded; what
            # survives is the coordinate ratios -f1(x)/f2(x) (Thm I/II) plus the
            # entropy floor.  NB 3t > n-k here, so the Thm I/II ceiling t+1 does
            # not apply and is indeed exceeded.
            assert Btil == q + 1

        # --- C1: the shortening identity, on random pairs
        ok = True
        for trial in range(4):
            f1 = [int(v) for v in rng.integers(0, q, n)]
            f2 = [int(v) for v in rng.integers(0, q, n)]
            M = cell.extension(f1, f2)
            prof = cell.shortening_profile(M)
            B, Btil, a0, a1, a2, A = cell.counts(prof)
            lhs, rhs = check_identity(cell, prof, A, a1, a2)
            same = lhs == rhs
            ok &= same
            print(f"  C1  random pair #{trial}: B={B:<4d} Btil={Btil:<4d} "
                  f"identity {lhs} == {rhs} : {'OK' if same else 'MISMATCH'}")
            if cell.q ** (cell.k + 2) <= 200000:
                Ab = brute_weight_enumerator(cell, M)
                assert Ab == A, f"Moebius A_w {A} != brute {Ab}"
                print(f"      weight enumerator cross-checked by brute force: {A}")
        assert ok

        # --- C5: the locator / key-equation form (section 5.3 of the note)
        for trial in range(3):
            f1 = [int(v) for v in rng.integers(0, q, n)]
            f2 = [int(v) for v in rng.integers(0, q, n)]
            M = cell.extension(f1, f2)
            B, Btil, N, a1, a2, A = report(f"C5  locator form #{trial}", cell, M)
            mism, Bloc = check_locator_form(cell, f1, f2)
            print(f"      dim W(T) = 2 - rank[H_s1.Lam ; H_s2.Lam] over all C({n},{t})"
                  f" = {comb(n, t)} sets: {mism} mismatches;  B(locator) = {Bloc}")
            assert mism == 0, "locator form must reproduce the shortening lattice"
            assert Bloc == B, f"locator B {Bloc} != lattice B {B}"
        print()

    # --- C4: weight-enumerator collision with different B
    print("C4  search for W, W' with identical A_w (w <= t) but different B")
    cell = Cell(q=17, n=8, k=2, s=2)
    q, n, t = cell.q, cell.n, cell.t
    rng = np.random.default_rng(4242)
    table = {}
    collision = None
    trials = 4000
    for it in range(trials):
        f1 = [int(v) for v in rng.integers(0, q, n)]
        f2 = [int(v) for v in rng.integers(0, q, n)]
        M = cell.extension(f1, f2)
        prof = cell.shortening_profile(M)
        B, Btil, a0, a1, a2, A = cell.counts(prof)
        key = tuple(A)
        rec = table.setdefault(key, {})
        rec.setdefault(B, (f1, f2))
        if len(rec) > 1 and collision is None:
            Bs = sorted(rec)
            collision = (rec[Bs[0]], rec[Bs[-1]], Bs[0], Bs[-1], A)
    spread = max(
        (max(r) - min(r), k, sorted(r)) for k, r in table.items()
    )
    print(f"  widest B-spread at a fixed weight enumerator: {spread[2]} "
          f"(A_w = {list(spread[1])})")
    # the planted pair: (e_1,e_2) and any pair with the same enumerator
    e1 = [1] + [0] * (n - 1)
    e2 = [0, 1] + [0] * (n - 2)
    Mce = cell.extension(e1, e2)
    _, _, _, _, _, Ace = report("C4  reference (e_1,e_2)", cell, Mce)
    print(f"  distinct weight enumerators seen in {trials} random pairs: {len(table)}")
    if collision:
        w0, w1, B0, B1, A = collision
        print(f"  COLLISION: A_w = {A}  with B = {B0} and B = {B1}")
        print(f"    W  = {w0}")
        print(f"    W' = {w1}")
        print("  => B does not factor through the weight enumerator of W.")
    else:
        print("  no collision found in this budget (reported honestly).")

    print()
    print("prize-scale arithmetic (b = 255, rate 1/16):")
    qq = 2 ** 255
    print(f"  max_W sum_w A_w(W) = q^2 - 1 = 2^510 - 1")
    print(f"  allowance for B <= 2^127 via N/(q-1): N <= (q-1)2^127 ~ 2^382")
    print(f"  overshoot factor: 2^(510-382) = 2^128")
    print()
    print("done.")


if __name__ == "__main__":
    sys.exit(main())
