"""ALGORITHM F, step 1 -- the F_2 parity bound.
For a support S, m_t = |S cap (S-t)|; c_t = m_t mod 2 forces c_t != 0.
N_odd(S) := #{t>=1 : m_t odd}  is a LOWER BOUND on sum_{t>=1} c_t^2.
Equivalently N_odd = (#terms of chi(x)chi(1/x) mod 2)/2, chi = sum_{k in S} x^k.
Question: is min_S N_odd(S) >= 6 at (L,w) = (128,16)?  (budget: sum <= 5.55)
"""
from itertools import combinations

def nodd(mask, L):
    n = 0
    for t in range(1, L):
        if (mask & (mask >> t)).bit_count() & 1:
            n += 1
    return n

print("min over supports S (0 in S, |S|=w, S subset [0,L)) of N_odd(S)")
print(f"{'w':>3} " + "".join(f"{'L='+str(L):>8}" for L in (12,16,20,24)))
best_witness = {}
for w in (2,4,6,8,10,12):
    row = f"{w:>3} "
    for L in (12,16,20,24):
        if w > L:
            row += f"{'-':>8}"; continue
        best = 10**9; arg = None
        for rest in combinations(range(1, L), w-1):
            m = 1
            for r in rest: m |= 1 << r
            v = nodd(m, L)
            if v < best: best, arg = v, (0,)+rest
        row += f"{best:>8}"
        best_witness[(w,L)] = (best, arg)
    print(row)
print()
print("witnesses at the largest L:")
for w in (2,4,6,8,10,12):
    if (w,24) in best_witness:
        b,a = best_witness[(w,24)]
        sym = all(((a[-1]-x) in a) for x in a)
        print(f"  w={w:>2}: N_odd={b:>2}  S={a}  symmetric={sym}")
