# The point-derivative D_i = sigma_i d/dsigma_i of the certificate G'' = G/2, computed exactly by dual numbers through the construction of shadow.build
# (D_i y_i = sigma_i - 1/sigma_i, D_i commutes with tau: t -> i t).  Term-weights w_n(f) = min_j (n nu(c_j) + j) of the collapse expansion f(1+x),
# nu(a+bi) = v_2(a^2+b^2)/2.  Compared with the local-product prediction  w_n(D_i G'') >= w_n(G'') - max_{l != i} 2^{v_2(k_i - k_l)}  and the needed  > W - 2n.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import lp_mul, lp_add, lp_scal, lp_sub_it
from math import comb
from fractions import Fraction
def dmul(A, B):   # dual numbers (f, f') over Laurent polys
    return (lp_mul(A[0], B[0]), lp_add(lp_mul(A[0], B[1]), lp_mul(A[1], B[0])))
def dadd(A, B, s=1): return (lp_add(A[0], B[0], s), lp_add(A[1], B[1], s))
def dscal(A, c): return (lp_scal(A[0], c), lp_scal(A[1], c))
def dtau(A): return (lp_sub_it(A[0]), lp_sub_it(A[1]))
def desym(xs):
    e = [({0: (1, 0)}, {})]
    for x in xs:
        e = [e[0]] + [dadd(e[k], dmul(e[k - 1], x)) for k in range(1, len(e))] + [dmul(e[-1], x)]
    return e
def build_D(ks, i):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [({k: (1, 0), -k: (1, 0)}, ({k: (1, 0), -k: (-1, 0)} if j == i else {})) for j, k in enumerate(ks)]
    e = desym(ys)
    a = ({}, {}); b = ({}, {})
    for j in range(m + 1):
        a = dadd(a, dscal(e[2 * j], 2 ** (m - j))); b = dadd(b, dscal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = dadd(dmul(e[1], a), b); Q2 = dadd(dmul(e[3], a), dmul(e[2], b))
    tQ1 = dtau(Q1); tQ2 = dtau(Q2)
    G = dadd(dadd(dmul(Q2, tQ1), dmul(tQ2, Q1)), dscal(dmul(Q1, tQ1), 2 * (n1 - 1)))
    return G
def v2(x):
    return (x & -x).bit_length() - 1 if x else None
def nu(c):
    a, b = c; s = a*a + b*b
    return None if s == 0 else Fraction(v2(s), 2)
def weight(f, n):      # min over x-expansion terms of n*nu(c_j) + j ; also return argmin and whether unique
    if not f: return None, None, None
    lo = min(f); hi = max(f)
    c = [(0, 0)] * (hi - lo + 1)
    for e, (a, b) in f.items():
        E = e - lo
        for j in range(E + 1):
            cb = comb(E, j); c[j] = (c[j][0] + a * cb, c[j][1] + b * cb)
    best = None; arg = []; 
    for j, cj in enumerate(c):
        v = nu(cj)
        if v is None: continue
        w = n * v + j
        if best is None or w < best: best, arg = w, [j]
        elif w == best: arg.append(j)
    return best, arg, len(arg) == 1
if __name__ == "__main__":
    for n, ks in [(32, [1, 5, 9, 13, 17, 21, 25]), (32, [1, 5, 9, 13, 17]), (32, [1, 5, 9, 45, 49]), (64, [1, 5, 9, 13, 17, 21, 25]), (64, [1, 33, 5, 9, 13, 21, 25]), (64, [45, 61, 29, 9, 33, -23, -63])]:
        G = build_D(ks, 0)
        W, argW, uniq = weight(G[0], n)
        print(f"n={n} ks={ks}: W = w_n(G) = {W} at j={argW} unique={uniq}  (G'' = G/2 has W - n = {W - n})")
        for i in range(len(ks)):
            G = build_D(ks, i)
            wd, argd, uq = weight(G[1], n)
            deepest = max(2 ** v2(abs(ks[i] - ks[l])) for l in range(len(ks)) if l != i)
            print(f"   D_{i} (k={ks[i]}): w_n(D_i G) = {wd} at j={argd} unique={uq};  loss W - w = {W - wd};  deepest pair rung of this point = {deepest};  needed loss < 2n = {2*n}")
        sys.stdout.flush()
