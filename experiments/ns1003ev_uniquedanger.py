"""NS1003 -- THE DANGEROUS POINT IS UNIQUE, AND ON THE REFLECTIVE LOCUS IT IS PROHIBITED.

Runtime approximately 60 s.  Stdlib only.  Analytic continuation of GALERKIN_ENERGY_GATE section 6
and of ns1003eu.  Two new links in the (K1) chain: the quantifier over the extension point s
COLLAPSES TO ONE POINT (U3), and on the reflective locus that point is provably inadmissible (U4),
by a fixed-point argument that uses fold-injectivity exactly once and exactly where it is needed.

SETTING.  The free gate (C(t,j) odd) and the energy gate leave ONE layer: |T| = t even, j = t/2.
Peel a point, T = T' + {s}, so |T'| = 2J-1 is odd with J = t/2.  Write x = e_J(T'),
y = e_{J-1}(T'), sigma = sigma(T'), H = 2h.

U1  DUALITY (exact, no hypothesis):   conj(e_J(T')) = zeta^{-sigma} e_{J-1}(T'),  i.e.
    y = zeta^sigma conj(x).  So the two records in the peel are conjugates up to a rotation.

U2  THE VANISHING CONDITION.  e_J(T) = x + zeta^s y = x + zeta^{s+sigma} conj(x), hence
        e_J(T) = 0   <=>   x = zeta^m conj(x)   with   m = s + sigma + h.
    So T' must be SELF-CONJUGATE, and the rotation m is pinned by s.

U3  THE DANGEROUS POINT IS UNIQUE.  Solving for s: the only extension point that can annihilate
    the record is
        s* = m - sigma - h   (mod H),
    ONE point out of H.  The quantifier "for all s" collapses to a single arithmetic value.

U4  ON THE REFLECTIVE LOCUS, s* IS PROHIBITED -- proof, not measurement:
      (a) if T' = a - T' with |T'| odd then 2 sigma = a|T'| forces a EVEN;
      (b) e_J(a - T') = zeta^{aJ} conj(e_J(T')), so m = aJ;
      (c) the reflection c -> a-c on Z/2^{k+1} has EXACTLY TWO fixed points, a/2 and a/2 + h,
          and they are ANTIPODAL to each other;
      (d) T' is reflection-invariant of ODD size, and the non-fixed points pair up, so T' contains
          an ODD number of fixed points -- i.e. exactly one;
      (e) s* is the OTHER one.  Hence s* + h is in T', so T' + {s*} contains an antipodal pair and
          is NOT fold-injective.  QED
    Every one of (a)-(e) is checked below on the full census.

U5  (DAP), the residue.  Off the reflective locus the same statement -- "s* is never admissible" --
    is a CONJECTURE.  Measured here: 0 of 2688 self-conjugate T' admit their dangerous point.  With
    (RSC) (self-conjugate => reflective) it follows from U4; (DAP) is the weaker thing actually
    needed, since it only asks about ONE point rather than classifying a locus.

U6  A CORRECTION to ns1003eu.  That harness reported the self-conjugate locus as "rotation x (real
    or purely imaginary)".  Purely imaginary is redundant (i = zeta^{h/2}, so it is a rotation of a
    real), and more importantly the clean statement carries the RAMIFIED factor:
        x = zeta^b pi^e beta, beta real,   and   m == e == v(x)  (mod 2).
    "Rotation x real" holds exactly when e is EVEN.  m ODD is possible in general -- pi itself has
    conj(pi) = zeta^{h-1} pi, i.e. m = 1-h, odd -- and is checked below.  The locus measured in
    ns1003eu happened to have e even throughout, which is why the simplification held there.

This proves nothing about (K1) in general.  It closes the reflective case and reduces the rest to
one point.
"""
import itertools, math

def build(T, h, upto):
    HH = 2*h
    poly = [[0]*h for _ in range(upto+2)]; poly[0][0] = 1; cur = 0
    for c in T:
        e = c % HH
        for d in range(min(cur, upto), -1, -1):
            src = poly[d]
            if not any(src): continue
            dst = poly[d+1]
            for i in range(h):
                v = src[i]
                if v:
                    k = i + e
                    if k < h:    dst[k] += v
                    elif k < HH: dst[k-h] -= v
                    else:        dst[k-HH] += v
        cur += 1
    return poly

def rot(y, e, h):
    HH = 2*h; z = [0]*h
    for i, v in enumerate(y):
        if v:
            k = (i+e) % HH
            if k < h: z[k] += v
            else:     z[k-h] -= v
    return z

def conj(a, h):
    HH = 2*h; z = [0]*h
    for i, v in enumerate(a):
        if v:
            k = (-i) % HH
            if k < h: z[k] += v
            else:     z[k-h] -= v
    return z

def val(a, h):
    a = list(a); v = 0
    while True:
        if all(t == 0 for t in a): return math.inf
        S = sum(a)
        if S % 2: return v
        q0 = a[0] - S//2; q = [0]*h; q[0] = q0; run = q0
        for i in range(1, h): run += a[i]; q[i] = run
        a = q; v += 1

def selfconj_rot(x, h):
    cx = conj(x, h)
    for e in range(2*h):
        if rot(cx, e, h) == x: return e
    return None

def run(h, tprime, J):
    H = 2*h
    n = dual = sc = uniq = adm = 0
    refl = a_even = m_aJ = one_fp = s_other = 0
    mv = 0
    for T2 in itertools.combinations(range(H), tprime):
        if any(((c+h) % H) in T2 for c in T2): continue
        P = build(T2, h, J); x, y = P[J], P[J-1]
        if not any(x) or not any(y): continue
        n += 1
        sig = sum(T2)
        if rot(conj(x, h), sig % H, h) == y: dual += 1          # U1
        m = selfconj_rot(x, h)
        if m is None: continue
        sc += 1
        if (m % 2) == (val(x, h) % 2): mv += 1                  # U6: m == v(x) mod 2
        s_star = (m - sig - h) % H
        hits = [s for s in range(H) if rot(conj(x, h), (s+sig+h) % H, h) == x]
        if hits == [s_star]: uniq += 1                          # U3
        if (s_star not in T2) and all(((c+h) % H) != s_star for c in T2):
            adm += 1                                            # U5 (should stay 0)
        S = set(T2)
        A = [a for a in range(H) if {(a-c) % H for c in S} == S]
        if A:
            refl += 1; a = A[0]
            if a % 2 == 0: a_even += 1                          # U4(a)
            if (a*J) % H == m % H: m_aJ += 1                    # U4(b)
            fps = [c for c in range(H) if (2*c) % H == a % H]    # U4(c)
            inT = [c for c in fps if c in S]
            if len(fps) == 2 and len(inT) == 1: one_fp += 1     # U4(d)
            if len(fps) == 2 and s_star in fps and s_star not in S: s_other += 1  # U4(e)
    return dict(n=n, dual=dual, sc=sc, uniq=uniq, adm=adm, refl=refl,
                a_even=a_even, m_aJ=m_aJ, one_fp=one_fp, s_other=s_other, mv=mv)

TOT = {}
for h, tp, J in ((8, 3, 2), (8, 5, 3), (8, 7, 4), (16, 3, 2), (16, 5, 3)):
    d = run(h, tp, J)
    assert d['dual'] == d['n'],        ('U1 duality fails', h, tp, d)
    assert d['uniq'] == d['sc'],       ('U3 dangerous point not unique', h, tp, d)
    assert d['mv'] == d['sc'],         ('U6 m != v(x) mod 2', h, tp, d)
    assert d['a_even'] == d['refl'],   ('U4a axis not even', h, tp, d)
    assert d['m_aJ'] == d['refl'],     ('U4b m != aJ', h, tp, d)
    assert d['one_fp'] == d['refl'],   ('U4d not exactly one fixed point in T', h, tp, d)
    assert d['s_other'] == d['refl'],  ('U4e s* is not the other fixed point', h, tp, d)
    assert d['adm'] == 0,              ('U5 DAP COUNTEREXAMPLE: dangerous point admissible', h, tp, d)
    TOT[(h, tp)] = d
    print('PASS U1-U5  h=%2d |T\'|=%d  census=%6d  self-conj=%5d  reflective=%5d  '
          'dangerous-s admissible=%d' % (h, tp, d['n'], d['sc'], d['refl'], d['adm']))

N = sum(d['n'] for d in TOT.values()); SC = sum(d['sc'] for d in TOT.values())
RF = sum(d['refl'] for d in TOT.values())
print('PASS U1  duality y = zeta^sigma conj(x): %d/%d central pairs' % (N, N))
print('PASS U3  the dangerous point s* = m - sigma - h is UNIQUE: %d/%d' % (SC, SC))
print('PASS U4  reflective locus: a even, m = aJ, exactly one fixed point in T\', '
      's* is the other: %d/%d each' % (RF, RF))
print('PASS U5  (DAP) dangerous point never admissible: 0 counterexamples in %d self-conjugate sets' % SC)
print('PASS U6  m == v(x) (mod 2) on the self-conjugate locus: %d/%d'
      % (sum(d['mv'] for d in TOT.values()), SC))

# U6, the correction: m ODD exists -- pi itself
h = 16
pi = [1, -1] + [0]*(h-2)
m_pi = selfconj_rot(pi, h)
assert m_pi is not None and m_pi % 2 == 1, ('pi should be self-conjugate with m odd', m_pi)
assert m_pi % (2*h) == (1-h) % (2*h), (m_pi, (1-h) % (2*h))
print('PASS U6  pi = 1 - zeta is self-conjugate with m = 1-h = %d, ODD -- so "rotation x real"'
      % m_pi)
print('         is NOT the general form; x = zeta^b pi^e beta is, and e must be even for it.')

print()
print('ALL PASS.  The quantifier over the extension point collapses to ONE arithmetic value, and')
print('on the reflective locus that value is the reflection\'s other fixed point -- antipodal to a')
print('point of T\', so fold-injectivity forbids it.  The hypothesis is used exactly once, exactly')
print('there.  What remains is (RSC), or the weaker (DAP).  The prize is not proved.')
