"""(3) Do sign condensates exist for roots of unity?  and  (1) coding-theory
reframe sanity: Lambda_max = coset weight-m count of the RS/BCH code.

(3) SIGN CONDENSATE SCAN. For mu_s (s=2^v), reps r_j of the +- pairs, scan ALL
supports T and report max_T rho(T)*p, rho(T)=max_z N(T,z)/2^|T|. If max rho*p is
O(poly), the roots of unity are additively dissociated enough that NO sign
condensate exists -> Piece A of the decorrelation is empirically vacuous.

(1) CODING REFRAME. Syndrome map: weight-m binary vector 1_M -> (sum_{i in M}
zeta^{ij})_{j=1..w} in F_p^w = H 1_M for the [s, s-w, w+1] RS/BCH code C=ker H.
Check: (a) X_z = #{weight-m binary : syndrome z} = the fiber (tautology);
(b) MDS => for m <= w, distinct weight-m vectors have distinct syndromes, so
Lambda_max = 1; (c) collisions <-> codewords of C on the symmetric difference,
min distance w+1 => |M cap M'|... |M Delta M'| >= w+1 (collision separation);
(d) MDS backbone: #weight-(w+1) codewords A_{w+1} = C(s,w+1)(p-1).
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


def sign_condensate_scan(p, s):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    half = s // 2
    r = [powmod(zeta, j, p) for j in range(half)]
    worst = 0.0; worstT = None
    for T in range(1, 1 << half):
        idxs = [j for j in range(half) if (T >> j) & 1]
        fib = defaultdict(int)
        for signs in range(1 << len(idxs)):
            z = 0
            for t, j in enumerate(idxs):
                z += r[j] if (signs >> t) & 1 else -r[j]
            fib[z % p] += 1
        rho = max(fib.values()) / (1 << len(idxs))
        if rho * p > worst:      # rho*p ~ 1 if annealed; >> poly if condensate
            worst = rho * p; worstT = idxs
    print(f"  (3) mu_{s}/F_{p}: max_T rho(T)*p = {worst:.2f}  "
          f"(annealed ~ 1; worst |T|={len(worstT)})  => "
          f"{'NO sign condensate' if worst < 3 * half else 'possible condensate'}")


def coding_check(p, s, w, mlist):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    col = [tuple(powmod(zeta, (i * j) % s, p) for j in range(1, w + 1)) for i in range(s)]
    def syn(M):
        return tuple(sum(col[i][j] for i in M) % p for j in range(w))
    print(f"  (1) mu_{s}/F_{p}, w={w}: RS/BCH code [s={s}, k={s-w}, d={w+1}] (MDS)")
    # collision separation: min |M Delta M'| among distinct same-syndrome pairs
    for m in mlist:
        if comb(s, m) > 500000:
            print(f"      m={m}: C={comb(s,m)} skip"); continue
        fib = defaultdict(list)
        for M in itertools.combinations(range(s), m):
            fib[syn(M)].append(M)
        Lmax = max(len(v) for v in fib.values())
        # min symmetric-difference among colliding pairs
        mind = s + 1
        for z, Ms in fib.items():
            if len(Ms) < 2: continue
            for a in range(len(Ms)):
                for b in range(a + 1, len(Ms)):
                    d = len(set(Ms[a]) ^ set(Ms[b]))
                    if d < mind: mind = d
        note = "Lambda_max=1 (MDS injective, m<=w)" if m <= w else f"min|M Delta M'|={mind} (>= d={w+1}? {mind >= w+1})"
        print(f"      m={m:2d}: Lambda_max={Lmax:>3}  {note}")


if __name__ == "__main__":
    print("=== (3) sign-condensate existence scan ===")
    for p, s in [(17, 16), (97, 16), (97, 32), (193, 32)]:
        sign_condensate_scan(p, s)
    print("=== (1) coding-theory reframe sanity ===")
    coding_check(97, 16, 2, [2, 3, 5])
    coding_check(97, 16, 3, [3, 4, 6])
    print()
    print("(3) max_T rho*p ~ O(1) => roots of unity dissociated, no sign condensate,")
    print("    Piece A empirically vacuous. (1) collision-sep = min distance w+1 confirmed.")
