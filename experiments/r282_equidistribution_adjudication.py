#!/usr/bin/env python3
"""R282 -- the orchestrator's equidistribution attempt, adjudicated; plus the
attainment characterization (builder 099f115) consumed.

  A  THE REDUCTION (sect. 1) typed against R247/R275: restatement, framing
  B  THE FORCED-SUPPORT LEMMA: the divisibility half IS a theorem; the
     congruence clause AS STATED IS FALSE and repaired (+-1, the missing
     branch) -- the brief's predicted error, found
  C  THE VERIFICATION: (16,t) q=1 ledgers factored (exhaustive t=2,3,4,8;
     sampled t=5,6,7), plus the banked q=2 rows -- zero exceptions to the
     REPAIRED lemma
  D  F1, PRIZE-SCALE STRENGTH: the brief's 'generic primes excluded by
     size' is REFUTED (3^{2^18} fits the budget); the honest table
  E  LEH TYPED; F2 and F3 adjudicated
  F  THE ATTAINMENT CHARACTERIZATION consumed: reading (ii), Barker typed
  G  REGISTERS
"""

import json
import math
import os
import random
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
att = open(os.path.join(ROOT, "experiments", "attainment_charac_out.txt"),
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


R247 = ("THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS."
        "LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE")
R275r = ("THE.32.4.Q4.LEDGER.IS.DEAD.EXHAUSTED.BY.FULL.PASS.AND.THE.DEATH."
         "PROPAGATES.TO.EVERY.Q.ABOVE.FOUR")

# ---------------------------------------------------------------------------
rule("A  THE REDUCTION -- typed against R247/R275: A RESTATEMENT (framing)")

row("R247's form line: p | Norm(delta), fixed finite list",
    "the sporadic norms are a FIXED FINITE list of NONZERO integers"
    in st(R247), True)
row("R247's q=1 caveat: the ledger DOES NOT EXIST at q > 1",
    "THE LEDGER AS BUILT DOES NOT EXIST AT q > 1" in st(R247), True)
row("R275's register is banked (the (32,4,q=4) instance)",
    L.get(R275r, {}).get("status"), "MEASURED")
print()
print("  VERDICT: the sect.-1 reduction IS R247's equivalence (E) quantified")
print("  over delta -- 'harith <=> the union over delta of the f=1 slice of")
print("  supp(N(I_delta)) avoids the window' restates 'the admissible ledger")
print("  in the window is empty', which is the DEFINITION of the census's")
print("  emptiness.  RESTATEMENT, banked as FRAMING only, and it inherits")
print("  R247's q=1 caveat VERBATIM: at the prize q = 4096 the object is a")
print("  prime ideal containing 4096 simultaneous conditions, and the")
print("  integer ledger the reduction quantifies over does not exist there.")
print("  R275's register is indeed the (32,4,q>=4) instance -- that citation")
print("  is right.")

# ---------------------------------------------------------------------------
rule("B  THE LEMMA -- half theorem, and THE CONGRUENCE CLAUSE IS FALSE AS "
     "STATED")

print("  THE DIVISIBILITY HALF IS A CLEAN THEOREM (general q, any ideal):")
print("  Q(zeta_n)/Q is abelian, an odd p is unramified with every prime")
print("  above it of the SAME residue degree f = ord_n(p), and N(I) =")
print("  prod_P N(P)^{v_P(I)} = prod p^{f * v_P}, so v_p(N(I)) is a multiple")
print("  of f.  This is R279's H4 stated for ideals -- a composition of the")
print("  banked closed-point row (R280: f = ord_n(l)) with norm")
print("  multiplicativity.  ONE LINE, GRANTED.")
print()
print("  THE CONGRUENCE CLAUSE AS WRITTEN -- 'f = 2^k requires p = 1 mod")
print("  2^(v-k)' -- IS FALSE, AND THIS IS THE ERROR THE BRIEF PREDICTED OF")
print("  ITSELF.  COUNTEREXAMPLE, exact:")
n16 = 16


def ordn(p, n):
    d, x = 1, p % n
    while x != 1:
        x = (x * p) % n
        d += 1
    return d


row("  ord_16(31)", ordn(31, 16), 2)
row("  31 mod 8 (the clause demands 1)", 31 % 8, 7)
print("  31 = -1 mod 16 has order 2 = 2^1 WITHOUT being 1 mod 2^{4-1}: the")
print("  clause drops the -1 branch of (Z/2^v)^* = <-1> x <3>.  THE REPAIR,")
print("  derived and then verified exhaustively: for 1 <= k <= v-2,")
print("      ord_n(p) | 2^k   <=>   p = +-1 mod 2^{v-k}")
print("  (k = 0 stays p = 1 mod 2^v exactly; -1 has order 2).")
bad = 0
for v in (4, 5, 6):
    n_ = 2 ** v
    for k in range(1, v - 1):
        want_set = {x for x in range(1, n_, 2)
                    if x % 2 ** (v - k) in (1, 2 ** (v - k) - 1)}
        got_set = {x for x in range(1, n_, 2) if pow(x, 2 ** k, n_) == 1}
        if want_set != got_set:
            bad += 1
row("  repair verified exhaustively, v = 4, 5, 6, all k", bad, 0)
print()
print("  SO THE LEMMA, REPAIRED AND BANKED AS THE COMPOSITION: every odd")
print("  prime factor p of any ledger norm N(I_delta) at n = 2^v satisfies")
print("  v_p a multiple of f = ord_n(p), with f = 2^k forcing p = +-1 mod")
print("  2^{v-k}, and p^f <= the budget ((4t)^{phi/2} at q = 1, x_1 != 0,")
print("  R281's theorem; no banked budget exists at q >= 2 -- R281's own")
print("  escape rows).  'NEAR-ADMISSIBLE' MEANS THE +-1 TOWER, not the +1")
print("  tower.  The 17-floor citation IS right: min odd cost at n = 16 is")
print("  still 17 (7^2 = 49 > 17 on the -1 branch).")

# ---------------------------------------------------------------------------
rule("C  THE VERIFICATION -- every factor of every enumerated ledger value")

N = 16
H = 8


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


from itertools import combinations

rng = random.Random(282282)
violations = []
fdist = {}
checked = 0
budget_viol = 0
for t_ in (2, 3, 4, 5, 6, 7, 8):
    exhaustive = t_ in (2, 3, 4, 8)
    budget = Fraction(4 * t_) ** (H) # (4t)^{phi/2}, phi=8 -> (4t)^4... use log
    logbud = 4 * math.log2(4 * t_)
    seen = set()
    combsA = list(combinations(range(N), t_))
    todo = []
    if exhaustive:
        for A_ in combsA:
            rest = [x for x in range(N) if x not in A_]
            for B_ in combinations(rest, t_):
                todo.append((A_, B_))
    else:
        while len(todo) < 40000:
            A_ = rng.sample(range(N), t_)
            rest = [x for x in range(N) if x not in A_]
            B_ = rng.sample(rest, t_)
            todo.append((tuple(sorted(A_)), tuple(sorted(B_))))
    for A_, B_ in todo:
        delta = [0] * N
        for a_ in A_:
            delta[a_] = 1
        for b_ in B_:
            delta[b_] = -1
        key = tuple(delta)
        if key in seen:
            continue
        seen.add(key)
        n0 = norm16(delta)
        if n0 == 0:
            continue
        checked += 1
        if math.log2(n0) > logbud + 1e-9:
            budget_viol += 1
        for p_, e_ in factor(n0).items():
            if p_ == 2:
                continue
            f_ = ordn(p_, 16)
            k_ = f_.bit_length() - 1
            okmult = (e_ % f_ == 0)
            okcong = (f_ == 1 and p_ % 16 == 1) or \
                     (f_ > 1 and p_ % (16 // f_ * 2) in
                      (1, 16 // f_ * 2 - 1))
            # for f = 2^k: modulus 2^{v-k} = 16/f * ... v=4: 2^{4-k}
            mod_ = 2 ** (4 - k_)
            okcong = (k_ == 0 and p_ % 16 == 1) or \
                     (k_ >= 1 and p_ % mod_ in (1, mod_ - 1))
            fdist[f_] = fdist.get(f_, 0) + 1
            if not (okmult and okcong):
                violations.append((t_, n0, p_, e_, f_))
row("ledger values checked (x_1 != 0)", checked > 45000, True)
row("violations of the REPAIRED lemma (mult + congruence)",
    len(violations), 0)
row("violations of the q=1 budget (4t)^{phi/2}", budget_viol, 0)
print(f"  observed residue-degree distribution of odd factors: {fdist}")
print("  (exhaustive at t = 2, 3, 4, 8; 40k samples each at t = 5, 6, 7,")
print("   seed 282282 -- stated, not silently mixed)")
print()
print("  THE BANKED q=2 ROWS: R279's instrument already verified H4 (the")
print("  divisibility half) on every forward-table row; the odd factors")
print("  there (17, 97, 113, 241, 593, 3^4, 7^2) all lie in the +-1 tower:")
for p_ in (17, 97, 113, 241, 593, 3, 7):
    f_ = ordn(p_, 16)
    k_ = f_.bit_length() - 1
    mod_ = 2 ** (4 - k_) if k_ >= 1 else 16
    ok = (k_ == 0 and p_ % 16 == 1) or (k_ >= 1 and p_ % mod_
                                        in (1, mod_ - 1))
    row(f"  p = {p_} (f = {f_}) in the +-1 tower", ok, True)
row("R247's (16,8) admissible list all = 1 mod 16",
    all(p_ % 16 == 1 for p_ in (17, 97, 113, 193, 353, 577)), True)
print("  ZERO EXCEPTIONS: the repaired lemma survives its exhaustive check.")

# ---------------------------------------------------------------------------
rule("D  F1 -- PRIZE-SCALE STRENGTH, and the brief's exclusion claim REFUTED")

v = 20
phi = 2 ** 19
t_pr = 520192
logbud_pr = (phi / 2) * math.log2(4 * t_pr)
print(f"  q=1 budget at the prize: (phi/2) log2(4t) = 2^18 * "
      f"{math.log2(4*t_pr):.2f} = {logbud_pr:,.0f} bits")
c3 = 2 ** 18 * math.log2(3)
row("3 at full order: log2(3^(2^18)) bits", round(c3), 415488)
row("  is 3^{2^18} INSIDE the q=1 budget?", c3 < logbud_pr, True)
print("  THE BRIEF'S 'fully generic primes are excluded by size alone")
print("  (3^{2^18} at the prize)' IS REFUTED: the fully generic smallest")
print("  prime fits the q=1 budget thirteen times over.  SECOND ERROR.")
print()
print("  THE HONEST CONSTRAINT TABLE (q=1 budget; which orders can a")
print("  p-range carry):  p^f <= budget  <=>  log2 p <= budget / 2^k")
print("     k   f = 2^k     max log2 p     256-bit primes allowed?")
for k in [0, 5, 10, 13, 14, 15, 16, 18]:
    mx = logbud_pr / 2 ** k
    print(f"    {k:>2}   {2**k:>7}   {mx:>12,.0f}     "
          f"{'YES' if mx >= 256 else 'no  (excluded)'}")
kmax = int(math.floor(math.log2(logbud_pr / 256)))
row("largest k admitting 256-bit primes", kmax, 14)
dens = Fraction(2 ** (kmax + 1), 2 ** 19)
print(f"  => a 256-bit prime dividing a q=1 prize norm must have order")
print(f"     <= 2^{kmax}, i.e. p = +-1 mod 2^{v-kmax} = 64 -- a subgroup of")
print(f"     density {dens} = 1/16 of (Z/2^20)^*.  THE LEMMA CONSTRAINS")
print("     WEAKLY BUT NOT VACUOUSLY at the prize -- a density-15/16")
print("     exclusion on 256-bit factors -- WITH R247's CAVEAT ON TOP: this")
print("     is the q=1 budget, and at the prize q = 4096 the integer ledger")
print("     the lemma speaks about DOES NOT EXIST AS BUILT (R247, verbatim).")
print("     F1 verdict: NOT toy-scale-only, but q=1-scale-only -- the")
print("     sharper of the two limits, said plainly.")
print()
print("  LEAN REGISTER (alive): the repaired lemma is order/degree")
print("  arithmetic in an abelian field plus norm multiplicativity --")
print("  register at ~half-day against mathlib's cyclotomic splitting;")
print("  NOT commissioned.")

# ---------------------------------------------------------------------------
rule("E  LEH TYPED; F2 AND F3")

print("  (a) THE TYPE IS HYBRID, AND EACH HALF GETS ITS OWN LABEL.")
print("   E1 (Chebotarev among ledger factors) is a GENUINE structured")
print("     sub-hypothesis: it has a falsifiable toy form, unconditional")
print("     partial technology exists in its field, and it is NOT harith")
print("     re-worded.  E2 (anti-smoothness of the f=1 slice) IS")
print("     HARITH-IN-COSTUME: 'for all but negligibly many delta the f=1")
print("     slice avoids the window' is the as-chance clause relocated to")
print("     Frobenius classes -- family B's shape, one epsilon short of the")
print("     statement itself.  F2 IS CONFIRMED AS THE E2 HALF: the epsilon")
print("     E2 leaves is exactly what #139-style concentration must close,")
print("     and expectation-to-certainty is the R85/R86 second-moment wall,")
print("     banked CIRCULAR.  The lemma stands independently of this.")
print()
print("  (d) F3 IS CONFIRMED AND IT IS THE TECHNICAL KILL, AS PRE-DECLARED.")
print("   WHICH AVERAGE THE MACHINERY CONTROLS: the Ramanujan basis /")
print("   Parseval rows (R14/R47's 179.7-bit concentration, R89's identity)")
print("   are averages OVER DELTA AT FIXED p (or over rows at fixed delta).")
print("   WHICH AVERAGE E1 NEEDS: Chebotarev is a distribution OVER PRIMES")
print("   AT FIXED (or family-summed) delta.  THE TWO AVERAGES DO NOT")
print("   COMMUTE THROUGH ANY BANKED ROW: nothing in the corpus controls")
print("   the p-side at fixed delta except Chebotarev itself, which is")
print("   about ALL primes and says nothing about the LEDGER-WEIGHTED ones.")
print("   THE TOOL NAMED DOES NOT REACH THE AVERAGE NEEDED -- E1 is a")
print("   hypothesis with no banked technology pointing at it.  Typed as")
print("   the mismatch the brief itself ranked likeliest.")
print()
print("  (b) THE TOY FALSIFICATION, SPECCED (builder, NOT commissioned):")
print("   measure the residue-degree/congruence-class distribution of the")
print("   actual odd prime factors of the enumerated ledgers at n = 16, 32")
print("   (per-orbit weighting, both q = 1 and the banked q = 2 rows);")
print("   NULL = Chebotarev density RESTRICTED to the forced-support-")
print("   admissible classes (order 2^k with p^{2^k} <= the cell budget) --")
print("   the R279 conditioning IS the constraint and MUST be in the null;")
print("   pre-register uniform-vs-biased two-sided; section C's f-table")
print("   above is the pilot shape.  Cost: hours.")

# ---------------------------------------------------------------------------
rule("F  THE ATTAINMENT CHARACTERIZATION (099f115) -- consumed")

row("reading (ii) fired: t = 15 fails, t = 7 attains at n = 32",
    "READING (ii) FIRES" in att, True)
row("the absolute set is {1, 2, 3, 7}",
    "{1, 2, 3, 7}" in att, True)
row("no primitive at phi = 16 (exhaustive)",
    "phi = 16: primitives at t = NONE" in att, True)
row("Barker-7 set equality (all 64 = one G-orbit)",
    "ALL of them are symmetry images of Barker-7" in att, True)
row("equality case 1 re-verified empirically before trusting",
    "every attaining pair must turn out to be a flip\npair" in att
    or "every attaining pair must" in att, True)
row("exposure disclosure + post-hoc labels present",
    "DISCLOSURE FIRST" in att and "POST-HOC" in att, True)
print()
print("  GRANTED, WITH THE TYPING THE BRIEF ASKED FOR.  R281's hold-set")
print("  parametrization {t <= 3} u {t = n/2-1} WAS A SMALL-n ACCIDENT --")
print("  the n = 16 coincidence 7 = n/2 - 1 -- and the register it opened")
print("  CLOSES superseded: the attainment set is ABSOLUTE, {1, 2, 3, 7}")
print("  for n >= 16 (measured to n = 32, dilation-forced upward, phi >= 32")
print("  primitives OPEN and left unclaimed -- the builder's own honest")
print("  line).  THE ATLAS'S DATA WAS NEVER WRONG: no atlas cell")
print("  contradicts; the PARAMETRIZATION was.  THE MECHANISM NAME: perfect")
print("  NEGACYCLIC autocorrelation over {0,+-1} -- and its banked prior is")
print("  R73's row (the pairing IS the autocorrelation), so the vocabulary")
print("  has a home and is not minted.  THE BARKER IDENTIFICATION, TWO-ROW")
print("  TYPED: the SET EQUALITY (64 attaining u = the G-orbit of Barker-7-")
print("  with-a-hole) is EXACT/measured; the NAME 'Barker' is [OK]")
print("  own-knowledge vocabulary -- the textbook Barker property is")
print("  APERIODIC autocorrelation <= 1, the property used here is PERFECT")
print("  NEGACYCLIC autocorrelation with a hole, and the identification is")
print("  that the same +-1 word has both -- a coincidence of objects until")
print("  a scanner sources the negacyclic literature (Barker-adjacent CDMA/")
print("  radar sequence theory).  GRADE: the finding is the FOUR-PRIMITIVE")
print("  DILATION CLOSURE; 'Barker' is its most famous member's name, not")
print("  its explanation.")

# ---------------------------------------------------------------------------
rule("G  REGISTERS")

print("   CLOSED     R281's attainment register -- superseded by the")
print("              absolute set {1,2,3,7} (this round, builder 099f115).")
print("   OPENED     the phi >= 32 primitive question (does a fifth")
print("              primitive exist? 3^32 direct is out of range; a")
print("              constrained search is NOT costed here and NOT opened")
print("              as a commission -- recorded as an open question only).")
print("   OPENED     the Lean target for the repaired forced-support lemma")
print("              (half-day, mathlib cyclotomic splitting) -- registered,")
print("              not commissioned.")
print("   SPECCED    the LEH toy falsification (E section) -- builder-ready,")
print("              not commissioned.")
print("   STANDING   R275's N(I_4)-support; R279's REG-1/REG-2.")
print()
print("  COUNTING LAW AT ABSOLUTE FULL STRENGTH: a restated reduction, a")
print("  repaired elementary lemma, a weak prize-scale congruence")
print("  constraint, a hybrid-typed hypothesis and a superseded")
print("  parametrization supply no constraint, bound or computation on")
print("  harith beyond what R247/R281 already bank.  BIT-GAIN 0.0000.")
print("  NO ROUTE MINTED.")
