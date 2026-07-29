"""Per-witness prime certification via pairSep = Res(Phi_n, expPoly r A - expPoly r B).

Companion to Proxigap/Domain/HistogramStability.lean (pair_iff_of_lt_pairSep):
for p not dividing pairSep(n, r, A, B), the char-p syndrome collision at row r
is equivalent to the char-0 one.  Hence a sporadic (char-p-only) pair can exist
ONLY at primes dividing pairSep -- and gcd over the rows r = 1..q gives the
complete finite set of odd primes where the pair can EVER collide on the whole
band.  This converts the census's large-p die-off trend into a per-witness
theorem-backed certificate.

Exact integer arithmetic throughout: pairSep is computed as the field norm
N(f(zeta_n)) = det of the multiplication-by-f matrix on Z[x]/Phi_n in the power
basis (equals the resultant up to sign, which is irrelevant to divisibility).

Verified instance (the v5_q2_t4 / p = 97 sporadic argmax pair from the census):
  A = {0,1,2,4}, B = {3,5,18,20}, n = 32, q = 2
  r = 1: pairSep = 9442562 = 2 * 97 * 48673
  r = 2: pairSep =   37636 = 2^2 * 97^2
  gcd = 194 = 2 * 97  ==>  the pair collides at NO odd prime except 97.
"""
from fractions import Fraction
from math import gcd


def cyclotomic_two_power(n):
    """Phi_n for n = 2^k, k >= 1: x^(n/2) + 1. Returns degree d = n/2."""
    assert n >= 2 and n & (n - 1) == 0
    return n // 2


def polmod_two_power(p, d):
    """Reduce coefficient list (index = power) mod x^d + 1."""
    out = [0] * d
    for i, c in enumerate(p):
        q, r = divmod(i, d)
        out[r] += c * ((-1) ** q)
    return out


def mulmod(a, b, d):
    prod = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] += x * y
    return polmod_two_power(prod, d)


def det_int(M):
    m = [[Fraction(v) for v in row] for row in M]
    N = len(m)
    d = Fraction(1)
    for c in range(N):
        piv = next((i for i in range(c, N) if m[i][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, N):
            f = m[i][c] / m[c][c]
            if f:
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    assert d.denominator == 1
    return int(d)


def pair_sep(n, r, A, B):
    """|Res(Phi_n, expPoly r A - expPoly r B)| for n a 2-power (as norm det)."""
    d = cyclotomic_two_power(n)
    f = [0] * n
    for a in A:
        f[(r * a) % n] += 1
    for b in B:
        f[(r * b) % n] -= 1
    fbar = polmod_two_power(f, d)
    cols = []
    for k in range(d):
        xk = [0] * d
        xk[k] = 1
        cols.append(mulmod(fbar, xk, d))
    M = [[cols[k][i] for k in range(d)] for i in range(d)]
    return abs(det_int(M))


def certify(n, q, A, B):
    """Return (per-row pairSeps, gcd over rows) -- odd primes dividing the gcd
    are the ONLY primes where (A,B) can collide on the whole band 1..q."""
    seps = [pair_sep(n, r, A, B) for r in range(1, q + 1)]
    g = 0
    for s in seps:
        g = gcd(g, s)
    return seps, g


if __name__ == "__main__":
    A, B = [0, 1, 2, 4], [3, 5, 18, 20]
    seps, g = certify(32, 2, A, B)
    print("v5_q2_t4 sporadic argmax pair:", A, B)
    for r, s in enumerate(seps, 1):
        print(f"  r={r}: pairSep = {s}")
    print(f"  gcd over band = {g}  (odd primes dividing it = the complete collision set)")
    assert seps == [9442562, 37636] and g == 194
    print("  certificate: collides at no odd prime except 97.  VERIFIED")
