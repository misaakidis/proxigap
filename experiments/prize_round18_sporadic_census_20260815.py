#!/usr/bin/env python3
"""PRIZE ROUND 18 -- the sporadic census: running corpus OPEN.SPORADIC.N256.

The corpus registers, as its sharpest open falsifier (OPEN.SPORADIC.N256,
notes/ORCH_the_comb_reduction.md), the question:

    COUNT THE NON-ANTIPODAL mod-p ZERO-SUM SUBSETS OF mu_256.

Background (COMB.REDUCTION.N256, a THM there): over Z the relation module among
n'-th roots of unity (n' a power of two) is EXACTLY the Z-span of the n'/2
antipodal pairs {zeta^i, -zeta^i}, because zeta^{n'/2} = -1 makes
{zeta^0..zeta^{n'/2-1}} a Z-basis of Z[zeta_{n'}].  So

    N_0^{char 0}(n') = 2^{n'/2}     (the unions of antipodal pairs)
    Lambda^{char 0}(n', r) = C(n'/2 - t, (r-t)/2) maximised at t = 1 (r odd),
                             i.e. C(n'/2 - 1, (r-1)/2)

and a SPORADIC is a mod-p zero-sum subset outside that span.  The corpus's
estimate is annealed: 2^{n'} subsets, at most p sums, so E[#sporadics] ~
2^{n'}/p = Theta(1) at (n', p) = (256, ~2^255) -- "the same knife edge as the
prize, one level down" -- and it says the hunt "cannot be settled by search".

It cannot be settled AT n' = 256 by search.  It can be MEASURED at n' = 8, 16,
32, where the annealed prediction is testable against exact counts, which is
what this script does:

  A. exact N_0(p) = #{Z subset mu_{n'} : sum Z = 0 mod p} for every admissible
     prime in a range (n' = 8, 16 exhaustive; n' = 32 by meet-in-the-middle),
     against the char-0 floor 2^{n'/2} and the annealed prediction.
  B. the quantity that actually carries the prize: the MAX FIBRE
     Lambda(p) = max_sigma #{S : |S| = r, sum S = sigma} against its char-0
     value, i.e. does mod-p arithmetic ever BEAT the antipodal maximum?

Registered prediction (before running): N_sp(p) tracks (2^{n'} - 2^{n'/2})/p
with Poisson fluctuations and no systematic excess; Lambda(p) equals its char-0
value except at primes carrying sporadics.

Run:  python3 experiments/prize_round18_sporadic_census_20260815.py
"""

import functools
import itertools
from collections import Counter
from math import comb, exp

import numpy as np

print = functools.partial(print, flush=True)


def primes_upto(N):
    sieve = np.ones(N + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.nonzero(sieve)[0]


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError


def subset_sums(dom, p):
    """All 2^|dom| subset sums mod p (|dom| <= 20)."""
    n = len(dom)
    sums = np.zeros(1, dtype=np.int64)
    for x in dom:
        sums = np.concatenate([sums, (sums + x) % p])
    return sums


def census(nprime, pmax, label):
    print(f"A. ZERO-SUM CENSUS at n' = {nprime}   "
          f"(char-0 floor = 2^{nprime//2} = {2**(nprime//2)})")
    print("{:>7} {:>10} {:>12} {:>12} {:>10} {:>8}".format(
        "p", "N_0(p)", "N_sp(p)", "annealed", "ratio", "2^n'/p"))
    rows = []
    for p in primes_upto(pmax):
        p = int(p)
        if (p - 1) % nprime or p <= nprime:
            continue
        dom = mu(nprime, p)
        if nprime <= 20:
            s = subset_sums(dom, p)
            N0 = int(np.count_nonzero(s == 0))
        else:  # meet in the middle
            h1 = Counter(int(v) for v in subset_sums(dom[:nprime // 2], p))
            h2 = Counter(int(v) for v in subset_sums(dom[nprime // 2:], p))
            N0 = sum(c * h2.get((-v) % p, 0) for v, c in h1.items())
        base = 2 ** (nprime // 2)
        Nsp = N0 - base
        ann = (2 ** nprime - base) / p
        rows.append((p, N0, Nsp, ann))
        if len(rows) <= 18:
            print("{:>7} {:>10} {:>12} {:>12.3f} {:>10} {:>8.3f}".format(
                p, N0, Nsp, ann, f"{Nsp/ann:.3f}" if ann else "-",
                2 ** nprime / p))
    if rows:
        tot_sp = sum(r[2] for r in rows)
        tot_ann = sum(r[3] for r in rows)
        zero = sum(1 for r in rows if r[2] == 0)
        exp_zero = sum(exp(-r[3]) for r in rows)
        print(f"  ... {len(rows)} admissible primes total")
        print(f"  SUM N_sp = {tot_sp}   SUM annealed = {tot_ann:.2f}   "
              f"ratio = {tot_sp/tot_ann:.4f}" if tot_ann else "")
        print(f"  primes with NO sporadic: {zero}/{len(rows)}   "
              f"Poisson expectation: {exp_zero:.1f}")
    print()
    return rows


def maxfibre(nprime, r, pmax):
    base = comb(nprime // 2 - 1, (r - 1) // 2)
    print(f"B. MAX FIBRE at n' = {nprime}, r = {r}: char-0 value "
          f"C({nprime//2-1},{(r-1)//2}) = {base}   (total C({nprime},{r}) = "
          f"{comb(nprime,r)})")
    print("{:>7} {:>12} {:>10} {:>26}".format(
        "p", "Lambda(p)", "/char-0", "verdict"))
    beat = 0
    n_p = 0
    for p in primes_upto(pmax):
        p = int(p)
        if (p - 1) % nprime or p <= nprime:
            continue
        dom = np.array(mu(nprime, p), dtype=np.int64)
        best = 0
        cnt = Counter()
        for S in itertools.combinations(range(nprime), r):
            cnt[int(dom[list(S)].sum() % p)] += 1
        best = max(cnt.values())
        n_p += 1
        v = "= char-0" if best == base else ("BEATS char-0" if best > base
                                             else "below (collisions)")
        if best > base:
            beat += 1
        if n_p <= 14:
            print("{:>7} {:>12} {:>10.3f} {:>26}".format(p, best, best / base, v))
    print(f"  ... {n_p} admissible primes;  primes BEATING the char-0 "
          f"maximum: {beat}")
    print()


if __name__ == "__main__":
    print("PRIZE ROUND 18 -- sporadic census (corpus OPEN.SPORADIC.N256, run)")
    print()
    census(8, 4000, "mu_8")
    census(16, 12000, "mu_16")
    census(32, 40000, "mu_32")
    maxfibre(8, 5, 4000)
    maxfibre(16, 9, 6000)


# ---------------------------------------------------------------- the +-1 census


def signed_census(nprime, pmax):
    """C. The relation that actually governs the MAX FIBRE is a DIFFERENCE of two
    equal-size subsets, i.e. a vector in {-1,0,+1}^{n'} -- not a subset.  Over Z
    the module is still the antipodal span (3^{n'/2} such vectors); mod p the
    annealed count is 3^{n'}/p, which is exponentially larger than the 2^{n'}/p
    of the subset form.  This is the distinction the corpus's OPEN.SPORADIC.N256
    does not make."""
    print(f"C. SIGNED (+-1) CENSUS at n' = {nprime}: char-0 floor = 3^{nprime//2}"
          f" = {3**(nprime//2)},  annealed extra = 3^{nprime}/p")
    print("{:>7} {:>14} {:>14} {:>14} {:>8}".format(
        "p", "N_0^signed", "N_sp^signed", "annealed", "ratio"))
    rows = []
    for p in primes_upto(pmax):
        p = int(p)
        if (p - 1) % nprime or p <= nprime:
            continue
        dom = mu(nprime, p)
        half = nprime // 2

        def signed_sums(d):
            s = np.zeros(1, dtype=np.int64)
            for x in d:
                s = np.concatenate([s, (s + x) % p, (s - x) % p])
            return s
        h1 = Counter(int(v) for v in signed_sums(dom[:half]))
        h2 = Counter(int(v) for v in signed_sums(dom[half:]))
        N0 = sum(c * h2.get((-v) % p, 0) for v, c in h1.items())
        base = 3 ** (nprime // 2)
        ann = (3 ** nprime - base) / p
        rows.append((p, N0, N0 - base, ann))
        if len(rows) <= 16:
            print("{:>7} {:>14} {:>14} {:>14.1f} {:>8.3f}".format(
                p, N0, N0 - base, ann, (N0 - base) / ann if ann else 0))
    tot = sum(r[2] for r in rows)
    ta = sum(r[3] for r in rows)
    zero = sum(1 for r in rows if r[2] == 0)
    print(f"  ... {len(rows)} primes;  SUM N_sp = {tot}  SUM annealed = {ta:.1f}"
          f"  ratio = {tot/ta:.4f}")
    print(f"  primes with NO signed sporadic: {zero}/{len(rows)}")
    print()
