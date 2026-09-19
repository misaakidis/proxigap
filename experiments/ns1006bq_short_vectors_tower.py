r"""Short vectors of the prime ideal along the tower: unfolding p from the base Z up to the polygon.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 92.
Level d = 2^(k-1):  Lambda_d = { a in Z^d : sum a_c omega_d^c = 0 mod p }  (the prime above p in Z[zeta_{2d}], index p, a cubic lattice scaled by sqrt d in the Minkowski metric).
LLL-reduced bases (sympy), shortest row found:  its length, largest coordinate, weight, against  p^(1/d)  (coordinate scale) and the Gaussian heuristic sqrt(d / (2 pi e)) p^(1/d).
Law to see:  (bits per coordinate) x (number of coordinates) ~ log2 p  while d < log2 p;  beyond that the coordinates are 0, +-1 and the vectors get SPARSER: weight w with C(d,w) 2^w ~ p."""
import sys, math
from sympy import isprime
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ
def root(p, order):
    for a in range(2, 10 ** 6):
        w = pow(a, (p - 1) // order, p)
        if pow(w, order // 2, p) == p - 1: return w
def shortest(p, d):
    if d == 1: return [p]
    w = root(p, 2 * d); rows = [[p] + [0] * (d - 1)]
    for c in range(1, d):
        r = [0] * d; r[0] = (-pow(w, c, p)) % p; r[c] = 1; rows.append(r)
    M = DomainMatrix([[ZZ(x) for x in r] for r in rows], (d, d), ZZ).lll()
    best = min((list(map(int, M.to_Matrix().row(i))) for i in range(d)), key=lambda r: sum(x * x for x in r))
    assert sum(x * pow(w, c, p) for c, x in enumerate(best)) % p == 0
    return best
if __name__ == "__main__":
    for p in (1179649, next(q for q in range(2 ** 40 + 1, 2 ** 41, 256) if isprime(q))):
        lp = math.log2(p); print(f"p = {p}  (log2 p = {lp:.1f}, p - 1 = 2^{((p - 1) & -(p - 1)).bit_length() - 1} * {(p - 1) >> (((p - 1) & -(p - 1)).bit_length() - 1)})")
        print("     d | shortest found: length  max|coord|  weight | p^(1/d)   Gaussian heuristic | bits/coord x d")
        for k in range(0, 8):
            d = 2 ** k
            if (p - 1) % (2 * d): break
            v = shortest(p, d); L = math.sqrt(sum(x * x for x in v)); mx = max(abs(x) for x in v); wt = sum(1 for x in v if x)
            print(f"   {d:4d} | {L:14.2f} {mx:10d} {wt:6d}   | {p ** (1 / d):10.2f} {math.sqrt(d / (2 * math.pi * math.e)) * p ** (1 / d):12.2f}   | {math.log2(mx + 1) * d:8.1f}" + ("      " + str(v) if d <= 8 else ""))
