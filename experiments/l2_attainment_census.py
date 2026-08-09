#!/usr/bin/env python3
"""L2 ATTAINMENT CENSUS — is the class ceiling ATTAINED at broken radii?

The question (notes/ORCH_REALIGNMENT.md section 3, notes/ORCH_the_road_to_publication.md
section 2, obligation L2).  For RS[F_p, mu_n, k] with n a 2-power dividing p-1, put

    Lambda_max(j) = max over received words w of #{codewords c : agr(w,c) >= n-j}.

With q = n-k-j, D = d0(q) = the smallest power of two STRICTLY GREATER than q, B = n/D
and A = n-j, the class (coset/comb) family gives the two-branch ceiling

    impure branch  C(B-1, floor(A/D))      pure branch  C(B, floor(A/D)).

A radius is WHOLE when D | A (a member can be a union of whole D-blocks) and BROKEN
otherwise.  At broken radii the ceiling is only a ceiling.  This script measures the
truth, exactly and exhaustively.

THE METHOD, and why it is exhaustive over all p^n received words.
    Lambda(w,j) = #{c in C : d(w,c) <= j} = #{e : wt(e) <= j, He = Hw}
because C is linear, so w-e is a codeword iff He = Hw.  H is surjective onto F_p^{n-k},
so as w ranges over F_p^n the syndrome Hw ranges over everything and

    max_w Lambda(w,j) = max over s in F_p^{n-k} of N_j(s),  N_j(s) = #{e : wt(e)<=j, He=s}.

So the census is: enumerate EVERY error pattern of weight <= j, accumulate its syndrome,
report the largest multiplicity.  That is exact and covers all received words.

H is the Vandermonde parity check with rows x^1..x^{n-k} over mu_n: the code is
{(f(x))_x : deg f < k}, and sum_x f(x) x^r = 0 for r = 1..n-k by the character sum.

THE ONE REDUCTION USED, and it is exact, not a heuristic.  N_j(lambda*s) = N_j(s) for
every lambda in F_p^* (scale the error pattern; weight is preserved).  Every syndrome is
therefore scaling-equivalent to one with s_1 in {0,1}, so the max over ALL syndromes
equals the max over the slice s_1 in {0,1}.  That divides both the stored key space and
the accumulated volume by (p-1)/2 * 2 = p/... concretely by a factor p/2, and it is what
makes n-k = 8 reachable.  The slice is a bijective normalisation, not a sample.

VERIFICATION IS BUILT IN and runs first (--verify): at cells small enough to enumerate
all p^k codewords, Lambda(w,j) is computed DIRECTLY by brute force for random words w and
checked against N_j(Hw) from the census machinery; the census total is checked against
sum_{i<=j} C(n,i)(p-1)^i; and the s_1-normalised max is checked against the unnormalised
max.  Nothing is reported until these pass.

Usage:
    python3 experiments/l2_attainment_census.py --verify
    python3 experiments/l2_attainment_census.py --cells 1,3,4,5
    python3 experiments/l2_attainment_census.py --cell n,p,k,j
"""

import argparse
import itertools
import sys
import time
from math import comb

import numpy as np

# ----------------------------------------------------------------- class arithmetic


def d0(q):
    """The smallest power of two strictly greater than q (Rigidity15's d0)."""
    d = 1
    while d <= q:
        d *= 2
    return d


def class_row(n, k, j):
    """(q, D, B, A, floor(A/D), whole?, impure branch, pure branch)."""
    q = n - k - j
    D = d0(q)
    B = n // D
    A = n - j
    F = A // D
    whole = (A % D == 0)
    impure = comb(B - 1, F) if 0 <= F <= B - 1 else 0
    pure = comb(B, F) if 0 <= F <= B else 0
    return q, D, B, A, F, whole, impure, pure


def ball(n, p, j):
    """|{e : wt(e) <= j}| = sum_{i<=j} C(n,i)(p-1)^i."""
    return sum(comb(n, i) * (p - 1) ** i for i in range(j + 1))


# ----------------------------------------------------------------- the code


def prime_factors(m):
    fs, d = set(), 2
    while d * d <= m:
        while m % d == 0:
            fs.add(d)
            m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def domain(n, p):
    """mu_n inside F_p^*, listed as [g^0, g^1, ..., g^{n-1}] for g of exact order n."""
    assert (p - 1) % n == 0, f"n={n} does not divide p-1={p-1}"
    for g in range(2, p):
        if pow(g, n, p) != 1:
            continue
        if all(pow(g, n // r, p) != 1 for r in prime_factors(n)):
            return np.array([pow(g, t, p) for t in range(n)], dtype=np.int64), g
    raise RuntimeError("no element of order n")


def parity_check(n, p, k, X):
    """H[r-1, x] = X[x]^r for r = 1..n-k."""
    m = n - k
    return np.array([[pow(int(x), r, p) for x in X] for r in range(1, m + 1)],
                    dtype=np.int64)


def codeword_matrix(n, p, k, X):
    """All p^k codewords as rows (only for tiny cells: used by the brute-force check)."""
    powers = np.array([[pow(int(x), i, p) for x in X] for i in range(k)], dtype=np.int64)
    coeffs = np.array(list(itertools.product(range(p), repeat=k)), dtype=np.int64)
    return (coeffs @ powers) % p


# ----------------------------------------------------------------- the census


class Accumulator:
    """Counts key multiplicities.  Dense bincount when the key space is small, else a
    buffer that is concatenated and sorted at the end.  Both are exact."""

    DENSE_LIMIT = 60_000_000
    FLUSH = 20_000_000

    def __init__(self, keyspace):
        self.keyspace = int(keyspace)
        self.dense = self.keyspace <= self.DENSE_LIMIT
        self.counts = np.zeros(self.keyspace, dtype=np.int64) if self.dense else None
        self.parts = []
        self.pending = []
        self.pending_n = 0
        self.total = 0

    def add(self, keys):
        if keys.size == 0:
            return
        self.total += int(keys.size)
        self.pending.append(keys.astype(np.uint32 if self.keyspace < 2 ** 32 else np.int64,
                                        copy=False))
        self.pending_n += keys.size
        if self.pending_n >= self.FLUSH:
            self._flush()

    def _flush(self):
        if not self.pending:
            return
        buf = np.concatenate(self.pending)
        self.pending, self.pending_n = [], 0
        if self.dense:
            self.counts += np.bincount(buf.astype(np.int64), minlength=self.keyspace)
        else:
            self.parts.append(buf)

    def finish(self):
        """Return (max multiplicity, argmax key)."""
        self._flush()
        if self.dense:
            if self.counts.max() == 0:
                return 0, -1
            i = int(self.counts.argmax())
            return int(self.counts[i]), i
        if not self.parts:
            return 0, -1
        buf = np.concatenate(self.parts)
        self.parts = []
        buf.sort()
        return _max_run(buf)


def _max_run(sorted_buf, chunk=50_000_000):
    """Longest run of equal values in a sorted array, computed in chunks."""
    best, best_key = 0, -1
    carry_val, carry_len = None, 0
    N = sorted_buf.size
    for a in range(0, N, chunk):
        seg = sorted_buf[a:a + chunk]
        brk = np.flatnonzero(seg[1:] != seg[:-1])
        starts = np.concatenate(([0], brk + 1))
        ends = np.concatenate((brk + 1, [seg.size]))
        lens = ends - starts
        vals = seg[starts]
        if carry_val is not None and vals[0] == carry_val:
            lens = lens.copy()
            lens[0] += carry_len
        elif carry_val is not None and carry_len > best:
            best, best_key = carry_len, int(carry_val)
        i = int(lens.argmax())
        if lens[i] > best:
            best, best_key = int(lens[i]), int(vals[i])
        carry_val, carry_len = vals[-1], int(lens[-1])
    if carry_len > best:
        best, best_key = carry_len, int(carry_val)
    return best, best_key


def census(n, p, k, j, normalise=True, verbose=False, collect_full=False):
    """Exact max_s N_j(s).

    normalise=True restricts to the slice s_1 in {0,1} (exact, see the module docstring).
    collect_full=True additionally returns the whole syndrome->count map (tiny cells only).
    Returns dict with 'max', 'syndrome', 'total', and optionally 'full'.
    """
    X, _ = domain(n, p)
    m = n - k
    H = parity_check(n, p, k, X)
    V = np.arange(1, p, dtype=np.int64)          # nonzero error values
    base = p - 1

    if normalise:
        keyspace = 2 * p ** (m - 1)
    else:
        keyspace = p ** m
    acc = Accumulator(keyspace)

    t0 = time.time()
    for i in range(0, j + 1):
        if i == 0:
            acc.add(np.zeros(1, dtype=np.int64))     # the zero error, syndrome 0, key 0
            continue
        for supp in itertools.combinations(range(n), i):
            # tab[t][r] = (V * H[r, supp[t]]) % p, a length-(p-1) lookup table
            tab = [[(V * H[r, x]) % p for r in range(m)] for x in supp]

            # incremental build of s_1 with no modular reduction (values stay tiny)
            s1 = np.zeros(1, dtype=np.int64)
            for t in range(i):
                s1 = (s1[:, None] + tab[t][0][None, :]).ravel()
            s1 %= p

            if normalise:
                sel = np.flatnonzero(s1 <= 1)
                if sel.size == 0:
                    continue
                branch = s1[sel]
            else:
                sel = np.arange(s1.size)
                branch = s1

            digits = [(sel // base ** (i - 1 - t)) % base for t in range(i)]

            # key = branch * p^(m-1) + sum_{r=2..m} s_r p^(m-r).  With normalise=False
            # branch is the full s_1 and this is exactly ravel_multi_index over (p,)*m,
            # which is what the verification step checks against.
            key = branch.astype(np.int64)
            for r in range(1, m):
                sr = np.zeros(sel.size, dtype=np.int64)
                for t in range(i):
                    sr += tab[t][r][digits[t]]
                sr %= p
                key = key * p + sr
            acc.add(key)
        if verbose:
            print(f"      weight {i} done  ({time.time()-t0:.1f}s)", flush=True)

    if collect_full:
        acc._flush()
        full = acc.counts.copy() if acc.dense else None
    best, argkey = acc.finish()

    # decode the argmax key back to a syndrome
    s = [0] * m
    kk = argkey
    if argkey >= 0:
        for r in range(m - 1, 0, -1):
            s[r] = kk % p
            kk //= p
        s[0] = kk
    out = {"max": best, "syndrome": s, "total": acc.total,
           "seconds": time.time() - t0, "normalised": normalise}
    if collect_full:
        out["full"] = full
    return out


def errors_with_syndrome(n, p, k, j, s):
    """All e with wt(e) <= j and He = s.

    Support-by-support exact linear algebra rather than enumeration: for each support T
    the system H[:,T] v = s is |T| unknowns against n-k equations, so it is solved by row
    reduction and has at most one solution (the first |T| Vandermonde rows are already
    invertible).  Costs sum_{i<=j} C(n,i) small solves instead of the whole ball, which is
    what makes the argmax of a 4.7e9-word cell inspectable at all."""
    X, _ = domain(n, p)
    m = n - k
    H = parity_check(n, p, k, X)
    s = [int(v) % p for v in s]
    found = []
    for i in range(0, j + 1):
        if i == 0:
            if not any(s):
                found.append(np.zeros(n, dtype=np.int64))
            continue
        for supp in itertools.combinations(range(n), i):
            A = [[int(H[r, x]) for x in supp] for r in range(i)]
            b = s[:i]
            v = _solve_mod(A, b, p)
            if v is None or any(vi % p == 0 for vi in v):
                continue
            if all(sum(vi * int(H[r, x]) for vi, x in zip(v, supp)) % p == s[r]
                   for r in range(i, m)):
                e = np.zeros(n, dtype=np.int64)
                e[list(supp)] = v
                found.append(e)
    return found


def block_structured(support, n, D):
    """Is the support a union of whole cosets of mu_D?  Domain index t <-> g^t, and the
    cosets of mu_D = {g^{t} : D | t*?} -- mu_D is generated by g^{n/D}, so the coset of
    index t is {t, t + n/D, t + 2n/D, ...} in the exponent, i.e. t mod (n/D) is constant."""
    if D == 1:
        return True
    step = n // D                      # mu_D = <g^{n/D}>, cosets are t mod step
    supp = set(int(x) for x in support)
    for c in range(step):
        blk = set(range(c, n, step))
        inter = supp & blk
        if inter and inter != blk:
            return False
    return True


# ------------------------------------------------- the q = 1 fixed-product family


def q1_family(n, p, k, alpha=1, verbose=True):
    """The FIXED-PRODUCT family at q = 1, i.e. j = n-k-1 and t := j = m-1 where m = n-k.

    Solvability.  A weight-t error supported on T has syndrome s iff s lies in the span of
    the columns (x, x^2, ..., x^m) for x in T -- m-t = 1 condition.  Expanding the
    (t+1)x(t+1) determinant [cols(T) | s] along the s column and using that the minor
    omitting row r is a generalised Vandermonde equal to e_t(T)*e_{m-r}(T)*V(T):

        sum_{r=1..m} (-1)^r s_r e_{m-r}(T) = 0,   e_0 = 1.

    Taking s = (1, 0, ..., 0, alpha) kills every middle term and leaves

        e_t(T) = product of T = (-1)^{m-1} alpha,

    a FIXED PRODUCT.  Since the rotation x -> mu x multiplies e_t by mu^t and gcd(t, n) = 1
    whenever t is odd and n is a 2-power, the t-subsets are spread evenly over the n
    possible products, so the family has size exactly C(n,t)/n.

    This routine does not assume any of that: it solves the actual linear system over F_p
    for every t-subset and counts.  It is a CERTIFIED LOWER BOUND on Lambda_max(j), cheap
    at n where the exhaustive census is impossible.
    """
    m = n - k
    j = m - 1
    X, _ = domain(n, p)
    s = np.zeros(m, dtype=np.int64)
    s[0] = 1
    s[m - 1] = alpha % p

    count = 0
    prods = []
    for T in itertools.combinations(range(n), j):
        xs = [int(X[t]) for t in T]
        # solve rows 1..j (a Vandermonde system) for the values v, then test row m
        A = [[pow(x, r, p) for x in xs] for r in range(1, j + 1)]
        b = [int(s[r - 1]) for r in range(1, j + 1)]
        v = _solve_mod(A, b, p)
        if v is None or any(vi % p == 0 for vi in v):
            continue
        last = sum(vi * pow(x, m, p) for vi, x in zip(v, xs)) % p
        if last == int(s[m - 1]):
            count += 1
            prods.append(sum(T) % n)
    uniform = comb(n, j) / n
    ok_products = (len(set(prods)) <= 1)
    if verbose:
        print(f"  n={n} p={p} k={k} (m={m}, j={j}, q=1)  s=(1,0,...,0,{alpha}): "
              f"family size {count}   C(n,j)/n = {uniform:g}   "
              f"all supports one product class: {ok_products}"
              + (f" (exponent-sum {prods[0]} mod {n})" if prods else ""))
    return count


def _solve_mod(A, b, p):
    """Gaussian elimination mod p; A is square (j x j).  Returns None if singular."""
    nn = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(nn):
        piv = next((r for r in range(c, nn) if M[r][c] % p), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], p - 2, p)
        M[c] = [(x * inv) % p for x in M[c]]
        for r in range(nn):
            if r != c and M[r][c] % p:
                f = M[r][c]
                M[r] = [(M[r][i] - f * M[c][i]) % p for i in range(nn + 1)]
    return [M[i][nn] for i in range(nn)]


def witness_class(n, p, k, j):
    """Compare Lambda_max (max over ALL words) with the max over the RESTRICTED witness
    class w = W(X^{n/u}) that ORCH_the_L2_bound.md section 2 quantifies over.

    A word of that form is constant on the cosets of mu_{n/u}, so the class has exactly
    p^u members and is enumerable for small u.  The full syndrome -> count map is built
    once (unnormalised, dense: needs p^{n-k} cells, so this runs only at n-k <= 6), then
    the restricted class is looked up inside it.  Exact, no sampling."""
    m = n - k
    if p ** m > 30_000_000:
        print(f"  n={n} p={p} k={k} j={j}: syndrome space p^{m} = {p**m:,} — "
              f"too large for the full map, skipped")
        return
    res = census(n, p, k, j, normalise=False, collect_full=True)
    full = res["full"]
    X, _ = domain(n, p)
    H = parity_check(n, p, k, X)
    q, D, B, A, F, whole, impure, pure = class_row(n, k, j)
    print(f"  n={n} p={p} k={k} j={j} (q={q}, D={D}, "
          f"{'WHOLE' if whole else 'BROKEN'}): Lambda_max = {res['max']}, "
          f"class impure {impure} / pure {pure}")
    for u in (2, 4):
        if n % u or p ** u > 200_000:
            continue
        blk = n // u                       # w is constant on the cosets of mu_{blk}
        best = 0
        for vals in itertools.product(range(p), repeat=u):
            w = np.empty(n, dtype=np.int64)
            for c in range(u):
                w[c::u] = vals[c]          # exponent class mod u <-> coset of mu_{n/u}
            s = (H @ w) % p
            key = int(np.ravel_multi_index(tuple(int(v) for v in s), (p,) * m))
            best = max(best, int(full[key]))
        print(f"      witness class w = W(X^{blk}) (u = {u} coset labels, "
              f"{p**u:,} words): max Lambda = {best}"
              f"{'   <-- BELOW Lambda_max' if best < res['max'] else ''}")


def witness():
    print("=" * 78)
    print("RESTRICTED WITNESS CLASS w = W(X^{n/u}) vs the maximum over ALL words")
    print("=" * 78)
    for (n, p, k, j) in [(16, 17, 12, 3), (16, 17, 11, 3),
                         (16, 17, 10, 4), (16, 17, 10, 5)]:
        witness_class(n, p, k, j)


def theory():
    """Certified lower bounds from the fixed-product family, at cells far past the
    exhaustive census.  Compared against the class two-branch ceiling."""
    print("=" * 78)
    print("THE q = 1 FIXED-PRODUCT FAMILY — certified lower bounds on Lambda_max")
    print("=" * 78)
    rows = []
    for (n, p, k) in [(16, 17, 12), (16, 97, 12), (16, 17, 10), (32, 97, 28),
                      (32, 97, 26), (64, 193, 60), (64, 193, 58), (128, 257, 124)]:
        m = n - k
        j = m - 1
        if comb(n, j) > 4_000_000:
            print(f"  n={n} p={p} k={k}: C({n},{j}) = {comb(n,j):,} subsets — skipped, too many")
            continue
        cnt = q1_family(n, p, k)
        q, D, B, A, F, whole, impure, pure = class_row(n, k, j)
        E = ball(n, p, j) / p ** m
        print(f"      class C(B-1,F)={impure}  C(B,F)={pure}  annealed E={E:.4g}  "
              f"fixed-product/class = {cnt/impure if impure else float('nan'):.3g}")
        rows.append((n, p, k, j, cnt, impure, pure, E))
    return rows


# ----------------------------------------------------------------- verification


def verify(seed=20260809):
    """Brute force against the census.  Nothing else runs until this passes."""
    rng = np.random.default_rng(seed)
    print("=" * 78)
    print("VERIFICATION — brute force over all p^k codewords vs the syndrome census")
    print("=" * 78)
    ok = True
    # Verification cells need BOTH p^k small (to enumerate every codeword) and p^(n-k)
    # small (to hold the full syndrome->count map).  That pins n small; the point is to
    # check the machinery, not to probe the question.
    for (n, p, k, jmax) in [(8, 17, 2, 3), (8, 17, 3, 4), (8, 17, 4, 3),
                            (8, 17, 5, 2), (4, 97, 2, 2), (4, 5, 2, 2)]:
        X, g = domain(n, p)
        C = codeword_matrix(n, p, k, X)
        H = parity_check(n, p, k, X)
        m = n - k
        print(f"\n  cell n={n} p={p} k={k}: {C.shape[0]} codewords enumerated, "
              f"generator g={g}")
        for j in range(1, jmax + 1):
            res = census(n, p, k, j, normalise=False, collect_full=True)
            resn = census(n, p, k, j, normalise=True)
            T = ball(n, p, j)
            tot_ok = (res["total"] == T)
            max_ok = (res["max"] == resn["max"])
            # brute force on random words
            bf_ok = True
            for _ in range(20):
                w = rng.integers(0, p, size=n)
                dist = (C != w[None, :]).sum(axis=1)
                direct = int((dist <= j).sum())
                s = (H @ w) % p
                key = int(np.ravel_multi_index(tuple(int(v) for v in s), (p,) * m))
                viacensus = int(res["full"][key])
                if direct != viacensus:
                    bf_ok = False
                    print(f"      MISMATCH j={j}: direct {direct} vs census {viacensus}")
            print(f"    j={j}: total {res['total']} == C-ball {T} : {tot_ok} | "
                  f"normalised max {resn['max']} == full max {res['max']} : {max_ok} | "
                  f"20 random words brute-force agree : {bf_ok}")
            ok &= tot_ok and max_ok and bf_ok
    print(f"\n  VERIFICATION {'PASSED' if ok else 'FAILED'}")
    return ok


# ----------------------------------------------------------------- driver

CELLS = {
    # the briefed cells
    1: (16, 17, 12, [1, 2, 3, 4]),
    2: (16, 17, 8, [1, 2, 3, 4, 5]),
    3: (16, 17, 10, [1, 2, 3, 4, 5]),
    4: (16, 97, 12, [1, 2, 3]),
    5: (32, 97, 28, [1, 2, 3]),
    # added by the experimentalist: the briefed cells put every D >= 4 BROKEN radius
    # either inside the unique-decoding radius (where Lambda_max = 1 is forced and the
    # row tests nothing) or below the annealed expectation (where the test has no power).
    # These three are chosen so that j EXCEEDS the unique-decoding radius AND the class
    # prediction exceeds the annealed count, which is what makes a row informative.
    6: (16, 17, 9, [1, 2, 3, 4]),    # D=4 ALIGNED at j=4: the real positive control
    7: (16, 17, 11, [1, 2, 3]),      # D=4 BROKEN at j=3, cheap
    8: (16, 17, 7, [5]),             # D=8 BROKEN at j=5, past unique decoding
}


def run_cell(n, p, k, js, inspect=True):
    print("=" * 78)
    print(f"CELL  n={n}  p={p}  k={k}   n-k={n-k}  d_min={n-k+1}  "
          f"unique-decoding radius={(n-k)//2}   syndrome space p^(n-k)={p**(n-k):,}")
    print("=" * 78)
    hdr = (f"{'j':>2} {'q':>3} {'D':>4} {'B':>3} {'A':>3} {'A/D':>6} {'align':>6} "
           f"{'C(B-1,F)':>9} {'C(B,F)':>8} {'annealed E':>11} {'MEASURED':>9} "
           f"{'max/E':>7} {'verdict':>10} {'words':>12} {'sec':>7}")
    print(hdr)
    print("-" * len(hdr))
    rows = []
    for j in js:
        q, D, B, A, F, whole, impure, pure = class_row(n, k, j)
        if q < 0:
            continue
        T = ball(n, p, j)
        E = T / p ** (n - k)
        res = census(n, p, k, j, normalise=True, verbose=False)
        meas = res["max"]
        if meas == impure:
            verdict = "ATTAINED"
        elif meas > impure:
            verdict = "EXCEEDED"
        else:
            verdict = "BELOW"
        print(f"{j:>2} {q:>3} {D:>4} {B:>3} {A:>3} {A/D:>6.3f} "
              f"{'WHOLE' if whole else 'BROKEN':>6} {impure:>9} {pure:>8} "
              f"{E:>11.4g} {meas:>9} {meas/E if E else float('nan'):>7.3g} "
              f"{verdict:>10} {T:>12,} {res['seconds']:>7.1f}")
        rows.append(dict(n=n, p=p, k=k, j=j, q=q, D=D, B=B, A=A, F=F, whole=whole,
                         impure=impure, pure=pure, E=E, measured=meas,
                         verdict=verdict, syndrome=res["syndrome"], words=T))
        if inspect and meas > 1:
            es = errors_with_syndrome(n, p, k, j, res["syndrome"])
            assert len(es) == meas, f"argmax recount {len(es)} != {meas}"
            blocked = sum(1 for e in es
                          if block_structured(np.flatnonzero(e), n, D))
            wts = sorted(int((e != 0).sum()) for e in es)
            wsum = {w: wts.count(w) for w in sorted(set(wts))}
            print(f"     argmax syndrome {res['syndrome']}: {meas} error patterns "
                  f"(recount by independent linear solve: {len(es)}), weight profile "
                  f"{wsum}, {blocked}/{meas} have mu_{D}-block-structured support "
                  f"(= agreement set a union of D-blocks)")
            rows[-1]["blocked"] = blocked
            rows[-1]["weights"] = wts
    print()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--theory", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--witness", action="store_true")
    ap.add_argument("--cells", default="")
    ap.add_argument("--cell", default="")
    ap.add_argument("--no-inspect", action="store_true")
    a = ap.parse_args()

    if a.verify:
        if not verify():
            sys.exit(1)
        return

    if a.theory:
        theory()
        return

    if a.witness:
        witness()
        return

    if a.all:
        print("L2 ATTAINMENT CENSUS — raw output")
        print("reproduce with: python3 experiments/l2_attainment_census.py --all")
        print()
        if not verify():
            sys.exit(1)
        print()
        for cid in sorted(CELLS):
            n, p, k, js = CELLS[cid]
            print(f"### cell {cid}")
            run_cell(n, p, k, js, inspect=True)
        print()
        theory()
        print()
        print("SKIPPED, with the cost that forced it (words = sum_{i<=j} C(n,i)(p-1)^i,")
        print("the exact number of error patterns the census must enumerate):")
        for (n, p, k, j) in [(16, 17, 8, 6), (16, 17, 8, 7), (16, 17, 8, 8),
                             (16, 17, 10, 6), (16, 97, 12, 4), (32, 97, 28, 4)]:
            q, D, B, A, F, whole, impure, pure = class_row(n, k, j)
            print(f"  n={n} p={p} k={k} j={j}: q={q} D={D} "
                  f"{'WHOLE' if whole else 'BROKEN'} C(B-1,F)={impure} "
                  f"words={ball(n,p,j):,.0f}")
        return

    if a.cell:
        n, p, k, j = (int(v) for v in a.cell.split(","))
        run_cell(n, p, k, [j], inspect=not a.no_inspect)
        return

    ids = [int(v) for v in a.cells.split(",")] if a.cells else sorted(CELLS)
    for cid in ids:
        n, p, k, js = CELLS[cid]
        run_cell(n, p, k, js, inspect=not a.no_inspect)


if __name__ == "__main__":
    main()
