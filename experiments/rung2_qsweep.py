#!/usr/bin/env python3
"""THE Q-SWEEP: is the n=16,k=8 rung-2 excess (a_triple_max=11 > a_st20=10,
found over F_17 = mu_16 the FULL multiplicative group) a small-field/
full-domain artifact, or genuine mu_16 structure that survives as q grows?

mu_16 over F_17 is maximally degenerate (n = q-1, the full group) -- exactly
the regime where full-domain pathologies are known to live, and maximally
far from the prize regime (n/|F| tiny). This sweeps n=16, k=8 EXHAUSTIVE
(same C(16,8)=12870 interpolation machinery as rung2_amplification.py) over
increasing primes p with 16 | p-1, so mu_16 is a PROPER subgroup for p>17,
and asks two independent questions per p:

  (A) SEARCH: does a_triple_max(p) (largest a with some |Lambda(f,a)|>=3,
      over a diverse word sample) stay >= 11, decay toward a_st20=10, or
      vanish?
  (B) RECONSTRUCTION (the decisive one -- "so absence at large p is evidence,
      not search failure"): extract the EXACT combinatorial agreement
      pattern of the p=17 witness (4 codewords, each agreeing with f on an
      11-point SET; these sets are just subsets of the 16 positions, no
      field data). The requirement "codeword i and codeword j must agree
      with the SAME f wherever their agreement sets overlap" is a
      HOMOGENEOUS LINEAR system in the 4*8=32 unknown coefficients, over
      ANY field: ci(x) = cj(x) for every x in A_i ∩ A_j. Its rank is a
      property of the pattern, essentially independent of p (same integer
      system, reduced mod different primes) except at finitely many bad
      primes. Solve it by exact Gaussian elimination over F_p for every
      swept p and report whether a genuine (pairwise-distinct-codeword)
      solution exists -- this tests constructibility, not luck.

A companion sweep (part C) checks whether the fold-with-random-gamma
downstairs TV-distance signature for the KKH/coset HEAD word also decays
with q, using the same n=16 -> n=8 fold machinery as
experiments/rung2_amplification.py Part 2.

Exact modular arithmetic throughout; house conventions.
Run: python3 experiments/rung2_qsweep.py
"""

import itertools
import random
from fractions import Fraction


# ============================================================
# exact GF(p) primitives (shared pattern with rung2_amplification.py)
# ============================================================

_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for w in _WITNESSES:
        if n % w == 0:
            return n == w
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _WITNESSES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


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
    for pf in factor(n):
        assert pow(gen, n // pf, p) != 1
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


def counts_and_max(basis, f, p, r, thresholds):
    found = list_decode(basis, f, p, r)
    return {a: sum(1 for ag in found.values() if ag >= a) for a in thresholds}, found


def random_word(m, p, rng):
    return [rng.randrange(p) for _ in range(m)]


def random_codeword(pts, k, p, rng):
    coeffs = [rng.randrange(p) for _ in range(k)]
    vals = []
    for x in pts:
        v = 0
        for c in reversed(coeffs):
            v = (v * x + c) % p
        vals.append(v)
    return vals


def add_noise(vals, e, p, rng):
    n = len(vals)
    idxs = rng.sample(range(n), e)
    out = list(vals)
    for i in idxs:
        old = out[i]
        new = rng.randrange(p)
        while new == old:
            new = rng.randrange(p)
        out[i] = new
    return out


def eval_poly(coeffs, x, p):
    v = 0
    for c in reversed(coeffs):
        v = (v * x + c) % p
    return v


def fold_even_odd(f, pts_full, half, p):
    inv2 = pow(2, p - 2, p)
    fe, fo = [0] * half, [0] * half
    for i in range(half):
        x = pts_full[i]
        a, b = f[i], f[i + half]
        fe[i] = (a + b) * inv2 % p
        fo[i] = (a - b) % p * inv2 % p * pow(x, p - 2, p) % p
    return fe, fo


def fold_gamma(fe, fo, gamma, p):
    return [(fe[i] + gamma * fo[i]) % p for i in range(len(fe))]


def antipodal_head_word(pts, t, p):
    return [(x + 1) % p * pow(x, 2 * t, p) % p for x in pts]


def tv_distance(counts_a, counts_b):
    na, nb = sum(counts_a.values()), sum(counts_b.values())
    values = set(counts_a) | set(counts_b)
    total = Fraction(0)
    for v in values:
        total += abs(Fraction(counts_a.get(v, 0), na) - Fraction(counts_b.get(v, 0), nb))
    return total / 2


# ============================================================
# PART A: reproduce the p=17 witness, and search a_triple_max(p) for each p
# ============================================================

def find_p17_witness(n=16, k=8, p=17):
    """Exactly reproduces the p=17 excess: 4 codewords agreeing with a
    codeword+noise(e=5) word at exactly 11 points, via the SAME word
    generation sequence used in rung2_amplification.py."""
    rng = random.Random(20260728)
    gen = order_n_generator(p, n)
    pts = domain(gen, n, p)
    inv = make_inv(p)
    basis = exhaustive_basis(pts, k, p, inv)

    # replicate build_words16's exact sequence up to the e=5 category
    words = [("random", random_word(n, p, rng)) for _ in range(40)]
    for e in (2, 3, 4, 5):
        for _ in range(3):
            w = add_noise(random_codeword(pts, k, p, rng), e, p, rng)
            words.append((f"codeword+noise e={e}", w))
            if e == 5:
                found = list_decode(basis, w, p, k)
                cand = [c for c, ag in found.items() if ag >= 11]
                if len(cand) >= 3:
                    return pts, w, [list(c) for c in cand]
    raise RuntimeError("witness not reproduced -- word generation sequence drifted")


def agreement_sets(f, members, n):
    return [frozenset(i for i in range(n) if f[i] == m[i]) for m in members]


def sweep_search(primes, n=16, k=8, n_random=15, noise_es=(4, 5, 6), noise_per_e=2):
    print("=" * 92)
    print("PART A: a_triple_max(p) SEARCH across the q-sweep")
    print("=" * 92)
    results = {}
    for p in primes:
        assert is_prime(p), f"{p} is not prime"
        assert (p - 1) % n == 0, f"16 does not divide p-1={p-1}"
        rng = random.Random(20260728)
        gen = order_n_generator(p, n)
        pts = domain(gen, n, p)
        inv = make_inv(p)
        basis = exhaustive_basis(pts, k, p, inv)
        words = [("random", random_word(n, p, rng)) for _ in range(n_random)]
        for e in noise_es:
            for _ in range(noise_per_e):
                words.append((f"codeword+noise e={e}",
                              add_noise(random_codeword(pts, k, p, rng), e, p, rng)))
        thresholds = list(range(8, 15))
        best_a, best_label, best_L = -1, None, 0
        for label, f in words:
            counts, _ = counts_and_max(basis, f, p, k, thresholds)
            a_here = max((a for a in thresholds if counts[a] >= 3), default=-1)
            if a_here > best_a:
                best_a, best_label, best_L = a_here, label, counts.get(a_here, 0)
        print(f"  p={p:<5} full_group={'YES (n=q-1)' if p - 1 == n else 'no (n=(q-1)/%d)' % ((p - 1) // n):<16} "
              f"a_triple_max={best_a:<4} (witness: {best_label}, |list|={best_L}, "
              f"{len(words)} words tried)")
        results[p] = best_a
    return results


# ============================================================
# PART B: linear-algebra reconstruction of the p=17 pattern at every p
# ============================================================

def gf_nullspace(rows, ncols, p):
    A = [row[:] for row in rows]
    nrows = len(A)
    pivot_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        invp = pow(A[r][c], p - 2, p)
        A[r] = [(v * invp) % p for v in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] % p != 0:
                factor_ = A[i][c]
                A[i] = [(A[i][j] - factor_ * A[r][j]) % p for j in range(ncols)]
        pivot_cols.append(c)
        r += 1
        if r == nrows:
            break
    free_cols = [c for c in range(ncols) if c not in pivot_cols]
    basis = []
    for fc in free_cols:
        vec = [0] * ncols
        vec[fc] = 1
        for i, pc in enumerate(pivot_cols):
            vec[pc] = (-A[i][fc]) % p
        basis.append(vec)
    return basis, len(pivot_cols)


def build_pattern_system(agree_sets, n, k):
    """rows over Z (small integers -1,0,1 * x^e -- reduced mod p later):
    for each pair i<j and each shared position x, the equation
    ci(x) - cj(x) = 0 in the 4*k unknowns c[i][0..k-1]."""
    rows = []
    L = len(agree_sets)
    for i in range(L):
        for j in range(i + 1, L):
            shared = agree_sets[i] & agree_sets[j]
            for x_idx in shared:
                rows.append((i, j, x_idx))
    return rows


def try_construct(agree_sets, pts, n, k, p):
    """Attempt to construct 4 pairwise-distinct degree-<k codewords
    realizing the EXACT combinatorial agreement pattern (as index sets) at
    field p, via the linear system's null space."""
    L = len(agree_sets)
    ncols = L * k
    pair_positions = build_pattern_system(agree_sets, n, k)
    rows = []
    for (i, j, x_idx) in pair_positions:
        x = pts[x_idx]
        row = [0] * ncols
        xe = 1
        for e in range(k):
            row[i * k + e] = xe
            row[j * k + e] = (row[j * k + e] - xe) % p
            xe = xe * x % p
        rows.append(row)
    basis, rank = gf_nullspace(rows, ncols, p)
    dim = ncols - rank
    if dim == 0:
        return dim, None, None, None

    def extract(vec):
        cs = [vec[i * k:(i + 1) * k] for i in range(L)]
        members = [[eval_poly(c, x, p) for x in pts] for c in cs]
        return cs, members

    # try each basis vector, small pairwise combinations, AND a generous
    # sample of RANDOM combinations of the null-space basis -- a dimension-8
    # space is large, and a handful of "obvious" vectors is not a fair test
    # of genericity within it.
    rng = random.Random(2026072801 + p)
    candidates = list(basis)
    if len(basis) >= 2:
        candidates.append([(basis[0][t] + basis[1][t]) % p for t in range(ncols)])
        candidates.append([(basis[0][t] + 2 * basis[1][t]) % p for t in range(ncols)])
    for _ in range(200):
        coeffs = [rng.randrange(p) for _ in range(len(basis))]
        vec = [sum(coeffs[b] * basis[b][t] for b in range(len(basis))) % p
              for t in range(ncols)]
        candidates.append(vec)
    for vec in candidates:
        cs, members = extract(vec)
        if any(all(c == 0 for c in coeffs) for coeffs in cs):
            continue
        if len({tuple(m) for m in members}) != L:
            continue
        # build f from the pattern, verify agreement >= |Ai| for each i
        f = [None] * n
        ok = True
        for idx_i, A in enumerate(agree_sets):
            for x_idx in A:
                v = members[idx_i][x_idx]
                if f[x_idx] is None:
                    f[x_idx] = v
                elif f[x_idx] != v:
                    ok = False
        if not ok:
            continue
        for x_idx in range(n):
            if f[x_idx] is None:
                used = {members[i][x_idx] for i in range(L)}
                v = 0
                while v in used:
                    v += 1
                f[x_idx] = v % p
        agrs = [sum(1 for x_idx in range(n) if f[x_idx] == members[i][x_idx])
               for i in range(L)]
        if all(agrs[i] >= len(agree_sets[i]) for i in range(L)):
            return dim, f, members, agrs, None
    # nullspace nontrivial but no clean witness found among the sampled
    # directions -- check WHY: is some pair (i,j) forced ci=cj by EVERY
    # vector in the null space (a proof of impossibility, not a search gap)?
    forced_pairs = []
    for i in range(L):
        for j in range(i + 1, L):
            if all(all((v[i * k + e] - v[j * k + e]) % p == 0 for e in range(k))
                  for v in basis):
                forced_pairs.append((i, j))
    return dim, None, None, None, forced_pairs


def sweep_reconstruction(primes, agree_sets, n=16, k=8):
    print("\n" + "=" * 92)
    print("PART B: LINEAR-ALGEBRA RECONSTRUCTION of the p=17 pattern at every p")
    print("=" * 92)
    print(f"  agreement-set sizes: {[len(a) for a in agree_sets]}   "
          f"pairwise intersection sizes: "
          + ", ".join(f"|A{i}∩A{j}|={len(agree_sets[i] & agree_sets[j])}"
                      for i in range(4) for j in range(i + 1, 4)))
    results = {}
    for p in primes:
        gen = order_n_generator(p, n)
        pts = domain(gen, n, p)
        dim, f, members, agrs, forced_pairs = try_construct(agree_sets, pts, n, k, p)
        constructible = f is not None
        if constructible:
            msg = f"CONSTRUCTIBLE (explicit witness found, agreements={agrs})"
        elif dim == 0:
            msg = "dim=0: pattern rigid, impossible at any field"
        elif forced_pairs is not None and len(forced_pairs) == len(agree_sets) * (len(agree_sets) - 1) // 2:
            msg = ("PROVEN IMPOSSIBLE: EVERY vector in the nullspace forces "
                  "ALL 4 codewords identical (c_i=c_j for every pair, "
                  "verified across the full basis, not a search gap)")
        elif forced_pairs:
            msg = f"dim>0, pairs {forced_pairs} forced equal across nullspace, no witness found"
        else:
            msg = "dim>0 but no clean distinct-codeword witness in 200+ random directions"
        print(f"  p={p:<5} nullspace dim={dim:<3} {msg}")
        results[p] = (dim, constructible)
    return results


# ============================================================
# PART C: TV-distance q-sweep for the KKH head word
# ============================================================

def sweep_tv(primes, n=16, k=8):
    print("\n" + "=" * 92)
    print("PART C: fold-with-random-gamma TV-distance q-sweep (KKH head word)")
    print("=" * 92)
    half, k2 = n // 2, k // 2
    for p in primes:
        rng = random.Random(20260728)
        gen = order_n_generator(p, n)
        pts = domain(gen, n, p)
        inv = make_inv(p)
        gen2 = pow(gen, 2, p)
        pts2 = domain(gen2, half, p)
        basis_half = exhaustive_basis(pts2, k2, p, inv)
        thresholds = list(range(k2, k2 + 5))

        n_random_baseline = 150
        baseline = {a: {} for a in thresholds}
        for _ in range(n_random_baseline):
            fw = random_word(half, p, rng)
            counts, _ = counts_and_max(basis_half, fw, p, k2, thresholds)
            for a in thresholds:
                baseline[a][counts[a]] = baseline[a].get(counts[a], 0) + 1

        f_head = antipodal_head_word(pts, k2, p)
        fe, fo = fold_even_odd(f_head, pts, half, p)
        folded = {a: {} for a in thresholds}
        for g in range(p):
            fg = fold_gamma(fe, fo, g, p)
            counts, _ = counts_and_max(basis_half, fg, p, k2, thresholds)
            for a in thresholds:
                folded[a][counts[a]] = folded[a].get(counts[a], 0) + 1

        tvs = {a: float(tv_distance(folded[a], baseline[a])) for a in thresholds}
        mean_tv = sum(tvs.values()) / len(tvs)
        print(f"  p={p:<5} gammas={p:<5} TV per a'={ {a: round(v,3) for a,v in tvs.items()} }  "
              f"mean_TV={mean_tv:.4f}")


# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    primes = [17, 97, 113, 193, 257, 337, 449, 577]
    for p in primes:
        assert is_prime(p) and (p - 1) % 16 == 0, p
    print(f"verified primes with 16 | p-1: {primes}")

    n, k = 16, 8
    pts17, f17, members17 = find_p17_witness(n, k, 17)
    agree_sets = agreement_sets(f17, members17, n)
    print(f"\np=17 witness reproduced: f={f17}")
    print(f"  4 codewords, agreement sizes {[len(a) for a in agree_sets]} "
          f"(all should be 11)")

    search_results = sweep_search(primes, n, k)
    recon_results = sweep_reconstruction(primes, agree_sets, n, k)
    sweep_tv([17, 97, 257], n, k)

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    for p in primes:
        a_max = search_results[p]
        dim, constructible = recon_results[p]
        print(f"  p={p:<5} a_triple_max={a_max:<4} (a_st20=10)   "
              f"pattern nullspace dim={dim:<3} constructible={constructible}")
    n_excess = sum(1 for p in primes if search_results[p] > 10)
    n_construct = sum(1 for p, (d, c) in recon_results.items() if c)
    print(f"\n{n_excess}/{len(primes)} primes show search-level excess "
          f"(a_triple_max>10); {n_construct}/{len(primes)} primes admit an "
          f"explicit reconstruction of the p=17 pattern.")
    print("If BOTH counts stay high across the sweep -> genuine mu_16 "
          "structure, persists as q grows, worth an n=32/64 sweep next.")
    print("If BOTH counts collapse to just p=17 (the full-group degenerate "
          "case) -> small-field/full-domain artifact, prize-safe, record dead.")


if __name__ == "__main__":
    main()
