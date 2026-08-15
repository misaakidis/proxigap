#!/usr/bin/env python3
"""THE PTE INSTRUMENT BENCH -- six physical modalities read on ONE object.

The repository already owns each modality as a separate one-off script:

    goniometer      orbit_census / orbit_quantization / critical_pairs_mod_symmetry
    spectrometer    pte_vanishing_stratum ({d : Phi_d | F}, the cyclotomic stratum)
    diffractometer  vanishing_sums_census (Lam-Leung / Conway-Jones: dots and rays)
    interferometer  resultant_dichotomy_check / nsp_bound_via_resultant_census (norms)
    crystallograph  r103_homometry_vs_fibre (Patterson autocorrelation, homometry)
    tomograph       the fold tower (prize_overnight_structure's fold_profile)

What it does NOT own is a BENCH: the same specimen put through every instrument, so the
readings can be CROSS-CORRELATED.  Each script above answers "is modality X interesting?".
Only a bench answers the rigidity question, which is:

    IS THERE ONE INVARIANT THAT DETERMINES THE OTHERS?

A rigidity theorem for band-vanishing PTE pairs is exactly a positive answer.

THE SPECIMEN.  F = 1_A - 1_B in {-1,0,1}^{Z/n}, A,B disjoint, |A|=|B|=a, with
band r = 0..w:   f_r := F(zeta^r) = 0 in F_p   for r = 1..w   (r=0 is |A|=|B|).

THE SIX READINGS, and what each is measuring physically.

(1) DIFFRACTOMETER -- dots and rays.  For n = 2^nu the ONLY prime dividing n is 2, so by
    Lam-Leung/Redei-de Bruijn-Schoenberg the only minimal vanishing sums of n-th roots of unity
    are the ANTIPODAL PAIRS x + (-x).  Exactly: with the plain fold
        G^(l)_j := sum_{i = j mod n/2^l} F_i        (j = 0..n/2^l - 1),
    one has f_r = 0 IDENTICALLY in Z[zeta_n] for v_2(r) = l  iff  Phi_{n/2^l} | G^(l)
    iff  G^(l)_{j + n/2^{l+1}} = G^(l)_j for every j -- the folded dots cancel in ANTIPODAL RAYS
    (two EQUAL charges at opposite ends of one ray cancel, since zeta^{j+m/2} = -zeta^j).
    The reading is the ray defect  D_l = sum_j |G^(l)_j - G^(l)_{j+half}|,  zero iff level l is a
    characteristic-zero identity.  This is the geometric content of the corpus's stratum locus.

(2) SPECTROMETER -- systematic absences.  S(F) = {d | n : Phi_d divides F over Z}, and the
    DEFECT delta = #{r in 1..w : n/gcd(n,r) not in S} = the number of band rows that are genuine
    mod-p congruences rather than char-0 identities.  delta = 0 is a crystal; delta = w is a
    full-codimension accident.  (Corpus: pte_vanishing_stratum found delta = 2,3 where the null
    assumed 4 -- which is why the accident rate did not decay like p^-4.)

(3) GONIOMETER -- angles.  Stabiliser of the unordered pair under rotation (i -> i+t), under
    rotation+swap, and under the affine group AGL(1,Z/n) = {i -> u i + t} x swap.  THEOREM (below):
    a rotation stabiliser of order m > w forces the pair to be a crystal, so every sporadic has
    stabiliser order <= w and sits in a large orbit.

(4) INTERFEROMETER -- the archimedean fringe.  x_r = F(zeta^r) in Z[zeta_n] is a nonzero algebraic
    integer exactly when row r is an accident; then p | N(x_r), so p <= |N(x_r)| <= (2a)^{phi(n)}.
    The reading is the exact norm, its height lambda = log2|N|/phi(n), and the conjugate spread
    max|sigma_u|/min|sigma_u| -- how far the fringe pattern is from flat.

(5) MASS SPECTROMETER -- the prime spectrum.  The primes p' = 1 mod n dividing gcd_r N(x_r) are
    the ONLY primes at which this combinatorial pair can be band-vanishing.  A sporadic therefore
    has a FINITE, computable line spectrum in p, of which the census's p is one line.

(6) CRYSTALLOGRAPHER -- Patterson.  The integer autocorrelation A_F(k) = sum_i F_i F_{i+k}, a
    characteristic-zero invariant of a mod-p object, plus the difference multisets of A and B
    (homometry: A and B homometric iff the multisets agree).

Run:
    python3 experiments/pte_bench_20260815.py --demo          # bench on known specimens
    python3 experiments/pte_bench_20260815.py --census 16 2 4 --primes 97 193 257 ...
    python3 experiments/pte_bench_20260815.py --zeeman 16 2 4 --pmax 5000
"""

import argparse
import functools
import itertools
import json
import math
import os
import sys
from collections import Counter, defaultdict

import numpy as np

print = functools.partial(print, flush=True)

# ------------------------------------------------------------------ arithmetic helpers


def isprime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


def primes_1_mod_n(n, lo, hi):
    return [p for p in range(max(lo, n + 1), hi) if (p - 1) % n == 0 and isprime(p)]


def mu(n, p):
    for a in range(2, p):
        w = pow(a, (p - 1) // n, p)
        if all(pow(w, d, p) != 1 for d in range(1, n)):
            return [pow(w, i, p) for i in range(n)]
    raise ValueError(f"no mu_{n} in F_{p}")


def d0_of(w, n):
    """Least divisor of n exceeding w (the crystal scale)."""
    for d in sorted(x for x in range(1, n + 1) if n % x == 0):
        if d > w:
            return d
    return n


def polymod_mul_x(coeffs, n):
    return coeffs


def cyclotomic(d):
    """Phi_d as an integer coefficient list, low degree first."""
    from sympy import Poly, cyclotomic_poly, symbols
    X = symbols("X")
    return [int(c) for c in reversed(Poly(cyclotomic_poly(d, X), X).all_coeffs())]


@functools.lru_cache(maxsize=None)
def cyclo_cache(d):
    return tuple(cyclotomic(d))


def poly_divides(divisor, f):
    """Exact division test over Z:  does `divisor` divide `f`?  Both low-degree-first lists."""
    f = list(f)
    dd = list(divisor)
    while dd and dd[-1] == 0:
        dd.pop()
    while f and f[-1] == 0:
        f.pop()
    if not f:
        return True
    if len(f) < len(dd):
        return False
    lead = dd[-1]
    f = f[:]
    for i in range(len(f) - 1, len(dd) - 2, -1):
        if f[i] % lead:
            return False
        c = f[i] // lead
        if c:
            for j, v in enumerate(dd):
                f[i - len(dd) + 1 + j] -= c * v
        if f[i]:
            return False
    return not any(f)


# ------------------------------------------------------------------ the specimen


class Pair:
    """A band-vanishing pair, as exponent sets in Z/n."""

    def __init__(self, n, w, A, B):
        self.n, self.w = n, w
        self.A, self.B = tuple(sorted(A)), tuple(sorted(B))
        self.a = len(A)
        self.F = [0] * n
        for i in A:
            self.F[i] += 1
        for i in B:
            self.F[i] -= 1

    def __repr__(self):
        return f"Pair(n={self.n},w={self.w},A={list(self.A)},B={list(self.B)})"


# ------------------------------------------------------------------ (1) DIFFRACTOMETER


def diffractometer(P):
    """Fold the dots; at each level ask whether they cancel in antipodal rays."""
    n, F = P.n, P.F
    out, lev, m = [], 0, n
    while m >= 2:
        G = [0] * m
        for i, v in enumerate(F):
            G[i % m] += v
        half = m // 2
        defect = sum(abs(G[j] - G[j + half]) for j in range(half))
        mass = sum(abs(g) for g in G)
        out.append({"level": lev, "m": m, "ray_defect": defect, "folded_mass": mass,
                    "antipodal": defect == 0})
        m //= 2
        lev += 1
    return {"rays": out,
            "identity_levels": [r["level"] for r in out if r["antipodal"]],
            "first_accident_level": next((r["level"] for r in out
                                          if not r["antipodal"]), None)}


# ------------------------------------------------------------------ (2) SPECTROMETER


def spectrometer(P):
    """S(F) = {d | n : Phi_d | F} and the band defect."""
    n, w, F = P.n, P.w, P.F
    S = [d for d in range(1, n + 1) if n % d == 0 and poly_divides(cyclo_cache(d), F)]
    Sset = set(S)
    rows = [r for r in range(1, w + 1)]
    free = [r for r in rows if n // math.gcd(n, r) in Sset]
    return {"stratum": S, "free_rows": free, "defect": len(rows) - len(free),
            "is_char0": len(free) == len(rows)}


# ------------------------------------------------------------------ (3) GONIOMETER


def _canon(A, B, n, group):
    best = None
    for u in group:
        ua = tuple(sorted((u * i) % n for i in A))
        ub = tuple(sorted((u * i) % n for i in B))
        for t in range(n):
            x = tuple(sorted((i + t) % n for i in ua))
            y = tuple(sorted((i + t) % n for i in ub))
            c = min((x, y), (y, x))
            if best is None or c < best:
                best = c
    return best


def goniometer(P):
    n, A, B = P.n, set(P.A), set(P.B)
    stab_rot, stab_rot_swap = [], []
    for t in range(n):
        At = {(i + t) % n for i in A}
        Bt = {(i + t) % n for i in B}
        if At == A and Bt == B:
            stab_rot.append(t)
        if (At == A and Bt == B) or (At == B and Bt == A):
            stab_rot_swap.append(t)
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    refl = any({(-i + t) % n for i in A} == A and {(-i + t) % n for i in B} == B
               for t in range(n))
    return {"rot_stab_order": len(stab_rot), "rot_swap_stab_order": len(stab_rot_swap),
            "rot_orbit": n // max(1, len(stab_rot_swap)),
            "has_reflection": bool(refl),
            "affine_canon": _canon(P.A, P.B, n, units),
            "trans_canon": _canon(P.A, P.B, n, [1])}


# ------------------------------------------------------------------ (4)+(5) INTERFEROMETER


def row_poly(P, r):
    """f_r as an integer polynomial of degree < n:  sum_A X^{ri} - sum_B X^{ri}  mod X^n-1."""
    n = P.n
    c = [0] * n
    for i in P.A:
        c[(r * i) % n] += 1
    for i in P.B:
        c[(r * i) % n] -= 1
    return c


def exact_norm(c, n):
    """N(f(zeta_n)) = Res(Phi_n, f), exact integer, via sympy."""
    from sympy import Poly, ZZ, cyclotomic_poly, resultant, symbols
    X = symbols("X")
    f = Poly(list(reversed(c)), X, domain=ZZ)
    if f.is_zero:
        return 0
    return int(resultant(Poly(cyclotomic_poly(n, X), X, domain=ZZ), f))


def conj_profile(c, n):
    """|sigma_u(f(zeta))| over the phi(n) primitive conjugates, numerically."""
    us = [u for u in range(1, n) if math.gcd(u, n) == 1]
    vals = []
    for u in us:
        z = np.exp(2j * np.pi * u / n)
        vals.append(abs(sum(cv * z ** j for j, cv in enumerate(c))))
    return vals


def interferometer(P, want_primes=True, pmax=200000):
    n, w = P.n, P.w
    rows = {}
    norms = []
    for r in range(1, w + 1):
        c = row_poly(P, r)
        N = exact_norm(c, n)
        prof = conj_profile(c, n)
        rows[r] = {"norm": N,
                   "is_identity": N == 0,
                   "height_bits": (math.log2(abs(N)) / _phi(n)) if N else None,
                   "conj_max": max(prof), "conj_min": min(prof),
                   "conj_spread": (max(prof) / min(prof)) if min(prof) > 1e-9 else None}
        if N:
            norms.append(abs(N))
    g = 0
    for N in norms:
        g = math.gcd(g, N)
    spec = None
    if want_primes and g:
        spec = [p for p in _small_factors(g, pmax) if (p - 1) % n == 0]
    return {"rows": rows, "gcd_norms": g, "prime_spectrum": spec,
            "n_accident_rows": len(norms)}


@functools.lru_cache(maxsize=None)
def _phi(n):
    return sum(1 for u in range(1, n + 1) if math.gcd(u, n) == 1)


def _small_factors(N, bound):
    out, N = [], abs(N)
    d = 2
    while d * d <= N and d <= bound:
        if N % d == 0:
            out.append(d)
            while N % d == 0:
                N //= d
        d += 1
    if N > 1:
        out.append(N)
    return out


# ------------------------------------------------------------------ (6) CRYSTALLOGRAPHER


def crystallographer(P):
    n, F = P.n, P.F
    auto = [sum(F[i] * F[(i + k) % n] for i in range(n)) for k in range(n)]
    dm = lambda S: tuple(sorted(Counter(((i - j) % n) for i in S for j in S
                                        if i != j).items()))
    return {"patterson": auto, "patterson_key": tuple(auto),
            "homometric_AB": dm(P.A) == dm(P.B),
            "diff_multiset_A": dm(P.A)[:6]}


# ------------------------------------------------------------------ (7) TOMOGRAPH


def tomograph(P):
    n = P.n
    prof, m = [], 1
    while m <= n:
        prof.append((len({i % (n // m) for i in P.A}) if m <= n else None,
                     len({i % (n // m) for i in P.B}) if m <= n else None))
        m *= 2
    occ = {}
    m = 2
    while m <= n:
        step = n // m
        cA = Counter(i % step for i in P.A)
        occ[m] = sorted(Counter(cA.values()).items())
        m *= 2
    return {"fold_profile": prof, "coset_occupancy": {str(k): v for k, v in occ.items()}}


# ------------------------------------------------------------------ the bench


def bench(P, primes=True):
    return {"pair": {"n": P.n, "w": P.w, "a": P.a, "A": list(P.A), "B": list(P.B)},
            "diffractometer": diffractometer(P),
            "spectrometer": spectrometer(P),
            "goniometer": goniometer(P),
            "interferometer": interferometer(P, want_primes=primes),
            "crystallographer": crystallographer(P),
            "tomograph": tomograph(P)}


# ------------------------------------------------------------------ census


def census(n, w, a, p, max_pairs=None):
    """All DISJOINT pairs of a-subsets of mu_n with matching power sums p_1..p_w."""
    dom = mu(n, p)
    combs = list(itertools.combinations(range(n), a))
    idx = np.array(combs, dtype=np.int64)
    pw = np.array([[pow(x, r, p) for x in dom] for r in range(1, w + 1)], dtype=np.int64)
    syn = np.zeros(len(combs), dtype=object)
    key = np.zeros(len(combs), dtype=np.int64)
    cols = []
    for r in range(w):
        cols.append(pw[r][idx].sum(axis=1) % p)
    bybucket = defaultdict(list)
    for i in range(len(combs)):
        bybucket[tuple(int(c[i]) for c in cols)].append(i)
    masks = [sum(1 << j for j in c) for c in combs]
    out = []
    for _k, ids in bybucket.items():
        if len(ids) < 2:
            continue
        for x, y in itertools.combinations(ids, 2):
            if masks[x] & masks[y]:
                continue
            out.append(Pair(n, w, combs[x], combs[y]))
            if max_pairs and len(out) >= max_pairs:
                return out
    return out


def is_block_pair(P):
    """Both sides are unions of cosets of mu_{d} for some divisor d > w of n."""
    n, w = P.n, P.w
    for d in sorted(x for x in range(1, n + 1) if n % x == 0 and x > w):
        step = n // d
        okA = all(len({i for i in P.A if i % step == c}) in (0, d)
                  for c in range(step))
        okB = all(len({i for i in P.B if i % step == c}) in (0, d)
                  for c in range(step))
        if okA and okB and len(P.A) % d == 0:
            return d
    return None


# ------------------------------------------------------------------ drivers


def fmt_bench(b):
    d, s, g = b["diffractometer"], b["spectrometer"], b["goniometer"]
    i, c = b["interferometer"], b["crystallographer"]
    return (f"a={b['pair']['a']:>3} stratum={s['stratum']} defect={s['defect']} "
            f"idlev={d['identity_levels']} rot_stab={g['rot_stab_order']} "
            f"orbit={g['rot_orbit']} refl={int(g['has_reflection'])} "
            f"homo={int(c['homometric_AB'])} "
            f"lam={[None if v['height_bits'] is None else round(v['height_bits'], 3) for v in i['rows'].values()]} "
            f"spec={i['prime_spectrum']}")


def demo():
    print("=" * 100)
    print("DEMO -- the bench on three specimens of known type")
    print("=" * 100)
    # 1. a block pair at n=16, w=2 (d0 = 4): cosets {0,4,8,12} and {1,5,9,13}
    P = Pair(16, 2, [0, 4, 8, 12], [1, 5, 9, 13])
    print("\n[crystal] block pair, n=16 w=2, two cosets of mu_4")
    print("  ", fmt_bench(bench(P)))
    # 2. a block pair at n=32, w=4 (d0 = 8)
    P = Pair(32, 4, list(range(0, 32, 4)), list(range(1, 32, 4)))
    print("\n[crystal] block pair, n=32 w=4, two cosets of mu_8")
    print("  ", fmt_bench(bench(P)))
    # 3. an antipodal (ray) pair: A = {0,8}, B = {4,12} at n=16 w=1
    P = Pair(16, 1, [0, 8], [4, 12])
    print("\n[rays] two antipodal pairs at n=16 w=1")
    print("  ", fmt_bench(bench(P)))


def run_census(n, w, a, primes, dump=None, maxb=200):
    print("=" * 110)
    print(f"CENSUS + BENCH   n={n} w={w} a={a}   d0={d0_of(w, n)}")
    print("=" * 110)
    rows = []
    for p in primes:
        try:
            pairs = census(n, w, a, p)
        except ValueError as e:
            print(f"p={p}: {e}")
            continue
        blocks = [P for P in pairs if is_block_pair(P)]
        spor = [P for P in pairs if not is_block_pair(P)]
        print(f"\np = {p:>7}   pairs {len(pairs):>5}   block {len(blocks):>4}   "
              f"sporadic {len(spor):>4}")
        seen = {}
        for P in spor[:maxb]:
            b = bench(P)
            rows.append({"p": p, **b})
            key = (tuple(b["spectrometer"]["stratum"]), b["spectrometer"]["defect"],
                   b["goniometer"]["rot_stab_order"],
                   int(b["crystallographer"]["homometric_AB"]),
                   b["goniometer"]["has_reflection"])
            seen[key] = seen.get(key, 0) + 1
        for key, cnt in sorted(seen.items(), key=lambda kv: -kv[1]):
            print(f"    x{cnt:<4} stratum={list(key[0])} defect={key[1]} "
                  f"rot_stab={key[2]} homometric={key[3]} refl={key[4]}")
        if spor:
            b = bench(spor[0])
            print(f"    specimen: {fmt_bench(b)}")
    if dump:
        with open(dump, "w") as fh:
            for r in rows:
                fh.write(json.dumps(r, default=str) + "\n")
        print(f"\nwrote {len(rows)} bench readings to {dump}")
    return rows


def zeeman(n, w, a, pmax):
    """Sweep p: when does the sporadic sector die?  The level-crossing spectrum."""
    print("=" * 100)
    print(f"ZEEMAN SCAN   n={n} w={w} a={a}   sweeping p = 1 mod {n} up to {pmax}")
    print("capacity criterion (SPORADIC.COLLAPSE.IS.CAPACITY): sporadics die once p^w > "
          "C(n,a)C(n-a,a)/2")
    cap = math.comb(n, a) * math.comb(n - a, a) / 2
    pstar = cap ** (1.0 / w)
    print(f"  C(n,a)C(n-a,a)/2 = {cap:.4g}   =>   p* = {pstar:.1f}")
    print(f"{'p':>8} {'pairs':>7} {'block':>6} {'sporadic':>9} {'null':>10} "
          f"{'defects':>18}")
    for p in primes_1_mod_n(n, n, pmax):
        pairs = census(n, w, a, p)
        blocks = [P for P in pairs if is_block_pair(P)]
        spor = [P for P in pairs if not is_block_pair(P)]
        dd = Counter(spectrometer(P)["defect"] for P in spor)
        print(f"{p:>8} {len(pairs):>7} {len(blocks):>6} {len(spor):>9} "
              f"{cap / p ** w:>10.3f} {str(dict(sorted(dd.items()))):>18}")


def bareiss_det(M):
    """Exact integer determinant, fraction-free."""
    M = [row[:] for row in M]
    n = len(M)
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k]), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def norm_in_Zzeta(c, n):
    """N_{Q(zeta_n)/Q}(f(zeta_n)) for n = 2^nu, exact, via the multiplication matrix
    in Z[X]/(X^{n/2}+1)."""
    h = n // 2
    red = [c[j] - c[j + h] for j in range(h)]           # reduce mod X^h + 1
    cols = []
    for i in range(h):
        col = [0] * h
        for j, v in enumerate(red):
            k = i + j
            col[k % h] += v * (-1 if (k // h) % 2 else 1)
        cols.append(col)
    M = [[cols[i][r] for i in range(h)] for r in range(h)]
    return bareiss_det(M)


def mass_spectrum(n, w, a, verbose=True):
    """CHARACTERISTIC-ZERO computation of the exact set of primes at which a sporadic pair
    can exist, and hence of the rigidity threshold P(n,w,a).

    For each combinatorial disjoint pair, the band ideal I = (x_1,...,x_w) in Z[zeta_n] is
    either ZERO (a crystal, band-vanishing at every prime) or nonzero, in which case any prime
    at which the pair is band-vanishing divides gcd_r N(x_r).  Enumerating pairs up to the
    rotation+swap symmetry and factoring that gcd gives a FINITE superset of the sporadic
    line spectrum -- no prime sweep involved."""
    assert n & (n - 1) == 0, "this routine is written for 2-power n"
    lines, crystals, npairs = defaultdict(int), 0, 0
    # translation gauge: fix 0 in A.  Every rotation class is hit, possibly several times;
    # the SET of lines is unaffected and the multiplicities are reported as raw pair counts.
    for Arest in itertools.combinations(range(1, n), a - 1):
        A = (0,) + Arest
        rest = [i for i in range(n) if i not in A]
        for B in itertools.combinations(rest, a):
            npairs += 1
            P = Pair(n, w, A, B)
            g = 0
            for r in range(1, w + 1):
                N = norm_in_Zzeta(row_poly(P, r), n)
                if N == 0:
                    continue
                g = math.gcd(g, abs(N))
                if g == 1:
                    break
            if g == 0:
                crystals += 1
                continue
            if g == 1:
                continue
            for pr in _small_factors(g, 10 ** 9):
                if (pr - 1) % n == 0 and pr > n:
                    lines[pr] += 1
    if verbose:
        print("=" * 100)
        print(f"MASS SPECTROMETER   n={n} w={w} a={a}   "
              f"(char-0; no prime sweep)")
        print(f"  disjoint pairs scanned (0 in A gauge) : {npairs}")
        print(f"  char-0 crystals (band-vanishing at EVERY p) : {crystals}")
        print(f"  candidate sporadic lines (p = 1 mod n, p > n):")
        for pr in sorted(lines):
            print(f"     p = {pr:>10}   carried by {lines[pr]:>5} pairs")
        if lines:
            print(f"  RIGIDITY THRESHOLD  P({n},{w},{a}) = {max(lines)}   "
                  f"=> for every p > {max(lines)} the only band-vanishing pairs are crystals")
        else:
            print("  no candidate lines: rigidity holds at every admissible prime")
    return dict(pairs=npairs, crystals=crystals, lines=dict(sorted(lines.items())),
                threshold=max(lines) if lines else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mass", nargs=3, type=int, metavar=("N", "W", "A"))
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--census", nargs=3, type=int, metavar=("N", "W", "A"))
    ap.add_argument("--primes", nargs="+", type=int, default=None)
    ap.add_argument("--zeeman", nargs=3, type=int, metavar=("N", "W", "A"))
    ap.add_argument("--pmax", type=int, default=3000)
    ap.add_argument("--dump", default=None)
    args = ap.parse_args()
    if args.mass:
        mass_spectrum(*args.mass)
    if args.demo:
        demo()
    if args.census:
        n, w, a = args.census
        ps = args.primes or primes_1_mod_n(n, n, 400)[:6]
        run_census(n, w, a, ps, dump=args.dump)
    if args.zeeman:
        n, w, a = args.zeeman
        zeeman(n, w, a, args.pmax)
    if not (args.demo or args.census or args.zeeman or args.mass):
        demo()


if __name__ == "__main__":
    main()
