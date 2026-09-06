"""O026 §119 — the descent for the coordinate lines: windows halve, defects appear, and the terminal object is a single silent record.

(a) [T] The naive 2-gap lemma "e_u = e_{u+1} = 0 => mu_2-periodic" holds at n = 16 for t = 4, 8 and at n = 32 for t = 6, 8 (§116 data),
    and FAILS whenever a periodic set can be augmented: (0,1,4,8,12) in Z/16 (a coset of mu_4 plus a point) has e_2 = e_3 = 0.
    Every counterexample is P ⊎ D, P periodic and D a defect; on the coordinate line X^4 the certificate e_4 = zeta^{sum P} does not
    see D (48 sets, 4 certificates).  So the gap theorem must be stated with defects and measured by census, as in §117(d).
(b) [T] The terminal object.  For mu_2-periodic T with base Y, e_{2j}(T) = ±e_j(Y) and e_odd = 0, so a window of length a-1 at
    conductor n is a window of length ~(a-1)/2 at conductor n/2; the descent ends at ONE silent record e_j(Y) = 0.
    Exact classification at N = 16, |Y| = 4, e_2(Y) = 0: 52 sets = 4 cosets of mu_4 + 48 "pair + mirror pair" sets
    {y, y+8, y+d, y-d} (d = 1,2,3,5,6,7): an antipodal pair with a reflection-symmetric pair about it; certificate
    e_3(Y) = -2cos(2 pi d/16) zeta^{3y}: 48 distinct values — the coordinate census 49 of §115(c) is 48 + 1.
(c) [T] Count at N = 32, |Y| = 8, e_4(Y) = 0: 11,188 sets (by antipodal pairs: 1 pair 4480, 2 pairs 4544, 3 pairs 2112,
    mu_2-periodic 48, mu_8-periodic 4) — every one contains an antipodal pair (Lam–Leung), and the family is of the order 3^{N/4}.
"""
import numpy as np, itertools
from collections import Counter
def records(T, n):
    w = np.exp(2j*np.pi/n); E = [1+0j] + [0j]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = E[i] + E[i-1]*w**x
    return np.array(E)
def pairs(T, n): S = set(T); return sum(1 for x in T if (x+n//2) % n in S)//2
def periodic(T, n, M): S = set(T); return all(((x+n//M) % n) in S for x in T)
# (a)
E = records((0, 1, 4, 8, 12), 16); assert abs(E[2]) < 1e-9 and abs(E[3]) < 1e-9 and not periodic((0,1,4,8,12), 16, 2)
cnt = 0; certs = set()
for T in itertools.combinations(range(16), 5):
    E = records(T, 16)
    if abs(E[2]) < 1e-9 and abs(E[3]) < 1e-9:
        cnt += 1; assert not periodic(T, 16, 2)
        P = [x for x in T if periodic([y for y in T if y != x] , 16, 4)]     # the coset part
        certs.add((round(E[4].real, 6), round(E[4].imag, 6)))
assert cnt == 48 and len(certs) == 4
print("(a) 2-gap without periodicity: 48 sets (coset of mu_4 + a point) at n=16, t=5, all with e_2=e_3=0; 4 certificates on X^4 [T]")
# (b)
sol = []
for Y in itertools.combinations(range(16), 4):
    if abs(records(Y, 16)[2]) < 1e-9: sol.append(Y)
assert len(sol) == 52
mirror = 0; cos4 = 0; certs = set()
for Y in sol:
    if periodic(Y, 16, 4): cos4 += 1; continue
    S = set(Y); ok = False
    for y in Y:
        if (y+8) % 16 in S:
            rest = [x for x in Y if x not in (y, (y+8) % 16)]
            if len(rest) == 2 and (rest[0]+rest[1]) % 16 in (2*y % 16, (2*y+16) % 16): ok = True   # rest = {y±d} or {y+8±d}
    assert ok, Y; mirror += 1; certs.add((round(records(Y,16)[3].real, 6), round(records(Y,16)[3].imag, 6)))
assert cos4 == 4 and mirror == 48 and len(certs) == 48
print("(b) N=16, |Y|=4, e_2(Y)=0: 52 = 4 cosets of mu_4 + 48 pair+mirror sets {y, y+8, y±d}; 48 distinct e_3 certificates [T, exact]")
# (c)
c = Counter(); tot = 0
for Y in itertools.combinations(range(32), 8):
    if abs(records(Y, 32)[4]) < 1e-9:
        tot += 1; c[(pairs(Y, 32), periodic(Y, 32, 2), periodic(Y, 32, 8))] += 1
assert tot == 11188 and c[(1, False, False)] == 4480 and c[(2, False, False)] == 4544 and c[(3, False, False)] == 2112 and c[(4, True, False)] == 48 and c[(4, True, True)] == 4
assert all(k[0] >= 1 for k in c)
print("(c) N=32, |Y|=8, e_4(Y)=0: 11,188 sets, all with an antipodal pair; by pairs 4480/4544/2112, periodic 48+4 [T]")
print("OK")
