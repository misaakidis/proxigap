"""Pinning the root of unity of 2-power Jacobi sums by (1 - zeta)-adic congruences.
v(x) := v_{(1-zeta)}(x) = v_2(N(x)) since (2) = (1 - zeta)^phi.  For the true J = J(chi^a, chi^b) of order N over F_p we compute
v(J + 1) and, for every associate u = +-zeta^e, v(uJ + 1); if the maximum is attained only at u = 1 the congruence pins J."""
import sys
from flint import fmpz_mat
from jacobi_tower import primitive_root, direct_jacobi, ring_mul, zeta_pow, conj
def norm_v2(x, phi):            # v_2 of the norm via the multiplication matrix determinant
    rows = []
    for m in range(phi):
        e = [0]*phi; e[m] = 1; rows.append(ring_mul(x, e, phi))
    d = int(fmpz_mat(rows).det())
    if d == 0: return 10**9
    v = 0
    while d % 2 == 0: d //= 2; v += 1
    return v
def pin_report(p, N, a, b):
    phi = N//2; g = primitive_root(p); J = direct_jacobi(p, g, N, a, b)
    one = [1] + [0]*(phi-1)
    best = {}
    for s in (1, -1):
        for e in range(N):
            u = [s*c for c in zeta_pow(e, phi)]
            x = [c + o for c, o in zip(ring_mul(u, J, phi), one)]
            best[(s, e)] = norm_v2(x, phi)
    vJ = best[(1, 0)]; top = max(best.values()); winners = [k for k, v in best.items() if v == top]
    return vJ, top, winners
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    primes = [p for p in range(N+1, 60000, N) if all(p % q for q in range(2, int(p**0.5)+1))][:6]
    for (a, b) in ((1, 1), (1, 2), (1, 3), (3, 5)):
        print("N", N, "(a,b) =", (a, b))
        for p in primes:
            vJ, top, winners = pin_report(p, N, a, b)
            print("   p", p, ": v(J+1) =", vJ, " max over associates =", top, " attained by", len(winners), "associates:", winners[:6])
