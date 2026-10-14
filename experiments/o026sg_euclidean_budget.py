"""o026sg -- the Euclidean budget of the certificate: the chord mass, the sum over the level polygon's vertices of log2 of the certificate's
values, equals the depth plus the sum of log2 p over the odd primes at which the configuration is pierced; the certificate factors over Z
into 2-power torsion factors (exact structure, 2-adic mass equal to their degree, 15 in all on every seven-point set), odd-torsion factors
(units at every place, the cycles), and one core carrying the Lucas remainder, the accident and the whole odd leak; and at a real vertex
the certificate is a bilinear expression in four products of distances from the configuration's axis projections to the lines x = +-sqrt 2,
y = +-sqrt 2, the projections of the primitive 8th roots (places note section 7, framework section 245).

Setting.  Level 64 (k = 3), Q = (c - 2) P~ from o026rn, N = Res(phi^3, Q) from o026sb.norm, factorisation over Z by sympy, vertex values by
120-digit arithmetic; sets: the orbit, three resonant accidents (d - j = 4, 2, 3) and the loss set of sections 237 and 244.

Claims.
  (1) [P] chord mass = depth + sum over pierced odd primes of log2 p, the product formula for Q(c_n); [T] exact on the five sets, e.g. the orbit:
          31.57 = 20 + log2 3041, the configuration is pierced at exactly one odd prime, 3041 = 1 mod 32.
  (2) [T] factor structure: every set has the 2-power torsion factors (c - 2)(c + 2)^4 (c^2 - 2)(c^4 - 4c^2 + 2)^2, the fixed point, the square
          (the critical value -2, four times), the octagon and the 16-gon, with 2-adic mass 1 + 4 + 2 + 8 = 15
          equal to their degree and archimedean mass 15, odd-torsion factors (the point -1 and the 3-, 5-, 7-, 9-, 11-, 13-gons) with 2-adic
          mass 0 and archimedean mass 0, and exactly one core, of degree 81, 149, 146, 219, 141, carrying 2-adic mass 5, 13, 11, 9, 12 (depth
          minus 15), archimedean mass 16.6 to 30.3 and an odd leak of 7.6 to 21.3 bits.  The accident orbit is the core and it is not clean:
          a chat conjecture of this session ("accident orbits leak nothing") is refuted [X]; the per-orbit band is true but not sharp.
  (3) [P] at a real vertex t = e^(i theta), with eta_a = 2 cos(k_a theta) and y_a = 2 i sin(k_a theta), the cosine-side Pell coordinates are
          b + sqrt 2 a = prod(sqrt 2 - eta_a) and b - sqrt 2 a = prod(-sqrt 2 - eta_a), products of distances from the projections to the
          lines x = +-sqrt 2, the sine side the same with sqrt(-2), and Psi = ((q2 + (N-1) q1) m1 - q1 (m2 - (N-1) m1))/2 with (q1, q2) =
          (e1 a + b, e3 a + e2 b) and (m1, m2) likewise.  [T] checked to 50 digits at every vertex of the five sets against the integer Psi.
  (4) [D] for the field side: a configuration is pierced at an odd prime p only if log2 p <= chord mass - depth; at level 64 none of the five
          sets is pierced above 2^31.
Requires sympy and mpmath.  Runtime: about 1 min.
"""
import math
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import mpmath as mp  # noqa: E402
from sympy import Poly, ZZ, factor_list, symbols  # noqa: E402

from o026ns_chebyshev_line import psi_poly  # noqa: E402
from o026rn_octave_ring import pmul, ptilde, v2  # noqa: E402
from o026sb_orbit_formula import d_tower, norm  # noqa: E402

mp.mp.dps = 120
k, n = 3, 64
X = symbols("x")
SETS = {"orbit": [1, 5, 9, 17, 33, 37, 49], "acc4": [1, 17, 49, 97, 5, 37, 9], "acc2": [1, 17, 33, 113, 5, 37, 9],
        "loss": [5, 9, 17, 37, 65, 97, 113], "acc3": [1, 33, 49, 81, 5, 37, 41]}


def pell_c(vals, s2):
    """(a, b) with b + s2 a = prod(s2 - v); s2^2 = 2 s."""
    a, b = mp.mpc(0), mp.mpc(1)
    for v in vals:
        a, b = b - v * a, (s2 * s2) * a - v * b
    return a, b


def esym(vals, r):
    e = [mp.mpc(1)] + [mp.mpc(0)] * r
    for v in vals:
        for i in range(r, 0, -1):
            e[i] += v * e[i - 1]
    return e


def vertex_formula(ks, theta):
    N = len(ks)
    t = mp.exp(1j * theta)
    etas = [t ** a + t ** (-a) for a in ks]
    ys = [t ** a - t ** (-a) for a in ks]
    r2, rm2 = mp.sqrt(2), mp.sqrt(-2)
    a, b = pell_c(etas, r2)
    a2, b2 = pell_c(ys, rm2)
    Pc, Pcb = mp.mpc(1), mp.mpc(1)
    for v in etas:
        Pc *= r2 - v
        Pcb *= -r2 - v
    assert abs(b + r2 * a - Pc) < 1e-60 and abs(b - r2 * a - Pcb) < 1e-60  # (3): products of distances to x = +-sqrt 2
    e, e2 = esym(etas, 3), esym(ys, 3)
    q1, q2 = e[1] * a + b, e[3] * a + e[2] * b
    m1, m2 = e2[1] * a2 + b2, e2[3] * a2 + e2[2] * b2
    return ((q2 + (N - 1) * q1) * m1 - q1 * (m2 - (N - 1) * m1)) / 2


def run():
    t0 = time.time()
    out = {}
    for name, ks in SETS.items():
        Q = pmul([-2, 1], ptilde(ks))
        d = d_tower(Q, k)
        j = next(e for e, q in enumerate(Q) if q % 2)
        Nn = norm(Q, k)
        v = v2(abs(Nn))
        odd = abs(Nn) >> v
        chord = math.log2(abs(Nn))
        assert v == d and abs(chord - d - math.log2(odd)) < 1e-9  # (1)
        coeffs, off = psi_poly(ks)
        for a in range(2 ** k):
            theta = (2 * a + 1) * mp.pi / (2 * n)
            t = mp.exp(1j * theta)
            psi_direct = sum(c * t ** (i - off) for i, c in enumerate(coeffs))
            psi_formula = vertex_formula(ks, theta)
            assert abs(psi_direct - psi_formula) < 1e-50 * (1 + abs(psi_direct)), (name, a)  # (3)
        P = Poly(list(reversed(Q)), X, domain=ZZ)
        _, facs = factor_list(P.as_expr())
        tors, core, units = {}, [], 0
        for f, e in facs:
            fp = Poly(f, X, domain=ZZ)
            cf = tuple(int(c) for c in reversed(fp.all_coeffs()))
            Nf = norm(list(cf), k)
            m2, la = v2(abs(Nf)), math.log2(abs(Nf))
            if m2 == fp.degree() and abs(la - fp.degree()) < 1e-9:
                tors[cf] = tors.get(cf, 0) + e
            elif m2 == 0 and abs(la) < 1e-9:
                units += e
            else:
                core.append((fp.degree(), e, m2, la, (abs(Nf) >> m2).bit_length()))
        tmass = sum((len(cf) - 1) * m for cf, m in tors.items())
        assert tmass == 15 and len(core) == 1 and core[0][1] == 1, (name, tors, core)  # (2)
        assert tors == {(-2, 1): 1, (2, 1): 4, (-2, 0, 1): 1, (2, 0, -4, 0, 1): 2}, tors
        assert core[0][2] == d - 15 and units >= 1
        out[name] = (j, d, round(chord, 2), odd, core[0][0], core[0][2], round(core[0][3], 2), core[0][4])
    assert out["orbit"][:4] == (20, 20, 31.57, 3041)
    assert [out[s][4] for s in SETS] == [81, 149, 146, 219, 141] and [out[s][5] for s in SETS] == [5, 13, 11, 9, 12]
    assert max(math.log2(out[s][3]) for s in SETS) < 31  # (4)
    print("set: (j, d, chord mass, odd part, core degree, core 2-adic mass, core arch mass, core odd bits)")
    for s, r in out.items():
        print(f"  {s}: {r}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
