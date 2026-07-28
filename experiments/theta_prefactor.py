#!/usr/bin/env python3
"""THE FALSIFIER FOR DEEP.md LAW CANDIDATE 1 (theta/prefactor program).

CLAIM TO TEST: sub-leading (prefactor) corrections to exact syndrome-fibre
counts on mu_n are governed by a local-CLT/theta-type law, not just the
leading exponent. Reuses experiments/o1_fibre_census.py's exact backtracking
machinery (incremental power-sum syndrome, no false negatives).

SETUP: for n in {16, 32}, two split primes each (97/113 for n=16, 97/193 for
n=32; both p = 1 mod n so mu_n embeds as a genuine order-n subgroup, not the
degenerate full-group case), compute EXACT fibre-size distributions for the
syndrome map E_q(M) = (p_1(M),...,p_q(M)) at several (m_bar, q), q running
from 1 (dense, large fibres, near-annealed regime) up to 7 (the crystalline
regime where o1_fibre_census.py found max fibre = 3, all coset-swap
witnesses). A SINGLE backtracking pass at q_max=7 gives every q<=7 for free:
the q-syndrome is just the length-q PREFIX of the q_max=7 syndrome, so
E_q(M) for q<q_max is a coarsening and its histogram is obtained by bucketing
on the prefix -- no extra enumeration needed.

THE COMPARISON (three levels, from loosest to sharpest):
  (a) ANNEALED / leading term: mean fibre = C(n,m_bar)/p^q exactly (trivial:
      total mass C(n,m_bar) spread over p^q cells). This is exponent-level
      and, per DEEP.md, cannot see the prefactor question at all.
  (b) NULL "balls-in-bins" / Poisson model: if the C(n,m_bar) subsets landed
      in the p^q cells as i.i.d. uniform draws (the maximal-genericity null,
      NOT yet the crystal), the expected number of syndromes with fibre >= k
      is p^q * P(Poisson(lambda) >= k), lambda = C(n,m_bar)/p^q (float,
      flagged). This is the sharpest "vacuous" prediction: if reality matches
      (b), local-CLT/theta structure is present only at the generic,
      information-free level DEEP.md's law candidate would need to beat.
  (c) STRUCTURED syndromes: explicit mu_E-coset-union configurations (E | n,
      E | m_bar) and the M=0/antipodal-symmetric configurations, looked up
      directly in the exact histogram. If their fibre EXCEEDS both (a) and
      (b) by orders of magnitude while random/unstructured syndromes track
      (b), the deviation is real and concentrated exactly where DEEP.md's
      theta story predicts (crystal/coset structure); if everything tracks
      (b), law candidate 1's theta program is vacuous at these scales.

Also computes the 4.83-bit analogue at n=16: the coset-family SIZE versus a
naive 2^(u-1)-type exponential baseline at the same radius, checking whether
the Stirling-prefactor gap (DEEP.md's UMIN.NOGO.COSET.CLASS) is already
visible at this tiny scale.

Exact integer/rational arithmetic for all OBSERVED quantities; floats
(flagged) only for the Poisson/Gaussian NULL-MODEL predictions, which are
comparison baselines, not measurements. House conventions.
KNOWN SCOPE BOUNDARY: the simultaneous multi-q design (one dict per q=1..7
alive at once, tuple-keyed) OOM-killed in practice at n=32, m_bar=9
(q=4..7 each carry up to C(32,9)=28M distinct syndromes; keeping 4+ such
dicts alive at once is too much). This script is canonical for n=16 and for
n=32 at small/moderate m_bar (m_bar<=4 here); for n=32 at large/dense m_bar
(m_bar=9), use the companion experiments/theta_prefactor_lean.py, which
reruns exactly the missing case with a memory-safe ONE-q-at-a-time,
Horner-int-keyed design (peak memory bounded by a single ~2GB dict, matching
o1_fibre_census.py's proven-safe approach) at a reduced q in {1,3,7} instead
of the full 1..7 sweep.

Run: python3 experiments/theta_prefactor.py
"""

import itertools
import math
import time
from fractions import Fraction
from math import comb, factorial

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


def block(gen: int, p: int, n: int, d: int, j: int):
    B = n // d
    return sorted((j + B * i) % n for i in range(d))


# ============================================================
# multi-q backtracking census (single pass gives every q <= q_max for free)
# ============================================================

def census_multi_q(pts, n: int, m_bar: int, q_max: int, p: int, keep_witnesses_at=None):
    """Returns hist[q'] = {tuple(syndrome[:q']): count} for q'=1..q_max, plus
    (if keep_witnesses_at is a q' value) exact bitmask witnesses at that q'
    (int for a single witness, list for >=2, matching o1_fibre_census.py)."""
    hist = {qq: {} for qq in range(1, q_max + 1)}
    witnesses = {} if keep_witnesses_at else None
    cur = [0] * q_max
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == m_bar:
            for qq in range(1, q_max + 1):
                key = tuple(cur[:qq])
                h = hist[qq]
                h[key] = h.get(key, 0) + 1
            if witnesses is not None:
                key = tuple(cur[:keep_witnesses_at])
                bm = 0
                for i in chosen:
                    bm |= (1 << i)
                existing = witnesses.get(key)
                if existing is None:
                    witnesses[key] = bm
                elif isinstance(existing, int):
                    witnesses[key] = [existing, bm]
                else:
                    existing.append(bm)
            return
        need = m_bar - depth
        for i in range(start, n - need + 1):
            row = pts[i]
            for r in range(q_max):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q_max):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    return hist, witnesses


def eval_syndrome(idx_set, pow_table, q, p):
    s = [0] * q
    for i in idx_set:
        row = pow_table[i]
        for r in range(q):
            s[r] = (s[r] + row[r]) % p
    return tuple(s)


# ============================================================
# null model: balls-in-bins / Poisson tail (float, flagged)
# ============================================================

def poisson_expected_at_least_k(total_bins, lam, k):
    """p^q * P(Poisson(lam) >= k), float. Uses the complement of the CDF;
    stable for the tiny-lambda regime this script needs (k small, lam tiny
    or lam large -- for lam large uses a normal tail as a cheap check)."""
    if lam <= 0:
        return 0.0
    if lam < 30:
        # direct Poisson tail
        s = 0.0
        term = math.exp(-lam)
        for i in range(k):
            s += term
            term *= lam / (i + 1)
        p_ge_k = max(0.0, 1.0 - s)
    else:
        # normal approx, continuity-corrected
        z = (k - 0.5 - lam) / math.sqrt(lam)
        p_ge_k = 0.5 * math.erfc(z / math.sqrt(2))
    return total_bins * p_ge_k


def mean_nonzero_null(total_bins, lam):
    """E[value | value>=1] under Poisson(lam): lam/(1-e^{-lam})."""
    if lam <= 0:
        return 0.0
    denom = -math.expm1(-lam)
    return lam / denom if denom > 0 else float("nan")


# ============================================================
# analysis driver
# ============================================================

def analyze(n, p, gen, m_bar, q_max, structured_checks, label):
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q_max + 1)) for x in pts]
    t0 = time.time()
    hist, witnesses = census_multi_q(pow_table, n, m_bar, q_max, p, keep_witnesses_at=q_max)
    dt = time.time() - t0
    total = comb(n, m_bar)

    print(f"\n--- {label}: n={n} p={p} m_bar={m_bar} q_max={q_max}  "
          f"C({n},{m_bar})={total:,}  census time={dt:.1f}s ---")
    hdr = (f"{'q':>3}{'annealed':>14}{'#nonzero':>12}{'max_fibre':>10}"
          f"{'mean_nz':>12}{'pref_max':>10}{'pref_mnz':>10}"
          f"{'null_E[#>=max]':>18}{'null_mean_nz':>16}{'excess_x':>12}")
    print(hdr)
    results = {}
    for qq in range(1, q_max + 1):
        h = hist[qq]
        nz = len(h)
        maxf = max(h.values())
        annealed = Fraction(total, p ** qq)
        mean_nz = Fraction(total, nz)
        pref_max = float(maxf) / float(annealed)
        pref_mnz = float(mean_nz) / float(annealed)
        lam = float(annealed)
        total_bins = p ** qq
        null_e_at_max = poisson_expected_at_least_k(total_bins, lam, maxf)
        null_mnz = mean_nonzero_null(total_bins, lam)
        excess = (null_e_at_max and 1.0 / null_e_at_max) if null_e_at_max > 0 else float("inf")
        # excess_x = how many times MORE (or fewer) syndromes hit >=maxf than
        # the null predicts (observed count at exactly the max is >=1 by
        # definition; compare 1 to null_e_at_max)
        observed_at_max = sum(1 for v in h.values() if v == maxf)
        excess_x = (observed_at_max / null_e_at_max) if null_e_at_max > 1e-300 else float("inf")
        print(f"{qq:>3}{float(annealed):>14.4g}{nz:>12,}{maxf:>10}"
              f"{float(mean_nz):>12.4g}{pref_max:>10.3f}{pref_mnz:>10.3f}"
              f"{null_e_at_max:>18.4g}{null_mnz:>16.4g}{excess_x:>12.3g}")
        results[qq] = dict(annealed=annealed, nz=nz, maxf=maxf, mean_nz=mean_nz,
                           pref_max=pref_max, pref_mnz=pref_mnz,
                           null_e_at_max=null_e_at_max, null_mnz=null_mnz,
                           excess_x=excess_x, hist=h)

    # structured syndromes: look up their fibre directly in hist[qq]
    print(f"  structured-syndrome check (fibre at E_q of named configurations):")
    for name, idx_set in structured_checks:
        for qq in (min(3, q_max), q_max):
            key = eval_syndrome(idx_set, pow_table, qq, p)
            fib = hist[qq].get(key, 0)
            lam = float(Fraction(total, p ** qq))
            print(f"    [{name}] q={qq}: fibre={fib}  (annealed={lam:.4g}, "
                  f"z~(fibre-annealed)/sqrt(annealed)={((fib - lam) / max(lam, 1e-9) ** 0.5):.2f})")

    # max-fibre witness shape at q_max (crystalline regime)
    maxf_qmax = results[q_max]["maxf"]
    if maxf_qmax >= 2:
        max_keys = [k for k, v in witnesses.items()
                   if (v if isinstance(v, int) else len(v)) == maxf_qmax]
        print(f"  {len(max_keys)} syndromes attain max fibre {maxf_qmax} at q={q_max}; "
              f"sample witness member sets:")
        for key in max_keys[:2]:
            v = witnesses[key]
            members = v if isinstance(v, list) else [v]
            for bm in members:
                print(f"    {sorted(i for i in range(n) if bm & (1 << i))}")
    return results


def divisors(n):
    """ALL divisors of n, not just prime factors (factor() gives the prime
    support only -- e.g. factor(16)={2}, missing E=4,8 which are exactly the
    interesting coset sizes; this bug meant the original run's
    structured-syndrome table never tested the mu_4/mu_8-coset configurations
    that turned out to be the actual extreme witnesses, found instead only by
    the separate max-fibre auto-detection scan)."""
    return sorted(d for d in range(1, n + 1) if n % d == 0)


def make_structured_checks(gen, p, n, m_bar):
    checks = []
    # mu_E-coset unions (E | n, E | m_bar): m_bar/E full blocks
    for E in divisors(n):
        if n % E != 0 or m_bar % E != 0:
            continue
        blocks_needed = m_bar // E
        block_count = n // E
        if blocks_needed > block_count or blocks_needed == 0:
            continue
        idx = set()
        for j in range(blocks_needed):
            idx.update(block(gen, p, n, E, j))
        if len(idx) == m_bar:
            checks.append((f"mu_{E}-coset-union x{blocks_needed}", sorted(idx)))
    # the zero/identity-heavy set: first m_bar points by exponent
    checks.append(("first-m_bar-by-exponent", list(range(m_bar))))
    # antipodal-symmetric (if m_bar even, n even): m_bar/2 pairs {i,i+n/2}
    if m_bar % 2 == 0 and m_bar // 2 <= n // 2:
        idx = []
        for i in range(m_bar // 2):
            idx += [i, i + n // 2]
        checks.append(("antipodal-symmetric", sorted(idx)))
    return checks


# ============================================================
# the 4.83-bit analogue at n=16
# ============================================================

def stirling_gap_check():
    print("\n" + "=" * 92)
    print("4.83-BIT ANALOGUE AT n=16 (DEEP.md's UMIN.NOGO.COSET.CLASS, scaled down)")
    print("=" * 92)
    print("Coset-family size C(u-1,t) vs the naive exponential baseline 2^(u-1) at")
    print("the same radius (t=u/2, rho=1/2), for u = n/c ranging over the divisors")
    print("of n=16 (c the block size, t=k/c=u/2 at rate 1/2, k=n/2):")
    n = 16
    k = n // 2
    hdr = f"{'c':>4}{'u=n/c':>7}{'t=u/2':>7}{'C(u-1,t) exact':>16}{'log2 exact':>12}" \
          f"{'2^(u-1)':>12}{'log2(2^(u-1))':>15}{'gap (bits)':>12}{'Stirling predict':>18}"
    print(hdr)
    for c in sorted(factor(n) | {1, n}):
        if n % c != 0:
            continue
        u = n // c
        if u < 2 or u % 2 != 0:
            continue
        t = u // 2
        if t > u - 1:
            continue
        exact = comb(u - 1, t)
        log2_exact = math.log2(exact) if exact > 0 else float("-inf")
        naive = 2 ** (u - 1)
        log2_naive = u - 1
        gap = log2_naive - log2_exact
        # Stirling prediction for the central-binomial-type gap:
        # C(u-1, u/2) ~ 2^(u-1) / sqrt(pi*(u-1)/2) roughly (central term of a
        # binomial-ish coefficient) -- predicted gap = 0.5*log2(pi*u/2)
        stirling_predict = 0.5 * math.log2(math.pi * u / 2) if u > 0 else float("nan")
        print(f"{c:>4}{u:>7}{t:>7}{exact:>16,}{log2_exact:>12.4f}"
              f"{naive:>12,}{log2_naive:>15}{gap:>12.4f}{stirling_predict:>18.4f}")
    print("\nAt the true prize scale (u~2^8, UMIN.NOGO.COSET.CLASS) the gap is")
    print("reported as 4.83 bits = 0.5*log2(64*pi)+1; the table above checks")
    print("whether the SAME functional form (~0.5*log2(u) growth, Stirling-shaped,")
    print("not a fixed additive exponent-level constant) is already visible at u<=8.")


# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()

    # ---------------- n = 16, primes 97, 113 ----------------
    print("=" * 92)
    print("n = 16 (primes 97, 113 -- both p = 1 mod 16, genuine order-16 subgroups)")
    print("=" * 92)
    for p in (97, 113):
        assert is_prime(p) and (p - 1) % 16 == 0
        gen = order_n_generator(p, 16)
        for m_bar in (4, 8):
            checks = make_structured_checks(gen, p, 16, m_bar)
            analyze(16, p, gen, m_bar, 7, checks, f"n=16 p={p}")

    # ---------------- n = 32, primes 97, 193 ----------------
    print("\n" + "=" * 92)
    print("n = 32 (primes 97, 193 -- both p = 1 mod 32, genuine order-32 subgroups)")
    print("=" * 92)
    for p in (97, 193):
        assert is_prime(p) and (p - 1) % 32 == 0
        gen = order_n_generator(p, 32)
        for m_bar in (4, 9):
            checks = make_structured_checks(gen, p, 32, m_bar)
            analyze(32, p, gen, m_bar, 7, checks, f"n=32 p={p}")

    stirling_gap_check()

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    print("Read 'excess_x' in each table: excess_x >> 1 at a given (n,p,m_bar,q)")
    print("means the observed max-fibre count is that many times MORE common than")
    print("the generic i.i.d.-uniform (balls-in-bins) null predicts -- law")
    print("candidate 1's theta program is REAL there, not vacuous. excess_x ~ 1")
    print("means the crystal adds nothing beyond generic statistical fluctuation")
    print("at that (n,p,m_bar,q) -- vacuous there. Read the structured-syndrome")
    print("z-scores: large |z| for coset-union configurations and O(1) for the")
    print("'first-m_bar-by-exponent' non-structured control confirms the excess")
    print("concentrates exactly where DEEP.md predicts (crystal/coset structure),")
    print("not generically. See the final report for the per-regime reading.")


if __name__ == "__main__":
    main()
