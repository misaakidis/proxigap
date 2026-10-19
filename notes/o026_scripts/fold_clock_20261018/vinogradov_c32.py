"""Finite-field Vinogradov mean values for the polygon: H = mu_N in F_p (and in Z[zeta_N] exactly), gamma(x) = (x, x^2, ..., x^k),
J_{s,k}(H) = #{(x_1..x_s, y_1..y_s) in H^{2s} : sum gamma(x_i) = sum gamma(y_i)} = sum_v r_s(v)^2.
Decomposition: diagonal (multiset equality, counted exactly), exact (equal in Z[zeta]: the PTE solutions, char 0), accidental (equal mod p only).
Random prediction for the accidental part: |H|^{2s} / p^k."""
import sys, math
from collections import Counter
sys.path.insert(0, 'jacobi'); from jacobi_tower import primitive_root
from itertools import product
N = int(sys.argv[1]) if len(sys.argv) > 1 else 32; p = int(sys.argv[2]) if len(sys.argv) > 2 else 100129
phi = N//2; g = primitive_root(p); w = pow(g, (p-1)//N, p); H = [pow(w, j, p) for j in range(N)]
def zpow(e):                     # zeta^e in Z[zeta_N] as tuple
    e %= N; v = [0]*phi
    if e < phi: v[e] = 1
    else: v[e-phi] = -1
    return tuple(v)
def add(a, b): return tuple(x+y for x, y in zip(a, b))
for s in (2, 3, 4):
    if N**s > 2*10**6: continue
    for k in (1, 2, 3, 4):
        rmod = Counter(); rex = Counter()
        for tup in product(range(N), repeat=s):
            vm = tuple(sum(pow(H[t], j, p) for t in tup) % p for j in range(1, k+1))
            ve = tuple(item for j in range(1, k+1) for item in (lambda acc: acc)(tuple(sum(zpow(j*t)[i] for t in tup) for i in range(phi))))
            rmod[vm] += 1; rex[ve] += 1
        Jmod = sum(c*c for c in rmod.values()); Jex = sum(c*c for c in rex.values())
        diag = sum(math.factorial(s)//math.prod(math.factorial(m) for m in Counter(tup).values()) for tup in product(range(N), repeat=s))  # ordered pairs equal as multisets
        print("N %d p %d s %d k %d: J_mod %d = diagonal %d + exact(PTE) %d + accidental %d ; random accidental %.1f ; HB-K bound |H|^{5/2} = %d (k=1,s=2)" % (
            N, p, s, k, Jmod, diag, Jex - diag, Jmod - Jex, N**(2*s)/p**k, int(N**2.5)), flush=True)
