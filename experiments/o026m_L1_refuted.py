"""O026m -- L1 IS REFUTED at conductor 32 (halves in Z/32): the odd-odd matching depth can exceed the shallower pair
record by more than 2.  Counterexample (independently checked):
    A = (2,7,9,13,15,17,24,28,30),  B = (2,3,4,7,8,9,14,15,17):  v(e2A) = v(e2B) = 7,  m = 10,  excess 3;
    the lift T = 2A u (2B+1) in Z/64 has v(e3bar(T)) = 21.
On 2500 deep odd sets sampled through their sub-halves (an even sub-half with e1-depth >= 2), all 6.25M ordered pairs give the
excess spectrum {<=2: 6246752, 3: 2441, 4: 625, 5: 87, 6: 95}; every excess >= 3 pair has t = 7 (nu = 3), equal product depths
(3,3) and combined sub-half defects of depth exactly 4 = nu+1 -- precisely O026 17's necessary conditions, realized.
The maximal matching depth in the sample is 13 < 16 = h/2: the even-split law survives; its proof via L1 does not.
What stands: L2 [P], L1 for t <= 3 [P], the digit law [P].  What is retracted: L1 for t >= 4 [X].
Run: python3 experiments/o026m_L1_refuted.py   (~1 minute)"""
import os, sys, random, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth, add, superset_zeta, gamma, wmul
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
def toint(v): return sum(b << i for i, b in enumerate(v))
def low(x): return (x & -x).bit_length() - 1 if x else 99
if __name__ == "__main__":
    n = 32; yw = superset_zeta([0, 1] + [0] * (n - 2), n)
    A = [2, 7, 9, 13, 15, 17, 24, 28, 30]; B = [2, 3, 4, 7, 8, 9, 14, 15, 17]
    assert all((x + 16) % 32 not in A for x in A) and all((x + 16) % 32 not in B for x in B)
    e2A = superset_zeta(ek(A, 2, n), n); e2B = superset_zeta(ek(B, 2, n), n); E2 = add(e2A, wmul(yw, e2B, n))
    m = min(dep(add(E2, gamma(ek(A, 1, n), n))), dep(add(E2, wmul(yw, gamma(ek(B, 1, n), n), n)))); t = min(dep(e2A), dep(e2B))
    T = sorted([2 * x for x in A] + [2 * x + 1 for x in B]); e3 = [0] * 64
    for a, b, c in itertools.combinations(T, 3): e3[(a + b + c) % 64] ^= 1
    assert (t, m) == (7, 10) and dep(superset_zeta(e3, 64)) == 21
    print(f"counterexample: t = {t}, m = {m}, excess {m-t}; v_64(e3bar(T)) = {dep(superset_zeta(e3,64))}")
    rng = random.Random(41); h = 16
    def pf(mm, p):
        X = [x for x in range(mm) if rng.random() < p]
        return [x for x in X if (x + mm // 2) % mm not in X or x < (x + mm // 2) % mm]
    sets = {}; tries = 0
    while len(sets) < 2500 and tries < 400000:
        tries += 1
        A1 = pf(h, rng.choice([0.2, 0.4, 0.6])); A2 = pf(h, rng.choice([0.2, 0.4, 0.6]))
        if (len(A1) + len(A2)) % 2 == 0: continue
        even = A2 if len(A1) % 2 else A1
        if not even or depth(ek(even, 1, h), h) < 2: continue
        S = tuple(sorted([2 * x for x in A1] + [2 * x + 1 for x in A2]))
        if len(S) < 3 or S in sets: continue
        e2 = superset_zeta(ek(list(S), 2, n), n)
        if dep(e2) < 4: continue
        g = gamma(ek(list(S), 1, n), n)
        sets[S] = (toint(e2), toint(g), toint(wmul(yw, e2, n)), toint(wmul(yw, g, n)), dep(e2))
    L = list(sets.values()); exc = Counter(); mmax = 0
    for P in L:
        for Q in L:
            E = P[0] ^ Q[2]; mm_ = min(low(E ^ P[1]), low(E ^ Q[3])); tt = min(P[4], Q[4]); exc[mm_ - tt] += 1; mmax = max(mmax, mm_)
    assert max(exc) >= 3 and mmax < 16
    print(f"deep sample: {len(L)} sets, excess spectrum {dict(sorted(exc.items()))}, max matching depth {mmax} < h/2 = 16")
    print("L1 for t >= 4 is refuted; L2, shallow L1 and the digit law stand.  Safety(3) is not proved; the prize is not proved.")
