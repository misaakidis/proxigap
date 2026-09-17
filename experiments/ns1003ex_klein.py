"""NS1003 -- A KLEIN SYMMETRY, AND THE FIRST UNCONDITIONAL GATE IN THE CHAIN.

Runtime approximately 3 min.  Stdlib only.  Continues THE_UNIQUE_DANGEROUS_POINT / RSC_REFUTED.
Everything here is elementary: Lam-Leung, complementation, and Kummer.  No Weber, no CM, no
conductor bound -- which is what distinguishes it from the structure theorem of ns1003eu.

THE SYMMETRY.  Let U = T' + {s} with |U| = 2J and e_J(U) = 0.  Write M_c for the number of
J-subsets of U with sum = c (mod H).  Two involutions act:

    Lam-Leung          M_c = M_{c+h}                       (vanishing <=> antipodal balance)
    complementation    M_c = M_{sigma(U) - c}              (S -> U\\S is a J-subset, |U| = 2J)

so M is invariant under the KLEIN four-group <t, r>, t(c) = c+h, r(c) = sigma(U) - c.

THE COUNT.  If sigma(U) is ODD then 2c = sigma(U) and 2c = sigma(U)+h are both unsolvable, so
neither r nor rt has a fixed point and EVERY orbit has size 4.  Hence 4 | C(2J,J).  By Kummer
v_2(C(2J,J)) = s_2(J) (adding J+J in base 2 carries once per 1-bit).  Therefore:

    K1  s_2(J) = 1  (J a power of two)   =>   sigma(U) is EVEN.

Equivalently, since sigma(U) = sigma(T') + s* and s* = m - sigma(T') - h, we have the identity
sigma(U) = m - h, so the gate reads: the self-conjugacy rotation m is EVEN whenever J is a power
of two.  Half the configurations are excluded outright, at every conductor.

K2  THE IDENTITY  sigma(U) = m - h  -- checked directly.
K3  THE REFINEMENT.  When sigma(U) is even, the r-fixed orbit O1 = {sigma/2, sigma/2 + h} has M
    EVEN: complementation is a fixed-point-free involution WITHIN each of those classes, because
    S = U\\S is impossible.  Hence C(2J,J) = 2 M_{O2} (mod 4) with O2 the rt-fixed orbit, so s_2(J)
    pins the parity of M on O2 exactly.
K4  THE GATE IS NON-VACUOUS, and sharply so.  The (RSC) refuter W1 of ns1003ew has m = 9, ODD --
    and its J is 5, with s_2(5) = 2, exactly where K1 permits odd m.  So K1 is not merely true, it
    predicts where the odd-m stratum (the one that broke (RSC)) can live.

This proves nothing about (K1)/(DAP).  It adds one unconditional necessary condition.
"""
import itertools

def s2(n): return bin(n).count('1')

def mk(h):
    H = 2*h
    def build(T, upto):
        poly = [[0]*h for _ in range(upto+2)]; poly[0][0] = 1; cur = 0
        for c in T:
            e = c % H
            for d in range(min(cur, upto), -1, -1):
                src = poly[d]
                if not any(src): continue
                dst = poly[d+1]
                for i in range(h):
                    v = src[i]
                    if v:
                        k = i + e
                        if k < h:   dst[k] += v
                        elif k < H: dst[k-h] -= v
                        else:       dst[k-H] += v
            cur += 1
        return poly
    def conj(a):
        z = [0]*h
        for i, v in enumerate(a):
            if v:
                k = (-i) % H
                if k < h: z[k] += v
                else:     z[k-h] -= v
        return z
    def rot(y, e):
        z = [0]*h
        for i, v in enumerate(y):
            if v:
                k = (i+e) % H
                if k < h: z[k] += v
                else:     z[k-h] -= v
        return z
    return H, build, conj, rot

# ---------------------------------------------------------------- K1, K2
EXPECT = {(8, 3): 96, (8, 5): 192, (8, 7): 128, (16, 3): 448, (16, 5): 2688}
tot = 0
for (h, tp), exp in sorted(EXPECT.items()):
    H, build, conj, rot = mk(h); J = (tp+1)//2
    sc = odd = ident = 0
    for T in itertools.combinations(range(H), tp):
        if any(((c+h) % H) in T for c in T): continue
        P = build(T, J); x = P[J]
        if not any(x): continue
        ms = [e for e in range(H) if rot(conj(x), e) == x]
        if not ms: continue
        sc += 1; m = ms[0]; sig = sum(T); s = (m - sig - h) % H
        sigU = (sig + s) % H
        if sigU % 2: odd += 1
        if sigU == (m - h) % H: ident += 1                       # K2
    assert sc == exp, (h, tp, sc, exp)
    assert ident == sc, (h, tp, 'K2 identity sigma(U) = m - h fails', ident, sc)
    if s2(J) == 1:
        assert odd == 0, (h, tp, 'K1 GATE VIOLATED: sigma(U) odd with J a power of two', odd)
    tot += sc
    print('PASS K1-K2  h=%2d |T\'|=%d J=%d s2(J)=%d  self-conj=%5d  sigma(U) odd=%4d  %s'
          % (h, tp, J, s2(J), sc, odd,
             'GATE APPLIES, 0 violations' if s2(J) == 1 else 'gate silent (s2>1)'))
print('PASS K2  identity sigma(U) = m - h on all %d self-conjugate sets' % tot)

# ---------------------------------------------------------------- K3 the refinement
h = 16; H, build, conj, rot = mk(h); tp = 5; J = 3
checked = 0
for T in itertools.islice((T for T in itertools.combinations(range(H), tp)
                           if all(((c+h) % H) not in T for c in T)), 4000):
    P = build(T, J); x = P[J]
    if not any(x): continue
    ms = [e for e in range(H) if rot(conj(x), e) == x]
    if not ms: continue
    sig = sum(T); s = (ms[0] - sig - h) % H; U = tuple(sorted(list(T)+[s]))
    if len(set(U)) != 2*J: continue
    sigU = sum(U) % H
    if sigU % 2: continue
    from math import comb
    M = {}
    for S in itertools.combinations(U, J):
        c = sum(S) % H; M[c] = M.get(c, 0) + 1
    o1 = (sigU//2) % H
    assert M.get(o1, 0) % 2 == 0, ('K3: M on the r-fixed orbit is ODD', T, o1, M.get(o1, 0))
    o2 = ((sigU+h)//2) % H
    assert (comb(2*J, J) - 2*M.get(o2, 0)) % 4 == 0, ('K3: C(2J,J) != 2 M_O2 mod 4', T)
    checked += 1
assert checked > 0
print('PASS K3  r-fixed orbit carries EVEN M, and C(2J,J) = 2 M_O2 (mod 4): %d cases' % checked)

# ---------------------------------------------------------------- K4 non-vacuity
h = 32; H, build, conj, rot = mk(h)
W1 = (1, 9, 18, 24, 29, 34, 36, 48, 57); J = 5
P = build(W1, J); x = P[J]
m = [e for e in range(H) if rot(conj(x), e) == x][0]
assert m % 2 == 1 and s2(J) == 2, (m, s2(J))
print('PASS K4  the (RSC) refuter W1 has m = %d (ODD) and J = %d with s2(J) = %d --' % (m, J, s2(J)))
print('         exactly the stratum K1 permits.  The gate predicts where odd m can live.')
print()
print('ALL PASS.  One unconditional necessary condition, at every conductor, from Lam-Leung +')
print('complementation + Kummer alone.  (K1), (DAP) and the prize are not proved.')
