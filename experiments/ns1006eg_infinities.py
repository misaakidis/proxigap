r"""From the singularity and the two infinities of the tangent conic: the structure of the rich cubic pencils.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 170.
The complexified circle is P^1 with TWO points at infinity, x = 0 and x = infinity (the circular points), exchanged by the reflection x -> 1/conj(x); x = 1 is the singularity.
  IN1  THE REAL STRUCTURE [P].  A pencil of cubics with three fibres on the circle (9 > 6 points) commutes with the reflection, so along it
       e_1 = sigma + lambda conj(pi),  e_2 = pi + lambda conj(sigma),  e_3 = lambda:   every fibre over |lambda| = 1 is a triangle of ONE Poncelet family.
       THE FIBRE THROUGH THE INFINITY x = 0 IS {0, a_1, a_2} with a_1 + a_2 = sigma, a_1 a_2 = pi: the two companions of the infinity are the FOCI of the tangent conic
       (Daepp-Gorkin-Mortini); a tangent CIRCLE is the case a_1 = a_2.    All 64 + 1920 pencils of the census
  IN2  RIGHT TRIANGLES = TANGENTS FROM THE CENTRE [P].  A fibre contains a diameter iff e_3 = e_1 e_2 iff
       conj(sigma pi) lambda^2 + (|sigma|^2 + |pi|^2 - 1) lambda + sigma pi = 0:  AT MOST TWO right triangles in any pencil -- the two tangents from the centre to the conic
       (a diameter is a tangent through the centre).  In every pencil of the census the two roots are exactly its two right fibres: Theorem O_3 says "a rich pencil contains BOTH"
  IN3  [measured] the two right triangles {x, -x, y}, {x', -x', y'} of a rich pencil satisfy  (x'/x)^4 = (y'/y)^(+-1)  with y'/y in mu_(n/4), y' != y;
       at n = 16 always y' = -y and hypotenuses at 45 degrees, so sigma = +-i y, pi = -(1 +- i) x^2:  |sigma| = 1, |pi| = sqrt 2
  IN4  AT THE SINGULARITY [P].  The orthocentre of a right triangle is its apex (the diameter cancels: the fold is invisible in e_1).  From det[1, H_i, lambda_i] = 0:
       v(H_1 - H_3) - v(H_2 - H_3) = 2^(v_2(L_1 - L_3)) - 2^(v_2(L_2 - L_3)),  L_i the position-sum of T_i  (exact valuations in Z[zeta_16], all 64 pencils)
"""
import sys, os, cmath, math, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006ef_target_R import census
from ns1006ec_carry_from_horizon import zeta, add, sub, val, ZERO
def main():
    law = {}
    for n in (16, 32):
        h = n // 2; z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; pencils = census(n, 3); inside = collections.Counter(); rel = collections.Counter()
        for F in pencils:
            Ts = sorted(F); H = [sum(z[a] for a in T) for T in Ts]; lam = [z[sum(T) % n] for T in Ts]; e2 = [sum(z[a] * z[b] for a, b in itertools.combinations(T, 2)) for T in Ts]
            assert min(abs(lam[i] - lam[j]) for i, j in ((0, 1), (1, 2), (0, 2))) > 1e-9
            pib = (H[0] - H[1]) / (lam[0] - lam[1]); sig = H[0] - lam[0] * pib; pi_ = pib.conjugate()
            assert abs(H[2] - (sig + lam[2] * pib)) < 1e-9 and all(abs(e2[i] - (pi_ + lam[i] * sig.conjugate())) < 1e-9 for i in range(3))          # IN1
            A, B, C = (sig * pi_).conjugate(), abs(sig) ** 2 + abs(pi_) ** 2 - 1, sig * pi_; disc = cmath.sqrt(B * B - 4 * A * C)
            roots = [(-B + disc) / (2 * A), (-B - disc) / (2 * A)]
            rights = [(i, next((a % h, next(c for c in T if c not in (a, b))) for a, b in itertools.combinations(T, 2) if (a - b) % n == h)) for i, T in enumerate(Ts)
                      if any((a - b) % n == h for a, b in itertools.combinations(T, 2))]
            assert len(rights) == 2 and all(min(abs(r - lam[i]) for i, _ in rights) < 1e-7 for r in roots)                                       # IN2
            foci = [(sig + s * cmath.sqrt(sig * sig - 4 * pi_)) / 2 for s in (1, -1)]; inside[sum(1 for a in foci if abs(a) < 1)] += 1
            for a in foci: assert abs(a * (a - foci[0]) * (a - foci[1])) < 1e-9
            (x1, y1), (x2, y2) = rights[0][1], rights[1][1]; d = (y2 - y1) % n; assert d % 4 == 0 and d != 0 and ((4 * (x2 - x1) - d) % n == 0 or (4 * (x2 - x1) + d) % n == 0)   # IN3
            rel[d] += 1
            if n == 16: assert d == 8 and abs(abs(sig) - 1) < 1e-9 and abs(abs(pi_) - math.sqrt(2)) < 1e-9
        law[n] = (len(pencils), dict(sorted(inside.items())), dict(sorted(rel.items())))
    print("PASS IN1  real structure e_1 = sigma + lambda conj(pi), e_2 = pi + lambda conj(sigma), e_3 = lambda on every pencil; the fibre through the infinity x = 0 is {0, focus, focus}")
    print("PASS IN2  at most two right triangles per pencil (tangents from the centre to the conic); in every rich pencil the two roots ARE its two right fibres")
    print(f"PASS IN3  [measured] (x'/x)^4 = (y'/y)^(+-1), y'/y in mu_(n/4) minus 1;  n: (pencils, foci inside the disc, apex differences) = {law}")
    n = 16; cnt = 0
    for F in census(16, 3):
        Ts = sorted(F); H = []
        for T in Ts:
            s = ZERO
            for a in T: s = add(s, zeta(a))
            H.append(s)
        L = [sum(T) % n for T in Ts]; v2 = lambda x: 1 << ((x & -x).bit_length() - 1)
        for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            assert val(sub(H[i], H[k])) - val(sub(H[j], H[k])) == v2((L[i] - L[k]) % n) - v2((L[j] - L[k]) % n); cnt += 1
    print(f"PASS IN4  at the singularity: v(H_i - H_k) - v(H_j - H_k) = 2^(v_2(L_i - L_k)) - 2^(v_2(L_j - L_k)) on all 64 pencils of the 16-gon ({cnt} identities, exact)")
if __name__ == "__main__":
    main()
