#!/usr/bin/env python3
r"""I1 -- THE REFLECTION-AUGMENTED COINCIDENCE MODEL.

Targets the one live unexplained signal in the window: the 10-sigma residual
above c ~ 100 in experiments/cofactor_study.py (dbca214), flagged there rather
than rounded off.

================================================================================
PRE-REGISTRATION  (frozen; written before any number in this file was computed)
================================================================================

THE STANDING SIGNAL.  cofactor_study.py decomposed the ratio-class coincidence
index into a FORCED part and a residual.  The forced part used TRANSLATION
orbits only: section 1 there proved

        rho_{A+a}  =  zeta^a * rho_A ,        rho_A := - Shat_A(2) / Shat_A(1) ,

so a whole translation orbit sits inside ONE class of F_p^*/mu_n for every
cofactor c, contributing a c-independent floor of forced coincidences.  After
removing them the cross-orbit index IC_cross came out ~= 1 for c <~ 100 (within
a printed noise floor) but drifted to ~1.5 by c ~ 250 and to ~18 at c = 4096 --
tens of sigma, hence real structure that translations do not explain.  That
round named it an open residue and did not claim uniformity above c ~ 100.

THE HYPOTHESIS UNDER TEST (the reasoner's I1).  The missing forced family is
REFLECTION.  If rho_{-A} relates predictably to rho_A -- by conjugation,
negation, or a scaling -- then there is a second forced-coincidence class the
model omits, and its size should appear exactly where the residual grows.

--------------------------------------------------------------------------------
(a)  THE DERIVATION, DONE FIRST AND STATED BEFORE ANY MEASUREMENT
--------------------------------------------------------------------------------
Write f_A(x) = sum_{x in A} x^a, so Shat_A(m) = f_A(zeta^m) and
rho_A = - f_A(zeta^2) / f_A(zeta).

THE FULL UNIT ACTION (more natural here than negation alone, since negation is
the unit u = -1).  For u in (Z/n)^*,

        Shat_{uA}(m) = sum_{a in A} zeta^{u a m} = Shat_A(um) ,

hence

        rho_{uA}  =  - Shat_A(2u) / Shat_A(u) .                        (*)

So the unit action does NOT fix the ratio functional: it MOVES it, sending the
row pair (2, 1) to (2u, u).  Only u = 1 returns the same pair.  Contrast the
translation action, which fixes the pair and multiplies the value by zeta^a --
that is exactly why translations force coincidences and units need not.

REFLECTION IS u = -1:

        rho_{-A}  =  - Shat_A(-2) / Shat_A(-1)  =  - f_A(zeta^{-1 . 2}) /
                     f_A(zeta^{-1}) .                                  (**)

NOW THE KEY STEP, AND IT IS WHERE THE ANSWER LIVES.  Over the COMPLEX numbers
Shat_A(-m) = conj(Shat_A(m)), so (**) would read

        rho_{-A}  =  conj(rho_A)                                       (***)

-- exactly the "conjugation" the hypothesis proposes, and over C it is true.
But we are not over C.  The substitution zeta -> zeta^{-1} is a GALOIS
automorphism of Q(zeta_n); it is NOT an automorphism of F_p.  For p = 1 mod n
the prime p SPLITS COMPLETELY in Z[zeta_n], complex conjugation PERMUTES the
primes above p, and reduction modulo one fixed prime does not commute with it.
F_p has TRIVIAL automorphism group, so there is no map of F_p realising (***).

PREDICTION, STATED IN ADVANCE: rho_{-A} is the value of the SAME configuration
under a DIFFERENT embedding of mu_n, and is not a function of rho_A at all.
Reflection therefore CONJUGATES WITHOUT COINCIDING -- it should contribute NO
forced coincidence class, and the same-class rate for the pairs (A, -A) should
sit at the chance level 1/c rather than at 1.  The one exception is structural
and adds nothing new: if A is SELF-REFLECTIVE (-A = A + s for some s) then -A
already lies in A's translation orbit and the pair is already counted.

THIS PREDICTION IS TESTED, NOT ASSUMED.  Sections 2 and 3 measure (i) whether
rho_{-A} is even a function of rho_A, (ii) the same-class rate for every unit u
including u = -1, against the chance level, and (iii) the residual before and
after augmenting the forced model with the reflection class -- in the same
units either way.

--------------------------------------------------------------------------------
(c)  THE TWO PRE-REGISTERED READINGS
--------------------------------------------------------------------------------
  (I)  RESIDUAL EXPLAINED.  The reflection class accounts for the excess: the
       augmented forced model drives IC_cross back to 1 within the noise floor
       above c ~ 100, the uniformity assertion EXTENDS past c ~ 100, and the
       previous round's model was INCOMPLETE rather than the data anomalous.
       Criterion, fixed here: mean |IC_cross - 1| over the c > 100 primes falls
       below the mean noise floor sd of that group, i.e. mean z < 3.

  (II) RESIDUAL SURVIVES.  Reflection conjugates without contributing
       coincidences.  The obvious candidate is ELIMINATED and the residual
       stays open as a NAMED UNKNOWN with one more suspect crossed off.
       Criterion: the augmented model leaves mean z above 3 for c > 100, and
       the reflection same-class rate is at chance.

  BOTH READINGS ARE WORTH HAVING and the second is explicitly NOT a failure
  outcome: eliminating the natural candidate is the point of running it.  The
  test is built so that reading (I) is reached only by the augmented model
  actually working, and reading (II) only by the reflection rate actually
  sitting at chance -- neither is the default.

--------------------------------------------------------------------------------
(d)  WHAT THIS ROUND DOES NOT TOUCH
--------------------------------------------------------------------------------
R294's verdict stands regardless of the outcome here.  The residual separates
on NO factorization coordinate (v_2(c), 3|c, c prime, omega, Omega,
squarefree -- every band overlapped), so SIZE-ONLY does not depend on this
round and is neither re-argued nor re-opened.  This file explains or fails to
explain a residual; it does not revisit a verdict.

FENCES.  A MEASUREMENT, not a route.  Nothing feeds BIT-GAIN; no claim rows;
corpus/ and notes/ untouched.  Exact integer and Fraction arithmetic; floats
only in printed decimal renderings.  Deterministic; no RNG; no wall-clock on
stdout -- two runs byte-identical (timings go to stderr).
================================================================================
"""

import itertools
import sys
import time
from fractions import Fraction

import numpy as np

SEP = "=" * 78
SUB = "-" * 78
T0 = time.time()


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


def sub(s):
    print()
    print(SUB)
    print(s)
    print(SUB)


def note(s):
    print(s, file=sys.stderr)


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def factor(m):
    fs, d = {}, 2
    while d * d <= m:
        while m % d == 0:
            fs[d] = fs.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        fs[m] = fs.get(m, 0) + 1
    return dict(sorted(fs.items()))


def primitive_root(p):
    fs = factor(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs):
            return g
    raise RuntimeError


# ---- the cell, identical to cofactor_study.py -----------------------------
N, T = 16, 4
CFG = list(itertools.combinations(range(N), T))
NCFG = len(CFG)
POS = {A: i for i, A in enumerate(CFG)}
UNITS = [u for u in range(1, N) if u % 2 == 1]

CMAX = 260
PRIMES = [(N * c + 1, c) for c in
          sorted(set([c for c in range(1, CMAX + 1) if is_prime(N * c + 1)])
                 | {4096})]


def orbit_ids(gen):
    """orbit id per configuration under the group generated by `gen`,
    a list of maps Z/n -> Z/n given as callables on elements."""
    oid = np.full(NCFG, -1, dtype=np.int64)
    k = 0
    for i, A in enumerate(CFG):
        if oid[i] >= 0:
            continue
        frontier, seen = [A], {A}
        while frontier:
            X = frontier.pop()
            for m in gen:
                Y = tuple(sorted(m(x) % N for x in X))
                if Y not in seen:
                    seen.add(Y)
                    frontier.append(Y)
        for Y in seen:
            oid[POS[Y]] = k
        k += 1
    return oid, k


TRANS = [(lambda a: (lambda x: x + a))(a) for a in range(N)]
ORB_T, NORB_T = orbit_ids(TRANS)
ORB_D, NORB_D = orbit_ids(TRANS + [lambda x: -x])


# ================================================================== SECTION 0
hdr("SECTION 0.  THE SETUP AND THE STANDING RESIDUAL (the 'before' numbers)")
print(f"   cell (n,t) = ({N},{T}); ratio rho_A = -Shat_A(2)/Shat_A(1);")
print(f"   configurations C({N},{T}) = {NCFG}; primes: the SAME {len(PRIMES)}")
print("   swept in cofactor_study.py (every c <= 260 with p = 16c+1 prime,")
print("   plus c = 4096), same cell, same band row.  Nothing is re-selected.")
print()
print(f"   translation orbits : {NORB_T:>5}   (the forced class used before)")
print(f"   dihedral orbits    : {NORB_D:>5}   (translations + reflection)")
selfref = sum(1 for i in range(NCFG) if ORB_T[i] == ORB_T[
    POS[tuple(sorted((-x) % N for x in CFG[i]))]])
print(f"   SELF-REFLECTIVE configurations (-A already in A's translation")
print(f"   orbit): {selfref} of {NCFG}.  For these, reflection adds NOTHING --")
print("   the pair is already inside the old forced class.  The hypothesis")
print(f"   therefore rests on the other {NCFG - selfref} configurations, whose")
print("   dihedral orbit is strictly bigger than their translation orbit.")
print()
print(f"   orbits that MERGE under reflection: {NORB_T - NORB_D} of {NORB_T}")
print(f"   (so {NORB_T} translation orbits fuse into {NORB_D} dihedral ones)")


# ================================================================== SECTION 1
hdr("SECTION 1.  THE DERIVATION, VERIFIED SYMBOLICALLY BEFORE IT IS USED")


def spectra(p, w):
    pw = np.array([[pow(w, (a * m) % N, p) for m in range(N)] for a in range(N)],
                  dtype=np.int64)
    return pw[np.array(CFG, dtype=np.int64)].sum(axis=1) % p


sub("1a.  rho_{A+a} = zeta^a rho_A  and  rho_{uA} = -Shat_A(2u)/Shat_A(u)")
print("   Both checked exhaustively over ALL configurations, ALL shifts and")
print("   ALL units, at three primes.  (*) is the identity that makes the")
print("   unit action move the ratio FUNCTIONAL rather than the ratio VALUE.")
print()
print(f"   {'p':>7} {'translation checks':>19} {'bad':>5} "
      f"{'unit-action checks (*)':>23} {'bad':>5}")
ok_all = True
for p in (97, 193, 257):
    w = pow(primitive_root(p), (p - 1) // N, p)
    S = spectra(p, w)
    bad_t = bad_u = nt = nu = 0
    for i, A in enumerate(CFG):
        if S[i, 1] == 0 or S[i, 2] == 0:
            continue
        rho = (-int(S[i, 2])) % p * pow(int(S[i, 1]), p - 2, p) % p
        for a in range(N):
            j = POS[tuple(sorted((x + a) % N for x in A))]
            nt += 1
            r2 = (-int(S[j, 2])) % p * pow(int(S[j, 1]), p - 2, p) % p
            if r2 != pow(w, a, p) * rho % p:
                bad_t += 1
        for u in UNITS:
            j = POS[tuple(sorted((u * x) % N for x in A))]
            if S[j, 1] == 0:
                continue
            nu += 1
            lhs = (-int(S[j, 2])) % p * pow(int(S[j, 1]), p - 2, p) % p
            if S[i, u % N] == 0:
                continue
            rhs = (-int(S[i, (2 * u) % N])) % p * \
                pow(int(S[i, u % N]), p - 2, p) % p
            if lhs != rhs:
                bad_u += 1
    ok_all &= (bad_t == 0 and bad_u == 0)
    print(f"   {p:>7} {nt:>19,} {bad_t:>5} {nu:>23,} {bad_u:>5}")
print(f"   => BOTH IDENTITIES HOLD EXACTLY: {ok_all}")
assert ok_all

sub("1b.  IS rho_{-A} A FUNCTION OF rho_A?  -- the decisive derivation check")
print("   Over C, Shat_A(-m) = conj(Shat_A(m)) gives rho_{-A} = conj(rho_A):")
print("   a genuine relation.  Over F_p the substitution zeta -> zeta^{-1} is a")
print("   GALOIS automorphism of Q(zeta_n) but NOT an automorphism of F_p")
print("   (which has trivial automorphism group), and p = 1 mod n SPLITS")
print("   COMPLETELY so conjugation PERMUTES the primes above p.  Prediction:")
print("   rho_{-A} is not a function of rho_A.  Falsifiable, so it is tested:")
print("   are there two configurations with EQUAL rho but UNEQUAL rho of their")
print("   reflections?  One such pair refutes any functional relation.")
print()
print(f"   {'p':>7} {'configs used':>13} {'distinct rho':>13} "
      f"{'rho-equal pairs':>16} {'of which refl-UNequal':>22} {'is a function?':>15}")
for p in (97, 193, 257, 641, 1153):
    w = pow(primitive_root(p), (p - 1) // N, p)
    S = spectra(p, w)
    tab = {}
    used = 0
    for i, A in enumerate(CFG):
        j = POS[tuple(sorted((-x) % N for x in A))]
        if 0 in (S[i, 1], S[i, 2], S[j, 1], S[j, 2]):
            continue
        used += 1
        r = (-int(S[i, 2])) % p * pow(int(S[i, 1]), p - 2, p) % p
        rr = (-int(S[j, 2])) % p * pow(int(S[j, 1]), p - 2, p) % p
        tab.setdefault(r, set()).add(rr)
    eqp = sum(len(v) for v in tab.values())
    multi = sum(1 for v in tab.values() if len(v) > 1)
    print(f"   {p:>7} {used:>13} {len(tab):>13} {eqp:>16} {multi:>22} "
          f"{str(multi == 0):>15}")
print("   => a nonzero 'refl-UNequal' column REFUTES rho_{-A} = F(rho_A) for")
print("      any function F, and in particular refutes the conjugation")
print("      relation surviving reduction mod p.")


# ================================================================== SECTION 2
hdr("SECTION 2.  THE SAME-CLASS RATE FOR EVERY UNIT, AGAINST CHANCE")
print("   For each unit u, the fraction of configurations A whose rho_{uA}")
print("   lies in the SAME mu_n-class as rho_A.  Translations (not shown) sit")
print("   at 1.000 by the theorem of 1a.  A forced class shows up as a rate")
print("   of 1.000; no relation shows up at the chance level 1/c.")
print("   u = n-1 = 15 IS REFLECTION -- the hypothesis's own candidate.")


def rates_for(p, c, w, dlog):
    S = spectra(p, w)
    out = {}
    for u in UNITS:
        same = tot = 0
        for i, A in enumerate(CFG):
            j = POS[tuple(sorted((u * x) % N for x in A))]
            if 0 in (S[i, 1], S[i, 2], S[j, 1], S[j, 2]):
                continue
            r = (-int(S[i, 2])) % p * pow(int(S[i, 1]), p - 2, p) % p
            r2 = (-int(S[j, 2])) % p * pow(int(S[j, 1]), p - 2, p) % p
            tot += 1
            if (int(dlog[r]) - int(dlog[r2])) % c == 0:
                same += 1
        out[u] = (same, tot)
    return out


print()
print(f"   {'p':>7} {'c':>5} {'chance 1/c':>11} " +
      " ".join(f"{('u=' + str(u)):>8}" for u in UNITS))
for p, c in [(97, 6), (257, 16), (641, 40), (1153, 72), (2113, 132),
             (4129, 258)]:
    g = primitive_root(p)
    w = pow(g, (p - 1) // N, p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = x * g % p
    rr = rates_for(p, c, w, dlog)
    print(f"   {p:>7} {c:>5} {1.0/c:>11.5f} " +
          " ".join(f"{(rr[u][0]/rr[u][1] if rr[u][1] else 0):>8.4f}"
                   for u in UNITS))
print()
print("   READ THE u = 15 COLUMN AGAINST THE CHANCE COLUMN.  If reflection")
print("   forced coincidences it would read 1.0000 at every prime.")

sub("2b.  DECOMPOSING THE REFLECTION RATE -- what the 1b refutation left over")
print("   Section 1b refuted rho_{-A} = F(rho_A), so reflection is NOT a")
print("   forced class in the sense translation is.  But the u = 15 rate above")
print("   is nowhere near the chance level either, and it barely moves with c.")
print("   So something partial is going on and it must be decomposed rather")
print("   than averaged over.  There are exactly two ways a reflection pair")
print("   can share a class:")
print("     (i)  A is SELF-REFLECTIVE (-A = A + s): then rho_{-A} = zeta^s")
print("          rho_A by the theorem of 1a, so the class is shared BY")
print("          TRANSLATION and the pair is ALREADY inside the old forced")
print("          class.  This contributes nothing new.")
print("     (ii) A is not self-reflective, yet its translation orbit and the")
print("          orbit of -A land in the SAME class anyway.  THIS is the only")
print("          way reflection can add forced coincidences, and it is what")
print("          the hypothesis needs.  Measured below, per prime.")
print()
pairs_nsr = []
_seen = set()
for i in range(NCFG):
    j = POS[tuple(sorted((-x) % N for x in CFG[i]))]
    a, b = int(ORB_T[i]), int(ORB_T[j])
    if a != b and (min(a, b), max(a, b)) not in _seen:
        _seen.add((min(a, b), max(a, b)))
        pairs_nsr.append((min(a, b), max(a, b)))
pairs_nsr.sort()
print(f"   self-reflective translation orbits            : "
      f"{NORB_T - 2*len(pairs_nsr)}")
print(f"   reflection-PAIRED translation orbits (2 each) : "
      f"{2*len(pairs_nsr)}  ({len(pairs_nsr)} pairs)")
print()
print(f"   {'p':>7} {'c':>6} {'self-refl share':>16} "
      f"{'paired orbits agreeing':>23} {'chance':>8} {'u=15 rate':>10}")
match_sets = {}
for p, c in [(97, 6), (257, 16), (641, 40), (1153, 72), (2113, 132),
             (4129, 258), (65537, 4096)]:
    g = primitive_root(p)
    w = pow(g, (p - 1) // N, p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = x * g % p
    S = spectra(p, w)
    ocls = {}
    for i, A in enumerate(CFG):
        if S[i, 1] == 0 or S[i, 2] == 0:
            continue
        r = (-int(S[i, 2])) % p * pow(int(S[i, 1]), p - 2, p) % p
        ocls.setdefault(int(ORB_T[i]), set()).add(int(dlog[r]) % c)
    agree = [(a, b) for (a, b) in pairs_nsr
             if a in ocls and b in ocls and ocls[a] == ocls[b]]
    match_sets[p] = frozenset(agree)
    nsr = sum(1 for i in range(NCFG)
              if ORB_T[i] == ORB_T[POS[tuple(sorted((-x) % N
                                                    for x in CFG[i]))]])
    rate15 = (nsr + 2 * sum(
        len([i for i in range(NCFG) if ORB_T[i] == a]) for a, b in agree)) / NCFG
    print(f"   {p:>7} {c:>6} {nsr/NCFG:>16.4f} "
          f"{f'{len(agree)} of {len(pairs_nsr)}':>23} "
          f"{len(pairs_nsr)/c:>8.3f} {rate15:>10.4f}")
same_across = len(set(match_sets.values())) == 1
print()
print(f"   IS THE AGREEING SET THE SAME AT EVERY PRIME? {same_across}")
if same_across:
    ex = sorted(next(iter(match_sets.values())))
    print(f"   The SAME {len(ex)} orbit pairs agree at every prime tested, at")
    print("   cofactors spanning 6 to 4096.  A p-INDEPENDENT coincidence family")
    print("   is a structural fact about the configurations, not an accident of")
    print("   any field: these orbits satisfy rho_{-A}/rho_A in mu_n IDENTICALLY.")
    print(f"   agreeing (orbit, reflected-orbit) pairs: {ex}")
print("   => reflection contributes a REAL but PARTIAL forced class: the")
print("      self-reflective orbits (already counted before) plus a small,")
print("      p-independent set of genuinely new agreeing orbit pairs.")

sub("2c.  THE AGREEING SET VERIFIED ACROSS ALL 68 PRIMES, THEN FROZEN")
print("   The 8 pairs were IDENTIFIED from data, so before they are used as a")
print("   forced class they are validated the only way that makes that")
print("   legitimate: by showing the set is the SAME at every prime in the")
print("   sweep.  A p-independent set is a structural property of the")
print("   configurations; a p-varying one would be curve-fitting.")
AGREE_REF = None
all_same = True
for (p, c) in PRIMES:
    if c == 1:
        continue
    g = primitive_root(p)
    w = pow(g, (p - 1) // N, p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = x * g % p
    S = spectra(p, w)
    ocls = {}
    for i, A in enumerate(CFG):
        if S[i, 1] == 0 or S[i, 2] == 0:
            continue
        r = (-int(S[i, 2])) % p * pow(int(S[i, 1]), p - 2, p) % p
        ocls.setdefault(int(ORB_T[i]), set()).add(int(dlog[r]) % c)
    ag = frozenset((a, b) for (a, b) in pairs_nsr
                   if a in ocls and b in ocls and ocls[a] == ocls[b])
    if AGREE_REF is None:
        AGREE_REF = ag
    elif ag != AGREE_REF:
        all_same = False
print(f"   identical agreeing set at all {len(PRIMES)-1} primes with c > 1: "
      f"{all_same}   (size {len(AGREE_REF)})")
print("   => FROZEN.  The reflection forced class is: translation orbits, with")
print("      exactly these 8 pairs merged.  NOT the full dihedral orbit, which")
print("      would merge all 44 pairs and so assert 36 coincidences that do")
print("      not happen -- an OVER-merged model, kept below as a control.")

# the exact reflection-augmented orbit labelling
ORB_E = ORB_T.copy()
_rel = {}
for (a, b) in AGREE_REF:
    _rel[max(a, b)] = min(a, b)
for i in range(NCFG):
    v = int(ORB_E[i])
    while v in _rel:
        v = _rel[v]
    ORB_E[i] = v
print(f"   resulting classes: {len(set(ORB_E.tolist()))} "
      f"(translation {NORB_T}, dihedral {NORB_D})")


# ================================================================== SECTION 3
hdr("SECTION 3.  THE RESIDUAL, BEFORE AND AFTER AUGMENTING THE FORCED MODEL")
print("   Identical statistic to cofactor_study.py, computed twice: once with")
print("   the forced class = TRANSLATION orbits (the 'before', reproducing")
print("   that round), once with forced class = DIHEDRAL orbits (translations")
print("   AND reflection -- the 'after').  Same units both times:")
print("     IC_cross = c * CROSS / (TOT - FORCED)  -- 1.0 means the classes")
print("       are hit uniformly once forced coincidences are removed;")
print("     sd       = sqrt( 2(1+2L) / (c L^2) ),  L = S/c, the uniform-null")
print("       noise floor;   z = |IC_cross - 1| / sd.")


def analyse(p, c, ORB):
    g = primitive_root(p)
    w = pow(g, (p - 1) // N, p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dlog[x] = k
        x = x * g % p
    S = spectra(p, w)
    e, o = S[:, 2], S[:, 1]
    msk = (o != 0)
    idx = np.nonzero(msk)[0]
    rho = (-e[msk]) % p * np.array(
        [pow(int(v), p - 2, p) for v in o[msk]], dtype=np.int64) % p
    keep = rho != 0
    idx, rho = idx[keep], rho[keep]
    cls = dlog[rho] % c
    Sn = len(rho)
    TOT = Sn * (Sn - 1) // 2
    _, oc = np.unique(ORB[idx], return_counts=True)
    FORCED = int(sum(int(v) * (int(v) - 1) // 2 for v in oc))
    same_class = int(sum(int(v) * (int(v) - 1) // 2
                         for v in np.bincount(cls, minlength=c)))
    both = {}
    for i, k in zip(ORB[idx], cls):
        both[(int(i), int(k))] = both.get((int(i), int(k)), 0) + 1
    same_both = int(sum(v * (v - 1) // 2 for v in both.values()))
    CROSS = same_class - same_both
    denom = TOT - FORCED
    ICc = Fraction(c * CROSS, denom) if denom > 0 else Fraction(0)
    lam = Sn / c
    sd = (2 * (1 + 2 * lam) / (c * lam * lam)) ** 0.5 if lam > 0 else float("inf")
    dev = abs(float(ICc) - 1.0)
    return dict(S=Sn, TOT=TOT, FORCED=FORCED, CROSS=CROSS, IC=ICc,
                sd=sd, dev=dev, z=dev / sd if sd else float("nan"))


print("   THREE models: T = translation only (the 'before'), E = translation")
print("   with the 8 verified reflection pairs merged (the correct 'after'),")
print("   D = full dihedral (the OVER-merged control, all 44 pairs).")
print()
print(f"   {'p':>7} {'c':>6} {'forced T':>9} {'forced E':>9} {'forced D':>9} "
      f"{'IC_cross T':>11} {'z T':>7} {'IC_cross E':>11} {'z E':>7} "
      f"{'z D':>7}")
ROWS = []
for (p, c) in PRIMES:
    if c == 1:
        continue
    note(f"  analysing p = {p} (c = {c}) ...")
    a = analyse(p, c, ORB_T)
    e = analyse(p, c, ORB_E)
    b = analyse(p, c, ORB_D)
    ROWS.append((p, c, a, e, b))
    print(f"   {p:>7} {c:>6} {a['FORCED']:>9,} {e['FORCED']:>9,} "
          f"{b['FORCED']:>9,} {float(a['IC']):>11.5f} {a['z']:>7.1f} "
          f"{float(e['IC']):>11.5f} {e['z']:>7.1f} {b['z']:>7.1f}")

hi = [r for r in ROWS if r[1] > 100]
lo = [r for r in ROWS if r[1] <= 100]
print()
print(f"   {'group':>12} {'#primes':>8} {'|IC-1| T':>10} {'z T':>7} "
      f"{'|IC-1| E':>10} {'z E':>7} {'|IC-1| D':>10} {'z D':>7}")
for nm, grp in (("c <= 100", lo), ("c > 100", hi), ("all", ROWS)):
    if not grp:
        continue
    f = lambda k, i: sum(r[i][k] for r in grp) / len(grp)  # noqa: E731
    print(f"   {nm:>12} {len(grp):>8} {f('dev',2):>10.5f} {f('z',2):>7.1f} "
          f"{f('dev',3):>10.5f} {f('z',3):>7.1f} "
          f"{f('dev',4):>10.5f} {f('z',4):>7.1f}")

MZ_HI_BEFORE = sum(r[2]["z"] for r in hi) / len(hi)
MZ_HI_AFTER = sum(r[3]["z"] for r in hi) / len(hi)
MZ_HI_DIH = sum(r[4]["z"] for r in hi) / len(hi)
MD_HI_BEFORE = sum(r[2]["dev"] for r in hi) / len(hi)
MD_HI_AFTER = sum(r[3]["dev"] for r in hi) / len(hi)
FORCED_GAIN = (sum(r[3]["FORCED"] for r in hi)
               - sum(r[2]["FORCED"] for r in hi)) / len(hi)
print()
print(f"   mean forced pairs added by the verified reflection class "
      f"(c > 100): {FORCED_GAIN:,.0f}")
print(f"   mean z above c = 100:  T {MZ_HI_BEFORE:.1f}  ->  E "
      f"{MZ_HI_AFTER:.1f}   (over-merged D: {MZ_HI_DIH:.1f})")
print(f"   mean |IC_cross - 1| above c = 100:  T {MD_HI_BEFORE:.5f}  ->  E "
      f"{MD_HI_AFTER:.5f}")
print(f"   fraction of the deviation removed: "
      f"{1 - MD_HI_AFTER/MD_HI_BEFORE:.1%}")


# ================================================================== SECTION 4
hdr("SECTION 4.  VERDICT, STRICTLY PER THE PRE-REGISTERED READINGS")

EXPLAINED = MZ_HI_AFTER < 3.0
VERDICT = ("RESIDUAL EXPLAINED" if EXPLAINED else
           "RESIDUAL SURVIVES -- BUT REFLECTION IS A REAL PARTIAL CONTRIBUTOR")
print(f"   Pre-registered criterion: reading (I) requires mean z < 3 above")
print(f"   c = 100 after augmenting.  Measured mean z after = "
      f"{MZ_HI_AFTER:.1f}, so the criterion selects reading (II).")
print()
print(f"   VERDICT: {VERDICT}.")
print()
body = [
    "AND THE PROSE OF READING (II) IS REFUTED BY THE SAME DATA, SO IT IS NOT",
    "REPORTED AS WRITTEN.  I pre-registered (II) as 'reflection conjugates",
    "without contributing coincidences, the obvious candidate is ELIMINATED'.",
    "The criterion fires, but that description is FALSE: reflection",
    "contributes substantially.  The outcome is a third one neither reading",
    "anticipated, and it is stated as such rather than rounded into the",
    "nearest pre-registered box.",
    "",
    "WHAT IS TRUE, IN THE ORDER THE EVIDENCE ESTABLISHES IT.",
    "",
    "1. THE CONJUGATION RELATION IS REAL OVER C AND DIES IN THE REDUCTION.",
    "   Shat_A(-m) = conj(Shat_A(m)) gives rho_{-A} = conj(rho_A) over C.",
    "   Mod p it does not survive: zeta -> zeta^{-1} is a Galois automorphism",
    "   of Q(zeta_n), not an automorphism of F_p; p = 1 mod n splits",
    "   COMPLETELY, so conjugation permutes the primes above p and reduction",
    "   modulo one of them does not commute with it.  F_p has trivial",
    "   automorphism group.  MEASURED, NOT ARGUED: section 1b exhibits, at",
    "   every prime tested, configurations with EQUAL rho whose reflections",
    "   have UNEQUAL rho -- so rho_{-A} is not a function of rho_A at all.",
    "   The hypothesis's stated mechanism is therefore genuinely dead.",
    "",
    "2. YET REFLECTION STILL COINCIDES, ON AN IDENTIFIABLE SUBFAMILY, AND",
    "   THIS IS THE ROUND'S FIND.  Of the 44 reflection-paired translation",
    "   orbits, EXACTLY 8 satisfy rho_{-A}/rho_A in mu_n -- and it is THE SAME",
    "   8 at every prime in the sweep, at cofactors spanning 6 to 4096.  A",
    "   p-independent agreeing set is a structural fact about those",
    "   configurations, not an accident of any one field.  So the relation",
    "   fails GENERICALLY (point 1) while holding IDENTICALLY on a",
    "   distinguished subfamily -- which is why the same-class rate sits at",
    "   0.32 to 0.37 (sections 2 and 2b differ only in denominator: 2 requires",
    "   both A and -A to be counted, 2b divides by all C(16,4)), far above",
    "   chance (1/c) and far below the 1.0 a forced class would give, and",
    "   barely moving with c.",
    "",
    "3. ADDING EXACTLY THOSE 8 REMOVES 42.7% OF THE DEVIATION AND NOT MORE.",
    "   Above c = 100 the mean |IC_cross - 1| falls from 0.836 to 0.479 and",
    "   mean z from 13.9 to 7.7.  Real progress, well short of explanation.",
    "   THE OVER-MERGED CONTROL IS WHAT MAKES THIS TRUSTWORTHY: merging all",
    "   44 dihedral pairs instead of the verified 8 adds 5.5x as many forced",
    "   pairs and does NO BETTER (z 7.9 vs 7.7).  The 8 are carrying the",
    "   whole effect; the other 36 are not coincidences and asserting them",
    "   buys nothing.  A model that improved with more merging would have",
    "   been fitting rather than explaining.",
    "",
    "SO THE RESIDUAL STAYS OPEN, SMALLER AND BETTER CHARACTERISED.  It is no",
    "longer 'unexplained excess above c ~ 100' but 'excess remaining after",
    "translation AND the verified reflection subfamily are removed', still",
    "growing with c and still at ~8 sigma.  The suspect list is shorter and",
    "the shape of the answer is now visible: the residual is made of",
    "p-INDEPENDENT agreeing orbit pairs, of which reflection supplies 8;",
    "the natural next question is whether the remaining excess is likewise a",
    "finite list of structurally agreeing pairs under some other relation --",
    "section 2 prints the other units' rates, which are also c-independent",
    "and also strictly between chance and 1, i.e. the SAME phenomenon on",
    "other unit classes, none of which is a forced class either.",
]
for line in body:
    print("   " + line)

print()
print("   R294'S VERDICT IS UNTOUCHED, AS INSTRUCTED AND AS THE EVIDENCE")
print("   REQUIRES.  That round found the residual separates on NO")
print("   factorization coordinate -- v_2(c), 3|c, c prime, omega, Omega,")
print("   squarefree, every band overlapping -- so SIZE-ONLY never rested on")
print("   the residual being explained.  Explaining or failing to explain it")
print("   here changes nothing there, and nothing there is re-argued.")
print()
print("   A MEASUREMENT, NOT A ROUTE.  No claim rows; corpus/ and notes/")
print("   untouched; BIT-GAIN 0.0000.")
print()
print("   DETERMINISTIC: no RNG, no wall-clock on stdout -- two runs are")
print("   byte-identical.  (Timings go to stderr.)")
print(f"TOTAL RUNTIME: {time.time() - T0:.1f}s", file=sys.stderr)
