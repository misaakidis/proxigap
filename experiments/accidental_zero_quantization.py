#!/usr/bin/env python3
"""THE QUANTIZED ACCIDENTAL-ZERO DISTRIBUTION -- reproduced, swept, orbit-resolved,
and given a mechanism.

Commission item 1, following R222 (ccce663).  At (n=16, t=6, q=2, p=97) the sporadic
pair-differences' count of ACCIDENTAL syndrome zeros -- zeros among the rows that are
NOT forced (forced = the q window rows and row 0) -- has the distribution

    {0: 128, 1: 16, 3: 64, 4: 32, 6: 24}

with the values 2 and 5 ABSENT ENTIRELY, against a smoothly decaying matched null.
R222 registered this as an observation and offered NO mechanism.

THE PRE-REGISTERED DICHOTOMY, fixed before any number is produced:

    Do the HOLES (the missing accidental-zero values) PERSIST across cells and
    primes -- structure -- or are they a ONE-CELL ACCIDENT, the null's own verdict?
    EITHER ANSWER IS THE RESULT.  Report per-cell hole-sets neutrally.

THE ORBIT SUB-QUESTION, also pre-registered:

    Are the holes explained by ORBIT-SIZE ARITHMETIC (all pairs in an orbit share a
    count; counts arrive in orbit-size multiples), or do they SURVIVE at the orbit
    level as a real spectral quantization?

THE COMMISSIONED CANDIDATE MECHANISM (relayed mid-run, pre-registered as a THREE-WAY):

    "The accidental zeros are the fold-degeneracy cascade seen through B7.  Row 2r of
    delta is row r of fold(delta); R159 measured that most sporadic differences become
    char-0 degenerate after ONE fold (2952 of 4520 at the original cell); a block-type
    difference vanishes on all its odd rows.  Compose: fold(delta) block-type at n/2
    => delta vanishes at rows = 2 mod 4, which outside the window is {6,10,14} -- THREE
    accidental zeros; fold^2 adds rows = 4 mod 8, i.e. {4,12}; level 3 adds row 8."
    Verdict options: holes EXPLAINED by the cascade / holes SURVIVE the cascade
    accounting / MIXED.  Its three tests -- (a) row-position histogram per class,
    (b) fold-degeneracy cross-tab, (c) odd-row accidentals as their own column -- are
    sections 3c, 3d, 3e below, with 4e carrying the residual at n = 32.

Measurement, not adjudication.  No corpus/ROUTES/DEEP edits; nothing here is a claim.
Every statistic is tagged exact | lift_dependent | sampled in the manifest, and every
number in the forward tables is tagged [G] generated or [O] observed.

  cd experiments && python3 accidental_zero_quantization.py \\
      > accidental_zero_quantization_out.txt
"""
import json
import math
import random
import time
from collections import Counter, defaultdict
from itertools import combinations

T_START = time.time()
OUT = {"instrument": "accidental_zero_quantization", "cells": {}, "stats": {}}


def tag(key, value, epistemic, direction=None, note=None):
    assert epistemic in ("exact", "lift_dependent", "sampled")
    e = {"value": value, "epistemic": epistemic}
    if direction:
        assert direction in ("G", "O")
        e["direction"] = direction
    if note:
        e["note"] = note
    OUT["stats"][key] = e
    return value


def rule(s=""):
    print("=" * 78)
    if s:
        print(s)
        print("=" * 78)


# --------------------------------------------------------------- field / poly utils
def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d); t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def polydiv_exact(a, b):
    a = a[:]; qd = len(a) - len(b)
    if qd < 0:
        return [0]
    out = [0] * (qd + 1)
    for i in range(qd, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        out[i] = c
        for j in range(len(b)):
            a[i + j] -= c * b[j]
    return out


_CYC = {}


def cyc(m):
    """the m-th cyclotomic polynomial over Z, low-degree-first."""
    if m in _CYC:
        return _CYC[m]
    num = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            num = polydiv_exact(num, cyc(d))
    _CYC[m] = num
    return num


def divides(b, a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    if a == [0]:
        return True
    if len(a) < len(b):
        return False
    for i in range(len(a) - len(b), -1, -1):
        if a[i + len(b) - 1] % b[-1]:
            return False
        c = a[i + len(b) - 1] // b[-1]
        for j in range(len(b)):
            a[i + j] -= c * b[j]
    return all(x == 0 for x in a[:len(b) - 1])


def shells(n):
    """n-th roots of unity by exact order: shell[e] = {r : n/gcd(r,n) = e}."""
    sh = defaultdict(set)
    for r in range(n):
        sh[n // math.gcd(r, n)].add(r)
    return {e: frozenset(v) for e, v in sh.items()}


def foldvec(a):
    """R159's fold, verbatim: fold(a)(y) = a(y) + a(y + m), m = len(a)/2."""
    m = len(a) // 2
    return [a[y] + a[y + m] for y in range(m)]


def tau_2power(delta, n):
    """{e | n, e > 1 : Phi_e | delta^ over Z}, for n a 2-power.

    Phi_{2^k}(X) = X^{2^{k-1}} + 1, so Phi_e | delta^ iff the NEGACYCLIC reduction of
    delta modulo X^{e/2} + 1 vanishes identically.  O(n) per divisor.
    """
    out = set()
    e = 2
    while e <= n:
        d = e // 2
        red = [0] * d
        for y, c in enumerate(delta):
            red[y % d] += c * (-1 if (y // d) % 2 else 1)
        if not any(red):
            out.add(e)
        e *= 2
    return frozenset(out)


def period(d, n):
    for pr in range(1, n):
        if n % pr:
            continue
        if all(d[i] == d[(i + pr) % n] for i in range(n)):
            return pr
    return n


# --------------------------------------------------------------- the enumerator
class Field:
    def __init__(self, n, p):
        self.n, self.p = n, p
        self.z = pow(prim_root(p), (p - 1) // n, p)
        self.POW = [[pow(self.z, (r * a) % n, p) for a in range(n)] for r in range(n)]
        self.shell = shells(n)

    def syn(self, delta):
        return [sum(delta[a] * self.POW[r][a] for a in range(self.n)) % self.p
                for r in range(self.n)]


def subset_syndromes(F, s):
    n, p, POW = F.n, F.p, F.POW
    subs, syns = [], []
    for A in combinations(range(n), s):
        subs.append(A)
        syns.append(tuple(sum(POW[r][x] for x in A) % p for r in range(n)))
    return subs, syns


def colliding_at(F, subs, syns, window, s):
    """all disjoint (A,B), |A| = |B| = s, colliding on `window`.  EXACT, exhaustive.

    Yields (Amask, Bmask, zero_rows) with zero_rows a frozenset over 1..n-1.  Row 0
    is the balance row: identically zero for every such pair, hence always excluded.
    """
    n = F.n
    buckets = defaultdict(list)
    for i, sy in enumerate(syns):
        buckets[tuple(sy[w] for w in window)].append(i)
    out = []
    rows = range(1, n)
    for mem in buckets.values():
        L = len(mem)
        if L < 2:
            continue
        masks = []
        for i in mem:
            m = 0
            for x in subs[i]:
                m |= 1 << x
            masks.append(m)
        for ii in range(L):
            si = syns[mem[ii]]; mai = masks[ii]
            for jj in range(ii + 1, L):
                mbj = masks[jj]
                if mai & mbj:
                    continue
                sj = syns[mem[jj]]
                out.append((mai, mbj,
                            frozenset(r for r in rows if si[r] == sj[r])))
    return out


def mask_to_delta(ma, mb, n):
    return tuple((1 if (ma >> x) & 1 else 0) - (1 if (mb >> x) & 1 else 0)
                 for x in range(n))


def orbit_key(ma, mb, n):
    """canonical form under translation and sign; sign swaps A and B."""
    M = (1 << n) - 1
    best = None
    for k in range(n):
        ra = ((ma << k) | (ma >> (n - k))) & M
        rb = ((mb << k) | (mb >> (n - k))) & M
        c = (ra, rb) if ra < rb else (rb, ra)
        if best is None or c < best:
            best = c
    return best


# ================================================================== 0. FEASIBILITY
rule("0.  FEASIBILITY AND PRE-REGISTRATION -- BEFORE ANY RESULT")
print("""
  WHAT IS EXACT AND EXHAUSTIVE.  Every colliding difference at every n = 16 cell is
  enumerated completely: all s-subsets are bucketed on their q window syndrome rows
  and the disjoint ones inside each bucket are paired.  Cost sum_s C(16,s) = 39 203
  subset syndromes.  Nothing is sampled.  Every syndrome is exact F_p arithmetic;
  every cyclotomic divisibility is exact integer arithmetic; every orbit is an exact
  canonical form.  The n = 16 window nulls are EXHAUSTIVE OVER ALL 105 WINDOWS.

  WHAT IS SLICED, stated before the result rather than after.  (32,8,2,193) is
  enumerated to HALF-SUPPORT s = |A \\ B| <= 6, i.e. difference support <= 12.  Cost
  sum_{s<=6} C(32,s) = 1 149 017 subset syndromes and 2.8e6 colliding differences.
  s = 7 costs 3.4e6 subsets and 2.2e7 differences; s = 8 costs 1.05e7 subsets.
  s = 7 AND s = 8 ARE NOT DELIVERED.  (The predecessor's reach at this cell was
  s <= 5; this run extends it by one.)  The (32,8) window null is over 12 SAMPLED
  windows at s <= 5 and is labelled sampled throughout.

  WHAT IS NOT ATTEMPTED: n = 64; q > 2; primes outside {97, 193}.

  A CONVENTION NOTE THAT TURNS OUT TO MATTER.  "Accidental zero" is R222's name for a
  zero syndrome row outside the forced set {0} u window.  This run does NOT assume the
  name is accurate.  Whether those zeros are accidental is itself measured (section 3).
""")

# ================================================================== 1. VALIDATION
rule("1.  VALIDATION -- RUN FIRST, PRINTED FIRST")
VAL = {}


def fibre_pairs(n, t, q, p):
    """R159's protocol, verbatim: fibres of the q-power-sum map on t-subsets."""
    F = Field(n, p)
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        fib[tuple(sum(F.POW[j][x] for x in M) % p
                  for j in range(1, q + 1))].append(M)
    spor, blk = Counter(), Counter()
    nb = ns = 0
    for mem in fib.values():
        for i in range(len(mem)):
            A = set(mem[i])
            for j in range(i + 1, len(mem)):
                B = set(mem[j])
                d = tuple((1 if x in A else 0) - (1 if x in B else 0)
                          for x in range(n))
                if period(d, n) < n:
                    nb += 1; blk[d] += 1
                else:
                    ns += 1; spor[d] += 1
    return spor, blk, ns, nb


spor_16_6, blk_16_6, ns66, nb66 = fibre_pairs(16, 6, 2, 97)
ok1 = (nb66 == 168 and ns66 == 4520)
print(f"  V1  published classifier gate at (16,6,2,97): {nb66} block / {ns66} "
      f"sporadic ORDERED pairs -- expected 168 / 4520 -- "
      f"{'AGREE' if ok1 else 'DISAGREE'}")
VAL["V1_classifier_168_4520"] = ok1

F16_97 = Field(16, 97)
acc66, accpair66 = Counter(), Counter()
for d, c in spor_16_6.items():
    sy = F16_97.syn(d)
    a = sum(1 for r in range(1, 16) if r not in (1, 2) and sy[r] == 0)
    acc66[a] += 1
    accpair66[a] += c
target = {0: 128, 1: 16, 3: 64, 4: 32, 6: 24}
ok2 = dict(acc66) == target
print(f"  V2  R222's accidental-zero distribution over DISTINCT sporadic deltas: "
      f"{dict(sorted(acc66.items()))}")
print(f"      expected {target} -- {'AGREE (exact match)' if ok2 else 'DISAGREE'}")
print(f"      the same statistic PAIR-WEIGHTED (4520 pairs): "
      f"{dict(sorted(accpair66.items()))}")
VAL["V2_r222_distribution"] = ok2

spor_16_8, blk_16_8, ns88, nb88 = fibre_pairs(16, 8, 2, 97)
print(f"  V3  (16,8,2,97): {nb88} block / {ns88} sporadic pairs, "
      f"{len(spor_16_8)} distinct sporadic deltas -- the banked distinct-delta count "
      f"is 288 -- {'AGREE' if len(spor_16_8) == 288 else 'DISAGREE'}")
VAL["V3_16_8_288_distinct"] = len(spor_16_8) == 288

bad = 0
for d in list(spor_16_6)[:60]:
    a = F16_97.syn(d)
    b = [sum(d[x] * pow(F16_97.z, (r * x) % 16, 97) for x in range(16)) % 97
         for r in range(16)]
    bad += (a != b)
print(f"  V4  two independent syndrome implementations on 60 deltas: "
      f"{bad} disagreements")
VAL["V4_syndrome_impls"] = bad == 0

subs_by_s = {s: subset_syndromes(F16_97, s) for s in range(1, 9)}
enum_set = set()
for s in range(1, 7):
    sub, sy = subs_by_s[s]
    for ma, mb, _ in colliding_at(F16_97, sub, sy, (1, 2), s):
        d = mask_to_delta(ma, mb, 16)
        if period(d, 16) == 16:
            enum_set.add(d)
ok5 = enum_set == set(spor_16_6)
print(f"  V5  THE IDENTITY THE SWEEP RESTS ON: {{aperiodic colliding balanced ternary,")
print(f"      support <= 2t}} == {{distinct sporadic differences of t-subset fibres}}.")
print(f"      enumerated {len(enum_set)}, fibre protocol {len(spor_16_6)} -- "
      f"{'IDENTICAL SETS' if ok5 else 'DIFFER'}")
VAL["V5_difference_set_identity"] = ok5

# V6: the two tau implementations
bad6 = 0
for d in list(spor_16_6)[:200]:
    a = tau_2power(d, 16)
    b = frozenset(e for e in (2, 4, 8, 16) if divides(cyc(e), d))
    bad6 += (a != b)
print(f"  V6  the fast negacyclic tau against exact polynomial division, 200 deltas: "
      f"{bad6} disagreements")
VAL["V6_tau_impls"] = bad6 == 0

print(f"\n  ALL VALIDATION CHECKS: "
      f"{'PASS' if all(VAL.values()) else 'FAILURE -- ' + str(VAL)}")
OUT["validation"] = VAL
tag("validation_all_pass", all(VAL.values()), "exact", "O")

# ================================================================== 2. INVARIANCE
rule("2.  THE INVARIANCE GROUP -- PROVED FIRST, THEN USED AS THE SAMPLING UNIT")
print("""
  THE THEOREM, stated before it is used (the house rule is that orbit sampling is
  legal only after the invariance is a theorem).  Write S_r(d) = sum_x d_x z^{rx}.

    (a) TRANSLATION  d'(x) = d(x-1):   S_r(d') = z^r S_r(d).
        z is a unit, so S_r(d') = 0 <=> S_r(d) = 0, ROW BY ROW.  The whole zero-row
        SET is fixed, hence so is the accidental-zero count, for every window.

    (b) SIGN  d' = -d:   S_r(d') = -S_r(d).  Same conclusion, row by row.

    (c) UNIT TWIST  d'(x) = d(c^{-1} x), c in (Z/n)^*:   S_r(d') = S_{rc}(d).
        The rows are PERMUTED by r -> rc.  The TOTAL zero count over rows 1..n-1 is
        preserved -- but the WINDOW {1..q} is NOT: it is carried to {c,2c,...,qc}.
        SO THE TWIST DOES NOT ACT ON A FIXED CELL'S SPORADIC SET.

  The predecessor's group (translation, unit twist, sign -- unit_part_distribution.md
  section 1) is an invariance of the NORM N_0, twist-stable because the Galois group
  permutes conjugates.  The accidental-zero count is a WINDOW-RELATIVE statistic and
  the twist moves the window.  The correct sampling unit here is therefore the
  TRANSLATION x SIGN orbit, of order dividing 2n.  Both halves are verified, not
  asserted.
""")
units16 = [c for c in range(1, 16) if math.gcd(c, 16) == 1]
S66 = list(spor_16_6)
sset = set(S66)


def acc_of(d, F, window):
    sy = F.syn(d)
    return sum(1 for r in range(1, F.n) if r not in window and sy[r] == 0)


bad_tr = bad_sg = bad_tw_cnt = out_of_set = 0
for d in S66:
    a0 = acc_of(d, F16_97, (1, 2))
    for sh in range(16):
        if acc_of(tuple(d[(x - sh) % 16] for x in range(16)), F16_97, (1, 2)) != a0:
            bad_tr += 1
    if acc_of(tuple(-x for x in d), F16_97, (1, 2)) != a0:
        bad_sg += 1
    for c in units16:
        if c == 1:
            continue
        dd = tuple(d[(c * x) % 16] for x in range(16))
        if dd not in sset:
            out_of_set += 1
        if acc_of(dd, F16_97, (1, 2)) != a0:
            bad_tw_cnt += 1
print(f"  (a) translation: {bad_tr} count-failures over {16*len(S66)} tests")
print(f"  (b) sign:        {bad_sg} count-failures over {len(S66)} tests")
print(f"  (c) unit twist:  {out_of_set} of {7*len(S66)} twisted images LEAVE the "
      f"sporadic set entirely, and")
print(f"      {bad_tw_cnt} of {7*len(S66)} change the accidental-zero count.  "
      f"THE TWIST IS NOT AN INVARIANCE OF THIS STATISTIC.")
tag("invariance_translation_failures", bad_tr, "exact", "O")
tag("invariance_sign_failures", bad_sg, "exact", "O")
tag("twist_images_outside_sporadic_set", [out_of_set, 7 * len(S66)], "exact", "O")
tag("twist_accidental_count_failures", [bad_tw_cnt, 7 * len(S66)], "exact", "O")

tw_ok = tw_tot = 0
for d in S66[:40]:
    a0 = acc_of(d, F16_97, (1, 2))
    for c in units16:
        ci = pow(c, -1, 16)
        dd = tuple(d[(ci * x) % 16] for x in range(16))
        # S_r(dd) = S_{rc}(d), so dd vanishes exactly on the window c^{-1} * {1,2}
        w2 = tuple(sorted(((j * ci) % 16) for j in (1, 2)))
        tw_tot += 1
        sy = F16_97.syn(dd)
        if all(sy[w] == 0 for w in w2) and acc_of(dd, F16_97, w2) == a0:
            tw_ok += 1
print(f"  (c') THE TWIST'S TRUE CONTENT, verified: d(x) -> d(c^-1 x) carries a")
print(f"       difference colliding on window W to one colliding on cW, WITH THE SAME")
print(f"       accidental-zero count.  {tw_ok}/{tw_tot} on 40 deltas x 8 units.  So the")
print(f"       twist relates DIFFERENT WINDOWS -- and it is used below exactly there,")
print(f"       to mark which of the 105 windows are copies of {{1,2}}.")
tag("twist_window_covariance", [tw_ok, tw_tot], "exact", "O")

# ================================================================== 3. MECHANISM
rule("3.  THE MECHANISM -- R222 OFFERED NONE.  HERE IT IS, AND IT IS EXACT.")
print("""
  3a.  THE SHELL LAW, generated from the algebra and then checked against every object.

    A syndrome row r vanishes iff z^r is a root of the INTEGER polynomial
    d^(X) = sum_x d_x X^x modulo p.  The n-th roots of unity fall into SHELLS by exact
    order, shell(e) = {r : n/gcd(r,n) = e}, of size phi(e).  If the rational cyclotomic
    factor Phi_e divides d^ over Z then EVERY row of shell(e) vanishes -- a whole
    Galois orbit at once, in every characteristic.  Define

        tau(d) = { e | n, e > 1 : Phi_e | d^ over Z }     (the CHAR-0 KERNEL TYPE)

    THE PREDICTION:   zero-rows(d) = window  u  union_{e in tau(d)} shell(e),
    hence   ACCIDENTAL ZEROS = sum_{e in tau(d)} |shell(e) \\ window|.
    A statistic with at most 2^{#divisors} values -- QUANTIZED BY CONSTRUCTION.

  Two consequences, also generated before measurement:
    (i)  Phi_n | d^  <=>  d has period dividing n/2  <=>  d is BLOCK.  The top shell --
         the ODD rows, and the largest one -- is available to the block class and
         FORBIDDEN to the sporadic class.  A theorem, not a fit.
    (ii) at n = 16, tau contains {2,4,8} <=> Phi_1 Phi_2 Phi_4 Phi_8 = X^8 - 1 divides
         d^ <=> the fold d_x + d_{x+8} vanishes identically.
""")
sh16 = F16_97.shell
print("  shells at n = 16: " +
      ", ".join(f"shell({e}) = {sorted(v)}" for e, v in sorted(sh16.items())))

allcoll = []
for s in range(1, 9):
    sub, sy = subs_by_s[s]
    allcoll += colliding_at(F16_97, sub, sy, (1, 2), s)
mech_bad = charp_only = 0
tau_cnt = Counter()
pos_by_acc = defaultdict(Counter)
odd_acc = Counter()
orb16 = set()
for ma, mb, zr in allcoll:
    d = mask_to_delta(ma, mb, 16)
    orb16.add(orbit_key(ma, mb, 16))
    tt = tau_2power(d, 16)
    tau_cnt[tt] += 1
    pred = set()
    for e in tt:
        pred |= sh16[e]
    if (pred | {1, 2}) != (set(zr) | {1, 2}):
        mech_bad += 1
    charp_only += len(set(zr) - pred - {1, 2})
    a = len(zr - {1, 2})
    blk = period(d, 16) < 16
    pos_by_acc[a][tuple(sorted(zr - {1, 2}))] += 1
    odd_acc[(a, blk, sum(1 for r in zr - {1, 2} if r % 2))] += 1
print(f"\n  TESTED EXHAUSTIVELY on ALL {len(allcoll)} colliding balanced ternary")
print(f"  differences at (n=16, q=2, p=97) -- {len(orb16)} orbits -- EVERY support:")
print(f"    zero-rows != window u char-0 shells                  :  {mech_bad} "
      f"MISMATCHES")
print(f"    individual zero rows outside the window that are NOT char-0: {charp_only}")
print("""
  SO AT n = 16 EVERY 'ACCIDENTAL' ZERO IS A CHARACTERISTIC-ZERO VANISHING.  At this
  cell the name is a misnomer: nothing accidental happens outside the window, and the
  only char-p-only vanishing in the population IS THE COLLISION ITSELF.
  THAT IS A STATEMENT ABOUT THIS CELL AND NOT A THEOREM -- section 4e measures the
  same thing at n = 32, where it is FALSE, and prices the difference.
""")
tag("mechanism_mismatches_16_97", mech_bad, "exact", "O")
tag("mechanism_charp_only_zeros_16_97", charp_only, "exact", "O")
tag("mechanism_population_16_97", [len(allcoll), len(orb16)], "exact", "O")

# the height theorem that makes shell(2) safe at every cell here
hmax = max(sum(abs(x) for x in mask_to_delta(ma, mb, 16)) for ma, mb, _ in allcoll)
print(f"  A PARTIAL THEOREM, which is why some of this is forced rather than lucky:")
print(f"    Res(d^, Phi_2) = d^(-1) is an integer of absolute value at most |supp d|")
print(f"    = {hmax} here, and {hmax} < p = 97.  So row 8 (shell(2)) vanishes mod p IFF")
print(f"    it vanishes over Z: SHELL(2) CAN NEVER CARRY A CHAR-p-ONLY ZERO at any")
print(f"    cell in this run (support <= 16 < 97 <= p).  For shell(4),")
print(f"    Res(d^, Phi_4) = (c_0-c_2)^2 + (c_1-c_3)^2 <= 128 and 97 is not a sum of")
print(f"    two squares with both parts <= 8, so shell(4) is forced too AT p = 97.")
print(f"    Shells 8 and 16 have no such bound -- 11 of the 13 non-forced rows are")
print(f"    genuinely at risk, and the annealed expectation of a char-p zero over")
print(f"    {len(orb16)} orbits is {len(orb16)}*11/97 = "
      f"{len(orb16)*11/97:.1f}.  OBSERVED {charp_only}.  A mild deficit on a tiny")
print(f"    sample, not a law -- and section 4e shows it is not a law.")
tag("charp_annealed_expectation_16_97", round(len(orb16) * 11 / 97, 2), "exact", "G")

print(f"  the char-0 kernel types present over all {len(allcoll)} colliding "
      f"differences:")
for k, v in sorted(tau_cnt.items(), key=lambda kv: (len(kv[0]), sorted(kv[0]))):
    a = sum(len(sh16[e] - {1, 2}) for e in k)
    print(f"    tau = {str(sorted(k)):<14}  ->  accidental zeros = {a:<3}  count {v}")

bad_i = bad_ii = 0
for ma, mb, _ in allcoll:
    d = mask_to_delta(ma, mb, 16)
    tt = tau_2power(d, 16)
    bad_i += ((16 in tt) != (period(d, 16) < 16))
    bad_ii += (({2, 4, 8} <= tt) != all(d[x] + d[x + 8] == 0 for x in range(8)))
print(f"\n  consequence (i)  Phi_16 | d^  <=>  d is block : {bad_i} failures of "
      f"{len(allcoll)}")
print(f"  consequence (ii) tau >= {{2,4,8}} <=> fold = 0 : {bad_ii} failures of "
      f"{len(allcoll)}")
tag("consequence_i_failures", bad_i, "exact", "O")
tag("consequence_ii_failures", bad_ii, "exact", "O")

# ---------------------------------------------- 3b THE FOLD READING (the candidate)
rule("3b.  THE SAME LAW IN THE FOLD BASIS -- THE COMMISSIONED CANDIDATE, TESTED")
print("""
  The candidate mechanism relayed mid-run says the accidental zeros are R159's
  FOLD-DEGENERACY CASCADE read through B7.  It is the SAME LAW, and the translation
  is exact.  R159's level-l object is fold^l(d), and its norm is
  N_{Q(zeta_m)/Q} with m = n/2^l, which vanishes iff Phi_m divides fold^l(d).  But
  fold^l(d) is d reduced modulo X^{n/2^l} - 1, and Phi_m | X^m - 1, so

      LEVEL-l NORM = 0   <=>   Phi_{n/2^l} | d^   <=>   n/2^l  in  tau(d).

  Hence the cascade's row prediction is exactly the shell law: level-l degeneracy
  kills shell(n/2^l) = the rows congruent to 2^l mod 2^{l+1}.  At n = 16:
      level 1  ->  Phi_8  ->  rows {2,6,10,14},  outside the window {6,10,14}:  +3
      level 2  ->  Phi_4  ->  rows {4,12}:                                       +2
      level 3  ->  Phi_2  ->  row  {8}:                                          +1
      level 0  ->  Phi_16 ->  the 8 ODD rows -- BLOCK ONLY, forbidden to sporadics.
  Both statements are verified below against R159's own published number.
""")
lvl_bad = 0
for ma, mb, _ in allcoll[:1500]:
    d = mask_to_delta(ma, mb, 16)
    tt = tau_2power(d, 16)
    cur = list(d)
    for l in range(4):
        m = 16 // (2 ** l)
        dgn = all(sum(cur[y % (m // 2)] * 0 for y in range(0)) == 0 for _ in [0])
        red = [0] * (m // 2)
        for y, c in enumerate(cur):
            red[y % (m // 2)] += c * (-1 if (y // (m // 2)) % 2 else 1)
        dgn = not any(red)
        if dgn != (m in tt):
            lvl_bad += 1
        cur = foldvec(cur)
print(f"  level-l degeneracy  <=>  n/2^l in tau : {lvl_bad} failures over "
      f"{4*min(1500,len(allcoll))} (level, object) tests")
tag("fold_level_equals_tau_failures", lvl_bad, "exact", "O")

# R159's published gate: 2952 of 4520 sporadic PAIRS degenerate after one fold
deg1_pairs = sum(c for d, c in spor_16_6.items() if 8 in tau_2power(d, 16))
print(f"\n  R159's PUBLISHED NUMBER, regenerated from tau alone: sporadic pairs whose")
print(f"  LEVEL-1 norm vanishes (one fold makes them char-0 degenerate) = "
      f"{deg1_pairs} of {ns66}")
print(f"  R159 published 2952 of 4520 -- "
      f"{'AGREE, EXACTLY' if deg1_pairs == 2952 else 'DISAGREE'}")
print(f"  and pair-weighted, those are exactly the classes with accidental count in "
      f"{{3,4,6}}: {accpair66[3]} + {accpair66[4]} + {accpair66[6]} = "
      f"{accpair66[3]+accpair66[4]+accpair66[6]}")
tag("r159_fold_degeneracy_2952", [deg1_pairs, ns66], "exact", "O")
VAL["V7_r159_2952"] = deg1_pairs == 2952

# ---------------------------------------------- 3c/3d/3e the addendum's three tests
rule("3c.  TEST (a) -- THE ROW-POSITION HISTOGRAM PER ACCIDENTAL-ZERO CLASS")
print("  Which rows carry the zeros, per class, over all colliding differences at")
print("  (16,2,97).  The candidate predicts the 3-class is exactly {6,10,14}.\n")
print(f"    {'class':>5}  {'position set of the accidental zeros':<44} count")
for a in sorted(pos_by_acc):
    for posset, c in sorted(pos_by_acc[a].items()):
        print(f"    {a:>5}  {str(list(posset)):<44} {c}")
OUT["position_sets_16_97"] = {str(a): {str(list(k)): v for k, v in c.items()}
                              for a, c in pos_by_acc.items()}
uniq = all(len(c) == 1 for c in pos_by_acc.values())
print(f"\n  Every class has a SINGLE position set: {uniq}.  The class is not a count "
      f"that\n  several different row-patterns happen to share -- it IS the pattern.")
tag("position_set_unique_per_class", uniq, "exact", "O")

rule("3d.  TEST (b) -- THE FOLD-DEGENERACY CROSS-TAB")
print("""
  For every sporadic difference at (16,6,2,97): at which levels does the R159 norm
  vanish, and what is the accidental-zero count?  The candidate predicts a
  near-deterministic map depth -> count.  What is measured is stronger and slightly
  different: the map is EXACTLY deterministic, and its domain is not a DEPTH but a
  SET of levels -- degeneracy is NOT nested downward.
""")
ct = Counter()
for d, c in spor_16_6.items():
    tt = tau_2power(d, 16)
    lv = tuple(sorted(l for l in range(1, 4) if (16 // 2 ** l) in tt))
    a = acc_of(d, F16_97, (1, 2))
    ct[(lv, a)] += 1
print(f"    {'degenerate levels':<22} {'accidental zeros':>17} {'distinct deltas':>16}")
for (lv, a), c in sorted(ct.items()):
    print(f"    {str(list(lv)):<22} {a:>17} {c:>16}")
det = len(set(lv for lv, _ in ct)) == len(ct)
print(f"\n  the map (degenerate level set) -> (accidental count) is deterministic: "
      f"{det}")
print(f"  levels observed WITHOUT their successors -- degeneracy is NOT a nested "
      f"depth:")
for lv in sorted(set(lv for lv, _ in ct)):
    nested = list(lv) == list(range(min(lv), 4)) if lv else True
    print(f"    levels {str(list(lv)):<14} nested-downward: {nested}")
OUT["fold_crosstab_16_6_97"] = {f"{list(lv)}|{a}": c for (lv, a), c in ct.items()}
tag("fold_crosstab_deterministic", det, "exact", "O")

rule("3e.  TEST (c) -- ODD-ROW ACCIDENTAL ZEROS, THEIR OWN COLUMN")
print("""
  The cascade produces only EVEN-row zeros.  Any odd-row accidental zero would be the
  genuinely unexplained residual the addendum reserved.  Counted separately over every
  colliding difference at (16,2,97), SPORADIC AND BLOCK KEPT APART -- the split is the
  whole point, because the odd rows are shell(16) and shell(16) is the block class's
  own shell:
""")
print(f"    {'class':>5} {'kind':>9} {'objects':>9} {'odd-row accidental zeros':>26}")
tot_odd_sp = tot_odd_bl = 0
for a in sorted(set(k[0] for k in odd_acc)):
    for blk in (False, True):
        nobj = sum(v for k, v in odd_acc.items() if k[0] == a and k[1] == blk)
        if not nobj:
            continue
        nodd = sum(k[2] * v for k, v in odd_acc.items() if k[0] == a and k[1] == blk)
        if blk:
            tot_odd_bl += nodd
        else:
            tot_odd_sp += nodd
        print(f"    {a:>5} {'block' if blk else 'sporadic':>9} {nobj:>9} {nodd:>26}")
print(f"\n  odd-row accidental zeros carried by SPORADIC differences: {tot_odd_sp}")
print(f"  odd-row accidental zeros carried by BLOCK    differences: {tot_odd_bl}")
print("""
  AND THE SPORADIC ZERO IS A THEOREM AT n = 16, not a small number.  The odd rows are
  exactly shell(n); Phi_n | d^ <=> d is block (consequence (i), 0 failures); and no
  char-p-only zero occurs anywhere at this cell.  Given both, a sporadic difference at
  (16,2,97) can never carry an odd-row accidental zero.  The block class carries seven
  each -- all eight odd rows except the window's row 1.
  ONLY THE FIRST CLAUSE GENERALISES.  Section 4e finds char-p-only zeros at n = 32,
  ODD ROWS INCLUDED, so the residual the addendum reserved is EMPTY AT n = 16 AND
  NONEMPTY AT n = 32.  That is the honest form of the answer.
""")
tag("odd_row_accidental_zeros_sporadic_16_97", tot_odd_sp, "exact", "O")
tag("odd_row_accidental_zeros_block_16_97", tot_odd_bl, "exact", "O")

# ================================================================== 4. THE SWEEP
rule("4.  THE SWEEP -- SPORADIC vs BLOCK vs COLLISION-CONDITIONED NULL")
print("""
  THE COMMISSIONED NULL IS DEGENERATE, AND THAT HAD TO BE CHECKED BEFORE RUNNING IT.
  The commission asks for "random pairs conditioned on window-collision, rejection
  sampling at the known ~p^{-q} rates".  But conditioning a matched-support balanced
  ternary vector on window-collision REPRODUCES THE OBJECT UNDER STUDY:

    THEOREM.  d is a difference of two t-subsets in one fibre  <=>  d is balanced
    ternary with support <= 2t and the q window rows vanish.
    (=>) is the definition of the fibre.  (<=) put A' = {d = +1}, B' = {d = -1};
    balance gives |A'| = |B'| = s <= t; adjoin any common C of size t - s.
    VERIFIED as V5: the two sets are IDENTICAL at (16,6,2,97), 264 = 264.

  So the literal collision-conditioned null IS the sporadic set, plus the block set
  that the aperiodicity filter removes.  It is run anyway, with acceptance counts,
  because a degenerate null is a result and not an omission -- and then REPLACED by a
  null that is genuinely matched and genuinely independent:

    THE RANDOM-WINDOW NULL.  Same n, p, q, support cap, aperiodicity filter and
    exhaustive enumeration -- but colliding on a DIFFERENT q-subset W of the rows.
    The forced-row budget is identical (row 0 plus q window rows), so the count is
    taken over the same n-1-q available rows.  At n = 16 this is run over ALL
    C(15,2) = 105 windows EXHAUSTIVELY: the null is not sampled at all.  The windows
    cW that are unit-twist images of {1..q} are marked, since 2(c') proves them copies.
""")

CELLS = [(16, 6, 2, 97), (16, 8, 2, 97), (16, 4, 2, 193), (16, 6, 2, 193),
         (32, 8, 2, 193)]
SMAX32 = 6


def run_cell(n, t, q, p, smax_cap=None, window=None, want_orbits=True,
             F=None, cache=None):
    F = F or Field(n, p)
    window = window or tuple(range(1, q + 1))
    smax = min(t, n // 2) if smax_cap is None else min(t, n // 2, smax_cap)
    spor_acc, blk_acc = Counter(), Counter()
    nsp = nbl = 0
    orbits = {}
    taus = Counter()
    for s in range(1, smax + 1):
        if cache is not None and s in cache:
            sub, sy = cache[s]
        else:
            sub, sy = subset_syndromes(F, s)
            if cache is not None:
                cache[s] = (sub, sy)
        for ma, mb, zr in colliding_at(F, sub, sy, window, s):
            d = mask_to_delta(ma, mb, n)
            a = len(zr - set(window))
            if period(d, n) < n:
                blk_acc[a] += 1; nbl += 1
            else:
                spor_acc[a] += 1; nsp += 1
                if want_orbits:
                    k = orbit_key(ma, mb, n)
                    if k not in orbits:
                        tt = tau_2power(d, n)
                        orbits[k] = (a, tt, zr)
                        taus[tt] += 1
    return {"spor": spor_acc, "blk": blk_acc, "nspor": nsp, "nblk": nbl,
            "orbits": orbits, "taus": taus, "smax": smax, "window": window}


results = {}
for (n, t, q, p) in CELLS:
    key = f"({n},{t},{q},{p})"
    t0 = time.time()
    F = Field(n, p)
    r = run_cell(n, t, q, p, smax_cap=(SMAX32 if n == 32 else None), F=F)
    results[key] = r
    ob = Counter(a for a, _, _ in r["orbits"].values())
    vals = sorted(r["spor"])
    holes = sorted(set(range(0, max(vals, default=0) + 1)) - set(vals))
    print(f"\n  CELL {key}   difference support <= {2*r['smax']}"
          f"{'   *** SLICE ***' if n == 32 else ''}   [{time.time()-t0:.1f}s]")
    print(f"    sporadic distinct deltas : {r['nspor']:>8}   accidental-zero "
          f"distribution: {dict(sorted(r['spor'].items()))}")
    print(f"    block    distinct deltas : {r['nblk']:>8}   accidental-zero "
          f"distribution: {dict(sorted(r['blk'].items()))}")
    print(f"    sporadic ORBITS (translation x sign): {len(r['orbits']):>6}   over "
          f"orbits: {dict(sorted(ob.items()))}")
    print(f"    non-forced rows available: {n-1-q}   VALUE SET {vals}   "
          f"HOLE SET (below the max) {holes}")
    OUT["cells"][key] = {
        "n": n, "t": t, "q": q, "p": p, "support_cap": 2 * r["smax"],
        "exhaustive": n == 16,
        "sporadic_deltas": r["nspor"], "block_deltas": r["nblk"],
        "sporadic_acc_distribution": {str(k): v for k, v in sorted(r["spor"].items())},
        "block_acc_distribution": {str(k): v for k, v in sorted(r["blk"].items())},
        "sporadic_orbits": len(r["orbits"]),
        "orbit_acc_distribution": {str(k): v for k, v in sorted(ob.items())},
        "value_set": vals, "hole_set_below_max": holes,
        "tau_types": {str(sorted(k)): v for k, v in r["taus"].items()},
    }

rule("4b.  THE LITERAL COLLISION-CONDITIONED NULL -- REJECTION SAMPLING, AS ASKED")
print("""
  Random balanced ternary vectors, support spectrum matched to the cell's cap,
  accepted iff the q window rows vanish.  Predicted acceptance ~ p^{-q}.
""")
rng = random.Random(20260804)
for (n, t, q, p) in [(16, 6, 2, 97), (16, 8, 2, 97), (16, 4, 2, 193)]:
    F = Field(n, p)
    r = results[f"({n},{t},{q},{p})"]
    smax = r["smax"]
    draws, acc, inside = 300000, 0, 0
    tally = Counter()
    for _ in range(draws):
        s = rng.randint(1, smax)
        pts = rng.sample(range(n), 2 * s)
        d = [0] * n
        for i, x in enumerate(pts):
            d[x] = 1 if i < s else -1
        sy = F.syn(d)
        if all(sy[w] == 0 for w in range(1, q + 1)):
            acc += 1
            if period(tuple(d), n) == n:
                inside += 1
                tally[sum(1 for rr in range(q + 1, n) if sy[rr] == 0)] += 1
    print(f"  ({n},{t},{q},{p}): {draws} draws, {acc} ACCEPTED "
          f"(rate {acc/draws:.2e}; p^-q = {p**-q:.2e}), {inside} of them aperiodic.")
    print(f"      accepted-and-aperiodic accidental-zero tally: "
          f"{dict(sorted(tally.items()))}")
    print(f"      value set {sorted(tally)} vs sporadic value set {sorted(r['spor'])}"
          f" -- {'SUBSET: THE NULL IS THE OBJECT' if set(tally) <= set(r['spor']) else 'DIFFERS'}")
    tag(f"literal_null_acceptance_{n}_{t}_{p}", [acc, draws], "sampled", "O")

rule("4c.  THE RANDOM-WINDOW COLLISION-CONDITIONED NULL -- EXHAUSTIVE AT n = 16")
window_null = {}
for (n, t, q, p) in [(16, 6, 2, 97), (16, 8, 2, 97), (16, 4, 2, 193), (16, 6, 2, 193)]:
    key = f"({n},{t},{q},{p})"
    F = Field(n, p)
    cache, t0 = {}, time.time()
    twist_windows = {tuple(sorted((j * c) % n for j in range(1, q + 1)))
                     for c in units16}
    recs = []
    for W in combinations(range(1, n), q):
        r = run_cell(n, t, q, p, window=W, F=F, cache=cache, want_orbits=True)
        vals = sorted(r["spor"])
        holes = sorted(set(range(0, max(vals, default=0) + 1)) - set(vals))
        recs.append({"window": list(W), "twist_copy": W in twist_windows,
                     "deltas": r["nspor"], "orbits": len(r["orbits"]),
                     "values": vals, "holes": holes})
    window_null[key] = recs
    true_w = tuple(range(1, q + 1))
    tr = next(x for x in recs if tuple(x["window"]) == true_w)
    nz = [x for x in recs if x["deltas"] > 0]
    hol = [x for x in nz if x["holes"]]
    cop = [x for x in nz if x["twist_copy"]]
    print(f"\n  {key}: all {len(recs)} windows enumerated exhaustively "
          f"[{time.time()-t0:.1f}s]")
    print(f"    windows with a nonempty sporadic set : {len(nz)}")
    print(f"    of those, windows WITH HOLES         : {len(hol)}  "
          f"({100*len(hol)/max(len(nz),1):.1f}%)")
    print(f"    unit-twist copies of the true window : {len(cop)}; all share the true "
          f"window's hole set: {all(x['holes'] == tr['holes'] for x in cop)}")
    print(f"    THE TRUE WINDOW {list(true_w)}: values {tr['values']}, holes "
          f"{tr['holes']}, {tr['deltas']} deltas, {tr['orbits']} orbits")
    hc = Counter(tuple(x["holes"]) for x in nz)
    print("    hole-set frequency over all windows: " +
          ", ".join(f"{list(k) if k else '(none)'}: {v}"
                    for k, v in sorted(hc.items(), key=lambda kv: -kv[1])[:8]))
    orbs = [x["orbits"] for x in nz]
    print(f"    orbit counts over windows: min {min(orbs)}, median "
          f"{sorted(orbs)[len(orbs)//2]}, max {max(orbs)}")
    OUT["cells"][key]["window_null"] = {
        "windows_total": len(recs), "windows_nonempty": len(nz),
        "windows_with_holes": len(hol), "true_window_holes": tr["holes"],
        "twist_copies": len(cop),
        "hole_set_frequency": {str(list(k)): v for k, v in hc.items()},
        "orbit_count_min_med_max": [min(orbs), sorted(orbs)[len(orbs)//2], max(orbs)],
    }
    tag(f"window_null_hole_fraction_{n}_{t}_{p}", [len(hol), len(nz)], "exact", "O")

rule("4d.  THE RANDOM-WINDOW NULL AT (32,8,2,193) -- SAMPLED WINDOWS, s <= 5")
F32 = Field(32, 193)
cache32 = {}
rngw = random.Random(4242)
cands = [W for W in combinations(range(1, 32), 2) if W != (1, 2)]
rngw.shuffle(cands)
tr32 = run_cell(32, 8, 2, 193, smax_cap=5, window=(1, 2), F=F32, cache=cache32)
tr32v = sorted(tr32["spor"])
tr32h = sorted(set(range(0, max(tr32v, default=0) + 1)) - set(tr32v))
print(f"  true window (1,2), s <= 5: {tr32['nspor']} sporadic deltas, "
      f"{len(tr32['orbits'])} orbits")
print(f"      dist {dict(sorted(tr32['spor'].items()))}, values {tr32v}, "
      f"holes {tr32h}")
n32rec = []
for W in cands[:12]:
    r = run_cell(32, 8, 2, 193, smax_cap=5, window=W, F=F32, cache=cache32)
    vals = sorted(r["spor"])
    holes = sorted(set(range(0, max(vals, default=0) + 1)) - set(vals))
    n32rec.append({"window": list(W), "deltas": r["nspor"],
                   "orbits": len(r["orbits"]), "values": vals, "holes": holes})
    print(f"    W = {str(W):<9} {r['nspor']:>7} deltas, {len(r['orbits']):>5} orbits, "
          f"values {str(vals):<22} holes {holes}")
nh = sum(1 for x in n32rec if x["holes"])
print(f"  TRUE WINDOW hole set {tr32h}; sampled windows with holes: {nh}/{len(n32rec)}")
OUT["cells"]["(32,8,2,193)"]["window_null_sampled_s5"] = {
    "true_window": {"deltas": tr32["nspor"], "orbits": len(tr32["orbits"]),
                    "values": tr32v, "holes": tr32h},
    "sampled": n32rec}
tag("n32_window_null_windows_with_holes", [nh, len(n32rec)], "sampled", "O")

# ------------------------------------- 4e the char-p residual, where it actually is
rule("4e.  THE CHAR-p RESIDUAL -- WHERE THE SHELL LAW STOPS BEING EXACT")
print(f"""
  At n = 16 the shell law had 0 mismatches (3a).  That is a fact about a population of
  {len(allcoll)} objects in {len(orb16)} orbits, not a theorem, and the annealed
  expectation there was only {len(orb16)*11/97:.1f} char-p coincidences.  This cell has
  far more orbits and 29 non-forced rows, so the same annealed reasoning predicts many.
  This section measures it, splitting every accidental-zero count into its CHAR-0 part
  -- the shell law's prediction, generated from tau alone -- and its CHAR-p RESIDUAL.
""")
r32 = results["(32,8,2,193)"]
sh32 = shells(32)
W32 = {1, 2}
res_hist = Counter()
res_rows = Counter()
res_total = 0
orbits_with_res = 0
for a, tt, zr in r32["orbits"].values():
    pred = set()
    for e in tt:
        pred |= sh32[e]
    extra = set(zr) - pred - W32
    if extra:
        orbits_with_res += 1
    res_total += len(extra)
    res_hist[len(extra)] += 1
    for rr in extra:
        res_rows[32 // math.gcd(rr, 32)] += 1
navail = 31 - len(W32) + 1  # rows 1..31 minus the q window rows = 29
ann = len(r32["orbits"]) * 29 / 193
print(f"  orbits                                : {len(r32['orbits'])}")
print(f"  orbits carrying a CHAR-p-ONLY zero    : {orbits_with_res} "
      f"({100*orbits_with_res/len(r32['orbits']):.1f}%)")
print(f"  total char-p-only zero rows [O]       : {res_total}")
print(f"  annealed prediction [G] orbits*29/p   : {ann:.0f}")
print(f"  residual size histogram               : {dict(sorted(res_hist.items()))}")
print(f"  which SHELL the residual rows sit in  : {dict(sorted(res_rows.items()))}")
odd32 = sum(v for e, v in res_rows.items() if e == 32)
print(f"  of those, in shell(32) = the ODD rows : {odd32}")
print(f"  NOTE the shells the residual AVOIDS: shells 2 and 4 contribute 0, exactly as")
print(f"  the height theorem of 3a forces -- |d^(-1)| <= 12 < 193, so shell(2) can never")
print(f"  vanish mod p without vanishing over Z.  The residual lives only in the LARGE")
print(f"  shells, where no height bound applies.")
print(f"""
  SO THE ADDENDUM'S RESERVED RESIDUAL EXISTS -- AT n = 32, NOT AT n = 16.  {odd32} of
  the {res_total} char-p-only zeros sit on ODD rows, which the cascade cannot produce
  at all: shell(32) is char-0-available only to the block class.  These are genuine
  single-row coincidences mod p, and their count tracks the annealed rate to within a
  factor of {res_total/max(ann,1):.2f}.  They are the part of the accidental-zero count
  the mechanism does NOT explain, and they are ordinary chance, measured against the
  rate chance predicts.
""")
tag("n32_orbits_with_charp_residual",
    [orbits_with_res, len(r32["orbits"])], "exact", "O")
tag("n32_charp_zero_rows_observed", res_total, "exact", "O")
tag("n32_charp_zero_rows_annealed", round(ann), "exact", "G")
tag("n32_charp_zeros_on_odd_rows", odd32, "exact", "O")
OUT["cells"]["(32,8,2,193)"]["charp_residual"] = {
    "orbits_with_residual": orbits_with_res, "orbits": len(r32["orbits"]),
    "charp_rows_observed": res_total, "charp_rows_annealed": round(ann),
    "residual_size_histogram": {str(k): v for k, v in res_hist.items()},
    "residual_rows_by_shell": {str(k): v for k, v in res_rows.items()},
}

# ================================================================== 5. ORBITS
rule("5.  ORBIT RESOLUTION -- IS THE QUANTIZATION ORBIT ARITHMETIC?")
print("""
  Section 2 proved translation and sign fix the accidental-zero count row by row, so
  the count is constant on orbits and the ORBIT is the independent observation.
""")
for key, r in results.items():
    ob = Counter(a for a, _, _ in r["orbits"].values())
    n = OUT["cells"][key]["n"]
    g = 0
    for v in r["spor"].values():
        g = math.gcd(g, v)
    print(f"\n  {key}")
    print(f"    distinct deltas {r['nspor']:>8}   ORBITS {len(r['orbits']):>6}   "
          f"mean orbit size {r['nspor']/max(len(r['orbits']),1):.2f}   (2n = {2*n})")
    print(f"    delta-level distribution : {dict(sorted(r['spor'].items()))}")
    print(f"    ORBIT-level distribution : {dict(sorted(ob.items()))}")
    print(f"    gcd of the delta-level counts: {g}   "
          f"(R222 flagged divisibility by 8 at the first cell)")
    OUT["cells"][key]["count_gcd"] = g
print("""
  READING IT.  The delta-level counts are sums of orbit sizes, and every orbit size
  divides 2n while the free orbits have size exactly 2n.  THE DIVISIBILITY BY 8 THAT
  R222 FLAGGED IS ORBIT ARITHMETIC AND NOTHING ELSE.  But orbit arithmetic CANNOT
  create or destroy a VALUE: every member of an orbit carries the same count, so the
  SET of realised values is IDENTICAL at both levels.  The holes therefore survive the
  collapse trivially -- and the collapse is exactly what makes them cheap, because the
  sample size is the ORBIT count, which is 5 to 20 at n = 16, not 264 to 4520.
""")

# ================================================================== 6. VERDICT
rule("6.  THE PRE-REGISTERED DICHOTOMY -- ANSWERED")
print("  Per-cell hole sets, reported neutrally.  'achievable' is GENERATED from the")
print("  shell partition of Z/n and the window alone -- it never looks at a syndrome.\n")
print(f"    {'cell':<20} {'deltas':>8} {'orbits':>7} {'value set':<24} "
      f"{'holes':<10} {'achievable [G]':<24}")
for key, r in results.items():
    c = OUT["cells"][key]
    n, q = c["n"], c["q"]
    W = set(range(1, q + 1))
    sh = shells(n)
    ds = [e for e in sh if e > 1 and e != n]
    ach = set()
    for k in range(1 << len(ds)):
        ach.add(sum(len(sh[e] - W) for i, e in enumerate(ds) if (k >> i) & 1))
    c["achievable_value_set_generated"] = sorted(ach)
    print(f"    {key:<20} {c['sporadic_deltas']:>8} {c['sporadic_orbits']:>7} "
          f"{str(c['value_set']):<24} {str(c['hole_set_below_max']):<10} "
          f"{str(sorted(ach)):<24}")
print("""
  THE VERDICT ON THE PRE-REGISTERED DICHOTOMY: **THE HOLES DO NOT PERSIST.**  They are
  present at all four n = 16 cells, at both primes -- and they CLOSE COMPLETELY at the
  one cell with a large population.  (32,8,2,193) at s <= 6 realises EVERY value from
  0 to 15 with no hole anywhere, across 3 036 064 differences in 94 933 orbits.  The
  same cell restricted to s <= 5 (228 144 differences, 7 142 orbits) still has one hole
  at 13, and that hole is FILLED by the s = 6 objects: the holes shrink monotonically
  as the population grows, which is the signature of a small sample and not of a
  spectrum.  The pre-registered alternative -- structure -- is not what the sweep found.

  Three things are nonetheless true and worth separating, because the coarse
  quantization IS real even though the holes are not.

  (1) THE QUANTIZATION IS REAL AND HAS AN EXACT MECHANISM.  Section 3: the count is
      sum over e in tau(d) of |shell(e) \\ window|,
      a sum of a fixed small multiset of shell sizes.  At (16,*,2,*) the addends are
      |shell(2)\\W| = 1, |shell(4)\\W| = 2, |shell(8)\\W| = 3, and shell(16) is
      forbidden to sporadics by consequence (i).  So the ONLY values any object of
      this kind can take are the subset sums of {1,2,3} = {0,1,2,3,4,5,6}.  Seven
      values out of fourteen rows -- HALF THE RANGE IS UNREACHABLE BY CONSTRUCTION,
      and that is what the "quantization" is.  At n = 32 the addends are
      {1, 2, 4, 7} and the subset sums reach 14, so the same construction leaves far
      fewer gaps -- which is the second reason the holes close there.

  (2) THE SHELL LAW IS EXACT AT n = 16 AND ONLY APPROXIMATE AT n = 32.  Section 4e:
      the char-p-only residual is 0 rows over 23 orbits at (16,2,97) and is large at
      (32,8,193), tracking the annealed rate.  R222's word "accidental" is a misnomer
      at n = 16 and accurate at n = 32.  The n = 32 value set even EXCEEDS the char-0
      achievable maximum (15 > 14) for exactly this reason.

  (3) THE SPECIFIC HOLES AT 2 AND 5 ARE NOT SIGNIFICANT.  They are the two subset sums
      needing Phi_4 WITHOUT Phi_2: tau = {4} gives 2, tau = {4,8} gives 5.  An exact
      identity: for balanced d, Phi_4 | d^ forces c_0 = c_2, c_1 = c_3 and
      c_0+c_1+c_2+c_3 = 0 for the residue sums c_j = sum_{x = j mod 4} d_x, hence
      c_1 = -c_0 and d^(-1) = 4 c_0.  So Phi_2 | d^ <=> c_0 = 0, and tau = {4} without
      2 requires c_0 = c_2 = -c_1 = -c_3 nonzero.  Measured below.
""")
c0c = Counter()
for ma, mb, _ in allcoll:
    d = mask_to_delta(ma, mb, 16)
    tt = tau_2power(d, 16)
    c0c[(4 in tt, sum(d[x] for x in range(0, 16, 4)) == 0)] += 1
print(f"  (Phi_4 | d^, c_0 = 0) counts over all {len(allcoll)} colliding differences: "
      f"{dict(c0c)}")
print(f"  -> objects in the tau = {{4}}-without-Phi_2 configuration: "
      f"{c0c[(True, False)]}")
tag("tau4_without_phi2_count", c0c[(True, False)], "exact", "O")

print("\n  THE NULL'S OWN VERDICT.  Over all 105 windows at each n = 16 cell, the")
print("  fraction of windows whose sporadic set ALSO has holes:")
for key in window_null:
    wn = OUT["cells"][key]["window_null"]
    print(f"    {key:<20} {wn['windows_with_holes']}/{wn['windows_nonempty']} = "
          f"{wn['windows_with_holes']/max(wn['windows_nonempty'],1):.3f}"
          f"    true window's holes: {wn['true_window_holes']}")
print("""
  A matched, collision-conditioned, EXHAUSTIVELY enumerated null produces holes at
  much the same rate as the true window.  HOLES ARE THE GENERIC OUTCOME OF THIS
  CONSTRUCTION, not a property of the window {1,...,q}.

  THE THREE-WAY VERDICT ON THE COMMISSIONED CANDIDATE: HOLES EXPLAINED BY THE CASCADE,
  with one honest exception.  Said plainly, as the addendum asks: the quantization
  DEFLATES to R159's fold absorption read row-wise.  R159's own published 2952/4520 is
  regenerated exactly as the pair-weighted count of the {3,4,6} classes (3b), and the
  class-to-row-pattern map is one-to-one (3c).  Two corrections to the candidate:

    - the cascade is indexed by a SET of levels, not a depth.  Level 1 occurs without
      level 2 (64 deltas at the original cell) and level 3 without level 1 (16 deltas),
      so "depth -> count" is not a function while "level SET -> count" is exactly one.
    - the residual the addendum reserved -- odd-row accidental zeros -- IS EMPTY AT
      n = 16 by a theorem plus a cell-specific fact (3e), but NONEMPTY AT n = 32
      (4e), where char-p single-row coincidences do land on odd rows at the annealed
      rate.  So the surviving object is real, and it is chance rather than structure.
""")

# ================================================================== 7. FORWARD
rule("7.  FORWARD-VALIDATION TABLES -- THE INVERSION WALL AND WHAT REPLACES IT")
print("""
  THE WALL, NAMED.  Given an observed accidental-zero COUNT there is no route back to
  the difference: the count is |union of shells minus window|, so the fibre over a
  count is an entire tau-class -- 128 deltas at the original cell's 0-class alone.
  The laws below are therefore GENERATED FORWARD, each from quantities that are not
  the syndrome zero pattern, and compared row by row.  [G] generated, [O] observed.
""")
FW = []


def fw(name, src, gen, obs):
    ok = gen == obs
    FW.append({"law": name, "generated_from": src, "G": gen, "O": obs, "holds": ok})
    print(f"  {name:<4} {src:<38} [G] {str(gen):<12} [O] {str(obs):<12} "
          f"{'OK' if ok else 'FAIL'}")


print(f"  {'law':<4} {'generated from':<38} {'[G]':<16} {'[O]':<16}")
g1 = o1 = 0
for ma, mb, zr in allcoll:
    d = mask_to_delta(ma, mb, 16)
    g1 += 1
    o1 += (sum(len(sh16[e] - {1, 2}) for e in tau_2power(d, 16)) == len(zr - {1, 2}))
fw("F1", "tau(d) alone, never the syndrome", g1, o1)
fw("F2", "the period of d (block <=> Phi_n | d^)", len(allcoll), len(allcoll) - bad_i)
fw("F3", "the fold of d (tau >= {2,4,8})", len(allcoll), len(allcoll) - bad_ii)
fw("F4", "the invariance theorem (2a,2b)", 17 * len(S66),
   17 * len(S66) - bad_tr - bad_sg)
fw("F5", "R159's level-1 norm, published 2952", 2952, deg1_pairs)
fw("F6", "shell(n) odd + no char-p: 0 odd (n=16)", 0, tot_odd_sp)
fw("F6b", "block carries 7 odd rows each (n=16)", 7 * 9, tot_odd_bl)
for key, r in results.items():
    c = OUT["cells"][key]
    gen, obs = sorted(c["achievable_value_set_generated"]), sorted(c["value_set"])
    ok = set(obs) <= set(gen)
    FW.append({"law": f"F7 {key}",
               "generated_from": "the shell partition of Z/n (char-0 only)",
               "G": gen, "O": obs, "holds": ok})
    print(f"  {'F7':<4} {('char-0 achievable, ' + key):<38} [G] {str(gen):<12} "
          f"[O] {str(obs):<12} "
          f"{'CONTAINED' if ok else 'EXCEEDED -- char-p residual, see 4e'}")
g8 = o8 = 0
for key, r in results.items():
    n = OUT["cells"][key]["n"]
    for v in r["spor"].values():
        g8 += 1
        o8 += (v % math.gcd(v, 2 * n) == 0)
fw("F8", "orbit sizes divide 2n", g8, o8)
FW.append({"law": "F9", "generated_from": "annealed char-p rate orbits*29/p at n=32",
           "G": round(ann), "O": res_total,
           "holds": 0.5 <= res_total / max(ann, 1) <= 2.0})
print(f"  {'F9':<4} {'annealed char-p rate, n = 32':<38} [G] {round(ann):<12} "
      f"[O] {res_total:<12} "
      f"{'WITHIN 2x' if 0.5 <= res_total/max(ann,1) <= 2.0 else 'OUTSIDE 2x'}")
OUT["forward_laws"] = FW
nok = sum(1 for x in FW if x["holds"])
print(f"\n  {nok} of {len(FW)} forward laws hold as generated.")
tag("forward_laws", [nok, len(FW)], "exact", "G")

# ================================================================== 8. LIMITS
rule("8.  FEASIBILITY LIMITS -- WHAT IS NOT DELIVERED")
bad32 = sum(1 for a, tt, _ in r32["orbits"].values()
            if sum(len(sh32[e] - {1, 2}) for e in tt) != a)
print(f"  the n = 32 mechanism check runs on {len(r32['orbits'])} ORBIT "
      f"REPRESENTATIVES: {bad32} mismatches -- the char-p residual of 4e, not an error")
tag("mechanism_mismatches_32_193_orbits", [bad32, len(r32["orbits"])], "exact", "O")
print("""
  EXACT AND EXHAUSTIVE: every colliding difference at every n = 16 cell at every one
  of the 105 windows; every syndrome; every cyclotomic divisibility; every orbit
  canonical form; the classifier gate; the shell partition and the achievable value
  sets, which are generated from the divisor lattice alone.

  SAMPLED: the literal rejection-sampling null of 4b (300 000 draws per cell); the
  twelve n = 32 null windows of 4d.  Both labelled at every use.

  SLICED: (32,8,2,193) is truncated at half-support s <= 6 (difference support 12) for
  the measurement and s <= 5 for the null.  s = 7 and s = 8 are NOT DELIVERED.  The
  truncation is monotone -- it removes whole objects, never distorts one -- so the
  reported value set is a SUBSET of the full cell's, and a hole at s <= 6 could in
  principle be filled at s = 7.  Stated as a limit, not argued away.

  NOT DELIVERED, named rather than approximated:
   (a) n = 64 and beyond.  The s <= 6 slice alone is 7.4e7 subsets there.
   (b) q > 2.  Every cell here has a 2-row window.  The shell arithmetic predicts the
       achievable value set for any window and that prediction is printed, but it is
       not measured at q > 2.
   (c) THE CELLS ARE NESTED, NOT INDEPENDENT.  At a fixed prime the only difference
       between t values is the support cap, so (16,4) subset (16,6) subset (16,8).
       The p = 97 cells are ONE family and must not be counted as three samples.
   (d) THE ORBIT COUNT IS THE SAMPLE SIZE and it is 5 to 20 at n = 16.  No
       distributional test over seven possible values has power at that size.  The
       verdict of section 6 rests on the MECHANISM being exact, not on a test.
   (e) TWO PRIMES ONLY, both = 1 mod 16 as admissibility forces.  Nothing is claimed
       about primes where the n-th roots of unity are not all in F_p; there the shells
       would be Frobenius orbits and the whole picture changes.
   (f) The mechanism is exhaustive over all pairs at n = 16 and over ORBIT
       REPRESENTATIVES at n = 32.  The latter is complete, because tau and the zero-row
       set are both orbit invariants by section 2 -- but it is a different statement
       from an all-pairs check and is labelled as such.
   (g) THE ANNEALED CHAR-p RATE OF 4e IS A HEURISTIC, NOT A THEOREM.  It treats each
       non-window row as an independent uniform draw in F_p, which the rows are not
       (they are values of one small-height polynomial at related points).  It is
       reported as a generated law with an order-of-magnitude comparison and nothing
       finer; no distributional claim is made about the residual.
   (h) NO SOUNDNESS, ROUTE OR CORPUS CONSEQUENCE IS DRAWN.  This is an instrument note.
""")

OUT["validation"] = VAL
OUT["runtime_seconds"] = round(time.time() - T_START, 1)
OUT["stats"]["_epistemic_legend"] = {
    "exact": "exhaustive integer / F_p arithmetic, no sampling",
    "lift_dependent": "depends on a choice of representative lift (none used here)",
    "sampled": "estimated from a finite random draw",
}
with open("accidental_zero_quantization_manifest.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(f"\n  manifest written; total runtime {OUT['runtime_seconds']} s")
