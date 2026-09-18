"""One integer at the bottom of the tower: N(e_j(T)) = 2^{depth} * (odd part), computed by folding  alpha -> A^2 - y B^2  down to Z.
Budget (proved):  v(e_j) + log2(odd part) = log2|N e_j| <= (n/4) log2 ||e_j||_2^2 .   Depth (the prime 2) and accidents (split primes) share one archimedean budget.
"""
import sys, itertools, math, random, collections
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es
from ns1006g_two_metrics import val
def mul(a, b):
    h = len(a); out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def fold(a):
    """alpha = A(y) + x B(y)  ->  A^2 - y B^2  in Z[y]/(y^{h/2} + 1)."""
    A, B = a[0::2], a[1::2]
    A2, B2 = mul(A, A), mul(B, B)
    h = len(A); yB2 = [-B2[-1]] + B2[:-1]
    return [p - q for p, q in zip(A2, yB2)]
def norm(a):
    while len(a) > 1: a = fold(a)
    return a[0]
def v2i(N): N = abs(N); return (N & -N).bit_length() - 1
if __name__ == "__main__":
    n = 32; h = 16; random.seed(3)
    rows = []
    for t in (4, 5, 6, 8):
        sets = [T for T in itertools.combinations(range(n), t) if T[0] == 0 and not any((a + h) % n in T for a in T)]
        for T in random.sample(sets, min(400, len(sets))):
            e = es(n, T)
            for j in range(1, t):
                N = norm(list(e[j])); assert N != 0
                d = val(n, e[j]); assert d == v2i(N), (T, j, d, N)          # depth = 2-part of the norm
                bud = n / 4 * math.log2(sum(c * c for c in e[j]))
                tot = math.log2(abs(N)); assert tot <= bud + 1e-9
                rows.append((t, d, tot - d, bud))
        R = [r for r in rows if r[0] == t]
        dd = sum(r[1] for r in R) / len(R); oo = sum(r[2] for r in R) / len(R); bb = sum(r[3] for r in R) / len(R)
        # tradeoff: mean odd mass as a function of depth
        by = collections.defaultdict(list)
        for r in R: by[r[1]].append(r[2])
        print(f"PASS t={t}: {len(R)} records; mean bits to 2: {dd:.1f}, to odd primes: {oo:.1f}, budget: {bb:.1f};  odd bits by depth:",
              {k: round(sum(v) / len(v), 1) for k, v in sorted(by.items())})
