#!/usr/bin/env python3
"""C008 -- IS 408 INTERNALLY DISTINGUISHED?  The numeral test, the common-origin
test, and the one crystal-internal criterion that could select a depth.

WHY THIS ROUND.  C006 proved the observations CANNOT select v: for integer-shell
models the fractional part of log2(observable) is invariant under the choice of
prime, and the one place v enters non-integrally (log2 c(v)) is refuted at 72-166
sigma by two constants that would have to share a fractional part and do not.
So if v is determined at all, it is determined INTERNALLY.  This round tests the
internal candidates, under the corpus's own collect-by-numeral law (R208/R180/
R211): a pile of properties of a NUMERAL is worth nothing unless they are typed
to a COMMON ORIGIN.

  A. THE NUMERAL TEST.  Score every integer up to 4096 on a MECHANICALLY
     GENERATED family list (not cherry-picked after seeing 408) and find where
     408 ranks.  If 408 is typical, the corpus's attachment to it is unfounded.
  B. THE COMMON-ORIGIN TEST.  For the families 408 does hit, do they share an
     origin, or are they unrelated facts about one numeral?
  C. THE CRYSTAL-INTERNAL CRITERION -- the only one that is about the CRYSTAL
     rather than the numeral: a depth whose field has NO unused structure, i.e.
     c(v) = 1, a trivial odd part.  Where are those depths, and can one be large?
  D. WHAT SURVIVES, ranked.

Reproduce:  python3 experiments/c008_is_408_internally_distinguished.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

N = 4096
TARGET = 408

# Euler's 65 idoneal numbers (classical, complete list; at most 1-2 more exist)
IDONEAL = {1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,21,22,24,25,28,30,33,37,40,42,45,
           48,57,58,60,70,72,78,85,88,93,102,105,112,120,130,133,165,168,177,190,
           210,232,240,253,273,280,312,330,345,357,385,408,462,520,760,840,1320,
           1365,1848}


def families():
    """MECHANICALLY GENERATED family list.  Every family is defined by a rule,
    not selected after inspecting 408.  Index bounds are uniform (i >= 3 for
    polygonal, so the trivial 'every n is the 2nd n-gonal number' is excluded)."""
    fam = {}
    # polygonal numbers, s = 3..12, index i >= 3
    for s in range(3, 13):
        S = set()
        i = 3
        while True:
            v = i * ((s - 2) * i - (s - 4)) // 2
            if v > N:
                break
            S.add(v); i += 1
        fam[f"{s}-gonal"] = S
    # binary recurrences x_{k+1} = a x_k + b x_{k-1}, small (a,b), both seeds
    for a in (1, 2, 3):
        for b in (1, 2):
            for seed in ((0, 1), (2, a)):
                S = set(); x, y = seed
                while y <= N:
                    S.add(y); x, y = y, a * y + b * x
                    if y == x:
                        break
                fam[f"rec(a={a},b={b},s={seed})"] = {v for v in S if 0 < v <= N}
    # powers and near-powers
    for base in (2, 3, 5):
        for off in (-1, 0, 1):
            S = set()
            e = 1
            while base ** e + off <= N:
                if base ** e + off > 0:
                    S.add(base ** e + off)
                e += 1
            fam[f"{base}^k{off:+d}"] = S
    # perfect powers
    fam["squares"] = {i * i for i in range(1, int(N ** .5) + 2) if i * i <= N}
    fam["cubes"] = {i ** 3 for i in range(1, 20) if i ** 3 <= N}
    # smooth numbers
    for B in (3, 5, 7):
        S = set()
        for n in range(1, N + 1):
            m = n
            for q in [p for p in (2, 3, 5, 7) if p <= B]:
                while m % q == 0:
                    m //= q
            if m == 1:
                S.add(n)
        fam[f"{B}-smooth"] = S
    # divisor-count records (highly composite)
    S = set(); best = 0
    for n in range(1, N + 1):
        d = sum(1 for k in range(1, int(n ** .5) + 1) if n % k == 0)
        d = 2 * d - (1 if int(n ** .5) ** 2 == n else 0)
        if d > best:
            best = d; S.add(n)
    fam["highly composite"] = S
    # sums of two squares
    S = set()
    for x in range(0, int(N ** .5) + 1):
        for y in range(x, int(N ** .5) + 1):
            if 0 < x * x + y * y <= N:
                S.add(x * x + y * y)
    fam["sum of 2 squares"] = S
    fam["idoneal"] = {n for n in IDONEAL if n <= N}
    return fam


def cell_A(fam):
    head("A. THE NUMERAL TEST -- is 408 exceptional, or is every integer notable?")
    print(f"  {len(fam)} mechanically generated families, integers 1..{N}.")
    print("  Families are defined by RULES fixed in advance (all polygonal orders")
    print("  3..12 at index >= 3, all small binary recurrences, all near-powers of")
    print("  2/3/5, smooth numbers, divisor-count records, sums of two squares,")
    print("  Euler's idoneal list) -- not selected after looking at 408.\n")
    score = {n: 0 for n in range(1, N + 1)}
    hits408 = []
    for name, S in fam.items():
        for n in S:
            if 1 <= n <= N:
                score[n] += 1
        if TARGET in S:
            hits408.append(name)
    ranked = sorted(score, key=lambda n: (-score[n], n))
    pos = ranked.index(TARGET) + 1
    s408 = score[TARGET]
    vals = list(score.values())
    mean = sum(vals) / len(vals)
    sd = (sum((v - mean) ** 2 for v in vals) / len(vals)) ** .5
    print(f"  408 belongs to {s408} families: {hits408}\n")
    print(f"  {'rank':>6s} {'n':>6s} {'families':>9s}")
    for n in ranked[:12]:
        star = "   <== 408" if n == TARGET else ""
        print(f"  {ranked.index(n)+1:6d} {n:6d} {score[n]:9d}{star}")
    print(f"  ...")
    print(f"  {pos:6d} {TARGET:6d} {s408:9d}   <== 408\n")
    print(f"  mean families per integer : {mean:.2f}")
    print(f"  std dev                   : {sd:.2f}")
    print(f"  408's score               : {s408}  ({(s408-mean)/sd:+.2f} sigma)")
    print(f"  408's rank                : {pos} of {N}  "
          f"(top {100*pos/N:.1f}%)")
    tied = sum(1 for n in range(1, N + 1) if score[n] >= s408)
    print(f"  integers scoring >= 408   : {tied}")
    print()
    if tied > 50:
        print(f"  VERDICT: 408 is NOT exceptional.  {tied} integers below {N} are at")
        print("  least as 'notable' by the same fixed criteria.  Being Pell AND")
        print("  idoneal AND octagonal sounds rare only because those three were")
        print("  named AFTER looking at 408; scored against a pre-fixed family list,")
        print("  408 is unremarkable.  THE COLLECT-BY-NUMERAL LAW BITES.")
    else:
        print(f"  VERDICT: 408 IS unusual -- only {tied} integers score as high.")
    led("A", f"408 hits {s408} of {len(fam)} families, rank {pos}/{N}, "
             f"{(s408-mean)/sd:+.2f} sigma, {tied} integers score >= it")
    return hits408


def cell_B(hits):
    head("B. THE COMMON-ORIGIN TEST -- do 408's properties share a cause?")
    print("  The corpus's law (R208/R180/R211) is that a numeral's properties must")
    print("  be TYPED TO A COMMON ORIGIN or SEPARATED.  Typing 408's three banked")
    print("  properties:\n")
    rows = [
        ("Pell: 408 = P_8, and eps^8 = 577 + 408 sqrt2",
         "Q(sqrt2)", "the REAL quadratic field; 408 is the anti-trace coordinate "
         "of the 8th power of the fundamental unit"),
        ("idoneal: 408 is one of Euler's 65",
         "Q(sqrt-408)", "an IMAGINARY quadratic condition -- one class per genus "
         "for discriminant -4n.  A DIFFERENT field, and a different sign"),
        ("octagonal: 408 = 12*(3*12-2)",
         "none", "a polygonal identity n(3n-2); no field, no arithmetic content -- "
         "it is a statement about the numeral's factorisation into 12 and 34"),
    ]
    for what, origin, why in rows:
        print(f"    {what}")
        print(f"       origin : {origin}")
        print(f"       {why}")
        print()
    print("  VERDICT: NO COMMON ORIGIN.  Pell lives in the real quadratic field")
    print("  Q(sqrt2), idoneality in an imaginary quadratic one, and octagonality")
    print("  in no field at all.  The three are unrelated facts about one numeral,")
    print("  which is precisely the configuration the collect-by-numeral law was")
    print("  written to reject.  They must be SEPARATED, and separated they carry")
    print("  no joint weight.")
    print()
    print("  ONE OF THE THREE DOES SURVIVE AS STRUCTURE, and it should be said:")
    print("  the Pell property is genuinely typed -- 408 is the Galois-odd half of")
    print("  eps^8 in Q(sqrt2), the field the crystal actually contains (sqrt2 =")
    print("  zeta_8 + zeta_8^-1 is in F_p whenever p = 1 mod 8).  That is a real")
    print("  connection.  What it is NOT is a derivation of the EXPONENT 8, and")
    print("  without the exponent it names no particular depth.")
    led("B", "no common origin: Pell is Q(sqrt2), idoneal is Q(sqrt-408), octagonal "
             "is no field -- the law says SEPARATE, and separated they carry no joint "
             "weight; only the Pell typing survives, and it does not fix the exponent")


def cell_C():
    head("C. THE CRYSTAL-INTERNAL CRITERION -- a depth with no unused structure")
    print("""  Every criterion above is about the NUMERAL v.  There is exactly one
  natural criterion about the CRYSTAL: the field F_p decomposes as

        F_p^x  =  mu_{2^v}  x  mu_c        (c = the odd part)

  and mu_c is structure the crystal's operations -- turn and fold -- can never
  reach.  It is waste.  A crystal with NO waste is one with c = 1, i.e.

        p = 2^v + 1,   a FERMAT PRIME.

  That is a genuine, crystal-internal, non-numerological selection principle:
  'the field carries no structure the crystal cannot use'.  So: where are those
  depths, and can one of them be large enough to be a universe?
""")
    def isp(n):
        if n < 2: return False
        for q in (2,3,5,7,11,13,17,19,23,29,31,37):
            if n % q == 0: return n == q
        d, r = n - 1, 0
        while d % 2 == 0: d //= 2; r += 1
        for a in (2,3,5,7,11,13,17,19,23,29,31,37):
            x = pow(a, d, n)
            if x in (1, n - 1): continue
            for _ in range(r - 1):
                x = x * x % n
                if x == n - 1: break
            else: return False
        return True
    print("  ZERO-WASTE DEPTHS v <= 4096 (c(v) = 1):\n")
    zw = [v for v in range(1, 4097) if isp((1 << v) + 1)]
    print(f"    v = {zw}")
    print(f"    primes: {[ (1<<v)+1 for v in zw ]}")
    print(f"    bit lengths: {[((1<<v)+1).bit_length() for v in zw]}\n")
    print("""  AND THAT IS THE WHOLE LIST, for a reason that is a theorem plus a very
  old open problem:
    * THEOREM (C007 A2): c = 1 requires v to be a power of 2, since an odd
      factor b > 1 of v gives 2^(v/b) + 1 | 2^v + 1.  So only v = 1,2,4,8,16,
      32,64,... are even candidates -- density zero.
    * FERMAT: of those, only v = 1,2,4,8,16 are known to give primes, and
      F_5 ... F_32 are all known COMPOSITE.  It is widely conjectured there are
      NO further Fermat primes.
""")
    print("  >>> THE CONSEQUENCE, and it is the round's real result: <<<")
    print()
    print("      THE ZERO-WASTE CRITERION HAS NO LARGE SOLUTIONS.")
    print()
    print("  The largest crystal with no unused structure is p = 65537 at v = 16 --")
    print("  a 17-bit field.  Every candidate universe-scale prime, 408 included,")
    print("  necessarily carries a nontrivial odd part it can never use.  So the one")
    print("  crystal-internal, non-numerological selection principle available")
    print("  CANNOT select a cosmological prime: it selects 65537, or nothing.")
    print()
    print("  This is not a failure to find the answer.  It is a proof that this")
    print("  particular route has no answer to find, and it removes the last")
    print("  internal candidate that was not numerology.")
    led("C", "the zero-waste criterion (c=1, no unused subgroup) selects only "
             "Fermat primes, v in {1,2,4,8,16}, largest 65537 at 17 bits -- it has "
             "NO large solutions, so it cannot select a cosmological prime")
    return zw


def cell_D():
    head("D. WHAT SURVIVES -- the live routes, ranked")
    print("""  ELIMINATED THIS ROUND:
    * 408's numeral properties (cell A: unremarkable against a pre-fixed family
      list; cell B: no common origin, so the corpus's own law rejects them).
    * the zero-waste / minimal-odd-part criterion (cell C: no large solutions).

  ELIMINATED EARLIER:
    * every observational route to v (C006: the fractional part of log2 of any
      scale ratio is INVARIANT under the choice of prime, and the one non-integral
      channel is refuted at 72-166 sigma).
    * minimality as a derivation (C007: parity, lower bound and exclusions are
      theorems; the VALUE is a stipulation, now with one grounding rather than
      three after the KoalaBear kill-test).

  STILL LIVE, in order of what I would actually attack:

   1. A SECOND DERIVED (A, k) PAIR.  Exactly one observable currently has both
      its O(1) dressing and its fold-offset derived: S_dS, with A = 3 pi from
      Gibbons-Hawking and k = 1 from C005's deficit theorem (proved) closed by
      C006's adjoint + idempotency.  That single chain gives v = 407.98 +- 0.02.
      ONE determination is not a measurement.  A second, independent, derived
      chain that agreed would be the first real evidence in the whole programme.
      Best candidate: eta_B, because baryogenesis is independent of expansion
      history (unlike t_0/t_P, which LambdaCDM ties to the Hubble radius) and
      because the corpus has a mechanism -- the fold discards a definite parity.
      What is needed: a derived factor and a derived fold-count for eta_B.

   2. THE mu_3 QUESTION (C007 cell C).  Would force 3 | c and agrees with the
      banked multiplier at v = 408.  Does NOT touch v -- it closes the multiplier,
      not the depth -- but it is the only remaining item answerable from the
      corpus alone, with no observation and no numerology.

   3. A UNIQUENESS THEOREM ON THE COVERING (C007 cell A3).  If at each depth at
      most one multiplier below a structural bound survives the covering
      congruences, minimality becomes a tie-break that never has to be used.
      Also closes the multiplier, not the depth.

  THE HONEST SHAPE OF THE SEARCH.  Two of the three live routes close c and none
  of them closes v.  Route 1 is the only one that can touch the depth at all, and
  it does not DERIVE v -- it CROSS-CHECKS the one derivation we have.  So the
  realistic best case is: v = 408 confirmed by two independent derived chains,
  which is evidence, not a derivation.  There is at present no route in view that
  derives v from first principles, and C006 proved the observations cannot
  supply it.
""")
    led("D", "eliminated: 408's numerology (no common origin), zero-waste (no large "
             "solutions); live: (1) a second derived (A,k) pair -- eta_B the best "
             "candidate -- which cross-checks rather than derives v; (2) mu_3 and "
             "(3) covering-uniqueness, both of which close c, not v")


def main():
    print(__doc__)
    fam = families()
    hits = cell_A(fam)
    cell_B(hits)
    cell_C()
    cell_D()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
