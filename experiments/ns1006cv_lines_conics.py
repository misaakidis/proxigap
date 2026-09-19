r"""Lines over the prize-type prime, their meeting at infinity and at the singularity, and the three conics.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 133.
Over a split prime (p = 1 mod 4, the prize case) the unit circle is the hyperbola XY = 1 with X = z, Y = conj z; a vertex is (x, 1/x).
  V1  the chord through x, x' is the line  X + c Y = s,  c = x x' (its direction), s = x + x';  two chords are PARALLEL iff c = c' and PERPENDICULAR iff c' = -c
      (orthogonality for the form XY, whose unit sphere is the circle); the chords of direction c have their midpoints on the diameter X = c Y, which is the polar of their
      common point at infinity [c : -1 : 0]; the pole of the line at infinity is the centre: the pencil at infinity (mirror) and the pencil at the centre (period) are polar
  V2  one projective conic has p + 1 points; the group is the conic minus its points at infinity: hyperbola 2 (order p - 1), parabola 1 (order p), circle without
      rational points at infinity 0 (order p + 1) -- the three cases p - 1, p, p + 1 are one sphere P^1 with 2, 1, 0 punctures
  V3  at the singularity (modulo pi = 1 - zeta, where -1 = 1) every chord is the same line X + Y = 0: c = 1 and s = 0 for all chords, parallel = perpendicular,
      so the pencil at the centre and the pencil at infinity merge                                  [exact valuations in Z[zeta_32]]
"""
import itertools
def V1():
    p = 97; n = 16; g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); w = pow(g, (p - 1) // n, p)
    P = [(pow(w, i, p), pow(w, -i % n, p)) for i in range(n)]; inv2 = pow(2, p - 2, p); cnt = 0
    for a, b in itertools.combinations(range(n), 2):
        c = P[a][0] * P[b][0] % p; s = (P[a][0] + P[b][0]) % p
        assert all((X + c * Y - s) % p == 0 for X, Y in (P[a], P[b]))                                   # the chord is X + cY = s
        mid = ((P[a][0] + P[b][0]) * inv2 % p, (P[a][1] + P[b][1]) * inv2 % p); assert (mid[0] - c * mid[1]) % p == 0   # midpoint on the polar diameter X = cY
        for a2, b2 in itertools.combinations(range(n), 2):
            c2 = P[a2][0] * P[b2][0] % p
            d1 = ((P[a][0] - P[b][0]) % p, (P[a][1] - P[b][1]) % p); d2 = ((P[a2][0] - P[b2][0]) % p, (P[a2][1] - P[b2][1]) % p)
            par = (d1[0] * d2[1] - d1[1] * d2[0]) % p == 0; perp = (d1[0] * d2[1] + d1[1] * d2[0]) % p == 0   # B(d1, d2) = (X1 Y2 + X2 Y1)/2
            assert par == (c == c2) and perp == ((c + c2) % p == 0); cnt += 1
    print(f"PASS V1  p = 97, 16-gon on XY = 1: chord = (X + cY = s), parallel iff c = c', perpendicular iff c' = -c, midpoints on the polar diameter X = cY  ({cnt} pairs of chords)")
def V2():
    for p in (31, 97, 127, 193):
        hyp = sum(1 for x in range(p) for y in range(p) if x * y % p == 1); par = sum(1 for x in range(p) for y in range(p) if (y - x * x) % p == 0)
        cir = sum(1 for x in range(p) for y in range(p) if (x * x + y * y) % p == 1); inf_c = sum(1 for m in range(p) if (1 + m * m) % p == 0)   # points at infinity of the circle: slopes with 1 + m^2 = 0
        assert hyp == p + 1 - 2 and par == p + 1 - 1 and cir == p + 1 - inf_c and inf_c == (2 if p % 4 == 1 else 0)
    print("PASS V2  p = 31, 97, 127, 193: affine points = (p + 1) - #(points at infinity): hyperbola p-1, parabola p, circle p+1 (p = 3 mod 4) or p-1 (p = 1 mod 4, where it is a hyperbola in disguise)")
def V3():
    import sys; sys.path.insert(0, 'experiments')
    from ns1006g_two_metrics import val
    n = 32; h = 16
    def mono(e):
        v = [0] * h; e %= n
        if e >= h: v[e - h] = -1
        else: v[e] = 1
        return v
    add = lambda a, b: [x + y for x, y in zip(a, b)]; one = mono(0)
    for a, b in itertools.combinations(range(n), 2):
        c = mono(a + b); s = add(mono(a), mono(b))
        assert val(n, add(c, [-x for x in one])) >= 1 or a + b == 0 or (a + b) % n == 0        # c = 1 mod pi
        assert val(n, s) >= 1                                                                 # s = 0 mod pi
        assert val(n, add(c, c)) == h                                                         # c - (-c) = 2c has depth v(2): parallel = perpendicular below depth 1
    print("PASS V3  in Z[zeta_32]: every chord has c = 1 and s = 0 modulo pi (one line X + Y = 0 through the centre), and c and -c differ only at depth v(2)")
if __name__ == "__main__":
    V1(); V2(); V3()
