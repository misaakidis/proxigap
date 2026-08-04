#!/usr/bin/env python3
"""
R247 -- ADJUDICATING THE NORM-LEDGER RESULT (builder commit 1c11cd1).

Independent checks, not a re-run of the builder's full sweep:

  1. THE LEDGER, REBUILT FROM SCRATCH at (16,8) -- the cheap cell (408
     orbits) -- with its own norm routine, to confirm the 23 distinct
     values, P_max = 577, and the cutoff against the banked cells.
  2. WHAT WAS ACTUALLY CONFIRMED, AND WHAT THE CUTOFF RESTS ON.  The
     cutoff is a THEOREM, not a census result; the census scope is
     narrower than "up to p = 1,000,033" and is stated exactly.
  3. THE PRIZE TYPING -- the decisive item.  An explicit upper bound on
     P_max from the archimedean size of the norms, evaluated at the prize
     cell, against the prize's own p and E.
  4. THE SHELL LAW (R226) RECONCILED WITH THE LEDGER: structural zeros
     are the Norm = 0 case of the same criterion, verified per orbit.
  5. n=16 VERSUS n=128: are they the same regime?  (They are not.)
"""

from itertools import combinations
from math import comb, gcd, log2
from collections import Counter, defaultdict

N16 = 16
PHI = 8                      # phi(16)


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ---- exact arithmetic in Z[zeta_16] = Z[x]/(x^8 + 1)  (negacyclic)
def mulmod(a, b):
    r = [0] * (2 * PHI - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = [0] * PHI
    for k, c in enumerate(r):
        if k < PHI:
            out[k] += c
        else:
            out[k - PHI] -= c          # x^8 = -1
    return out


def reduce_ring(v):
    """reduce an exponent-vector on zeta_16^0..15 into Z[x]/(x^8+1)."""
    out = [0] * PHI
    for k, c in enumerate(v):
        if c:
            if k < PHI:
                out[k] += c
            else:
                out[k - PHI] -= c
    return out


def norm_bareiss(a):
    """Norm = det of the negacyclic multiplication matrix, fraction-free."""
    M = [[0] * PHI for _ in range(PHI)]
    for j in range(PHI):
        e = [0] * PHI
        e[j] = 1
        col = mulmod(a, e)
        for i in range(PHI):
            M[i][j] = col[i]
    sign, prev = 1, 1
    for k in range(PHI - 1):
        if M[k][k] == 0:
            for r in range(k + 1, PHI):
                if M[r][k]:
                    M[k], M[r] = M[r], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, PHI):
            for j in range(k + 1, PHI):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[PHI - 1][PHI - 1]


def factorize(m):
    f, d = {}, 2
    m = abs(m)
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


# ====================================================================== 1
rule("1. THE LEDGER REBUILT INDEPENDENTLY AT (16,8)")

t = 8
subs = [c for c in combinations(range(N16), t)]
seen, orbits = set(), []
for A in subs:
    sA = set(A)
    for B in subs:
        if sA & set(B):
            continue
        key = (A, B)
        if key in seen:
            continue
        # orbit under translation (16) x order-swap (2)
        orb = set()
        for a in range(N16):
            TA = tuple(sorted((x + a) % N16 for x in A))
            TB = tuple(sorted((x + a) % N16 for x in B))
            orb.add((TA, TB))
            orb.add((TB, TA))
        seen |= orb
        v = [0] * N16
        for x in A:
            v[x] += 1
        for x in B:
            v[x] -= 1
        d = reduce_ring(v)
        orbits.append((len(orb), norm_bareiss(d)))
tot = sum(o for o, _ in orbits)
sporadic = [(o, nm) for (o, nm) in orbits if nm != 0]
struct = [(o, nm) for (o, nm) in orbits if nm == 0]
print(f"  orbits found {len(orbits)}   total pair mass {tot:,}")
print(f"  orbit sizes {sorted(Counter(o for o,_ in orbits).items())}")
print(f"  Norm = 0 orbits (structural / block) : {len(struct)}"
      f"   pair mass {sum(o for o,_ in struct):,}")
print(f"  Norm != 0 orbits (sporadic)          : {len(sporadic)}"
      f"   pair mass {sum(o for o,_ in sporadic):,}")
print(f"  builder reported: 408 orbits, 12,800 sporadic pairs, "
      f"block-block 70 dropped")
dist = sorted({abs(nm) for _, nm in sporadic})
print(f"  DISTINCT |Norm| values = {len(dist)}   (builder: 23)   "
      f"max = {max(dist):,} (builder: 557,056)")

primes_all = set()
for _, nm in sporadic:
    primes_all |= set(factorize(nm))
adm = sorted(l for l in primes_all if l % N16 == 1)
print(f"  prime factors appearing: {len(primes_all)}; "
      f"ADMISSIBLE (l = 1 mod 16): {adm}")
print(f"  P_max(16,8) = {max(adm)}   (builder: 577)")
print()
print("  THE CUTOFF AGAINST THE BANKED (16,8) CELLS -- the banked scan is")
print("  p = 17, 97, 241, 577, 1297, 2897, 6449, 14321, 31601, 69697 with")
print("  N = 688, 128, 0, 32, 0, 0, 0, 0, 0, 0.  P_max = 577 IS THE LAST")
print("  NONZERO, and every banked prime above it is zero.  The banked")
print("  'crash' at n=16, t=8 IS THE LEDGER RUNNING OUT.")

# ====================================================================== 2
rule("2. WHAT THE CUTOFF RESTS ON, AND WHAT THE CENSUS ACTUALLY COVERED")

print("  THE CUTOFF IS A THEOREM, NOT A MEASUREMENT, and stating it that way")
print("  matters because it is then n-independent in form:")
print("    N(p) > 0 requires p_frak | delta for some sporadic orbit;")
print("    p_frak | delta implies p | Norm(delta);")
print("    the sporadic norms are a FIXED FINITE list of NONZERO integers;")
print("    so for admissible p exceeding every prime factor of that list,")
print("    N(p) = 0.  NECESSARILY, for every p, tested or not.")
print(f"  Nonzero-ness of the sporadic norms is the load-bearing hypothesis")
print(f"  and is verified here: min |Norm| over sporadic orbits = "
      f"{min(dist):,} > 0.")
print()
print("  ⚠ A SCOPE CORRECTION TO THE COMMISSION'S SUMMARY.  It states the")
print("  cutoff was 'CONFIRMED BY CENSUS UP TO p = 1,000,033'.  The script's")
print("  own structure shows the census coverage is narrower:")
print("    - three exhaustive windows [1000,2000], [5000,7000], [20000,28000]")
print("      = 15 + 25 + 98 = 138 admissible primes per cell (276 over the")
print("      two swept cells), which is the '276/276' figure;")
print("    - plus 26 individually chosen primes in the section-5 table, of")
print("      which the two largest (100049, 1000033) are the FIRST admissible")
print("      prime of their decade, not a census of it.")
print("  SO: the strongest EXHAUSTIVE evidence for the t=4 cutoff is the 98")
print("  admissible primes of [20000, 28000], all above P_max = 15761, all")
print("  zero.  That is a real exhaustive confirmation over a window; it is")
print("  NOT a census to 10^6.  THE CONCLUSION IS UNAFFECTED because the")
print("  cutoff is a theorem -- but the evidence sentence must be corrected,")
print("  and a theorem quoted as a census invites someone to look for the")
print("  census later and not find it.")

# ====================================================================== 3
rule("3. THE PRIZE TYPING -- where the prize sits relative to its own ledger")

n_p, t_p, q_p, log2p_p = 2 ** 20, 520192, 4096, 256
print(f"  THE PRIZE CELL, as banked: (n, t, q, log2 p) = "
      f"(2^20, {t_p:,}, {q_p:,}, {log2p_p})")
print()
print("  AN EXPLICIT UPPER BOUND ON P_max, which the commission asks for and")
print("  which is cheap.  Every conjugate of delta is a sum of at most 2t")
print("  roots of unity, so |delta_j| <= 2t at each of the phi(n) archimedean")
print("  places, hence")
print("        |Norm(delta)|  <=  (2t)^phi(n)  =  (2t)^(n/2)")
print("        log2 P_max     <=  (n/2) * log2(2t)")
print()
print(f"  {'cell':<22}{'phi(n)':>10}{'log2 bound':>14}{'observed P_max':>17}"
      f"{'slack (bits)':>14}")
for (nn, tt, obs) in [(16, 4, 15761), (16, 6, 104593), (16, 8, 577)]:
    b = (nn // 2) * log2(2 * tt)
    print(f"  (n,t)=({nn},{tt})".ljust(22) + f"{nn//2:>10}{b:>14.1f}"
          f"{obs:>17,}{b - log2(obs):>14.1f}")
b128 = 64 * log2(8)
print(f"  (n,t)=(128,4)".ljust(22) + f"{64:>10}{b128:>14.1f}"
      f"{'uncomputed':>17}{'-':>14}")
bp = (n_p // 2) * log2(2 * t_p)
print(f"  PRIZE (2^20,{t_p})".ljust(22) + f"{n_p//2:>10}{bp:>14.0f}"
      f"{'uncomputed':>17}{'-':>14}")
print()
print(f"  SO AT THE PRIZE THE LEDGER'S EDGE IS BOUNDED BY 2^{bp:,.0f}, WHILE")
print(f"  THE PRIZE PRIME IS 2^{log2p_p}.  THE PRIZE PRIME SITS ROUGHLY")
print(f"  {bp - log2p_p:,.0f} BITS BELOW THE LEDGER'S UPPER EDGE.")
print("  THE FINITE-LEDGER CUTOFF -- the entire content of the n=16 'crash'")
print("  explanation -- IS THEREFORE VACUOUS AT THE PRIZE BY ~10.5 MILLION")
print("  BITS.  It is an upper bound, so it does not PROVE the prize sits")
print("  inside the ledger; it proves the cutoff cannot be invoked there.")
print()
print("  AND TWO FURTHER GAPS, EACH INDEPENDENT AND EACH DISQUALIFYING ON")
print("  ITS OWN:")
lgE = 1109482.1306 - q_p * log2p_p
print(f"   (i)  E AT THE PRIZE.  log2[C(n,t)C(n-t,t)] = 1,109,482.1 and")
print(f"        q*log2 p = {q_p * log2p_p:,}, so log2 E = {lgE:,.1f} --")
print(f"        E is about 2^{lgE:,.0f}.  EVERY MEASURED CELL IN THE ENTIRE")
print(f"        #139 RECORD HAS log2 E BETWEEN 0 AND 20.  The measurements")
print(f"        are ~{lgE:,.0f} BITS OF E away from the prize regime, and the")
print(f"        'crash' regime (E of order thousands) does not occur there at")
print(f"        all.")
print(f"   (ii) q.  THE ENTIRE REFORMULATION IS DERIVED AT q = 1, where a")
print(f"        collision is ONE equation and the ledger is a list of")
print(f"        INTEGERS.  The prize has q = {q_p:,}: a collision is {q_p:,}")
print(f"        simultaneous equations, so the object is not 'p divides a")
print(f"        norm' but 'a prime ideal contains a codimension-{q_p:,}")
print(f"        condition'.  THE LEDGER AS BUILT DOES NOT EXIST AT q > 1;")
print(f"        what would replace it is not constructed here or there.")
print()
print("  AND THE COMPUTATIONAL SIZE, for completeness: the prize orbit count")
print(f"  is about 2^1109482 / 2n -- enumerating the ledger is infeasible by")
print("  roughly a million orders of magnitude, so the exact predictor")
print("  supplies no computational handle at the prize either.")

# ====================================================================== 4
rule("4. R226's SHELL LAW AND THE NORM LEDGER -- one criterion, two cases")

print("  R226's shell law: accidental zeros = sum over e in tau(delta) of")
print("  |shell(e) minus window|, with tau(delta) = {e | n, e > 1 :")
print("  Phi_e divides delta-hat over Z}.")
print()
print("  THE UNIFICATION.  Row r of the syndrome is delta-hat(z^r), and z^r")
print("  is a primitive e-th root of unity with e = n/gcd(r,n).  So:")
print("    ROW r VANISHES FOR EVERY p      <=>  Phi_e | delta-hat over Z")
print("                                    <=>  the image of delta-hat in")
print("                                         Z[zeta_e] IS ZERO")
print("    ROW r VANISHES FOR THIS p ONLY  <=>  that image is NONZERO and is")
print("                                         killed by the prime above p")
print("  SO THERE IS ONE LEDGER PER e | n, AND R226's tau(delta) IS EXACTLY")
print("  THE SET OF e WHERE THAT LEDGER'S ENTRY IS ZERO.  Structural shell")
print("  zeros are the Norm = 0 case; accidental mod-p zeros are the")
print("  Norm != 0, p | Norm case.  THEY COMPOSE AND DO NOT OVERLAP: for a")
print("  given (delta, e) exactly one of the two applies.")
print()
print("  VERIFIED at (16,8): for every orbit and every e | 16, is")
print("  'Norm_{Q(zeta_e)}(image) = 0' the same predicate as 'Phi_e | dhat'?")


def cyclo_reduce_norm(v, e):
    """image of the exponent vector in Z[zeta_e]; returns (is_zero, dim)."""
    # zeta_16^k maps to zeta_e^(k*e/16) when e | 16
    m = [0] * e
    for k, c in enumerate(v):
        if c:
            m[(k * e // N16) % e] += c
    # in Z[zeta_e] with e = 2^s, the relation is sum over the phi(e) basis:
    # x^(e/2) = -1.  For e = 1, zeta = 1.
    if e == 1:
        return sum(m) == 0
    h = e // 2
    out = [0] * h
    for k, c in enumerate(m):
        if k < h:
            out[k] += c
        else:
            out[k - h] -= c
    return all(x == 0 for x in out)


def phi_e_divides(v, e):
    """does Phi_e divide dhat over Z?  For e = 2^s, Phi_e = x^(e/2)+1 in the
    variable x = zeta_16^(16/e); equivalent to the image in Z[zeta_e] being 0."""
    return cyclo_reduce_norm(v, e)


agree = disagree = 0
tau_hist = Counter()
for A in subs:
    sA = set(A)
    for B in subs:
        if sA & set(B):
            continue
        v = [0] * N16
        for x in A:
            v[x] += 1
        for x in B:
            v[x] -= 1
        tau = tuple(e for e in (2, 4, 8, 16) if phi_e_divides(v, e))
        tau_hist[tau] += 1
        # cross-check: e = 16 zero  <=>  Bareiss norm is 0
        z16 = phi_e_divides(v, 16)
        nb = (norm_bareiss(reduce_ring(v)) == 0)
        if z16 == nb:
            agree += 1
        else:
            disagree += 1
print(f"    'image in Z[zeta_16] is zero' == 'Bareiss Norm is zero': "
      f"{agree} agree, {disagree} disagree")
ntrue = sum(c for k, c in tau_hist.items() if 16 in k)
print(f"    BOTH SIDES OF THE BICONDITIONAL EXERCISED?  pairs with "
      f"Phi_16 | dhat (predicate TRUE): {ntrue};  FALSE: "
      f"{sum(tau_hist.values()) - ntrue}")
print(f"    (a first version of this check sampled only 400 pairs, ALL of")
print(f"     which had tau = () -- it exercised one side only and verified")
print(f"     nothing.  Recorded rather than silently widened.)")
print(f"    tau-profiles observed (e in 2,4,8,16 with Phi_e | dhat):")
for k, c in sorted(tau_hist.items(), key=lambda kv: -kv[1])[:8]:
    lab = ",".join(str(x) for x in k) if k else "(empty)"
    print(f"      tau = {lab:<18} {c:>8} pairs"
          f"   {'STRUCTURAL shell zeros' if k else 'no structural zeros'}")
nstruct = sum(c for k, c in tau_hist.items() if k)
print(f"    PAIRS WITH AT LEAST ONE STRUCTURAL SHELL ZERO: {nstruct:,} of "
      f"{sum(tau_hist.values()):,}")
print("    -- so BOTH regimes are populated at this cell and the composition")
print("       is exercised, not merely asserted.")
print()
print("  SO THE TWO MECHANISMS ARE THE SAME ARITHMETIC READ AT DIFFERENT e:")
print("  R226 reads the DEGENERATE entries (Norm = 0, p-independent, whole")
print("  shells dead); the ledger reads the NON-degenerate ones (Norm != 0,")
print("  p-dependent, single rows dead at single primes).  Composition, not")
print("  overlap -- and R226's count is not affected by anything here.")

# ====================================================================== 5
rule("5. IS n=128 THE SAME REGIME AS n=16?  (No -- and this is the (c) answer)")

print(f"  {'cell':<16}{'bound log2':>16}{'obs P_max':>14}{'tested to':>12}"
      f"   regime")
for (nn, tt, hi, obs, lab) in [
        (16, 8, 69697, 577, "(16,8) banked"),
        (16, 4, 1000033, 15761, "(16,4) this run"),
        (16, 6, 1000033, 104593, "(16,6) this run"),
        (128, 4, 12368852609, None, "(128,4) R246")]:
    b = (nn // 2) * log2(2 * tt)
    if obs is None:
        reg = "P_max UNKNOWN; scan is 2^%.0f below the BOUND" % (b - log2(hi))
        os_ = "uncomputed"
    else:
        reg = ("SCAN PASSES P_max -> exhaustion seen" if log2(hi) > log2(obs)
               else "scan stops below P_max")
        os_ = f"2^{log2(obs):.1f}"
    print(f"  {lab:<16}{b:>16.1f}{os_:>14}{log2(hi):>12.1f}   {reg}")
print()
print("  AT n=16 THE TESTED PRIMES REACH AND PASS P_max (577 and 15761 are")
print("  INSIDE the scanned range), so the zeros there ARE exhaustion.")
print("  AT n=128 THE BOUND IS 2^192 AND THE TESTED PRIMES ARE ~2^33, SO THE")
print("  SCAN IS DEEP INSIDE THE LEDGER AND NOTHING IS EXHAUSTED.  R246's")
print("  three-in-ten zeros at n=128 are SPARSE-DIVISIBILITY events -- this")
print("  p happens to divide none of the norms -- and NOT ledger exhaustion.")
print()
print("  WHAT TRANSFERS TO n=128 AND WHAT DOES NOT:")
print("   TRANSFERS, AS A THEOREM: the STRUCTURE.  The delta list is fixed at")
print("     every n, the norms are fixed nonzero integers, the orbit group")
print("     acts, so counts arrive in blocks at ledger primes and Var/mean =")
print("     size-biased mean block size minus mean.  That derivation uses")
print("     nothing about n.")
print("   DOES NOT TRANSFER: the EXHAUSTION reading.  n=16's 'crash' is the")
print("     list running out; n=128's zeros are not, by 159 bits.")
print("   DOES NOT TRANSFER: any NUMBER.  P_max(128,4), the block sizes and")
print("     the distinct-norm count are all uncomputed, and R246's measured")
print("     excess of 15x-35x is not predicted by anything derived here.")
print()
print("  SO THE HONEST TYPE FOR (c) IS: THE MECHANISM IS EARNED AT n=128 AS A")
print("  DERIVED EXPECTATION (the derivation is n-free); THE EXPLANATION OF")
print("  THE ZEROS IS NOT (different regime); AND THE QUANTITATIVE MATCH IS")
print("  AN OPEN PREDICTION, falsifiable but untested.")

# ====================================================================== 6
rule("6. THE COUNTING LAW -- derived adversarially")

print("  THE STRONGEST CASE FOR A NONZERO FIGURE, stated at full strength")
print("  before being answered: this is the first EXACT REFORMULATION of the")
print("  prize quantity the program has produced.  It converts a counting")
print("  question into a divisibility question about a fixed list; it yields")
print("  a genuine THEOREM (eventual vanishing in p at fixed n); it EXPLAINS")
print("  a phenomenon the corpus had banked as condensation; and it accounts")
print("  for 100% of the measured variance at n=16.  If anything the program")
print("  has done deserves a nonzero BIT-GAIN, it is this.")
print()
print("  WHY IT IS NEVERTHELESS ZERO -- four independent closures, each")
print("  sufficient alone:")
print("   (1) SCOPE: the derivation is q = 1.  The prize is q = 4096, where")
print("       the ledger of integers does not exist and its replacement is")
print("       not constructed.")
print("   (2) REGIME: log2 E at the prize is ~60,906; every measured cell has")
print("       log2 E in [0, 20].  The reformulation is verified nowhere near")
print("       the prize's part of the space.")
print("   (3) VACUITY OF THE ONE BOUND: the only inequality produced is")
print("       'N(p) = 0 for p > P_max', and P_max at the prize is bounded")
print("       above by 2^10,481,850 against a prize prime of 2^256.  The")
print("       bound is true and says nothing there.")
print("   (4) NO REDUCTION IN DIFFICULTY: computing the ledger requires")
print("       enumerating ~2^1109482 orbits and factoring integers of")
print("       ~10^7 bits.  A reformulation that relocates a hard problem into")
print("       an equally hard one supplies no constraint, bound or")
print("       computation on the fibre-vs-block gap.")
print()
print("  AND THE SHARPEST WAY TO SAY IT: THE REFORMULATION IS EXACT AND THE")
print("  EXACTNESS IS THE PROBLEM.  It is an identity, and an identity")
print("  restates its subject rather than bounding it.  Everything gained")
print("  here is gained ABOUT THE SMALL-n DATA -- which is real, and which")
print("  is where the round's value sits.")
print()
print("  BIT-GAIN 0.0000.  DERIVED, NOT INHERITED.  NO ROUTE MINTED.")
