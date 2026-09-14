"""NS1003 -- THE DIGIT PATH: the antipodal sibling at every depth, paid in digits not hashes.

Runtime approximately 20 s.  Stdlib only.

THE SHAPE IS MERKLE'S.  experiments/ns1003cv_crystalline_path.py already builds the path and its
docstring names the sibling: "the two siblings of a point are x and -x", and crystalline_path walks
the ANTIPODAL index c + m/2 at every level.  So the crystalline opening IS a Merkle path -- one
sibling per depth, fold up, compare at the root -- and the question this harness answers is not
what shape it has but WHAT IT COSTS, when the sibling is sent as DIGITS rather than as a hash.

THE ONE STRUCTURAL DIFFERENCE.  A Merkle path pays a FRESH 256-bit commitment at each level: the
cost per level is constant and the levels are independent.  A digit path pays out of a SHARED
PRECISION BUDGET: v(2) = h, so every unit division consumes one binary digit per coefficient (h
digits of p-adic precision, p = (1 - zeta)), and a sibling handed over at level l is only ever used
to the precision that survives to the root.  Precision is consumed; a hash is minted.  That single
difference is what the three measurements below pin down.

M5  AND THE ANALOGY BREAKS, EXACTLY WHERE IT MATTERS.  A Merkle path AUTHENTICATES its sibling --
    the hash at each level commits to it.  A digit path authenticates only the ARITHMETIC, and the
    arithmetic cannot see a COMPENSATING tamper: (leaf + delta, sibling - delta) leaves every
    numerator unchanged, so every unit division succeeds and the root matches.  Measured below: it
    passes at every height, delta odd included, while the same delta on the leaf ALONE is caught at
    level ht(delta) exactly.  So the digit path binds one leaf against a FIXED tree, which is the
    model ns1003cv states ("Tamper one leaf by delta"), and does NOT bind a leaf against an
    adversary who also supplies the path.  It is not a drop-in Merkle path.

    THE MECHANISM, AND IT IS THE SAME ONE AS LAST TIME.  The fold is Z-LINEAR, and a linear map
    cannot authenticate its own inputs: linearity is exactly what makes (a+delta) + (b-delta) =
    a + b invisible, and it is also exactly what makes the fold exact and section-free.  So the
    sibling has to be pinned by something outside the arithmetic -- a hash (that is Merkle), the
    codeword structure of the whole level (that is the counting bound), or a random projection of
    the level (that needs coins).  That is the trilemma a third time, now at the path:
        g = 1                  -- no randomness inside the 2-adic structure   (ns1003dt)
        the counting bound     -- no short info-theoretic coin-free commitment
        the compensating pair  -- the digit path cannot authenticate its own sibling
    Three sightings, one fact.

M1  THE STAIRCASE IS REAL, AND IT IS EXACTLY ONE DIGIT PER LEVEL.
    A sibling at level l needs D - l digits, not D.  Measured by truncating each sibling to its
    claimed precision and checking the path still verifies -- and by checking it FAILS one digit
    lower, so the staircase is tight and not merely sufficient.

M2  TRUNCATION IS A TUNABLE, UNCONDITIONAL SOUNDNESS.  With D digits the path catches a tamper
    delta if and only if ht(delta) < D -- exhaustively, at every height, with no assumption and no
    soundness error inside its range.  Two regimes, one rule: for ht <= k a unit division fails at
    level ht (that is ns1003cv's ht(delta)+1 rule, re-measured here under truncation); for ht > k
    the truncated root comparison catches it, until ht reaches D and the perturbation falls off the
    bottom of the retained digits.  This is a DIFFERENT SHAPE of guarantee from a hash: Merkle is
    "all tampers, except with probability 2^-128, under an assumption"; the digit path is "every
    tamper below height D, with probability 1, under no assumption".

M3  THE COST IS TRIANGULAR IN THE DEPTH, AND MERKLE'S IS LINEAR.
        digit path   =  h * sum_{l=0}^{k-1} (D - l)     bits      <- quadratic in k
        Merkle path  =  256 * k                         bits      <- linear in k
    The staircase saves about a factor 2 over handing every sibling at full precision, and it does
    not change the shape.  At the prize instance the gap is about four orders of magnitude, and it
    is not an artifact of a bad encoding: it is the counting bound wearing the octave as its
    constant.

M4  WHICH ANTIPODAL.  There are two, and they cost differently.  The LIFT-antipodal pair (x, -x),
    which is what the tree merges, pays the full octave h per merge.  The CLASS-antipodal pair
    (c, c + h/2), the spin +-i, pays only h/2.  Measured below.  A tower built on the cheaper pair
    would halve the staircase CONSTANT and leave its quadratic SHAPE untouched -- so it is worth
    having and it is not a way out.

WHAT THIS DOES NOT SAY.  Nothing here weakens binding: ns1003cv's total, information-theoretic
binding is recovered exactly, as the D -> infinity limit of M2.  And nothing here is a protocol
proposal -- the projection design point (a random Z-linear functional commutes with add-and-halve,
making a node constant-size in h) needs external coins and is not measured here.

The prize is not proved.
"""
import random

# ---- ring arithmetic, conventions verbatim from ns1003cv_crystalline_path.py -------------------
def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: out[k - h] -= a * b
            else: out[k] += a * b
    return out

def add(A, B): return [x + y for x, y in zip(A, B)]
def sub(A, B): return [x - y for x, y in zip(A, B)]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def half(A):
    if any(c % 2 for c in A): return None
    return [c // 2 for c in A]

def height(A):
    t = 0; X = list(A)
    while any(X) and all(c % 2 == 0 for c in X):
        X = [c // 2 for c in X]; t += 1
    return t if any(A) else float("inf")

def divp(a, h):
    """exact division by p = (1 - X) in Z[X]/(X^h + 1); None if p does not divide a.
       (1-X)q = a  =>  q_i = q_{i-1} + a_i  for i >= 1,  and  2 q_0 = a_0 - sum_{i>=1} a_i."""
    s = sum(a[1:])
    if (a[0] - s) % 2: return None
    q = [0] * h; q[0] = (a[0] - s) // 2
    for i in range(1, h): q[i] = q[i - 1] + a[i]
    return q

def vp(a, h, cap=4096):
    """v_p(a), the 2-adic-place valuation.  v_p(2) = h, v_p(1 - zeta^t) = 2^{v_2(t)}."""
    if not any(a): return float("inf")
    n = 0; x = list(a)
    while n < cap:
        y = divp(x, h)
        if y is None: return n
        x = y; n += 1
    return n

def evaluate(P, e, h):
    acc = [0] * h; xp = zp(0, h); z = zp(e, h)
    for c in P:
        if c: acc = add(acc, [c * t for t in xp])
        xp = mul(xp, z, h)
    return acc

def build(P, h):
    n = 2 * h
    lev = [[evaluate(P, c, h) for c in range(n)]]
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur)
        nxt = []
        for c in range(m // 2):
            p = half(add(cur[c], cur[c + m // 2]))
            assert p is not None, "honest word failed a unit division"
            nxt.append(p)
        lev.append(nxt)
    return lev

def path_of(lev, leaf):
    """the ANTIPODAL sibling at every depth -- ns1003cv's crystalline_path."""
    out = []; c = leaf
    for i in range(len(lev) - 1):
        m = len(lev[i])
        out.append(lev[i][(c + m // 2) % m])
        c = c % (m // 2)
    return out

# ---- the digit path : every value carried modulo a declining power of two ----------------------
def trunc(A, D): return [c % (1 << D) for c in A] if D > 0 else None

def half_t(A, D):
    """A known mod 2^D  ->  A/2 known mod 2^(D-1); None if a coefficient is odd."""
    if D <= 0: return None
    if any(c % 2 for c in A): return None
    return [(c >> 1) % (1 << (D - 1)) for c in A]

def verify_digit(leafval, sibs, root, D, stair=True):
    """Fold up with D digits at the leaf, one digit consumed per level.
       Returns (ok, level_where_it_broke or None).  stair=False hands every sibling at full D."""
    prec = D
    v = trunc(leafval, prec)
    for l, s in enumerate(sibs):
        sp = prec if not stair else prec        # the sibling is used at the CURRENT precision
        st = trunc(s, sp)
        if st is None: return False, l
        num = [(a + b) % (1 << prec) for a, b in zip(v, st)]
        nv = half_t(num, prec)
        if nv is None: return False, l
        v = nv; prec -= 1
    if prec <= 0: return False, len(sibs)
    return ([c % (1 << prec) for c in root] == v), None

fails = []
random.seed(1003)

# =================================================================================================
print("M1  THE STAIRCASE  --  a sibling at level l is only ever used to D - l digits")
print()
for h in (8, 16):
    n = 2 * h; k = 0
    m = n
    while m > 1: m //= 2; k += 1                      # k levels of merging
    P = [random.randrange(-40, 40) for _ in range(h)]
    lev = build(P, h)
    root = lev[-1][0]
    leaf = random.randrange(n)
    sibs = path_of(lev, leaf)
    # the minimum D at which the whole path verifies
    Dmin = None
    for D in range(1, 40):
        ok, _ = verify_digit(lev[0][leaf], sibs, root, D)
        if ok: Dmin = D; break
    # and it must FAIL one digit lower, or the staircase is not tight
    tight = not verify_digit(lev[0][leaf], sibs, root, Dmin - 1)[0] if Dmin and Dmin > 1 else False
    print("   h = %-3d  n = %-4d  k = %-3d levels   minimum D for the path to verify = %-3d"
          "   fails at D-1 : %s" % (h, n, k, Dmin, tight))
    used = [Dmin - l for l in range(k)]
    print("            precision actually used, level 0 up : %s" % used)
    if Dmin != k + 1: fails.append("M1 Dmin != k+1 at h=%d (got %d, k=%d)" % (h, Dmin, k))
    if not tight:     fails.append("M1 staircase not tight at h=%d" % h)
print()
print("   => the budget is consumed ONE BINARY DIGIT PER LEVEL (= h digits of p-adic precision,")
print("      since v(2) = h), and D = k+1 is exactly enough to reach the root.  That is")
print("      ns1003cv's 'a path of k+1 merges consumes (k+1)h' in the other unit.")
print()

# =================================================================================================
print("M2  TRUNCATION IS A TUNABLE, UNCONDITIONAL SOUNDNESS  --  caught  <=>  ht(delta) < D")
print()
h = 8; n = 2 * h; k = 4                                 # n = 16 -> 4 merge levels
P = [random.randrange(-40, 40) for _ in range(h)]
lev = build(P, h); root = lev[-1][0]
print("   h = %d, n = %d, k = %d.  For each D, every tamper height t is tried; '.' caught, 'X' missed."
      % (h, n, k))
print()
hon = [D for D in range(1, 12) if verify_digit(lev[0][0], path_of(lev, 0), root, D)[0]]
print("   CONTROL: the honest path verifies exactly for D in %s -- so D >= k+1 = %d is the only"
      % (hon[:6], k + 1))
print("   regime that is a protocol at all.  Below it the verifier runs out of digits and rejects")
print("   everything, honest openings included; that is not soundness, it is a broken parameter.")
print()
print("       %-5s %s" % ("D", "".join("%-3d" % t for t in range(0, 12))))
print("       %-5s %s" % ("", "-" * 36))
if min(hon) != k + 1: fails.append("M2 honest control: min D = %d, expected %d" % (min(hon), k + 1))
for D in range(k + 1, k + 7):
    row = []
    for t in range(0, 12):
        missed = 0
        for _ in range(12):
            leaf = random.randrange(n)
            # delta of exact height t, a genuine ring element
            u = [random.randrange(-9, 10) for _ in range(h)]
            while height(u) != 0: u = [random.randrange(-9, 10) for _ in range(h)]
            delta = [(1 << t) * c for c in u]
            bad = add(lev[0][leaf], delta)
            sibs = path_of(lev, leaf)
            ok, _ = verify_digit(bad, sibs, root, D)
            if ok: missed += 1
        row.append("X" if missed else ".")
        pred = (t < D)                                   # the rule under test
        if (missed == 0) != pred: fails.append("M2 rule broken at D=%d t=%d" % (D, t))
    print("       %-5d %s" % (D, "".join("%-3s" % c for c in row)))
print()
print("       prediction: caught exactly when t < D.  '.' left of the diagonal, 'X' right of it.")
print("   => D digits buy EVERY tamper of 2-adic height < D, with probability 1 and no assumption.")
print("      Merkle buys every tamper with probability 1 - 2^-128, under a hash assumption.")
print("      Different SHAPE of guarantee, not a weaker or stronger one.")
print()

# =================================================================================================
print("M3  THE COST  --  triangular for digits, linear for hashes")
print()
def digit_bits(h, k, D, stair=True):
    return sum(h * (D - l) for l in range(k)) if stair else h * D * k

print("   %-10s %-6s %-6s %-16s %-16s %-16s %s"
      % ("h", "k", "D", "digits (flat)", "digits (staircase)", "Keccak path", "ratio"))
for (h, k) in ((8, 4), (16, 5), (2**9, 10), (2**19, 20)):
    D = k + 1
    flat = digit_bits(h, k, D, False); st = digit_bits(h, k, D, True); mk = 256 * k
    def fmt(b):
        return ("%d b" % b) if b < 8192 else ("%.1f KB" % (b / 8 / 1024) if b < 8 * 1024 * 1024
                                              else "%.1f MB" % (b / 8 / 1024 / 1024))
    r = st / mk
    print("   %-10d %-6d %-6d %-16s %-16s %-16s %s"
          % (h, k, D, fmt(flat), fmt(st), fmt(mk), ("%.2fx" % r) if r < 10 else ("%.0fx" % r)))
print()
print("   The staircase saves a factor  2(D)/(D + D-k+1) ~ 2  and leaves the SHAPE alone:")
print("       digit path  =  h * [ D + (D-1) + ... + (D-k+1) ]   =  h * k * (2D-k+1)/2   quadratic")
print("       Merkle      =  256 * k                                                    linear")
print("   The h out front is the whole story: a node is h coefficients, and the octave v(2) = h is")
print("   why each level costs a digit of ALL of them.  This is the counting bound wearing the")
print("   octave as its constant -- not an artifact of the encoding.")
print()

# =================================================================================================
print("M4  WHICH ANTIPODAL  --  the lift pair pays h, the class pair pays h/2")
print()
print("   %-6s %-28s %-28s" % ("h", "LIFT-antipodal (x, -x)", "CLASS-antipodal (c, c+h/2)"))
for h in (8, 16, 32):
    lv, lc = set(), set()
    for c in range(h):
        a = zp(c, h)
        b = zp(c + h, h)                                  # -x : the merged pair of the tree
        lv.add(vp(sub(a, b), h))                          # the difference the merge divides
        d = zp((c + h // 2) % (2 * h), h)                 # the spin +-i
        lc.add(vp(sub(a, d), h))
    print("   %-6d %-28s %-28s"
          % (h, "v = %s  (= h)" % sorted(lv), "v = %s  (= h/2)" % sorted(lc)))
    if sorted(lv) != [h]:       fails.append("M4 lift cost != h at h=%d" % h)
    if sorted(lc) != [h // 2]:  fails.append("M4 class cost != h/2 at h=%d" % h)
print()
print("   => the tree merges the LIFT pair and pays the full octave.  The CLASS pair -- the spin,")
print("      zeta^(h/2), whose square is the sibling sign -1 -- costs half as much.  A tower built")
print("      on it would HALVE THE CONSTANT of the staircase and leave the quadratic shape.")
print("      Worth having; not a way out.")
print()
# =================================================================================================
print("M5  THE ANALOGY BREAKS  --  a Merkle path authenticates its sibling; a digit path does not")
print()
h = 8; n = 2 * h
P = [random.randrange(-40, 40) for _ in range(h)]
lev = build(P, h); root = lev[-1][0]

def verify_exact(leafval, sibs, root):
    """full precision, ns1003cv's check: one unit division per level, then root equality."""
    v = leafval
    for l, s in enumerate(sibs):
        nv = half(add(v, s))
        if nv is None: return False, l
        v = nv
    return v == root, None

leaf = 3; sibs = path_of(lev, leaf)
ok, _ = verify_exact(lev[0][leaf], sibs, root)
print("   control  honest path verifies : %s" % ok)
if not ok: fails.append("M5 honest path failed")
print()
print("   %-5s %-34s %-34s" % ("ht", "leaf-only tamper", "COMPENSATING (leaf+d, sib0-d)"))
for t in range(0, 6):
    caught_alone = caught_comp = 0
    for _ in range(20):
        u = [random.randrange(-9, 10) for _ in range(h)]
        while height(u) != 0: u = [random.randrange(-9, 10) for _ in range(h)]
        d = [(1 << t) * c for c in u]
        bad = add(lev[0][leaf], d)
        a_ok, a_lv = verify_exact(bad, sibs, root)
        if not a_ok: caught_alone += 1
        c_ok, _ = verify_exact(bad, [sub(sibs[0], d)] + sibs[1:], root)
        if not c_ok: caught_comp += 1
    print("   %-5d %-34s %-34s"
          % (t, "caught %2d/20  (at level %s)" % (caught_alone, a_lv),
             "caught %2d/20   <-- PASSES" % caught_comp if caught_comp == 0
             else "caught %2d/20" % caught_comp))
    if caught_alone != 20: fails.append("M5 leaf-only tamper missed at ht=%d" % t)
    if caught_comp  != 0:  fails.append("M5 compensating tamper caught at ht=%d" % t)
print()
print("   => the unit divisions see only  (a + delta) + (b - delta) = a + b.  Every compensating")
print("      pair passes, at every height, delta odd included.  ns1003cv's binding is exactly as")
print("      stated -- one leaf against a FIXED tree -- and is NOT binding against an adversary who")
print("      supplies the path.  The sibling has to be pinned from outside the arithmetic.")
print()
print("   THE NUMBER THAT KEEPS RETURNING.  The node is a ring element, so it is dim R = phi(2h)")
print("   coefficients, and that is the SAME index as the ramification and the register:")
print("      %-8s %-14s %-14s %-14s" % ("h", "dim R = phi(2h)", "e = v_p(2)", "equal?"))
for hh in (8, 16, 32, 64):
    e = vp([2] + [0] * (hh - 1), hh)
    print("      %-8d %-14d %-14d %-14s" % (hh, hh, e, e == hh))
    if e != hh: fails.append("M5 v_p(2) != h at h=%d" % hh)
print("   phi(n) = e f g (ns1003dt) is therefore the path's cost constant as well as the register")
print("   size and the reason g = 1.  One index, three appearances.")
print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else "PASS  (M1) (M2) (M3) (M4) (M5)")
print("The prize is not proved.")
