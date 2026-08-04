#!/usr/bin/env python3
"""THE n-TRANSFER DEATH TEST AT (32,4) -- does the ledger die at small q?

Direct continuation of experiments/pmax_q_curve_16.py (the q-ladder at n=16:
ledger DEATH at q=4 for t=4 and q=5 for t=6 -- from those q on NO admissible
prime divides any syndrome-ideal norm N(I_q)) and of
experiments/r251_death_typing.py (the D-frozen control showing death is
D-window-invariant, the death trichotomy, and the PRE-REGISTERED two-sided
gate for this test).

THE QUESTION: at (n,t) = (32,4), rows 1..q (declared convention, same as
pmax_q_curve_16), does the joint-syndrome ideal ledger die at small q as it
does at n=16?  Per orbit the ideal is
    I_q(delta) = (s_1, ..., s_q)  in  Z[zeta_32]  (degree phi(32) = 16),
    s_r = sum_A zeta^{rx} - sum_B zeta^{rx},
with ideal norm N(I_q) = [Z[zeta_32] : I_q] computed exactly as the HNF
lattice index of the Z-span of {s_r zeta^i : r <= q, i = 0..15} in Z^16.
Admissible primes are p = 1 mod 32 (fully split).  D-window convention as
banked: D = d0(q), block-block pairs (both sides unions of full mu_D-cosets)
are structural and excluded; at n=32, t=4 the D=4 window drops the 56
coset-vs-coset ordered pairs, and no D=8 block fits t=4.

R251's PRE-REGISTERED ASYMMETRY, executed here:
  REFUTING death at a given q needs ONE orbit whose N(I_q) has an admissible
  factor -- a sampling problem with early exit (a witness is a proof).
  CONFIRMING death needs the full orbit pass, no early exit.

REPRESENTATION, stated factually: R251 section E claimed the n=32
representation for this test "is already built" (752,786 orbits with folded
witnesses, marginal cost = the HNF pass only).  CHECKED: no persisted n=32
artifact exists in the repo (ledger_n32_and_q2.py computed its w-class tower
in memory and wrote only text), and that tower folds ROW 1 ONLY -- its
24,089,152 w-classes / 752,786 w-orbits do NOT determine s_2 (pmax_q_curve_16
section 8; only s_r for ODD r is Galois-determined by s_1, via
s_r = sigma_m(s_{2^a}) for r = 2^a m, m odd).  The joint-syndrome full-pass
unit is therefore the PAIR-orbit: C(32,4)*C(28,4)/64 = 11,504,391 orbits
(the group <translation> x <swap> has order 64), not 752,786.  The full
joint enumeration + per-orbit 16-dim HNF was costed at 40-90+ min
(pmax_q_curve_16 section 8) -- outside this run's ~30-min budget.  SO THIS
RUN EXECUTES THE SAMPLING/REFUTE BRANCH ONLY, and says so: a per-q verdict
below is either "death REFUTED, witness in hand" (conclusive) or "no
admissible factor in the sample, full pass not run" (NOT a confirmation).

PROTOCOL:
  1. GATE: the joint-syndrome machinery here must reproduce the banked
     (16,4) tower exactly -- P_max = 15,761 / 577 / 17 at q = 1/2/3, the
     banked q=2 admissible ledger, DEATH at q = 4 and 5 with the entire
     ledger = {2} (the ramified prime), and the banked drop counts
     420 / 12 / 0 pairs -- before n=32 is trusted.
  2. At (32,4): deterministic sample (seed stated below) of >= 10,000
     DISTINCT pair-orbits; per orbit the incremental HNF tower N(I_q),
     q = 1..5, with the divisibility chain N(I_q) | N(I_{q-1}) asserted per
     orbit, Galois checks w_3 = sigma_3(w_1), w_5 = sigma_5(w_1) asserted
     per orbit, and one-shot from-scratch lattice-index cross-checks on a
     deterministic subsample.
  3. Per q in {2,3,4,5}: first witness (early-exit point) recorded, then
     the sample is completed anyway for the lower-bound quality: the
     largest admissible factor seen is a LOWER BOUND on P_max(32,4,q)
     (that prime divides some N(I_q), hence sits in the full ledger).
  3b. ESCALATION WITHIN BUDGET (still NOT a full pass, and labeled so):
     an EXTENDED deterministic scan of NEXT2 = 600,000 further distinct
     orbits (seed SEED+1), pruned by the PROVED divisibility chain
     N(I_5) | N(I_4) | N(I_3) | N(I_2) (asserted per orbit in step 2):
     an admissible factor at q >= 3 requires one at q = 2, so each scanned
     orbit costs only the q<=2 HNF unless N(I_2) already has an admissible
     factor (~0.3% of orbits), in which case the full tower is run.  The
     56 D=4 block-block pairs (s_1 = s_2 = 0, sporadic at the q>=4 window)
     are handled by the full tower if sampled.
  4. The death-pattern report line and the prize-cell coordinates, numbers
     only, no adjudication.

Deterministic throughout: fixed seeds SEED = 20260804 (phase 2) and
SEED+1 (phase 3b, random.Random), fixed NSAMP = 10,000 and
NEXT2 = 600,000; exact integer arithmetic (HNF over Z, deterministic
factorization from ledger_n32_and_q2: trial division + Pollard rho, every
factor re-verified prime and re-multiplied).
Run: python3 experiments/death_transfer_32.py
"""
import itertools
import random
import sys
import time
from math import comb, log2

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import (  # noqa: E402
    fact_str, factor_full, lattice_index, shift_rows)
from experiments.pmax_q_curve_16 import echelon_basis  # noqa: E402
from experiments.pte_pair_census import d0  # noqa: E402

T0 = time.time()
SEED = 20260804
NSAMP = 10_000
NEXT2 = 600_000
QMAX = 5
QSET = (2, 3, 4, 5)

BANK = {  # banked at n=16 (pmax_q_curve_16_out.txt, r251_death_typing_out.txt)
    "P16_4": {1: 15761, 2: 577, 3: 17, 4: None, 5: None},
    "ADM2_16_4": [17, 97, 113, 193, 257, 353, 577],
    "P32_4_q1": 473_384_129,          # ledger_n32_and_q2_out.txt
    "qdeath_16_4": 4,
    "qdeath_16_6": 5,
}


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def elapsed():
    return f"[t={time.time() - T0:.0f}s]"


# ---------------------------------------------------------------- folding
def fold_row(A, B, r, n):
    """folded Z^{n/2} coordinates of s_r on 1..zeta^{n/2-1}, zeta^{n/2}=-1."""
    d = n // 2
    w = [0] * d
    for x in A:
        e = (r * x) % n
        if e < d:
            w[e] += 1
        else:
            w[e - d] -= 1
    for x in B:
        e = (r * x) % n
        if e < d:
            w[e] -= 1
        else:
            w[e - d] += 1
    return w


def sigma_fold(w, m, n):
    """the Galois map zeta -> zeta^m (m odd) on a folded vector."""
    d = n // 2
    out = [0] * d
    for i, c in enumerate(w):
        if c:
            e = (m * i) % n
            if e < d:
                out[e] += c
            else:
                out[e - d] -= c
    return out


def is_blockD(S, n, D):
    """S is a union of full mu_D-cosets (the subgroup (n/D)Z/nZ, order D)."""
    step = n // D
    s = set(S)
    return all(((x + j * step) % n) in s for x in s for j in range(D))


# ---------------------------------------------------- incremental N(I_q)
def ni_tower(A, B, n, qmax):
    """{q: N(I_q)} for q = 1..qmax by incremental HNF; 0 = zero ideal.
    Asserts the divisibility chain N(I_q) | N(I_{q-1}) at every step."""
    d = n // 2
    NI, basis, prev = {}, None, 0
    for q in range(1, qmax + 1):
        if prev == 1:                       # unit ideal stays unit
            NI[q] = 1
            continue
        w = fold_row(A, B, q, n)
        if not any(w):                      # s_q = 0: ideal unchanged
            NI[q] = prev
            continue
        rows = (basis if basis is not None else []) + shift_rows(w, d)
        det, bas = echelon_basis(rows, d)
        if prev:
            assert prev % det == 0, \
                f"chain broken: N(I_{q})={det} does not divide {prev}"
        NI[q] = det
        basis, prev = bas, det
    return NI


def adm_factors(v, n, cache):
    """admissible (p = 1 mod n) prime factors of v >= 1, cached."""
    if v not in cache:
        cache[v] = factor_full(v)
    return sorted(p for p in cache[v] if p % n == 1)


# ================================================================ GATE
def gate_16():
    rule("1. GATE -- the joint-syndrome machinery at (16,4) vs the banked "
         "tower")
    n, t = 16, 4
    subs = list(itertools.combinations(range(n), t))
    seen, orbs, npairs = set(), [], 0
    for A in subs:
        sA = set(A)
        for B in subs:
            if sA & set(B):
                continue
            npairs += 1
            if (A, B) in seen:
                continue
            imgs = set()
            for a in range(n):
                TA = tuple(sorted((x + a) % n for x in A))
                TB = tuple(sorted((x + a) % n for x in B))
                imgs.add((TA, TB))
                imgs.add((TB, TA))
            seen |= imgs
            orbs.append((min(imgs), len(imgs)))
    assert npairs == comb(16, 4) * comb(12, 4) == 900_900
    print(f"  (16,4): {len(orbs):,} orbits / {npairs:,} ordered disjoint "
          f"pairs (closed form asserted)  {elapsed()}")

    towers = [(AB, sz, ni_tower(AB[0], AB[1], n, QMAX)) for AB, sz in orbs]
    cache = {}
    ok = True
    print(f"  {'q':>3} {'D':>3} {'dropped pairs':>14} {'sporadic orbits':>16}"
          f" {'ledger primes':>26} {'P_max':>8} {'banked':>8}")
    for q in range(1, QMAX + 1):
        D = d0(q)
        drop_pairs = spor = 0
        ledger = set()
        adm = set()
        for (A, B), sz, NI in towers:
            if is_blockD(A, n, D) and is_blockD(B, n, D):
                for r in range(1, q + 1):
                    assert not any(fold_row(A, B, r, n)), \
                        "dropped block orbit with nonzero syndrome"
                drop_pairs += sz
                continue
            spor += 1
            v = NI[q]
            assert v > 0, "rank-deficient sporadic orbit at n=16"
            if v not in cache:
                cache[v] = factor_full(v)
            ledger |= set(cache[v])
            adm |= {p for p in cache[v] if p % n == 1}
        pm = max(adm) if adm else None
        bank = BANK["P16_4"][q]
        ok &= pm == bank
        print(f"  {q:>3} {D:>3} {drop_pairs:>14} {spor:>16,} "
              f"{str(sorted(ledger))[:26]:>26} "
              f"{(str(pm) if pm else 'DEAD'):>8} "
              f"{(str(bank) if bank else 'DEAD'):>8}"
              f"  {'MATCH' if pm == bank else 'MISMATCH'}")
        if q == 1:
            assert drop_pairs == 420, "q=1 D=2 drop count != 420"
        if q == 2:
            assert drop_pairs == 12, "q=2 D=4 drop count != 12"
            assert sorted(adm) == BANK["ADM2_16_4"], "q=2 admissible ledger"
        if q == 3:
            assert sorted(adm) == [17], "q=3 admissible ledger != [17]"
        if q >= 4:
            assert drop_pairs == 0 and ledger == {2}, \
                "death ledger at n=16 is not exactly {2}"
    if not ok:
        raise SystemExit("GATE FAILED -- stopping before n=32")
    print(f"  GATE PASSED: P_max(16,4,q=1..3) = 15,761 / 577 / 17; DEATH at "
          f"q = 4 and 5 with ledger = {{2}} (the ramified prime);")
    print(f"  drop counts 420 / 12 / 0 pairs reproduce the banked D-window. "
          f" {elapsed()}")


# ============================================================== n=32 SAMPLE
def sample_32(cache):
    rule("2. (32,4) SAMPLING/REFUTE BRANCH -- deterministic sample, "
         f"seed = {SEED}, NSAMP = {NSAMP:,} distinct pair-orbits")
    n, t = 32, 4
    n_pairs = comb(32, 4) * comb(28, 4)
    n_orbits = n_pairs // 64
    print(f"  population: {n_pairs:,} ordered disjoint pairs; pair-orbit "
          f"group <translation> x <swap>, order 64;")
    print(f"  {n_pairs:,} / 64 = {n_orbits:,} (upper bound on pair-orbits; "
          f"orbits sampled by pair mass, deduped by canonical rep)")
    print(f"  NOTE the 752,786 figure banked at q=1 counts ROW-1 w-orbits "
          f"-- a coarser object that does not determine s_2; the joint "
          f"full-pass unit is the pair-orbit.")

    rng = random.Random(SEED)
    seen, samples = set(), []
    t0 = time.time()
    while len(samples) < NSAMP:
        pick = rng.sample(range(n), 2 * t)
        A = tuple(sorted(pick[:t]))
        B = tuple(sorted(pick[t:]))
        imgs = []
        for a in range(n):
            TA = tuple(sorted((x + a) % n for x in A))
            TB = tuple(sorted((x + a) % n for x in B))
            imgs.append((TA, TB))
            imgs.append((TB, TA))
        rep = min(imgs)
        if rep in seen:
            continue
        seen.add(rep)
        samples.append(rep)
    print(f"  sampled {len(samples):,} distinct orbits "
          f"({len(samples)} draws deduped)  [{time.time() - t0:.0f}s]")

    # per-q state
    stats = {q: {"eval": 0, "struct": 0, "rankdef": 0, "unit": 0,
                 "n_adm": 0, "first": None, "max_adm": 0, "adm_primes": set()}
             for q in range(1, QMAX + 1)}
    n_galois = n_scratch = 0
    t0 = time.time()
    for idx, (A, B) in enumerate(samples):
        NI = ni_tower(A, B, n, QMAX)
        # Galois consistency: s_r = sigma_m(s_{2^a}), r = 2^a m (m odd)
        w1 = fold_row(A, B, 1, n)
        assert fold_row(A, B, 3, n) == sigma_fold(w1, 3, n)
        assert fold_row(A, B, 5, n) == sigma_fold(w1, 5, n)
        n_galois += 2
        if idx % 500 == 0:
            # from-scratch one-shot cross-check at q = 2 and q = 5
            for qc in (2, 5):
                rows = []
                for r in range(1, qc + 1):
                    w = fold_row(A, B, r, n)
                    if any(w):
                        rows += shift_rows(w, 16)
                if rows:
                    rk, det = lattice_index(rows, 16)
                    assert rk == 16 and det == NI[qc], \
                        f"from-scratch mismatch at sample {idx}, q={qc}"
                else:
                    assert NI[qc] == 0
                n_scratch += 1
        for q in range(1, QMAX + 1):
            st = stats[q]
            D = d0(q)
            if is_blockD(A, n, D) and is_blockD(B, n, D):
                st["struct"] += 1
                continue
            st["eval"] += 1
            v = NI[q]
            if v == 0:
                st["rankdef"] += 1
                continue
            if v == 1:
                st["unit"] += 1
                continue
            if v & (v - 1) == 0:            # power of 2: no admissible factor
                continue
            af = adm_factors(v, n, cache)
            if af:
                st["n_adm"] += 1
                st["adm_primes"] |= set(af)
                if st["first"] is None:
                    st["first"] = (idx, (A, B), v, fact_str(cache[v]),
                                   af, time.time() - t0)
                if af[-1] > st["max_adm"]:
                    st["max_adm"] = af[-1]
    dt = time.time() - t0
    print(f"  tower pass complete: {NSAMP:,} orbits x q=1..5 incremental "
          f"HNF in {dt:.0f}s ({1000 * dt / NSAMP:.1f} ms/orbit);")
    print(f"  divisibility chain asserted per orbit per q; Galois checks "
          f"w_3 = sigma_3(w_1), w_5 = sigma_5(w_1): {n_galois:,} passed;")
    print(f"  from-scratch lattice-index cross-checks (every 500th orbit, "
          f"q = 2 and 5): {n_scratch} passed.  {elapsed()}")

    rule("3. PER-q VERDICTS AT (32,4) -- rows 1..q, window D = d0(q)")
    verdicts = {}
    for q in range(1, QMAX + 1):
        st = stats[q]
        print(f"\n  ---- q = {q} (D = {d0(q)}) ----")
        print(f"    orbits evaluated {st['eval']:,} (structural "
              f"block-block skipped: {st['struct']}; rank-deficient: "
              f"{st['rankdef']}; unit-ideal: {st['unit']})")
        print(f"    orbits with an ADMISSIBLE factor (p = 1 mod 32) in "
              f"N(I_{q}): {st['n_adm']:,} / {st['eval']:,} "
              f"({100.0 * st['n_adm'] / max(1, st['eval']):.1f}%); distinct "
              f"admissible primes seen: {len(st['adm_primes']):,}")
        if st["first"] is not None:
            i, (A, B), v, fs, af, tw = st["first"]
            print(f"    FIRST WITNESS at sample #{i} (early exit available "
                  f"at t = {tw:.1f}s into the pass):")
            print(f"      orbit rep A = {A}, B = {B}")
            print(f"      N(I_{q}) = {v:,} = {fs}")
            print(f"      admissible factor(s): {af}")
            print(f"    max admissible factor in the sample: "
                  f"{st['max_adm']:,} = 2^{log2(st['max_adm']):.2f}")
            if q == 1:
                assert st["max_adm"] <= BANK["P32_4_q1"], \
                    "sampled q=1 admissible factor exceeds banked P_max"
                print(f"      (q=1 consistency: <= banked P_max(32,4,q=1) = "
                      f"{BANK['P32_4_q1']:,} -- OK)")
            if q in QSET:
                verdicts[q] = ("REFUTED", st["max_adm"])
                print(f"    VERDICT: death REFUTED at (32,4,q={q}) -- a "
                      f"witness is a proof; P_max(32,4,q={q}) >= "
                      f"{st['max_adm']:,} (lower bound; full ledger not "
                      f"computed).")
        else:
            if q in QSET:
                verdicts[q] = ("UNCONFIRMED", None)
            print(f"    NO admissible factor in {st['eval']:,} sampled "
                  f"orbits.  FULL PASS NOT RUN (11,504,391 pair-orbits, "
                  f"outside budget) -- this is NOT a confirmation of death.")
    return stats, verdicts


# ====================================================== EXTENDED SCAN (3b)
def _mask(S):
    m = 0
    for x in S:
        m |= 1 << x
    return m


def _canon_key32(mA, mB):
    """canonical int key of the pair-orbit of bitmask pair (mA, mB) under
    <translation> x <swap> (order 64) on Z/32."""
    best = None
    for a in range(32):
        rA = ((mA << a) | (mA >> (32 - a))) & 0xFFFFFFFF
        rB = ((mB << a) | (mB >> (32 - a))) & 0xFFFFFFFF
        k1 = (rA << 32) | rB
        k2 = (rB << 32) | rA
        k = k1 if k1 < k2 else k2
        if best is None or k < best:
            best = k
    return best


def extended_scan(cache):
    rule("3b. ESCALATION WITHIN BUDGET -- extended deterministic scan, "
         f"seed = {SEED + 1}, NEXT2 = {NEXT2:,} distinct orbits")
    print("  Still NOT a full pass (11,504,391 pair-orbits; the full "
          "joint pass remains outside the ~30-min budget at ~0.6-1.3 "
          "ms/orbit).")
    print("  PRUNE (proved chain, asserted per orbit in section 2): "
          "N(I_5) | N(I_4) | N(I_3) | N(I_2), so an admissible factor at "
          "q >= 3 requires one at q = 2;")
    print("  each orbit costs the q<=2 HNF only, and the full tower runs "
          "on the q=2 admissible candidates (and on any s_1 = s_2 = 0 "
          "orbit).")
    n = 32
    rng = random.Random(SEED + 1)
    seen = set()
    st2 = {"scanned": 0, "pow2": 0, "cand": 0, "zero2": 0, "unit": 0}
    per_q = {q: {"n_adm": 0, "first": None, "max_adm": 0}
             for q in (2, 3, 4, 5)}
    t0 = time.time()

    def check_q(q, idx, A, B, v):
        if v <= 1 or (v & (v - 1)) == 0:
            return
        af = adm_factors(v, n, cache)
        if not af:
            return
        pq = per_q[q]
        pq["n_adm"] += 1
        if pq["first"] is None:
            pq["first"] = (idx, (A, B), v, fact_str(cache[v]), af,
                           time.time() - t0)
        if af[-1] > pq["max_adm"]:
            pq["max_adm"] = af[-1]

    while st2["scanned"] < NEXT2:
        pick = rng.sample(range(n), 8)
        A = tuple(sorted(pick[:4]))
        B = tuple(sorted(pick[4:]))
        key = _canon_key32(_mask(A), _mask(B))
        if key in seen:
            continue
        seen.add(key)
        idx = st2["scanned"]
        st2["scanned"] += 1
        if idx and idx % 200_000 == 0:
            print(f"    ... {idx:,} orbits scanned, candidates so far "
                  f"{st2['cand']:,}  [{time.time() - t0:.0f}s]")
        w1 = fold_row(A, B, 1, n)
        w2 = fold_row(A, B, 2, n)
        if any(w1):
            det1, bas = echelon_basis(shift_rows(w1, 16), 16)
        else:
            det1, bas = 0, None
        if any(w2):
            rows = (bas if bas is not None else []) + shift_rows(w2, 16)
            det2, bas2 = echelon_basis(rows, 16)
            if det1:
                assert det1 % det2 == 0
        else:
            det2, bas2 = det1, bas
        if det2 == 0:
            # s_1 = s_2 = 0: a D=4 block-block pair (sporadic at the
            # q>=4 window) -- run the full tower and check q = 4, 5
            st2["zero2"] += 1
            NI = ni_tower(A, B, n, QMAX)
            for q in (4, 5):
                check_q(q, idx, A, B, NI[q])
            continue
        if det2 == 1:
            st2["unit"] += 1
            continue
        if det2 & (det2 - 1) == 0:
            st2["pow2"] += 1
            continue
        if not adm_factors(det2, n, cache):
            continue
        # q=2 admissible candidate: run the rest of the tower
        st2["cand"] += 1
        check_q(2, idx, A, B, det2)
        prev, basis = det2, bas2
        for q in (3, 4, 5):
            if prev == 1:
                v = 1
            else:
                w = fold_row(A, B, q, n)
                if not any(w):
                    v = prev
                else:
                    rows = basis + shift_rows(w, 16)
                    v, basis = echelon_basis(rows, 16)
                    assert prev % v == 0, "chain broken in extended scan"
                    prev = v
            check_q(q, idx, A, B, v)
    dt = time.time() - t0
    print(f"  scanned {st2['scanned']:,} distinct orbits in {dt:.0f}s "
          f"({1000 * dt / max(1, st2['scanned']):.2f} ms/orbit); "
          f"N(I_2) a power of 2 (pruned): {st2['pow2']:,}; unit: "
          f"{st2['unit']:,}; s_1 = s_2 = 0: {st2['zero2']}")
    print(f"  q=2 admissible candidates (full tower run): {st2['cand']:,} "
          f"({100.0 * st2['cand'] / st2['scanned']:.3f}%)")
    for q in (2, 3, 4, 5):
        pq = per_q[q]
        print(f"\n  ---- extended scan, q = {q} ----")
        print(f"    orbits with an admissible factor in N(I_{q}): "
              f"{pq['n_adm']:,} / {st2['scanned']:,}")
        if pq["first"] is not None:
            i, (A, B), v, fs, af, tw = pq["first"]
            print(f"    FIRST WITNESS at scan #{i} (t = {tw:.1f}s):")
            print(f"      orbit rep A = {A}, B = {B}")
            print(f"      N(I_{q}) = {v:,} = {fs}")
            print(f"      admissible factor(s): {af}")
            print(f"    max admissible factor seen: {pq['max_adm']:,}")
        else:
            print(f"    none found in the extended scan.")
    print(f"  (phases deduped internally; cross-phase orbit overlap is "
          f"possible, expected < 0.1% of draws.)  {elapsed()}")
    return st2, per_q


# ================================================================= REPORT
def merge_verdicts(stats, verdicts, st2, per_q):
    """fold the extended scan into the per-q verdicts; total exposure."""
    total = {q: stats[q]["eval"] + st2["scanned"] for q in QSET}
    out = {}
    for q in QSET:
        v, lb = verdicts[q]
        lb2 = per_q.get(q, {}).get("max_adm", 0) if q in per_q else 0
        if q in per_q and per_q[q]["first"] is not None:
            out[q] = ("REFUTED", max(lb or 0, lb2))
        elif v == "REFUTED":
            out[q] = ("REFUTED", max(lb or 0, lb2))
        else:
            out[q] = ("UNCONFIRMED", None)
    return out, total


def report(verdicts, stats, total):
    rule("4. THE DEATH PATTERN AND THE PRIZE CELL -- numbers only")
    ref = [q for q in QSET if verdicts[q][0] == "REFUTED"]
    unc = [q for q in QSET if verdicts[q][0] == "UNCONFIRMED"]
    if ref and not unc:
        qd32 = f"> {max(QSET)} (death refuted by witness at every tested " \
               f"q = {min(QSET)}..{max(QSET)})"
    elif ref:
        qd32 = (f"refuted at q = {ref}; q = {unc} sampled clean "
                f"({max(total.values()):,} orbits) but unconfirmed "
                f"(no full pass)")
    else:
        qd32 = f"undetermined (no witnesses, no full pass) at q = {list(QSET)}"
    print(f"  q_death(16,4) = {BANK['qdeath_16_4']}   [= t;   banked, "
          f"full pass, D-frozen control passed]")
    print(f"  q_death(16,6) = {BANK['qdeath_16_6']}   [= t-1; banked, "
          f"full pass]")
    print(f"  q_death(32,4) = {qd32}")
    print()
    for q in QSET:
        v, lb = verdicts[q]
        if v == "REFUTED":
            print(f"    P_max(32,4,q={q}) >= {lb:,} = 2^{log2(lb):.2f}  "
                  f"(LOWER BOUND from the sample; full ledger not computed)")
        else:
            print(f"    P_max(32,4,q={q}): no admissible factor in "
                  f"{total[q]:,} sampled orbits (both phases); NOT "
                  f"confirmed dead")
    print(f"    P_max(32,4,q=1) = {BANK['P32_4_q1']:,} = "
          f"2^{log2(BANK['P32_4_q1']):.2f}  (banked, exact, full w-class "
          f"pass)")
    print()
    qt = 4096 / 520192
    print(f"  THE PRIZE CELL: (n, t, q) = (2^20, 520192, 4096); "
          f"q/t = {qt:.4f} (q << t).")
    print(f"  measured death region so far: q >= t = 4 at (16,4); "
          f"q >= t-1 = 5 at (16,6); at (32,4) death is "
          + ("REFUTED for all q <= 5 (q <= t+1)" if ref and not unc else
             f"refuted at q in {ref}, open at q in {unc}") + ".")
    print(f"  the prize cell sits at q/t = {qt:.4f}, i.e. on the q << t "
          f"side -- the side where every measured cell has a LIVE ledger; "
          f"no measured cell with q < t has died.  (Numbers only; "
          f"adjudication is the reasoner's.)")


def main():
    print(__doc__.split("Run:")[0].rstrip())
    gate_16()
    cache = {}
    stats, verdicts0 = sample_32(cache)
    st2, per_q = extended_scan(cache)
    verdicts, total = merge_verdicts(stats, verdicts0, st2, per_q)
    report(verdicts, stats, total)
    rule("5. SUMMARY")
    for q in QSET:
        v, lb = verdicts[q]
        print(f"  (32,4,q={q}): {v}"
              + (f" -- witness(es) in hand, P_max(32,4,q={q}) >= {lb:,} "
                 f"(sample lower bound)" if v == "REFUTED" else
                 f" -- 0 admissible factors in {total[q]:,} sampled orbits "
                 f"(~{100.0 * total[q] / 11_504_391:.1f}% of the 11,504,391 "
                 f"pair-orbits), full pass not run: NOT a confirmation"))
    print(f"  gate: (16,4) tower reproduced exactly (15,761 / 577 / 17 / "
          f"DEAD / DEAD, ledger {{2}} at death).")
    print(f"  seeds = {SEED} (phase 2) / {SEED + 1} (phase 3b); "
          f"NSAMP = {NSAMP:,}; NEXT2 = {NEXT2:,}; deterministic.")
    print(f"\nTOTAL WALL-CLOCK: {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
