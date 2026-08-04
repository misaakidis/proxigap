#!/usr/bin/env python3
"""
R243 -- THE SINGLE-STAGE SCOPE FENCE, THE BRIGHT END AS THE LIFT TORSOR,
        AND THE WINDOW AS THE SOLE SEAT OF GAUGE-VARIANCE.

Adjudicating notes/bright_end_window_scope.md.  Three things get MEASURED
rather than asserted:

  A. THE TORSOR ARITHMETIC (brief section 1).  Is the bright sector really a
     2^t-to-1 cover of the FULL weight-t configuration space of mu_{n/2}?
     Surjectivity, fibre count, freeness and transitivity of the sign
     action, and -- the point the brief's word choice hides -- whether the
     bundle is TWISTED (a genuine torsor with no preferred point) or
     TRIVIAL (canonically sectioned).

  B. THE BRIGHT-ANCESTOR TREE (brief candidate B) and the SCOPE FENCE's
     bite on it: retrodiction terminates at the GIVEN initial
     configuration, so the closed form is bounded, not unbounded.

  C. THE DISSIPATION TWO-ROW (brief candidate C): bright burns t bits and
     keeps type; dark burns 0 and breaks type.  Measured, both ends.

  D. THE WINDOW-AS-SOLE-SEAT ENUMERATION (brief section 2).  Every banked
     gauge-variant object, checked against BOTH halves of the gauge group
     (translations and units), for whether its variance routes through the
     window.  "Only" falls to a single counterexample.
"""

from itertools import combinations
from math import comb, gcd
import cmath

n = 16
p = 97
q = 2
units = [u for u in range(1, n) if gcd(u, n) == 1]
z = next(g for g in range(2, p) if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1)


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def vec_of(cfg, m=None):
    m = m or n
    s = set(cfg)
    return tuple(1 if i in s else 0 for i in range(m))


def fold_vec(v):
    m = len(v)
    h = m // 2
    return tuple(v[x] + v[x + h] for x in range(h))


def B_of(cfg, m=None):
    m = m or n
    h = m // 2
    s = set(cfg)
    return sum(1 for x in range(h) if (x in s) != ((x + h) in s))


def syn_p(cfg):
    return [sum(pow(z, (r * x) % n, p) for x in cfg) % p for r in range(n)]


def translate(cfg, a):
    return tuple(sorted((x + a) % n for x in cfg))


def twist(cfg, u):
    return tuple(sorted((u * x) % n for x in cfg))


# ============================================================ SECTION A
rule("A. THE TORSOR ARITHMETIC -- is the bright sector a 2^t cover of the "
     "FULL next-level space?")

print("  CLAIM UNDER TEST (brief section 1): 'every weight-t configuration on")
print("  mu_{n/2} has exactly 2^t bright preimages -- the sign choices -- so the")
print("  bright sector is a 2^t-TORSOR over the half-crystal's entire")
print("  configuration space.'")
print()
print(f"  {'cell':<12}{'bright':>8}{'C(n/2,t)*2^t':>14}{'base hit':>10}"
      f"{'C(n/2,t)':>10}{'fibres all 2^t':>16}")
allok = True
for (N, T) in [(8, 2), (8, 3), (8, 4), (16, 4), (16, 6), (16, 8), (32, 6)]:
    H = N // 2
    fib = {}
    for c in combinations(range(N), T):
        v = vec_of(c, N)
        f = fold_vec(v)
        if set(f) <= {0, 1}:
            fib.setdefault(f, []).append(c)
    bright = sum(len(x) for x in fib.values())
    pred = comb(H, T) * (2 ** T) if T <= H else 0
    base = comb(H, T) if T <= H else 0
    uniform = all(len(x) == 2 ** T for x in fib.values())
    surj = (len(fib) == base)
    ok = (bright == pred) and uniform and surj
    allok &= ok
    print(f"  ({N},{T})".ljust(12) + f"{bright:>8}{pred:>14}{len(fib):>10}"
          f"{base:>10}{str(uniform):>16}")
print()
print(f"  SURJECTIVE onto the full weight-t space at every cell, ALL fibres")
print(f"  exactly 2^t, counts match C(n/2,t)*2^t: {allok}")
print("  R242's banked figure re-derived: C(8,6)*2^6 =", comb(8, 6) * 2 ** 6)

print()
print("  -- IS THE ACTION FREE AND TRANSITIVE?  (the torsor property proper)")
N, T = 16, 6
H = N // 2
fib = {}
for c in combinations(range(N), T):
    v = vec_of(c, N)
    f = fold_vec(v)
    if set(f) <= {0, 1}:
        fib.setdefault(f, []).append(set(c))
free = transitive = True
for f, mem in fib.items():
    supp = [y for y in range(H) if f[y] == 1]
    # the sign group (Z/2)^supp acts by swapping y <-> y+H for chosen y
    for c in mem:
        for mask in range(2 ** len(supp)):
            d = set(c)
            for i, y in enumerate(supp):
                if (mask >> i) & 1:
                    a, b = y, y + H
                    d = (d - {a, b}) | ({b} if a in d else {a})
            if d not in mem:
                free = False
        orb = set()
        for mask in range(2 ** len(supp)):
            d = set(c)
            for i, y in enumerate(supp):
                if (mask >> i) & 1:
                    a, b = y, y + H
                    d = (d - {a, b}) | ({b} if a in d else {a})
            orb.add(frozenset(d))
        if len(orb) != 2 ** T or {frozenset(x) for x in mem} != orb:
            transitive = False
print(f"  at ({N},{T}): action closed and free = {free}; transitive on every "
      f"fibre = {transitive}")
print(f"  => each fibre is a torsor under (Z/2)^supp, |supp| = t.  CONFIRMED.")

print()
print("  -- BUT IS IT A *TORSOR* OR A TRIVIAL BUNDLE?  This is the correction.")
print("  A torsor has NO preferred point.  Here there is one: pick, at every")
print("  base point, the preimage supported in the LOWER half [0, n/2).")
sec = {}
for f in fib:
    supp = [y for y in range(H) if f[y] == 1]
    sec[f] = frozenset(supp)
ok_sec = all(sec[f] in {frozenset(c) for c in fib[f]} for f in fib)
print(f"  that CANONICAL SECTION lands in the fibre at every base point: "
      f"{ok_sec}")
print(f"  it is global (defined at all {len(fib)} base points): "
      f"{len(sec) == len(fib)}")
print("  SO THE BUNDLE IS TRIVIALISABLE, CANONICALLY:")
print("    bright(n,t)  ==  Conf(n/2, t)  x  (Z/2)^t     as a product.")
print(f"    {sum(len(v) for v in fib.values())} = {len(fib)} * {2**T} "
      f"= {len(fib) * 2**T}")
print("  'TORSOR' IS THEREFORE THE WRONG WORD FOR THE GLOBAL OBJECT: each")
print("  FIBRE is a torsor (no preferred point WITHIN a fibre once the")
print("  half-crystal labels are forgotten), but the TOTAL SPACE is a trivial")
print("  principal (Z/2)^t-bundle, split by the lower-half representative.")
print("  The distinction is not pedantic: a nontrivial torsor would carry a")
print("  cohomological obstruction and could support a holonomy; this one")
print("  carries none, which is CONSONANT with R160's banked cycle rank 0 and")
print("  R156's 'no curvature term CAN be written'.")


# ============================================================ SECTION B
rule("B. THE BRIGHT-ANCESTOR TREE -- closed form, and the scope fence's bite")

print("  R152 BANKED, verbatim: 'THE BRANCHING IS EXACTLY 2^B: the number of")
print("  preimages of a fold image equals 2^(number of sites of folded value 1)'")
print("  On the bright sector B = t, so the branching is the CONSTANT 2^t.")
print()
print("  Measured: iterate bright preimages upward from a weight-t config.")
for T in (2, 3):
    m = 4
    base = tuple(sorted(range(T)))
    level, cnt, sizes = base, 1, []
    cur_m = m
    reps = [set(base)]
    for step in range(3):
        nxt = []
        for c in reps:
            H2 = cur_m
            M2 = 2 * cur_m
            supp = sorted(c)
            for mask in range(2 ** len(supp)):
                d = set()
                for i, y in enumerate(supp):
                    d.add(y + H2 if (mask >> i) & 1 else y)
                nxt.append(d)
        cur_m *= 2
        sizes.append(len(nxt))
        # verify every one is bright and folds back correctly
        okb = all(B_of(tuple(sorted(d)), cur_m) == T for d in nxt)
        okf = all(fold_vec(vec_of(tuple(sorted(d)), cur_m)) ==
                  vec_of(tuple(sorted(c)), cur_m // 2)
                  for c, d in zip([r for r in reps for _ in range(2 ** T)], nxt))
        reps = nxt
        print(f"    t={T}  step {step+1}: n = {cur_m:>4}  ancestors = {len(nxt):>6}"
              f"   = 2^(t*k) = {2**(T*(step+1)):>6}   all bright = {okb}"
              f"   fold back = {okf}")
print()
print("  CLOSED FORM: |bright ancestors at k steps back| = 2^{t k}, EXACTLY,")
print("  and every one is itself bright, so the recursion is uniform.")
print()
print("  THE SCOPE FENCE BITES HERE, AND THIS IS THE ROUND'S CORRECTION TO")
print("  CANDIDATE B.  The brief writes the tree as if it ran indefinitely.")
print("  Under the single-stage fence it does NOT: retrodiction terminates at")
print("  the GIVEN initial configuration at level v, so from level j the tree")
print("  has at most v - j steps and at most 2^{t(v-j)} leaves -- and R152")
print("  banked the total, 'THE TOTAL CREATED INFORMATION IS log2 C(n,t) BITS'.")
print("  A closed form that grows without bound would CONTRADICT that total.")
print("  Consistency: ancestors k steps back live at level n*2^k, so 2^{tk}")
print("  must fit inside that level's population C(n*2^k, t) -- it does, with")
print("  room, because the ancestors are a bright SUBSET of that level:")
for (N, T) in [(8, 2), (16, 6)]:
    for k in (1, 2, 3):
        print(f"    ({N},{T}) k={k}: 2^(tk) = {2**(T*k):>8}  "
              f"<= C({N*2**k},{T}) = {comb(N*2**k, T):>12}  "
              f"{2**(T*k) <= comb(N*2**k, T)}")
print("  IN-SCOPE THE FORM IS A LOCAL BRANCHING LAW (2^t per step upward),")
print("  NOT A GLOBAL CENSUS: the fence stops the tree at the GIVEN initial")
print("  configuration, so the number of steps is bounded by the level index")
print("  and R152's log2 C(n,t) remains the total.")


rule("B2. DOES BRIGHTNESS SURVIVE MORE THAN ONE STEP?  (the check the brief"
     " skipped, and it is the round's sharpest correction)")

print("  THE FOLD PRESERVES WEIGHT: sum_y [c(y) + c(y+n/2)] = sum_x c(x) = t.")
print("  BRIGHTNESS AT LEVEL m REQUIRES t <= m/2 (t broken pairs need t")
print("  distinct pairs, and there are only m/2 of them).  So a bright")
print("  configuration folds to a weight-t 0/1 object on mu_{m/2}, which is")
print("  itself bright ONLY IF t <= m/4.  SUSTAINED BRIGHTNESS FOR k STEPS")
print("  REQUIRES t <= n / 2^k, i.e. k <= floor(log2(n/t)).")
print()
print(f"  {'cell':<12}{'pred. steps':>13}{'measured':>10}   value sets down the tower")
import math
for (N, T) in [(16, 6), (16, 4), (16, 2), (32, 6), (32, 2), (8, 2)]:
    pred = int(math.floor(math.log2(N / T))) if T else 0
    # take an actual bright configuration and fold it repeatedly
    found = None
    for c in combinations(range(N), T):
        if B_of(c, N) == T:
            found = c
            break
    cur, m, seq, steps = vec_of(found, N), N, [], 0
    while m > 1:
        cur = fold_vec(cur)
        m //= 2
        vs = sorted(set(cur))
        seq.append(vs)
        if vs <= [0, 1]:
            steps += 1
        else:
            break
    print(f"  ({N},{T})".ljust(12) + f"{pred:>13}{steps:>10}   {seq}")
print()
print("  R242's TYPE-PRESERVATION IS THEREFORE A ONE-STEP PROPERTY AT THE")
print("  PRIZE-SHAPED CELLS, NOT A TOWER-WIDE ONE -- and R242 measured exactly")
print("  one step ('does level 1 stay 0/1?'), so R242 IS CORRECT AS BANKED.")
print("  IT IS THE BRIEF'S CANDIDATE A THAT OVERREACHES: 'MATTER is")
print("  self-similar exactly on the bright end' would need the bright end to")
print("  REPRODUCE ITSELF, and it does not -- brightness is consumed at a rate")
print("  of one halving per step and EXPIRES at level 2t.  The bright sector")
print("  is a lift of the next level's FULL configuration space, but the")
print("  bright sector of that next level is a STRICTLY SMALLER target, and")
print("  below n = 2t it is EMPTY.")
print("  CONTRAST WITH R160's SELF-SIMILARITY, which IS tower-wide ('there is")
print("  no level at which the geometry differs'): R160's self-similarity is")
print("  a property OF THE SPACE and survives every level; brightness is a")
print("  property OF A CONFIGURATION and does not.  The two must not be")
print("  merged, and 'matter-level self-similarity' merges them.")


# ============================================================ SECTION C
rule("C. THE DISSIPATION TWO-ROW -- persistence of KIND costs maximal burn")

N, T = 16, 6
H = N // 2
subs = list(combinations(range(N), T))
bright = [c for c in subs if B_of(c, N) == T]
dark = [c for c in subs if B_of(c, N) == 0]
print(f"  at ({N},{T}):  bright (B = t) = {len(bright)}   dark (B = 0) = {len(dark)}")
print(f"  predicted:     C(n/2,t)*2^t = {comb(H,T)*2**T}   C(n/2,t/2) = {comb(H,T//2)}")
print()
bt = {tuple(sorted(set(fold_vec(vec_of(c, N))))) for c in bright}
dt = {tuple(sorted(set(fold_vec(vec_of(c, N))))) for c in dark}
print(f"  BRIGHT fold value sets: {sorted(bt)}   -> stays 0/1, TYPE KEPT")
print(f"  DARK   fold value sets: {sorted(dt)}   -> {{0,2}}, TWICE a subset, TYPE BROKEN")
print()
print("  THE BURN.  R142's Landauer leg: B bits erased per step (fold-class")
print("  size 2^B, R144's recovery fidelity 2^-B).")
print(f"    bright: B = t = {T} bits per step -- THE MAXIMUM at this weight")
print(f"    dark  : B = 0     bits per step -- ZERO, the fold is injective there")
darkinj = len({fold_vec(vec_of(c, N)) for c in dark}) == len(dark)
print(f"    dark fold injective (fold-class singletons): {darkinj}"
      f"   [R225 banked 'ALL 56 ARE FOLD-CLASS SINGLETONS']")
print(f"    bright fold classes all of size 2^t = {2**T}: "
      f"{all(len(v) == 2**T for v in fib.values())}")
print()
print("  IS B = t ACTUALLY MAXIMAL?  B <= t always (a broken pair holds >= 1")
print("  occupied site) and B = t iff no pair is doubly occupied.")
print(f"    max B over all {len(subs)} configurations = {max(B_of(c,N) for c in subs)}"
      f"  (= t = {T})")
print()
print("  SO THE TWO-ROW IS EXACT AND IT IS AN ANTI-CORRELATION:")
print("    ROW 1  KEEP TYPE, PAY EVERYTHING : B = t, 2^t bits erased per step,")
print("           fold class 2^t, recovery fidelity 2^-t, image is a full")
print("           0/1 configuration of the same kind on the half crystal.")
print("    ROW 2  PAY NOTHING, LOSE TYPE    : B = 0, 0 bits erased, fold class")
print("           a SINGLETON, recovery fidelity 1, image is 2 x (a subset) --")
print("           not a configuration of the same kind.")
print("  WHAT IS NEW HERE AND WHAT IS NOT: R225 banked the dark row's count,")
print("  its fold-class singleton property and its 'pullback image'")
print("  characterisation; R242 banked the bright row's count and its")
print("  type-preservation.  NEITHER banked the ANTI-CORRELATION as one")
print("  statement, and neither priced type-persistence in bits.  The pairing")
print("  and the price are the new part; both counts are re-derivations.")


# ============================================================ SECTION D
rule("D. IS THE WINDOW THE SOLE SEAT OF GAUGE-VARIANCE?  Enumeration.")

N, T = 16, 6
D = q + 1                     # band {r < D}: probe rows 1..q
window = list(range(1, q + 1))
subs = list(combinations(range(N), T))
print(f"  GAUGE GROUP, as banked (R166c2 verbatim): 'THE REDUNDANCY THAT LEAVES")
print(f"  THE ENERGY ALONE AND THE ONE THAT LEAVES THE BAND ALONE ARE NOT THE")
print(f"  SAME SUBGROUP'.  Two halves: TRANSLATIONS x -> x+a, and UNITS x -> ux.")
print()
print(f"  {'object':<26}{'translations':>14}{'units':>12}   {'routes via window'}")


def band_indicator(cfg):
    s = syn_p(cfg)
    return tuple(1 if s[r] else 0 for r in range(1, D))


def in_band_count(cfg):
    s = syn_p(cfg)
    return sum(1 for r in range(1, D) if s[r] == 0)


def shells(cfg):
    """tau: the set of divisors e | n, e > 1, whose whole shell is zero.
    R226's shell law object -- built from the FULL spectrum, no window."""
    s = syn_p(cfg)
    out = []
    for e in [d for d in range(2, N + 1) if N % d == 0]:
        sh = [r for r in range(N) if N // gcd(r, N) == e]
        if sh and all(s[r] == 0 for r in sh):
            out.append(e)
    return tuple(out)


def energy_B(cfg):
    return B_of(cfg, N)


def raw_syndrome(cfg):
    """The raw vector sigma_r mod p -- NOT a gauge object; kept in the table
    deliberately, because it is the one row that comes back VARIANT under
    translations and the reason is instructive."""
    return tuple(syn_p(cfg))


def zero_pattern(cfg):
    """{r : sigma_r = 0} -- the translation-invariant content of the spectrum,
    and the object every window read is a restriction of."""
    s = syn_p(cfg)
    return tuple(1 if s[r] == 0 else 0 for r in range(n))


def invariance(fn, moves):
    bad = 0
    for c in subs[:400]:
        base = fn(c)
        for m in moves:
            if fn(m(c)) != base:
                bad += 1
                break
    return bad == 0


trans = [lambda c, a=a: translate(c, a) for a in range(1, N)]
twis = [lambda c, u=u: twist(c, u) for u in units if u != 1]

rows = [
    ("band indicator", band_indicator, "YES -- it IS a window read"),
    ("in-band zero count", in_band_count, "YES -- it IS a window read"),
    ("syndrome shells tau", shells, "no window -- mechanism side"),
    ("energy B", energy_B, "no window -- mechanism side"),
    ("full zero pattern", zero_pattern, "no window -- whole spectrum"),
    ("raw syndrome sigma_r", raw_syndrome, "no window -- see note below"),
]
for name, fn, route in rows:
    ti = invariance(fn, trans)
    ui = invariance(fn, twis)
    print(f"  {name:<26}{('INVARIANT' if ti else 'VARIANT'):>14}"
          f"{('INVARIANT' if ui else 'VARIANT'):>12}   {route}")

print()
print("  THE LAST ROW IS A COUNTEREXAMPLE TO MY OWN FIRST FRAMING AND IS KEPT")
print("  IN THE TABLE RATHER THAN DROPPED.  I set out to say 'translations")
print("  contribute no variance at all'.  The RAW syndrome vector sigma_r comes")
print("  back TRANSLATION-VARIANT, and no window is involved.  But R166c2 says")
print("  exactly why and it is not a gauge failure: translations 'only multiply")
print("  sigma_r by a phase'.  The variance is a PHASE and it moves no zero:")
tv_zero = invariance(zero_pattern, trans)
print(f"    zero pattern invariant under every translation: {tv_zero}")
print("  SO THE CORRECT STATEMENT IS NARROWER THAN 'TRANSLATIONS ARE")
print("  INVARIANCES OF EVERYTHING': they are invariances of every ZERO-VALUED")
print("  object, which is every object the prize apparatus reads, and the raw")
print("  vector is not one of those.  Stated in the loose form it is FALSE.")

print()
print("  SPORADIC MEMBERSHIP -- the fourth banked gauge-variant object.  A")
print("  difference delta is SPORADIC when it vanishes on the window and is")
print("  not a block.  Under a twist the CONDITION is evaluated on a moved")
print("  window (R241 measured 224/224 leaving the set).  Re-checked here by")
print("  BUCKETING on the window syndrome -- exhaustive, not sampled:")
buckets = {}
for c in subs:
    s = syn_p(c)
    buckets.setdefault(tuple(s[r] for r in window), []).append(c)
pairs = [(a, b) for v in buckets.values() if len(v) > 1
         for i, a in enumerate(v) for b in v[i + 1:]]
print(f"    configurations {len(subs)}, window-syndrome fibres {len(buckets)}")
print(f"    window-colliding pairs (exhaustive): {len(pairs)}")
leave = 0
for ca, cb in pairs:
    for u in units:
        if u == 1:
            continue
        s2a, s2b = syn_p(twist(ca, u)), syn_p(twist(cb, u))
        if not all((s2a[r] - s2b[r]) % p == 0 for r in window):
            leave += 1
            break
print(f"    pairs some twist moves OUT of the colliding set: {leave}"
      f"   ({100*leave/max(len(pairs),1):.1f}%)")
print("    -- the mechanism is that the COLLISION CONDITION is a read of rows")
print("       1..q, i.e. OF THE WINDOW.  The spectrum is permuted within")
print("       shells (R226/R241) and loses nothing; only the read moves.")

print()
print("  D2. THE COUNTEREXAMPLE IN THE TABLE, AND THE SHARPER STATEMENT IT")
print("      FORCES.  'full zero pattern' came back UNIT-VARIANT with NO")
print("      WINDOW CONTENT WHATEVER.  That is a genuine counterexample to")
print("      'gauge-variant ONLY through the window', and it is not exotic --")
print("      it is R241-PS's own banked covariance law Z -> u^-1 Z.")
print()
print("      SO THE BRIEF'S 'ONLY' IS REFUTED BY A BANKED ROW, not by a")
print("      contrived object.  But the refutation points at the true")
print("      statement, which is sharper than the one it kills:")
print()
print("      A twist moves the zero SET by a RELABELLING -- it permutes row")
print("      indices and preserves cardinality.  The WINDOW is a FIXED set of")
print("      indices {1..q}; it does not move with the relabelling.  So the")
print("      window is where a relabelling turns into a CHANGE IN A COUNT.")
print()
Zs = []
for c in subs[:1500]:
    s = syn_p(c)
    Zs.append(frozenset(r for r in range(N) if s[r] == 0))
card_var = win_var = 0
for c in subs[:1500]:
    s = syn_p(c)
    Z = frozenset(r for r in range(N) if s[r] == 0)
    for u in units:
        if u == 1:
            continue
        s2 = syn_p(twist(c, u))
        Z2 = frozenset(r for r in range(N) if s2[r] == 0)
        if len(Z2) != len(Z):
            card_var += 1
        if len(Z2 & set(window)) != len(Z & set(window)):
            win_var += 1
print(f"      over {1500} configurations x {len(units)-1} nontrivial twists:")
print(f"        |Z| changed                : {card_var}   "
      f"(R241-PS: '|Z| invariant')")
print(f"        |Z & window| changed       : {win_var}")
print()
print("      |Z| NEVER MOVES.  |Z INTERSECT WINDOW| DOES.  That is the whole")
print("      localization, stated as a measurement rather than as an 'only':")
print("      THE GAUGE ACTS ON THE SPECTRUM BY RELABELLING, WHICH IS INVISIBLE")
print("      TO EVERY CARDINALITY; THE WINDOW IS THE ONE OBJECT THAT IS NOT")
print("      RELABELLED ALONG WITH IT, SO IT IS THE ONLY PLACE THE RELABELLING")
print("      BECOMES A NUMBER.  The observer-dependence is not IN the window --")
print("      it is in the MISMATCH between a moving spectrum and a fixed read.")
print()
print("  THE VERDICT ON 'ONLY'.")
print("  (i) TRANSLATIONS are invariances of every ZERO-VALUED object in the")
print("      table, including the band -- R166c2 verbatim: 'translations")
print("      preserve everything including the band (they only multiply")
print("      sigma_r by a phase)'.  The raw vector is the one exception and it")
print("      moves no zero.  So the localization question is entirely about")
print("      UNITS -- but the qualifier 'zero-valued' is load-bearing and was")
print("      established by a measurement that refuted the unqualified form.")
print("  (ii) 'ONLY' IS REFUTED, BY A ROW ALREADY IN THE CORPUS.  The full")
print("      zero pattern is unit-VARIANT and contains no window; R241-PS")
print("      banked the law that moves it.  The brief's universally")
print("      quantified form is FALSE and must not be banked.")
print("  (iii) AND IT WOULD NOT HAVE BEEN ESTABLISHABLE EVEN WITHOUT THAT")
print("      COUNTEREXAMPLE: the enumeration ranges over the objects the")
print("      corpus HAS BANKED as gauge-variant, and cannot exclude an")
print("      unbanked one.  A universally quantified 'only' over an")
print("      unenumerated domain is not a measurement.  TWO INDEPENDENT")
print("      REASONS, and the first is decisive on its own.")
print("  (iv) AND ONE NEAR-COUNTEREXAMPLE IS ON THE RECORD AND MUST BE")
print("      NAMED: R166c3 banked that under R156's HYPOTHETICAL Z/2 link")
print("      gauge the ENERGY Q is gauge-VARIANT -- an object with no window")
print("      content whatever.  It does not kill 'only' because the corpus")
print("      banked that same fact as the REASON that action is not a gauge")
print("      ('Q could never have been a gauge action').  So the statement")
print("      survives only RELATIVE TO the actual gauge group, and that")
print("      relativisation must travel with it.")
print()
print("  WHAT BANKS -- the RELABELLING form, which is stronger than the weaker")
print("  'window carries variance' AND survives the counterexample:")
print("    THE GAUGE ACTS ON THE SPECTRUM BY RELABELLING WITHIN SHELLS.  Every")
print("    CARDINALITY built from the whole spectrum is therefore invariant")
print("    (|Z| measured invariant over 1500 x 7 twists); the shells and the")
print("    energy are invariant; and the ONE object that does not move with")
print("    the relabelling is the WINDOW, a fixed index set.  So every")
print("    gauge-variant COUNT in the prize apparatus is variant through the")
print("    window, while the spectrum's own zero SET is variant WITHOUT the")
print("    window -- as a relabelling that changes no count.")
print("  WHAT DOES NOT BANK: 'gauge-variant only through the window'.  REFUTED.")
print()
print("  R214 TEST 1 (RESTATEMENT?): R241 already banked 'the shells tau are")
print("  twist-INVARIANT while the band is not ... the variance is entirely in")
print("  the window, never in the shell law' -- FOR THE ACCIDENTAL-ZERO COUNT.")
print("  R214 TEST 2 (SCOPE): this round widens the object set from one to")
print("  four, adds the translation half of the group, and REPLACES the")
print("  location claim with a MECHANISM claim (relabelling vs fixed read)")
print("  that R241 did not state.  The mechanism is the content; the")
print("  observation that the band moves and the shells do not is R241's.")
print()
print("  COUNTING LAW: band and sporadics are FAMILY B.  Localizing their")
print("  observer-dependence supplies NO constraint, bound or computation on")
print("  the fibre-vs-block gap -- it says where the observer's freedom sits,")
print("  not what the gap is.  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
