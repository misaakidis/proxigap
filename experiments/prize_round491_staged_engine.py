"""ROUND 491 -- exact verification of NON-SIGN stages of the staged engine (R490), N = 16.

Per stage s (bands [1,2), [2,4), [4,8)): reveal order coarse->fine; three movable points
(stage-s bit each) x all finer digits; spectators fixed.  Checks, all exact in Z[zeta_16]:
  (i)   F mod q^{2^{s+1}} independent of unrevealed finer digits,
  (ii)  F affine-linear in the stage-s bits in the band,
  (iii) band rank vs #occupied mod-2^s classes -- governed by the stage Lucas bit
        beta_cell = C(m-1, d) mod 2  (cells; all cell stages at once),
        beta_sign = C(m-2, d-1) mod 2 (the sign stage, R487).
Measured: structure exact everywhere; d=5 (beta on): rank = #classes exactly; d=4: deficit 1
(tail degree 2); d=3 (beta off): band collapses.  Run: python3 prize_round491_staged_engine.py
"""
from math import comb
from itertools import product
N, h = 16, 8

def val(y):
    c = [sum(y[k]*comb(k, i) for k in range(i, h)) for i in range(h)]
    best = 10**9
    for i, ci in enumerate(c):
        if ci:
            v2 = 0; t = abs(ci)
            while t % 2 == 0: t //= 2; v2 += 1
            best = min(best, i + h*v2)
    return best

def zeta(a):
    v = [0]*h; e = a % N; s = 1
    if e >= h: e -= h; s = -1
    v[e] = s
    return v

def pmul(A, B):
    out = [[0]*h for _ in range(len(A)+len(B)-1)]
    for i, ai in enumerate(A):
        for j, bj in enumerate(B):
            if any(ai) and any(bj):
                acc = out[i+j]
                for k1, c1 in enumerate(ai):
                    if c1:
                        for k2, c2 in enumerate(bj):
                            if c2:
                                e = k1+k2; s = 1
                                while e >= h: e -= h; s = -s
                                acc[e] += s*c1*c2
    return out

def F(positions, d):
    P = [[1]+[0]*(h-1)]
    for a in positions:
        P = pmul(P, [[-c for c in zeta(a)], [1]+[0]*(h-1)])
    return P[d]

def sub(a, b): return [x-y for x, y in zip(a, b)]

def run_stage(s, refs, spect, d):
    prec = 2**(s+1); nmov = len(refs); finer = list(range(s+1, 4))
    lin_ok = indep_ok = True; base = {}
    for bits in product([0, 1], repeat=nmov):
        seen = None
        for fin in product([0, 1], repeat=nmov*len(finer)):
            pos = []
            for i in range(nmov):
                p = refs[i] + (bits[i] << s)
                for t, st in enumerate(finer): p += (fin[i*len(finer)+t] << st)
                pos.append(p % N)
            allpos = pos + spect
            if len(set(allpos)) != len(allpos): continue
            y = F(sorted(allpos), d)
            if seen is None: seen = y
            elif val(sub(y, seen)) < prec: indep_ok = False
            base[bits] = y
    zero = base[(0,)*nmov]
    incs = [sub(base[tuple(1 if j == i else 0 for j in range(nmov))], zero) for i in range(nmov)]
    for bits in base:
        pred = zero[:]
        for i, b in enumerate(bits):
            if b: pred = [x+y for x, y in zip(pred, incs[i])]
        if val(sub(base[bits], pred)) < prec: lin_ok = False
    classes = set()
    for bits in base:
        if not any(val(sub(base[bits], base[r])) >= prec for r in classes): classes.add(bits)
    import math
    m = nmov + len(spect)
    beta = comb(m-1, d) % 2
    occ = len({r % (2**s) for r in refs}) if s > 0 else 1
    rk = int(math.log2(len(classes)))
    print(f"s={s} d={d} beta_cell={beta}: indep {'OK' if indep_ok else 'FAIL'} "
          f"affine {'OK' if lin_ok else 'FAIL'} | rank={rk} #classes={occ}")

if __name__ == "__main__":
    for d in (5, 4, 3):
        run_stage(1, [0, 1, 4], [5, 9, 14], d)
        run_stage(2, [0, 1, 2], [7, 11, 13], d)
    run_stage(0, [0, 1, 2], [7, 11, 13], 4)
