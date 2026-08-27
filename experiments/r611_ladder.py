# R611: (1) validate R610's accounting ladder on ALL actual record-3 deaths at n=8,16 (subsets, may contain antipodal pairs);
#       (2) evaluate the residue-mass (support-only) ladder on the Boolean family at h=8,16,32,64.
from itertools import combinations
from math import comb

def e3_is_zero(U, n):
    h = n//2
    coeff = [0]*h
    for T in combinations(U, 3):
        s = sum(T) % n
        if s < h: coeff[s] += 1
        else: coeff[s-h] -= 1
    return all(c == 0 for c in coeff)

def ladder_ok(U, n):
    # U = list of addresses; returns list of (d, holds?) for all bit levels d of the ladder
    m = len(U); k = n.bit_length()-1  # n = 2^k
    N = comb(m,3)
    if N % 2: return None  # death impossible anyway
    out = []
    for d in range(k):
        Bd = sum((y >> d) & 1 for y in U)
        S = 0
        for T in combinations(U, 3):
            S += sum(y % (1 << d) for y in T) >> d
        rhs = (comb(m-1,2)*Bd + ((N//2) if d == k-1 else 0)) % 2
        out.append((d, S % 2 == rhs))
    return out

# --- (1) validation on all deaths, n = 8 and 16, all subsets with 3 <= m <= cap ---
for n, cap in ((8, 8), (16, 7)):
    deaths = 0; viol = 0
    from itertools import chain
    for m in range(3, cap+1):
        for U in combinations(range(n), m):
            if comb(m,3) % 2: continue
            if e3_is_zero(U, n):
                deaths += 1
                L = ladder_ok(list(U), n)
                if not all(ok for _, ok in L):
                    viol += 1
                    if viol <= 5: print("LADDER VIOLATED BY A DEATH:", n, U, L)
    print(f"n={n}: record-3 deaths found (m<={cap}): {deaths}; ladder violations: {viol}")

# --- (2) the Boolean family, support-only residue-mass ladder ---
# member: cells = full even class {0,2,..,h-2} + odd pair {u,v}, u=v mod 4 (and the odd-class mirror).
# residue masses: C(m-1,2) even => all lines read  Sum_T c_d(T) = [d=k-1]*C(m,3)/2  (mod 2),
# with c_d computed from cells (addresses mod 2^d = cells mod 2^d for d <= k-1).
def family_ladder(h):
    n = 2*h; k = n.bit_length()-1
    H = h//2
    results = {}
    for parity in (0,1):
        P = [c for c in range(h) if c % 2 == parity]
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u - v) % 4: continue
            S = P + [u, v]
            m = len(S); N = comb(m,3)
            assert comb(m-1,2) % 2 == 0 and N % 2 == 0
            lines = []
            for d in range(k):
                tot = 0
                for T in combinations(S, 3):
                    tot += sum(c % (1 << d) for c in T) >> d
                rhs = (N//2) % 2 if d == k-1 else 0
                lines.append(tot % 2 == rhs)
            results[(parity, u, v)] = lines
    n_members = len(results)
    full_pass = sum(1 for L in results.values() if all(L))
    print(f"h={h}: family members {n_members}; pass ALL ladder lines: {full_pass}; "
          f"violating members: {n_members - full_pass}")
    # show which line fails, aggregated
    from collections import Counter
    fails = Counter()
    for L in results.values():
        for d, ok in enumerate(L):
            if not ok: fails[d] += 1
    if fails: print("   failures by bit level:", dict(sorted(fails.items())))

for h in (8, 16, 32):
    family_ladder(h)
