from itertools import combinations

def vanishes(coeff, s):
    """Sum_k coeff[k] zeta_s^k == 0 in Z[zeta_s], s a power of 2.
    Basis {zeta^k}_{k<s/2}, zeta^{k+s/2} = -zeta^k."""
    h = s // 2
    return all(coeff[k] == coeff[k + h] for k in range(h))

def psum_zero(M, i, s):
    c = [0] * s
    for a in M:
        c[(i * a) % s] += 1
    return vanishes(c, s)

def least_pow2_gt(w):
    d = 1
    while d <= w:
        d *= 2
    return d

def invariant(M, d, s):
    step = s // d
    S = set(M)
    return all(((a + step) % s) in S for a in S)

informative = 0
vacuous = 0
by_w = {}
print(f"{'s':>4}{'w':>3}{'j':>3}{'d':>4} {'#(p_1..p_w=0)':>14} {'#mu_d-inv':>10}  verdict")
bad = []
for s in (8, 16, 32):
    for w in range(1, 6):
        d = least_pow2_gt(w)
        for j in range(1, 7):
            A = [M for M in combinations(range(s), j) if all(psum_zero(M, i, s) for i in range(1, w + 1))]
            B = [M for M in combinations(range(s), j) if invariant(M, d, s)]
            ok = set(A) == set(B)
            if not ok:
                bad.append((s, w, j, d, sorted(set(A) - set(B))[:3], sorted(set(B) - set(A))[:3]))
            if A or B:
                informative += 1
                by_w[w] = by_w.get(w, 0) + 1
                print(f"{s:>4}{w:>3}{j:>3}{d:>4} {len(A):>14} {len(B):>10}  {'OK' if ok else 'MISMATCH'}")
            else:
                vacuous += 1
                by_w.setdefault(w, 0)
print()
print(f"informative rows: {informative}   vacuous (both sides empty, not shown): {vacuous}")
for w in sorted(by_w):
    if by_w[w] == 0:
        print(f"  *** w={w}: 0 informative rows -- this entire slice tests NOTHING ***")
print("MISMATCHES:", bad if bad else
      ("none -- but see the vacuous count above; 'none' over 0 informative rows "
       "is not evidence" if informative == 0 or any(v == 0 for v in by_w.values())
       else "none -- converse holds on all tested (s,w,j)"))
