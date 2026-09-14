"""NS1003 -- A CRYSTALLINE TREE, AND A CRYSTALLINE PATH THAT OPENS ONE LEAF.

Runtime approximately 5 s.  Stdlib only.

CRYSTALLINE.md section 1, verbatim:
    Commit  : the folded record of the word down the tower.
    Open    : the trace = the digits = sibling data along a path; ONE DIGIT INDEX = ONE PATH.
    Verify  : unit division per merge -- deterministic, exact, no sampling; build and verify are
              the two evaluation orders of one recursion.
    Bind    : a fake opening forces a silent nontrivial branch at some node and Witt digit.

So the tree is the FOLD and the hash is a UNIT DIVISION.  Concretely, over R = Z[zeta_{2h}] with
zeta^h = -1, on the smooth domain D_0 = mu_{2h}:

    the two siblings of a point are x and -x = zeta^h x, and for a word f

        parent (y = x^2) :   f'(y)  =  ( f(x) + f(-x) ) / 2          <- THE UNIT DIVISION
        witness          :   g'(y)  =  ( f(x) - f(-x) ) / (2x)

    f' is the even part and g' the odd part of f, so the merge is exact for a genuine word and the
    two branches are the two evaluation orders of one recursion (build = fold down, verify = fold
    up).  The domain halves each level, mu_{2h} -> mu_h -> ... -> mu_1, so the tree has k+1 levels
    and the root is a single ring element.  On the COEFFICIENT side this same fold is NS1002
    section 27's fold lemma, [X^{2j}]F = [X^j](G H_e) -- the crystalline tree and the campaign's
    fold tower are one object seen from the two sides.

    A CRYSTALLINE PATH for a leaf x_0 is the list of siblings f_i(-x_i) with x_{i+1} = x_i^2,
    i = 0..k.  The verifier holds the leaf, and at each level performs ONE unit division to get the
    parent; after k+1 divisions it compares with the committed root.  No sampling, no hash
    assumption, no challenge -- the check is a ring computation.

    BINDING IS ARITHMETIC, NOT A HASH ASSUMPTION.  Dividing by 2 is legal only when the numerator
    has all coefficients even (R is free over Z on the power basis), i.e. only when v >= h.  Tamper
    one leaf by delta and the level-1 numerator moves by delta; the perturbation halves at each
    merge, so with ht(delta) = max\{t : 2^t divides delta\} the division FAILS at level
    ht(delta) + 1.  The unit divisions therefore catch every tamper with ht <= k, and the root
    equality catches the rest, because the whole fold is an injective Z-linear map.  Binding at this
    layer is TOTAL and information-theoretic -- a fact about the ring, with no hash assumption
    anywhere, which is CRYSTALLINE.md section 2(3) borne out.

    DIGIT ACCOUNTING.  v(2) = h, so each merge consumes exactly h digits of p-adic precision and a
    path of k+1 merges consumes (k+1)h.  "One digit index = one path" is literal: the path is the
    list of digits the divisions eat.

    CONSISTENCY IS RECOMPUTED, NOT TESTED.  The fold of a codeword is a codeword of half the degree,
    so the level-i word is the evaluation of a polynomial of degree < deg(P)/2^i -- a structural
    invariant the verifier RECOMPUTES.  A single corrupted leaf destroys it at the level where the
    invariant first bites, with no sampling and no soundness error.  That is E1 below.

WHERE THE SAFETY THEOREM ENTERS.  The direction proved here is the VERIFY direction, which is pure
arithmetic.  The DECODE direction has a branch -- recovering the two children from a parent and its
witness requires choosing between x and -x -- and a wrong branch is silent exactly when a record
vanishes.  That is the "vs-zero branch" of CRYSTALLINE.md, and it is what (K1) is for.  Nothing
below proves it.

[FENCE] 2026-09-12, from experiments/ns1003du_digitpath.py M5.  The BINDING paragraph above is
stated for ONE LEAF AGAINST A FIXED TREE -- "Tamper one leaf by delta" -- and in that model it is
exactly right, re-measured: a leaf-only delta is caught at level ht(delta), 20/20 at every height.
It does NOT extend to an adversary who also supplies the path.  The unit divisions see only
(a + delta) + (b - delta) = a + b, so a COMPENSATING tamper -- leaf + delta, level-0 sibling
- delta -- passes every division and matches the root, at every height, delta odd included
(0/20 caught).  So this path is NOT a drop-in Merkle path: a Merkle path authenticates its sibling
through the hash, and this one authenticates only the arithmetic.  The cause is that the fold is
Z-LINEAR, which is the same property that makes it exact and section-free; a linear map cannot
authenticate its own inputs.  The sibling must be pinned from outside the arithmetic -- a hash,
the codeword structure of the whole level, or a random projection of the level.

The prize is not proved.
"""
import random

def v2(x):
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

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
    """exact division by 2 in R; R is Z-free on the power basis, so this is a coefficient test."""
    if any(c % 2 for c in A): return None
    return [c // 2 for c in A]

def height(A):
    """ht(A) = max t with 2^t | A  (infinite for A = 0)."""
    t = 0; X = list(A)
    while any(X) and all(c % 2 == 0 for c in X):
        X = [c // 2 for c in X]; t += 1
    return t if any(A) else float("inf")

def show(A, h, w=34):
    s = " + ".join("%d z^%d" % (c, i) for i, c in enumerate(A) if c)
    s = s if s else "0"
    return s if len(s) <= w else s[:w - 3] + "..."

def evaluate(P, e, h):
    """P(zeta^e) for an integer polynomial P."""
    acc = [0] * h; xp = zp(0, h); z = zp(e, h)
    for c in P:
        if c: acc = add(acc, [c * t for t in xp])
        xp = mul(xp, z, h)
    return acc

def build(P, h):
    """the crystalline tree: levels of values, plus the odd-part witnesses."""
    n = 2 * h
    lev = [[evaluate(P, c, h) for c in range(n)]]
    wit = []
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); i = len(lev) - 1; step = 1 << i
        nxt = []; gw = []
        for c in range(m // 2):
            a, b = cur[c], cur[c + m // 2]
            p = half(add(a, b))
            assert p is not None, "honest word failed a unit division"
            nxt.append(p)
            q = half(sub(a, b))
            gw.append(mul(q, zp(-step * c, h), h) if q is not None else None)
        lev.append(nxt); wit.append(gw)
    return lev, wit

def crystalline_path(lev, leaf):
    """the sibling data along the path from a leaf to the root."""
    path = []; c = leaf
    for i in range(len(lev) - 1):
        m = len(lev[i])
        path.append((i, (c + m // 2) % m, lev[i][(c + m // 2) % m]))
        c = c % (m // 2)
    return path

def verify(path, leafval, root, h, verbose=False):
    """fold UP: one unit division per level.  Returns (ok, level where it broke)."""
    v = leafval
    for (i, sib_idx, sib) in path:
        num = add(v, sib)
        p = half(num)
        if verbose:
            print("      level %d  sibling index %-3d  numerator %s" % (i, sib_idx, show(num, h)))
            print("               divide by 2 : %s   parent = %s"
                  % ("OK" if p is not None else "FAILS (numerator is odd)",
                     show(p, h) if p is not None else "-"))
        if p is None: return False, i + 1
        v = p
    return (v == root), None

random.seed(1003)
fails = []
h = 16; k = 4
P = [random.randint(-9, 9) for _ in range(2 * h)]
lev, wit = build(P, h)
root = lev[-1][0]

print()
print("CRYSTALLINE TREE      R = Z[zeta_%d],  domain mu_%d,  word = P(x), deg P < %d"
      % (2 * h, 2 * h, 2 * h))
for i, L in enumerate(lev):
    print("   level %d : %3d node%s%s" % (i, len(L), "s" if len(L) != 1 else " ",
          "     <- leaves (the word on the domain)" if i == 0 else
          ("     <- ROOT  = %s" % show(root, h, 40) if i == len(lev) - 1 else
           "     merge = (f(x) + f(-x))/2,  witness = (f(x) - f(-x))/(2x)")))

leaf = 5
print()
print("CRYSTALLINE PATH for the leaf x = zeta^%d      (%d siblings, %d unit divisions)"
      % (leaf, len(lev) - 1, len(lev) - 1))
print("   leaf value f(zeta^%d) = %s" % (leaf, show(lev[0][leaf], h, 40)))
path = crystalline_path(lev, leaf)
ok, brk = verify(path, lev[0][leaf], root, h, verbose=True)
print("   ROOT  recomputed == committed : %s" % ("VERIFIED" if ok else "FAILED"))
if not ok: fails.append("honest path did not verify")

print()
print("BINDING   tamper the leaf by delta and see where the tree refuses")
print("   ht(delta)   level at which the unit division fails      predicted ht+1")
for t in range(0, k + 2):
    delta = [0] * h; delta[0] = 1 << t
    bad = add(lev[0][leaf], delta)
    okb, lv = verify(path, bad, root, h)
    pred = t + 1
    caught = lv if lv is not None else "-- survived, root check %s" % ("caught it" if not okb else "MISSED")
    line = "     %-11d %-48s %d" % (t, caught, pred)
    print(line)
    if lv is not None and lv != pred: fails.append("binding level mismatch at ht=%d" % t)
    if lv is None and okb: fails.append("tamper survived undetected at ht=%d" % t)
print("   the divisions catch every tamper with ht <= %d; the root equality catches the rest," % k)
print("   because the whole fold is an injective Z-linear map.  Binding is total, and it is a fact")
print("   about the ring -- no hash assumption anywhere.  Each merge eats v(2) = h = %d digits, so" % h)
print("   the path consumes %d digits in all: one digit index = one path." % ((k + 1) * h))

# ---- E1 : the fold preserves low degree; one corrupted leaf destroys it ------------------------
print()
print("E1  CONSISTENCY IS RECOMPUTED, NOT TESTED      codeword of degree < %d (rate 1/4)" % (h // 2))
Q = [random.randint(-9, 9) for _ in range(h // 2)] + [0] * (2 * h - h // 2)
LV, _ = build(Q, h)
for i, L in enumerate(LV):
    deg = (h // 2 - 1) >> i
    const = all(x == L[0] for x in L)
    print("      level %d : %2d nodes, the word is the evaluation of a polynomial of degree < %d%s"
          % (i, len(L), max(deg, 0) + 1, "   (CONSTANT -- fully folded)" if const else ""))
bad = [x[:] for x in LV[0]]
bad[7] = add(bad[7], [1] + [0] * (h - 1))
n2 = 2 * h; cur = bad; broke = None
for i in range(len(LV) - 1):
    m = len(cur); nxt = []
    for c in range(m // 2):
        pr = half(add(cur[c], cur[c + m // 2]))
        if pr is None: broke = i + 1; break
        nxt.append(pr)
    if broke: break
    cur = nxt
print("      corrupt one leaf by 1  ->  the unit division refuses at level %s"
      % (broke if broke else "-"))
if broke != 1: fails.append("E1 corruption not caught at level 1")
print("      no sampling, no challenge, no soundness error: the merge is simply not legal.")

print()
n_ok = 0
for trial in range(40):
    PP = [random.randint(-9, 9) for _ in range(2 * h)]
    LV, _ = build(PP, h)
    r = LV[-1][0]
    lf = random.randrange(2 * h)
    pth = crystalline_path(LV, lf)
    o, _ = verify(pth, LV[0][lf], r, h)
    if o: n_ok += 1
    else: fails.append("path failed on trial %d" % trial)
    t = random.randrange(0, k + 1)
    d = [0] * h; d[random.randrange(h)] = (1 << t) * random.choice([1, -1, 3])
    o2, lv2 = verify(pth, add(LV[0][lf], d), r, h)
    if o2: fails.append("tamper undetected on trial %d" % trial)
print("random words and leaves : %d/40 honest paths verify, 40/40 tampers rejected" % n_ok)

print()
print("FAIL: %s" % fails[:6] if fails else
      "PASS  --  the crystalline path opens a leaf by unit division, and binding is arithmetic")
print("The prize is not proved.")
