"""(t, a) = (3, 2), N = 5: the Plucker coordinates of W_T^perp are the Schur polynomials s_lambda(T), lambda in the 2 x 3 box.
A line l meets W_T  <=>  sum_{i<j} P_ij(l) m_ij(T) = 0,  m = r0 ^ r1,  r0 = (1,-e1,e2,-e3,0), r1 = (0,1,-e1,e2,-e3).
Monomial-pair line (delta_i, delta_j) is pierced by T  <=>  m_ij(T) = 0.   Exact zero sets over Z[zeta] (n = 16, 32, 64), against the
prediction from antipodal pairing of the (all-positive) monomials of each Schur polynomial."""
import itertools, sys
sys.path.insert(0, 'experiments')
def ring(n):
    h = n // 2
    def z(e):
        v = [0] * h; e %= n
        if e >= h: v[e - h] = -1
        else: v[e] = 1
        return v
    def add(a, b): return [p + q for p, q in zip(a, b)]
    def neg(a): return [-p for p in a]
    def mul(a, b):
        out = [0] * h
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i + j
                        if k >= h: out[k - h] -= x * y
                        else: out[k] += x * y
        return out
    return z, add, neg, mul
def run(n):
    z, add, neg, mul = ring(n); h = n // 2
    names = {(0,1): "1", (0,2): "e1", (0,3): "e2", (0,4): "e3", (1,2): "h2 = s(2)", (1,3): "s(2,1) = (x+y)(y+z)(z+x)", (1,4): "e1 e3",
             (2,3): "s(2,2)", (2,4): "e2 e3", (3,4): "e3^2"}
    zero = {k: [] for k in names}
    for T in itertools.combinations(range(n), 3):
        x, y, w = (z(a) for a in T)
        e1 = add(add(x, y), w); e2 = add(add(mul(x, y), mul(y, w)), mul(x, w)); e3 = mul(mul(x, y), w)
        one = z(0); O = [0] * h
        r0 = [one, neg(e1), e2, neg(e3), O]; r1 = [O, one, neg(e1), e2, neg(e3)]
        for (i, j) in names:
            m = add(mul(r0[i], r1[j]), neg(mul(r0[j], r1[i])))
            if not any(m): zero[(i, j)].append(T)
    pairs = [T for T in itertools.combinations(range(n), 3) if any((a + h) % n in T for a in T)]
    mu4 = [T for T in pairs if any(((a + h) % n in T) and any((b - a) % n in (n // 4, 3 * n // 4) for b in T) for a in T)]
    print(f"n={n}: {len(pairs)} 3-sets with an antipodal pair; {len(mu4)} of the form (coset of mu_4) minus a point")
    for k, nm in names.items():
        Z = zero[k]; tag = ""
        if Z: tag = "= mu_4-coset minus a point" if sorted(Z) == sorted(mu4) else "= sets with an antipodal pair" if sorted(Z) == sorted(pairs) else "OTHER"
        print(f"   m_{k[0]}{k[1]} = {nm:28s} vanishes on {len(Z):5d} sets  {tag}")
if __name__ == "__main__":
    for n in (16, 32, 64): run(n)
