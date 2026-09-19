r"""Fermat, Thabit, Mersenne: which torus carries the 2-power polygon.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 130.
Over F_p the conic x^2 - D y^2 = 1 is a torus of order p - (D/p): the split one (hyperbola xy = 1, the multiplicative group, order p - 1) or the non-split one
(the circle x^2 + y^2 = 1 when p = 3 mod 4, order p + 1); the degenerate case D = 0 is the additive group (order p).  A 2^v-gon fits iff 2^v divides the order.
  Q1  exactly one side is 2-smooth-capable: for every odd prime one of v_2(p-1), v_2(p+1) equals 1 (they are consecutive even numbers), decided by p mod 4; and 24 | p^2 - 1 for p > 3
  Q2  the four families:   split, kappa = 1: Fermat 2^v + 1      split, kappa = 3: Thabit (second kind) 3 * 2^v + 1
                           circle, kappa = 1: Mersenne 2^v - 1   circle, kappa = 3: Thabit (first kind) 3 * 2^v - 1
      brute force: the group is cyclic of the stated order, the fold (squaring) is 2-to-1 on the 2-part, and its eventual image is mu_kappa: a point, or mu_3 with dynamics 1 + 2
  Q3  on the circle the fold is (x, y) -> (2x^2 - 1, 2xy): the Chebyshev / double-angle map of section 87 on the x-coordinate
  Q4  the prize prime r (BLS12-381 scalar field): r = 1 mod 4, v_2(r-1) = 32, v_2(r+1) = 1: split (hyperbolic) side; kappa = (r-1)/2^32 = 3 * 11 * 19 * 10177 * 125527 * 859267
      * 906349^2 * 2508409 * 2529403 * 52437899 * 254760293^2 (product checked): composite, divisible by 3, not of the form 3 * 2^n +- 1: r is none of the four families
"""
import itertools
from math import gcd
def isprime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
v2 = lambda x: (x & -x).bit_length() - 1
def Q1():
    for p in range(3, 20000, 2):
        if isprime(p):
            assert min(v2(p - 1), v2(p + 1)) == 1 and (v2(p - 1) > 1) == (p % 4 == 1)
            if p > 3: assert (p * p - 1) % 24 == 0
    print("PASS Q1  every odd prime < 20000: one of v_2(p-1), v_2(p+1) is 1 (p = 1 mod 4: the multiplicative group is the 2-rich torus; p = 3 mod 4: the circle); 24 | p^2 - 1")
def circle(p):
    pts = [(x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == 1]
    mul = lambda a, b: ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    return pts, mul
def eventual(elems, sq):
    S = set(elems)
    while True:
        T = {sq(a) for a in S}
        if T == S: return S
        S = T
def Q23():
    rows = []
    for name, p, kappa, split in (("Fermat", 17, 1, True), ("Fermat", 257, 1, True), ("Thabit II", 13, 3, True), ("Thabit II", 97, 3, True), ("Thabit II", 193, 3, True),
                                  ("Mersenne", 31, 1, False), ("Mersenne", 127, 1, False), ("Thabit I", 23, 3, False), ("Thabit I", 47, 3, False), ("Thabit I", 191, 3, False)):
        assert isprime(p)
        if split:
            G = list(range(1, p)); sq = lambda a: a * a % p; order = p - 1
        else:
            assert p % 4 == 3
            pts, mul = circle(p); G = pts; sq = lambda a: mul(a, a); order = p + 1
            assert all(sq(a) == ((2 * a[0] * a[0] - 1) % p, (2 * a[0] * a[1]) % p) for a in G)          # Q3: Chebyshev T_2 on the x-coordinate
        assert len(G) == order == kappa * (1 << v2(order))
        if split: one = 1; mulg = lambda a, b: a * b % p
        else: one = (1, 0); mulg = mul
        def ordel(a):
            k, y = 1, a
            while y != one: y = mulg(y, a); k += 1
            return k
        assert any(ordel(a) == order for a in G[: 200] + G[-50:])                                       # cyclic: an element of full order exists
        ev = eventual(G, sq); assert len(ev) == kappa
        fixed = sum(1 for a in ev if sq(a) == a); assert (fixed, len(ev) - fixed) == ((1, 0) if kappa == 1 else (1, 2))
        rows.append(f"{name} {p} (order {order} = {kappa}*2^{v2(order)})")
    print("PASS Q2/Q3  cyclic of the stated order, eventual image of the fold = mu_kappa (a point, or mu_3 with one fixed point and one 2-cycle); on the circle the fold is (2x^2-1, 2xy):")
    print("           " + "; ".join(rows))
def Q4():
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert isprime(r) and r % 4 == 1 and v2(r - 1) == 32 and v2(r + 1) == 1
    kappa = (r - 1) >> 32
    fac = [3, 11, 19, 10177, 125527, 859267, 906349, 906349, 2508409, 2529403, 52437899, 254760293, 254760293]
    prod = 1
    for f in fac: assert isprime(f); prod *= f
    assert prod == kappa
    assert kappa % 3 == 0 and not any(kappa == 3 * 2 ** n + s for n in range(0, 300) for s in (1, -1))
    print(f"PASS Q4  the prize prime: split side, 2^32 | r - 1, v_2(r + 1) = 1; kappa = (r-1)/2^32 has {len(fac)} prime factors (product checked), bit length {kappa.bit_length()}: not Fermat, Thabit or Mersenne")
if __name__ == "__main__":
    Q1(); Q23(); Q4()
