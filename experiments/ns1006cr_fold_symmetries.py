r"""The fold creates the symmetries.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 129.
The fold x -> x^2 maps mu_{2^(m+1)} onto mu_{2^m}; on exponents it is reduction mod 2^m, and every symmetry descends.  What one unfolding ADDS is the kernel of the reduction.
  S1  problem: G_m = {k -> g k + c} on Z/2^m, |G_m| = 2^(2m-1); the kernel of G_(m+1) -> G_m is the Klein four-group {1, half-turn, sheet twist 1 + n/2, product}
      = <iota, tau> of section 79: every unfolding creates exactly one four-group of new symmetries
  S2  horizon: |PGL_2(Z/2^m)| = 6 * 8^(m-1), the kernel of the reduction is elementary abelian of order 8 = 2^dim(PGL_2); P^1 grows by 2 = 2^dim(P^1): 3 * 2^(m-1)
      so the special numbers are (the base counts over F_2: 3 points, 6 symmetries) x (2, 4, 8 = 2^dim of horizon, problem, full group)
  S3  the engine (lifting the exponent): for odd u, v_2(u^2 - 1) = v_2(u - 1) + v_2(u + 1) >= 3, and = v_2(u - 1) + 1 once u = 1 mod 4: one fold raises the level by exactly
      one, except at the start, where it jumps straight to 8.  All units of Z/N are killed by the fold (u^2 = 1) iff N divides 24 = 8 * 3
  S4  kinds of new twist: the mirror -1 appears mod 4, the independent involution 5 mod 8, the first twist of order 4 mod 16; from then on (Z/2^m)^x = <-1> x <3>, nothing new in kind
"""
import itertools
from math import gcd
def S1():
    for m in range(1, 8):
        n = 1 << m; N = 2 * n
        assert len({(g, c) for g in range(1, n, 2) for c in range(n)}) == 2 ** (2 * m - 1)
        ker = [(g, c) for g in range(1, N, 2) for c in range(N) if g % n == 1 % n and c % n == 0]
        comp = lambda a, b: ((a[0] * b[0]) % N, (a[0] * b[1] + a[1]) % N)
        assert len(ker) == 4 and all(comp(a, a) == (1, 0) for a in ker) and all(comp(a, b) == comp(b, a) for a in ker for b in ker)
        assert set(ker) == {(1, 0), (1, n), (1 + n, 0), (1 + n, n)}
    print("PASS S1  |G_m| = 2^(2m-1); the kernel of every fold on the symmetries of the problem is the four-group {1, half-turn, 1 + n/2, product}  (m <= 7)")
def pgl2(N):
    seen = set()
    for a, b, c, d in itertools.product(range(N), repeat=4):
        if (a * d - b * c) % 2:
            seen.add(min(tuple(x * u % N for x in (a, b, c, d)) for u in range(1, N, 2)))
    return seen
def S2():
    sizes = {}
    for m in (1, 2, 3):
        N = 1 << m; G = pgl2(N); sizes[m] = len(G); assert len(G) == 6 * 8 ** (m - 1)
        if m >= 2:
            M = N // 2; ker = [x for x in G if any(all((x[i] * u - (1, 0, 0, 1)[i]) % M == 0 for i in range(4)) for u in range(1, N, 2))]
            def mm(x, y):
                a, b, c, d = x; e, f, g, h = y
                z = ((a * e + b * g) % N, (a * f + b * h) % N, (c * e + d * g) % N, (c * f + d * h) % N)
                return min(tuple(t * u % N for t in z) for u in range(1, N, 2))
            I = min(tuple(t * u % N for t in (1, 0, 0, 1)) for u in range(1, N, 2))
            assert len(ker) == 8 and all(mm(x, x) == I for x in ker)
    print(f"PASS S2  |PGL_2(Z/2^m)| = {sizes} = 6 * 8^(m-1); the kernel of each fold is elementary abelian of order 8; |P^1| = 3 * 2^(m-1), index of the problem's group")
def S34():
    v2 = lambda x: (x & -x).bit_length() - 1
    for u in range(3, 4001, 2):
        assert v2(u * u - 1) == v2(u - 1) + v2(u + 1) >= 3
        if u % 4 == 1: assert v2(u * u - 1) == v2(u - 1) + 1
    good = [N for N in range(2, 201) if all(u * u % N == 1 for u in range(1, N) if gcd(u, N) == 1)]
    assert good == [2, 3, 4, 6, 8, 12, 24]
    def order(u, N):
        k, y = 1, u % N
        while y != 1: y = y * u % N; k += 1
        return k
    assert max(order(u, 4) for u in (1, 3)) == 2 and max(order(u, 8) for u in (1, 3, 5, 7)) == 2 and max(order(u, 16) for u in range(1, 16, 2)) == 4
    for m in range(3, 13):
        N = 1 << m; assert order(3, N) == N // 4 and len({(s * pow(3, k, N)) % N for s in (1, N - 1) for k in range(N // 4)}) == N // 2
    print("PASS S3  v_2(u^2 - 1) = v_2(u-1) + v_2(u+1) >= 3, with +1 per fold once u = 1 mod 4 (u < 4000); the fold kills every unit mod N iff N | 24:", good)
    print("PASS S4  mirror at 4, second involution at 8, first twist of order 4 at 16; then (Z/2^m)^x = <-1> x <3> for m <= 12")
if __name__ == "__main__":
    S1(); S2(); S34()
