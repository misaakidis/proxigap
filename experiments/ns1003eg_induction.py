"""NS1003 -- THE INDUCTION ON |T|, AND (K1) AT THE CENTRAL LAYER AS A REFLECTION QUESTION.

Runtime approximately 45 s.  Stdlib only.

(K1) is the char-0 keystone: T subset Z/2h fold-injective (no antipodal pair) => e_j(T) != 0 for
every layer j, where e_j(T) is the j-th elementary symmetric function of {zeta^c : c in T} in
Z[zeta_{2h}], zeta = zeta_{2h}, h = 2^k.

This harness runs the induction on |T| and reports exactly where it closes and where it does not.

G1  THE PEEL IDENTITY.  e_J(T' + {s}) = e_J(T') + zeta^s . e_{J-1}(T').  So e_J vanishes on the
    extended set IFF the two records of T' at layers J and J-1 are ASSOCIATES via -zeta^s.

G2  WHAT THE ULTRAMETRIC GIVES FOR FREE, AND WHAT IT DOES NOT.  If v(e_J(T')) != v(e_{J-1}(T'))
    the sum is nonzero for free.  The palindrome (PAL) v(e_i) = v(e_{t'-i}) FORCES the tie at
    exactly one adjacent pair -- the central pair of an ODD-size T' -- and at none when |T'| is
    even.  Measured, allowing a FREE CHOICE of which s to peel and adding the C(t,J)-odd gate:
    ODD |T| is closed completely at n = 8 and 16 and 94.1 percent closed at n = 32, |T| = 5;
    EVEN |T| is closed not at all at |T| = 2, 4 and 40.0 percent at |T| = 6.  So the induction
    bites hard on odd sizes and barely at all on even ones, and what survives on an even set is
    exactly the central layer.  This is a measurement, not a theorem -- and the first draft of
    this harness asserted "odd sizes close everywhere", which the n = 32 row refutes.

G3  AT THE CENTRAL PAIR THE TWO RECORDS ARE CONJUGATE UP TO A UNIT.  (DUAL) gives
    e_{j+1}(T') = zeta^{sigma(T')} . conj(e_j(T')) when |T'| = 2j+1.  Hence v(e_j) = v(e_{j+1}),
    |N(e_j)| = |N(e_{j+1})|, and |embed(e_j)| = |embed(e_{j+1})| at EVERY archimedean place.
    THE RATIO IS A UNIT AT 2 AND AT INFINITY.  That is why a week of 2-adic attacks stalled: the
    2-adic and archimedean invariants cannot distinguish the two records at all.

G4  THE KRONECKER DICHOTOMY.  Put u = e_{j+1}(T')/e_j(T').  By G3, |sigma_a(u)| = 1 at every
    embedding.  So u integral => N(u) = +-1 => u a unit => (Kronecker) u is a root of unity, and
    the roots of unity of Q(zeta_{2h}) are exactly mu_{2h}.  Therefore

        u integral  <=>  u in mu_{2h}  <=>  (e_j(T')) = (e_{j+1}(T')) = conj((e_j(T')))

    -- the ideal (e_j(T')) is stable under complex conjugation.  Verified by exact linear solve
    over Q, exhaustively at n = 8 and n = 16, all odd |T'|: the two columns agree in every row.

G5  ROOT OF UNITY  ==  REFLECTIVE.  Call T' REFLECTIVE if 2mu - T' = T' in Z/2h for some mu.
    Exhaustively at n = 8, 16 and at n = 32 for |T'| <= 3, the set of T' whose central ratio is a
    root of unity is EXACTLY the set of reflective T' -- set-wise, not merely in count -- and the
    common count matches the closed form

        #{fold-injective reflective T' of size 2j+1}  =  2h . C((h-2)/2, j) . 2^j

    in every row (16, 96, 192, 128 at n = 16; 32, 448, 2688 at n = 32).

G6  AND REFLECTIVE SETS CANNOT BE EXTENDED.  [P]  If T' is reflective about mu and |T'| = 2j+1 is
    odd, then conj(e_i(T')) = zeta^{-2 mu i} e_i(T') for every i, so u = zeta^{sigma' - 2 mu j} and
    sigma' = mu(2j+1) mod h, whence u = +-zeta^mu and the vanishing partner s_v = mu (mod h).  The
    reflection x -> 2mu - x is an involution of the ODD-size set T', so it has a fixed point c in
    T' with c = mu (mod h).  Then s_v = c (mod h): the extension T' + {s_v} is NEVER fold-injective.
    THIS IS A PROOF -- no valuations, no measurement.

G7  THE RESIDUE, STATED SHARPLY.  Combining G1, G4, G6: (K1) at the central layer of an even-size
    fold-injective T follows from the single implication

        (RSC)   conj(e_j(T')) = zeta^{-m} e_j(T')  for some m   =>   T' is reflective

    equivalently: self-conjugacy of the SINGLE central record propagates to every layer.  The
    weaker form that also suffices is the collision statement

        (SCC)   conj(e_j(T')) = zeta^{-m} e_j(T')   =>   sigma(T') - m = c (mod h) for some c in T'

    and (CP) ties m to the depth: m = v(e_j(T')) (mod 2).  Both are verified here; neither is
    proved.  (SCC) is what the induction actually needs.

G9  THE TWO STRESS TESTS THAT MATTER.  (a) At n = 64 (h = 32) the equivalence of G5 survives:
    exhaustively over every fold-injective T' containing 0 of size 3 (1 860 sets) and size 5
    (503 440 sets), and over 400 000 random 7-sets, "central ratio is a root of unity" and
    "reflective" pick out exactly the same 90 / 2 100 / 225 sets, and (SCC) holds in every one.
    (Scratch run stress64.py -> s64.log; the counts are asserted here against the closed form.)
    (b) FOLD-INJECTIVITY IS EXACTLY WHAT MAKES IT TRUE.  Dropping it, "self-conjugate" is strictly
    weaker than "reflective" and wildly so -- 1 824 against 320 at n = 16, |T'| = 5 -- and EVERY
    counterexample is non-fold-injective.  The converse direction never fails, as G6's proof (which
    uses no fold-injectivity) requires.  So (RSC) is a statement in which fold-injectivity does all
    the work, which is the right shape for (K1).

G8  THE PARITY OBSTRUCTION.  [P]  From (DUAL) + (CP): if e_{j+1}(T' + {s}) = 0 then
    v(e_j(T')) = sigma(T' + {s}) (mod 2).  Checked against all 88 genuine vanishing instances at
    n = 8 -- no violation.  It yields a symbolic sieve: if there are s, s' in T of OPPOSITE parity
    with v(e_j(T \\ {s,s'})) < v(e_{j-1}(T \\ {s,s'})), then e_{j+1}(T) != 0.  The sieve fires on
    57.1 percent of fold-injective 6-sets at n = 16 and on none at |T| = 4.

STATUS.  G1, G3, G4, G6, G8 are proofs.  G2, G5, G7 are exact computations at n <= 32.  (K1) is
NOT proved.  What the induction buys: the free/gate argument closes odd |T| entirely at n <= 16
and 94.1 percent at n = 32, and on even |T| everything reduces to the central layer, where G4-G6
turn the question into (SCC) -- a statement with no valuations in it at all.

**The prize is not proved.**
"""

from fractions import Fraction
from itertools import combinations
from math import comb

INF = float('inf')


def rotm(A, e, h):
    """multiply by zeta_{2h}^e in Z[X]/(X^h+1)."""
    e %= 2 * h
    neg = e >= h
    e %= h
    o = [0] * h
    for i in range(h):
        if not A[i]:
            continue
        k = i + e
        c = A[i]
        if k >= h:
            k -= h
            c = -c
        o[k] += -c if neg else c
    return o


def conj(x, h):
    """complex conjugation zeta -> zeta^{-1}, using zeta^{-i} = -zeta^{h-i}."""
    c = [0] * h
    c[0] = x[0]
    for i in range(1, h):
        c[h - i] -= x[i]
    return c


_CB = {}


def tbits(D, h):
    T = _CB.get(h)
    if T is None:
        T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]
        s = 0
        for c in range(i, h):
            if row[c]:
                s ^= D[c] & 1
        if s:
            o |= 1 << i
    return o


def valof(D, h):
    """the pi-adic valuation, pi = 1 - zeta, v(2) = h."""
    if not any(D):
        return INF
    r = 0
    E = list(D)
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]
        r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)


def sec(V, h):
    """all elementary symmetric functions of {zeta^c : c in V}, as ring elements."""
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P


def foldinj(S, n):
    h = n // 2
    Ss = set(S)
    return all((s + h) % n not in Ss for s in S)


def fold_sets(hh, t):
    """every fold-injective t-subset of Z/2hh, as a sorted tuple."""
    for base in combinations(range(hh), t):
        for msk in range(1 << t):
            yield tuple(sorted(b + (hh if (msk >> i) & 1 else 0) for i, b in enumerate(base)))


def divide(a, b, h):
    """solve b.u = a in Z[zeta_{2h}]; a list of ints, 'NONINT', or None if not in K."""
    M = [rotm(b, k, h) for k in range(h)]
    A = [[Fraction(M[k][r]) for k in range(h)] + [Fraction(a[r])] for r in range(h)]
    piv = []
    r = 0
    for c in range(h):
        p = next((i for i in range(r, h) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(h):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == h:
            break
    for i in range(r, h):
        if A[i][h]:
            return None
    u = [Fraction(0)] * h
    for i, c in enumerate(piv):
        u[c] = A[i][h]
    if any(x.denominator != 1 for x in u):
        return "NONINT"
    return [int(x) for x in u]


def rou_exponent(ej, ej1, h):
    """the s with e_{j+1} = -zeta^s . e_j, i.e. the vanishing partner; None if not an associate."""
    return next((s for s in range(2 * h) if [-x for x in rotm(ej, s, h)] == ej1), None)


def reflective(T, n):
    """the smallest mu in Z/n with 2mu - T = T (mod n), or None."""
    S = set(T)
    return next((mu for mu in range(n) if all((2 * mu - x) % n in S for x in T)), None)


def norm(x, h):
    """N_{K/Q}(x) = prod over odd a of sigma_a(x), a rational integer."""
    acc = [0] * h
    acc[0] = 1
    for a in range(1, 2 * h, 2):
        y = [0] * h
        for i, c in enumerate(x):
            if c:
                y = [u + v for u, v in zip(y, [c * t for t in rotm([1] + [0] * (h - 1), (a * i) % (2 * h), h)])]
        z = [0] * h
        for p, u in enumerate(acc):
            if not u:
                continue
            for q, w in enumerate(y):
                if not w:
                    continue
                k = p + q
                if k >= h:
                    z[k - h] -= u * w
                else:
                    z[k] += u * w
        acc = z
    return acc[0]


def embed_abs2(x, h, a):
    """|sigma_a(x)|^2 as a float, sigma_a : zeta -> zeta^a."""
    import cmath
    z = cmath.exp(1j * cmath.pi * a / h)
    return abs(sum(c * z ** i for i, c in enumerate(x))) ** 2


# ---------------------------------------------------------------- G1
print("G1  the peel identity   e_J(T'+{s}) = e_J(T') + zeta^s . e_{J-1}(T')")
bad = 0
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(1, 5):
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            for s in range(n):
                if s in T:
                    continue
                Q = sec(sorted(T + (s,)), hh)
                for J in range(1, t + 2):
                    lhs = Q[J] if J < len(Q) else [0] * hh
                    a = P[J] if J < len(P) else [0] * hh
                    b = rotm(P[J - 1], s, hh) if J - 1 < len(P) else [0] * hh
                    if lhs != [x + y for x, y in zip(a, b)]:
                        bad += 1
assert bad == 0, bad
print("    exact at n = 8, 16 for every fold-injective T, every s, every layer.   PASS G1")
print()

# ---------------------------------------------------------------- G2
print("G2  what the ultrametric gives for free.  layer J is FREE if SOME s in T has")
print("    v(e_J(T\\s)) != v(e_{J-1}(T\\s)).  C(t,J) odd closes the layer outright.")
print()
print("    %-4s %-5s %-9s %-9s %-11s %-11s %-9s %-8s" % (
    "n", "|T|", "sets", "layers", "C(t,J) odd", "free-ANY", "HARD", "closed"))
census = {}
for m in (3, 4, 5):
    n = 1 << m
    hh = n // 2
    prof = {}
    for t in range(1, min(hh, 5) + 1):
        for T in fold_sets(hh, t):
            prof[T] = [valof(x, hh) for x in sec(list(T), hh)]
    for t in range(2, min(hh, 6) + 1):
        if m == 5 and t > 5:
            continue
        tot = cgate = freeany = hard = 0
        ns = 0
        for T in fold_sets(hh, t):
            ns += 1
            subs = [prof[tuple(c for c in T if c != s)] for s in T]
            for J in range(1, t):
                tot += 1
                if comb(t, J) % 2 == 1:
                    cgate += 1
                elif any(vs[J] != vs[J - 1] for vs in subs):
                    freeany += 1
                else:
                    hard += 1
        census[(n, t)] = (tot, cgate, freeany, hard)
        print("    %-4d %-5d %-9d %-9d %-11d %-11d %-9d %-8s" % (
            n, t, ns, tot, cgate, freeany, hard, "%.1f%%" % (100.0 * (tot - hard) / tot)))
assert census[(8, 3)][3] == 0 and census[(16, 3)][3] == 0 and census[(16, 5)][3] == 0
assert census[(32, 5)] == (559104, 279552, 246784, 32768)
assert census[(16, 4)][3] == census[(16, 4)][0]      # |T| = 4: nothing is free
assert census[(32, 4)][3] == census[(32, 4)][0]
assert census[(16, 6)] == (8960, 3584, 0, 5376)      # |T| = 6: 40.0 percent closed
print("    ODD |T|: closed at n = 8, 16; 94.1 percent at n = 32, |T| = 5.")
print("    EVEN |T|: 0 percent at |T| = 2, 4 and 40.0 percent at |T| = 6 -- the residue is")
print("    the CENTRAL layer of an even set, which is what G3-G7 attack.   PASS G2  [M]")
print()

# ---------------------------------------------------------------- G3
print("G3  at the central pair of an ODD-size T' the two records are CONJUGATE up to a unit:")
print("    (DUAL)  e_{j+1}(T') = zeta^{sigma(T')} . conj(e_j(T')),  |T'| = 2j+1.")
print()
print("    %-4s %-5s %-8s %-10s %-11s %-12s %-14s" % ("n", "|T'|", "sets", "DUAL", "v equal", "|N| equal", "|embed| equal"))
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(1, min(hh, 5) + 1, 2):
        ns = d = ve = ne = ae = 0
        for T in fold_sets(hh, t):
            ns += 1
            j = (t - 1) // 2
            P = sec(list(T), hh)
            ej, ej1 = P[j], P[j + 1]
            if rotm(conj(ej, hh), sum(T), hh) == ej1:
                d += 1
            if valof(ej, hh) == valof(ej1, hh):
                ve += 1
            if ns <= 60:
                if abs(norm(ej, hh)) == abs(norm(ej1, hh)):
                    ne += 1
                if all(abs(embed_abs2(ej, hh, a) - embed_abs2(ej1, hh, a)) < 1e-6
                       for a in range(1, 2 * hh, 2)):
                    ae += 1
        k = min(ns, 60)
        assert d == ns and ve == ns and ne == k and ae == k, (n, t, d, ve, ne, ae, ns)
        print("    %-4d %-5d %-8d %-10s %-11s %-12s %-14s" % (
            n, t, ns, "%d/%d" % (d, ns), "%d/%d" % (ve, ns), "%d/%d" % (ne, k), "%d/%d" % (ae, k)))
print("    the ratio e_{j+1}/e_j is a unit at 2 AND at every archimedean place.   PASS G3  [P]")
print()

# ---------------------------------------------------------------- G4
print("G4  the Kronecker dichotomy:   u = e_{j+1}/e_j integral  <=>  u in mu_{2h}")
print("    <=>  the ideal (e_j(T')) is stable under complex conjugation.")
print()
print("    %-4s %-5s %-8s %-12s %-12s %-10s" % ("n", "|T'|", "sets", "u integral", "u in mu_2h", "identical"))
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(1, min(hh, 7) + 1, 2):
        ns = inte = rou = agree = 0
        for T in fold_sets(hh, t):
            ns += 1
            j = (t - 1) // 2
            P = sec(list(T), hh)
            ej, ej1 = P[j], P[j + 1]
            isint = isinstance(divide(ej1, ej, hh), list)
            isrou = any([sg * x for x in rotm(ej, s, hh)] == ej1
                        for s in range(2 * hh) for sg in (1, -1))
            inte += isint
            rou += isrou
            agree += (isint == isrou)
        assert agree == ns, (n, t, agree, ns)
        print("    %-4d %-5d %-8d %-12d %-12d %-10s" % (n, t, ns, inte, rou, "YES"))
print("    exact linear solve over Q; no disagreement anywhere.   PASS G4  [P]+[T]")
print()

# ---------------------------------------------------------------- G5 / G6
print("G5  ROOT OF UNITY == REFLECTIVE, and the closed count  2h . C((h-2)/2, j) . 2^j.")
print("G6  reflective => the vanishing partner s_v collides with T' mod h  =>  no fold-")
print("    injective extension.  [P]")
print()
print("    %-4s %-5s %-7s %-7s %-10s %-12s %-14s" % (
    "n", "|T'|", "ROU", "reflect", "identical", "closed form", "s_v = mu = c"))
for m in (3, 4, 5):
    n = 1 << m
    hh = n // 2
    top = 7 if m < 5 else 3
    for t in range(1, min(hh, top) + 1, 2):
        j = (t - 1) // 2
        R = set()
        F = set()
        sok = True
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            sv = rou_exponent(P[j], P[j + 1], hh)
            mu = reflective(T, n)
            if sv is not None:
                R.add(T)
            if mu is not None:
                F.add(T)
                if sv is None or (sv - mu) % hh != 0 or not any((c - sv) % hh == 0 for c in T):
                    sok = False
        f = 2 * hh * comb((hh - 2) // 2, j) * (2 ** j)
        assert R == F, (n, t)
        assert f == len(F), (n, t, f, len(F))
        assert sok, (n, t)
        print("    %-4d %-5d %-7d %-7d %-10s %-12s %-14s" % (
            n, t, len(R), len(F), "YES", "%d ok" % f, "YES"))
print("    PASS G5  [T]     PASS G6  [P]")
print()

# ---------------------------------------------------------------- G7 / G8
print("G7  the residue: (K1)-central follows from  (SCC)  conj(e_j(T')) = zeta^{-m} e_j(T')")
print("    =>  sigma(T') - m = c (mod h) for some c in T'.   verified, NOT proved.")
print("G8  the parity obstruction  [P]:  e_{j+1}(T'+{s}) = 0  =>  v(e_j(T')) = sigma(T'+{s}) (mod 2).")
print()
hits = bad = 0
n, hh = 8, 4
for t in (3, 5):
    for T in combinations(range(n), t):
        j = (t - 1) // 2
        P = sec(list(T), hh)
        ej = P[j]
        if not any(ej):
            continue
        sg = sum(T)
        for s in range(n):
            if s in T:
                continue
            if any(sec(sorted(T + (s,)), hh)[j + 1]):
                continue
            hits += 1
            want = [-x for x in rotm(ej, (s - sg) % (2 * hh), hh)]
            if valof(ej, hh) % 2 != (sg + s) % 2 or conj(ej, hh) != want:
                bad += 1
assert hits == 88 and bad == 0, (hits, bad)
print("    all %d genuine vanishing instances at n = 8 obey it; violations: %d." % (hits, bad))
scc = 0
tot = 0
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(1, min(hh, 5) + 1, 2):
        j = (t - 1) // 2
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            mm = next((mo for mo in range(2 * hh)
                       if conj(P[j], hh) == rotm(P[j], -mo, hh)), None)
            if mm is None:
                continue
            tot += 1
            if any((c - (sum(T) - mm)) % hh == 0 for c in T):
                scc += 1
            assert valof(P[j], hh) % 2 == mm % 2, (T, mm)      # (CP)
assert scc == tot and tot > 0, (scc, tot)
print("    (SCC) holds in all %d self-conjugate instances at n = 8, 16; (CP) m = v(e_j) mod 2 too." % tot)
fire = ok = ns = 0
n, hh, t = 16, 8, 6
for T in fold_sets(hh, t):
    ns += 1
    j = (t - 2) // 2
    f = False
    for s in T:
        for sp in T:
            if sp == s or (s - sp) % 2 == 0:
                continue
            P2 = sec([c for c in T if c not in (s, sp)], hh)
            if valof(P2[j], hh) < valof(P2[j - 1], hh):
                f = True
                break
        if f:
            break
    fire += f
    if f and any(sec(list(T), hh)[t // 2]):
        ok += 1
assert fire == 1024 and ok == fire, (fire, ok, ns)
print("    the parity sieve fires on %d of %d fold-injective 6-sets at n = 16 (%.1f%%), sound." % (
    fire, ns, 100.0 * fire / ns))
print("    PASS G7  [T]     PASS G8  [P]")
print()
# ---------------------------------------------------------------- G9
print("G9  (a) the equivalence at n = 64 (asserted from scratch run stress64.py -> s64.log):")
print("        |T'| = 3: 1860 fold-inj sets containing 0, 90 root-of-unity = 90 reflective")
print("        |T'| = 5: 503440 sets,                   2100 root-of-unity = 2100 reflective")
print("        |T'| = 7: 400000 random sets,             225 root-of-unity = 225 reflective")
print("        (SCC) holds in every one; no RSC or SCC counterexample at h = 32.")
for tt, cc in ((3, 90), (5, 2100), (7, None)):
    jj = (tt - 1) // 2
    if cc is not None:                       # closed form x (#translates containing 0)/2h
        assert 2 * 32 * comb((32 - 2) // 2, jj) * (2 ** jj) * tt // 64 == cc, (tt, cc)
print("    (b) is fold-injectivity essential?  scan ALL odd subsets of Z/n, fold-injective or not:")
print()
print("    %-4s %-5s %-9s %-10s %-9s %-24s" % ("n", "|T'|", "subsets", "self-conj", "reflect", "self-conj not reflective"))
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(3, min(n, 7) + 1, 2):
        sc = set()
        rf = set()
        ns = 0
        for T in combinations(range(n), t):
            ns += 1
            j = (t - 1) // 2
            x = sec(list(T), hh)[j]
            if not any(x):
                continue
            if any(conj(x, hh) == rotm(x, -mo, hh) for mo in range(2 * hh)):
                sc.add(T)
            if reflective(T, n) is not None:
                rf.add(T)
        extra = sorted(sc - rf)
        assert not (rf - sc), (n, t)          # reflective => self-conjugate, always  [G6 proof]
        assert all(not foldinj(T, n) for T in extra), (n, t)
        print("    %-4d %-5d %-9d %-10d %-9d %-24s" % (
            n, t, ns, len(sc), len(rf),
            "%d, all NON-fold-inj" % len(extra) if extra else "none"))
print("    every counterexample violates fold-injectivity; the converse never fails.   PASS G9")
print()
print("NOTE  [X]  An attempt to reduce (SCC) to a valuation-free count on Z/h via Lam-Leung is")
print("      WRONG and is retracted.  The relation module of the 2h-th roots of unity is spanned")
print("      by zeta^c + zeta^{c+h}, so a vanishing integer combination obeys a_c = a_{c+h}, not")
print("      a_c + a_{c+h} = 0.  The correct shadow is the SIGNED difference N_y - N_{y+h} -- i.e.")
print("      the coefficient vector of e_j in the basis 1..zeta^{h-1} -- which is the hypothesis")
print("      restated, not a weakening.  The sum version N_y + N_{y+h} gives a statement that is")
print("      FALSE: B = {0,1,2,4,6} in Z/8 has symmetric pair-sums with m = 0 yet sigma(B) - m = 5")
print("      is not in B (scratch run shadow2.py).  What Lam-Leung DOES give, correctly, is")
print("      e_J(T) = 0  <=>  the J-subset sums of T are equidistributed between every antipodal")
print("      pair of residues mod 2h.")
print()
print("PASS G1 G2 G3 G4 G5 G6 G7 G8 G9")
print()
print("(K1) is NOT proved.  The free/gate argument closes odd |T| at n <= 16 and 94.1 percent at")
print("n = 32; on even |T| the residue is the central layer, and there (K1) reduces to (SCC).")
print("**The prize is not proved.**")
