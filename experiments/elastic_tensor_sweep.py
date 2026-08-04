#!/usr/bin/env python3
"""THE ELASTIC-TENSOR SWEEP -- the band's cross-response to two-axis deformation.

Commissioned from notes/riemann_roch_band_elasticity.md section 2 (the band's three
deformation axes: eps strain, q constraint-count, p field; all banked measurements sweep
ONE axis at fixed others).  This instrument measures the collision-census SURFACE under
TWO axes at once.

  SURFACE ONE   N(eps, q)   at fixed (n, t, p)
  SURFACE TWO   N(eps, p)   at fixed (n, t, q)

THE NULL EXPECTATION, PRE-REGISTERED BEFORE ANY NUMBER WAS PRODUCED (the brief's own
words): NO COUPLING -- the surfaces factor, eps_c is independent of q and of p, because
the three deformations act on different structures.  A measured coupling would be news;
a measured null prices the elastic lens honestly.  Either outcome is the result.

THE TWO PRE-REGISTERED QUESTIONS
  Q1  is eps_c (the strain at which the count crashes) CONSTANT in q, or does it move?
  Q2  does the eps-RESPONSE (decay shape / per-step exponent toward the crash) change as
      p grows toward the threshold regime (the regime where the k=0 count is itself ~0)?

--------------------------------------------------------------------------------------
DEFINITIONS -- every object is ported, none is new
--------------------------------------------------------------------------------------
THE eps-FAMILY (ported verbatim from experiments/eps_fine_sweep.py, #163, which itself
imports experiments/epsilon_biased_census.py, #62):  D_k = mu_n with EXACTLY k of its n
positions swapped for uniformly random elements of F_p^* \\ mu_n, |D_k| = n throughout.
eps = k/n, and #163's load-bearing mid-task correction is respected here: eps enters ONLY
through the integer k, so k is the independent variable and the resolution comes from
many SEEDS per k, never from a finer eps grid.  k = 0 is mu_n exactly (deterministic,
one seed suffices); k = n is a uniformly random n-subset of F_p^* \\ mu_n -- i.e. THE
MATCHED NULL IS THE FAR ENDPOINT OF THE DEFORMATION FAMILY ITSELF, not a separate
construction.

THE CENSUS AND THE CLASSIFIER (ported from experiments/r159_level_valuation_signature.py
via experiments/pcut_and_values.py, validated below against the published counts
168 block / 4520 sporadic at n=16, t=6, q=2, p=97):  bucket every t-subset M of the INDEX
set {0..n-1} by its q-row syndrome (sum_{i in M} D_k[i]^j mod p, j = 1..q); every pair
inside a bucket is a COLLIDING PAIR; its difference is delta = 1_A - 1_B on the indices;
the pair is BLOCK if period(delta, n) < n and SPORADIC otherwise.  Here period() is
replaced by an exact bitmask equivalent (rotation-invariance under n/r for each prime
r | n), verified pair-for-pair against R159's own period() in validation V2.

WHAT THE CLASSIFIER MEANS OFF mu_n, STATED PLAINLY.  The block/sporadic label is a
property of the INDEX difference vector delta, not of the deformed point values: BLOCK
means "delta is a pattern that vanishes identically on mu_n" (at 2-power n, period < n
is exactly sigma-invariance, which is exactly char-0 vanishing of row 1 -- R159 B3).  On
a deformed domain that label therefore reads "this collision is carried by a residual
block pattern of the underlying indexing"; it is NOT a claim that the deformed domain has
char-0 structure.  At n = 12 (not a 2-power) period < n is NOT equivalent to char-0
vanishing (Lam-Leung at N = 12 admits weight-3 cube-root relations too), so the n = 12
cells are reported as a caveated secondary, never as the headline.

--------------------------------------------------------------------------------------
READOUTS -- fixed in advance, computed identically at every cell
--------------------------------------------------------------------------------------
  R1  N_block(k), N_spor(k): counts of colliding pairs by class.  EXACT for a given
      domain (integer census, exact modular arithmetic); the domain is SAMPLED for k > 0,
      so the tabulated mean/sd over seeds is SAMPLED.  k = 0 is EXACT (deterministic).
  R2  NULL: the k = n endpoint, S_null seeds -> mean mu0, sd sigma0, max.  SAMPLED.
  R3  EXCESS(k) = mean N_spor(k) - mu0.  The sporadic count does NOT decay to zero -- a
      random domain still collides -- so the honest elastic observable is the excess over
      the matched null, not the raw count.
  R4  eps_c^spor = min{ k/n : mean N_spor(k') <= mu0 + 2 sigma0 for every k' >= k in the
      ladder }.  SAMPLED.
  R5  eps_c^block = min{ k/n : N_block = 0 for EVERY seed at every k' >= k }.  The count
      is an exact integer; the threshold is SAMPLED (it depends on the seed count).
  R6  eps_0^spor = min{ k/n : N_spor = 0 for every seed at every k' >= k }, or "--" when
      the null floor is nonzero and the raw count therefore never reaches 0.
  R7  RESPONSE EXPONENT: least-squares slope of ln EXCESS(k) against k over the regime
      EXCESS(k) >= max(1, 0.05 * EXCESS(0)); the reported per-step decay ratio is
      exp(slope).  SAMPLED (a fit to seed means).
  R8  SUPPORT SPECTRUM and the ANALYTIC SURVIVAL LAW.  A k = 0 pair P with difference
      support s_P survives the deformation whenever none of its s_P support positions is
      swapped, which has probability EXACTLY C(n - s_P, k) / C(n, k).  So
          predicted mean count(k) = sum_P C(n - s_P, k) / C(n, k)      [EXACT rational]
      up to accidental collisions created by the swap (rate ~ p^-q, absorbed in the null).
      This prediction is a function of (n, k) and the SUPPORT SPECTRUM ALONE -- it knows
      nothing about q or p except through that spectrum.  It is therefore the sharp form
      of the null expectation, and measuring the spectrum's q- and p-dependence is
      measuring the coupling itself.
  R9  THE EXACT HALF-DECAY STRAIN, which is the readout the two pre-registered questions
      are actually answered on.  eps_half = k_half / n where k_half solves
      sum_P C(n - s_P, k) / C(n, k) = (1/2) sum_P 1, linearly interpolated between the
      two bracketing integers.  It is computed from the k = 0 census and exact rational
      arithmetic ONLY -- NO SEEDS, NO SAMPLING -- so comparing eps_half across q or
      across p compares the deformation response with the Monte-Carlo noise removed.
      Reported for both channels, alongside mean support sbar (the single number the law
      depends on most), and corroborated against the measured curve by R1/R7.
      SIGNIFICANCE GATE: the sampled readouts R4 and R7 are computed only when the k = 0
      excess exceeds 3 standard errors of the null mean; otherwise the cell is reported
      as having no measurable excess to decay, which is itself the honest answer there.

VALIDATION IS RUN FIRST AND PRINTED FIRST (V1-V5); no surface is shown until it passes.

Exact arithmetic everywhere the quantity is exact: integer counts, modular power sums,
Fraction survival probabilities.  Floats appear only in seed means, sds and the log-linear
fit, and every such number is tagged SAMPLED in the tables.

  python3 experiments/elastic_tensor_sweep.py > experiments/elastic_tensor_sweep_out.txt
"""

import json
import math
import random
import sys
import time
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

sys.path.insert(0, "/home/user/proxigap")

from experiments.eps_fine_sweep import build_biased_domain_k          # noqa: E402
from experiments.epsilon_biased_census import (                        # noqa: E402
    census_histogram, summarize_histogram)
from experiments.pte_pair_census import is_prime                       # noqa: E402

MANIFEST = {"instrument": "elastic_tensor_sweep", "validation": {},
            "surface_one": [], "surface_two": [], "answers": {}}


# ============================================================ ported classifier pieces

def prim_root(p):
    """R159's primitive root."""
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def period(delta, n):
    """R159's period test, verbatim -- kept only as the reference for validation V2."""
    for d in sorted(x for x in range(1, n + 1) if n % x == 0):
        if all(delta[(x + d) % n] == delta[x] for x in range(n)):
            return d
    return n


def prime_factors(n):
    fs, d, m = [], 2, n
    while d * d <= m:
        if m % d == 0:
            fs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


def rot_divisors(n):
    """the maximal proper divisors n/r, r prime | n -- rotation invariance under any
    proper divisor implies invariance under one of these."""
    return [n // r for r in prime_factors(n)]


def make_is_block(n):
    rots = rot_divisors(n)
    full = (1 << n) - 1

    def is_block(a, b):
        for d in rots:
            if ((a << d) | (a >> (n - d))) & full == a and \
               ((b << d) | (b >> (n - d))) & full == b:
                return True
        return False
    return is_block


# ================================================================ the deformed census

def syndromes(domain, t, qmax, p):
    """[(index bitmask, q-row syndrome tuple)] over every t-subset of the INDEX set.
    Backtracking with partial sums: exact modular arithmetic, no floats."""
    n = len(domain)
    pw = [tuple(pow(x % p, j, p) for j in range(1, qmax + 1)) for x in domain]
    out = []
    rng_q = range(qmax)

    def rec(start, depth, cur, mask):
        if depth == t:
            out.append((mask, tuple(cur)))
            return
        need = t - depth
        for i in range(start, n - need + 1):
            r = pw[i]
            rec(i + 1, depth + 1,
                [(cur[j] + r[j]) % p for j in rng_q], mask | (1 << i))

    rec(0, 0, [0] * qmax, 0)
    assert len(out) == comb(n, t)
    return out


def classify_by_q(syn, n, qs, is_block, want_support=False):
    """{q: (n_block, n_spor, support_counter_block, support_counter_spor)}."""
    res = {}
    for q in qs:
        buckets = defaultdict(list)
        for mask, s in syn:
            buckets[s[:q]].append(mask)
        nb = ns = 0
        sb, ss = defaultdict(int), defaultdict(int)
        for mem in buckets.values():
            L = len(mem)
            if L < 2:
                continue
            for i in range(L):
                mi = mem[i]
                for j in range(i + 1, L):
                    mj = mem[j]
                    a = mi & ~mj
                    b = mj & ~mi
                    if is_block(a, b):
                        nb += 1
                        if want_support:
                            sb[bin(a).count("1") + bin(b).count("1")] += 1
                    else:
                        ns += 1
                        if want_support:
                            ss[bin(a).count("1") + bin(b).count("1")] += 1
        res[q] = (nb, ns, dict(sb), dict(ss))
    return res


def cell_counts(n, t, p, k, seed, qs, is_block, want_support=False):
    domain, _ = build_biased_domain_k(n, p, k, seed)
    syn = syndromes(domain, t, max(qs), p)
    return classify_by_q(syn, n, qs, is_block, want_support)


# ==================================================================== small utilities

def mean(xs):
    return sum(xs) / len(xs)


def sd(xs):
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return (sum((x - m) ** 2 for x in xs) / len(xs)) ** 0.5


def survival(n, s, k):
    """EXACT probability that none of s marked positions is among k swapped ones."""
    if k > n - s:
        return Fraction(0)
    return Fraction(comb(n - s, k), comb(n, k))


def predicted(n, support_counter, k):
    """sum over k=0 pairs of the exact survival probability -- the analytic response."""
    tot = Fraction(0)
    for s, c in support_counter.items():
        tot += c * survival(n, s, k)
    return tot


def mean_support(support_counter):
    tot = sum(support_counter.values())
    if not tot:
        return None
    return sum(s * c for s, c in support_counter.items()) / tot


def eps_half(n, support_counter):
    """EXACT (unsampled) half-decay strain of the analytic survival law: the k where the
    predicted surviving count first falls to half its k=0 value, linearly interpolated.
    Depends only on the k=0 support spectrum -- no seeds anywhere."""
    n0 = Fraction(sum(support_counter.values()))
    if n0 == 0:
        return None
    half = n0 / 2
    prev_k, prev_v = 0, n0
    for k in range(1, n + 1):
        v = predicted(n, support_counter, k)
        if v <= half:
            if prev_v == v:
                return prev_k / n
            frac = (prev_v - half) / (prev_v - v)
            return (prev_k + float(frac)) / n
        prev_k, prev_v = k, v
    return None


def loglinear_slope(ks, ys):
    """least squares ln y = a + b k; returns (b, exp(b), npoints) or (None, None, m)."""
    pts = [(k, math.log(y)) for k, y in zip(ks, ys) if y > 0]
    if len(pts) < 2:
        return None, None, len(pts)
    mx = mean([a for a, _ in pts])
    my = mean([b for _, b in pts])
    den = sum((a - mx) ** 2 for a, _ in pts)
    if den == 0:
        return None, None, len(pts)
    b = sum((a - mx) * (c - my) for a, c in pts) / den
    return b, math.exp(b), len(pts)


def banner(s, ch="="):
    print(ch * 86)
    print(s)
    print(ch * 86)


# ===================================================================================
# VALIDATION
# ===================================================================================

def r159_counts(n, t, q, p):
    """R159's own protocol, written out independently of the bitmask machinery."""
    z = pow(prim_root(p), (p - 1) // n, p)
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        fib[tuple(sum(pow(z, (j * x) % n, p) for x in M) % p
                  for j in range(1, q + 1))].append(M)
    nb = ns = 0
    deltas = []
    for mem in fib.values():
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                A, B = set(mem[i]), set(mem[j])
                delta = [(1 if x in A else 0) - (1 if x in B else 0) for x in range(n)]
                deltas.append(delta)
                if period(delta, n) < n:
                    nb += 1
                else:
                    ns += 1
    return nb, ns, deltas


def validate():
    ok = True
    banner("V. VALIDATION -- run and printed before any surface")

    # ---- V1: the published classifier counts
    print("V1. THE CLASSIFIER PORT against the published counts (the brief's gate:")
    print("    168 block / 4520 sporadic at n=16, t=6, q=2, p=97).")
    v1 = []
    for (n, t, q, p, exp_b, exp_s) in ((16, 6, 2, 97, 168, 4520),
                                       (16, 4, 2, 97, 6, 216)):
        isb = make_is_block(n)
        syn = syndromes([pow(pow(prim_root(p), (p - 1) // n, p), i, p) for i in range(n)],
                        t, q, p)
        nb, ns, _, _ = classify_by_q(syn, n, [q], isb)[q]
        good = (nb, ns) == (exp_b, exp_s)
        ok &= good
        print(f"    n={n} t={t} q={q} p={p}: measured {nb} block / {ns} sporadic "
              f"(total {nb+ns}); published {exp_b} / {exp_s} -> "
              f"{'AGREE' if good else 'DISAGREE'}")
        v1.append(dict(n=n, t=t, q=q, p=p, block=nb, sporadic=ns,
                       published=[exp_b, exp_s], agree=good))
    print("    (the n=16,t=4,q=2,p=97 line is R159 B2's 222 colliding pairs in all,")
    print("     6 of them block -- an independent second gate on the same port.)")
    print()

    # ---- V2: bitmask classifier == R159's period()
    print("V2. THE BITMASK CLASSIFIER IS R159's period() TEST, pair for pair.")
    n, t, q, p = 16, 6, 2, 97
    nb_ref, ns_ref, deltas = r159_counts(n, t, q, p)
    isb = make_is_block(n)
    dis = 0
    for delta in deltas:
        a = sum(1 << x for x in range(n) if delta[x] == 1)
        b = sum(1 << x for x in range(n) if delta[x] == -1)
        if is_block_ref(delta, n) != isb(a, b):
            dis += 1
    good = (dis == 0 and (nb_ref, ns_ref) == (168, 4520))
    ok &= good
    print(f"    n={n} t={t} q={q} p={p}: {len(deltas)} colliding pairs; R159's period() "
          f"gives {nb_ref} block / {ns_ref} sporadic; disagreements with the bitmask "
          f"rotation test: {dis} -> {'AGREE' if good else 'DISAGREE'}")
    print()

    # ---- V3: the deformed census at k=0 is the mu_n census
    print("V3. THE DEFORMED CENSUS AT k=0 IS THE UNDEFORMED CENSUS.  The eps-family")
    print("    builds mu_n from order_n_generator(); R159 builds it from prim_root().")
    print("    These differ by an index automorphism i -> c*i, which preserves both the")
    print("    collision structure and periodicity -- so the counts must be identical.")
    v3 = []
    for (n, t, q, p) in ((16, 6, 2, 97), (16, 4, 2, 193), (16, 8, 3, 97)):
        isb = make_is_block(n)
        nb0, ns0, _, _ = cell_counts(n, t, p, 0, 1, [q], isb)[q]
        nbr, nsr, _ = r159_counts(n, t, q, p)
        good = (nb0, ns0) == (nbr, nsr)
        ok &= good
        print(f"    n={n} t={t} q={q} p={p}: eps-family k=0 gives {nb0}/{ns0}; "
              f"R159 protocol gives {nbr}/{nsr} -> {'AGREE' if good else 'DISAGREE'}")
        v3.append(dict(n=n, t=t, q=q, p=p, eps_family=[nb0, ns0], r159=[nbr, nsr],
                       agree=good))
    print()

    # ---- V4: reproduce banked eps-sweep points (#163) with the banked machinery
    print("V4. THE BANKED eps-SWEEP POINTS (#163, results_eps_fine_sweep.json),")
    print("    reproduced by calling #163's OWN harness -- same domain builder, same")
    print("    census_histogram, same summarize_histogram, same seeds.")
    v4 = []
    for (n, q, t, p, k, seeds, exp_lam, exp_gap) in (
            (16, 3, 8, 97, 0, [1], 6, 3.8716394716394715),
            (16, 3, 8, 97, 1, [1, 2, 3, 4], 3, 0.0),
            (32, 3, 8, 449, 0, [1], 28, 17.781153513400454),
            (32, 3, 8, 449, 10, [1, 2], 5, 0.0)):
        for seed in seeds:
            t0 = time.time()
            dom, _ = build_biased_domain_k(n, p, k, seed)
            s = summarize_histogram(census_histogram(dom, t, q, p),
                                    comb(n // 4, t // 4))
            good = (s["lambda_max"] == exp_lam
                    and abs(s["gap_ratio"] - exp_gap) < 1e-12)
            ok &= good
            print(f"    n={n} q={q} t={t} p={p} k={k} seed={seed}: "
                  f"Lambda_max={s['lambda_max']} (banked {exp_lam}), "
                  f"gap_ratio={s['gap_ratio']:.12f} (banked {exp_gap:.12f}) -> "
                  f"{'AGREE' if good else 'DISAGREE'}  [{time.time()-t0:.1f}s]")
            v4.append(dict(n=n, q=q, t=t, p=p, k=k, seed=seed,
                           lambda_max=s["lambda_max"], gap_ratio=s["gap_ratio"],
                           banked=[exp_lam, exp_gap], agree=good))
    print("    (k=10 at n=32 is the brief's 'crash' point: #163's gap_ratio floor, i.e.")
    print("     the BLOCK-SCALE excess vanishing.  See the note -- the banked crash is a")
    print("     crash of the block spike, not of a sporadic count; this instrument")
    print("     measures the sporadic count directly and reports both channels.)")
    print()

    # ---- V5: the analytic survival law at k=0 and k=n
    print("V5. THE ANALYTIC SURVIVAL LAW's two exact endpoints: at k=0 it must return")
    print("    the k=0 count exactly, and at k=n it must return exactly 0.")
    n, t, q, p = 16, 6, 2, 97
    isb = make_is_block(n)
    res = cell_counts(n, t, p, 0, 1, [q], isb, want_support=True)[q]
    nb0, ns0, sb, ss = res
    pb0, ps0 = predicted(n, sb, 0), predicted(n, ss, 0)
    pbn, psn = predicted(n, sb, n), predicted(n, ss, n)
    good = (pb0 == nb0 and ps0 == ns0 and pbn == 0 and psn == 0)
    ok &= good
    print(f"    n={n} t={t} q={q} p={p}: predicted(k=0) = {pb0} block / {ps0} sporadic "
          f"vs measured {nb0} / {ns0}; predicted(k=n) = {pbn} / {psn} -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print(f"    support spectrum at k=0, BLOCK    : {dict(sorted(sb.items()))}")
    print(f"    support spectrum at k=0, SPORADIC : {dict(sorted(ss.items()))}")
    print()

    MANIFEST["validation"] = dict(v1=v1, v3=v3, v4=v4, all_passed=bool(ok))
    banner(f"VALIDATION STATUS: {'ALL CHECKS PASS' if ok else '*** FAILURE ***'}")
    print()
    return ok


def is_block_ref(delta, n):
    return period(delta, n) < n


# ===================================================================================
# THE SWEEP ENGINE
# ===================================================================================

def k_ladder(n):
    if n <= 16:
        base = list(range(0, 9)) + [10, 12, 14, n]
    else:
        base = list(range(0, 9)) + [10, 12, 16, 24, n]
    return sorted(set(x for x in base if x <= n))


def run_grid(n, t, p, qs, seeds, label):
    """-> {q: {k: dict(...)}} plus the k=0 support spectra."""
    isb = make_is_block(n)
    ks = k_ladder(n)
    data = {q: {} for q in qs}
    spectra = {}
    t0 = time.time()
    for k in ks:
        # k=0 is deterministic (one seed suffices, and its counts are EXACT); the k=n
        # MATCHED NULL carries every excess in the run, so it gets twice the seeds.
        sds = [1] if k == 0 else list(range(1, (2 * seeds if k == n else seeds) + 1))
        per_q = {q: {"b": [], "s": []} for q in qs}
        for seed in sds:
            r = cell_counts(n, t, p, k, seed, qs, isb, want_support=(k == 0))
            for q in qs:
                nb, ns, sb, ss = r[q]
                per_q[q]["b"].append(nb)
                per_q[q]["s"].append(ns)
                if k == 0:
                    spectra[q] = (sb, ss)
        for q in qs:
            bs, ss_ = per_q[q]["b"], per_q[q]["s"]
            data[q][k] = dict(k=k, eps=k / n, seeds=len(sds),
                              block_mean=mean(bs), block_sd=sd(bs),
                              block_max=max(bs), block_min=min(bs),
                              spor_mean=mean(ss_), spor_sd=sd(ss_),
                              spor_max=max(ss_), spor_min=min(ss_))
    print(f"    [{label}] grid done in {time.time()-t0:.1f}s "
          f"({len(ks)} k-values x up to {seeds} seeds x {len(qs)} q-values)")
    return data, spectra, ks


def analyse(n, series, ks, spectrum):
    """series = {k: row}.  Returns the pre-registered readouts for one (cell, q)."""
    null = series[n]
    S = null["seeds"]
    mu0, s0 = null["spor_mean"], null["spor_sd"]
    bmu0, bs0 = null["block_mean"], null["block_sd"]
    band = mu0 + 2 * s0
    bband = bmu0 + 2 * bs0
    sem = s0 / (S ** 0.5) if S else 0.0
    bsem = bs0 / (S ** 0.5) if S else 0.0

    exc0 = series[0]["spor_mean"] - mu0
    bexc0 = series[0]["block_mean"] - bmu0
    sig = (exc0 > 3 * sem) if sem > 0 else (exc0 > 0)
    bsig = (bexc0 > 3 * bsem) if bsem > 0 else (bexc0 > 0)

    def first_below(key, thr):
        for i, k in enumerate(ks):
            if all(series[kk][key] <= thr + 1e-12 for kk in ks[i:]):
                return k
        return None

    # R4 / R5 (null-band thresholds, robust to the accidental floor)
    eps_c_spor = first_below("spor_mean", band) if sig else None
    eps_c_block = first_below("block_mean", bband) if bsig else None
    # first total extinction of the block channel across seeds (exact at that k)
    eps_x_block = None
    for k in ks:
        if series[k]["block_max"] == 0 and series[0]["block_mean"] > 0:
            eps_x_block = k
            break
    # R6
    eps_0_spor = None
    for i, k in enumerate(ks):
        if all(series[kk]["spor_max"] == 0 for kk in ks[i:]):
            eps_0_spor = k
            break
    # R7 (gated on significance)
    slope = ratio = None
    npts = 0
    if sig:
        fit_ks, fit_ys = [], []
        for k in ks:
            e = series[k]["spor_mean"] - mu0
            if e >= max(2 * sem, 0.05 * exc0) and e > 0:
                fit_ks.append(k)
                fit_ys.append(e)
        slope, ratio, npts = loglinear_slope(fit_ks, fit_ys)
    # R8 / R9
    sb, ss = spectrum
    pred = {k: (float(predicted(n, sb, k)), float(predicted(n, ss, k))) for k in ks}
    # block-channel residual against the analytic law.  Two regimes, because the law is
    # an EXPECTATION and the realised counts are heavy-tailed at large strain: block
    # supports are unions of antipodal pairs, so once fewer than the required number of
    # antipodal pairs survives intact the WHOLE class dies at once in that seed.  The
    # early regime (law still within 10x of its k=0 value) is where a seed mean is a
    # usable estimator; the full regime is reported too, and its deviation is dominated
    # by that heavy tail plus the accidental block floor.
    resid = resid_all = None
    p0 = pred[0][0]
    for k in ks:
        pb = pred[k][0]
        if pb >= 5.0:
            r = abs(series[k]["block_mean"] - pb) / pb
            resid_all = r if resid_all is None else max(resid_all, r)
            if p0 and pb >= 0.1 * p0:
                resid = r if resid is None else max(resid, r)
    return dict(null_mean=mu0, null_sd=s0, null_sem=sem, null_max=null["spor_max"],
                band=band, null_block_mean=bmu0, null_block_sd=bs0, band_block=bband,
                excess0=exc0, excess0_sigmas=(exc0 / sem if sem > 0 else float("inf")),
                significant=sig, block_excess0=bexc0, block_significant=bsig,
                eps_c_spor=eps_c_spor, eps_c_block=eps_c_block,
                eps_x_block=eps_x_block, eps_0_spor=eps_0_spor,
                slope=slope, ratio=ratio, fit_points=npts,
                predicted=pred, support_block=sb, support_spor=ss,
                sbar_block=mean_support(sb), sbar_spor=mean_support(ss),
                eps_half_block=eps_half(n, sb), eps_half_spor=eps_half(n, ss),
                block_law_resid=resid, block_law_resid_all=resid_all,
                block_k1_measured=series[ks[1]]["block_mean"] if len(ks) > 1 else None,
                block_k1_law=pred[ks[1]][0] if len(ks) > 1 else None)


def print_series(n, series, ks, an, indent="      "):
    print(f"{indent}{'k':>3} {'eps':>7} {'sd':>4} "
          f"{'N_block':>9} {'law':>9} {'N_spor':>10} {'+-':>8} {'law':>10} "
          f"{'excess':>10} {'exc/exc0':>9} {'law/law0':>9}")
    e0 = an["excess0"]
    l0 = an["predicted"][0][1]
    for k in ks:
        r = series[k]
        pb, ps = an["predicted"][k]
        exc = r["spor_mean"] - an["null_mean"]
        ne = f"{exc/e0:>9.3f}" if (e0 > 0 and an["significant"]) else f"{'--':>9}"
        nl = f"{ps/l0:>9.3f}" if l0 > 0 else f"{'--':>9}"
        tag = "  <- mu_n (EXACT)" if k == 0 else ("  <- MATCHED NULL" if k == n else "")
        print(f"{indent}{k:>3} {k/n:>7.4f} {r['seeds']:>4} "
              f"{r['block_mean']:>9.2f} {pb:>9.2f} "
              f"{r['spor_mean']:>10.2f} {r['spor_sd']:>8.2f} {ps:>10.2f} "
              f"{exc:>10.2f} {ne} {nl}{tag}")


def print_readouts(n, an, indent="      "):
    print(f"{indent}EXACT (k=0 census + exact rational survival law; no seeds):")
    print(f"{indent}  mean support sbar   BLOCK {fmt_num(an['sbar_block'])}   "
          f"SPORADIC {fmt_num(an['sbar_spor'])}")
    print(f"{indent}  eps_half (analytic half-decay strain)   "
          f"BLOCK {fmt_num(an['eps_half_block'])}   "
          f"SPORADIC {fmt_num(an['eps_half_spor'])}")
    print(f"{indent}  support spectrum  BLOCK {dict(sorted(an['support_block'].items()))}")
    print(f"{indent}  support spectrum  SPOR  {dict(sorted(an['support_spor'].items()))}")
    print(f"{indent}SAMPLED (seed means against the matched null at k=n):")
    print(f"{indent}  sporadic excess at eps=0 = {an['excess0']:.2f} "
          f"= {an['excess0_sigmas']:.1f} SEM of the null -> "
          f"{'SIGNIFICANT' if an['significant'] else 'NOT SIGNIFICANT (nothing to decay)'}")
    print(f"{indent}  eps_c^block (block mean inside null+2sd, onward) = "
          f"{fmt_eps(n, an['eps_c_block'])}")
    print(f"{indent}  eps_x^block (first k with block count 0 at EVERY seed) = "
          f"{fmt_eps(n, an['eps_x_block'])}")
    print(f"{indent}  eps_c^spor  (sporadic mean inside null+2sd, onward) = "
          f"{fmt_eps(n, an['eps_c_spor'])}")
    print(f"{indent}  eps_0^spor  (sporadic count exactly 0 at every seed) = "
          f"{fmt_eps(n, an['eps_0_spor'])}")
    if an["ratio"]:
        print(f"{indent}  response fit ln EXCESS ~ a + b k over {an['fit_points']} "
              f"points: b = {an['slope']:.4f}, per-step ratio = {an['ratio']:.4f}")
    else:
        print(f"{indent}  response fit: not computed "
              f"({'no significant excess' if not an['significant'] else 'too few usable points'})")
    if an["block_k1_law"]:
        print(f"{indent}  block channel vs the analytic law at k=1: measured "
              f"{an['block_k1_measured']:.2f} vs law {an['block_k1_law']:.2f}")
    if an["block_law_resid"] is not None:
        print(f"{indent}  block channel vs the analytic law: max relative deviation "
              f"{an['block_law_resid']*100:.1f}% in the EARLY regime (law >= 5 and "
              f">= 10% of law(0)); {an['block_law_resid_all']*100:.1f}% over all k with "
              f"law >= 5 -- the late-k gap is the heavy tail plus the accidental floor")


def fmt_eps(n, k):
    return "--" if k is None else f"{k/n:.4f} (k={k})"


def fmt_num(x, w=6, d=4):
    return "--" if x is None else f"{x:.{d}f}"


def fmt_ratio(r):
    return "--" if not r else f"{r:.4f}"


# ===================================================================================
# SURFACE ONE -- eps x q
# ===================================================================================

def surface_one():
    banner("1. SURFACE ONE -- N(eps, q):  the strain x constraint-count grid")
    print("PRE-REGISTERED QUESTION 1: is eps_c CONSTANT in q, or does it move?")
    print("PRE-REGISTERED NULL: constant -- the surfaces factor.")
    print()
    print("q-REACH IS A HARD FEASIBILITY LIMIT AND IT IS DERIVED, NOT CHOSEN.  A cell's")
    print("collision count is at MOST ~ C(C(n,t),2) / p^q, so the largest conceivably")
    print("informative q is q* ~ 2 ln C(n,t) / ln p, while the q=2 pair-classification")
    print("cost is ~ C(n,t)^2 / p^2.  Reach and cost are the same quantity: every cell")
    print("with a wide q-range is a cell whose q=2 corner is expensive.  The Prony edge")
    print("q = 2t is NOT reachable at any exhaustive cell here and is stated as")
    print("undelivered, not approximated.")
    print()
    print("A SECOND FEASIBILITY FACT, MEASURED HERE AND NOT ANTICIPATED: the q-axis kills")
    print("sporadics far faster than p-dilution predicts.  At n=16 the sporadic count is")
    print("nonzero at q=2 and EXACTLY ZERO at q=3 -- 4520 -> 0 at (16,6,97) where naive")
    print("dilution predicts ~47 -- so the brief's requested n=16 cells carry only ONE")
    print("informative q in the sporadic channel.  Cells with a genuinely wide sporadic")
    print("q-range had to be found; they are listed below as the Q1 workhorses, and the")
    print("brief's n=16 cells are still delivered in full.")
    print()
    print("A THIRD FACT ABOUT THE READOUT, MEASURED AND STATED BEFORE THE TABLES: the")
    print("analytic survival law is an EXPECTATION, and at large strain the realised")
    print("block counts are HEAVY-TAILED, not concentrated.  A block difference is")
    print("supported on a union of antipodal index pairs, so a block pair survives only")
    print("if EVERY antipodal pair in its support is left intact; once a seed leaves")
    print("fewer intact antipodal pairs than the class needs, the whole class dies at")
    print("once in that seed.  Concretely at (32,6,97) k=16: the law's expectation is")
    print("25.7 surviving block pairs, and six seeds all return exactly 0 -- both are")
    print("correct, because the distribution is 'usually 0, occasionally many'.  So the")
    print("law is compared to the seed means in an EARLY regime (where the mean is a")
    print("usable estimator) and the full-range deviation is reported separately.")
    print()
    cells = [
        # (n, t, p, qs, seeds, tier)
        (16, 4, 97, [2, 3, 4], 24, "PRIMARY, brief-requested (2-power n)"),
        (16, 4, 193, [2, 3, 4], 24, "PRIMARY, brief-requested (2-power n)"),
        (16, 6, 97, [2, 3, 4], 24, "PRIMARY, brief-requested (2-power n)"),
        (16, 6, 193, [2, 3, 4], 24, "PRIMARY, brief-requested (2-power n)"),
        (16, 8, 97, [2, 3, 4, 5], 24, "PRIMARY, brief-requested (2-power n)"),
        (16, 8, 193, [2, 3, 4, 5], 24, "PRIMARY, brief-requested (2-power n)"),
        (32, 4, 97, [2, 3, 4], 16, "PRIMARY (n=32: #163's own n; 2 informative q)"),
        (32, 4, 193, [2, 3, 4], 16, "PRIMARY (n=32; 2 informative q)"),
        (32, 5, 97, [2, 3, 4], 8, "PRIMARY WORKHORSE (n=32; 3 informative q)"),
        (32, 5, 193, [2, 3, 4], 8, "PRIMARY (n=32; 3 informative q)"),
        (32, 6, 97, [3, 4, 5], 6, "PRIMARY (n=32; q=2 corner infeasible, see limits)"),
        (24, 6, 73, [2, 3, 4], 8, "SECONDARY, non-2-power n -- see the caveat"),
        (24, 6, 97, [2, 3, 4], 8, "SECONDARY, non-2-power n -- see the caveat"),
        (20, 6, 61, [2, 3, 4], 16, "SECONDARY, non-2-power n -- see the caveat"),
        (12, 4, 37, [2, 3], 24, "SECONDARY, non-2-power n -- see the caveat"),
        (12, 6, 37, [2, 3, 4], 24, "SECONDARY, non-2-power n -- see the caveat"),
    ]
    summary = []
    for (n, t, p, qs, seeds, tier) in cells:
        assert is_prime(p) and (p - 1) % n == 0
        print("-" * 86)
        print(f"CELL n={n} t={t} p={p}   [{tier}]   C(n,t)={comb(n,t)}   "
              f"q = {qs}   seeds/k = {seeds}   ladder = {k_ladder(n)}")
        print("-" * 86)
        data, spectra, ks = run_grid(n, t, p, qs, seeds, f"n{n} t{t} p{p}")
        rows = []
        for q in qs:
            an = analyse(n, data[q], ks, spectra[q])
            print(f"  q = {q}:  k=0 EXACT counts "
                  f"{data[q][0]['block_mean']:.0f} block / "
                  f"{data[q][0]['spor_mean']:.0f} sporadic;  matched null (k={n}) "
                  f"{an['null_mean']:.2f} +- {an['null_sd']:.2f} sporadic  [SAMPLED]")
            print_series(n, data[q], ks, an)
            print_readouts(n, an)
            print()
            rows.append(dict(q=q, **{kk: an[kk] for kk in
                                     ("null_mean", "null_sd", "excess0",
                                      "excess0_sigmas", "significant", "eps_c_spor",
                                      "eps_c_block", "eps_x_block", "eps_0_spor",
                                      "slope", "ratio", "sbar_block", "sbar_spor",
                                      "eps_half_block", "eps_half_spor",
                                      "block_law_resid")},
                             n0_block=data[q][0]["block_mean"],
                             n0_spor=data[q][0]["spor_mean"],
                             block_law_resid_all=an["block_law_resid_all"],
                             support_block=an["support_block"],
                             support_spor=an["support_spor"]))
        print(f"  eps_c(q) SUMMARY for n={n} t={t} p={p} "
              f"-- the Q1 comparison at this cell:")
        print(f"      {'q':>3} {'N_spor(0)':>10} {'N_blk(0)':>9} {'null':>9} "
              f"{'sbar_blk':>9} {'epsHalf_blk':>12} {'sbar_spor':>10} "
              f"{'epsHalf_spor':>13} | {'eps_c^blk':>13} {'eps_c^spor':>13} "
              f"{'ratio/step':>11}")
        for r in rows:
            print(f"      {r['q']:>3} {r['n0_spor']:>10.0f} {r['n0_block']:>9.0f} "
                  f"{r['null_mean']:>9.2f} "
                  f"{fmt_num(r['sbar_block']):>9} {fmt_num(r['eps_half_block']):>12} "
                  f"{fmt_num(r['sbar_spor']):>10} {fmt_num(r['eps_half_spor']):>13} | "
                  f"{fmt_eps(n, r['eps_c_block']):>13} "
                  f"{fmt_eps(n, r['eps_c_spor']):>13} "
                  f"{fmt_ratio(r['ratio']):>11}")
        print("      (epsHalf columns are EXACT -- computed from the k=0 census and the")
        print("       exact survival law, no seeds; the eps_c columns are SAMPLED.)")
        print()
        summary.append(dict(n=n, t=t, p=p, tier=tier, rows=rows,
                            series={q: data[q] for q in qs}, ks=ks))
        MANIFEST["surface_one"].append(dict(
            n=n, t=t, p=p, tier=tier,
            rows=[{kk: (vv if not isinstance(vv, dict) else
                        {str(a): b for a, b in vv.items()}) for kk, vv in r.items()}
                  for r in rows]))
    return summary


# ===================================================================================
# SURFACE TWO -- eps x p
# ===================================================================================

def surface_two():
    banner("2. SURFACE TWO -- N(eps, p):  the strain x field grid")
    print("PRE-REGISTERED QUESTION 2: does the eps-RESPONSE (decay shape / per-step")
    print("exponent toward the crash) change as p grows toward the threshold regime?")
    print("PRE-REGISTERED NULL: it does not -- the surfaces factor.")
    print()
    n, t, q = 16, 6, 2
    ps = [p for p in range(17, 7000) if p % n == 1 and is_prime(p)]
    # a ladder spanning small to as large as feasible, crossing the threshold where the
    # k=0 count itself falls to ~0 (expected ~ C(C(16,6),2)/p^2 -> O(1) near p ~ 5600)
    want = [97, 113, 193, 241, 337, 449, 577, 769, 977, 1153, 1601, 2113,
            3121, 4001, 4993, 6113]
    ps = [p for p in want if p in ps]
    print(f"FIXED CELL n={n} t={t} q={q}; C(n,t) = {comb(n,t)}; primes p = 1 mod {n}:")
    print(f"  {ps}")
    print(f"NOTE: p = 17 is EXCLUDED and the exclusion is structural, not a choice --")
    print(f"  at n=16, mu_16 = F_17^* exactly, so F_p^* \\ mu_n is EMPTY and the")
    print(f"  eps-family cannot deform the domain at all.  The smallest admissible")
    print(f"  deformable prime at n=16 is 97.")
    print(f"THRESHOLD SCALE: the annealed collision estimate C(C(16,6),2)/p^2 is "
          f"{comb(comb(16,6),2)/97**2:.0f} at p=97 and "
          f"{comb(comb(16,6),2)/6113**2:.2f} at p=6113 -- the ladder crosses the")
    print("  threshold regime by construction.")
    print()
    isb = make_is_block(n)
    seeds = 12
    out = []
    for p in ps:
        data, spectra, ks = run_grid(n, t, p, [q], seeds, f"p={p}")
        an = analyse(n, data[q], ks, spectra[q])
        print("-" * 86)
        print(f"p = {p}:  k=0 EXACT {data[q][0]['block_mean']:.0f} block / "
              f"{data[q][0]['spor_mean']:.0f} sporadic;  matched null "
              f"{an['null_mean']:.2f} +- {an['null_sd']:.2f}  [SAMPLED];  "
              f"excess(0) = {an['excess0']:.2f}")
        print_series(n, data[q], ks, an)
        print_readouts(n, an)
        print()
        out.append(dict(p=p, an=an, series=data[q], ks=ks))
        MANIFEST["surface_two"].append(dict(
            p=p, n=n, t=t, q=q,
            n0_block=data[q][0]["block_mean"], n0_spor=data[q][0]["spor_mean"],
            null_mean=an["null_mean"], null_sd=an["null_sd"], excess0=an["excess0"],
            excess0_sigmas=an["excess0_sigmas"], significant=an["significant"],
            sbar_block=an["sbar_block"], sbar_spor=an["sbar_spor"],
            eps_half_block=an["eps_half_block"], eps_half_spor=an["eps_half_spor"],
            eps_c_block=an["eps_c_block"], eps_c_spor=an["eps_c_spor"],
            eps_x_block=an["eps_x_block"],
            eps_0_spor=an["eps_0_spor"], slope=an["slope"], ratio=an["ratio"],
            block_law_resid=an["block_law_resid"],
            support_block={str(a): b for a, b in an["support_block"].items()},
            support_spor={str(a): b for a, b in an["support_spor"].items()}))
    print("-" * 86)
    print("RESPONSE CURVE PER p (the answer to Q2 in one table).  Top block: the MEASURED")
    print("normalised excess EXCESS(k)/EXCESS(0) [SAMPLED].  Bottom block: the EXACT")
    print("analytic survival law sum_P C(n-s_P,k)/C(n,k) normalised by its k=0 value")
    print("[EXACT].  If the eps-response is p-independent, every row of each block is the")
    print("same row.")
    print()
    ks = out[0]["ks"]
    print(f"      {'p':>6} {'N_spor(0)':>10} {'exc(0)':>9} {'sig?':>5} " +
          " ".join(f"k={k:<4}" for k in ks[:9]) + f" {'ratio':>7}")
    for o in out:
        e0 = o["an"]["excess0"]
        sig = o["an"]["significant"]
        cells = []
        for k in ks[:9]:
            e = o["series"][k]["spor_mean"] - o["an"]["null_mean"]
            cells.append(f"{(e/e0 if (e0 > 0 and sig) else float('nan')):>6.3f}")
        rr = fmt_ratio(o["an"]["ratio"])
        print(f"      {o['p']:>6} {o['series'][0]['spor_mean']:>10.0f} {e0:>9.1f} "
              f"{('yes' if sig else 'no'):>5} " + " ".join(cells) + f" {rr:>7}")
    print()
    print(f"      {'p':>6} {'sbar_spor':>10} {'epsHalf':>9} {'EXACT':>5} " +
          " ".join(f"k={k:<4}" for k in ks[:9]))
    for o in out:
        l0 = o["an"]["predicted"][0][1]
        cells = [f"{(o['an']['predicted'][k][1]/l0 if l0 else float('nan')):>6.3f}"
                 for k in ks[:9]]
        print(f"      {o['p']:>6} {fmt_num(o['an']['sbar_spor']):>10} "
              f"{fmt_num(o['an']['eps_half_spor']):>9} {'law':>5} " + " ".join(cells))
    print()
    print("BLOCK CHANNEL PER p (the same question on the channel that does crash to 0):")
    print(f"      {'p':>6} {'N_blk(0)':>9} {'sbar_blk':>9} {'epsHalf_blk':>12} " +
          " ".join(f"k={k:<4}" for k in ks[:9]))
    for o in out:
        l0 = o["an"]["predicted"][0][0]
        cells = [f"{(o['an']['predicted'][k][0]/l0 if l0 else float('nan')):>6.3f}"
                 for k in ks[:9]]
        print(f"      {o['p']:>6} {o['series'][0]['block_mean']:>9.0f} "
              f"{fmt_num(o['an']['sbar_block']):>9} "
              f"{fmt_num(o['an']['eps_half_block']):>12} " + " ".join(cells))
    print()
    return out


# ===================================================================================
# ANSWERS
# ===================================================================================

def answers(s1, s2):
    banner("3. THE TWO PRE-REGISTERED ANSWERS, STATED NEUTRALLY")

    print("Q1.  IS eps_c CONSTANT IN q?")
    print()
    print("The comparison is made on the EXACT readout first (eps_half, computed from the")
    print("k=0 census and exact rational survival -- no seeds, so no sampling noise can")
    print("manufacture or hide a shift), then corroborated on the SAMPLED thresholds.")
    print("Rows with N = 0 carry no eps_half and are shown as '--': at those (cell, q)")
    print("the count is already zero at zero strain, so there is no strain response to")
    print("have a critical value.")
    print()
    print(f"  {'cell':>18} {'q':>3} {'N_blk(0)':>9} {'sbarB':>7} {'epsHalfB':>9} "
          f"{'N_spor(0)':>10} {'sbarS':>7} {'epsHalfS':>9} | "
          f"{'eps_c^blk':>13} {'eps_c^spor':>13}")
    q1 = []
    for c in s1:
        n = c["n"]
        cellname = "n={} t={} p={}".format(n, c["t"], c["p"])
        for r in c["rows"]:
            print(f"  {cellname:>18} {r['q']:>3} {r['n0_block']:>9.0f} "
                  f"{fmt_num(r['sbar_block'], d=3):>7} "
                  f"{fmt_num(r['eps_half_block']):>9} "
                  f"{r['n0_spor']:>10.0f} {fmt_num(r['sbar_spor'], d=3):>7} "
                  f"{fmt_num(r['eps_half_spor']):>9} | "
                  f"{fmt_eps(n, r['eps_c_block']):>13} "
                  f"{fmt_eps(n, r['eps_c_spor']):>13}")
        hb = [r["eps_half_block"] for r in c["rows"] if r["eps_half_block"] is not None]
        hs = [r["eps_half_spor"] for r in c["rows"] if r["eps_half_spor"] is not None]
        vb = (max(hb) - min(hb)) if len(hb) > 1 else None
        vs = (max(hs) - min(hs)) if len(hs) > 1 else None
        print(f"  {'':>18} {'->':>3} informative q: BLOCK {len(hb)}, SPORADIC {len(hs)}; "
              f"eps_half spread across q: BLOCK "
              f"{('%.4f' % vb) if vb is not None else 'n/a (one q)'}, SPORADIC "
              f"{('%.4f' % vs) if vs is not None else 'n/a (one q)'}")
        print()
        q1.append(dict(cell=cellname, n_informative_block=len(hb),
                       n_informative_spor=len(hs), eps_half_spread_block=vb,
                       eps_half_spread_spor=vs,
                       eps_half_block=hb, eps_half_spor=hs))
    print("  Q1 TALLY:")
    print(f"    {'cell':>18} {'q with N>0 (blk/spor)':>23} "
          f"{'eps_half spread blk':>21} {'eps_half spread spor':>22}")
    for r in q1:
        print(f"    {r['cell']:>18} "
              f"{str(r['n_informative_block']) + ' / ' + str(r['n_informative_spor']):>23} "
              f"{(('%.4f' % r['eps_half_spread_block']) if r['eps_half_spread_block'] is not None else 'n/a'):>21} "
              f"{(('%.4f' % r['eps_half_spread_spor']) if r['eps_half_spread_spor'] is not None else 'n/a'):>22}")
    print()

    print("Q2.  DOES THE eps-RESPONSE CHANGE AS p GROWS TOWARD THE THRESHOLD?")
    print()
    print(f"  {'p':>6} {'N_blk(0)':>9} {'sbarB':>7} {'epsHalfB':>9} "
          f"{'N_spor(0)':>10} {'sbarS':>7} {'epsHalfS':>9} {'exc(0)':>9} {'sig':>4} "
          f"{'ratio/step':>11} {'fit pts':>8}")
    for o in s2:
        an = o["an"]
        print(f"  {o['p']:>6} {o['series'][0]['block_mean']:>9.0f} "
              f"{fmt_num(an['sbar_block'], d=3):>7} "
              f"{fmt_num(an['eps_half_block']):>9} "
              f"{o['series'][0]['spor_mean']:>10.0f} "
              f"{fmt_num(an['sbar_spor'], d=3):>7} "
              f"{fmt_num(an['eps_half_spor']):>9} "
              f"{an['excess0']:>9.1f} {('yes' if an['significant'] else 'no'):>4} "
              f"{fmt_ratio(an['ratio']):>11} {an['fit_points']:>8}")
    hb = [o["an"]["eps_half_block"] for o in s2
          if o["an"]["eps_half_block"] is not None]
    hs = [o["an"]["eps_half_spor"] for o in s2 if o["an"]["eps_half_spor"] is not None]
    print()
    print(f"  eps_half^block over {len(hb)} primes: min {min(hb):.4f}, max {max(hb):.4f}, "
          f"spread {max(hb)-min(hb):.4f}")
    if hs:
        print(f"  eps_half^spor  over {len(hs)} primes: min {min(hs):.4f}, "
              f"max {max(hs):.4f}, spread {max(hs)-min(hs):.4f}")
    print()
    MANIFEST["answers"] = dict(q1=q1, q2=[
        dict(p=o["p"], ratio=o["an"]["ratio"], eps_c_block=o["an"]["eps_c_block"],
             eps_c_spor=o["an"]["eps_c_spor"], excess0=o["an"]["excess0"],
             significant=o["an"]["significant"],
             eps_half_block=o["an"]["eps_half_block"],
             eps_half_spor=o["an"]["eps_half_spor"],
             sbar_block=o["an"]["sbar_block"], sbar_spor=o["an"]["sbar_spor"],
             fit_points=o["an"]["fit_points"]) for o in s2])


def feasibility():
    banner("4. FEASIBILITY LIMITS -- what is exhaustive, what is sampled, what is not "
           "delivered")
    print("EXHAUSTIVE (every t-subset enumerated, every colliding pair classified, exact")
    print("modular arithmetic): every cell in sections 1 and 2, at every k and seed.")
    print("There is no sampled census anywhere in this run.")
    print()
    print("SAMPLED (and tagged as such in every table): the DOMAIN for k > 0.  The")
    print("eps-family draws which k positions are swapped and what they are swapped for;")
    print("counts are exact given a domain, and the tabulated mean/sd is over 6 to 24")
    print("seeds per k (twice that at the k = n matched null, which carries every excess")
    print("in the run).  k = 0 is deterministic and its counts are EXACT.  Every eps_c is")
    print("a threshold on sampled means and therefore inherits the sampling; every")
    print("eps_half is computed from the k = 0 census alone and does not.")
    print()
    print("NOT DELIVERED, stated explicitly rather than approximated:")
    print("  (a) THE PRONY EDGE q = 2t IS NOT REACHED at any exhaustive cell.  Two")
    print("      independent limits bite well before it.  The cost limit: the q-range is")
    print("      bounded by q* ~ 2 ln C(n,t)/ln p (q* = 4.1 at n=16,t=8,p=97) against")
    print("      2t = 16.  The measured limit, which bites harder: the sporadic count is")
    print("      already EXACTLY ZERO at q = 3 in every n = 16 cell and at n = 12; at")
    print("      q = 4 at (32,4,97), (32,4,193) and (20,6,61); at q = 5 at (32,6,97).")
    print("      Reaching q = 2t exhaustively would need C(n,t)^2 >> p^{2t} with")
    print("      p >= n+1, which no admissible small cell has.")
    print("  (b) THE q=2 CORNER OF (32,6,97) IS INFEASIBLE for a 2D grid in Python")
    print("      (~4.4e7 colliding pairs per domain x ~80 domains), so that cell's")
    print("      ladder starts at q = 3 and is labelled as such.  (32,t>=7) and n = 64")
    print("      are not attempted at all.")
    print("  (c) SURFACE ONE x SURFACE TWO (the full 3-axis eps x q x p cube) is not")
    print("      delivered; the two 2D slices share the eps axis but are not crossed.")
    print("      Surface two is run at q = 2 because n = 16 has no other informative q.")
    print("  (d) n = 12 CARRIES A SEMANTIC CAVEAT, not just a cost one: at non-2-power n")
    print("      'period < n' is NOT equivalent to char-0 vanishing (Lam-Leung at N = 12")
    print("      admits weight-3 cube-root relations as well as antipodal pairs), so the")
    print("      n=12 block/sporadic split is a periodicity split, not the char-0 split")
    print("      it is at n = 16 and 32.  Reported as secondary and never as headline.")
    print("  (e) p = 17 at n = 16 is STRUCTURALLY undeformable (mu_16 = F_17^*), so the")
    print("      smallest field on the p-ladder is 97; the small-p end of the p-axis is")
    print("      not reachable at n = 16 by this deformation family.")
    print()


def main():
    print(__doc__.split("  python3")[0].rstrip())
    print()
    t0 = time.time()
    if not validate():
        print("*** VALIDATION FAILED -- surfaces suppressed. ***")
        return
    s1 = surface_one()
    s2 = surface_two()
    answers(s1, s2)
    feasibility()
    print(f"total runtime {time.time()-t0:.1f}s")
    with open("/home/user/proxigap/experiments/elastic_tensor_sweep_manifest.json",
              "w") as f:
        json.dump(MANIFEST, f, indent=1, default=str)
    print("manifest -> experiments/elastic_tensor_sweep_manifest.json")


if __name__ == "__main__":
    main()
