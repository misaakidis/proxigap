from itertools import combinations
from math import comb

# (1) mod-8 law at h=64
h = 64; H = h//2; k = (2*h).bit_length()-1
viol = surv = 0; pattern_ok = True
for parity in (0,1):
    P = [c for c in range(h) if c % 2 == parity]
    others = [c for c in range(h) if c % 2 != parity]
    for u, v in combinations(others, 2):
        if (u-v) % 4: continue
        S = P + [u, v]; m = len(S); N = comb(m,3)
        tot = sum(sum(T)//h for T in combinations(S,3))
        ok = (tot % 2) == (N//2) % 2
        if ok: surv += 1
        else: viol += 1
        if ok != ((u-v) % 8 == 0): pattern_ok = False; print("PATTERN BREAK", parity, u, v)
print(f"h=64: members {surv+viol}, ladder-killed {viol}, survivors {surv}; pattern 'survive <=> u=v mod 8' holds: {pattern_ok}")

# (2) exact-death scan over ALL words on the h=16 surviving supports
h = 16; n = 2*h
def dies(support_cells, wordbits):
    coeff = [0]*h
    pts = [c + h*w for c, w in zip(support_cells, wordbits)]
    for T in combinations(pts, 3):
        s = sum(T) % n
        if s < h: coeff[s] += 1
        else: coeff[s-h] -= 1
    return all(c == 0 for c in coeff)

total_deaths = 0
survivors16 = []
for parity in (0,1):
    P = [c for c in range(h) if c % 2 == parity]
    others = [c for c in range(h) if c % 2 != parity]
    for u, v in combinations(others, 2):
        if (u-v) % 8: continue
        survivors16.append(P + [u, v])
for S in survivors16:
    m = len(S)
    for wmask in range(1 << m):
        wbits = [(wmask >> i) & 1 for i in range(m)]
        if dies(S, wbits): total_deaths += 1
print(f"h=16: ladder-surviving supports: {len(survivors16)}; exact record-3 deaths over all 2^{m} words each: {total_deaths}")
