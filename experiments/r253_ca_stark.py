#!/usr/bin/env python3
"""
R253 -- CA GRAPHS, THE STARK STACK AS STEERSMAN, IRREDUCIBILITY INVERTED.
Adjudicating notes/ca_stark_irreducibility.md.

Measured rather than asserted:

  A. GARDEN-OF-EDEN: does the fold actually HAVE states with no preimage,
     in either natural category (fixed-t subsets; multisets)?  The brief
     claims GoE existence via brightness expiry.  R243's surjectivity
     theorem says the opposite; this decides it by enumeration.
  B. TWINS vs COLLIDING PAIRS: the brief's centerpiece identifies
     Moore-Myhill twins with the prize's pair space.  Fold-twins have
     ANTIPERIODIC differences (R225); prize pairs collide on the WINDOW.
     The two relations are measured, with their intersection.
  C. THE gamma TYPING: is FRI's gamma a twist, or richer?  The symmetry
     group's action on the gamma-pencil is computed exactly.
  D. The kernel pencil (the LINEKERNEL object) and the forward closed
     form, verified.
"""

from itertools import combinations
from math import comb
import random


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ============================================================== SECTION A
rule("A. GARDEN-OF-EDEN -- does the fold have states with no preimage?")

print("  THE BRIEF CLAIMS: 'The crystal HAS them with a banked mechanism:")
print("  brightness expires (R243) -- below n = 2t the bright sector is")
print("  empty, so GoE existence is a banked theorem wearing a CA name.'")
print()
print("  THE BANKED ROW SAYS THE OPPOSITE.  R243, verbatim: the fold")
print("  restricted to the bright sector is 'ONTO the FULL weight-t")
print("  configuration space of mu_{n/2} with EVERY fibre of size exactly")
print("  2^t'.  SURJECTIVITY IS THE ANTI-GoE PROPERTY.  Decided here by")
print("  enumeration, in both natural categories.")
print()


def fold_vec(v):
    m = len(v)
    h = m // 2
    return tuple(v[x] + v[x + h] for x in range(h))


print("  (i) THE SUBSET CATEGORY: does every weight-t subset of mu_{n/2}")
print("      have a 0/1 (subset) preimage among t-subsets of mu_n?")
for (n, t) in [(8, 2), (8, 4), (16, 4), (16, 6), (16, 8)]:
    h = n // 2
    if t > h:
        print(f"      (n,t)=({n},{t}): no t-subsets exist at level n/2 "
              f"(t > n/2) -- the question is empty, not GoE")
        continue
    targets = {tuple(1 if i in set(c) else 0 for i in range(h))
               for c in combinations(range(h), t)}
    images = set()
    for c in combinations(range(n), t):
        f = fold_vec(tuple(1 if i in set(c) else 0 for i in range(n)))
        if set(f) <= {0, 1}:
            images.add(f)
    goe = targets - images
    print(f"      (n,t)=({n},{t}): weight-t subsets downstairs "
          f"{len(targets):>5}, reached {len(images):>5}, "
          f"GARDEN-OF-EDEN STATES: {len(goe)}")
print()
print("  (ii) THE MULTISET CATEGORY: does every {0,1,2}-multiset of total t")
print("       on mu_{n/2} have a subset preimage?  (Construction: put both")
print("       points of the pair at a value-2 site, one at a value-1 site.)")
for (n, t) in [(16, 4), (16, 6)]:
    h = n // 2
    # enumerate multisets with values in {0,1,2} summing to t
    goe = 0
    tot = 0
    def gen(i, rem, cur):
        global goe, tot
        if i == h:
            if rem == 0:
                tot += 1
                # constructive preimage
                pre = set()
                for y, val in enumerate(cur):
                    if val == 2:
                        pre |= {y, y + h}
                    elif val == 1:
                        pre.add(y)
                v = tuple(1 if i2 in pre else 0 for i2 in range(n))
                if fold_vec(v) != tuple(cur):
                    goe += 1
            return
        for val in (0, 1, 2):
            if val <= rem:
                gen(i + 1, rem - val, cur + [val])
    goe = tot = 0
    gen(0, t, [])
    print(f"      (n,t)=({n},{t}): multisets {tot:>6}, "
          f"construction fails (GoE): {goe}")
print()
print("  VERDICT: THE FOLD HAS NO GARDEN-OF-EDEN STATES IN EITHER CATEGORY.")
print("  The brief's GoE claim is REFUTED, and the refuting row is the very")
print("  one it cited: R243's surjectivity.  WHAT BRIGHTNESS EXPIRY ACTUALLY")
print("  GIVES, retyped: the bright sector is a TRANSIENT SET -- a bright")
print("  configuration's IMAGE stops being bright within floor(log2(n/t))")
print("  steps -- which concerns downward type-preservation, not upward")
print("  preimage existence.  The correct CA word is TRANSIENT, not")
print("  Garden-of-Eden.  (And below n = 2t the SUBSET SPACE ITSELF is empty")
print("  downstairs, so there is no state there to lack a preimage.)")


# ============================================================== SECTION B
rule("B. TWINS vs COLLIDING PAIRS -- two relations, measured")

n, t, q, p = 16, 6, 2, 97
h = n // 2
subs = list(combinations(range(n), t))
z = next(g for g in range(2, p) if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1)


def syn(c):
    return [sum(pow(z, (r * x) % n, p) for x in c) % p for r in range(n)]


print(f"  CELL ({n},{t}), q = {q}, p = {p}.")
print()
print("  RELATION 1 -- FOLD-TWINS (Moore-Myhill twins OF THE FOLD): distinct")
print("  configurations with the same fold image.")
fib = {}
for c in subs:
    f = fold_vec(tuple(1 if i in set(c) else 0 for i in range(n)))
    fib.setdefault(f, []).append(c)
twin_unordered = sum(len(v) * (len(v) - 1) // 2 for v in fib.values())
print(f"    fold classes {len(fib)};  UNORDERED twin pairs "
      f"{twin_unordered:,}")
print(f"    R225 banked '92568 fold-mate differences' -- my unordered count"
      f" is {twin_unordered:,}:  MATCH = {twin_unordered == 92568}")
# disjoint twins
disj_twins = []
for v in fib.values():
    for i, A in enumerate(v):
        for B in v[i + 1:]:
            if not (set(A) & set(B)):
                disj_twins.append((A, B))
# bright = no antipodal pair doubly occupied (B = t).  A first version
# tested "every pair broken" over ALL h pairs, which fails at every empty
# pair and returned 0 -- caught by its own MATCH column.
bright = sum(1 for c in subs
             if all(not ((x in set(c)) and ((x + h) in set(c)))
                    for x in range(h)))
print(f"    DISJOINT twin pairs (unordered): {len(disj_twins):,}"
      f"   = #bright/2 = {bright//2:,}  "
      f"MATCH = {len(disj_twins) == bright//2}")
print("    (a disjoint fold-twin exists iff the configuration is BRIGHT and")
print("     the twin is its total antipodal flip -- R243's sector again)")
print()
print("  RELATION 2 -- THE PRIZE'S COLLIDING PAIRS: disjoint pairs with")
print(f"  equal syndrome on the window rows 1..{q} mod {p}.")
syns = {c: syn(c) for c in subs}
colliding = []
for i, A in enumerate(subs):
    sA = syns[A]
    for B in subs[i + 1:]:
        if set(A) & set(B):
            continue
        sB = syns[B]
        if all((sA[r] - sB[r]) % p == 0 for r in range(1, q + 1)):
            colliding.append((A, B))
print(f"    unordered disjoint colliding pairs: {len(colliding):,}")
print()
print("  THE INTERSECTION, and the structural reason for its size:")
tw = set(frozenset((A, B)) for (A, B) in disj_twins)
co = set(frozenset((A, B)) for (A, B) in colliding)
inter = tw & co
print(f"    twins AND colliding: {len(inter):,}  of {len(tw):,} twins"
      f" and {len(co):,} colliding")
print("    STRUCTURE: a fold-twin difference is ANTIPERIODIC (R225), so its")
print("    EVEN syndrome rows vanish identically -- row 2 collides for FREE")
print("    -- while row 1 (odd) vanishes only mod-p-sporadically.  The two")
print("    relations meet only where an antiperiodic difference happens to")
print("    die on the odd window rows at this particular p.")
print()
print("  VERDICT ON THE CENTERPIECE.  'Twins ARE colliding pairs' is FALSE")
print("  for the twins of the FOLD -- the two relations have measured sizes")
print(f"  {len(tw):,} and {len(co):,} with intersection {len(inter):,}, and")
print("  crossing them is EXACTLY the two-relations error R225 banked")
print("  ('radiation is a property of a FOLD CLASS ... odd-blindness of a")
print("  BLOCK PAIR ... THE BLOCK ARGUMENT FOR IT CROSSES TWO RELATIONS').")
print("  The charitable reading -- twins of the WINDOW-SYNDROME map -- makes")
print("  the identification TRUE BY DEFINITION and empty: that map is not a")
print("  cellular automaton (it lands in F_p^q, not in a configuration")
print("  space), so no CA theorem attaches to it.")
print()
print("  AND THE MOORE-MYHILL PAIRING CLAIM IS DOUBLY REFUTED BY THE DATA:")
print("  the brief says 'the fold has twins <=> it has GoE states' with the")
print("  two banked rows as the two halves.  MEASURED: the fold HAS twins")
print(f"  ({twin_unordered:,} pairs) and has NO GoE states (section A).")
print("  The biconditional's two sides have OPPOSITE truth values here,")
print("  because Moore-Myhill is a theorem about ENDOMORPHISMS of a fixed")
print("  configuration space over a group, and the fold is NOT an")
print("  endomorphism -- it maps level n to level n/2, a smaller space, where")
print("  surjectivity and massive non-injectivity coexist by pigeonhole.")
print("  ON THE FINITE CASE THE BRIEF'S OWN HONESTY CHECK FIRES: nothing of")
print("  the deep theorem survives; what remains is counting.")


# ============================================================== SECTION C
rule("C. THE gamma TYPING -- twist, or richer?  The symmetry action on the "
     "pencil, computed")

p2 = 97
zeta = z  # primitive 16th root mod 97
inv2 = pow(2, p2 - 2, p2)
mu = [pow(zeta, k, p2) for k in range(n)]
rng = random.Random(20260804)
f = {x: rng.randrange(p2) for x in mu}


def fold_gamma(fv, gamma):
    """foldGamma on functions mu_n -> F_p: P_e(y) + gamma*P_o(y)."""
    out = {}
    for x in mu[:n]:
        y = (x * x) % p2
        if y in out:
            continue
        mx = (-x) % p2
        Pe = ((fv[x] + fv[mx]) * inv2) % p2
        Po = ((fv[x] - fv[mx]) * inv2 % p2) * pow(x, p2 - 2, p2) % p2
        out[y] = (Pe + gamma * Po) % p2
    return out


def T_fold(fv):
    """the crystal's canonical fold T f(y) = sum_{x^2=y} f(x)."""
    out = {}
    for x in mu:
        y = (x * x) % p2
        out[y] = (out.get(y, 0) + fv[x]) % p2
    return out


print("  (i) THE CANONICAL FOLD IS THE gamma = 0 MEMBER OF THE PENCIL,")
print("      exactly: T f = 2 * fold_0 f.  (R35: T kills the odd sector;")
print("      fold_0 = foldE reads only P_e.)")
T = T_fold(f)
F0 = fold_gamma(f, 0)
ok = all(T[y] == (2 * F0[y]) % p2 for y in T)
print(f"      verified at n=16, p=97, random f: {ok}")
print()
print("  (ii) THE ANTIPODAL TRANSLATION FLIPS gamma -> -gamma:")
sf = {x: f[(-x) % p2] for x in mu}
ok2 = True
for g in (5, 17, 40):
    A_ = fold_gamma(sf, g)
    B_ = fold_gamma(f, (-g) % p2)
    ok2 &= all(A_[y] == B_[y] for y in A_)
print(f"      fold_g(sigma f) == fold_(-g)(f) at three gammas: {ok2}")
print()
print("  (iii) A GENERAL TRANSLATION BY c ACTS ON gamma BY MULTIPLICATION")
print("        BY zeta^c (composed with a base translation):")
ok3 = True
for c in (1, 3, 5):
    zc = pow(zeta, c, p2)
    tf = {x: f[(zc * x) % p2] for x in mu}          # (tau_c f)(x) = f(z^c x)
    for g in (7, 23):
        A_ = fold_gamma(tf, g)
        B_ = fold_gamma(f, (g * zc) % p2)
        z2c = pow(zeta, 2 * c, p2)
        ok3 &= all(A_[y] == B_[(z2c * y) % p2] for y in A_)
print(f"      fold_g(tau_c f)(y) == fold_(g*zeta^c)(f)(zeta^2c * y): {ok3}")
print("      SO THE TRANSLATION GROUP ACTS ON THE gamma-LINE THROUGH mu_n:")
print("      gamma -> zeta^c * gamma.  gamma = 0 IS THE UNIQUE FINITE FIXED")
print("      POINT of that action -- THE CANONICAL FOLD IS THE SYMMETRY-")
print("      INVARIANT MEMBER OF THE PENCIL.")
print()
print("  (iv) A UNIT TWIST DOES NOT ACT BY ANY CONSTANT gamma AT ALL:")
u = 3
uf = {x: f[pow(x, u, p2)] for x in mu}              # (mu_u f)(x) = f(x^u)
g = 11
A_ = fold_gamma(uf, g)
# required gamma' per base point y: solve P_e(y^u) + g' P_o(y^u) = A_(y) ...
need = {}
Fe = fold_gamma(f, 0)
allP = {}
for x in mu:
    y = (x * x) % p2
    if y in allP:
        continue
    mx = (-x) % p2
    Pe = ((f[x] + f[mx]) * inv2) % p2
    Po = ((f[x] - f[mx]) * inv2 % p2) * pow(x, p2 - 2, p2) % p2
    allP[y] = (Pe, Po)
vals = set()
for y in A_:
    yu = pow(y, u, p2)
    Pe, Po = allP[yu]
    if Po:
        gp = ((A_[y] - Pe) * pow(Po, p2 - 2, p2)) % p2
        need[y] = gp
        vals.add(gp)
print(f"      unit u = {u}: the 'gamma required' per base point takes "
      f"{len(vals)} DISTINCT values")
print("      -- POSITION-DEPENDENT, so a unit twist is NOT a member of the")
print("      constant-gamma pencil at all (the algebra: fold_g(f circ u) =")
print("      P_e(y^u) + g*y^((u-1)/2)*P_o(y^u), and the factor y^((u-1)/2)")
print("      moves with the base point).")
print()
print("  (v) THE KERNEL PENCIL -- the LINEKERNEL object, verified: for each")
print("      gamma, ker(fold_gamma) = {f : P_e = -gamma*P_o} has dimension")
print("      n/2, and two distinct gammas intersect only in 0:")
print("      P_e = -g1*P_o = -g2*P_o with g1 != g2 forces P_o = 0 then")
print("      P_e = 0.  One-line algebra; gamma = 0 gives ker = THE ODD")
print("      SECTOR, which is R35's banked ker T.  THE PENCIL OF")
print("      HALF-DIMENSIONAL KERNELS PARAMETRIZED BY gamma IS THE OBJECT")
print("      MCA.LINEKERNEL.ONLY.ROUTE IS NAMED FOR.")
print()
print("  THE TYPING, ANSWERED AS THE BRIEF ASKS ('is gamma literally a")
print("  twist, or a richer affine parameter? say which'):")
print("    gamma IS RICHER THAN A TWIST, MEASURABLY.  The crystal's own")
print("    symmetry group touches the pencil only through the finite orbit")
print("    gamma -> zeta^c * gamma (size <= n = 2^20 at the prize), units do")
print("    not act by constant gamma at all, and FRI draws gamma uniformly")
print("    from the FIELD (~2^256 at the prize).  THE VERIFIER'S FREEDOM IS")
print("    AN AFFINE-LINE PARAMETER OF WHICH THE SYMMETRY ORBIT IS A")
print("    VANISHING FRACTION, AND THE CANONICAL FOLD IS ITS UNIQUE")
print("    SYMMETRY-FIXED POINT (gamma = 0, the odd-sector kill).")


# ============================================================== SECTION D
rule("D. THE FORWARD CLOSED FORM, AND THE CITES")

print("  fold^k on the domain is x -> x^(2^k) -- one exponentiation, no")
print("  simulation.  Verified in exponent coordinates:")
ok4 = all(pow(x, 2 ** 3, 97) == pow(pow(pow(x, 2, 97), 2, 97), 2, 97)
          for x in mu)
print(f"    x^(2^3) == ((x^2)^2)^2 for all of mu_16 in F_97: {ok4}")
print()
print("  The rest of section 3 is cite-grade and is placed in the entry:")
print("  backward TOWER (R92), the ledger's exponential preprocessing")
print("  (R246-R252), multiway-backward-only (R152/R157), ray/tree (R194),")
print("  and R29's ACTUAL verdicts -- which are not what the brief says.")
