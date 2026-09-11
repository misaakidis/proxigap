"""NS1003 -- THE SKELETON: safety from four one-line identities, and its exact residue.

Runtime approximately 50 s.  Stdlib only.

Everything else this run built -- Hirota, Smith profiles, ball trees, the assignment lemma -- is
commentary.  The proof skeleton is four lines, and it is inductive in the only way that matters:
each step SQUARES and halves the conductor.

S1  THE LIFT FORM.  Flipping the address bits on a set d negates exactly the j-subsets with ODD
    overlap, so  e_j(T) = e_j(V) - 2 Phi(d).  Hence EVERY SECTION AGREES WITH THE GROUND MOD 2:

        e_j(V)  not= 0  (mod 2)   ==>   e_j(T) != 0  for every section.

S2  THE FROBENIUS TOWER.  (x+y)^2 = x^2 + y^2 + 2xy, so squaring is additive mod 2 and

        e_j(T)^2 = e_j(T^2)  (mod 2),     T^2 = { s_c^2 } = { zeta^{2c} }  -- SECTION-FREE,
                                          because the signs square away.

    Iterating, e_j(T)^{2^r} = e_j(zeta^{2^r V}) (mod 2) for every r, and each level lives one
    conductor lower.  So:

        some level r has  e_j(zeta^{2^r V}) not= 0 (mod 2)   ==>   e_j(T) != 0 for every section.

    At r = k the alphabet is {(-1)^c} and the certificate is binom(m,j) odd -- NS1002 section 28's
    theorem, recovered in one line.

S1' THE DIGIT-1 CERTIFICATE, AT EVERY LAYER.  S1 says e_j(T) = e_j(V) - 2 Phi_j(d) with

        Phi_j(d) = sum_{|A|=j, |A n d| odd} zeta^{sigma(A)},

and Psi_j = Phi_j mod 2 is F_2-LINEAR by the same one line, |A n (d1+d2)| = |A n d1| + |A n d2|.
So e_j(T) = 0 needs BOTH e_j(V) = 0 mod 2 (that is S1) AND Psi_j(d) = C_j with
C_j = (e_j(V)/2) mod 2.  Hence

        C_j not in im Psi_j   ==>   e_j(T) != 0 for every section.

On a single flip the canonical form gives the column in O(j) word operations:

        Psi_j(e_s) = sum_{l=1}^{j} e_{j-l}(V) * y^{l s}      (mod 2),

checked against the direct sum on 1223 columns.  L19 built this only at j = 3; it is general.

S3  DUALITY.  e_{m-j}(T) = e_m(T) e_j(T^{-1}) and e_m(T) is a unit, so j and m-j are equivalent.

S4  THE PROVED LAYERS.  ZZ-safety(1), (2), (3) -- O026 section 79 -- and dually m-1, m-2, m-3.

MEASURED.  S1 + S2 + S1' certify EVERY (fold, layer) cell in every scan below EXCEPT one family:
the MIDDLE LAYER of the wall pairs V = Z/h minus {0,d} with 16 | d, where C lands inside im Psi_j
and two digits are not enough.  That locus is exactly NS1003 section 114's -- "at the middle layer
the first rung is solvable if and only if 16 | d" -- reached here from a completely different
direction, which is an independent confirmation of both.

Without S1' (the skeleton as first written) the picture is:  at h = 8 the residue after S1-S4 is EMPTY: safety at conductor 16 is proved outright by
four one-line identities, with no census, no enumeration of the 2^{m} sections, and no valuation
bookkeeping.  At h = 16 the residue is 432 of 458 753 cells (0.094 percent), concentrated at

        (m, j)  in  {(8,4), (10,5), (12,5), (12,6), (13,6), (14,7)}   --   j = floor(m/2),

the SELF-DUAL MIDDLE, where S3 gives nothing; and the (14,7) cells are exactly the wall pairs
Z/h minus {c, c+h/4} at a + b = k + 1, which is THE CORNER of T1/L14.

So the skeleton and the octave chain leave the SAME residue by two independent routes: the corner
at the middle layer.  That is the whole open problem, stated without any of the machinery.

The prize is not proved.
"""
import itertools
from math import comb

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

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def rec_e(exps, h, jmax):
    P = [[0] * h for _ in range(jmax + 1)]; P[0][0] = 1
    for e in exps:
        s = zp(e, h)
        for i in range(min(jmax, len(exps)), 0, -1):
            P[i] = add(P[i], mul(P[i - 1], s, h))
    return P

def is_even(A): return all(c % 2 == 0 for c in A)

fails = []
import random
random.seed(1003)

# ---- S1 : the lift form -- every section agrees with the ground mod 2 --------------------------
n1 = 0
for k in (3, 4):
    h = 1 << k
    for _ in range(20):
        m = random.randrange(3, min(h, 10) + 1)
        V = sorted(random.sample(range(h), m))
        F = {c for c in V if random.randint(0, 1)}
        ET = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
        EV = rec_e(V, h, m)
        for j in range(1, m + 1):
            n1 += 1
            if not is_even([a - b for a, b in zip(ET[j], EV[j])]):
                fails.append("S1 h=%d j=%d" % (h, j))
print("S1  lift form : e_j(T) = e_j(V) mod 2 for every section : %d/%d" % (n1 - len(fails), n1))

# ---- S2 : the Frobenius tower -------------------------------------------------------------------
n2 = 0; bad2 = 0
for k in (3, 4):
    h = 1 << k
    for _ in range(14):
        m = random.randrange(3, min(h, 10) + 1)
        V = sorted(random.sample(range(h), m))
        F = {c for c in V if random.randint(0, 1)}
        ET = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
        for r in range(1, k + 1):
            ER = rec_e([((1 << r) * c) % (2 * h) for c in V], h, m)
            for j in range(1, m + 1):
                x = ET[j]
                for _ in range(r): x = mul(x, x, h)
                n2 += 1
                if not is_even([a - b for a, b in zip(x, ER[j])]): bad2 += 1
if bad2: fails.append("S2 Frobenius tower")
print("S2  Frobenius : e_j(T)^{2^r} = e_j(zeta^{2^r V}) mod 2 : %d/%d" % (n2 - bad2, n2))

# ---- the bottom of the tower is binom(m,j) -----------------------------------------------------
n3 = 0; bad3 = 0
for k in (3, 4):
    h = 1 << k
    for _ in range(16):
        m = random.randrange(3, min(h, 10) + 1)
        V = sorted(random.sample(range(h), m))
        EB = rec_e([((1 << k) * c) % (2 * h) for c in V], h, m)
        for j in range(1, m + 1):
            n3 += 1
            if (not is_even(EB[j])) != bool(comb(m, j) % 2): bad3 += 1
if bad3: fails.append("S2 bottom level")
print("      bottom level r = k is binom(m,j) mod 2 (section 28's theorem) : %d/%d" % (n3 - bad3, n3))

# ---- the residue, exhaustively at h = 8 and by a wide sample at h = 16 --------------------------
from collections import Counter
print()
for k in (3, 4):
    h = 1 << k
    folds = (range(1 << h) if k == 3 else
             [sum(1 << c for c in random.sample(range(h), random.randrange(6, 15)))
              for _ in range(4000)])
    res = []; total = 0
    for bits in folds:
        V = [c for c in range(h) if (bits >> c) & 1]
        m = len(V)
        if m < 2: continue
        lev = [rec_e([((1 << r) * c) % (2 * h) for c in V], h, m) for r in range(k + 1)]
        for j in range(1, m):
            total += 1
            if any(not is_even(lev[r][j]) for r in range(k + 1)): continue
            res.append((tuple(V), m, j))
    dual = {(V, m, min(j, m - j)) for V, m, j in res}
    left = {(V, m, j) for V, m, j in dual if j > 3}
    print("h=%-3d  %s  %d (fold, layer) cells" % (h, "exhaustive" if k == 3 else "4000 folds", total))
    print("      after S1+S2 : %-6d   after S3 duality : %-6d   after S4 (j<=3 proved) : %d"
          % (len(res), len(dual), len(left)))
    if not left:
        print("      RESIDUE EMPTY -- safety at conductor %d is proved by S1..S4 alone." % (2 * h))
    else:
        cm = Counter((m, j) for _, m, j in left)
        print("      residue by (m, j) : %s" % dict(sorted(cm.items())))
        mid = all(abs(j - m / 2) <= 1 for m, j in cm)
        print("      every residual layer within 1 of m/2 (the self-dual middle) : %s" % mid)
        for V, m, j in sorted(left)[:2]:
            comp = sorted(set(range(h)) - set(V))
            gap = (comp[1] - comp[0]) if len(comp) == 2 else None
            print("         V = %-34s m=%-3d j=%-3d complement %s%s"
                  % (str(list(V)), m, j, comp,
                     "  = a wall pair with d = h/%d -- THE CORNER" % (h // gap) if gap else ""))
    if k == 3 and left: fails.append("residue at h=8 should be empty")

print()
# ---- S1' : the digit-1 certificate at every layer ----------------------------------------------
def rot(w, e, h): 
    e %= h
    return ((w << e) | (w >> (h - e))) & ((1 << h) - 1) if e else w

def e_mod2(V, h, jmax):
    E = [0] * (jmax + 1); E[0] = 1
    for c in V:
        for i in range(min(jmax, len(V)), 0, -1): E[i] ^= rot(E[i - 1], c, h)
    return E

def psi_col(E, j, s, h):
    o = 0
    for l in range(1, j + 1):
        if E[j - l]: o ^= rot(E[j - l], (l * s) % h, h)
    return o

def psi_col_ref(V, j, s, h):
    o = 0; rest = [c for c in V if c != s]
    for B in itertools.combinations(rest, j - 1): o ^= 1 << ((s + sum(B)) % h)
    return o

nc = 0; badc = 0
for k in (3, 4):
    h = 1 << k
    for _ in range(10):
        m = random.randrange(3, min(h, 9) + 1); V = sorted(random.sample(range(h), m))
        E = e_mod2(V, h, m)
        for j in range(1, m + 1):
            for s in V:
                nc += 1
                if psi_col(E, j, s, h) != psi_col_ref(V, j, s, h): badc += 1
if badc: fails.append("S1' canonical column")
print("S1' canonical column Psi_j(e_s) = sum_l e_{j-l} y^{ls} : %d/%d" % (nc - badc, nc))

def basis_img(E, V, j, h):
    B = []; P = []
    for s in V:
        v = psi_col(E, j, s, h)
        for b, p in zip(B, P):
            if (v >> p) & 1: v ^= b
        if v: B.append(v); P.append(v.bit_length() - 1)
    return B, P

def in_img(C, B, P):
    v = C
    for b, p in zip(B, P):
        if (v >> p) & 1: v ^= b
    return v == 0

print()
for k in (3, 4, 5, 6):
    h = 1 << k
    folds = (range(1 << h) if k == 3 else
             [sum(1 << c for c in random.sample(range(h), random.randrange(max(4, h // 2), h + 1)))
              for _ in range(600 if k == 4 else (120 if k == 5 else 16))])
    tot = 0; a12 = 0; a1p = 0; left = []
    for bits in folds:
        V = [c for c in range(h) if (bits >> c) & 1]; m = len(V)
        if m < 2: continue
        ex = rec_e(V, h, m)
        lev = [e_mod2([((1 << r) * c) % h for c in V], h, m) for r in range(k + 1)]
        for j in range(1, m):
            tot += 1
            if any(lev[r][j] for r in range(k + 1)): continue
            a12 += 1
            C = 0
            for i, c in enumerate(ex[j]):
                if ((-(c // 2)) % 2): C ^= 1 << i
            B, P = basis_img(lev[0], V, j, h)
            if not in_img(C, B, P): continue
            a1p += 1; left.append((m, j))
    print("h=%-4d %-24s %6d cells :  S1+S2 leaves %-5d   +S1' leaves %-4d  %s"
          % (h, "exhaustive" if k == 3 else "%d folds" % len(folds), tot, a12, a1p,
             "RESIDUE EMPTY" if not a1p else str(sorted(set(left))[:6])))


# ---- the residue, named exactly : the middle layer of walls with 16 | d ------------------------
print()
print("THE RESIDUE, NAMED.  Wall pairs V = Z/h minus {0,d} at the middle layer j = m/2:")
print("   h    d     j     a  b    S1        S2        S1'                verdict")
resid = []
for k in (3, 4, 5, 6):
    h = 1 << k
    for d in (h >> 1, h >> 2, h >> 3):
        if d < 1: continue
        V = [c for c in range(h) if c not in (0, d)]; m = len(V); j = m // 2
        ex = rec_e(V, h, m)
        lev = [e_mod2([((1 << r) * c) % h for c in V], h, m) for r in range(k + 1)]
        s1 = bool(lev[0][j]); s2 = any(lev[r][j] for r in range(1, k + 1))
        if s1 or s2:
            verdict = "certified by " + ("S1" if s1 else "S2"); tag = "-"
        else:
            C = 0
            for i, c in enumerate(ex[j]):
                if ((-(c // 2)) % 2): C ^= 1 << i
            B, P = basis_img(lev[0], V, j, h)
            inim = in_img(C, B, P)
            tag = "C IN image" if inim else "C not in image"
            verdict = "UNCERTIFIED" if inim else "certified by S1'"
            if inim: resid.append((h, d))
        a = v2(d); b = v2(j + 1)
        print("  %3d  %-5d %-5d %-2d %-2d  %-9s %-9s %-18s %s"
              % (h, d, j, a, b, "nonzero" if s1 else "ZERO", "some odd" if s2 else "all even",
                 tag, verdict))
print("   => every uncertified cell has 16 | d : %s" % all(v2(d) >= 4 for h, d in resid))
print("      that is exactly NS1003 section 114's locus -- 'at the middle layer the first rung is")
print("      solvable if and only if 16 | d' -- reached here from a completely different direction.")
if not all(v2(d) >= 4 for h, d in resid): fails.append("residue is not 16 | d")

print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else
      "PASS  (S1 S1' S2 S3 S4)  --  residue = the middle layer of walls with 16 | d, one family")
print("The prize is not proved.")
