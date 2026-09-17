"""NS1003 -- WHY EVERY FACE IS BLIND: CM CONJUGATION IS IN EVERY DECOMPOSITION GROUP.

Runtime approximately 3 min.  Stdlib only.  Written for the question "what is the structural
condition for the hard cases -- what are they, what causes them, where do they appear, in which
faces".  This file does not prove (K1) or (RSC).  It isolates ONE mechanism and shows that it
accounts for the campaign's blind faces, and it measures the two faces that are NOT blind.

THE CONDITION.  Two involutions act on the object:

    (A)  sigma : zeta -> -zeta      (c -> c+h, the ANTIPODAL map)
    (B)  kappa : zeta -> zeta^{-1}  (COMPLEX CONJUGATION)

Lam-Leung says the fixed locus of (A) -- antipodally closed multisets -- is EXACTLY the zero set,
and fold-injectivity bans it by hypothesis.  The obstruction, however, lives on the fixed locus of
(B), which the hypothesis does not touch.  That mismatch is the difficulty: the hypothesis bans the
fixed points of one involution while every instrument dies on the fixed points of the other.

THE CAUSE.  K = Q(zeta_{2h}) is a CM field and kappa lies in the decomposition group of EVERY
place: at each archimedean place it IS the local complex conjugation, and at the ramified prime
conj(pi) = -zeta^{-1} pi is an associate of pi.  Hence every instrument that factors through the
absolute values |.|_w is CONSTANT on conjugation-symmetric data.  This is one theorem applied face
by face, not a sequence of independent failures -- and it retro-predicts the graveyard
(Stickelberger and descendants, Lee-Yang, Mahler-Lehmer, Cassels/CMS, Galerkin energy, the
norm/Liouville argument, Coleman-Iwasawa).

WHERE.  By (DUAL) e_j and e_{t-j} are conjugate up to a root of unity, so the valuation profile is
a palindrome and the issues sit at its FIXED POINT: t odd, the central pair (J, J-1),
J = (t+1)/2 -- exactly where C(t,J) = C(t,J-1), exactly where the energy gate's coercive term
vanishes, exactly where complementation on subsets has its unique fixed point.

B1  RAMIFIED FACE BLIND.  v(e_J(T)) = v(e_{J-1}(T)) for EVERY fold-injective T of odd size.
B2  NORM/ARCHIMEDEAN FACE BLIND.  |N(e_J(T))| = |N(e_{J-1}(T))| identically.
B3  ODD SPLIT FACE SIGHTED.  Despite B1 and B2 the ideals usually DIFFER: the ratio is a root of
    unity in only a minority of cases.  At a completely split odd p (p = 1 mod 2h, the prize's
    case) the decomposition group is trivial, so kappa MOVES the primes above p and v_q can
    separate x from conj(x).  That face is field-dependent, which is why the campaign's field
    content concentrates in O3/TIV ("the arithmetic of the given instance").
B4  (RSC) IS AN EXACT BICONDITIONAL HERE.  ratio in mu_{2h}  <=>  T reflective, with ZERO in both
    off-diagonal cells, over the full census at (h,t) = (8;3,5,7) and (16;3,5).
    NOTE the fence: this is h <= 16 only, and this campaign's ledger holds three laws that were
    exhaustively true at h <= 16 and false later (bounded_flip_weight, teichmuller_avoidance,
    three_adic_unit_law).  Treat B4 as a measurement, not as evidence of a theorem.
B5  DILATION INVARIANCE.  v(e_j(mT)) = v(e_j(T)) for every odd m -- tau_m is a field automorphism
    and 2 is TOTALLY ramified, so there is one prime above it and tau_m must fix it.
B6  THE AFFINE QUOTIENT.  Consequently the depth landscape is a function on orbits of the affine
    group c -> mc+s (order 2h.h), not just of translations, giving a further h-fold-ish reduction
    on every census.  Measured below.

The test for "ratio is a root of unity" is complete and cheap: W_K = mu_{2h} for 2h = 0 mod 4, so
x/y in mu_{2h} iff x = zeta^a y for some a in [0,2h).  Cross-checked against the adjoint
divisibility test (N(y) | x.prod_{m!=1} tau_m(y)) -- the two agree exactly.
"""
import itertools, math, random

def mul(a, b, h):
    r = [0]*(2*h)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj: r[i+j] += ai*bj
    for i in range(2*h-1, h-1, -1):
        if r[i]: r[i-h] -= r[i]; r[i] = 0
    return r[:h]

def allej(T, h):
    poly = [[1]+[0]*(h-1)]
    for c in T:
        z = [0]*h; e = c % (2*h)
        if e < h: z[e] = 1
        else:     z[e-h] = -1
        new = [list(p) for p in poly] + [[0]*h]
        for d in range(len(poly)-1, -1, -1):
            t = mul(poly[d], z, h)
            for i in range(h): new[d+1][i] += t[i]
        poly = new
    return poly

def tau(a, m, h):
    r = [0]*h
    for i, ai in enumerate(a):
        if ai:
            e = (i*m) % (2*h)
            if e < h: r[e] += ai
            else:     r[e-h] -= ai
    return r

def val(a, h):
    """pi-adic valuation, pi = 1 - zeta.  (1-x)q = a in Z[x]/(x^h+1) has
       q_0 = a_0 - S/2 (S = sum a), q_i = q_0 + sum_{l<=i} a_l."""
    a = list(a); v = 0
    while True:
        if all(t == 0 for t in a): return math.inf
        S = sum(a)
        if S % 2: return v
        q0 = a[0] - S//2
        q = [0]*h; q[0] = q0; run = q0
        for i in range(1, h): run += a[i]; q[i] = run
        a = q; v += 1

def norm(a, h):
    p = [1]+[0]*(h-1)
    for m in range(1, 2*h, 2): p = mul(p, tau(a, m, h), h)
    return p[0]

def zpow(a, e, h):
    r = [0]*h
    for i, ai in enumerate(a):
        if ai:
            k = (i+e) % (2*h)
            if k < h: r[k] += ai
            else:     r[k-h] -= ai
    return r

def ratio_is_root_of_unity(x, y, h):
    for e in range(2*h):
        if zpow(y, e, h) == x: return True
    return False

def reflective(T, H):
    S = set(T)
    return any({(a-c) % H for c in S} == S for a in range(H))

def foldinj(H, h, t):
    return [T for T in itertools.combinations(range(H), t)
            if all(((c+h) % H) not in T for c in T)]

def scan(h, t, pool):
    H = 2*h; J = (t+1)//2
    n = vEq = nEq = unit = u_and_r = u_not_r = r_not_u = 0
    for T in pool:
        P = allej(T, h); x, y = P[J], P[J-1]
        if all(c == 0 for c in x) or all(c == 0 for c in y): continue
        n += 1
        if val(x, h) == val(y, h): vEq += 1
        if abs(norm(x, h)) == abs(norm(y, h)): nEq += 1
        u = ratio_is_root_of_unity(x, y, h); r = reflective(T, H)
        if u: unit += 1
        if u and r: u_and_r += 1
        if u and not r: u_not_r += 1
        if r and not u: r_not_u += 1
    return dict(n=n, vEq=vEq, nEq=nEq, unit=unit, u_and_r=u_and_r,
                u_not_r=u_not_r, r_not_u=r_not_u)

# ---------------------------------------------------------------- B1-B4, full census
EXPECT = {(8,3):  dict(n=448,    unit=96),
          (8,5):  dict(n=1792,   unit=192),
          (8,7):  dict(n=1024,   unit=128),
          (16,3): dict(n=4480,   unit=448),
          (16,5): dict(n=139776, unit=2688)}
tot_pairs = 0
RESULT = {}
for (h, t), exp in sorted(EXPECT.items()):
    pool = foldinj(2*h, h, t)
    d = scan(h, t, pool)
    RESULT[(h, t)] = d
    tot_pairs += d['n']
    assert d['n'] == exp['n'],       (h, t, 'census size', d['n'], exp['n'])
    assert d['vEq'] == d['n'],       (h, t, 'B1 ramified face NOT blind', d)
    assert d['nEq'] == d['n'],       (h, t, 'B2 norm face NOT blind', d)
    assert d['unit'] == exp['unit'], (h, t, 'unit-ratio count', d['unit'], exp['unit'])
    assert d['u_not_r'] == 0,        (h, t, 'B4 counterexample: unit ratio, NOT reflective', d)
    assert d['r_not_u'] == 0,        (h, t, 'B4 counterexample: reflective, ratio not a unit', d)
    print('PASS B1-B4  h=%2d t=%d  census=%6d  v equal=%6d  |N| equal=%6d  '
          'unit-ratio=%5d (all reflective)  ideals differ=%6d'
          % (h, t, d['n'], d['vEq'], d['nEq'], d['unit'], d['n']-d['unit']))
print('PASS B1  ramified face blind on %d/%d central pairs' % (tot_pairs, tot_pairs))
print('PASS B2  norm face blind on %d/%d central pairs' % (tot_pairs, tot_pairs))

# ---------------------------------------------------------------- B3 the sighted fraction
h, t = 16, 5
d = RESULT[(h, t)]                      # reuse; re-scanning would double the runtime
frac = (d['n']-d['unit'])/d['n']
assert frac > 0.95, ('B3 odd face sighted fraction', frac)
print('PASS B3  odd split face separates %d/%d = %.4f of central pairs at h=16,t=5'
      % (d['n']-d['unit'], d['n'], frac))

# ---------------------------------------------------------------- B4 widened by sampling
random.seed(20260917)
for h, t in ((16, 7), (32, 5)):
    H = 2*h; J = (t+1)//2; bad = 0; n = 0
    for _ in range(4000):
        pairs = random.sample(range(h), t)
        T = tuple(sorted(p + h*random.randint(0, 1) for p in pairs))
        P = allej(T, h); x, y = P[J], P[J-1]
        if all(c == 0 for c in x) or all(c == 0 for c in y): continue
        n += 1
        u = ratio_is_root_of_unity(x, y, h); r = reflective(T, H)
        if u != r: bad += 1
        assert val(x, h) == val(y, h), ('B1 sampled', h, t, T)
    assert bad == 0, ('B4 sampled counterexample', h, t, bad)
    print('PASS B4  sampled h=%2d t=%d: %d pairs, unit-ratio <=> reflective, %d mismatches' % (h, t, n, bad))

# ---------------------------------------------------------------- B5 dilation invariance
h = 8; H = 16; checks = 0
for T in foldinj(H, h, 4):
    P = allej(T, h)
    for m in range(1, H, 2):
        mT = tuple(sorted((m*c) % H for c in T))
        Q = allej(mT, h)
        for j in (1, 2, 3, 4):
            assert val(P[j], h) == val(Q[j], h), ('B5', T, m, j)
            checks += 1
assert checks == 35840, checks
print('PASS B5  dilation invariance v(e_j(mT)) = v(e_j(T)): %d checks, 0 mismatches' % checks)

# ---------------------------------------------------------------- B6 the affine quotient
H = 16
print('PASS B6  affine quotient at h=8:')
EXP6 = {3: (448, 28, 6), 4: (1120, 70, 12), 5: (1792, 112, 17), 6: (1792, 112, 17)}
for t, (et, etr, eaf) in EXP6.items():
    F = foldinj(H, 8, t)
    tr = len({min(tuple(sorted((c+s) % H for c in T)) for s in range(H)) for T in F})
    af = len({min(tuple(sorted((m*c+s) % H for c in T))
                  for s in range(H) for m in range(1, H, 2)) for T in F})
    assert (len(F), tr, af) == (et, etr, eaf), (t, len(F), tr, af)
    print('            |T|=%d: %5d sets -> %3d translation orbits -> %2d affine orbits (%.1fx further)'
          % (t, len(F), tr, af, tr/af))

print()
print('ALL PASS.  The blind faces are blind for one reason; the sighted faces are the odd split')
print('prime (field-dependent) and the combinatorial/ideal one (prime-free).  Nothing here proves')
print('(K1), (RSC) or (DEPTH2).  The prize is not proved.')
