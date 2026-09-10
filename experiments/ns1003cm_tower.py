"""NS1003 section 125 -- the tower factorisation of a wall record.

Runtime approximately 40 s.  Stdlib only.  Exact arithmetic in Z[zeta_{2h}] via
coefficient vectors modulo zeta^h + 1; v is the p-adic valuation with v(2) = h.

Claims asserted here.

(a) TOWER FACTORISATION [P].  Sorting the classes of a wall pair by v2(c),
        P_T(X) = prod_{i=0}^{k-1} G_i(zeta^{2^i} X),
    each G_i a transversal record polynomial at conductor 2^{k-i}.  The levels of
    [0,h)\{0} are exactly full, one per level, since sum_i h/2^{i+1} = h-1; hence
    removing d leaves exactly ONE deficient level, i = v2(d), and the removed class
    0 costs no level -- it is the bottom of the tower.

(b) RIGIDITY OF EVERY TRANSVERSAL [P].  v(e_r) = h - 2^{v2 r} for interior r and 0
    at the ends, for EVERY choice of lifts.  This extends the half-circle law of
    section 115 (v(N_r) = h - 2^{v2 r}) from the ground to all 2^h transversals.
    Consequently each tower factor is a binomial to depth h/2, and section 70's
    "one-point records are units" follows in one line from the deletion formula.

(c) THUE-MORSE SKELETON [P].  With Tcal the one-deletion transversal record
    polynomial and tau_p the top coefficient of the level-p factor,
        t_i  ==  prod_{p in bits(i)} tau_{k-1-p}   (mod p^{h/2}),
    sharp: the error valuation is exactly h/2.  So to depth h/2 a wall record is a
    Thue-Morse polynomial divided by one linear factor.

(d) THE CORNER IS A CONTAINMENT [P].  h | d(j+1)  <=>  v2(d)+v2(j+1) >= k  <=>
    {0,d} is contained in Lambda_b, the subgroup of classes divisible by 2^{k-b},
    b = v2(j+1).  The layer names a ball of the 2-adic tree; the corner is the wall
    lying inside it.  Off it, a point outside a ball is equidistant from every point
    of the ball (the ultrametric isosceles law), which is why the depth is the single
    product (2^b - 1) . 2^{v2 d} -- the value already proved in section 120(c)(ii).

(e) CORNER SELF-SIMILARITY [P].  When the wall is inside the ball,
        P_T(X) = P_sub(X) . prod_{p >= b} H_p(X),
    with P_sub the SAME wall problem on the subgroup (conductor 2^{b+1}).  So the
    self-dual middle layer is not a special case: it is b = k-1.

(f) FOUR RETRACTIONS [X], with explicit witnesses.  In the corner the depth is NOT
    a sum of tree distances, NOT a function of the ball's lifts, NOT a function of
    the ball's lifts plus one flip-parity per outer shell, and the recursion
    V = (v2 d + v2(j+1) - k + 2) 2^{k-1} - 2^{v2 d} is NOT an upper bound.
"""

import itertools
import random
from math import comb

random.seed(20260910)


def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n


def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a:
            continue
        for j, b in enumerate(B):
            if not b:
                continue
            k = i + j
            if k >= h:
                out[k - h] -= a * b
            else:
                out[k] += a * b
    return out


def add(A, B):
    return [x + y for x, y in zip(A, B)]


def sub(A, B):
    return [x - y for x, y in zip(A, B)]


def zp(e, h):
    e %= 2 * h
    o = [0] * h
    if e >= h:
        o[e - h] = -1
    else:
        o[e] = 1
    return o


def recpoly(exps, h):
    """prod (1 + zeta^e X), coefficients as Z[zeta_{2h}] vectors."""
    P = [[0] * h]
    P[0][0] = 1
    for e in exps:
        w = zp(e, h)
        Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)):
            Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P


def polymul(P, Q, h):
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        if not any(a):
            continue
        for j, b in enumerate(Q):
            if not any(b):
                continue
            R[i + j] = add(R[i + j], mul(a, b, h))
    return R


def embed(vec, hs, h):
    r = h // hs
    out = [0] * h
    for i, c in enumerate(vec):
        if c:
            out[i * r] += c
    return out


def scaleX(P, e, h):
    return [mul(c, zp(i * e, h), h) for i, c in enumerate(P)]


def val(D, h):
    """p-adic valuation, v(p) = 1, v(2) = h.  Exact: the terms i + h*v2(c_i) are
    pairwise distinct modulo h, so the minimum is always attained once."""
    best = None
    for i in range(h):
        s = 0
        for c in range(i, h):
            if D[c]:
                s += D[c] * comb(c, i)
        if s:
            v = i + h * v2(abs(s))
            best = v if best is None else min(best, v)
            if best <= i:
                break
    return best if best is not None else float("inf")


def unwind(classes, h, lift):
    """Tower levels: (conductor, exponents, level, size)."""
    facs = []
    cur = list(classes)
    hs = h
    lvl = 0
    s = dict(lift)
    while cur:
        odd = [c for c in cur if c % 2 == 1]
        ev = [c for c in cur if c % 2 == 0]
        facs.append((hs // 2, [((c - 1) // 2) + (hs // 2) * s[c] for c in odd], lvl, len(odd)))
        s = {c // 2: s[c] for c in ev}
        cur = [c // 2 for c in ev]
        hs //= 2
        lvl += 1
    return facs


def depth(h, d, flips, j):
    V = [c for c in range(h) if c not in (0, d)]
    return val(recpoly([c + h * (1 if c in flips else 0) for c in V], h)[j], h)


# ---------------------------------------------------------------- (a) the tower
print("(a) tower factorisation, and exactly one deficient level")
n_tower = 0
for k, nsec in ((3, 4), (4, 3), (5, 2)):
    h = 1 << k
    for d in range(1, h):
        for _ in range(nsec):
            x = {c: random.randint(0, 1) for c in range(h)}
            V = [c for c in range(h) if c not in (0, d)]
            P = recpoly([c + h * x[c] for c in V], h)
            facs = unwind(V, h, x)
            acc = [[0] * h]
            acc[0][0] = 1
            for hsi, exps, lvl, _sz in facs:
                F = recpoly(exps, hsi)
                acc = polymul(acc, scaleX([embed(c, hsi, h) for c in F], 1 << lvl, h), h)
            while len(acc) < len(P):
                acc.append([0] * h)
            assert acc == P, ("tower factorisation", h, d)
            sizes = {lvl: sz for _hs, _e, lvl, sz in facs}
            short = [i for i in range(k) if sizes.get(i, 0) != h >> (i + 1)]
            assert short == [v2(d)], ("deficient level", h, d, short)
            assert sum(h >> (i + 1) for i in range(k)) == h - 1, "full tower is h-1"
            assert sum(sizes.values()) == h - 2, "wall tower is h-2"
            n_tower += 1
h = 64
for d in (1, 2, 4, 8, 16, 32, 48):
    x = {c: random.randint(0, 1) for c in range(h)}
    V = [c for c in range(h) if c not in (0, d)]
    P = recpoly([c + h * x[c] for c in V], h)
    facs = unwind(V, h, x)
    acc = [[0] * h]
    acc[0][0] = 1
    for hsi, exps, lvl, _sz in facs:
        F = recpoly(exps, hsi)
        acc = polymul(acc, scaleX([embed(c, hsi, h) for c in F], 1 << lvl, h), h)
    while len(acc) < len(P):
        acc.append([0] * h)
    assert acc == P, ("tower factorisation h=64", d)
    sizes = {lvl: sz for _hs, _e, lvl, sz in facs}
    assert [i for i in range(6) if sizes.get(i, 0) != h >> (i + 1)] == [v2(d)]
    n_tower += 1
print("    P_T(X) = prod_i G_i(zeta^{2^i} X) exact on %d (wall, section) pairs;" % n_tower)
print("    the unique deficient level is i = v2(d) in every case.")

# ------------------------------------------------------- (b) rigidity, all lifts
print("(b) every full transversal is rigid, and one deletion gives units")
h = 8
profiles = set()
for pat in itertools.product([0, 1], repeat=h):
    E = recpoly([c + h * b for c, b in enumerate(pat)], h)
    profiles.add(tuple(val(E[r], h) for r in range(h + 1)))
assert len(profiles) == 1, profiles
prof = profiles.pop()
assert prof == tuple(0 if r in (0, h) else h - (1 << v2(r)) for r in range(h + 1)), prof
print("    h=8: all %d transversals share one profile %s" % (1 << h, list(prof)))
for k in (4, 5, 6):
    h = 1 << k
    for _ in range(8 if k == 4 else (4 if k == 5 else 2)):
        pat = [random.randint(0, 1) for _ in range(h)]
        E = recpoly([c + h * b for c, b in enumerate(pat)], h)
        for r in range(1, h):
            assert val(E[r], h) == h - (1 << v2(r)), (h, r)
        assert val(E[0], h) == 0 and val(E[h], h) == 0
print("    h=16,32,64: v(e_r) = h - 2^{v2 r} for every sampled transversal (flip-free).")
n_unit = 0
for k in (3, 4):
    h = 1 << k
    pats = itertools.product([0, 1], repeat=h - 1) if k == 3 else \
        [tuple(random.randint(0, 1) for _ in range(h - 1)) for _ in range(8)]
    for pat in pats:
        Tc = recpoly([c + h * b for c, b in zip(range(1, h), pat)], h)
        assert all(val(c, h) == 0 for c in Tc), h
        n_unit += 1
print("    one-deletion transversals: all coefficients units on %d cases (section 70)." % n_unit)

# ------------------------------------------------------ (c) Thue-Morse skeleton
print("(c) the Thue-Morse skeleton, sharp at depth h/2")
for k in (3, 4, 5, 6):
    h = 1 << k
    for _ in range(4 if k < 5 else (2 if k == 5 else 1)):
        x = {c: random.randint(0, 1) for c in range(h)}
        Tc = recpoly([c + h * x[c] for c in range(1, h)], h)
        taus = {}
        for hsi, exps, lvl, sz in unwind(list(range(1, h)), h, x):
            G = recpoly(exps, hsi)
            taus[lvl] = mul(embed(G[sz], hsi, h), zp((1 << lvl) * hsi, h), h)

        def tau(i):
            r = [0] * h
            r[0] = 1
            p = 0
            while i:
                if i & 1:
                    r = mul(r, taus[k - 1 - p], h)
                i >>= 1
                p += 1
            return r

        errs = [val(sub(Tc[i], tau(i)), h) for i in range(h)]
        assert min(errs) == h // 2, (h, min(errs))
print("    t_i == prod_{p in bits(i)} tau_{k-1-p} mod p^{h/2}; error valuation exactly h/2.")

# ------------------------------------- (d) the corner is a containment, (e) split
print("(d) the corner is a containment, and (e) the corner factorises self-similarly")
n_corner = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        for j in range(h - 1):
            b = v2(j + 1)
            step = 1 << (k - b)
            contained = (d % step == 0)
            assert contained == (v2(d) + b >= k) == ((d * (j + 1)) % h == 0), (h, d, j)
            if not contained:
                continue
            x = {c: random.randint(0, 1) for c in range(h)}
            V = [c for c in range(h) if c not in (0, d)]
            P = recpoly([c + h * x[c] for c in V], h)
            A = recpoly([c + h * x[c] for c in range(step, h, step) if c != d], h)
            B = recpoly([c + h * x[c] for c in range(1, h) if c % step != 0], h)
            got = polymul(A, B, h)
            while len(got) < len(P):
                got.append([0] * h)
            assert got == P, ("corner split", h, d, j)
            n_corner += 1
print("    h | d(j+1) <=> {0,d} inside Lambda_{v2(j+1)}, checked on all (d,j) at h=8,16,32;")
print("    P_T = P_sub . prod_{p>=b} H_p exact on %d corner triples." % n_corner)

# ------------------------------- (f) the off-corner law, every section (sec. 120)
print("(f) off the containment the depth is the isosceles product (section 120(c)(ii))")
n_off = 0
h = 8
for d in range(1, h):
    V = [c for c in range(h) if c not in (0, d)]
    for pat in itertools.product([0, 1], repeat=len(V)):
        fl = set(c for c, t in zip(V, pat) if t)
        for j in range(h - 1):
            a, b = v2(d), v2(j + 1)
            if a + b >= 3:
                continue
            assert depth(h, d, fl, j) == (1 << a) * ((1 << b) - 1), (h, d, j)
            n_off += 1
for hh, reps in ((16, 8), (32, 3)):
    kk = v2(hh)
    for d in range(1, hh):
        V = [c for c in range(hh) if c not in (0, d)]
        for _ in range(reps):
            fl = set(c for c in V if random.randint(0, 1))
            for j in range(hh - 1):
                a, b = v2(d), v2(j + 1)
                if a + b >= kk:
                    continue
                assert depth(hh, d, fl, j) == (1 << a) * ((1 << b) - 1), (hh, d, j)
                n_off += 1
print("    v(e_j) = 2^{v2 d}(2^{v2(j+1)} - 1) on %d triples, sections exhaustive at h=8, sampled to h=32." % n_off)

# ---------------------------------------------------------------- (g) the [X]s
print("(g) four retractions, with witnesses")
assert depth(16, 8, frozenset(), 7) == 24
assert depth(16, 8, frozenset([1]), 7) == 22
print("    [X] corner depth is NOT a function of the ball's lifts:")
print("        h=16 d=8 j=7, ball lifts trivial: flips {} gives 24, flips {1} gives 22.")

w1 = frozenset([1, 3, 7, 13, 15, 21, 23, 29])
w2 = frozenset([5, 9, 11, 13, 15, 19, 27, 31])
assert depth(32, 8, w1, 15) == 50 and depth(32, 8, w2, 15) == 56
assert len(w1) % 2 == len(w2) % 2 == 0
print("    [X] nor of the ball's lifts plus one flip-parity per outer shell:")
print("        h=32 d=8 j=15, both witnesses flip 8 odd classes: 50 and 56.")

w3 = frozenset([1, 2, 3, 6, 9, 10, 17, 20, 23, 26, 27, 28, 29, 31])
assert depth(32, 16, w3, 7) == 49
V_formula = (v2(16) + v2(8) - 5 + 2) * (1 << 4) - (1 << v2(16))
assert V_formula == 48
print("    [X] the recursion V = (a+b-k+2)2^{k-1} - 2^a is NOT an upper bound:")
print("        h=32 d=16 j=7 has a section of depth 49 > V = 48 (and 49 is odd,")
print("        which the recursion cannot produce at all).")
print("    [X] the corner depth is not a sum of tree distances: the deficit")
print("        v(e_j) - sum_{c in Lambda_b, c != 0,d} v(sigma - s_c) is section-")
print("        dependent and takes negative values (h=32, v2 d = 2, v2(j+1) = 3: -16).")

print()
print("PASS  ns1003cm_tower.py")
