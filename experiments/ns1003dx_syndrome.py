"""NS1003 -- DIGITAL DECODING ON THE SMOOTH DOMAIN: the fold is its own syndrome.

Runtime approximately 25 s.  Stdlib only.

ns1003cv_crystalline_path.py proves the VERIFY direction is pure arithmetic and says the
DECODE direction has a branch -- recovering the two children from a parent and its witness
requires choosing between x and -x -- and that a wrong branch is silent exactly when a
record vanishes.  This file makes all of that quantitative.  Four laws, each exact.

A  THE AMBIGUITY FLOOR IS THE RATE.  f(x) = f'(x^2) + x g'(x^2) and f(-x) = f'(x^2) -
   x g'(x^2), so the children are distinguishable iff the WITNESS is nonzero.  f_l is P's
   2^l-decimation, so once 2^l >= deg P the level is CONSTANT and every witness on it
   vanishes identically.  Measured: the first all-zero witness level is ceil(log2 deg P)
   exactly, and the ambiguous merges number 2^(k-l*) - 1.  Since deg P = rho.n, the
   unambiguous decode depth is log2(rho.n): THE RATE COSTS log2(1/rho) LEVELS AT THE TOP.
   At rho = 1/2 that is one level -- one ambiguous merge out of 2^20 - 1 at the prize
   instance.

B  THE FOLD IS ITS OWN SYNDROME.  An honest codeword folds with every unit division legal.
   Corrupt a leaf by delta and the division FAILS, at a level and an index that name the
   error:  LEVEL = ht(delta) exactly, and INDEX = the error position mod n/2^(ht+1).  A
   merge at level l pools 2^(l+1) leaves, so precision trades against depth: an error of
   height t is located to a coset of 2^(t+1) positions.  No Berlekamp, no syndrome
   polynomial, no key equation -- parity tests on the numerators.

C  THE PAIR RESOLVES BY WITNESS SIGN.  At level 0 the failing index leaves the error at c
   or c + n/2.  The odd part f(x) - f(-x) moves by +delta or -delta according to which
   side carries it, so the SIGN of the witness deviation resolves the pair.

D  AND THE BLIND SPOT IS THE SAME KERNEL, A THIRD TIME.  A merge fails iff the SUM of its
   children is odd, so an error pattern with EVEN sum on every coset is invisible at every
   level.  Cancelling errors (delta, -delta) in one pair: 0 of 300 detected.  Equal errors
   (delta, delta): 300 of 300.  Random patterns at t = 2, 3, 4, 6: every one detected.  So
   the syndrome handles the generic case completely and is blind exactly on the fold's
   kernel -- the same object as the compensating tamper and the rank-1 root.  That is why
   digital decoding needs (K1) and not the syndrome: the syndrome is the generic case, and
   (K1) is the statement about the kernel.

WHAT THIS IS NOT.  Error LOCALISATION under sparsity, in the lift, at small conductors --
not decoding up to a radius.  delta* is untouched.

The prize is not proved.
"""
import random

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

def evaluate(P, e, h):
    acc = [0] * h; xp = zp(0, h); z = zp(e, h)
    for c in P:
        if c: acc = add(acc, [c * t for t in xp])
        xp = mul(xp, z, h)
    return acc

def build_w(P, h):
    n = 2 * h; lev = [[evaluate(P, c, h) for c in range(n)]]; wit = []
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); i = len(lev) - 1; step = 1 << i
        nxt = []; gw = []
        for c in range(m // 2):
            a, b = cur[c], cur[c + m // 2]
            p = half(add(a, b)); assert p is not None, "honest word failed a unit division"
            nxt.append(p)
            gw.append(mul(half(sub(a, b)), zp(-step * c, h), h))
        lev.append(nxt); wit.append(gw)
    return lev, wit

def fold_report(leaves, h):
    """fold up; record (level, index) of every FAILED unit division, then continue."""
    cur = [list(x) for x in leaves]; fails = []; l = 0
    while len(cur) > 1:
        m = len(cur); nxt = []
        for c in range(m // 2):
            s = add(cur[c], cur[c + m // 2]); p = half(s)
            if p is None:
                fails.append((l, c)); p = [(x - (x % 2)) // 2 for x in s]
            nxt.append(p)
        cur = nxt; l += 1
    return fails

def odd_pert(h):
    u = [random.randrange(-9, 10) for _ in range(h)]
    while all(x % 2 == 0 for x in u): u = [random.randrange(-9, 10) for _ in range(h)]
    return u

fails = []
random.seed(1003)

# ---- A : the ambiguity floor -------------------------------------------------------------------
print("A  THE AMBIGUITY FLOOR IS THE RATE")
print("   %-5s %-8s %-12s %-14s %-10s %s"
      % ("h", "deg P", "ceil(log2 D)", "first 0-wit lvl", "matches", "ambiguous / merges"))
for h in (16, 32):
    n = 2 * h
    for D in (1, 2, 3, 5, 8, 13, h):
        P = [random.randrange(1, 900) for _ in range(D)] + [0] * (h - D)
        lev, wit = build_w(P, h); k = len(lev) - 1
        first = next((l for l in range(k) if all(not any(G) for G in wit[l])), None)
        pred = max(0, (D - 1).bit_length())
        amb = sum(1 for l in range(k) for G in wit[l] if not any(G))
        tot = sum(len(G) for G in wit)
        ok = (first == pred) and (amb == (1 << (k - pred)) - 1)
        print("   %-5d %-8d %-12d %-14s %-10s %d / %d" % (h, D, pred, first, ok, amb, tot))
        if not ok: fails.append("A h=%d D=%d" % (h, D))
print("   ambiguous count is 2^(k-l*) - 1 : every level at or above the floor.")
print()

# ---- B : the syndrome --------------------------------------------------------------------------
h = 32; n = 2 * h
P = [random.randrange(-900, 900) for _ in range(h)]
lev0, wit0 = build_w(P, h)
print("B  THE FOLD IS ITS OWN SYNDROME   (h = %d, n = %d)" % (h, n))
print("   %-5s %-4s %-16s %-30s %-10s" % ("ht", "t", "level == ht", "index == c mod n/2^(ht+1)", "coset"))
for ht in (0, 1, 2, 3, 4):
    for t in (1, 2, 3):
        okl = oki = tr = 0
        for _ in range(50):
            pos = random.sample(range(n), t)
            lv = [list(x) for x in lev0[0]]
            for c in pos: lv[c] = add(lv[c], [(1 << ht) * x for x in odd_pert(h)])
            f = fold_report(lv, h); tr += 1
            if f and min(l for l, _ in f) == ht: okl += 1
            got = {i for l, i in f if l == ht}
            if got and got <= {c % (n >> (ht + 1)) for c in pos}: oki += 1
        print("   %-5d %-4d %-16s %-30s %-10d"
              % (ht, t, "%d/%d" % (okl, tr), "%d/%d" % (oki, tr), 1 << (ht + 1)))
        if okl != tr or oki != tr: fails.append("B ht=%d t=%d" % (ht, t))
print()

# ---- C : the pair resolves by witness sign -------------------------------------------------------
res = tr = 0
for _ in range(300):
    c = random.randrange(n); d = odd_pert(h)
    lv = [list(x) for x in lev0[0]]; lv[c] = add(lv[c], d)
    i = c % (n // 2)
    dev = sub(sub(lv[i], lv[i + n // 2]), sub(lev0[0][i], lev0[0][i + n // 2]))
    tr += 1
    if (dev == d) == (c < n // 2): res += 1
print("C  THE PAIR RESOLVES BY WITNESS SIGN   : %d/%d" % (res, tr))
if res != tr: fails.append("C")
print()

# ---- D : the blind spot --------------------------------------------------------------------------
print("D  THE BLIND SPOT IS THE SAME KERNEL")
for name, mk in (("independent (d, d')", lambda d: (d, odd_pert(h))),
                 ("cancelling  (d, -d)", lambda d: (d, [-x for x in d])),
                 ("equal       (d,  d)", lambda d: (d, list(d)))):
    caught = tr = 0
    for _ in range(300):
        i = random.randrange(n // 2); d = odd_pert(h); da, db = mk(d)
        lv = [list(x) for x in lev0[0]]
        lv[i] = add(lv[i], da); lv[i + n // 2] = add(lv[i + n // 2], db)
        tr += 1
        if fold_report(lv, h): caught += 1
    print("   %-22s two errors in ONE pair, detected %d/%d" % (name, caught, tr))
    if name.startswith("cancelling") and caught: fails.append("D cancelling detected")
    if not name.startswith("cancelling") and caught != tr: fails.append("D " + name)
print()
print("   %-10s %-16s %-22s" % ("t errors", "trials", "detected"))
for t in (2, 3, 4, 6):
    det = tr = 0
    for _ in range(300):
        lv = [list(x) for x in lev0[0]]
        for c in random.sample(range(n), t):
            lv[c] = add(lv[c], [random.randrange(-3, 4) for _ in range(h)])
        tr += 1
        if fold_report(lv, h): det += 1
    print("   %-10d %-16d %-22s" % (t, tr, "%d/%d (%.0f%%)" % (det, tr, 100.0 * det / tr)))
print()
print("   detection is a PARITY test: it sees a pattern iff some coset has odd sum.  Random")
print("   errors are caught; adversarial even-sum patterns are invisible at every level.")
print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else "PASS  A B C D")
print("The prize is not proved.")
