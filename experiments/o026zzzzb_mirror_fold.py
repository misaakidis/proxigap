"""The mirror of a step of 1 is a fold.

The antipode x |-> -x pairs points of a step-1 target. The odd part of Y
vanishes on every such pair and at 0, so a target that is not symmetric
meets its mirror in at most s - 1 points. The even part is a polynomial
in x^2. It satisfies a graph equation of half the degree and half the
conductor. At the prize that half-size equation sits two under the
Mason budget at smaller shift 127, and only if its auxiliary factor
lies on the circle. Over F_97 the auxiliary factor of every degree-3
example misses the field.

[P] If Y is not equal to its mirror, the antipodal overlap has size at
    most s - 1. If Y equals its mirror, the target is an antipodal set
    plus one point and the equation is the pullback of one at half size.
[P] In every case w^{M/2} - H(w) = (w - pi^2) L(w) with deg H at most
    floor(s/2) and deg L = M/2 - 1.
[T] Over F_97 the 7-subsets of mu_32 on which x^8 has degree at most 3
    are 32 holes and 32 graphs of degree 3. Each degree-3 graph has
    empty overlap, folded degree 1, and an auxiliary factor with no
    root in the field.

Runtime about forty seconds.
The prize is not proved.
"""

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def trim(a, p):
    a = [(c % p) for c in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x % p == 0:
            continue
        for j, y in enumerate(b):
            if y % p:
                out[i + j] = (out[i + j] + x * y) % p
    return trim(out, p)


def divmod_poly(a, b, p):
    a = trim(a, p)
    b = trim(b, p)
    if b == [0]:
        raise ZeroDivisionError
    quot = [0] * max(1, len(a) - len(b) + 1)
    inv = pow(b[-1], p - 2, p)
    steps = 0
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        factor = a[-1] * inv % p
        shift = len(a) - len(b)
        if factor:
            if shift >= len(quot):
                quot.extend([0] * (shift - len(quot) + 1))
            quot[shift] = factor
            for i, c in enumerate(b):
                a[shift + i] = (a[shift + i] - factor * c) % p
        a.pop()
        a = trim(a, p)
        steps += 1
        if steps > len(quot) + len(b) + 5:
            raise RuntimeError("division did not drop degree")
    return trim(quot, p), a


def poly_gcd(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while not (len(b) == 1 and b[0] == 0):
        if len(a) < len(b):
            a, b = b, a
        _, rem = divmod_poly(a, b, p)
        a, b = b, rem
    inv = pow(a[-1], p - 2, p)
    return [(c * inv) % p for c in a]


def inflate(poly):
    out = [0] * (2 * (len(poly) - 1) + 1)
    for i, c in enumerate(poly):
        out[2 * i] = c
    return out


def mirror_parts(poly):
    even = [poly[k] for k in range(0, len(poly), 2)]
    odd = [poly[k] for k in range(1, len(poly), 2)]
    return even, odd


def check_graph(y_coeffs, pi, modulus, p):
    """x^M - Y = (x - pi) T, with Y given and Y(pi) = pi^M."""
    y = trim(y_coeffs, p)
    z = [(-c) % p for c in y]
    while len(z) <= modulus:
        z.append(0)
    z[modulus] = 1
    z = trim(z, p)
    quot, rem = divmod_poly(z, [(-pi) % p, 1], p)
    assert rem == [0]
    target = quot
    mirrored = [(((-1) ** i) * c) % p for i, c in enumerate(target)]
    left_a = mul([(-pi) % p, 1], target, p)
    left_b = mul([pi % p, 1], mirrored, p)
    total = [0] * max(len(left_a), len(left_b))
    for i, c in enumerate(left_a):
        total[i] = (total[i] + c) % p
    for i, c in enumerate(left_b):
        total[i] = (total[i] + c) % p
    y_odd = [y[k] if k % 2 else 0 for k in range(len(y))]
    y_odd = trim(y_odd, p)
    rhs = trim([(-2 * c) % p for c in y_odd], p)
    assert trim(total, p) == rhs

    common = poly_gcd(target, mirrored, p)
    assert all(common[k] == 0 for k in range(1, len(common), 2))
    overlap = len(common) - 1
    degree = len(y) - 1
    if y_odd != [0]:
        assert overlap + 1 <= len(y_odd) - 1 <= degree
        assert overlap <= degree - 1

    residue, residue_rem = divmod_poly(target, common, p)
    assert residue_rem == [0]
    even, odd = mirror_parts(residue)
    # G = pi F - E, with F the odd part and E the even part.
    width = max(len(even), len(odd))
    gee = [0] * width
    for i, c in enumerate(odd):
        gee[i] = (gee[i] + pi * c) % p
    for i, c in enumerate(even):
        gee[i] = (gee[i] - c) % p
    gee = trim(gee, p)
    bee = trim(mirror_parts(common)[0], p)
    predicted = mul([0, 1], mul(inflate(bee), inflate(gee), p), p)
    assert trim(predicted, p) == y_odd

    y_even = trim(mirror_parts(y)[0], p)
    bee_gee = mul(bee, gee, p)
    height = [0] * max(len(y_even), len(bee_gee))
    for i, c in enumerate(y_even):
        height[i] = (height[i] + c) % p
    for i, c in enumerate(bee_gee):
        height[i] = (height[i] + pi * c) % p
    height = trim(height, p)
    assert len(height) - 1 <= degree // 2
    ell = mul(bee, odd if odd else [0], p)
    folded = mul([(-pi * pi) % p, 1], ell, p)
    half = [0] * (modulus // 2 + 1)
    half[modulus // 2] = 1
    for i, c in enumerate(height):
        half[i] = (half[i] - c) % p
    assert trim(folded, p) == trim(half, p)
    assert len(ell) - 1 == modulus // 2 - 1
    return overlap, len(height) - 1, ell


def random_graph():
    p = 101
    modulus = 8
    points = [3, (p - 3) % p, 4, 5, 6, 7, 8]
    target = [1]
    for root in points:
        target = mul(target, [(-root) % p, 1], p)
    pi = 9
    graph = mul([(-pi) % p, 1], target, p)
    y = trim([(-c) % p for c in graph[:-1]], p)
    overlap, height, _ = check_graph(y, pi, modulus, p)
    assert overlap == 2
    assert height == (len(y) - 1) // 2


def even_pullback():
    p = 101
    modulus = 8
    pi = 2
    # B = (w - 4)(w - 9)(w - 16), and pi^2 = 4 is a root: avoid that.
    bee = [1]
    for root in (3, 9, 16):
        bee = mul(bee, [(-root) % p, 1], p)
    assert bee[-1] % p == 1
    half = mul([(-pi * pi) % p, 1], bee, p)
    # w^{M/2} - H = (w - pi^2) B, so H is minus the lower terms of that product.
    assert len(half) - 1 == modulus // 2
    y = inflate(trim([(-c) % p for c in half[:-1]], p))
    # Y is even, and x^M - Y = (x^2 - pi^2) B(x^2) = (x - pi)(x + pi) B(x^2).
    target = mul([pi % p, 1], inflate(bee), p)
    overlap, height, ell = check_graph(trim(y, p), pi, modulus, p)
    assert overlap == modulus - 2
    assert trim(ell, p) == trim(bee, p)
    assert height <= (len(trim(y, p)) - 1) // 2
    mirrored = [(((-1) ** i) * c) % p for i, c in enumerate(target)]
    common = poly_gcd(target, mirrored, p)
    assert len(common) - 1 == modulus - 2


def prize_arithmetic():
    modulus = 1 << 13
    q = 128
    smaller = 127
    half_shift = smaller // 2
    half_modulus = modulus // 2
    budget = half_shift * (2 * q + 2) - 2 * half_modulus + 4
    assert half_shift == 63 and half_modulus == 4096
    assert budget == 8066
    assert q * half_shift == 8064
    assert budget - q * half_shift == 2
    # Direct bound of section 281 still stops at 126, one step below.
    full = smaller * (2 * q + 2) - 2 * modulus + 4
    assert q * smaller == 16256 and full == 16386
    assert R > (q * smaller + 1)


def census():
    p = 97
    gen = 19
    mu = [pow(gen, i, p) for i in range(32)]
    mu_set = set(mu)
    powers = [[pow(z, k, p) for k in range(9)] for z in mu]
    holes = graphs = 0
    from itertools import combinations

    for comb in combinations(range(32), 7):
        rows = [powers[i][:4] + [powers[i][8]] for i in comb]
        used = [False] * 7
        pivot = {}
        failed = False
        for col in range(4):
            piv = next((r for r in range(7) if not used[r] and rows[r][col] % p), None)
            if piv is None:
                failed = True
                break
            used[piv] = True
            pivot[col] = piv
            inv = pow(rows[piv][col], p - 2, p)
            rows[piv] = [v * inv % p for v in rows[piv]]
            for r in range(7):
                if r != piv and rows[r][col]:
                    factor = rows[r][col]
                    rows[r] = [(rows[r][c] - factor * rows[piv][c]) % p for c in range(5)]
        if failed or any(rows[r][4] for r in range(7) if not used[r]):
            continue
        coef = [rows[pivot[c]][4] % p for c in range(4)]
        degree = max((k for k, c in enumerate(coef) if c), default=0)
        if degree == 0:
            holes += 1
            continue
        assert degree == 3 and coef[0] != 0
        roots = [
            z
            for z in range(p)
            if (pow(z, 8, p) - (coef[3] * pow(z, 3, p) + coef[2] * pow(z, 2, p) + coef[1] * z + coef[0])) % p == 0
        ]
        extra = [z for z in roots if z not in mu_set]
        target = [z for z in roots if z in mu_set]
        assert len(roots) == 8 and len(extra) == 1 and len(target) == 7
        derivative = lambda z, coef=coef: (8 * pow(z, 7, p) - (3 * coef[3] * pow(z, 2, p) + 2 * coef[2] * z + coef[1])) % p
        assert all(derivative(z) != 0 for z in roots)
        overlap, height, ell = check_graph(coef, extra[0], 8, p)
        assert overlap == 0 and height == 1 and len(ell) - 1 == 3
        field_roots = 0
        for z in range(p):
            value = 0
            for c in reversed(ell):
                value = (value * z + c) % p
            field_roots += value == 0
        assert field_roots == 0
        graphs += 1
    assert holes == 32 and graphs == 32


def main():
    random_graph()
    even_pullback()
    prize_arithmetic()
    census()
    print("o026zzzzb ok")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
