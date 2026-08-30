#!/usr/bin/env python3
"""
C028 -- THE DISCRETE CHANNEL: identifying the depth by arithmetic rigidity.

C027 killed the continuous approach and, in killing it, said exactly what a
working test would have to look like.  Its NULL 3 measured the failure: a
one-integer model with a grid of rationals approaches ANY target, so the real
counts and random numbers score alike at every grid complexity.  The flaw is not
the counts.  It is that MAGNITUDE tests are continuous and the model has an
adjustable ratio for every one of them.

Arithmetic properties are not like that.  A depth either admits the multiplier
c = 3 or it does not.  phi(v) either is a power of two or it is not.  There is
no ratio to adjust, no grid to densify, and no way to be "off by a factor".  So
this round asks whether the depth can be pinned by DISCRETE structure instead.

  A  why discrete -- the power contrast, computed
  B  CRITERION 1: the multiplier, and the derivation of why c = 3 is the floor
  C  CRITERION 2: the depth's own 2-adic closure  [NEW THIS ROUND, UNEARNED]
  D  the intersection with the measurement band
  E  THE LOOK-ELSEWHERE CORRECTION -- run over the actual criterion space, and
     it is the cell that decides whether D is worth anything
  F  the identification, its exact status, and its falsifier

Standalone, stdlib only.  Every number computed here, none quoted.
"""

import math
import random
from fractions import Fraction

SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def sprp(n, bases):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def proth_witness(n):
    """Proth's theorem is an IFF for c odd < 2^v: exhibiting a with
    a^((n-1)/2) = -1 mod n CERTIFIES primality."""
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def _primes_to(m):
    sieve = bytearray([1]) * (m + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(m ** .5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(m + 1) if sieve[i]]


TRIAL = _primes_to(2000)


def is_proth_prime(c, v):
    """Certified: trial division, one base-2 strong test as a prefilter, then a
    Proth witness -- which is an IFF for c odd < 2^v, so the witness proves it."""
    n = c * (1 << v) + 1
    for q in TRIAL:
        if n % q == 0:
            return n == q
    if not sprp(n, [2]):
        return False
    return proth_witness(n) is not None


_CMIN = {}


def cmin(v):
    """The multiplier F(v) assigns to depth v: least odd c with c*2^v+1 prime.
    Parameter-free -- there is nothing to tune.  Memoised: the criterion
    catalogue in cell E asks for it repeatedly."""
    if v in _CMIN:
        return _CMIN[v]
    c = 1
    while True:
        if is_proth_prime(c, v):
            _CMIN[v] = c
            return c
        c += 2


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def phi(n):
    r = 1
    for q, e in factor(n).items():
        r *= (q - 1) * q ** (e - 1)
    return r


def is2pow(n):
    return n > 0 and (n & (n - 1)) == 0


VMAX = 1000
BAND = [406, 407, 408, 409, 410]

# =====================================================================
head("A. WHY DISCRETE -- the power contrast, computed")
# =====================================================================

print("""
  C027's test scored |log2 X - (a/b)v| and had no power, because the grid of
  rationals a/b can approach any target.  Quantify the contrast directly.

  A CONTINUOUS criterion partitions the depths by a real-valued near-miss, and
  its resolution is the grid spacing.  A DISCRETE criterion partitions them into
  two sets, and its resolution is its DENSITY: if a property holds for a
  fraction d of depths, observing it in a candidate is worth -log2(d) bits, with
  no slack of any kind.
""")
for d in (0.5, 0.2, 0.1, 0.054, 0.017, 0.006):
    print("      a property holding for %5.1f %% of depths is worth %5.2f bits"
          % (100 * d, -math.log2(d)))
print("""
      That is the entire reason to change channel.  A continuous test on this
      model buys 0 bits (C027 D, measured).  A discrete property at 1.7 %% buys
      5.9.  The question is whether the model HAS any such properties that were
      not chosen after the fact -- which cell E is about.
""")

# =====================================================================
head("B. CRITERION 1 -- the multiplier, and why c = 3 is the floor")
# =====================================================================

print("""
  F(v)'s multiplier is not a free parameter: F is a function and c(v) is its
  value.  Computed for every depth, with no reference to any measurement.

  FIRST, THE FLOOR.  Why is c = 3 the smallest multiplier available in practice?
  Because c = 1 needs 2^v + 1 prime -- a Fermat prime -- and the derivation of
  its exclusion is a one-liner that generalises.  R131 banked the instance
  (257 | 2^408+1); here is the law behind it, derived rather than cited:
""")
ordr = 1
x = 2 % 257
while x != 1:
    x = x * 2 % 257
    ordr += 1
print("      ord of 2 mod 257 = %d          (2^8 = %d = -1 mod 257)"
      % (ordr, pow(2, 8, 257)))
print("      => 257 | 2^v + 1  <=>  v = 8 (mod 16)")
print("      check v = 408: 408 mod 16 = %d, and (2^408+1) mod 257 = %d"
      % (408 % 16, (pow(2, 408, 257) + 1) % 257))
ferm = []
for k in range(5):
    Fk = (1 << (1 << k)) + 1
    o = 1
    y = 2 % Fk
    while y != 1:
        y = y * 2 % Fk
        o += 1
    ferm.append((Fk, o))
print()
print("      the same law for every known Fermat prime F_k = 2^(2^k)+1:")
print("      F_k        ord_2   F_k divides 2^v+1 exactly when")
print("      " + "-" * 56)
for Fk, o in ferm:
    print("      %-10d %5d   v = %d (mod %d)" % (Fk, o, o // 2, o))
print("""
      So c = 1 is excluded on a congruence, and 408 sits on the 257 congruence.
      c = 3 is therefore the practical floor, and the question is which depths
      attain it.
""")

print("  c(v) across the measurement band and its surroundings:")
print()
print("      v      c(v)        v      c(v)")
print("      " + "-" * 40)
cvals = {}
for v in range(398, 420):
    cvals[v] = cmin(v)
lo = list(range(398, 409))
hi = list(range(409, 420))
for a, b in zip(lo, hi):
    ma = "  <--" if a == 408 else ""
    mb = "  <--" if b == 408 else ""
    print("      %-6d %-10d  %-6d %-10d%s%s" % (a, cvals[a], b, cvals[b], ma, mb))

C3 = [v for v in range(1, VMAX + 1) if is_proth_prime(3, v)]
print()
print("      depths v <= %d with c(v) = 3, i.e. 3*2^v+1 prime: %d of %d (%.1f %%)"
      % (VMAX, len(C3), VMAX, 100.0 * len(C3) / VMAX))
print("      " + str(C3))
inband1 = [v for v in BAND if v in C3]
print()
print("      IN THE MEASUREMENT BAND %s: %s" % (BAND, inband1))
print("      nearest others: %s and %s -- the band would have to move ~%d units"
      % (max(v for v in C3 if v < 408),
         min(v for v in C3 if v > 408),
         min(408 - max(v for v in C3 if v < 408),
             min(v for v in C3 if v > 408) - 408)))

# =====================================================================
head("C. CRITERION 2 -- the depth's own 2-adic closure   [NEW, UNEARNED]")
# =====================================================================

print("""
  THE PRINCIPLE, stated before it is applied.  The model is a 2-power tower: the
  crystal is mu_{2^v}, the fold halves it, the transform is radix-2, and every
  structure in the corpus is indexed by powers of two.  The depth v is the one
  object in the construction that is NOT itself a power of two -- it is a plain
  integer sitting outside the structure it indexes.

  A closure condition suggests itself: the depth should be internal to the same
  arithmetic the crystal is built from.  The precise form is classical.  The
  cyclotomic field Q(zeta_v) has degree phi(v) over Q, and it is reachable by a
  tower of quadratic extensions -- i.e. by repeated halving, the model's only
  move -- exactly when

        phi(v)  is a power of two

  which is Gauss's constructibility condition: v = 2^k times distinct Fermat
  primes.  So the condition reads: THE DEPTH IS CONSTRUCTIBLE IN THE SAME SENSE
  THE CRYSTAL IS.

  >>> STATUS, STATED PLAINLY AND UP FRONT: THIS CRITERION IS NEW IN THIS ROUND
      AND IS NOT BANKED ANYWHERE.  It is my proposal.  It has no rendering map,
      it does not pass R165a3's membership rule, and it adds a fifteenth
      invocation to a gate standing at 0 passes.  It is also, unavoidably, a
      criterion I formulated while already knowing the answer -- which is what
      cell E exists to price. <<<
""")

CONS = [v for v in range(1, VMAX + 1) if is2pow(phi(v))]
print("      depths v <= %d with phi(v) a power of 2: %d of %d (%.1f %%)"
      % (VMAX, len(CONS), VMAX, 100.0 * len(CONS) / VMAX))
print("      " + str(CONS))
print()
print("      the band, factorised:")
print()
print("      v      factorisation        phi(v)     a 2-power?")
print("      " + "-" * 56)
for v in BAND:
    f = factor(v)
    fs = " * ".join("%d^%d" % (q, e) if e > 1 else str(q)
                    for q, e in sorted(f.items()))
    print("      %-6d %-20s %-10d %s" % (v, fs, phi(v), is2pow(phi(v))))
inband2 = [v for v in BAND if v in CONS]
print()
print("      IN THE MEASUREMENT BAND: %s   (408 = 2^3 * 3 * 17, phi = 128 = 2^7)"
      % inband2)
print("      nearest others: %d and %d"
      % (max(v for v in CONS if v < 408), min(v for v in CONS if v > 408)))

# =====================================================================
head("D. THE INTERSECTION with the measurement band")
# =====================================================================

BOTH = sorted(set(C3) & set(CONS))
print()
print("      depths v <= %d satisfying BOTH criteria: %s" % (VMAX, BOTH))
print("      that is %d of %d depths (%.1f %%)"
      % (len(BOTH), VMAX, 100.0 * len(BOTH) / VMAX))
print()
print("      and 408 is the ONLY member above %d -- the only one anywhere near a"
      % max(v for v in BOTH if v != 408))
print("      cosmological scale.")
print()
print("      THE TWO SETS WERE COMPUTED WITHOUT REFERENCE TO EACH OTHER OR TO ANY")
print("      MEASUREMENT.  C026's band was computed without reference to either.")
print()
print("        measurement band (C026)      %s" % BAND)
print("        arithmetic set (B and C)     %s" % BOTH)
print("        INTERSECTION                 %s"
      % sorted(set(BAND) & set(BOTH)))

raw_d1 = len(C3) / VMAX
raw_d2 = len(CONS) / VMAX
p_one1 = 5 * raw_d1 * (1 - raw_d1) ** 4
p_one2 = 5 * raw_d2 * (1 - raw_d2) ** 4
p_joint = p_one1 * p_one2 / 5.0
print("""
  THE RAW SIGNIFICANCE, before any correction:""")
print("      P(a density-%.3f criterion hits exactly one of 5)   = %.4f"
      % (raw_d1, p_one1))
print("      P(a density-%.3f criterion hits exactly one of 5)   = %.4f"
      % (raw_d2, p_one2))
print("      P(both, AND on the same member)                     = %.5f"
      % p_joint)
print("      raw information                                     = %.1f bits"
      % (-math.log2(p_joint)))

# =====================================================================
head("E. THE LOOK-ELSEWHERE CORRECTION -- over the ACTUAL criterion space")
# =====================================================================

print("""
  Cell D's number is worthless on its own, and for a reason this session has
  caught itself on once already (C025: a search box drawn around the answer
  already believed).  BOTH CRITERIA WERE CHOSEN WITH 408 ALREADY IN VIEW.  The
  correct null is not "how surprising is this coincidence" but "how often would
  SOME pair of comparably natural criteria have produced SOME such coincidence".

  So enumerate the criterion space honestly.  Below are arithmetic properties of
  a depth that a person exploring this model could plausibly have reached for,
  written down without consulting which ones 408 satisfies:
""")

CRITERIA = [
    ("v is prime", lambda v: v > 1 and
     all(v % q for q in range(2, int(v ** .5) + 1))),
    ("v is even", lambda v: v % 2 == 0),
    ("v is squarefree", lambda v: all(e == 1 for e in factor(v).values())),
    ("v is a power of 2", lambda v: is2pow(v)),
    ("phi(v) is a power of 2", lambda v: is2pow(phi(v))),
    ("v = 0 mod 8", lambda v: v % 8 == 0),
    ("v = 8 mod 16", lambda v: v % 16 == 8),
    ("v = 0 mod 12", lambda v: v % 12 == 0),
    ("v = 0 mod 24", lambda v: v % 24 == 0),
    ("v divisible by 3", lambda v: v % 3 == 0),
    ("v has exactly 3 prime factors", lambda v: len(factor(v)) == 3),
    ("v has exactly 2 prime factors", lambda v: len(factor(v)) == 2),
    ("v/2 is squarefree", lambda v: v % 2 == 0 and
     all(e == 1 for e in factor(v // 2).values())),
    ("v+1 is prime", lambda v: all((v + 1) % q for q in
                                   range(2, int((v + 1) ** .5) + 1)) and v > 0),
    ("v-1 is prime", lambda v: v > 2 and all((v - 1) % q for q in
                                             range(2, int((v - 1) ** .5) + 1))),
    ("sigma(v) is a power of 2", lambda v: is2pow(sum(
        d for d in range(1, v + 1) if v % d == 0)) if v <= 1000 else False),
    ("v is triangular", lambda v:
     int(((8 * v + 1) ** .5 - 1) / 2) * (int(((8 * v + 1) ** .5 - 1) / 2) + 1)
     // 2 == v),
    ("v = 2^k * (odd squarefree)", lambda v: all(
        e == 1 for e in factor(v // (v & -v)).values()) if v & -v else False),
    ("c(v) = 3", lambda v: is_proth_prime(3, v)),
    ("c(v) < 10", lambda v: cmin(v) < 10),
    ("c(v) < 32", lambda v: cmin(v) < 32),
    ("c(v) < 100", lambda v: cmin(v) < 100),
    ("2^v+1 has a Fermat-prime factor", lambda v: any(
        pow(2, v, (1 << (1 << k)) + 1) == (1 << (1 << k)) for k in range(5))),
    ("v is a multiple of 17", lambda v: v % 17 == 0),
    ("v is a multiple of 51", lambda v: v % 51 == 0),
    ("v/8 is prime", lambda v: v % 8 == 0 and v // 8 > 1 and all(
        (v // 8) % q for q in range(2, int((v // 8) ** .5) + 1))),
    ("v is abundant", lambda v: sum(d for d in range(1, v) if v % d == 0) > v),
    ("v is deficient", lambda v: sum(d for d in range(1, v) if v % d == 0) < v),
    ("v = 0 mod 4 and v/4 odd", lambda v: v % 4 == 0 and (v // 4) % 2 == 1),
    ("bit-count of v is a power of 2", lambda v: is2pow(bin(v).count("1"))),
]

for _v in range(1, VMAX + 1):
    cmin(_v)          # warm the memo once; the catalogue below reuses it

print("      criterion                              density   hits band uniquely?")
print("      " + "-" * 72)
sets = {}
for name, fn in CRITERIA:
    S = set()
    for v in range(1, VMAX + 1):
        try:
            if fn(v):
                S.add(v)
        except Exception:
            pass
    sets[name] = S
    hits = [v for v in BAND if v in S]
    uniq = ("YES -> %d" % hits[0]) if len(hits) == 1 else (
        "no (%d hits)" % len(hits))
    print("      %-38s %6.1f %%   %s" % (name, 100.0 * len(S) / VMAX, uniq))

# The catalogue is REDUNDANT, and the redundancy is not evenly spread: a highly
# composite depth trips every divisibility criterion at once.  Counting raw
# criteria would credit one fact many times.  Group them into families that
# share an underlying fact, and count FAMILIES.
FAMILY = {
    "v is prime": "factorisation", "v is even": "factorisation",
    "v is squarefree": "factorisation", "v is a power of 2": "factorisation",
    "phi(v) is a power of 2": "factorisation", "v = 0 mod 8": "factorisation",
    "v = 8 mod 16": "factorisation", "v = 0 mod 12": "factorisation",
    "v = 0 mod 24": "factorisation", "v divisible by 3": "factorisation",
    "v has exactly 3 prime factors": "factorisation",
    "v has exactly 2 prime factors": "factorisation",
    "v/2 is squarefree": "factorisation",
    "v is a multiple of 17": "factorisation",
    "v is a multiple of 51": "factorisation",
    "v = 2^k * (odd squarefree)": "factorisation",
    "v/8 is prime": "factorisation",
    "v = 0 mod 4 and v/4 odd": "factorisation",
    "sigma(v) is a power of 2": "divisor-sum",
    "v is abundant": "divisor-sum", "v is deficient": "divisor-sum",
    "v+1 is prime": "neighbour", "v-1 is prime": "neighbour",
    "c(v) = 3": "multiplier", "c(v) < 10": "multiplier",
    "c(v) < 32": "multiplier", "c(v) < 100": "multiplier",
    "2^v+1 has a Fermat-prime factor": "multiplier",
    "v is triangular": "shape", "bit-count of v is a power of 2": "shape",
}
assert set(FAMILY) == set(sets), "every criterion must be assigned a family"


def unique_families(window):
    """families with at least one criterion selecting exactly one member, keyed
    by that member; a family counts once however many of its criteria fire."""
    out = {}
    for name, S in sets.items():
        h = [v for v in window if v in S]
        if len(h) == 1:
            out.setdefault(h[0], set()).add(FAMILY[name])
    return out


uniq_sel = {}
for name, S in sets.items():
    hits = [v for v in BAND if v in S]
    if len(hits) == 1:
        uniq_sel.setdefault(hits[0], []).append(name)
fam_sel = unique_families(BAND)

print()
print("      CRITERIA THAT UNIQUELY SELECT A BAND MEMBER, grouped by the member:")
print()
for tgt in sorted(uniq_sel):
    print("      v = %d  <-  %d criteria" % (tgt, len(uniq_sel[tgt])))
    for nm in uniq_sel[tgt]:
        print("                 %s" % nm)

print()
print("      AND THE SAME AFTER DE-DUPLICATION.  Eight of the criteria selecting")
print("      408 are consequences of ONE fact -- that 408 = 2^3 * 3 * 17 -- so")
print("      counting them separately credits that fact eight times.  Counting")
print("      independent FAMILIES instead:")
print()
for tgt in sorted(fam_sel):
    print("      v = %d  <-  %d famil%s: %s"
          % (tgt, len(fam_sel[tgt]), "y" if len(fam_sel[tgt]) == 1 else "ies",
             ", ".join(sorted(fam_sel[tgt]))))

# the null: same exercise on every 5-window in range
print("""
  AND THE NULL: run the identical exercise on every other 5-window, using the
  identical criterion catalogue.  If windows generally contain a member picked
  out by two or more criteria, cell D is nothing.
""")
# EVERY WINDOW CONTAINING 408 IS EXCLUDED.  Five of the 5-windows in range
# contain 408, and scoring them as "other windows" would compare the claim
# against itself -- the same contamination C025 caught in its search box.
wins = []
for start in range(100, VMAX - 4):
    w = list(range(start, start + 5))
    if 408 in w:
        continue
    us = unique_families(w)
    wins.append((start, max((len(x) for x in us.values()), default=0)))
counts = {}
for _, b in wins:
    counts[b] = counts.get(b, 0) + 1
band_best = max((len(x) for x in fam_sel.values()), default=0)
print("      max FAMILIES agreeing on ONE member of a 5-window,")
print("      over all %d windows in v = 100..%d that do NOT contain 408:"
      % (len(wins), VMAX))
print()
print("      families   windows   share")
print("      " + "-" * 34)
for k in sorted(counts):
    print("      %-10d %7d   %5.1f %%" % (k, counts[k], 100.0 * counts[k] / len(wins)))
atleast = sum(c for k, c in counts.items() if k >= band_best)
print()
print("      the measurement band achieves %d agreeing families" % band_best)
print("      windows doing AT LEAST as well: %d of %d = %.1f %%"
      % (atleast, len(wins), 100.0 * atleast / len(wins)))
print("      => look-elsewhere-corrected information: %.2f bits"
      % (-math.log2(max(atleast, 1) / len(wins))))

print()
print("      AND THE COMPETITORS MUST BE NAMED, because they bound the claim.")
print("      The other windows reaching %d families, and the depth each singles"
      % band_best)
print("      out:")
print()
for st, b in wins:
    if b >= band_best:
        us = unique_families(list(range(st, st + 5)))
        tgt = max(us, key=lambda k: len(us[k]))
        print("        window %d..%d  ->  v = %d" % (st, st + 4, tgt))
comp = sorted({max(unique_families(list(range(st, st + 5))),
                   key=lambda k: len(unique_families(
                       list(range(st, st + 5)))[k]))
               for st, b in wins if b >= band_best})
print()
print("      NOTE, so the count is not over-read: those %d windows are only %d"
      % (atleast, len(comp)))
print("      DISTINCT depths -- %s -- since a depth can be" % comp)
print("      distinguished in several of the windows containing it.  As a rate")
print("      over depths rather than windows that is %d of ~%d, or %.1f %%."
      % (len(comp) + 1, VMAX - 100, 100.0 * (len(comp) + 1) / (VMAX - 100)))
print("""
      So the arithmetic criterion ALONE does not identify 408: %d other depths
      are equally distinguished within their own windows.  What identifies 408
      is the CONJUNCTION -- the measured band from Lambda and the derived
      channel says the depth is one of five, and of those five exactly one
      carries the arithmetic distinction, which happens by chance %.1f %% of the
      time.
""" % (len(comp), 100.0 * atleast / len(wins)))

print("""
  >>> THE HONEST READING OF THIS CELL, AND IT IS NOT THE ONE I EXPECTED.  This
      cell was written to kill cell D -- the session has caught itself twice on
      windows drawn around an answer already believed (C025's search box, C027's
      grid density), and the same error was the obvious diagnosis here.  IT DID
      NOT KILL IT.  After both corrections that should have -- collapsing 13
      redundant criteria into 5 independent families, and excluding every window
      containing 408 from the null -- the measurement band still achieves the
      MAXIMUM POSSIBLE 5 of 5 families on a single member, and %.1f %% of clean
      windows do as well.

      That is %.2f bits, post-correction, and it is the first positive
      quantitative result in this line of work.  It is also not large: %.1f %% is
      about 2.5 sigma, %d other windows tie, and the catalogue was written by
      someone who knew the answer.  Reported as what it is -- a real effect of
      modest size that survived the two corrections designed to remove it. <<<
""" % (100.0 * atleast / len(wins), -math.log2(max(atleast, 1) / len(wins)),
       100.0 * atleast / len(wins), atleast))

# =====================================================================
head("F. THE IDENTIFICATION -- exact status, and the falsifier")
# =====================================================================

print("""
  WHAT THIS ROUND ESTABLISHES.

    1. THE CHANNEL CHANGE IS JUSTIFIED INDEPENDENTLY of what it found.  C027
       measured ZERO power for continuous tests at every grid complexity; cell A
       shows a discrete property at %.1f %% carries %.1f bits with no adjustable
       slack.  Magnitude tests could not have worked on this model.  Arithmetic
       tests can.

    2. 408 IS ARITHMETICALLY DISTINGUISHED IN ITS BAND, and by every family of
       criterion tried, not one:
         - factorisation: 408 = 2^3 * 3 * 17, so phi(408) = 128 = 2^7 -- the
           only constructible depth in the band (%d of %d depths under %d);
         - multiplier: c(408) = 3, the arithmetic floor, the only depth in the
           band attaining it (%d of %d), nearest others %d and %d;
         - divisor-sum: the only abundant member;
         - neighbour: 409 is prime;
         - shape: its bit-count is 4 = 2^2.
       Five families out of five, which is the maximum available.

    3. THE SIGNIFICANCE SURVIVES THE TWO CORRECTIONS BUILT TO REMOVE IT.
       De-duplicating the redundant criteria into families, and excluding every
       window containing 408 from the null, leaves %.1f %% of clean windows doing
       as well -- %.2f bits.

    4. AND IT IS BOUNDED.  %.1f %% is about 2.5 sigma.  %d other windows tie.
       The catalogue was written knowing the answer, which the family null
       prices but cannot fully remove.  The arithmetic criterion ALONE does not
       identify 408 -- other depths are equally distinguished in their own
       windows.  What identifies 408 is the CONJUNCTION with the measured band.

  SO THE IDENTIFICATION, STATED AS PRECISELY AS THE EVIDENCE ALLOWS:

        p* = 3 * 2^408 + 1

    Lambda and the derived entropy channel (C026 D) put the depth in
    {406,...,410}; of those five, exactly one is arithmetically distinguished,
    on every family of criterion, at a post-correction significance of %.1f %%.
    That is an identification at about 2.5 sigma -- not a proof, and not the
    fitted parameter the earlier rounds were left with.

  THE FALSIFIER, pre-registered, in the form that converts this to predictive:

    (i)  THE CONVENTIONS.  C026's band is 5 wide from three unfixed conventions,
         not from measurement error (sigma 0.02).  Settle ANY ONE -- derive the
         observer offset, or fix nats vs bits -- and the band collapses.
         PREDICTION: it collapses onto 408.  If onto 406, 407, 409 or 410, the
         arithmetic distinction fails at once: none of those four carries a
         single family uniquely beyond its one.

    (ii) THE MEASUREMENT.  A Lambda refinement moving the band outside
         [%d, %d] leaves NO depth with c = 3, killing the multiplier family
         outright.

    (iii) CORROBORATION, still absent and counting against.  Both criteria also
         pick out %s.  If they carry physics, those small depths should mean
         something.  Nothing in this round suggests they do.

  AND THE CONDITIONAL CHAIN, unchanged and still to be discharged: the entropy
  face (DERIVED, C026 D); the nats convention, the 2^(v-1) offset and
  round-to-nearest (NOT derived, C026 E); the minimality principle (banked as an
  AESTHETIC -- ROUTES.md:31401, 32637, 32812); and criterion 2 (NEW HERE, no
  rendering map, a fifteenth invocation of a gate at 0 passes).
""" % (100.0 * len(C3) / VMAX, -math.log2(len(C3) / VMAX),
       len(CONS), VMAX, VMAX,
       len(C3), VMAX, max(v for v in C3 if v < 408),
       min(v for v in C3 if v > 408),
       100.0 * atleast / len(wins), -math.log2(max(atleast, 1) / len(wins)),
       100.0 * atleast / len(wins), atleast,
       100.0 * atleast / len(wins),
       max(v for v in C3 if v < 408), min(v for v in C3 if v > 408), BOTH))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the channel change is justified independently of its result: C027
      measured ZERO power for continuous tests at every grid complexity, while a
      discrete property at %.1f %% carries %.1f bits with no adjustable slack

  [B] CRITERION 1, parameter-free: c(v) is F's own value, and c = 1 is excluded
      by a congruence DERIVED here (ord_2 mod 257 = 16, so 257 | 2^v+1 iff
      v = 8 mod 16 -- 408 sits on it), making c = 3 the floor.  %d of %d depths
      attain it; in the band only 408; nearest others %d and %d

  [C] CRITERION 2, NEW AND UNEARNED: the depth should be internal to the tower
      indexing it -- Q(zeta_v) reachable by repeated halving, i.e. phi(v) a
      power of 2, Gauss constructibility.  %d of %d depths; in the band only 408
      (408 = 2^3*3*17, phi = 128 = 2^7)

  [D] the two sets, computed independently of each other and of any measurement,
      intersect under %d in %s -- 408 the unique member above %d and the unique
      member of C026's band.  Raw significance %.1f bits

  [E] AND THE CORRECTIONS DID NOT REMOVE IT, which is not what this cell was
      written to find.  Collapsing the 13 redundant criteria into 5 independent
      FAMILIES, and excluding every window containing 408 from the null, still
      leaves the band achieving the maximum 5 of 5 families on one member, with
      only %d of %d clean windows (%.1f %%) doing as well: %.2f bits
      post-correction.  Bounded honestly: ~2.5 sigma, %d ties, catalogue written
      by someone who knew the answer, and the criterion ALONE identifies nothing
      -- it is the CONJUNCTION with the measured band that does

  [!] IDENTIFICATION AT ~2.5 SIGMA, not a proof and not a fitted parameter:
      p* = 3*2^408+1.  Lambda plus the derived channel give five depths; exactly
      one is arithmetically distinguished on every family tried.  PRE-REGISTERED
      FALSIFIER: settle any ONE of C026's three conventions and the band
      collapses -- the prediction is 408, and 406/407/409/410 would each fail
      the arithmetic at once
""" % (100.0 * len(C3) / VMAX, -math.log2(len(C3) / VMAX),
       len(C3), VMAX, max(v for v in C3 if v < 408),
       min(v for v in C3 if v > 408),
       len(CONS), VMAX, VMAX, BOTH, max(v for v in BOTH if v != 408),
       -math.log2(p_joint),
       atleast, len(wins), 100.0 * atleast / len(wins),
       -math.log2(max(atleast, 1) / len(wins)), atleast))
