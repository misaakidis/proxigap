#!/usr/bin/env python3
"""THE RUNG-2 REFUTATION ENGINE (Proxigap/Domain/ROUTES.md sec R2.9,
committed c17c439). Corrected target j = ceil(n'/3) - 1 (E = n'-3j >= 1,
DEFAULT = rung 2 HOLDS, a violation is the surprise).

DECISION PROCEDURE (exact, an iff at every step -- see R2.9 for the proof):
rung-2 fails at pairwise-disjoint D1,D2,D3 (subsets of mu_n', |Di|=j) iff the
`(3j-n'/2) x 3(2j-n'/2)` matrix M(D1,D2,D3) -- columns X^e*sigma_Di, e=0..d-1,
d=2j-n'/2 -- is rank-deficient (fails to have full column rank 3d). Every
kernel element automatically has all three R_i != 0 (non-degeneracy is
automatic, R2.9 sec 4), so a rank drop IS a genuine rung-2 violation, no side
conditions.

TWO independent per-pattern tests are implemented and cross-validated on a
sample: (1) the RANK test above (primary engine, used throughout); (2) the
EEA/continued-fraction test (R2.9's "does A/sigma_D2 have a partial quotient
of degree >= j-2d+1 straddling j/2") -- a genuinely different computation
that must agree with (1) on every sampled pattern, or there's a bug.

MOD-P SCREEN: work over F_p, p = 1 (mod n'), mu_n' <-> the order-n' subgroup
of F_p^*. A char-0 rank drop forces a rank drop mod EVERY p (elementary
divisor theory), so mod-p screening has NO FALSE NEGATIVES; a mod-p hit can
be a false POSITIVE from p being "too small" for this particular pattern
(the p=17-style full-group artifact the q-sweep characterised) -- every
reported hit is checked at a SECOND (and if it survives, a third/fourth)
independent prime before being taken seriously.

SCOPE (n'=32 complete enumeration is 10-40 core-days per R2.9 -- far beyond
one session): n'=16 COMPLETE; n'=32 LATTICE STRATA (mu_2-coset-union
patterns) COMPLETE, plus general random sampling for a bounded time budget
(honestly falling short of the spec's 10^7-10^8 target given pure-Python
throughput -- reported rate makes the shortfall explicit); n'=128 STRUCTURED
STRATA ONLY (mu_2-coset unions, cyclic D2=gD1/D3=g^2D1 triples, exponent
intervals) plus bounded random sampling, matching R2.9's own "impossible,
partial only" scoping for n'=128 (and a fortiori for anything past it).

Exact modular arithmetic throughout; no floats. House conventions.
Run: python3 experiments/rung2_engine.py
"""

import itertools
import random
import time
from math import comb

# ============================================================
# exact GF(p) primitives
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


def domain(gen: int, m: int, p: int):
    return [pow(gen, i, p) for i in range(m)]


# ============================================================
# the per-pattern test: matrix rank (primary)
# ============================================================

def sigma_coeffs(idx_set, pts, p):
    """coefficients (low-to-high) of prod_{i in idx_set} (X - pts[i])."""
    poly = [1]
    for i in idx_set:
        x = pts[i]
        newp = [0] * (len(poly) + 1)
        for e, c in enumerate(poly):
            newp[e] = (newp[e] - x * c) % p
            newp[e + 1] = (newp[e + 1] + c) % p
        poly = newp
    return poly


def rank_modp(M, p, ncols):
    A = [row[:] for row in M]
    nrows = len(A)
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
                f = A[i][c]
                A[i] = [(A[i][t] - f * A[r][t]) % p for t in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def rank_test(D1, D2, D3, pts, p, j, half_np):
    """True iff RUNG-2 VIOLATION (M rank-deficient)."""
    d = 2 * j - half_np
    R = 3 * j - half_np
    C = 3 * d
    sigmas = [sigma_coeffs(D, pts, p) for D in (D1, D2, D3)]
    M = [[0] * C for _ in range(R)]
    for bi, sig in enumerate(sigmas):
        for e in range(d):
            col = bi * d + e
            for t, c in enumerate(sig):
                row = e + t
                if row < R:
                    M[row][col] = c
    rk = rank_modp(M, p, C)
    return rk < C, rk, C


# ============================================================
# cross-check: EEA / continued-fraction test
# ============================================================

def p_deg(poly):
    d = -1
    for i, c in enumerate(poly):
        if c != 0:
            d = i
    return d


def p_trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def p_divmod(a, b, p):
    a = a[:]
    db = p_deg(b)
    inv_lead = pow(b[db], p - 2, p)
    q = [0] * max(1, len(a) - db)
    while p_deg(a) >= db and p_deg(a) >= 0:
        da = p_deg(a)
        coeff = a[da] * inv_lead % p
        shift = da - db
        q[shift] = (q[shift] + coeff) % p
        for i, bc in enumerate(b):
            a[shift + i] = (a[shift + i] - coeff * bc) % p
        p_trim(a)
    return p_trim(q), p_trim(a)


def p_mulmod(a, b, mod, p):
    res = [0] * (len(a) + len(b) - 1)
    for i, ac in enumerate(a):
        if ac == 0:
            continue
        for j, bc in enumerate(b):
            res[i + j] = (res[i + j] + ac * bc) % p
    _, rem = p_divmod(res, mod, p)
    return rem


def p_inverse_mod(a, mod, p):
    """a^{-1} mod `mod` via extended Euclid on F_p[X]."""
    old_r, r = mod[:], a[:]
    old_s, s = [0], [1]
    while p_deg(r) >= 0:
        q, rem = p_divmod(old_r, r, p)
        old_r, r = r, rem
        new_s = p_trim([0] * max(len(old_s), len(q) + len(s) - 1))
        qs = p_mulmod_plain(q, s, p)
        for i in range(max(len(old_s), len(qs))):
            oi = old_s[i] if i < len(old_s) else 0
            qi = qs[i] if i < len(qs) else 0
            if i < len(new_s):
                new_s[i] = (oi - qi) % p
        old_s, s = s, p_trim(new_s)
    if p_deg(old_r) != 0:
        return None  # gcd != 1
    invc = pow(old_r[0], p - 2, p)
    return p_trim([(c * invc) % p for c in old_s])


def p_mulmod_plain(a, b, p):
    if p_deg(a) < 0 or p_deg(b) < 0:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, ac in enumerate(a):
        for j, bc in enumerate(b):
            res[i + j] = (res[i + j] + ac * bc) % p
    return p_trim(res)


def eea_test(D1, D2, D3, pts, p, j, half_np):
    """True iff violation, via R2.9's continued-fraction/partial-quotient
    criterion: does the EEA on (sigma_D2, A) hit a step with
    deg(r_{i-1}) > j-d and deg(r_i) < d, A = -sigma_D3 * sigma_D1^{-1} mod sigma_D2."""
    d = 2 * j - half_np
    s1 = sigma_coeffs(D1, pts, p)
    s2 = sigma_coeffs(D2, pts, p)
    s3 = sigma_coeffs(D3, pts, p)
    inv1 = p_inverse_mod(s1, s2, p)
    if inv1 is None:
        return None  # gcd(sigma_D1,sigma_D2) != 1 -- shouldn't happen if disjoint
    A = p_mulmod([(-c) % p for c in s3], inv1, s2, p)
    r_prev, r_cur = s2[:], A[:]
    while p_deg(r_cur) >= 0:
        dprev, dcur = p_deg(r_prev), p_deg(r_cur)
        if dprev > j - d and dcur < d:
            return True
        _, rem = p_divmod(r_prev, r_cur, p)
        r_prev, r_cur = r_cur, rem
    return False


# ============================================================
# pattern generation: translation + S3 symmetry reduction
# ============================================================

def disjoint_triples(n_atoms, j_atoms):
    """Pairwise-disjoint (D1,D2,D3), each a j_atoms-subset of range(n_atoms),
    reduced by: (a) TRANSLATION (WLOG atom 0 in D1 -- complete, since every
    orbit has a translate with 0 in D1); (b) S3 (WLOG D1 < D2 < D3 as sorted
    tuples -- complete, the rank test is symmetric in the three indices)."""
    others = list(range(1, n_atoms))
    for rest1 in itertools.combinations(others, j_atoms - 1):
        D1 = (0,) + rest1
        remaining1 = [a for a in range(n_atoms) if a not in D1]
        for D2 in itertools.combinations(remaining1, j_atoms):
            if D2 <= D1:
                continue
            remaining2 = [a for a in remaining1 if a not in D2]
            for D3 in itertools.combinations(remaining2, j_atoms):
                if D3 <= D2:
                    continue
                yield D1, D2, D3


def atoms_to_points(D_atoms, block_size):
    """Expand a set of 'atom' indices (blocks of `block_size` consecutive
    exponents) into the actual point-index set."""
    out = []
    for a in D_atoms:
        out.extend(range(a * block_size, a * block_size + block_size))
    return out


# ============================================================
# two-prime screening driver
# ============================================================

def screen(D1, D2, D3, pts_by_p, primes, j, half_np, extra_primes=()):
    """rank_test at primes[0]; if hit, confirm at primes[1]; if it survives
    both, escalate to extra_primes (3rd/4th) for stronger confidence."""
    hit0, rk0, C = rank_test(D1, D2, D3, pts_by_p[primes[0]], primes[0], j, half_np)
    if not hit0:
        return False, None
    hit1, rk1, _ = rank_test(D1, D2, D3, pts_by_p[primes[1]], primes[1], j, half_np)
    if not hit1:
        return True, {"survives": False, "p0": primes[0], "p1": primes[1],
                      "rk0": rk0, "rk1": rk1, "C": C}
    confirmations = [primes[0], primes[1]]
    for p in extra_primes:
        hit_e, rk_e, _ = rank_test(D1, D2, D3, pts_by_p[p], p, j, half_np)
        if hit_e:
            confirmations.append(p)
    return True, {"survives": True, "confirmed_at": confirmations, "rk0": rk0,
                  "rk1": rk1, "C": C}


# ============================================================
# PART (0): cross-check rank_test vs eea_test on a sample
# ============================================================

def crosscheck(n_np, j, primes, n_sample=60):
    half_np = n_np // 2
    p = primes[0]
    gen = order_n_generator(p, n_np)
    pts = domain(gen, n_np, p)
    rng = random.Random(1234 + n_np)
    mism = 0
    tested = 0
    for _ in range(n_sample):
        idx = list(range(n_np))
        rng.shuffle(idx)
        D1, D2, D3 = idx[:j], idx[j:2 * j], idx[2 * j:3 * j]
        r_hit, _, _ = rank_test(D1, D2, D3, pts, p, j, half_np)
        e_hit = eea_test(D1, D2, D3, pts, p, j, half_np)
        tested += 1
        if e_hit is not None and e_hit != r_hit:
            mism += 1
    return tested, mism


# ============================================================
# PART A: n'=16 COMPLETE
# ============================================================

def part_A():
    print("=" * 92)
    print("PART A: n'=16, j=5 (E=1) -- COMPLETE enumeration")
    print("=" * 92)
    n_np, j = 16, 5
    half_np = n_np // 2
    primes = [17, 97]
    for p in primes:
        assert is_prime(p) and (p - 1) % n_np == 0

    tested, mism = crosscheck(n_np, j, primes)
    print(f"  rank-test vs EEA-test cross-check: {tested} random patterns, "
          f"{mism} mismatches ({'OK, tests agree' if mism == 0 else 'MISMATCH -- bug'})")

    pts_by_p = {p: domain(order_n_generator(p, n_np), n_np, p) for p in primes}
    t0 = time.time()
    n_tested = 0
    hits = []
    for D1, D2, D3 in disjoint_triples(n_np, j):
        n_tested += 1
        hit, info = screen(D1, D2, D3, pts_by_p, primes, j, half_np)
        if hit:
            hits.append((D1, D2, D3, info))
    dt = time.time() - t0
    print(f"  patterns tested (translation+S3 reduced): {n_tested:,}  "
          f"time={dt:.1f}s  rate={n_tested / dt:.0f} patterns/sec")
    print(f"  hits at p={primes[0]}: {len(hits)}")
    for D1, D2, D3, info in hits:
        print(f"    D1={D1} D2={D2} D3={D3}  {info}")
    survivors = [h for h in hits if h[3]["survives"]]
    print(f"  survive BOTH primes (p={primes[0]},{primes[1]}): {len(survivors)}")
    print(f"  CALIBRATION verdict: {'p=17 shows hit(s) that die at p=97, as the q-sweep predicted' if hits and not survivors else ('no hits at all at p=17 for this exact j=5/E=1 pattern family' if not hits else 'hits SURVIVE two primes -- escalate immediately')}")
    return n_tested, hits, survivors


# ============================================================
# PART B: n'=32, lattice strata (mu_2-coset unions) COMPLETE + sampling
# ============================================================

def part_B(time_budget_random=75):
    print("\n" + "=" * 92)
    print("PART B: n'=32, j=10 (E=2)")
    print("=" * 92)
    n_np, j = 32, 10
    half_np = n_np // 2
    primes = [97, 193]
    for p in primes:
        assert is_prime(p) and (p - 1) % n_np == 0
    pts_by_p = {p: domain(order_n_generator(p, n_np), n_np, p) for p in primes}

    tested, mism = crosscheck(n_np, j, primes)
    print(f"  rank-test vs EEA-test cross-check: {tested} patterns, {mism} mismatches")

    # --- lattice stratum: mu_2-coset unions (16 blocks of size 2, j/2=5 blocks
    # per D_i, E=2 leftover block matches E=2 exactly) -- COMPLETE ---
    print("\n  lattice stratum: mu_2-coset-union D_i (16 blocks, 5 blocks each, "
        "translation+S3 reduced):")
    t0 = time.time()
    n_lat = 0
    lat_hits = []
    for A1, A2, A3 in disjoint_triples(16, 5):
        D1 = atoms_to_points(A1, 2)
        D2 = atoms_to_points(A2, 2)
        D3 = atoms_to_points(A3, 2)
        n_lat += 1
        hit, info = screen(D1, D2, D3, pts_by_p, primes, j, half_np)
        if hit:
            lat_hits.append((A1, A2, A3, info))
    dt = time.time() - t0
    print(f"    patterns tested: {n_lat:,}  time={dt:.1f}s  "
          f"rate={n_lat / dt:.0f} patterns/sec")
    print(f"    hits: {len(lat_hits)}   "
          f"survive both primes: {sum(1 for h in lat_hits if h[3]['survives'])}")
    for A1, A2, A3, info in lat_hits:
        print(f"      blocks D1={A1} D2={A2} D3={A3}  {info}")

    # --- general random sampling, time-bounded ---
    print(f"\n  general random sampling (target time budget {time_budget_random}s):")
    rng = random.Random(20260728)
    t0 = time.time()
    n_rand = 0
    rand_hits = []
    idx_pool = list(range(n_np))
    while time.time() - t0 < time_budget_random:
        rng.shuffle(idx_pool)
        D1, D2, D3 = idx_pool[:j], idx_pool[j:2 * j], idx_pool[2 * j:3 * j]
        n_rand += 1
        hit, rk0, C = rank_test(D1, D2, D3, pts_by_p[primes[0]], primes[0], j, half_np)
        if hit:
            hit1, rk1, _ = rank_test(D1, D2, D3, pts_by_p[primes[1]], primes[1], j, half_np)
            rand_hits.append((list(D1), list(D2), list(D3), hit1))
    dt = time.time() - t0
    print(f"    patterns sampled: {n_rand:,}  time={dt:.1f}s  "
          f"rate={n_rand / dt:.0f} patterns/sec  "
          f"(spec target 10^7-10^8; pure-Python shortfall reported honestly)")
    print(f"    hits at p={primes[0]}: {len(rand_hits)}  "
          f"survive p={primes[1]} too: {sum(1 for h in rand_hits if h[3])}")
    for D1, D2, D3, surv in rand_hits:
        print(f"      D1={D1} D2={D2} D3={D3}  survives_p1={surv}")

    return n_lat, lat_hits, n_rand, rand_hits


# ============================================================
# PART C: n'=128, structured strata only + bounded sampling
# ============================================================

def part_C(time_budget_random=75):
    print("\n" + "=" * 92)
    print("PART C: n'=128, j=42 (E=2) -- structured strata + bounded sampling")
    print("=" * 92)
    n_np, j = 128, 42
    half_np = n_np // 2
    primes = [257, 641]
    for p in primes:
        assert is_prime(p) and (p - 1) % n_np == 0
    pts_by_p = {p: domain(order_n_generator(p, n_np), n_np, p) for p in primes}

    tested, mism = crosscheck(n_np, j, primes, n_sample=20)
    print(f"  rank-test vs EEA-test cross-check: {tested} patterns, {mism} mismatches")

    all_hits = []

    # --- (a) cyclic triples: D1 an interval or a coset-union, D2=D1+c, D3=D1+2c
    print("\n  (a) cyclic triples D2=D1+c, D3=D1+2c (D1 = intervals and "
        "mu_2-coset-unions):")
    d1_candidates = []
    d1_candidates.append(("interval[0,42)", list(range(42))))
    rng0 = random.Random(7)
    blocks64 = list(range(64))
    for trial in range(5):
        rng0.shuffle(blocks64)
        A1 = sorted(blocks64[:21])
        d1_candidates.append((f"coset-union#{trial}", atoms_to_points(A1, 2)))
    n_cyc = 0
    cyc_hits = []
    for label, D1 in d1_candidates:
        for c in range(1, n_np):
            D2 = sorted((x + c) % n_np for x in D1)
            D3 = sorted((x + 2 * c) % n_np for x in D1)
            s1, s2, s3 = set(D1), set(D2), set(D3)
            if len(s1) != j or len(s2) != j or len(s3) != j:
                continue
            if s1 & s2 or s1 & s3 or s2 & s3:
                continue
            n_cyc += 1
            hit, info = screen(D1, D2, D3, pts_by_p, primes, j, half_np)
            if hit:
                cyc_hits.append((label, c, D1, D2, D3, info))
    print(f"    valid disjoint cyclic patterns tested: {n_cyc:,}   hits: {len(cyc_hits)}")
    for label, c, D1, D2, D3, info in cyc_hits:
        print(f"      [{label}] c={c}  {info}")
    all_hits += [("cyclic", h) for h in cyc_hits]

    # --- (b) mu_2-coset-union sample (not exhaustive -- C(64,21) is
    # astronomically too large; random sample within the stratum)
    print("\n  (b) mu_2-coset-union D_i, RANDOM SAMPLE within the stratum "
        "(C(64,21) full enumeration is infeasible, matching R2.9's own "
        "'impossible, partial only' scoping for n'=128):")
    rng = random.Random(20260728)
    t0 = time.time()
    n_coset = 0
    coset_hits = []
    blocks_pool = list(range(64))
    while time.time() - t0 < time_budget_random / 2:
        rng.shuffle(blocks_pool)
        A1, A2, A3 = blocks_pool[:21], blocks_pool[21:42], blocks_pool[42:63]
        D1, D2, D3 = atoms_to_points(A1, 2), atoms_to_points(A2, 2), atoms_to_points(A3, 2)
        n_coset += 1
        hit, rk0, C = rank_test(D1, D2, D3, pts_by_p[primes[0]], primes[0], j, half_np)
        if hit:
            hit1, rk1, _ = rank_test(D1, D2, D3, pts_by_p[primes[1]], primes[1], j, half_np)
            coset_hits.append((A1, A2, A3, hit1))
    dt = time.time() - t0
    print(f"    sampled: {n_coset:,}  time={dt:.1f}s  rate={n_coset / dt:.0f}/sec  "
          f"hits at p0: {len(coset_hits)}  survive p1: {sum(1 for h in coset_hits if h[3])}")
    all_hits += [("coset-sample", h) for h in coset_hits]

    # --- (c) exponent-interval patterns: three disjoint contiguous blocks ---
    print("\n  (c) exponent-interval patterns (three contiguous arcs of length 42):")
    n_int = 0
    int_hits = []
    for start2 in range(42, n_np - 42):        # D1=[0,42), D2=[start2,start2+42)
        D2 = [x % n_np for x in range(start2, start2 + 42)]
        if set(D2) & set(range(42)):
            continue
        remaining = sorted(set(range(n_np)) - set(range(42)) - set(D2))
        if len(remaining) < 42:
            continue
        D3 = remaining[:42]
        n_int += 1
        hit, info = screen(list(range(42)), D2, D3, pts_by_p, primes, j, half_np)
        if hit:
            int_hits.append((start2, D2, D3, info))
    print(f"    interval patterns tested: {n_int:,}  hits: {len(int_hits)}")
    all_hits += [("interval", h) for h in int_hits]

    # --- (d) general random sampling, time-bounded ---
    print(f"\n  (d) general random sampling (target time budget "
          f"{time_budget_random / 2:.0f}s):")
    rng2 = random.Random(2026072899)
    t0 = time.time()
    n_gen = 0
    gen_hits = []
    idx_pool = list(range(n_np))
    while time.time() - t0 < time_budget_random / 2:
        rng2.shuffle(idx_pool)
        D1, D2, D3 = idx_pool[:j], idx_pool[j:2 * j], idx_pool[2 * j:3 * j]
        n_gen += 1
        hit, rk0, C = rank_test(D1, D2, D3, pts_by_p[primes[0]], primes[0], j, half_np)
        if hit:
            hit1, rk1, _ = rank_test(D1, D2, D3, pts_by_p[primes[1]], primes[1], j, half_np)
            gen_hits.append((list(D1), list(D2), list(D3), hit1))
    dt = time.time() - t0
    print(f"    sampled: {n_gen:,}  time={dt:.1f}s  rate={n_gen / dt:.0f}/sec  "
        f"(spec target 10^6-10^7)  hits at p0: {len(gen_hits)}  "
        f"survive p1: {sum(1 for h in gen_hits if h[3])}")
    all_hits += [("random", h) for h in gen_hits]

    return n_cyc, n_coset, n_int, n_gen, all_hits


# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()

    nA, hitsA, survA = part_A()
    n_lat, lat_hits, n_rand, rand_hits = part_B()
    n_cyc, n_coset, n_int, n_gen, hits_C = part_C()

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    print(f"n'=16 COMPLETE: {nA:,} patterns, {len(hitsA)} hits at p=17, "
          f"{len(survA)} survive a second prime.")
    print(f"n'=32 lattice (mu_2-coset unions) COMPLETE: {n_lat:,} patterns, "
          f"{len(lat_hits)} hits, {sum(1 for h in lat_hits if h[3]['survives'])} survive.")
    print(f"n'=32 general sampling: {n_rand:,} patterns (spec target 10^7-10^8), "
          f"{len(rand_hits)} hits at p0, "
          f"{sum(1 for h in rand_hits if h[3])} survive p1.")
    print(f"n'=128 structured strata: {n_cyc:,} cyclic + {n_coset:,} coset-sample + "
          f"{n_int:,} interval + {n_gen:,} general random "
          f"(spec target 10^6-10^7 for the random part), "
          f"{len(hits_C)} total hits across all strata.")

    any_survivor = (len(survA) > 0
                    or any(h[3]["survives"] for h in lat_hits)
                    or any(h[3] for h in rand_hits)
                    or len(hits_C) > 0)
    print()
    if not any_survivor:
        print("NO double-confirmed hit anywhere tested. Consistent with the "
              "q-sweep's finding: the only known rung-2 excess lives at the "
              "p=17 full-group degeneracy and is provably unrealizable one "
              "prime later. DEFAULT (rung 2 holds) stands at every stratum "
              "and scale tested here; this is a REFUTATION engine -- clean "
              "runs prove nothing upward past n'=128, only n'=16 is complete "
              "in the fullest sense and even that only refutes, it does not "
              "prove the prize radius.")
    else:
        print("*** AT LEAST ONE HIT SURVIVED TWO PRIMES -- MAJOR FINDING, "
              "FLAG FOR EXACT Z[zeta] VERIFICATION IMMEDIATELY ***")


if __name__ == "__main__":
    main()
