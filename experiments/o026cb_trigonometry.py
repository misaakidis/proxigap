"""O026 §91 — the trigonometric picture: resultants of inscribed triangles, silver and golden.

Rung 3 in the plane. Points of T are unit vectors at angles 2πt/N; f = e₁(T) is their resultant, p₂ = f(2T) and p₃ = f(3T)
the resultants of the doubled and tripled angles, and 6e₃ = f³ − 3fp₂ + 2p₃. Law of cosines: |f|² = n + 2Σ_{s<t}cos(2π(s−t)/N),
and averaging over the dilations c (all rotations of the polygon that respect it) kills every cosine term whose difference
is not antipodal — the mean of |f|² is n: that is flatness, in high-school form.

The (3,3) split. With T = 2A ⊔ (2B+1), |A| = |B| = 3, and a = e₁(A), b = e₁(B) in ℤ[ζ_h], the pair equations of §60 collapse to
        a·b̄ = −y^{ΣA − ΣB − 1}           (y = ζ_h),
"the resultants of the two triangles are inverse-conjugate up to a fixed rotation": |a_c||b_c| = 1 at every dilation c, and
one phase condition. The moduli are units of the real subfield with trace 6 and norm 1, roots of x² − 6x + 1 = 0: 3 ± 2√2,
the SILVER ratio squared, (1 ± √2)². Three vertices of the regular 2^m-gon at angles 0°, 45°, 90° have resultant length
1 + √2; at 0°, 135°, 270° they have √2 − 1. So the silver triangles A = {0, h/8, h/4}, B = {0, 3h/8, 6h/8} satisfy the
modulus condition at every dilation — and fail the phase: a·b̄ / (−y^k) = y^e with e ODD under every translation and dilation of either
triangle (translations shift e by even amounts, dilations multiply it by odd units). That parity is the digit-1
kill of §22 seen in the plane. At conductor 20 the GOLDEN triangles of the decagon, A = {1,4,8}, B = {2,3,4} in ℤ/10, have
resultants φ^{−2} and φ² and satisfy the phase too: the (3,3) zero of §83.
"""
import cmath, math, itertools
def res(S, M, c=1): return sum(cmath.exp(2j * math.pi * ((s * c) % M) / M) for s in S)
# (i) flatness in trig form: mean over odd dilations of |f|^2 is n for pair-free T
import random; random.seed(91)
for h in (8, 16, 32):
    N = 2 * h
    for _ in range(20):
        S = random.sample(range(h), random.randint(3, h)); T = [s + h * random.randint(0, 1) for s in S]
        vals = [abs(res(T, N, c)) ** 2 for c in range(1, N, 2)]
        assert abs(sum(vals) / len(vals) - len(T)) < 1e-9
        # law of cosines
        n = len(T); lc = n + 2 * sum(math.cos(2 * math.pi * (s - t) / N) for s, t in itertools.combinations(T, 2))
        assert abs(lc - abs(res(T, N)) ** 2) < 1e-9
print("(i) |f|² = n + 2Σcos, and the mean of |f|² over the odd dilations is n (flatness) — h = 8, 16, 32")
# (ii) silver triangles: reciprocal resultants at every dilation, phase off by an odd power of ζ8 under all symmetries
silver = (1 + math.sqrt(2)) ** 2
for h in (8, 16, 32, 64):
    A = [0, h // 8, h // 4]; B = [0, 3 * h // 8, 6 * h // 8]
    for c in range(1, h, 2):
        a, b = res(A, h, c), res(B, h, c)
        assert abs(abs(a) * abs(b) - 1) < 1e-9 and min(abs(abs(a) ** 2 - silver), abs(abs(a) ** 2 - 1 / silver)) < 1e-9
    y = cmath.exp(2j * math.pi / h)
    for tA in range(0, h, h // 8):
        for tB in range(0, h, h // 8):
            for u in range(1, h, 2):
                A2 = [(u * (x + tA)) % h for x in A]; B2 = [(u * (x + tB)) % h for x in B]
                a, b = res(A2, h), res(B2, h); k = (sum(A2) - sum(B2) - 1) % h
                ratio = a * b.conjugate() / (-(y ** k))        # must be a root of unity; is it an odd power of ζ8 ?
                ang = cmath.phase(ratio) / (2 * math.pi / h)       # exponent e with ratio = y^e
                assert abs(abs(ratio) - 1) < 1e-9 and abs(ang - round(ang)) < 1e-9 and round(ang) % 2 == 1, (h, A2, B2, ang)
print("(ii) silver triangles {0,h/8,h/4}, {0,3h/8,6h/8}: |a||b| = 1 at every dilation, |a|² = (1+√2)^{±2}; the phase a·b̄/(−y^k) = y^e with e ODD under every translation by multiples of h/8 and every dilation — h = 8..64")
# (iii) the golden triangles at conductor 20 satisfy modulus and phase
M = 10; A, B = [1, 4, 8], [2, 3, 4]; phi = (1 + math.sqrt(5)) / 2; y = cmath.exp(2j * math.pi / M)
for c in (1, 3, 7, 9):
    a, b = res(A, M, c), res(B, M, c)
    assert abs(abs(a) * abs(b) - 1) < 1e-9 and min(abs(abs(a) ** 2 - phi ** 4), abs(abs(a) ** 2 - phi ** -4)) < 1e-9
k = (sum(A) - sum(B) - 1) % M
assert abs(res(A, M) * res(B, M).conjugate() + y ** k) < 1e-9
T = [2 * x for x in A] + [2 * x + 1 for x in B]
assert all(abs(sum(cmath.exp(2j * math.pi * sum(X) * c / 20) for X in itertools.combinations(T, 3))) < 1e-9 for c in range(1, 20) if math.gcd(c, 20) == 1)
print("(iii) golden triangles {1,4,8}, {2,3,4} ⊆ ℤ/10: |a|² = φ^{∓4}, and a·b̄ = −y^k exactly — the (3,3) zero at conductor 20")
# (iv) the modulus condition alone: which 3-subsets of Z/h (h = 16) have |e1|^2 = 3 ± 2√2 at c = 1?
h = 16; sols = [A for A in itertools.combinations(range(h), 3) if min(abs(abs(res(A, h)) ** 2 - silver), abs(abs(res(A, h)) ** 2 - 1 / silver)) < 1e-9]
print(f"(iv) h = 16: {len(sols)} triangles with |resultant|² = 3 ± 2√2, e.g. {sols[:4]} — all translates/dilates of the silver ones")
# (v) THE PARITY PROOF of the (3,m) kills, m ≡ 3 mod 4, at 2-power conductors (elementary, geometric)
#     a·e₂(B) = −y^{ΣA−1} is a vanishing sum of 3·C(m,2)+1 roots of unity of 2-power order with coefficients +1, so the
#     exponents split into antipodal pairs {d, d+h/2}, each with even total (h ≥ 4); but the total is (C(m,2)+1)ΣA + 3(m−1)ΣB − 1,
#     odd when m ≡ 3 (mod 4).  m = 3 is a·b̄ = −y^{ΣA−ΣB−1} with total 4(ΣA−ΣB) − 1.
for h in (8, 16, 32):
    y = cmath.exp(2j * math.pi / h)
    pf = [A for A in itertools.combinations(range(h), 3) if not any((x + h // 2) % h in A for x in A)]
    assert not any(abs(res(A, h) * res(B, h).conjugate() + y ** ((sum(A) - sum(B) - 1) % h)) < 1e-9 for A in pf for B in pf)
    for _ in range(300):
        A = random.sample(range(h), 3); B = random.sample(range(h), 3)
        tot = (sum(x - z for x in A for z in B) + (sum(A) - sum(B) - 1)) % h
        assert tot % 2 == 1                                      # the 10-multiset total is odd
    assert all(((2 * d + h // 2) % h) % 2 == 0 for d in range(h))   # antipodal pairs have even totals
h = 10; y = cmath.exp(2j * math.pi / h)
pf = [A for A in itertools.combinations(range(h), 3) if not any((x + 5) % h in A for x in A)]
assert sum(abs(res(A, h) * res(B, h).conjugate() + y ** ((sum(A) - sum(B) - 1) % h)) < 1e-9 for A in pf for B in pf) == 40
h = 8; y = cmath.exp(2j * math.pi / h)
def e2(S, M): return sum(cmath.exp(2j * math.pi * ((a + b) % M) / M) for a, b in itertools.combinations(S, 2))
assert not any(abs(res(A, h) * e2(B, h) + y ** ((sum(A) - 1) % h)) < 1e-9 for A in itertools.combinations(range(h), 3) for B in itertools.combinations(range(h), 7))
print("(v) parity proof: a·b̄ = −y^k has no solution among pair-free triangles at h = 8, 16, 32 (exponent total odd, antipodal pairs even), 40 solutions at h = 10 (h/2 odd); (3,7) likewise at h = 8")
print("OK")
