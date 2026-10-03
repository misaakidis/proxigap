# The norm of the certificate value: N = prod over Galois conjugates of G''(zeta).  v_2(N) should be w0; odd prime factors are the accidents.
import sys
from psi import ring, esym
import importlib.util, os
spec = importlib.util.spec_from_file_location("fq", os.path.expanduser("~/source/proxigap/experiments/o026fq_steep_at_horizon.py")); fq = importlib.util.module_from_spec(spec); spec.loader.exec_module(fq); w0_shadow = fq.w0_shadow
def G2_elem(n, ks, R):
    mul, add, mono, scal, tau, val = R
    n1 = len(ks); m = (n1 - 1) // 2
    e = esym([add(mono(k), mono(-k)) for k in ks], mul, add, n)
    a = [0]*n; b = [0]*n
    for j in range(m + 1):
        a = add(a, scal(e[2*j], 2**(m-j))); b = add(b, scal(e[2*j+1], -(2**(m-j))))
    Q1 = add(mul(e[1], a), b); Q2 = add(mul(e[3], a), mul(e[2], b))
    G = add(add(mul(Q2, tau(Q1)), mul(tau(Q2), Q1)), scal(mul(Q1, tau(Q1)), 2*(n1-1)))
    assert all(c % 2 == 0 for c in G)
    return [c // 2 for c in G]
def galois(f, a, n):
    h = [0]*n
    for k, c in enumerate(f):
        if c:
            m = (k * a) % (2*n)
            if m < n: h[m] += c
            else: h[m-n] -= c
    return h
def norm(f, n, R):
    mul = R[0]
    N = [1] + [0]*(n-1)
    for a in range(1, 2*n, 2):
        N = mul(N, galois(f, a, n))
    assert all(c == 0 for c in N[1:]), "norm not rational"
    return N[0]
def factor(N, bound=200000):
    N = abs(N); out = {}
    for p in [2] + list(range(3, bound, 2)):
        while N % p == 0:
            out[p] = out.get(p, 0) + 1; N //= p
        if N == 1: break
    return out, N
if __name__ == "__main__":
    n = int(sys.argv[1]); R = ring(n)
    for ks in eval(sys.argv[2]):
        g = G2_elem(n, ks, R); N = norm(g, n, R)
        kb = [((k + n) % (2*n)) - n for k in ks]
        fac, rest = factor(N)
        print(f"ks={ks}: v_2(N)={fac.get(2,0)}  w0={w0_shadow(kb)}  | odd accident primes (p: multiplicity) = { {p: e for p, e in fac.items() if p != 2} }  | unfactored cofactor digits: {len(str(rest))}")
