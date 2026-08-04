#!/usr/bin/env python3
"""
R252 -- THE n-TRANSFER GATE RESOLVED, AND THE NORM-LEDGER ARC CLOSED.

  A. VERIFY THE TWO WITNESSES INDEPENDENTLY.  A witness is a proof, so
     the proof gets checked here in Z[zeta_32] = Z[x]/(x^16+1) with an
     independent lattice-index routine.
  B. THE WITNESS DENSITY CURVE, exact at n=16 (full passes are cheap
     there) against sampled at n=32 -- and the question the coordinator's
     phrase "plausibly-dead-by-density" invites: DOES 0/610k AT q=4
     ACTUALLY FAVOUR DEATH?  Computed, not asserted.
  C. THE PATTERN WITH THREE CELLS, and the prize-side comparison I
     committed in R251 to reporting explicitly.
"""

from itertools import combinations
from math import comb, log2

N32, PHI32 = 32, 16
N16, PHI16 = 16, 8


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def make_ops(n):
    phi = n // 2

    def reduce_ring(vec):
        out = [0] * phi
        for k, c in enumerate(vec):
            if c:
                if k < phi:
                    out[k] += c
                else:
                    out[k - phi] -= c
        return out

    def s_row(A, B, r):
        v = [0] * n
        for x in A:
            v[(r * x) % n] += 1
        for x in B:
            v[(r * x) % n] -= 1
        return reduce_ring(v)

    def shifts(w):
        rows = []
        for i in range(phi):
            rr = [0] * phi
            for k, c in enumerate(w):
                if c:
                    j = k + i
                    if j < phi:
                        rr[j] += c
                    else:
                        rr[j - phi] -= c
            rows.append(rr)
        return rows

    def lattice_index(rows):
        M = [r[:] for r in rows]
        det, nrow, R = 1, 0, len(rows)
        for col in range(phi):
            piv = None
            for i in range(nrow, R):
                if M[i][col]:
                    piv = i
                    break
            if piv is None:
                return 0
            M[nrow], M[piv] = M[piv], M[nrow]
            for i in range(nrow + 1, R):
                while M[i][col]:
                    qq = M[nrow][col] // M[i][col]
                    for c2 in range(phi):
                        M[nrow][c2] -= qq * M[i][c2]
                    M[nrow], M[i] = M[i], M[nrow]
            if M[nrow][col] == 0:
                return 0
            det *= abs(M[nrow][col])
            nrow += 1
        return det

    def norm_ideal(A, B, q):
        rows = []
        for r in range(1, q + 1):
            rows += shifts(s_row(A, B, r))
        return lattice_index(rows)

    return norm_ideal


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


# ============================================================== SECTION A
rule("A. THE TWO REFUTATION WITNESSES, VERIFIED INDEPENDENTLY")

ni32 = make_ops(N32)
print("  A WITNESS IS A PROOF, SO THE PROOF IS CHECKED HERE rather than")
print("  accepted.  Recomputed in Z[zeta_32] = Z[x]/(x^16+1) with an")
print("  independent integer lattice-index routine.")
print()
wits = [
    (2, (0, 1, 2, 16), (3, 7, 8, 20), 386, 193),
    (3, (0, 1, 5, 10), (6, 20, 24, 27), 194, 97),
]
allok = True
for q, A, B, claimN, claimP in wits:
    got = ni32(A, B, q)
    fac = factorize(got)
    adm = sorted(l for l in fac if l % N32 == 1)
    disjoint = not (set(A) & set(B))
    ok = (got == claimN) and (claimP in adm) and disjoint
    allok &= ok
    print(f"  q = {q}:  A = {A}, B = {B}")
    print(f"    disjoint: {disjoint};  N(I_{q}) = {got:,} (claimed {claimN:,})"
          f"  {'MATCH' if got == claimN else 'MISMATCH'}")
    print(f"    factorization {fac};  admissible (l = 1 mod 32): {adm}")
    print(f"    {claimP} = 1 mod 32?  {claimP % N32 == 1}"
          f"   ({claimP} - 1 = {claimP-1} = {(claimP-1)//N32} x 32)")
    print(f"    VERDICT: {'WITNESS CONFIRMED' if ok else 'WITNESS FAILS'}")
print(f"  BOTH WITNESSES CONFIRMED: {allok}")
print()
print("  WHAT A CONFIRMED WITNESS ESTABLISHES, stated exactly: the prime")
print("  divides N(I_q) for an actual sporadic orbit, so it lies in the FULL")
print("  ledger, so the ledger at that (n,t,q) is NON-EMPTY.  DEATH IS")
print("  REFUTED AT (32,4,q=2) AND AT (32,4,q=3) -- not 'not observed',")
print("  REFUTED, by exhibition.  These are the only two conclusive verdicts")
print("  the run produces and they are the two that matter.")


# ============================================================== SECTION B
rule("B. THE WITNESS DENSITY CURVE -- and does 0/610k at q=4 favour death?")

print("  EXACT AT n=16 (full passes are cheap): fraction of sporadic orbits")
print("  whose N(I_q) carries at least one admissible prime factor.")
ni16 = make_ops(N16)


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def is_block(S, D, n):
    step = n // D
    s = set(S)
    return all(all(((x + j * step) % n) in s for j in range(D)) for x in s)


subs16 = list(combinations(range(N16), 4))
seen, orbs16 = set(), []
for A in subs16:
    sA = set(A)
    for B in subs16:
        if sA & set(B) or (A, B) in seen:
            continue
        orb = set()
        for a in range(N16):
            TA = tuple(sorted((x + a) % N16 for x in A))
            TB = tuple(sorted((x + a) % N16 for x in B))
            orb.add((TA, TB))
            orb.add((TB, TA))
        seen |= orb
        orbs16.append((A, B))
print()
print(f"  {'q':>3}{'sporadic orbits':>17}{'with adm factor':>17}{'density':>12}"
      f"{'ratio to prev':>15}")
prev = None
dens16 = {}
for q in range(1, 5):
    D = d0(q)
    tot = hit = 0
    for (A, B) in orbs16:
        if is_block(A, D, N16) and is_block(B, D, N16):
            continue
        tot += 1
        v = ni16(A, B, q)
        if v and any(l % N16 == 1 for l in factorize(v)):
            hit += 1
    d = hit / tot
    dens16[q] = d
    r = (prev / d) if (prev and d) else None
    print(f"  {q:>3}{tot:>17,}{hit:>17,}{d:>12.5f}"
          f"{(f'/{r:.0f}' if r else '-'):>15}")
    prev = d if d else None
print("  (q=4 is the DEAD cell at n=16: density exactly 0, by full pass.)")

print()
print("  SAMPLED AT n=32 (the builder's two phases, 610,000 orbits):")
n32d = {1: 9749 / 9999, 2: 1818 / 610000, 3: 10 / 610000}
print(f"  {'q':>3}{'witnesses':>12}{'of':>10}{'density':>12}"
      f"{'ratio to prev':>15}")
rows32 = [(1, 9749, 9999), (2, 1818, 610000), (3, 10, 610000),
          (4, 0, 610000), (5, 0, 610000)]
prev = None
for q, h, t_ in rows32:
    d = h / t_
    r = (prev / d) if (prev and d) else None
    print(f"  {q:>3}{h:>12,}{t_:>10,}{d:>12.3e}"
          f"{(f'/{r:.0f}' if r else '-'):>15}")
    if d:
        prev = d
print()
print("  AND THE SAME TEST RUN ON n=16, WHERE THE PASS IS FULL AND EXACT:")
r16 = dens16[2] / dens16[3]
pred16 = dens16[3] / r16
print(f"    measured decay factor q=2 -> q=3 at n=16 : /{r16:.0f}")
print(f"    IF continued, density(q=4) ~ {pred16:.2e}"
      f"  -> {pred16*28204:.1f} expected witnesses in 28,204 orbits")
print(f"    OBSERVED: 0, BY FULL PASS (exact, not sampled)")
print("    SO DEATH AT n=16 IS A CLIFF AND NOT THE CONTINUATION OF THE")
print("    DECAY -- the decay predicts a handful and the truth is exactly")
print("    zero, and because the pass is FULL the zero is a proof either")
print("    way.  THE COMPARISON ESTABLISHES THE SHAPE, NOT THE FACT.")
print()
print("  THE DECAY IS ROUGHLY A CONSTANT FACTOR PER ROW AT BOTH n.  NOW THE")
print("  QUESTION THE PHRASE 'plausibly-dead-by-density' INVITES, ANSWERED BY")
print("  COMPUTATION RATHER THAN BY FEEL:")
print()
r23 = (1818 / 610000) / (10 / 610000)
pred4 = (10 / 610000) / r23
exp4 = pred4 * 610000
print(f"    measured decay factor q=2 -> q=3 : /{r23:.0f}")
print(f"    IF the same factor continues, density(q=4) ~ {pred4:.2e}")
print(f"    EXPECTED WITNESSES IN 610,000 ORBITS  ~ {exp4:.3f}")
print()
print("  SO A CONTINUED-DECAY, STILL-ALIVE LEDGER PREDICTS ABOUT "
      f"{exp4:.2f} WITNESSES")
print("  IN THE SAMPLE ACTUALLY DRAWN -- AND ZERO WERE FOUND.  ZERO IS THE")
print("  MODAL OUTCOME UNDER *BOTH* HYPOTHESES.  THEREFORE:")
print("    THE 0/610k RESULT AT q=4 CARRIES ESSENTIALLY NO EVIDENCE FOR")
print("    DEATH.  It is not 'plausibly dead by density' -- IT IS")
print("    UNINFORMATIVE, and grading it as weak evidence for death would")
print("    read an absence produced by SAMPLE SIZE as an absence produced by")
print("    ARITHMETIC.")
print()
need = 1.0 / pred4
print(f"  HOW BIG A SAMPLE WOULD BE INFORMATIVE?  To expect ONE witness under")
print(f"  continued decay needs ~{need:,.0f} orbits, against the")
print(f"  11,504,391 pair-orbits in the full population -- i.e. THE FULL PASS")
print(f"  IS ITSELF ONLY MARGINALLY INFORMATIVE at q=4 ({11504391*pred4:.1f}")
print("  expected witnesses).  THE EXPERIMENT THAT WOULD SETTLE q=4 IS THE")
print("  FULL PASS AND IT SETTLES IT ONLY JUST -- which is worth knowing")
print("  BEFORE spending 2-4 hours on it.")


# ============================================================== SECTION C
rule("C. THE PATTERN WITH THREE CELLS, AND THE PRIZE-SIDE COMPARISON")

print("  THE MEASURED RECORD, graded exactly:")
print(f"  {'cell':<10}{'t':>3}{'q':>4}  verdict")
rec = [
    ("(16,4)", 4, 1, "ALIVE  P_max = 15,761   [full pass]"),
    ("(16,4)", 4, 2, "ALIVE  P_max = 577      [full pass]"),
    ("(16,4)", 4, 3, "ALIVE  P_max = 17       [full pass]"),
    ("(16,4)", 4, 4, "DEAD                    [full pass, D-frozen control]"),
    ("(16,6)", 6, 4, "ALIVE  P_max = 17       [full pass]"),
    ("(16,6)", 6, 5, "DEAD                    [full pass]"),
    ("(32,4)", 4, 1, "ALIVE  P_max = 473,384,129 [full pass]"),
    ("(32,4)", 4, 2, "ALIVE  P_max >= 396,001 [WITNESS -- proof]"),
    ("(32,4)", 4, 3, "ALIVE  P_max >= 193     [WITNESS -- proof]"),
    ("(32,4)", 4, 4, "UNCONFIRMED (0/610k, ~5.3% exposure; see B)"),
    ("(32,4)", 4, 5, "UNCONFIRMED (0/610k, ~5.3% exposure; see B)"),
]
for c, t_, q, v in rec:
    print(f"  {c:<10}{t_:>3}{q:>4}  {v}")
print()
print("  THE PATTERN, STATED AT THE STRENGTH THE DATA SUPPORTS:")
print("    EVERY CONFIRMED DEATH SITS AT q IN {t-1, t}: q=4=t at (16,4) and")
print("    q=5=t-1 at (16,6).")
print("    EVERY CELL WITH q <= t-1 THAT HAS BEEN TESTED IS ALIVE, and at")
print("    n=32 two of those are alive BY WITNESS, i.e. by proof.")
print("    NO MEASURED CELL WITH q < t-1 HAS DIED, AT EITHER n.")
print()
print("  THE PRIZE-SIDE COMPARISON, WHICH I COMMITTED IN R251 TO REPORTING")
print("  EXPLICITLY RATHER THAN REPORTING ONLY THE DEATH:")
print("    prize (n,t,q) = (2^20, 520192, 4096);  q/t = 0.0079;  t - q =")
print(f"    {520192-4096:,}.  The prize sits {520192/4096:.0f}x BELOW t in q,")
print("    i.e. FAR below the q ~ t band where every confirmed death sits,")
print("    and on the side where every tested cell is ALIVE.")
print()
print("  MY R251 CONDITION FOR MOVING OFF ZERO, verbatim: 'death confirmed at")
print("  a SECOND n with a q_death law whose extrapolation puts the PRIZE")
print("  cell on the dead side.'  IT FAILS ON BOTH CLAUSES:")
print("    CLAUSE 1 -- death was NOT confirmed at a second n.  At (32,4) it")
print("      was REFUTED at q=2 and q=3, and the q=4/5 cells are unconfirmed")
print("      and (by B) uninformative.")
print("    CLAUSE 2 -- the pattern the three cells support puts the prize on")
print("      the LIVE side, not the dead side.")
print("  SO THE TYPING CLOSES BACK TO BIT-GAIN 0.0000, and it closes on the")
print("  condition I set BEFORE the data existed, resolved against the")
print("  outcome I would have preferred.")
print()
print("  AND THE RECORD IS STRICTLY STRONGER THAN WHEN THE ARC OPENED:")
print("    the trichotomy is banked; death is typed and D-window-controlled")
print("    at n=16; the transfer is REFUTED BY PROOF at low q at n=32; and")
print("    the prize-side pattern is now measured at two n rather than")
print("    extrapolated from one.  A CLOSED QUESTION WITH MORE STRUCTURE IS")
print("    NOT THE SAME AS AN UNOPENED ONE.")
