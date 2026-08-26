#!/usr/bin/env python3
"""R543 - the readout is a PALINDROME, its centre is the defect, and the centre drifts
by exactly the accumulated carry.

Everything here is a check of a symbolic derivation, not a search.

A. THE MOVE SUM'S RECIPROCITY.  With S(j) := sum_{i odd} e_i(B) e_{j-i}(R), R = T\\B:
   apply conj, use reciprocity on EACH part, substitute i -> b-i (parity-preserving
   iff b is EVEN):
       conj(S(j)) * e_m(T) = S(m-j).
   So S(j) = 0 <=> S(m-j) = 0.

B. TWISTED-REAL AT THE CENTRE.  At the fixed point j = m/2:
       S = e_m(T) * conj(S)     -- AUTOMATICALLY, for every B and every R.
   So S = 0 is a condition on a REAL element: codimension phi(n)/2, not phi(n).

C. THE KERNEL'S LOCATION.  Exhaustive at n=16, m=8 (the full horizon corner): the
   kernel is empty at every support size except 0, m, and 4-at-j=4=m/2.  b odd has
   no self-reciprocity at all (i -> b-i flips parity), hence full codimension.
   b = m is R = empty, where S(j) = e_j(T)*[j odd]: invisible iff j is even.

D. THE PALINDROME IS FOLD-STABLE.  E_T(z) = D_U(z) G(z^2), D_U(z) = A(z^2) + z B(z^2).
   eps_{u-i} = eps_u conj(eps_i) splits by parity, so A and B are each palindromes;
   a product of palindromes is a palindrome, so A*G and B*G are.  And m = 2t + 2m' is
   ALWAYS EVEN, so the level-0 palindrome never mixes the two bands.

E. THE CENTRE MAP.  Level-0 centre j = m/2 = t + m'; its level-1 index is floor(j/2);
   level-1's own centre is m'/2.  They agree IFF t <= 1 -- the floor absorbs t = 1.
   For t >= 2 the centre drifts by t/2 per level.  This DERIVES item 67a's trichotomy
   (t=0 crystal / t=1 band-is-a-unit / t>=2 band couples) from a single cause.

F. THE DRIFT IDENTITY.  With D_b := 2^b m_b / 2 the level-b centre in level-0 units,
       D_0 - D_b = sum_{c<b} 2^c t_c
   -- the centre's displacement IS the accumulated carry.  A pinned tower has drift 0:
   the defect stays dead-centre from horizon to root while sigma halves to the corner.
"""
"""R541: the single-cell move at the horizon -- exact change, and what it costs."""
from itertools import combinations, product
from math import comb

def mk(n):
    h = n//2
    def mul(a,b):                       # in Z[zeta_n] = Z[x]/(x^h+1)
        r=[0]*h
        for i,ai in enumerate(a):
            if ai:
                for j,bj in enumerate(b):
                    if bj:
                        k=i+j
                        if k<h: r[k]+=ai*bj
                        else:   r[k-h]-=ai*bj
        return r
    def mon(c):                          # zeta^c
        c%=n; r=[0]*h
        if c<h: r[c]=1
        else:   r[c-h]=-1
        return r
    return h,mul,mon

def esym(T,n):
    """all e_j(T) as elements of Z[zeta_n]"""
    h,mul,mon=mk(n)
    poly=[[0]*h for _ in range(len(T)+1)]; poly[0][0]=1
    for c in T:
        a=mon(c)
        for j in range(len(T),0,-1):
            t=mul(poly[j-1],a)
            poly[j]=[x+y for x,y in zip(poly[j],t)]
    return poly

def pairfree(T,n): 
    s=set(T); return all((c+n//2)%n not in s for c in T)


from itertools import combinations, product
import random

n = 16; h = n//2; _, mul, mon = mk(n); Z = [0]*h
def conj(a):
    r = [0]*h; r[0] = a[0]
    for i in range(1, h): r[h-i] = -a[i]
    return r
def add(*v):
    r = [0]*h
    for a in v: r = [x+y for x, y in zip(r, a)]
    return r
def Sod(eB, eR, b, r, j):
    o = [0]*h
    for i in range(1, b+1, 2):
        k = j-i
        if 0 <= k <= r: o = add(o, mul(eB[i], eR[k]))
    return o
def pf(T, n_): 
    s = set(T); return all((c + n_//2) % n_ not in s for c in T)
ok = True

print("A. conj(S(j)) * e_m(T) = S(m-j)   [b even]")
bad = tested = 0
for m in (4, 6, 8):
    for cells in combinations(range(h), m):
        for sgn in product((0, 1), repeat=m):
            T = [c + (h if s else 0) for c, s in zip(cells, sgn)]
            eT = esym(T, n)
            for b in range(0, m+1, 2):
                for B in combinations(T, b):
                    R = [x for x in T if x not in B]
                    eB = esym(list(B), n); eR = esym(R, n)
                    for j in range(m+1):
                        tested += 1
                        if mul(conj(Sod(eB, eR, b, m-b, j)), eT[m]) != Sod(eB, eR, b, m-b, m-j): bad += 1
            break
print(f"   {tested} checks, violations = {bad}"); ok &= (bad == 0)

print("\nB. S(m/2) = e_m(T) * conj(S(m/2))  -- automatic")
bad = tested = 0
for m in (4, 6, 8):
    for cells in combinations(range(h), m):
        for sgn in product((0, 1), repeat=m):
            T = [c + (h if s else 0) for c, s in zip(cells, sgn)]
            eT = esym(T, n)
            for b in range(0, m+1, 2):
                for B in combinations(T, b):
                    R = [x for x in T if x not in B]
                    s_ = Sod(esym(list(B), n), esym(R, n), b, m-b, m//2); tested += 1
                    if s_ != mul(eT[m], conj(s_)): bad += 1
            break
print(f"   {tested} checks, violations = {bad}"); ok &= (bad == 0)

print("\nC. the exact kernel at the full horizon corner (n=16, m=8, one point per cell)")
configs = [tuple(c + (h if s else 0) for c, s in zip(range(h), sgn)) for sgn in product((0,1), repeat=h)]
print("   j  | " + " ".join(f"b={b:<5}" for b in range(9)))
loc_ok = True
for j in range(1, 8):
    row = {}
    for T in configs:
        eT = esym(T, n)[j]
        for b in range(9):
            for B in combinations(T, b):
                Tf = tuple(sorted([(c+h) % n if c in B else c for c in T]))
                if esym(Tf, n)[j] == eT: row[b] = row.get(b, 0) + 1
    nz = [b for b in range(1, 8) if row.get(b, 0) > 0]
    if nz and not (j == 4 and nz == [4]): loc_ok = False
    print(f"   {j}  | " + " ".join(f"{row.get(b,0):<7}" for b in range(9)))
print(f"   nontrivial support only at b even, j = m/2: {loc_ok}"); ok &= loc_ok

print("\nD. A and B are palindromes; so is a product of palindromes")
bA = bB = tA = tB = 0
for u in (2, 4, 6):
    for cells in combinations(range(h), u):
        for sgn in product((0, 1), repeat=u):
            U = [c + (h if s else 0) for c, s in zip(cells, sgn)]
            if not pf(U, n): continue
            eU = esym(U, n); t = u//2
            for k in range(t+1):
                tA += 1
                if eU[2*k] != mul(eU[u], conj(eU[2*(t-k)])): bA += 1
            for k in range(t):
                tB += 1
                if eU[2*k+1] != mul(eU[u], conj(eU[2*(t-1-k)+1])): bB += 1
        break
print(f"   A: {tA} checks / {bA} violations ;  B: {tB} checks / {bB} violations")
ok &= (bA == 0 and bB == 0)

print("\nE. the centre map: on-centre iff t <= 1")
for t_, mp in ((0,8),(1,8),(2,8),(3,7),(4,6)):
    j = t_+mp
    print(f"   t={t_}, m'={mp}: j={j}, floor(j/2)={j//2}, level-1 centre={mp/2:.1f}  "
          f"{'ON' if j//2 == mp/2 else 'OFF by %.1f' % abs(j//2 - mp/2)}")

print("\nF. drift identity down the fold tower")
def tower(T, n0, a0=2):
    out = []; a = a0
    while n0 >= 2 and T:
        hh = n0//2; s = set(T)
        U = [c for c in T if (c+hh) % n0 not in s]; P = [c for c in T if (c+hh) % n0 in s]
        piP = sorted({c % hh for c in P})            # fold mu_n -> mu_h is c |-> c mod h
        out.append(dict(n=n0, m=len(T), u=len(U), a=a, sig=len(T)-a))
        if not piP: break
        T = piP; n0 = hh; a = -(-a//2)
    return out
rng = random.Random(7); bad = rows = 0
for n0 in (32, 64, 128, 256):
    for _ in range(300):
        m0 = rng.randint(4, n0//2); T = sorted(rng.sample(range(n0), m0))
        tw = tower(T, n0); D0 = tw[0]['m']/2; acc = 0.0
        for b, lv in enumerate(tw):
            if abs((D0 - (2**b)*lv['m']/2) - acc) > 1e-9: bad += 1
            if lv['m'] - lv['u'] != 2*(tw[b+1]['m'] if b+1 < len(tw) else 0) and b+1 < len(tw): bad += 1
            acc += (2**b)*(lv['u']/2)
        rows += 1
print(f"   {rows} towers, drift-identity violations = {bad}"); ok &= (bad == 0)
print(f"\nALL BLOCKS PASS: {ok}")
