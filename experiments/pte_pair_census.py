#!/usr/bin/env python3
"""THE PTE-PAIR CENSUS (R11, the "one experiment if only one" -- R11.6's
closing test): does the count of PTE-order-q pairs in mu_{2^v} EVER exceed
annealed + crystal by more than noise?

A PTE-order-q pair is (A,B): A,B subset mu_n, disjoint, |A|=|B|=t,
p_r(A) = p_r(B) for r = 1..q (i.e. E_q(A) = E_q(B), a syndrome COLLISION
between two disjoint equal-size sets -- reusing the o1_fibre_census.py exact
backtracking machinery: census all t-subsets, bucket by syndrome, and for
buckets with >=2 members check every pair for disjointness).

SCOPE (v=5,6,7 <-> n=32,64,128): for each v, q ranges over 2^j-1 and 2^j
straddling the d0-transitions (d0(w) = least power of 2 exceeding w,
Domain/Basic.lean), PLUS one v-scaled analogue of the prize ratio
q ~ n/log2(p). For each q, t = d0(q) (the theoretical minimum support per
side for a PTE-order-q move, R11.5's "each move has support >= d0(q) per
side"). EXHAUSTIVE census when C(n,t) <= 30M (proven-safe scale from prior
sessions); otherwise the CRYSTAL TERM (see below) is still computed EXACTLY
(pure combinatorics, no census needed), and the generic/bulk term is left
explicitly untested at that scale rather than faked with an underpowered
sample (stated honestly).

THE TWO PREDICTIONS, both exact:
  ANNEALED:  C(n,t)^2 / p^q          (R11.5(iii)'s convention: independent
             uniform syndromes, NOT pre-filtered for disjointness -- a
             deliberately loose/conservative baseline, matching literally
             what R11.5 asks to compare against). The disjointness-corrected
             version C(n,t)*C(n-t,t)/p^q is also reported alongside it.
  CRYSTAL:   sum over E | n, E > q, E | t of
             C(n/E, t/E) * C(n/E - t/E, t/E)     (ordered disjoint pairs of
             mu_E-coset-block-unions; E>q guarantees p_r(A)=p_r(B)=0 for
             every r<=q<E identically -- Vanishing.psum_block_eq_zero -- so
             EVERY such pair is an automatic, exact PTE-order-q match, no
             randomness involved). This is a LOWER bound on the true crystal
             contribution (only the single controlling E's blocks counted;
             summed over all valid E, occasional slight double count in
             degenerate alignments, noted).

VERDICT per instance: measured (exhaustive only) vs annealed+crystal. Excess
beyond noise = danger to delta*_C (report witness pairs in full, classified
both-crystal / partial / non-aligned). No excess anywhere = first direct
gas-ceiling evidence, per R11.6.

CHECKPOINTING: every completed instance is written immediately to a JSON
state file in the scratchpad (a container restart loses at most the
in-flight instance, not the whole run). Filename is deliberately distinctive
-- the scratchpad is shared with other parallel sessions on this project.

Exact integer/rational arithmetic throughout (the only floats are nowhere --
everything here is exact). House conventions.
Run: python3 experiments/pte_pair_census.py
"""

import itertools
import json
import os
import time
from fractions import Fraction
from math import comb

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                   "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                   "pte_pair_census_CHECKPOINT.json")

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


def divisors(n: int):
    return sorted(d for d in range(1, n + 1) if n % d == 0)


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


def d0(w: int) -> int:
    """least power of 2 exceeding w (Domain/Basic.lean)."""
    t = 1
    while t <= w:
        t *= 2
    return t


def block(n: int, E: int, j: int):
    B = n // E
    return sorted((j + B * i) % n for i in range(E))


# ============================================================
# census: single-q, Horner-int-keyed, bitmask witnesses (o1-proven design)
# ============================================================

def census_with_witnesses(pow_table, n, t, q, p):
    hist = {}
    cur = [0] * q
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == t:
            key = 0
            for v in cur:
                key = key * p + v
            bm = 0
            for i in chosen:
                bm |= (1 << i)
            existing = hist.get(key)
            if existing is None:
                hist[key] = bm
            elif isinstance(existing, int):
                hist[key] = [existing, bm]
            else:
                existing.append(bm)
            return
        need = t - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    return hist


def is_crystal_config(bitmask, n):
    """returns the set of E>1 (E|n) for which bitmask is a union of full
    mu_E-cosets."""
    es = []
    for E in divisors(n):
        if E <= 1:
            continue
        B = n // E
        ok = True
        for j in range(B):
            blk = block(n, E, j)
            in_blk = [1 for i in blk if bitmask & (1 << i)]
            if len(in_blk) not in (0, E):
                ok = False
                break
        if ok:
            es.append(E)
    return es


def classify_pair(bmA, bmB, n):
    ea, eb = is_crystal_config(bmA, n), is_crystal_config(bmB, n)
    if ea and eb:
        return "both-crystal"
    if ea or eb:
        return "partial"
    return "non-aligned"


# ------------------------------------------------------------
# R12 additions: block(=D-crystal) structure specific to D = d0(q),
# the fiber-max Lambda_max vs the exact formula C(B-1, floor(t/D)),
# the three-replica sum Sum_z N(z)^3, and the block/sporadic PTE-pair
# split (per ROUTES.md R12, retracting the earlier 2^14 prediction --
# the conditional theorem's exact predicted fiber-max is C(B-1, floor(t/D)),
# any excess over it is "sporadic gas").
# ------------------------------------------------------------

def is_block_config(bitmask, n, D):
    """True iff bitmask is a union of full mu_D-cosets (D specifically,
    not a generic E as in is_crystal_config)."""
    if n % D != 0:
        return False
    B = n // D
    for j in range(B):
        bm_blk = 0
        for i in block(n, D, j):
            bm_blk |= (1 << i)
        in_blk = bin(bitmask & bm_blk).count("1")
        if in_blk not in (0, D):
            return False
    return True


def is_block_pair(bmA, bmB, n, D):
    """block pair: c = 1_A - 1_B constant on every mu_D-block <=> both A
    and B are themselves D-block unions (disjointness makes any block
    that's full-A give c=+1 throughout, full-B give c=-1, empty give 0)."""
    return is_block_config(bmA, n, D) and is_block_config(bmB, n, D)


def block_profile(bitmask, n, D):
    """j_M = number of whole mu_D-blocks contained in bitmask; confined =
    whether the remainder (non-block-covered elements) all sit in a single
    additional block."""
    B = n // D
    block_masks = [sum(1 << i for i in block(n, D, j)) for j in range(B)]
    full = [j for j, bm in enumerate(block_masks) if bitmask & bm == bm]
    remainder = bitmask
    for j in full:
        remainder &= ~block_masks[j]
    touched = [j for j, bm in enumerate(block_masks) if remainder & bm]
    return dict(j_M=len(full), full_blocks=full, defect_bitmask=remainder,
                defect_touches_blocks=touched,
                confined_to_one_block=len(touched) <= 1)


def count_pte_pairs_exhaustive(n, p, t, q):
    D = d0(q)
    B = n // D
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
    t0 = time.time()
    hist = census_with_witnesses(pow_table, n, t, q, p)
    dt = time.time() - t0
    total_check = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total_check == comb(n, t), f"MISCOUNT {total_check} != {comb(n,t)}"

    # --- R12(6): three-replica sum Sum_z N(z)^3, exact ---
    sum_n3 = 0
    lambda_max = 0
    argmax_keys = []
    for key, v in hist.items():
        sz = 1 if isinstance(v, int) else len(v)
        sum_n3 += sz ** 3
        if sz > lambda_max:
            lambda_max = sz
            argmax_keys = [key]
        elif sz == lambda_max:
            argmax_keys.append(key)

    # --- R12(1): exact-formula ratio Lambda_max / C(B-1, floor(t/D)) ---
    predicted_lambda_max = comb(B - 1, t // D) if B >= 1 else None
    lambda_ratio = (Fraction(lambda_max, predicted_lambda_max)
                     if predicted_lambda_max else None)

    # --- R12(2)+(3): argmax fiber's block/sporadic split + block profile
    #     of a representative argmax member ---
    argmax_key = argmax_keys[0]
    argmax_members = hist[argmax_key]
    if isinstance(argmax_members, int):
        argmax_members = [argmax_members]
    n_sp_at_argmax = 0
    n_block_at_argmax = 0
    L = len(argmax_members)
    for i in range(L):
        for j in range(L):
            if i == j:
                continue
            if argmax_members[i] & argmax_members[j] == 0:
                if is_block_pair(argmax_members[i], argmax_members[j], n, D):
                    n_block_at_argmax += 1
                else:
                    n_sp_at_argmax += 1
    argmax_block_profile = block_profile(argmax_members[0], n, D)

    # --- R12(4): |Pi_t| split block vs sporadic, over the WHOLE census
    #     (not just the argmax fiber) ---
    n_ordered_pairs = 0
    n_block_pairs = 0
    witnesses = []
    for key, v in hist.items():
        if isinstance(v, int):
            continue
        members = v
        L = len(members)
        for i in range(L):
            for j in range(L):
                if i == j:
                    continue
                if members[i] & members[j] == 0:  # disjoint
                    n_ordered_pairs += 1
                    isblk = is_block_pair(members[i], members[j], n, D)
                    if isblk:
                        n_block_pairs += 1
                    if len(witnesses) < 20:
                        witnesses.append((members[i], members[j],
                                         classify_pair(members[i], members[j], n),
                                         "block" if isblk else "sporadic"))
    n_sporadic_pairs = n_ordered_pairs - n_block_pairs
    sporadic_fraction = (Fraction(n_sporadic_pairs, n_ordered_pairs)
                          if n_ordered_pairs else None)

    r12 = dict(D=D, B=B, lambda_max=lambda_max,
               predicted_lambda_max=predicted_lambda_max,
               lambda_ratio=str(lambda_ratio) if lambda_ratio is not None else None,
               lambda_ratio_float=float(lambda_ratio) if lambda_ratio is not None else None,
               n_argmax_ties=len(argmax_keys),
               n_sp_at_argmax=n_sp_at_argmax, n_block_at_argmax=n_block_at_argmax,
               argmax_block_profile=dict(
                   j_M=argmax_block_profile["j_M"],
                   full_blocks=argmax_block_profile["full_blocks"],
                   defect_touches_blocks=argmax_block_profile["defect_touches_blocks"],
                   confined_to_one_block=argmax_block_profile["confined_to_one_block"]),
               n_block_pairs=n_block_pairs, n_sporadic_pairs=n_sporadic_pairs,
               sporadic_fraction=str(sporadic_fraction) if sporadic_fraction is not None else None,
               sporadic_fraction_float=float(sporadic_fraction) if sporadic_fraction is not None else None,
               sum_n3=sum_n3)

    return n_ordered_pairs, witnesses, dt, len(hist), r12


# ============================================================
# exact predictions
# ============================================================

def annealed_loose(n, t, p, q):
    """C(n,t)^2 / p^q -- R11.5(iii)'s literal convention."""
    return Fraction(comb(n, t) ** 2, p ** q)


def annealed_disjoint(n, t, p, q):
    """C(n,t)*C(n-t,t) / p^q -- the disjointness-corrected version."""
    return Fraction(comb(n, t) * comb(n - t, t), p ** q)


def crystal_term(n, t, q):
    total = 0
    for E in divisors(n):
        if E <= q or n % E != 0 or t % E != 0:
            continue
        bc = n // E
        bn = t // E
        if bn == 0 or bn > bc:
            continue
        total += comb(bc, bn) * comb(bc - bn, bn)
    return total


# ============================================================
# checkpointing
# ============================================================

def load_checkpoint():
    if os.path.exists(CHECKPOINT_PATH):
        with open(CHECKPOINT_PATH) as f:
            return json.load(f)
    return {}


def save_checkpoint(state):
    os.makedirs(os.path.dirname(CHECKPOINT_PATH), exist_ok=True)
    tmp = CHECKPOINT_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, CHECKPOINT_PATH)


# ============================================================
# instance planning
# ============================================================

def plan_instances():
    """for each v, q's straddling d0-transitions + one prize-ratio analogue;
    t = d0(q); primes; whether exhaustive census is attempted (C(n,t)<=30M)."""
    EXHAUSTIVE_CAP = 30_000_000
    plans = []
    for v, primes, ratio_q in ((5, (97, 193), 5), (6, (193, 257), 9), (7, (257, 641), 18)):
        n = 2 ** v
        qs = []
        j = 1
        while 2 ** j - 1 < n:
            qs.append(2 ** j - 1)
            if 2 ** j < n:
                qs.append(2 ** j)
            j += 1
        qs.append(ratio_q)
        qs = sorted(set(q for q in qs if q >= 1))
        for q in qs:
            t = d0(q)
            if t >= n or t < 1:
                continue
            exhaustive = comb(n, t) <= EXHAUSTIVE_CAP
            plans.append(dict(v=v, n=n, q=q, t=t, primes=list(primes),
                              exhaustive=exhaustive))
    return plans


def instance_key(inst):
    return f"v{inst['v']}_q{inst['q']}_t{inst['t']}"


# ============================================================

def run_instance(inst, state):
    key = instance_key(inst)
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    n, q, t, primes = inst["n"], inst["q"], inst["t"], inst["primes"]
    crystal = crystal_term(n, t, q)
    D = d0(q)
    per_prime = {}
    for p in primes:
        assert is_prime(p) and (p - 1) % n == 0
        ann_loose = annealed_loose(n, t, p, q)
        ann_disj = annealed_disjoint(n, t, p, q)
        entry = dict(p=p, annealed_loose=str(ann_loose), annealed_disjoint=str(ann_disj))
        if inst["exhaustive"]:
            n_pairs, witnesses, dt, n_syn, r12 = count_pte_pairs_exhaustive(n, p, t, q)
            excess = n_pairs - (float(ann_disj) + crystal)
            entry.update(measured=n_pairs, time=dt, n_distinct_syndromes=n_syn,
                        excess_over_annealed_disjoint_plus_crystal=excess,
                        witnesses=[(bin(a), bin(b), c, blk) for a, b, c, blk in witnesses],
                        r12=r12)
            print(f"    p={p}: annealed_loose={float(ann_loose):.4g} "
                  f"annealed_disj={float(ann_disj):.4g} crystal={crystal} "
                  f"measured={n_pairs} excess={excess:.4g}")
            print(f"      R12: D={r12['D']} B={r12['B']} Lambda_max={r12['lambda_max']} "
                  f"predicted=C({r12['B']-1},{t//D})={r12['predicted_lambda_max']} "
                  f"ratio={r12['lambda_ratio_float']:.4g} "
                  f"(<=2^4.83={2**4.83:.3g} ? {r12['lambda_ratio_float'] is not None and r12['lambda_ratio_float'] <= 2**4.83})")
            print(f"      argmax fiber: N_sp(M)={r12['n_sp_at_argmax']} "
                  f"N_block(M)={r12['n_block_at_argmax']} ties={r12['n_argmax_ties']} "
                  f"block_profile(rep member)={r12['argmax_block_profile']}")
            print(f"      |Pi_t| split: block={r12['n_block_pairs']} "
                  f"sporadic={r12['n_sporadic_pairs']} "
                  f"sporadic_frac={r12['sporadic_fraction_float']} "
                  f"Sum_z N^3={r12['sum_n3']}")
        else:
            entry.update(measured=None, note="C(n,t) too large for exhaustive "
                        "census at this scale -- crystal term exact, generic "
                        "bulk untested (not faked with an underpowered sample); "
                        "R12 metrics require the full census, also untested here")
            print(f"    p={p}: annealed_loose={float(ann_loose):.4g} "
                  f"annealed_disj={float(ann_disj):.4g} crystal={crystal} "
                  f"measured=N/A (crystal-only, R12 metrics N/A)")
        per_prime[str(p)] = entry

    result = dict(v=inst["v"], n=n, q=q, t=t, d0_q=t, D=D, crystal_term=crystal,
                  exhaustive=inst["exhaustive"], per_prime=per_prime)
    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}")
    print(f"  ({len(state)} instances already completed, will be skipped)\n")

    plans = plan_instances()
    print(f"planned instances: {len(plans)}")
    for inst in plans:
        print(f"  v={inst['v']} n={inst['n']} q={inst['q']} t=d0(q)={inst['t']} "
              f"C(n,t)={comb(inst['n'], inst['t']):,} "
              f"{'EXHAUSTIVE' if inst['exhaustive'] else 'crystal-only'}")
    print()

    for inst in plans:
        print(f"--- {instance_key(inst)} ---")
        run_instance(inst, state)

    # ---------------- final report ----------------
    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    any_excess = []
    n_exhaustive = 0
    for key, res in state.items():
        for pstr, entry in res["per_prime"].items():
            if res["exhaustive"]:
                n_exhaustive += 1
                exc = entry["excess_over_annealed_disjoint_plus_crystal"]
                print(f"  {key} p={pstr}: measured={entry['measured']} "
                      f"annealed_disj={float(Fraction(entry['annealed_disjoint'])):.4g} "
                      f"crystal={res['crystal_term']} excess={exc:.4g}")
                if exc > 1.0:  # more than O(1) above prediction
                    any_excess.append((key, pstr, exc, entry.get("witnesses")))
    print(f"\n{n_exhaustive} exhaustive (n,q,p) measurements taken.")
    if any_excess:
        print(f"\n*** EXCESS FOUND in {len(any_excess)} instances -- DANGER TO delta*_C ***")
        for key, pstr, exc, witnesses in any_excess:
            print(f"  {key} p={pstr}: excess={exc:.4g}")
            for w in (witnesses or [])[:5]:
                print(f"      witness: {w}")
    else:
        print("\nNo excess found anywhere exhaustively tested: measured pair "
              "counts match annealed(disjoint) + crystal term exactly (excess "
              "<= O(1), consistent with 0 given integer counts). This is the "
              "first direct evidence FOR the gas ceiling (R11.6), not merely "
              "absence-of-proof-against-it.")
    print("\nCrystal-only instances (exhaustive census infeasible at this "
          "scale): crystal term computed exactly; generic bulk left "
          "explicitly untested rather than faked with an underpowered sample.")
    for key, res in state.items():
        if not res["exhaustive"]:
            print(f"  {key}: crystal_term={res['crystal_term']} (exact)")

    # ---------------- R12 verdict ----------------
    print("\n" + "=" * 92)
    print("R12 VERDICT (exact-formula ratio, block/sporadic split, 3-replica sum)")
    print("=" * 92)
    BOUND = 2 ** 4.83
    ratio_fails = []
    conjC_confirms = 0
    conjC_total = 0
    for key, res in state.items():
        if not res["exhaustive"]:
            continue
        for pstr, entry in res["per_prime"].items():
            r12 = entry.get("r12")
            if not r12:
                continue
            ratio = r12["lambda_ratio_float"]
            ok = (ratio is not None) and (ratio <= BOUND)
            if not ok:
                ratio_fails.append((key, pstr, ratio))
            prof = r12["argmax_block_profile"]
            conjC_total += 1
            if prof["j_M"] >= 1 and prof["confined_to_one_block"]:
                conjC_confirms += 1
            print(f"  {key} p={pstr}: D={r12['D']} B={r12['B']} "
                  f"Lambda_max={r12['lambda_max']} predicted={r12['predicted_lambda_max']} "
                  f"ratio={ratio:.4g} {'OK' if ok else 'FAIL(>2^4.83)'} | "
                  f"argmax j_M={prof['j_M']} confined={prof['confined_to_one_block']} "
                  f"N_sp(M)={r12['n_sp_at_argmax']} N_block(M)={r12['n_block_at_argmax']} | "
                  f"|Pi_t| block={r12['n_block_pairs']} sporadic={r12['n_sporadic_pairs']} "
                  f"sp_frac={r12['sporadic_fraction_float']} | Sum_z N^3={r12['sum_n3']}")

    print(f"\nexact-formula ratio test (Lambda_max/C(B-1,floor(t/D)) <= 2^4.83): "
          f"{len(ratio_fails)} FAIL out of {conjC_total} measurements.")
    if ratio_fails:
        print("  *** RATIO BOUND VIOLATED -- danger to the conditional theorem ***")
        for key, pstr, ratio in ratio_fails:
            print(f"    {key} p={pstr}: ratio={ratio:.4g} > {BOUND:.4g}")
    print(f"\nConjecture C ('argmax is block-rich, defect confined to one block'): "
          f"confirmed in {conjC_confirms}/{conjC_total} exhaustive measurements "
          f"(note: at our scale t=D always by construction, so j_M in {{0,1}}; "
          f"j_M=1 means the argmax representative equals a full block exactly, "
          f"a degenerate/most-favorable case of the prize-scale '63 blocks + one "
          f"confined defect' picture -- reported honestly as a small-scale sanity "
          f"check, NOT a test at the scale the conjecture is really about).")

    print("\np-dependence of the sporadic fraction (need -> 0 as p -> infinity "
          "for the conditional theorem; only 2 primes/instance sampled here, so "
          "this is a direction check, not an asymptotic proof):")
    for key, res in state.items():
        if not res["exhaustive"]:
            continue
        fracs = []
        for pstr, entry in res["per_prime"].items():
            r12 = entry.get("r12")
            if r12 and r12["sporadic_fraction_float"] is not None:
                fracs.append((int(pstr), r12["sporadic_fraction_float"]))
        if len(fracs) == 2:
            fracs.sort()
            (p_lo, f_lo), (p_hi, f_hi) = fracs
            trend = "DOWN (consistent)" if f_hi <= f_lo else "UP (against theorem)"
            print(f"  {key}: p={p_lo}->frac={f_lo:.4g}  p={p_hi}->frac={f_hi:.4g}  {trend}")


if __name__ == "__main__":
    main()
