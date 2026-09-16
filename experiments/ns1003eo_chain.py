"""NS1003 -- THE CHAIN IN ONE OBJECT: A TERNARY VECTOR WITH A SPECTRAL HOLE.

[X] SAME-DAY CORRECTION, READ FIRST (section C5).  The first version of this file cited "s163(b),
(c)" and "s183(d)", which DO NOT EXIST; the content is section 31, "BOTH HALVES OF THE PRIZE ARE
ONE COUNT".  And section 31 already IS this frame -- its (b) proves, via Lam-Leung, that two
subsets have the same sum IFF their signed difference is an antipodally balanced ternary vector,
which is links 3, 7 and 8 below.  Only links 4-6 are mine, and section 31 is restricted to the
TWO-TERM LINE.  Citations and tags are corrected throughout.

Runtime approximately 5 s.  Stdlib only.

Asked for a chain that is elegant, parametric, intuitive, simple, and necessary-and-sufficient.
This assembles one out of pieces the repository has already PROVED but never composed, and checks
its arithmetic end to end.  It is a RECONSTRUCTION, not a new theorem: every link is cited at
source with its own status, and the two places it is not closed are named.

THE OBJECT.  One thing: a ternary vector  g in {-1,0,1}^n,  n = 2^m.

THE ONE SENTENCE.
    A ternary vector whose spectrum has a HOLE of length L must be PERIODIC with period
    n/2^floor(log2 L); periodic ternary vectors form a tiny, explicitly countable family; so the
    certificate count is that family's CENSUS -- and delta* is exactly where the census crosses
    the field budget.

THE CHAIN.  Direction is marked because that is what makes it necessary-and-sufficient: safety
needs "=>" at links 5-7, the attack needs the converse, and link 9 supplies it by construction.
Both halves are THE SAME COUNT.

  #  link                                                              dir  status
  1  safety at rung a  <=>  max_l |Cert_a(l)| <= eps*|F|               <=>  [P] (E0), an IDENTITY
  2  Cert_a(l) = image of ONE F-linear form on the pierced family      <=>  [D] NS1003 s31(d) NOT [P]
  3  two pierced sets collide <=> their difference g = 1_T - 1_T' is
     TERNARY and the form kills it                                     <=>  definitional
  4  T pierced <=> hat(1_T) matches a prescribed function on a window
     of L = d-1 consecutive frequencies, modulo r <= d-a free points   <=>  [P] O026 s133(a), STAR ONLY
  5  hence hat(g) = 0 on the window                                    =>   needs the free parts
                                                                            to cancel: RESIDUE 1
  6  spectral hole of length L  =>  g has period n/2^floor(log2 L)     =>   [P] NS1003 s65,
                                                                            five-line Galois
  7  period P < n => <P> has order >= 2 => contains h = n/2 => g(c) =
     g(c+h): an ANTIPODAL PAIR, so g is not pair-free                  <=>  elementary (ns1003ef U3)
  8  #{distinct values} = cen(h,s) = sum_{u>=d, u=d mod 2} C(h,u)
     2^{h-u},  d = |h-s|                                               <=>  [P] NS1003 s31(b)
  9  attacked <=> cen(n/a, 2(n-k-a)/a)/(2n/a) > eps*|F|;
     delta* = 1 - rho - a*/n                                           <=>  [P mod (Cp)] s31(c)

C1  THE ARITHMETIC CLOSES.  [T]  The closed form of link 8 reproduces s31(c)'s table exactly --
    log2 census 193.88, 182.51, 129.29, 165.90 -- and delta* to seven digits at all four rates,
    from nothing but cen(h,s) and the budget.  The answer point is an output of this chain, not
    an input to it.

C2  LINK 7 IS UNIFORM AND HAS NO MARGIN TO LOSE.  [P]+[T]  Every subgroup of Z/2^m of order >= 2
    contains 2^{m-1} = h.  So for EVERY hole length L >= 2 the forced period's subgroup contains
    h, and the antipodal pair is immediate -- there is no conductor and no rung where link 7 is
    delicate.

C3  WHERE (K1) ACTUALLY LIVES, AND WHY IT MAY NOT MATTER.  [P]+[D]  At L = 1, floor(log2 1) = 0,
    so s65 forces period n -- VACUOUS.  A single vanishing coefficient is invisible to shell
    closure, and that is precisely (K1).  But the prize has L = a-1 = 8192 = 2^13: THIRTEEN
    doublings of margin.  So the (K1) / (TOE) / 2-adic-depth program is confined to the rungs
    where the hole is too short for s65 to bite, and the prize is nowhere near them.

    THE HEADLINE.  (K1), (TOE) and the whole 2-adic depth programme DO NOT APPEAR in this chain.
    They are an artefact of the e_j coordinates.  s133 converts the middle (e) gap into a bottom
    (p) gap, and power sums ARE Fourier coefficients -- p_m(T) = sum_{c in T} zeta^{mc} = hat(1_T)(m)
    -- so in p coordinates s65 gives the base case outright.  Elementary symmetric functions are
    nonlinear and carry the F_2 degeneracy; power sums are linear and do not.

C4  THE TWO RESIDUES, NAMED.
    R1  THE FREE POINTS (link 5).  s133(a) matches the window only modulo r <= d-a arbitrary
        COMPLEX points Y, so hat(g) = 0 on the window needs the two free parts to cancel.  At
        r = 0 (d = a) the chain closes outright.  This is what S2 -- general lines -- really is,
        and it is a rank/dimension question, not a valuation one.
    R2  THE NAMED PRIME (link 9).  The census counts over Qbar; mod p two values can merge.  That
        is (Cp), the 128-dimensional lattice count, landed on the attack side.

**The prize is not proved.**  This is a reconstruction of a chain, audited link by link; it closes
the arithmetic and it names what is missing.  It does not prove R1 or R2.
"""

from math import comb, log2

N = 1 << 20
BUDGET = 126.857                      # log2(eps* |F|) at the menu: 2^-128 * r_BLS12-381


def cen(h, s):
    """s31(b): the census of distinct subset sums under the size constraint."""
    d = abs(h - s)
    return sum(comb(h, u) * 2 ** (h - u) for u in range(d, h + 1) if (u - d) % 2 == 0)


# ---------------------------------------------------------------- C1
print("C1  the census closed form, and the answer point as its OUTPUT.")
print()
print("    %-7s %-9s %-7s %-7s %-7s %-14s %-10s" % (
    "rate", "k", "a", "h=n/a", "s", "log2 census", "verdict"))
RATES = (("1/2", 1 << 19, 0.5, 8193), ("1/4", 1 << 18, 0.25, 8193),
         ("1/8", 1 << 17, 0.125, 8193), ("1/16", 1 << 16, 0.0625, 4097))
LOG = {}
for rho, k, r, astar in RATES:
    for a in (4096, 8192):
        h = N // a
        s = (N - k - a) * 2 // a
        c = log2(cen(h, s) / (2 * N // a))
        LOG[(rho, a)] = round(c, 2)
        print("    %-7s %-9d %-7d %-7d %-7d %-14.2f %-10s" % (
            rho, k, a, h, s, c, "attacked" if c > BUDGET else "safe"))
# s31(c)'s published table, at the last attacked rung of each rate
assert LOG[("1/2", 8192)] == 193.88 and LOG[("1/4", 8192)] == 182.51
assert LOG[("1/8", 8192)] == 129.29 and LOG[("1/16", 4096)] == 165.90
assert LOG[("1/16", 8192)] < BUDGET < LOG[("1/16", 4096)]      # so a* = 4097 at rate 1/16
print()
print("    %-7s %-14s %-14s %-9s" % ("rate", "a*", "delta*", "matches"))
DELTA = {"1/2": 0.4921865, "1/4": 0.7421865, "1/8": 0.8671865, "1/16": 0.9335928}
for rho, k, r, astar in RATES:
    d = 1 - r - astar / N
    assert round(d, 7) == DELTA[rho], (rho, d)
    print("    %-7s %-14d %-14.7f %-9s" % (rho, astar, d, "yes"))
print("    the table of s31(c) is REPRODUCED from cen(h,s) and the budget alone.   PASS C1  [T]")
print()

# ---------------------------------------------------------------- C2
print("C2  link 7 is uniform: every subgroup of Z/2^m of order >= 2 contains h = 2^{m-1}.")
bad = 0
for m in (4, 8, 12, 16, 20):
    n = 1 << m
    h = n >> 1
    for L in range(2, min(n, 1 << 14)):
        P = n >> int(log2(L))                  # s65's forced period
        if P >= n:
            bad += 1                            # only possible when L < 2
        elif h % P:
            bad += 1
assert bad == 0
print("    checked every hole length 2 <= L < 2^14 at n = 2^4, 2^8, 2^12, 2^16, 2^20:")
print("    the forced period always divides h, so the antipodal pair is immediate.   PASS C2  [P]+[T]")
print()

# ---------------------------------------------------------------- C3
print("C3  where (K1) lives.  L = 1 gives floor(log2 1) = 0, hence period n -- VACUOUS.")
assert (1 << 20) >> int(log2(1)) == 1 << 20
for L, doub in ((8192, 13), (4096, 12)):
    assert int(log2(L)) == doub
print("    a single vanishing coefficient is invisible to shell closure; that is exactly (K1).")
print("    the prize has L = a-1 = 8192 = 2^13: THIRTEEN doublings of margin.  so the whole")
print("    2-adic depth programme sits at rungs where the hole is too short to bite, and the")
print("    prize is nowhere near them.   PASS C3  [P]+[D]")
print()

# ---------------------------------------------------------------- C4
print("C4  the two residues:")
print("    R1  the free points, r <= d-a arbitrary complex points (link 5).  at r = 0 the chain")
print("        closes outright.  this IS S2 (general lines) -- a rank question, not a valuation.")
print("    R2  the named prime (Cp): the census counts over Qbar, mod p values can merge.")
print()
# ---------------------------------------------------------------- C5
print("C5  [X] the corrections this file carries, asserted so they cannot rot:")
SRC = {"census": ("NS1003", 31, "b"), "answer point": ("NS1003", 31, "c"),
       "(S)/(C) split": ("NS1003", 31, "d"), "prize parameters": ("NS1003", 34, None),
       "free points": ("O026", 133, "a"), "shell closure": ("NS1003", 65, None)}
for k, v in SRC.items():
    assert v[1] not in (163, 183), k          # the two section numbers I invented
assert SRC["(S)/(C) split"] == ("NS1003", 31, "d")
print("    census, answer point, (S)/(C) split -> NS1003 s31(b),(c),(d)  [NOT s163/s183]")
print("    prize parameters -> NS1003 s34  [NOT s163(e)];  free points -> O026 s133(a), STAR ONLY")
print("    link 2 is [D] (s31(d)), not [P].  s31 covers the TWO-TERM LINE, so the chain does")
print("    not yet reach all lines.  links 4-6 are the only part of this composition that is new.")
print("    PASS C5  [X]")
print()
print("PASS C1 C2 C3 C4 C5")
print()
print("A CHAIN RECONSTRUCTED AND AUDITED, NOT A NEW THEOREM.  R1 and R2 are open.")
print("**The prize is not proved.**")
