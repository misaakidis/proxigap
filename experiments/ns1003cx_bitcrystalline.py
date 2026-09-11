"""NS1003 -- CRYSTALLINE AS A BOOLEAN CIRCUIT: bit-sliced ring, rotations, no multiplier.

Runtime approximately 10 s.  Stdlib only.

CRYSTALLINE.md utility 5: "the verifier is a fixed straight-line ring computation (fold butterflies
and unit divisions -- NTT-shaped arithmetic), with no transcript-dependent branching".  Taken
literally that says the verifier is a BOOLEAN CIRCUIT.  It is, and a small one.  Everything below
is XOR / AND / OR / NOT on h-bit words plus rotations; there is no multiplier and no divider.

REPRESENTATION.  R = Z[zeta_{2h}] = Z[y]/(y^h + 1): h coefficients, two's complement, BIT-SLICED --
plane[b] is an h-bit word whose bit c is bit b of coefficient c.  So a ring element is K words of
h bits, and every ring operation acts on whole words at once (h coefficients in parallel).

    add          ripple carry ACROSS PLANES:  s = a^b^c,  c' = (a&b) | (c&(a^b))
                 5 word-ops per plane, K planes.
    negate       two's complement under a mask:  t = a ^ sel, then add sel with carry.
    times zeta^e NEGACYCLIC ROTATION: rotate every plane left by e, then negate the e bits that
                 wrapped, because y^h = -1.  Rotation is free in hardware (it is wiring); the
                 negation is one masked two's-complement per element.
    halve        DROP PLANE 0 and sign-extend the top.  Division by the uniformizer's h-th power is
                 pure REWIRING -- zero gates.  Legality is the one-word test  plane[0] == 0.

So the crystalline merge  f'(x^2) = (f(x) + f(-x))/2  is: one ripple-carry add, one test that the
bottom plane is zero, and a rewire.  The witness (f(x) - f(-x))/(2x) adds a negate, a rotation and
another rewire.  The verifier for a whole path is that, k+1 times, with a fixed op sequence and no
data-dependent branching -- exactly the recursion-friendly shape utility 5 claims.

THE F_2 LAYER IS ONE WORD.  The vs-zero certificates of L19 live in F_2[y]/(y^h - 1), i.e. in a
SINGLE h-bit word: addition is XOR, multiplication is a convolution built from rotations, the
Frobenius d -> d^2 is the bit permutation c -> 2c, and sigma_l is c -> lc.  The digit-0 certificate
"F != 0" is a single word test, and Psi(d) = sigma_3(d) + e_1 d^2 + e_2 d is three rotations-and-XOR
chains.  Binding at a node costs a handful of word operations.

Checked below against the reference integer implementations of L18 and L19, bit for bit.

The prize is not proved.
"""
import random
random.seed(1003)

H = 16                      # ring Z[zeta_32] = Z[y]/(y^16 + 1)
K = 16                      # bit planes (two's complement); coefficients stay well inside +-2^15
MASK = (1 << H) - 1
GATES = {"xor": 0, "and": 0, "or": 0, "not": 0, "rot": 0, "test": 0}

def g(kind, n=1): GATES[kind] += n

# ---- bit-sliced ring arithmetic -----------------------------------------------------------------
def pack(co):
    """h signed coefficients -> K planes of h bits."""
    pl = [0] * K
    for c, v in enumerate(co):
        u = v & ((1 << K) - 1)
        for b in range(K):
            if (u >> b) & 1: pl[b] |= 1 << c
    return pl

def unpack(pl):
    out = []
    for c in range(H):
        u = 0
        for b in range(K):
            if (pl[b] >> c) & 1: u |= 1 << b
        if u >> (K - 1): u -= 1 << K
        out.append(u)
    return out

def bs_add(A, B):
    out = [0] * K; carry = 0
    for b in range(K):
        t = A[b] ^ B[b]; g("xor")
        out[b] = t ^ carry; g("xor")
        carry = (A[b] & B[b]) | (carry & t); g("and", 2); g("or")
    return out

def bs_neg_masked(A, sel):
    """two's complement negate the coefficients selected by the h-bit mask sel."""
    out = [0] * K; carry = sel
    for b in range(K):
        t = A[b] ^ sel; g("xor")
        out[b] = t ^ carry; g("xor")
        carry = t & carry; g("and")
    return out

def bs_sub(A, B): return bs_add(A, bs_neg_masked(B, MASK))

def rotl(w, e): return ((w << e) | (w >> (H - e))) & MASK if e else w

def bs_mul_zeta(A, e):
    """multiply by zeta^e : negacyclic rotation.  y^h = -1, so the wrapped bits get negated."""
    e %= 2 * H
    sign = 1
    if e >= H: e -= H; sign = -1
    if e == 0:
        R = A[:]
    else:
        R = [rotl(A[b], e) for b in range(K)]; g("rot", K)
        R = bs_neg_masked(R, (1 << e) - 1)          # the e wrapped coefficients
    if sign < 0: R = bs_neg_masked(R, MASK)
    return R

def bs_halve(A):
    """arithmetic shift right by one: DROP PLANE 0, sign-extend.  Zero gates -- it is rewiring."""
    return A[1:] + [A[K - 1]]

def bs_even(A):
    """legality of the unit division: the bottom plane must be zero.  One word test."""
    g("test")
    return A[0] == 0

# ---- reference (plain integer) ring, for the bit-for-bit comparison -----------------------------
def rmul_zeta(A, e):
    e %= 2 * H; o = [0] * H
    for i, c in enumerate(A):
        if not c: continue
        k = i + e
        s = 1
        while k >= H: k -= H; s = -s
        o[k] += s * c
    return o
def radd(A, B): return [x + y for x, y in zip(A, B)]
def rsub(A, B): return [x - y for x, y in zip(A, B)]
def rhalve(A):
    if any(c % 2 for c in A): return None
    return [c // 2 for c in A]

fails = []

# ---- C1 : bit-sliced arithmetic matches the reference ------------------------------------------
n = 0
for _ in range(300):
    a = [random.randint(-2000, 2000) for _ in range(H)]
    b = [random.randint(-2000, 2000) for _ in range(H)]
    e = random.randrange(2 * H)
    A, B = pack(a), pack(b)
    n += 1
    if unpack(bs_add(A, B)) != radd(a, b): fails.append("C1 add")
    if unpack(bs_sub(A, B)) != rsub(a, b): fails.append("C1 sub")
    if unpack(bs_mul_zeta(A, e)) != rmul_zeta(a, e): fails.append("C1 zeta^%d" % e)
    ev = [2 * x for x in a]
    if unpack(bs_halve(pack(ev))) != a: fails.append("C1 halve")
    if bs_even(pack(ev)) is not True or bs_even(pack([x * 2 + 1 for x in a])) is not False:
        fails.append("C1 evenness test")
print("C1  bit-sliced add / sub / times-zeta^e / halve match the integer ring : %d cases, %d fails"
      % (n * 5, len(fails)))

# ---- C2 : the crystalline tree and path, entirely in boolean ops -------------------------------
def evaluate_bits(P, e):
    acc = pack([0] * H); xp = pack([1] + [0] * (H - 1))
    for c in P:
        if c:
            term = xp
            # multiply by the small integer c by shift-and-add (booth-free, still boolean)
            r = pack([0] * H); t = term; cc = abs(c)
            while cc:
                if cc & 1: r = bs_add(r, t)
                t = bs_add(t, t); cc >>= 1
            if c < 0: r = bs_neg_masked(r, MASK)
            acc = bs_add(acc, r)
        xp = bs_mul_zeta(xp, e)
    return acc

def build_bits(P):
    lev = [[evaluate_bits(P, c) for c in range(2 * H)]]
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); i = len(lev) - 1; step = 1 << i
        nxt = []
        for c in range(m // 2):
            a, b = cur[c], cur[c + m // 2]
            s = bs_add(a, b)
            if not bs_even(s): return None, None
            nxt.append(bs_halve(s))
        lev.append(nxt)
    return lev, None

def path_bits(lev, leaf):
    out = []; c = leaf
    for i in range(len(lev) - 1):
        m = len(lev[i]); out.append(lev[i][(c + m // 2) % m]); c = c % (m // 2)
    return out

P = [random.randint(-9, 9) for _ in range(2 * H)]
for k_ in GATES: GATES[k_] = 0
lev, _ = build_bits(P)
root = lev[-1][0]
leaf = 5
sibs = path_bits(lev, leaf)
before = dict(GATES)
v = lev[0][leaf]
for s in sibs:
    t = bs_add(v, s)
    if not bs_even(t): fails.append("C2 honest path failed a unit division")
    v = bs_halve(t)
ok = (v == root)
if not ok: fails.append("C2 root mismatch")
cost = {kk: GATES[kk] - before[kk] for kk in GATES}
print("C2  crystalline tree built and one path verified with boolean ops only : %s"
      % ("VERIFIED" if ok else "FAILED"))
print("      %d levels, path = %d siblings, %d unit divisions"
      % (len(lev) - 1, len(sibs), len(sibs)))
print("      word-ops for the whole path : %s" % cost)
print("      per merge : %d word-ops on %d-bit words = %d gates; the halve is REWIRING (0 gates)"
      % (sum(cost.values()) // len(sibs), H, sum(cost.values()) // len(sibs) * H))

# ---- C3 : one merge, gate-counted ---------------------------------------------------------------
for k_ in GATES: GATES[k_] = 0
a = pack([random.randint(-500, 500) for _ in range(H)])
b = pack([random.randint(-500, 500) for _ in range(H)])
s = bs_add(a, b); bs_even(s); bs_halve(s)
merge = dict(GATES)
for k_ in GATES: GATES[k_] = 0
d = bs_sub(a, b); bs_even(d); bs_mul_zeta(bs_halve(d), -3)
wit = dict(GATES)
print("C3  ONE MERGE      %s   = %d word-ops  -> %d gates"
      % (merge, sum(merge.values()), sum(merge.values()) * H))
print("    ONE WITNESS    %s   = %d word-ops  -> %d gates"
      % (wit, sum(wit.values()), sum(wit.values()) * H))
print("    no multiplier, no divider: multiplication by zeta^e is a rotation, division by 2 is a"
      " rewire.")

# ---- C4 : the F_2 layer is ONE WORD -------------------------------------------------------------
def conv2(a, b):
    """multiplication in F_2[y]/(y^h - 1) : XOR of rotations."""
    o = 0; i = 0; x = b
    while x:
        if x & 1: o ^= rotl(a, i); g("xor"); g("rot")
        x >>= 1; i += 1
    return o
def sigma(d, l):
    o = 0
    for c in range(H):
        if (d >> c) & 1: o ^= 1 << ((c * l) % H)
    return o
def word(Vset):
    w = 0
    for c in Vset: w ^= 1 << (c % H)
    return w
import itertools
def e1w(V): return word(V)
def e2w(V):
    w = 0
    for x, y in itertools.combinations(V, 2): w ^= 1 << ((x + y) % H)
    return w
def e3w(V):
    w = 0
    for x, y, z in itertools.combinations(V, 3): w ^= 1 << ((x + y + z) % H)
    return w
def Psi_bits(V, d):
    return sigma(d, 3) ^ conv2(e1w(V), sigma(d, 2)) ^ conv2(e2w(V), d)
def Psi_ref(V, d):
    o = 0
    D = {c for c in range(H) if (d >> c) & 1}
    for A in itertools.combinations(V, 3):
        if len(D.intersection(A)) % 2: o ^= 1 << (sum(A) % H)
    return o

for k_ in GATES: GATES[k_] = 0
nb = 0
for _ in range(60):
    m = random.randrange(3, 10)
    V = sorted(random.sample(range(H), m))
    d = random.getrandbits(H) & word(V)
    nb += 1
    if Psi_bits(V, d) != Psi_ref(V, d): fails.append("C4 Psi mismatch")
psi_cost = dict(GATES)
print("C4  the F_2 layer is ONE %d-bit word : Psi(d) = sigma_3(d) ^ e_1*d^2 ^ e_2*d matches the"
      " reference on %d cases" % (H, nb))
print("      Psi is rotations and XOR only; %d applications cost %s"
      % (nb, {kk: vv for kk, vv in psi_cost.items() if vv}))

print("C5  the certificates, as word tests")
def rankPsi(V):
    cols = [Psi_bits(V, 1 << s) for s in V]
    basis = []; piv = []
    for c in cols:
        v2 = c
        for bb, pp in zip(basis, piv):
            if (v2 >> pp) & 1: v2 ^= bb
        if v2: basis.append(v2); piv.append(v2.bit_length() - 1)
    return len(basis)

# find the folds where the digit-0 word test does NOT settle it, by computing F, not by asserting
zero_folds = []
for _ in range(60000):
    m = random.randrange(3, 11)
    V = sorted(random.sample(range(H), m))
    if e3w(V) == 0 and V not in zero_folds: zero_folds.append(V)
    if len(zero_folds) >= 2: break
gen = [2, 3, 4, 5, 6]
print("      generic fold  V=%-22s F = 0x%04x  %s"
      % (str(gen), e3w(gen), "!= 0  ->  vs-zero branch EMPTY (ONE word test)"
         if e3w(gen) else "== 0  ->  go to digit 1"))
for V in zero_folds:
    r = rankPsi(V)
    print("      F = 0 fold    V=%-22s F = 0x%04x  == 0  ->  digit 1: rank Psi = %d of m = %d,"
          " fiber empty or a coset of dim %d" % (str(V), e3w(V), r, len(V), len(V) - r))
    if e3w(V) != 0: fails.append("C5 claimed F = 0 but it is not")
if not zero_folds: fails.append("C5 found no F = 0 fold")

# ---- C6 : the verifier is STRAIGHT-LINE -- no transcript-dependent branching --------------------
def path_cost(word_poly):
    LV, _ = build_bits(word_poly)
    if LV is None: return None
    sb = path_bits(LV, 5)
    for kk in GATES: GATES[kk] = 0
    v = LV[0][5]
    for sib in sb:
        t = bs_add(v, sib)
        bs_even(t)
        v = bs_halve(t)
    return dict(GATES), (v == LV[-1][0])

c1, ok1 = path_cost([random.randint(-9, 9) for _ in range(2 * H)])
c2, ok2 = path_cost([random.randint(-9, 9) for _ in range(2 * H)])
c3, ok3 = path_cost([random.randint(-40, 40) for _ in range(2 * H)])
same = (c1 == c2 == c3)
print("C6  straight-line: three different words give the SAME op counts %s : %s   (all verify: %s)"
      % (c1, "IDENTICAL" if same else "*** DIFFER ***", ok1 and ok2 and ok3))
if not same: fails.append("C6 op sequence depends on the transcript")
if not (ok1 and ok2 and ok3): fails.append("C6 a path failed")
print("      no data-dependent branching: the circuit is fixed, which is what makes it recursion-")
print("      friendly (CRYSTALLINE.md utility 5).")

print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else
      "PASS  (C1 C2 C3 C4 C5 C6)  --  crystalline runs on XOR, AND, NOT and rotations")
print("The prize is not proved.")
