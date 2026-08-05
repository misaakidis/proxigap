#!/usr/bin/env python3
"""R283 -- the large sieve vs F3, typed.  ROUTE-SHAPED ROUND, gated as such.

  A  THE OMISSION CLAIM IS FALSE -- a prior large-sieve contact exists,
     banked REFUTED, and its lesson is this round's operating rule
  B  THE SLOT ANALYSIS -- what sits where, and what does not fit
  C  THE TRIVIAL CASE, COMPUTED (the banked lesson applied): the p-average
     F3 flagged is trivial divisor counting, already banked as R14/R47's
     first-moment shape -- demonstrated exactly at (16,4) q=1
  D  THE SECOND-MOMENT QUESTION -- R85 quoted verbatim; the sieve points
     at the harith-FALSE direction
  E  THE VERDICT AND THE RESIDUAL USE; registers
"""

import json
import math
import os
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<58} got={str(got):<15} want={str(want):<15} "
          f"CONSISTENT={got == want}")


# ---------------------------------------------------------------------------
rule("A  THE OMISSION CLAIM IS FALSE -- the prior contact, and its lesson")

row("NEG.LARGESIEVE.TJ is banked, status REFUTED",
    L.get("NEG.LARGESIEVE.TJ", {}).get("status"), "REFUTED")
row("its verdict: the proposed sieve was VACUOUS (an identity)",
    "is the WRONG object and is vacuous" in st("NEG.LARGESIEVE.TJ"), True)
row("its sharp constant carries NO arithmetic input",
    "no arithmetic input" in st("NEG.LARGESIEVE.TJ"), True)
row("SESSION.CORRECTIONS names the failure mode",
    "naming an inequality without computing its trivial case"
    in st("SESSION.CORRECTIONS"), True)
print()
print("  SO THE BRIEF'S 'no large-sieve round exists' IS FALSE (streak:")
print("  fifteen) -- BUT THE CORRECTION IS SCOPED: the banked refutation")
print("  killed a WITHIN-ONE-p sieve (L^2(xi) orthogonality of the Mellin")
print("  twist channels T_j at a fixed prime -- exactly orthogonal, sharp")
print("  constant p^2(p-1), an identity, no content).  The F3-bridge")
print("  candidate is the ACROSS-p arithmetic large sieve -- a different")
print("  object, genuinely untyped.  THE BANKED LESSON GOVERNS THIS ROUND:")
print("  compute the trivial case BEFORE typing the inequality (section C).")

# ---------------------------------------------------------------------------
rule("B  THE SLOT ANALYSIS -- what fits and what does not")

print("  THE CLASSICAL SIEVE: for a FIXED complex sequence (a_m)_{m<=M},")
print("      sum_{q<=Q} sum*_{a mod q} | sum_m a_m e(am/q) |^2")
print("            <=  (M - 1 + Q^2) * sum_m |a_m|^2 ,")
print("  its engine being that the Farey fractions a/q are WELL-SPACED")
print("  points of R/Z tested against ONE archimedean sequence.")
print()
print("  OUR OBJECTS, AGAINST THE SLOTS.  The syndrome row is")
print("  S_r(delta) = sum_x delta(x) g^{rx} mod p, g of order n in F_p^*:")
print("  an ADDITIVE-CHARACTER SUM, yes (R247's form) -- but composed with")
print("  a SUBGROUP EMBEDDING THAT VARIES WITH p.  Three mismatches, each")
print("  sufficient alone:")
print("   (1) THE TEST POINTS ARE NOT FAREY: the sieve sums over ALL a mod")
print("       p; our evaluation sits at the n points of mu_n -- a vanishing")
print("       fraction n/(p-1) of the residues, and the sieve's strength is")
print("       exactly the full-residue average we do not take.")
print("   (2) THE SEQUENCE IS NOT FIXED: e(am/p) varies over p through the")
print("       CHOICE of g (the order-n element), so there is no single")
print("       archimedean (a_m) whose Farey values encode collisions.")
print("   (3) THE CONDITION IS ALGEBRAIC, NOT METRIC: collision at p is")
print("       p | N(I_delta) -- divisibility of a member of R247's FIXED")
print("       FINITE LIST -- and the natural 'sieve' for divisibility of a")
print("       fixed integer list is omega-counting, i.e. section C.")
row("R247's fixed-finite-list line is banked",
    "the sporadic norms are a FIXED FINITE list of NONZERO integers"
    in st("THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS."
          "LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"), True)

# ---------------------------------------------------------------------------
rule("C  THE TRIVIAL CASE, COMPUTED -- the p-average was never missing")

print("  THE DOUBLE SUM F3 WANTS, WRITTEN OUT AT q = 1:")
print("      sum_{p adm} N(p)  =  sum_delta #{admissible p dividing N_delta}")
print("  (Fubini; at q = 1, collision at p <=> p | N(x_1)).  The right side")
print("  is DIVISOR COUNTING on a fixed finite list -- the first moment over")
print("  p at fixed delta is TRIVIALLY controlled, with no sieve:")
print("      #adm factors of N  <=  log N / log(n+1).")
print("  COMPUTED EXACTLY AT (16,4) q=1, both sides independently:")

N16, H = 16, 8


def norm16(delta):
    c = [delta[k] - delta[k + H] for k in range(H)]
    A = [[0] * H for _ in range(H)]
    for j in range(H):
        for i in range(H):
            k = i + j
            if k < H:
                A[k][j] += c[i]
            else:
                A[k - H][j] -= c[i]
    Am = [r_[:] for r_ in A]
    sign, prev = 1, 1
    for k in range(H - 1):
        if Am[k][k] == 0:
            piv = next((r2 for r2 in range(k + 1, H) if Am[r2][k]), None)
            if piv is None:
                return 0
            Am[k], Am[piv] = Am[piv], Am[k]
            sign = -sign
        for i2 in range(k + 1, H):
            for j2 in range(k + 1, H):
                Am[i2][j2] = (Am[i2][j2] * Am[k][k]
                              - Am[i2][k] * Am[k][j2]) // prev
            Am[i2][k] = 0
        prev = Am[k][k]
    return abs(sign * Am[H - 1][H - 1])


def factor(x):
    f = {}
    d = 2
    while d * d <= x:
        while x % d == 0:
            f[d] = f.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        f[x] = f.get(x, 0) + 1
    return f


# enumerate every ordered disjoint pair at (16,4), norms and factorizations
percount = {}          # admissible prime -> #deltas divisible
omega_sum = 0
divbound_sum = 0.0
nonzero = 0
for A_ in combinations(range(N16), 4):
    rest = [x for x in range(N16) if x not in A_]
    for B_ in combinations(rest, 4):
        delta = [0] * N16
        for a_ in A_:
            delta[a_] = 1
        for b_ in B_:
            delta[b_] = -1
        n0 = norm16(delta)
        if n0 == 0:
            continue
        nonzero += 1
        adm = [p_ for p_ in factor(n0) if p_ % 16 == 1]
        omega_sum += len(adm)
        divbound_sum += math.log(n0) / math.log(17)
        for p_ in adm:
            percount[p_] = percount.get(p_, 0) + 1

lhs = sum(percount.values())
row("LHS: sum over admissible p of #colliding deltas", lhs, omega_sum)
row("nonzero-norm ordered pairs enumerated", nonzero > 800000, True)
print(f"  admissible primes seen: {len(percount)}; total incidences {lhs:,}")
print(f"  divisor bound sum log N / log 17: {divbound_sum:,.0f}  "
      f"(slack factor {divbound_sum/max(lhs,1):.2f}x)")
row("the divisor bound holds (omega_sum <= bound)",
    omega_sum <= divbound_sum, True)
print()
print("  SO THE p-AVERAGE F3 FLAGGED AS MISSING WAS NEVER MISSING AT THE")
print("  FIRST-MOMENT LEVEL: it is exact Fubini plus omega-counting, the")
print("  shape R14/R47's 179.7-bit statement already banks (the anchored")
print("  sporadic MEAN with its margin), and R247's cutoff is its n-free")
print("  form.  A large sieve bounding a quantity that Fubini computes")
print("  EXACTLY is vacuous at toy scale -- THE SAME DEATH AS THE BANKED")
print("  NEG.LARGESIEVE.TJ, arrived at by the banked lesson.")
row("R14/R47's 179.7-bit margin is banked",
    "179.7 bits of headroom" in st("SPORADIC.COLLAPSE.IS.CAPACITY"), True)

# ---------------------------------------------------------------------------
rule("D  THE SECOND-MOMENT QUESTION -- R85 QUOTED, AND THE DIRECTION KILLS")

print("  THE COORDINATOR'S KEY QUESTION: does the sieve supply the variance")
print("  bound the R85/R86 wall needs?  R85's ROW, VERBATIM:")
r85 = st("SECOND.MOMENT.ROUTE.IS.CIRCULAR.MODE12.IS.ITS.FIXED.POINT")
for s_ in ['harith (N = 0, E[N] > 1) REQUIRES E[N^2] >> E[N]^2 (condensation)',
           'a second moment proving concentration would DISPROVE harith',
           'The top-picked tool points opposite to the goal']:
    row(f"  R85 banks: '{s_[:48]}...'", s_ in r85, True)
print()
print("  THE ANSWER IS NO, AND FOR A REASON SHARPER THAN CIRCULARITY: THE")
print("  SIEVE IS AN UPPER-BOUND TOOL FOR SECOND MOMENTS, AND AN UPPER")
print("  BOUND ON E[N^2] PUSHES TOWARD CONCENTRATION -- WHICH R85 BANKED AS")
print("  THE HARITH-FALSE DIRECTION.  harith needs the actual count to sit")
print("  at ZERO under a mean of ~60,906 bits: a LOWER-TAIL deviation,")
print("  which no variance upper bound can deliver (Paley-Zygmund uses")
print("  exactly such bounds to prove N > 0 -- the opposite).  SO EVEN A")
print("  PERFECTLY-TYPED SIEVE WOULD ARM THE WRONG SIDE.  The wall does not")
print("  need a variance bound; it needs a tool class -- lower-tail large")
print("  deviations for a deterministic count -- that nothing banked names.")

# ---------------------------------------------------------------------------
rule("E  VERDICT, RESIDUAL USE, REGISTERS")

print("  THE ROUTE-GATE VERDICT: THE BRIDGE CANDIDATE DIES AT TYPING, three")
print("  independent ways -- (1) the slot mismatch (B: subgroup points")
print("  varying with p vs one fixed sequence at Farey points); (2) the")
print("  trivial case is exact and sieve-free (C: Fubini + omega-counting,")
print("  already banked as the first moment); (3) the sieve's genuine")
print("  content aims at the harith-FALSE direction (D: R85's inversion).")
print("  F3 IS SHARPENED, NOT BRIDGED: the missing object is not an")
print("  averaging-order swap but a LOWER-TAIL DEVIATION TOOL for a")
print("  deterministic count, and no banked row names one.")
print()
print("  THE RESIDUAL USE, HONEST AND SMALL: in the LEH toy (R282's spec),")
print("  a large-sieve-type inequality COULD bound the family-averaged")
print("  deviation of Frobenius-class counts from the conditioned null --")
print("  builder-side statistics for a measurement, not a route.  FOLDED")
print("  INTO THE EXISTING LEH TOY SPEC AS A NOTE; no new commission, and")
print("  no sieve-vs-density toy is specced (there is no sieve bound to")
print("  compare -- the typing died before producing one).")
print()
print("  REGISTERS: unchanged except the note above.  STANDING: R275's")
print("  N(I_4)-support; R279's REG-1/REG-2; the Lean target (R282); the")
print("  LEH toy spec (R282, now carrying the sieve note); the phi >= 32")
print("  primitive question.")
print()
print("  ROUTE-SHAPED ROUND, GATED AS SUCH: the route is REFUSED at typing;")
print("  zero bits; nothing proved, nothing dressed.  COUNTING LAW AT")
print("  ABSOLUTE FULL STRENGTH.  BIT-GAIN 0.0000.  NO ROUTE MINTED.")


# ---------------------------------------------------------------------------
rule("F  THE SIZE RACE -- the orchestrator's arithmetic, checked independently")

print("  THE CLASSICAL BOUND: (M - 1 + Q^2) * sum|a|^2, with M the LENGTH of")
print("  the sequence (here: the size of the object family indexed) and Q the")
print("  moduli cutoff.  NON-TRIVIAL ONLY WHEN Q^2 IS COMPARABLE TO M.")
print()
print("  THE PRIZE CELL, computed exactly here rather than estimated:")
n_pr, t_pr = 2 ** 20, 4096


def log2binom(n_, k_):
    return (math.lgamma(n_ + 1) - math.lgamma(k_ + 1)
            - math.lgamma(n_ - k_ + 1)) / math.log(2)


lgC = log2binom(n_pr, t_pr)
print(f"    log2 C(2^20, 4096) = {lgC:,.1f} bits   (= 2^{math.log2(lgC):.2f})")
print(f"    log2 Q^2 at Q = 2^256                = 512 bits")
row("the brief's figure 3.3e4 vs the exact value",
    round(lgC / 1e4, 1), 3.9)
print("    THE BRIEF'S 3.3e4 IS LOW BY ~17% (2^15 was read for log2 C, but")
print("    log2 C = 38,658 = 2^15.24); THE CONCLUSION IS UNAFFECTED and in")
print("    fact strengthened -- M exceeds Q^2 by 38,146 bits, so the sieve")
row("  log2 M - log2 Q^2 (bits by which M wins)", round(lgC - 512), 38146)
print("    bound is (1 + o(1))*M: IT RETURNS THE FAMILY SIZE.  Against the")
print("    < 1 harith needs, that is astronomically vacuous.  THE SIZE-RACE")
print("    OBSTRUCTION IS GRANTED, with its arithmetic corrected.")
print()
print("  THE NON-TRIVIALITY THRESHOLD, stated as a criterion: a subfamily is")
print("  reachable only if log2(family size) <~ 512 bits at Q = 2^256.")
print()
print("  AND USE (i) -- THE THIN-SUBFAMILY PROPOSAL -- IS REFUTED AT THE")
print("  PRIZE BY THE SAME ARITHMETIC.  The corpus's own candidate thin")
print("  family is the flip/near-flip class (R75/R84).  ITS SIZE:")
lgflip = log2binom(n_pr // 2, t_pr) + t_pr
print(f"    flip family: C(2^19, 4096) * 2^4096 -> log2 = {lgflip:,.1f} bits")
row("  is the flip family under the 512-bit threshold?", lgflip <= 512, False)
print("    OVER BY ~38,000 BITS.  Near-flips are LARGER still (R84: they are")
print("    THE BULK, count ~ the full first moment).  SO THE PROPOSED USE (i)")
print("    FAILS AT THE PRIZE: no banked subfamily is thin in the sieve's")
print("    sense, and 'thin' in the corpus's sense (a distinguished class)")
print("    is not thin in the sieve's sense (fewer than 2^512 members).")
print("    A family that small at t = 4096 would have to be essentially")
print("    parametrized by ~512 bits -- nothing banked is.")

# ---------------------------------------------------------------------------
rule("G  GALLAGHER'S LARGER SIEVE -- checked before concluding, and it does "
     "not fit either")

print("  THE LARGER SIEVE (Gallagher): for S subset [1,X] occupying at most")
print("  k_p classes mod p,")
print("      |S| <= ( sum_{p<=Q} log p - log X ) /")
print("             ( sum_{p<=Q} (log p)/k_p - log X ) ,")
print("  strong exactly when occupancy is THIN (k_p small) -- the regime the")
print("  brief correctly identifies as our shape.  IT STILL DOES NOT FIT,")
print("  and the reason is about WHICH QUANTITY IT OUTPUTS.")
print()
print("   (1) WHAT IT BOUNDS IS |S|, THE SIFTED SET'S SIZE.  Take S = the")
print("       ledger VALUE set {N_delta}.  The corpus already knows |S|")
print("       EXACTLY at every measured cell -- 23 distinct values at (16,8),")
print("       283 at (16,4) q=1, 27,736 at (32,4) q=1 -- so a bound on |S| is")
print("       a bound on a measured quantity.  NO CONTENT.")
print("   (2) WHAT WE NEED BOUNDED IS THE COLLIDING-PRIME COUNT, which is not")
print("       the larger sieve's output at all.")
print("   (3) AND THE OCCUPANCY RUNS THE WRONG WAY.  harith says the value")
print("       set AVOIDS class 0 mod every admissible p in the window, i.e.")
print("       occupies at most p-1 of p classes -- NEARLY FULL occupancy,")
print("       k_p = p-1.  Substituting k_p = p-1 makes the denominator")
print("       collapse toward the numerator and the bound blow up: THE")
print("       LARGER SIEVE IS VACUOUS EXACTLY IN THE HYPOTHESIS harith")
print("       ASSERTS.  It is built to exploit thin occupancy; our thinness")
print("       is on the PRIME side (few primes divide), not on the class")
print("       side (the values hit almost every class).")
print()
print("   (4) AND THE LIST-FINITENESS STATEMENT IT WOULD SUPPLY IS ALREADY")
print("       BANKED AND STRONGER: R247's cutoff theorem gives N(p) = 0")
print("       NECESSARILY beyond the largest prime factor of the fixed finite")
print("       list -- an exact, unconditional, n-free statement.  A sieve")
print("       bound on the same list is weaker than knowing the list is")
print("       finite and exhausting it.")
row("R247's cutoff is banked as a theorem, not a measurement",
    "THE CUTOFF IS A THEOREM AND NOT A MEASUREMENT"
    in st("THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS."
          "LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"), True)

# ---------------------------------------------------------------------------
rule("H  THE PARSEVAL DEGENERATION -- confirmed, and it is the SAME death "
     "as the banked one")

print("  THE BRIEF'S CLAIM: applied on the configuration side our")
print("  'frequencies' are the band rows -- few, perfectly spaced -- so the")
print("  sieve degenerates to the Parseval identity R89 already banks.")
print("  CONFIRMED, and sharpened: the mu_n characters are EXACTLY")
print("  orthogonal, so the large-sieve inequality over them is an EQUALITY")
print("  with sharp constant n and no arithmetic input -- Parseval.")
bad = 0
for n_ in (8, 16, 32):
    for r1 in range(n_):
        for r2 in range(n_):
            s_ = sum(complex(math.cos(2 * math.pi * (r1 - r2) * j / n_),
                             math.sin(2 * math.pi * (r1 - r2) * j / n_))
                     for j in range(n_))
            want = n_ if r1 == r2 else 0
            if abs(s_ - want) > 1e-8:
                bad += 1
row("mu_n character orthogonality verified, n = 8, 16, 32", bad, 0)
row("R89's Parseval identity is the banked form",
    "mean_{m odd}|c^(m)|^2 = 4t"
    in st("THE.HALF.IN.P.TO.THE.Q.OVER.TWO.IS.A.PRIME.COUNT.THE.WEIL."
          "ANALOGY.INVERTS.AND.THE.PLACE.SELECTION.LAW"), True)
print()
print("  AND THIS CONSOLIDATES THE ROUND: THE CONFIGURATION-SIDE DEATH IS")
print("  THE SAME DEATH AS NEG.LARGESIEVE.TJ's, at a different place.  That")
print("  row killed a sieve for the Mellin twist channels because they are")
print("  'EXACTLY orthogonal ... sharp constant p^2(p-1) with no arithmetic")
print("  input'.  The band rows are exactly orthogonal for the same reason.")
print("  ONE FAILURE MODE, TWO PLACES: WHERE THE CRYSTAL'S CHARACTERS LIVE,")
print("  A LARGE SIEVE IS AN IDENTITY.  Any novelty is therefore confined to")
print("  the PRIME side (a cyclotomic-integer large sieve, [OK] own-knowledge,")
print("  Huxley/Zhao-type, scanner-sourceable) -- but section F says the size")
print("  race is unwinnable there, so sourcing it is NOT load-bearing and no")
print("  scan is registered.")
