"""o026wq: exact relative class numbers of Q(zeta_{2^n}) through n = 10, component stability, window sums, and the class-group shadow of a
failure above the knife edge (notes/CONDITIONAL_THEOREM_20261022.md 9.12).

Claims.
  1. [T] h^-(2^n) = 2^n prod_{s<=n} N_{Q(chi_s)/Q}(-B_{1,chi_s}/2), one Galois orbit of new odd characters per conductor (chi_s(5) = zeta_{2^(s-2)},
     chi_s(-1) = -1), norms as exact integer determinants: 17, 359057, 10449592865393414737 (the known values), then
     6262503984490932358745721482528922841978219389975605329 (182.0 bits) at 512 and a 146-digit integer (483.6 bits) at 1024.
     The ratio h^-(2^s)/h^-(2^(s-1)) is within one bit of the model 2^(s-3)(s/2 - log2(2 pi)) + 1 for s = 8, 9, 10 (no Siegel zeros:
     complex characters have L(1, chi) of generic size).
  2. [T] The conductor-512 new part is 76532353 * 7830753969553468937988617089, both prime, both = 1 mod 128; none of 17, 21121,
     29102880226241 divides the new parts at 512 or 1024 (stability of the small components, cf. Washington's theorem).
  3. [T] Action characters (unique odd psi with B_{1,psi^-1} = 0 mod l) have orders 16, 32, 64, 128, 128; the interval windows give
     c_l({1,3,5,7}) = 9, 18729, 8619613113108, 61937098, 1418505610385162784811976986; c_17({1..15}) = 0; c_21121({1..15}) = 10097;
     all five vanish on {1..127}; the two conductor-512 components do not vanish on {1..63}.
  4. [T] Of the 32320 conductor-512 windows escaping the three old components, exactly 8128 (8064 antipodal, 64 Klein cosets) also escape
     both new ones; these descend to real subfields.
  5. [D] Cofactor bound X = d^(d/2) / r^(d/64) against h^-: log2 X + 10 - log2 h^- is -208 at level 1024, -161 at 2048 (model h^-),
     +191 at 4096: the class-group shadow of a failure is nontrivial at exactly two levels.

Runtime: about 25 s.
"""
import math
from collections import Counter, defaultdict
from fractions import Fraction

LOG2R = 254.857
H1024 = int("38179747516021900283014985604877936079050434298415770979178110111657966530025473686623211459221094804056806258546803413585529937784557355710243921")
H512 = 6262503984490932358745721482528922841978219389975605329
L4, L5, C3 = 76532353, 7830753969553468937988617089, 29102880226241


def bareiss_det(M):
    n = len(M); M = [row[:] for row in M]; prev = 1; sign = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def new_part(s):
    """N_{Q(chi_s)/Q}(-B_{1,chi_s}/2) as a Fraction."""
    N = 2 ** s; M = max(N // 4, 1); D = max(M // 2, 1)
    coef = [0] * D; x = 1
    for i in range(M):
        for e, a in ((0, x), (1, (-x) % N)):
            val = (-1) ** e * a
            if M <= 2:
                coef[0] -= val * (1 if i == 0 else -1)
            else:
                q, r = divmod(i, D); coef[r] -= val * (-1) ** q
        x = x * 5 % N
    if D == 1:
        Nb = coef[0]
    else:
        Mx = [[0] * D for _ in range(D)]
        for j in range(D):
            for e, c in enumerate(coef):
                k = e + j
                if k < D:
                    Mx[k][j] += c
                else:
                    Mx[k - D][j] -= c
        Nb = bareiss_det(Mx)
    return Fraction(Nb, 2 ** ((s + 1) * D))


def is_prime(n):
    if n < 4:
        return n in (2, 3)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primitive_root(l):
    phi, fac, m, q = l - 1, [], l - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    return next(g for g in range(2, l) if all(pow(g, phi // q, l) != 1 for q in fac))


def action_character(s, l):
    N = 2 ** s; order5 = N // 4; log5, x = {}, 1
    for i in range(order5):
        log5[x] = (0, i); log5[(-x) % N] = (1, i); x = x * 5 % N
    z = pow(primitive_root(l), (l - 1) // order5, l); invN = pow(N, -1, l); hits = []
    for j in range(order5):
        def psi(a, j=j):
            e, i = log5[a % N]
            return (-1) ** e * pow(z, i * j, l) % l
        if invN * sum(pow(psi(a), -1, l) * a for a in range(1, N, 2)) % l == 0:
            hits.append(j)
    assert len(hits) == 1, (s, l, hits)
    j = hits[0]

    def psi_inv(a):
        e, i = log5[a % N]
        return (-1) ** e * pow(z, -i * j, l) % l
    return psi_inv, order5 // math.gcd(j, order5)


def main():
    parts = {s: new_part(s) for s in range(2, 11)}
    h = {}
    for n in range(6, 11):
        hn = Fraction(2 ** n)
        for s in range(2, n + 1):
            hn *= parts[s]
        assert hn.denominator == 1
        h[n] = hn.numerator
    assert (h[6], h[7], h[8], h[9], h[10]) == (17, 359057, 10449592865393414737, H512, H1024), h
    for s in (8, 9, 10):
        ratio = h[s] / h[s - 1]
        model = 2 ** (s - 3) * (s / 2 - math.log2(2 * math.pi)) + 1
        assert abs(math.log2(ratio) - model) < 1.0, (s, math.log2(ratio), model)
    new9 = h[9] // h[8]; new10 = h[10] // h[9]
    assert new9 == L4 * L5 and is_prime(L4) and is_prime(L5) and L4 % 128 == 1 and L5 % 128 == 1
    assert h[8] == 17 * 21121 * C3 and is_prime(C3)
    for l in (17, 21121, C3):
        assert new9 % l and new10 % l, l
    # 3. action characters and window sums
    comps = {17: action_character(6, 17), 21121: action_character(7, 21121), C3: action_character(8, C3),
             L4: action_character(9, L4), L5: action_character(9, L5)}
    assert [comps[l][1] for l in (17, 21121, C3, L4, L5)] == [16, 32, 64, 128, 128]
    c4 = {l: sum(comps[l][0](k) for k in (1, 3, 5, 7)) % l for l in comps}
    assert c4 == {17: 9, 21121: 18729, C3: 8619613113108, L4: 61937098, L5: 1418505610385162784811976986}, c4
    assert sum(comps[17][0](k) for k in range(1, 16, 2)) % 17 == 0
    assert sum(comps[21121][0](k) for k in range(1, 16, 2)) % 21121 == 10097
    assert all(sum(comps[l][0](k) for k in range(1, 128, 2)) % l == 0 for l in comps)
    assert all(sum(comps[l][0](k) for k in range(1, 64, 2)) % l != 0 for l in (L4, L5))
    # 4. coverage at conductor 512
    res = list(range(1, 512, 2)); n = len(res)
    v = {l: [comps[l][0](k) for k in res] for l in comps}
    buckets = defaultdict(list)
    for i in range(n):
        for j in range(i + 1, n):
            buckets[((v[17][i] + v[17][j]) % 17, (v[21121][i] + v[21121][j]) % 21121)].append((i, j))
    found = set()
    for (s1, s2), plist in buckets.items():
        tgt = ((-s1) % 17, (-s2) % 21121)
        for (i, j) in plist:
            for (k, m) in buckets.get(tgt, ()):
                if k not in (i, j) and m not in (i, j):
                    found.add(tuple(sorted((i, j, k, m))))
    esc = [W for W in found if all(sum(v[l][i] for i in W) % l == 0 for l in (C3, L4, L5))]
    assert len(found) == 132224 and len(esc) == 8128, (len(found), len(esc))

    def stab(W):
        ks = set(res[i] for i in W)
        return tuple(sorted(u for u in range(3, 512, 2) if all(u * k % 512 in ks for k in ks)))
    cnt = Counter(stab(W) for W in esc)
    assert cnt == Counter({(511,): 8064, (255, 257, 511): 64}), cnt
    # 5. class-group shadow
    hbits = {9: math.log2(h[9]), 10: math.log2(h[10])}
    for s in (11, 12):
        hbits[s] = hbits[s - 1] + 2 ** (s - 3) * (s / 2 - math.log2(2 * math.pi)) + 1
    shadow = {}
    for s in (10, 11, 12):
        d = 2 ** (s - 1)
        shadow[s] = d * (math.log2(d) / 2 - LOG2R / 64) + 10 - hbits[s]
    assert -215 < shadow[10] < -200 and -170 < shadow[11] < -150 and shadow[12] > 150, shadow
    print("h^- bits:", {n: round(math.log2(h[n]), 1) for n in h}, " new primes at 512:", L4, L5)
    print("c_l({1,3,5,7}):", c4, " c_17({1..15}) = 0")
    print("windows escaping all five components at conductor 512:", len(esc), dict(cnt))
    print("class-group shadow log2(|S_X|/h^-):", {s: round(x) for s, x in shadow.items()})
    print("o026wq: class numbers of the 2-power tower through 1024, component stability, window sums and shadow verified")


if __name__ == "__main__":
    main()
