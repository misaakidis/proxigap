"""Lane L2, coordinator request: on the orbit (normal form S0 = (1, 5, 9, 17, 33, 37, 49), c = 1), the even/odd split of G in each point a:
G(L) = E_a + O_a, G(L ^ a) = E_a - O_a.  Per lift: v(O_a), v(E_a) (relative to the floor), and which lift bits / linear forms they read."""
import itertools, collections, sys
from common import *

C = Cyc(n)
S0 = (1, 5, 9, 17, 33, 37, 49)
E = min(energy(S, n) for S in itertools.combinations(S0, 5)); floor = 28 + n + E
Gs = {}
for L in range(128):
    Gs[L] = C.G([c + n * ((L >> i) & 1) for i, c in enumerate(S0)])
vG = {L: val(Gs[L]) - floor for L in range(128)}
lam = lambda L, j: ((L >> S0.index(j)) & 1) ^ (L & 1)   # normal-form lift bits

def reads(f):
    """smallest set of normal-form bits (excluding 1) that determines f(L) on lifts with L_1 = 0, and its table."""
    names = [j for j in S0 if j != 1]
    Ls = [L for L in range(128) if L & 1 == 0]
    for r in range(0, 7):
        for sub in itertools.combinations(names, r):
            tab = {}
            ok = True
            for L in Ls:
                key = tuple(lam(L, j) for j in sub)
                if tab.setdefault(key, f(L)) != f(L):
                    ok = False; break
            if ok:
                return sub, tab
for a in S0:
    ia = S0.index(a)
    vO = {L: val(C.sub(Gs[L], Gs[L ^ (1 << ia)])) - n - floor for L in range(128)}
    vE = {L: val(C.add(Gs[L], Gs[L ^ (1 << ia)])) - n - floor for L in range(128)}
    pair = {L: vG[L] + vG[L ^ (1 << ia)] - 2 * min(vG[L], vG[L ^ (1 << ia)]) for L in range(128)}
    subO, tabO = reads(lambda L: vO[L])
    subE, tabE = reads(lambda L: vE[L])
    subP, tabP = reads(lambda L: (min(vG[L], vG[L ^ (1 << ia)]), pair[L]))
    print(f'a = {a}: v(O_a) reads {subO}: {dict(sorted(tabO.items()))}')
    print(f'        v(E_a) reads {subE}: {dict(sorted(tabE.items()))}')
    print(f'        (shallow fe, gap) reads {subP}: {dict(sorted(tabP.items()))}')
