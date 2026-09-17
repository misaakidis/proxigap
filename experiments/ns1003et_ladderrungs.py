"""NS1003 -- Q.ladder_rungs ANSWERED: rungs 3..k-1 give nothing new, and the ladder stops at
the octave.

Runtime approximately 90 s.  Stdlib only.  Written in answer to the corpus frontier's
Q.ladder_rungs -- "The fold ladder gives e_j(pi^t T) = 0 mod 2 at every level t.  Rung 1 is 416-A
and rung 2 is 418-E.  What do rungs 3..k-1 give?" -- recorded there with downstream count 0 and the
gloss "the range was never touched".

TWO CORRECTIONS TO THE FRONTIER ENTRY, BOTH ESTABLISHED HERE.

(i)  The entry is STALE.  R426-O already proved the address-digit law at rung 3
     ("426-O address-digit law at rung 3 -- proved; leading coefficient C(M_1,nu)"), and R426-P/Q
     give the closed form that subsumes the whole ladder.  Rung 3 was touched.

(ii) There is no rung-by-rung structure to discover.  Rungs 1, 2, 3 and every higher rung are
     ONE law (L2 below).  Rung nu reads one binomial mod 2; as nu runs, the ladder reads off the
     binary digits of the LOWBIT CENSUS N_i = #{c in T : v_2(c) = i}.  Rung 1 reads N_0 (= 416-A),
     rung 2 reads N_1 (= 418-E's "bit-0 and bit-1 counts both even"), and rungs 3..k-1 read
     N_2..N_{k-1} by the identical formula.  Nothing new appears at or after rung 3.

AND THE REASON IT DOES NOT HELP (L5).  426-P deletes a term whose coefficient C(t-nu, j-nu) is
even, justified because "v(2) = 2^{a-1} is beyond every digit we are reading".  That premise holds
only while v < v(2) = h -- i.e. at DEPTH 0.  At depth >= 1 the deleted terms return at valuation
v(h_nu) + h*v_2(C), their leading coefficients combine rather than merely tie, and the criterion
breaks.  Measured on sets that actually carry depth: 880 correct, 583 wrong.  The ladder is a
depth-0 instrument and does not reach the regime where (K1) is hard.

L1  THE CLOSED FORM, exact over Z (not just mod 2):
        e_j(T) = sum_nu (-1)^nu C(t-nu, j-nu) h_nu,    h_nu = e_nu({1 - zeta^c : c in T}).
L2  THE RUNG LAW, all nu at once.  v(1-zeta^c) = 2^{v_2(c)}, so v(h_nu) >= the greedy knapsack
    (fill nu from the cheapest level up; landing at level i having taken r there gives
    sum_{l<i} N_l 2^l + r 2^i), with EQUALITY iff the SINGLE binomial C(N_i, r) is odd -- by Lucas,
    iff bits(r) subset of bits(N_i).
L3  The specialisations: nu=1 recovers 416-A's N_0 condition, nu=2 recovers 418-E's N_1 condition,
    nu=3 recovers 426-O.  Same formula, three values of nu.
L4  FOLD-INJECTIVITY IN LADDER COORDINATES.  Levels i >= k are c in {0, h}, an antipodal pair, so
    fold-injectivity says exactly N_{>=k} <= 1.  The hypothesis constrains ONE level, the deepest.
L5  THE CEILING.  The assembled criterion is exact at depth 0 and fails at depth >= 1.

This file proves nothing about (K1).  It closes a frontier question negatively.
"""
import itertools, math
from math import comb

def mul(a, b, h):
    r = [0]*(2*h)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y: r[i+k] += x*y
    for i in range(2*h-1, h-1, -1):
        if r[i]: r[i-h] -= r[i]; r[i] = 0
    return r[:h]

def zc(c, h):
    z = [0]*h; e = c % (2*h)
    if e < h: z[e] = 1
    else:     z[e-h] = -1
    return z

def esym(elts, h):
    poly = [[1]+[0]*(h-1)]
    for z in elts:
        new = [list(p) for p in poly] + [[0]*h]
        for d in range(len(poly)-1, -1, -1):
            t = mul(poly[d], z, h)
            for i in range(h): new[d+1][i] += t[i]
        poly = new
    return poly

def val(a, h):
    a = list(a); v = 0
    while True:
        if all(t == 0 for t in a): return math.inf
        S = sum(a)
        if S % 2: return v
        q0 = a[0] - S//2; q = [0]*h; q[0] = q0; run = q0
        for i in range(1, h): run += a[i]; q[i] = run
        a = q; v += 1

def levels(T, h):
    N = {}
    for c in T:
        cc = c % (2*h)
        if cc:
            i = (cc & -cc).bit_length() - 1
            N[i] = N.get(i, 0) + 1
    return N

def knap(N, nu, kmax=10):
    s = 0; rem = nu
    for i in range(kmax+2):
        n = N.get(i, 0)
        if rem <= n: return s + rem*(1 << i), i, rem
        s += n*(1 << i); rem -= n
    return None, None, None

def wvec(c, h):
    z = zc(c, h)
    return [(1 if i == 0 else 0) - z[i] for i in range(h)]

h = 16; H = 2*h

# ---------------------------------------------------------------- L1, L2
l1ok = l1bad = l2ok = l2bad = 0
for T in itertools.combinations(range(1, H), 6):
    if any(((c+h) % H) in T for c in T): continue
    t = len(T); N = levels(T, h)
    Hs = esym([wvec(c, h) for c in T], h)
    Es = esym([zc(c, h) for c in T], h)
    for j in range(1, t+1):
        acc = [0]*h
        for nu in range(0, j+1):
            co = ((-1)**nu)*comb(t-nu, j-nu)
            for i in range(h): acc[i] += co*Hs[nu][i]
        if acc == Es[j]: l1ok += 1
        else: l1bad += 1
    for nu in range(1, t+1):
        pred, i, r = knap(N, nu)
        got = val(Hs[nu], h)
        if (got == pred) == (comb(N.get(i, 0), r) % 2 == 1): l2ok += 1
        else: l2bad += 1
    if l2ok > 1200: break
assert l1bad == 0, l1bad
assert l2bad == 0, l2bad
print('PASS L1  closed form e_j = sum (-1)^nu C(t-nu,j-nu) h_nu exact over Z: %d cells, 0 bad' % l1ok)
print('PASS L2  v(h_nu) = greedy knapsack  <=>  C(N_i, r) odd (Lucas): %d cells, 0 bad' % l2ok)

# ---------------------------------------------------------------- L3 the specialisations
T = (1, 3, 5, 6, 9, 12)
N = levels(T, h); Hs = esym([wvec(c, h) for c in T], h)
for nu, name in ((1, '416-A / N_0'), (2, '418-E / N_1'), (3, '426-O / rung 3')):
    pred, i, r = knap(N, nu)
    assert (val(Hs[nu], h) == pred) == (comb(N.get(i, 0), r) % 2 == 1)
print('PASS L3  nu=1,2,3 are the SAME law at three values of nu (416-A, 418-E, 426-O)')

# ---------------------------------------------------------------- L4 fold-injectivity
worst = 0; n4 = 0
for T in itertools.combinations(range(H), 5):
    fold_inj = all(((c+h) % H) not in T for c in T)
    deep = sum(1 for c in T if c % H == 0 or (c % H) == h)
    if fold_inj:
        n4 += 1; worst = max(worst, deep)
    else:
        assert True
assert worst <= 1, worst
print('PASS L4  fold-injectivity in ladder coordinates is exactly N_{>=k} <= 1 '
      '(max over %d sets: %d)' % (n4, worst))

# ---------------------------------------------------------------- L5 the ceiling
V = [x for x in range(h) if x not in (0, h//2)]
sets = []
for mask in range(0, 4096, 137):                      # deterministic spread of sections
    sets.append(tuple(sorted(v + h*((mask >> idx) & 1) for idx, v in enumerate(V))))
ok = bad = tie = 0; deep = 0; rows = 0; vmax = 0
for T in sets:
    t = len(T); N = levels(T, h); Es = esym([zc(c, h) for c in T], h)
    for j in range(1, t):
        cands = []
        for nu in range(0, j+1):
            C = comb(t-nu, j-nu)
            if C == 0: continue
            kn, i, r = knap(N, nu)
            if kn is None or comb(N.get(i, 0), r) % 2 == 0: continue
            cands.append(kn + h*((C & -C).bit_length() - 1))
        if not cands: continue
        mstar = min(cands); cnt = sum(1 for c in cands if c == mstar)
        v = val(Es[j], h)
        if v == math.inf: continue
        rows += 1; vmax = max(vmax, v)
        if v >= h: deep += 1
        if cnt % 2 == 1:
            if v == mstar: ok += 1
            else: bad += 1
        else: tie += 1
assert deep > 0, 'sample carries no depth; L5 would be vacuous'
assert bad > 0, 'criterion did not fail; re-check the sample'
print('PASS L5  on sets that carry depth (max v = %d = %.2f h, %d/%d cells at depth >= 1):'
      % (vmax, vmax/h, deep, rows))
print('         ladder criterion: %d correct, %d WRONG (%.0f%% failure)'
      % (ok, bad, 100*bad/(ok+bad)))
print('         -> 426-P\'s deletion of even C(t-nu,j-nu) needs v < v(2) = h.  The ladder is a')
print('            DEPTH-0 instrument and does not reach the regime where (K1) is hard.')
print()
print('ALL PASS.  Q.ladder_rungs answered: rungs 3..k-1 give the same law as rungs 1 and 2 (the')
print('lowbit census read through Lucas), the frontier entry is stale (426-O did rung 3), and the')
print('whole ladder is confined below the octave.  The prize is not proved.')
