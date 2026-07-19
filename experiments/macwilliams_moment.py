"""Work the MacWilliams/MDS moment computation for the RS coset weight distribution,
and measure exactly where it helps and where the +-1 restriction defeats it.

Second moment (derived): sum_z X_z^2 = C(s,m) + sum_{d>=w+1} C(s-2d,m-d) P_d,
  P_d = #{balanced +-1 codewords of C of weight 2d}
      = #{ordered disjoint (A,B) d-subsets of mu_s : E_w(A)=E_w(B)}  (= our G_d).
MacWilliams/MDS gives the FULL F_p weight enumerator A_l of C=[s,s-w,w+1] (MDS):
  A_l = C(s,l) sum_{j=0}^{l-w-1} (-1)^j C(l,j) (p^{l-w-j} - 1),  l >= w+1.
Claim to test: P_d << A_{2d} (the +-1 restriction loses ~ p^{2d-w-1}/2^{2d}), so
MacWilliams alone does NOT bound P_d usefully -- the binary crux persists.
"""
import itertools
from math import comb
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def mds_A(s, w, p, l):
    """MDS weight enumerator A_l for C = [s, s-w, w+1]."""
    if l < w + 1: return 0
    tot = 0
    for j in range(0, l - w):        # j = 0 .. l-(w+1)
        tot += (-1) ** j * comb(l, j) * (p ** (l - w - j) - 1)
    return comb(s, l) * tot


def Pd(s, w, p, roots, d):
    """balanced +-1 codewords of weight 2d = ordered disjoint (A,B) with E_w match."""
    # E_w(A) = (sum_{i in A} roots[i]^j)_{j=1..w}
    def ew(S):
        return tuple(sum(powmod(roots[i], j, p) for i in S) % p for j in range(1, w + 1))
    buckets = defaultdict(list)
    for A in itertools.combinations(range(s), d):
        buckets[ew(A)].append(set(A))
    cnt = 0
    for z, As in buckets.items():
        for A in As:
            for B in As:
                if A != B and A.isdisjoint(B):
                    cnt += 1
    return cnt


def run(p, s, w, m):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    roots = [powmod(zeta, i, p) for i in range(s)]
    # direct second moment
    def syn(M):
        return tuple(sum(powmod(roots[i], j, p) for i in M) % p for j in range(1, w + 1))
    fib = defaultdict(int)
    for M in itertools.combinations(range(s), m):
        fib[syn(M)] += 1
    P_direct = sum(v * v for v in fib.values())
    # via factorization with P_d = +-1 codeword counts
    P_fact = comb(s, m)
    print(f"=== RS [s={s}, k={s-w}, d={w+1}] over F_{p}, m={m} ===")
    print(f"    {'2d':>3} {'P_d(±1)':>9} {'A_2d(MDS,all F_p)':>18} {'A_2d/P_d':>10} {'per-support ratio':>18}")
    dmax = min(m, s // 2)
    for d in range(w + 1, dmax + 1):
        pd = Pd(s, w, p, roots, d)
        P_fact += comb(s - 2 * d, m - d) * pd
        a2d = mds_A(s, w, p, 2 * d)
        ratio = a2d / pd if pd else float('inf')
        # per-support: A_2d/C(s,2d) vs P_d/C(s,2d)... show A_2d/P_d and the p^{2d-w-1}/2^{2d} scale
        loss_scale = p ** (2 * d - w - 1) / (2 ** (2 * d))
        print(f"    {2*d:>3} {pd:>9} {a2d:>18} {ratio:>10.1f}   ~p^(2d-w-1)/2^2d={loss_scale:>8.1f}")
    print(f"    2nd moment: direct={P_direct}  via ±1-factorization={P_fact}  "
          f"{'MATCH' if P_direct==P_fact else 'MISMATCH'}")
    print(f"    annealed C(s,m)^2/p^w = {comb(s,m)**2/p**w:.1f}")
    print(flush=True)


if __name__ == "__main__":
    run(13, 12, 2, 6)
    run(13, 12, 3, 6)
    run(17, 16, 2, 6)
    print("If A_2d >> P_d (ratio ~ p^(2d-w-1)/2^2d), MacWilliams/MDS counts ALL F_p")
    print("codewords and is exponentially lossy for the ±1 ones -- binary crux persists.")
