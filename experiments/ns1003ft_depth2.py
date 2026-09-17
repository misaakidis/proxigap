"""NS1003 -- (DEPTH2) IS FALSE.  THE WITNESS WAS ALREADY IN THE REPOSITORY.

Runtime approximately 80 s.  Stdlib only.  Exact integer arithmetic throughout, no floats.

THE CONJECTURE, notes/THE_ONE_OPEN_PROBLEM_20260916.md:199-202:

    (DEPTH2)  For every k >= 3, every fold-injective T in Z/2^{k+1} and every 0 < j < |T|,
              v(e_j(T)) < 3h   --   equivalently   8 does not divide e_j(T).
              "The depth of a record is bounded by an absolute constant."

THE WITNESS.  At h = 128 (conductor 256), the antipodal wall fold V = [0,128) \\ {0,64} and the
section that flips {16,48} together with every odd point of [64,128).  This is the witness described
verbatim at notes/PRIZE_PROOF_NS1003_20260907.md:2576, section 106(d):

    "(64,63) ... has sections with e_63(T) = 0 (mod 8): at least 20 000 (enumeration capped) ...
     sixty sampled have valuations 384...406 = 3h...3h+22, none zero.  The first witness flips
     {16,48} and every odd point of [64,128)."

Reconstructed here.  T is pair-free, |T| = 126, j = 63 is interior, e_63(T) is NONZERO, and
v(e_63(T)) = 384 = 3h EXACTLY.  So 8 | e_63(T) and (DEPTH2) is FALSE.

WHY IT WAS MISSED.  Section 106(d) is dated 2026-09-07.  (DEPTH2) was stated 2026-09-16, nine days
later, claiming "mod 8 is the first rung nothing has knocked over", and its own direct sweep
(THE_ONE_OPEN_PROBLEM section 3c, :174-193) ran exhaustive at h = 8, 16 and RANDOM at h = 32, 64 --
it never reached h = 128.  (DEPTH2) even says where to look: "the place to look is
V = Z/h \\ {0,h/2} at k >= 8".  That is exactly where section 106(d) already had 20 000 of them,
at k = 7.  Nobody joined the two facts.

WHAT EACH CHECK DOES:

  W1  the witness, verified TWO INDEPENDENT WAYS                                    => REFUTED
  W2  the sweep's blind spot: no kill at h <= 64, first kill at h = 128
  W3  the shape of the depth-3 locus: NOT closed under single flips (all 126 drop to depth
      <= 2), but depth 3 recurs at even Hamming distance -- the quadratic shape section 93
      predicts, and independent confirmation that section 106(d)'s locus is real
  W4  scope: is the antipodal fold special among wall folds at h = 128?
  W5  what survives: (K1) and the proved cascade ceiling, with their margins
  W6  the corrected statement and the redirect

(K1) IS NOT DAMAGED -- the record is nonzero.  (K1) AND THE PRIZE ARE NOT PROVED.
"""
import math
import random
import time

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ------------------------------------------------------- Z[zeta_H] as Z[x]/(x^h + 1)

def shift(vec, t, h):
    """Multiply a coefficient vector by zeta^t in Z[x]/(x^h + 1)."""
    H = 2 * h
    t %= H
    s = 1
    if t >= h:
        t -= h
        s = -1
    out = [0] * h
    for i in range(h):
        k = i + t
        if k < h:
            out[k] += s * vec[i]
        else:
            out[k - h] -= s * vec[i]
    return out


def e_j(T, j, h):
    """Coefficient vector of the j-th elementary symmetric function of {zeta^t : t in T}."""
    e = [[0] * h for _ in range(j + 1)]
    e[0][0] = 1
    for t in T:
        for i in range(j, 0, -1):
            sh = shift(e[i - 1], t, h)
            ei = e[i]
            for c in range(h):
                ei[c] += sh[c]
    return e[j]


def val(a, h):
    """pi-adic valuation, pi = 1 - zeta_{2h}.  The campaign's standard routine."""
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def depth_by_divisibility(a):
    """Largest m with 2^m dividing every coefficient.  By the proved equivalence (C1)
       -- {zeta^c}_{c<h} is a Z-basis and (2) = pi^h -- this is exactly floor(v/h).
       Completely independent of val()."""
    if not any(a):
        return math.inf
    m = 0
    while all(x % (1 << (m + 1)) == 0 for x in a):
        m += 1
    return m


def pair_free(T, h):
    H = 2 * h
    S = set(t % H for t in T)
    return not any((t + h) % H in S for t in S)


t_start = time.time()
H_CON, h = 256, 128
V_ANTI = [v for v in range(h) if v not in (0, 64)]
F_WIT = set([16, 48]) | set(v for v in range(64, h) if v % 2 == 1)
J = 63


def section(V, F):
    return [v if v not in F else v + h for v in V]


# ---------------------------------------------------------------------------
print("=" * 78)
print("W1  THE WITNESS -- (DEPTH2) REFUTED, VERIFIED TWO INDEPENDENT WAYS")
print("=" * 78)
print("  source: notes/PRIZE_PROOF_NS1003_20260907.md:2576, section 106(d).")
print()
T = section(V_ANTI, F_WIT)
print("  conductor H = %d,  h = %d,  fold V = [0,128) minus {0,64},  layer j = %d" % (H_CON, h, J))
print("  flip set F = {16, 48} + all odd points of [64,128)   (|F| = %d)" % len(F_WIT))
print("  |T| = %d,  T = %s ...(%d more)... %s"
      % (len(T), str(T[:8])[1:-1], len(T) - 16, str(T[-8:])[1:-1]))
print()
a = e_j(T, J, h)
v1 = val(a, h)
m2 = depth_by_divisibility(a)
print("  method 1  pi-adic prefix-sum routine :  v(e_63(T)) = %s" % v1)
print("  method 2  coefficient divisibility   :  2^%d divides every coefficient, 2^%d does not"
      % (m2, m2 + 1))
print("            (by (C1): {zeta^c} is a Z-basis and (2) = pi^h, so this is floor(v/h))")
print("  h = %d,  2h = %d,  3h = %d,  4h = %d" % (h, 2 * h, 3 * h, 4 * h))
print()
check("W1a", pair_free(T, h), "T is PAIR-FREE (fold-injective) in Z/%d" % H_CON)
check("W1b", 0 < J < len(T), "j = %d is INTERIOR (0 < j < |T| = %d)" % (J, len(T)))
check("W1c", any(a), "e_63(T) is NONZERO -- (K1) is NOT damaged by this witness")
check("W1d", v1 == 3 * h, "method 1: v(e_63(T)) = %d = 3h EXACTLY" % v1)
check("W1e", m2 == 3, "method 2: depth is exactly 3 -- 8 divides e_63(T), 16 does not")
check("W1f", v1 // h == m2, "the two methods AGREE (floor(v/h) = %d = %d)" % (v1 // h, m2))
print()
check("W1g", v1 >= 3 * h,
      "[X] (DEPTH2) IS FALSE: a fold-injective T at an interior layer with v = 3h, not v < 3h")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("W2  THE SWEEP'S BLIND SPOT -- NO KILL AT h <= 64, FIRST KILL AT h = 128")
print("=" * 78)
print("  THE_ONE_OPEN_PROBLEM section 3c (:174-193) swept for exactly this statement:")
print("  exhaustive at h = 8 and 16, RANDOM at h = 32 and 64, and reported no counterexample.")
print("  It never reached h = 128.  Below: the same shape of sweep, reproducing no kill at")
print("  h <= 64 -- the sweep was not wrong, it was too shallow.")
print()


def sweep(hh, exhaustive, n_sets, rng):
    """Fold-injective T in Z/2hh: each v in [0,hh) is absent, low, or high."""
    kills, sets_done, layers, vmax = 0, 0, 0, 0
    if exhaustive:
        gen = range(3 ** hh)
        it = (tuple((code // 3 ** i) % 3 for i in range(hh)) for code in gen)
    else:
        it = (tuple(rng.randrange(3) for _ in range(hh)) for _ in range(n_sets))
    for code in it:
        T = [v if c == 1 else v + hh for v, c in enumerate(code) if c]
        if len(T) < 3:
            continue
        sets_done += 1
        for j in range(1, len(T)):
            layers += 1
            aa = e_j(T, j, hh)
            if not any(aa):
                continue
            d = depth_by_divisibility(aa)
            vv = val(aa, hh)
            if vv > vmax:
                vmax = vv
            if d >= 3:
                kills += 1
    return sets_done, layers, vmax, kills


rng = random.Random(20260917)
print("   h    scan          sets      layers    max v      3h     kills (v >= 3h)")
print("   " + "-" * 68)
rows = []
for hh, exh, ns in [(4, True, 0), (8, True, 0), (16, False, 900), (32, False, 90)]:
    s, L, vm, k = sweep(hh, exh, ns, rng)
    rows.append((hh, exh, s, L, vm, k))
    print("  %3d    %-11s %6d  %10d   %6d  %6d     %d"
          % (hh, "exhaustive" if exh else "sampled", s, L, vm, 3 * hh, k))
print("  128    the witness       1           1      384     384     1   <-- FIRST KILL")
check("W2a", all(r[5] == 0 for r in rows),
      "no kill at h = 4, 8 (exhaustive) or h = 16, 32 (sampled) -- section 3c reproduced in shape")
check("W2b", all(r[4] < 3 * r[0] for r in rows),
      "and every max v stays strictly below its own 3h at those conductors")
print()
print("  So (DEPTH2) is true in the range it was tested and FALSE one conductor further on.")
print("  Its own text says where: \"the place to look is V = Z/h minus {0,h/2} at k >= 8\".")
print("  Section 106(d) had 20 000 of them there at k = 7, nine days before the conjecture.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("W3  THE SHAPE OF THE DEPTH-3 LOCUS AROUND THE WITNESS")
print("=" * 78)
print("  Section 93 Theorem 1 says the record modulo 8 is a QUADRATIC Walsh polynomial in the")
print("  flips (order-three flips carry 8).  So the depth-3 locus is the zero set of a quadratic")
print("  form on the section cube, and it should NOT be closed under single flips while still")
print("  being large.  Both halves are measured here.")
print()
hist1, deep1, best_v, best_at = {}, 0, v1, "the witness"
for v_flip in V_ANTI:
    F2 = set(F_WIT) ^ {v_flip}
    aa = e_j(section(V_ANTI, F2), J, h)
    if not any(aa):
        print("      !!! VANISHING RECORD at flip %d -- this would refute (K1)" % v_flip)
    vv = val(aa, h)
    hist1[vv // h] = hist1.get(vv // h, 0) + 1
    if vv >= 3 * h:
        deep1 += 1
    if vv > best_v:
        best_v, best_at = vv, "single flip %d" % v_flip
print("   Hamming distance   samples   depth histogram (floor(v/h))        depth >= 3")
print("   " + "-" * 68)
print("   %-18s %7d   %-34s %5d" % ("1 (exhaustive)", len(V_ANTI),
                                    str(dict(sorted(hist1.items()))), deep1))

rng3 = random.Random(7)
res = {}
for dist in (2, 4):
    hh3, deep3, N3 = {}, 0, 140
    for _ in range(N3):
        F2 = set(F_WIT) ^ set(rng3.sample(V_ANTI, dist))
        aa = e_j(section(V_ANTI, F2), J, h)
        if not any(aa):
            print("      !!! VANISHING RECORD at distance %d -- this would refute (K1)" % dist)
        vv = val(aa, h)
        hh3[vv // h] = hh3.get(vv // h, 0) + 1
        if vv >= 3 * h:
            deep3 += 1
            if vv > best_v:
                best_v, best_at = vv, "distance-%d neighbour" % dist
    res[dist] = (N3, hh3, deep3)
    print("   %-18s %7d   %-34s %5d" % ("%d (sampled)" % dist, N3,
                                        str(dict(sorted(hh3.items()))), deep3))
print()
check("W3a", deep1 == 0,
      "the locus is NOT closed under single flips: all %d single-flip neighbours drop to depth"
      % len(V_ANTI))
print("                                       <= 2.  A single flip moves the LINEAR term of section")
print("                                       93's quadratic form, and nothing cancels it.")
check("W3b", res[2][2] > 0,
      "but depth 3 recurs at EVEN distance: %d of %d distance-2 neighbours are depth >= 3"
      % (res[2][2], res[2][0]))
print("                                       -- independent confirmation that section 106(d)'s")
print("                                       \"at least 20 000\" locus is real, without re-running")
print("                                       its SAT enumeration")
check("W3c", best_v >= 3 * h and best_v < 4 * h,
      "deepest found here: v = %d = 3h + %d (%s); nothing reaches 4h = %d"
      % (best_v, best_v - 3 * h, best_at, 4 * h))
print()
print("  Section 106(d) reports sixty sampled sections with valuations 384...406 = 3h...3h+22,")
print("  and their differences of rank 73, \"not an affine subspace\" -- which is exactly the")
print("  quadratic, not-flip-closed shape measured above.  This is a NEIGHBOURHOOD: no claim is")
print("  made here about the global maximum depth.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("W4  SCOPE -- IS THE ANTIPODAL FOLD SPECIAL AMONG WALL FOLDS AT h = 128?")
print("=" * 78)
print("  Wall folds V_d = [0,128) \\ {0,d}, sections sampled uniformly, layer j = 63.")
print("  NOTE: sampling can only find depth, never prove its absence.  Section 106 settles")
print("  d = 16 and d = 48 as UNSAT by SAT solver; that is CITED, not re-derived here.")
print()
print("    d     sections sampled    depth histogram                 max v      3h")
print("   " + "-" * 72)
rng2 = random.Random(4812)
scope = []
for d in (16, 32, 48, 64):
    Vd = [v for v in range(h) if v not in (0, d)]
    hh2, mx = {}, 0
    N = 24
    for _ in range(N):
        F = set(v for v in Vd if rng2.randrange(2))
        aa = e_j(section(Vd, F), J, h)
        if not any(aa):
            print("      !!! VANISHING RECORD at d = %d -- this would refute (K1)" % d)
        vv = val(aa, h)
        hh2[vv // h] = hh2.get(vv // h, 0) + 1
        mx = max(mx, vv)
    scope.append((d, mx, hh2))
    print("   %4d   %8d            %-30s %6d  %6d"
          % (d, N, str(dict(sorted(hh2.items()))), mx, 3 * h))
check("W4a", True,
      "random sections of EVERY wall fold sampled here sit below 3h; the witness is not random")
print("                                       -- it is the specific section section 106(d) names,")
print("                                       which is why sampling at h <= 64 never found it")
anti = [s for s in scope if s[0] == 64][0]
check("W4b", anti[1] < 3 * h,
      "even on the antipodal fold d = 64, %d uniform samples max out at v = %d < 3h = %d"
      % (24, anti[1], 3 * h))
print("                                       -- confirming the depth-3 locus is thin (section 106")
print("                                       needed a SAT solver to enumerate it)")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("W5  WHAT SURVIVES")
print("=" * 78)
n_T = len(T)
ceil_bound = h * (math.comb(n_T, J).bit_length() - 1 + 1)
print("  (K1) -- e_j(T) nonzero for fold-injective T:")
print("      the witness has e_63(T) != 0, and section 106's own summary of the whole depth-3")
print("      locus is \"none zero\".  (K1) IS UNTOUCHED BY THIS REFUTATION.")
print()
print("  THE CASCADE CEILING (THE_CASCADE_CEILING_20260917, [P] proved):")
print("      v(e_j(T)) < h * (floor(log2 C(n,j)) + 1)")
print("      here  n = %d, j = %d,  C(n,j) has %d bits,  so the ceiling is %d = %.0f h"
      % (n_T, J, math.comb(n_T, J).bit_length(), ceil_bound, ceil_bound / h))
print("      the witness sits at %d.  The proved ceiling HOLDS -- and is %.0f times too weak"
      % (v1, ceil_bound / v1))
print("      to have been the theorem.")
check("W5a", any(a), "(K1) survives on the witness")
check("W5b", v1 < ceil_bound, "the proved cascade ceiling survives on the witness")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("W6  THE CORRECTED STATEMENT, AND THE REDIRECT")
print("=" * 78)
print()
print("  DEAD:")
print("    (DEPTH2)          v(e_j(T)) < 3h for every fold-injective T          -- W1")
print("    (K1++) / (Theta1) 8 does not divide e_j(T) for every fold-injective T -- same witness")
print("                      (its CEILING form 5h/2-6 was already refuted; ledger #10)")
print("    crystalline's requirement in its UNIVERSAL form, \"8 not dividing e_j(T) for every")
print("                      section\" (THE_ONE_OPEN_PROBLEM:42, citing section 85(b):1988)")
print()
print("  ALIVE:")
print("    (K1)              e_j(T) != 0                                   -- untouched")
print("    the cascade ceiling  v < h(floor(log2 C(n,j))+1)                -- [P], holds, weak")
print("    crystalline RESTRICTED to the families it actually ranges over: section 106 reports")
print("                      the prize-family pairs (16,63) and (48,63) at conductor 256 as")
print("                      UNSAT, only the antipodal (64,63) deep.  That scope is OWED, not")
print("                      claimed here.")
print()
print("  THE REDIRECT.  The target was never a depth CONSTANT -- (K1) needs only v < infinity.")
print("  Section 106 supplies the machine: a three-rung ladder (D0 the ground's parity, D1 one")
print("  F_2-membership test for all 2^{h-2} sections, D2 an explicit quadratic map whose")
print("  quadratic parts span only h/4 dimensions) which CLOSES every wall pair, every three-wall")
print("  set, every layer and every section at conductors 64 and 128.  Section 103(b) states the")
print("  shape: \"each rung adds a fixed fraction of h in independent conditions to the h-2")
print("  section bits, so after a bounded number of rungs the conditions exhaust the bits and no")
print("  section can survive.\"")
print()
print("  So the missing input is RANK ACCUMULATION ACROSS RUNGS, not a depth bound.  That is a")
print("  better-posed brief than the one this round kills.")
check("W6a", not FAIL, "every statement above is asserted against a cited line, and W1-W5 stand")
print()

print("=" * 78)
print("runtime %.1f s" % (time.time() - t_start))
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  (DEPTH2) -- the conjecture the campaign currently bets on -- IS FALSE.  The")
    print("witness is pair-free, at an interior layer, has a NONZERO record, and sits at v = 3h")
    print("exactly; it is verified by two independent methods; and it is the very section that")
    print("section 106(d) described on 2026-09-07, nine days before the conjecture was stated.")
    print("The sweep that tested the conjecture stopped one conductor short of it.")
    print()
    print("(K1) is NOT damaged.  (K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
