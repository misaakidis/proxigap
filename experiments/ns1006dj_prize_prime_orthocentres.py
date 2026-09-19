r"""The accidents of the prize prime, studied directly in the orthocentric picture.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 147.
F_r = the BLS12-381 scalar field; the 2^m-gon is drawn on the hyperbola XY = 1 (section 133), a chord is X + cY = s.
  J1  EXHAUSTIVE search for false orthocentres over F_r.  Every concurrent triple can be rotated so that one chord passes through the vertex 1; for each chord (1, b) all
      intersections with the other chords are hashed.  Result for n = 64, 128, 256 (and 512 with --big): every point where three chords meet is an altitude point or a
      mirror point of the complex drawing, their number through the vertex 1 is exactly (n-4)(n-8) + 3(n-4)^2/4, and no fourth chord passes: Theorem O holds verbatim
      over the prize field, by direct computation, beyond the range n <= 128 where the norm bound of section 142 proves it
  J2  when an accident becomes POSSIBLE: a prime of the sheet divides alpha only if r <= |N(alpha)| <= s^(h/2), i.e. h >= 2 log2 r / log2 s.  For the concurrency
      determinant (s <= S_max, measured) that is n >= 512; for a centre of gravity of 3 points n >= 1024; at the prize domain no constraint is left
  J3  the nearest accidents: a short vector of the prize sheet {alpha in Z[zeta_n] : alpha(omega) = 0 mod r} for n = 16, 32 (exact LLL, 3 min): squared length against r^(2/h)
"""
import sys, itertools, math, collections, time
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
def root(n):
    g = 2
    while True:
        w = pow(g, (R - 1) // n, R)
        if pow(w, n // 2, R) == R - 1: return w
        g += 1
def classify(n, chs):
    h = n // 2
    for i in range(3):
        a, b = chs[i]
        if (b - a) % n == h:
            o = [chs[k] for k in range(3) if k != i]
            if {(2 * a - o[0][0]) % n, (2 * a - o[0][1]) % n} == set(o[1]): return "mirror"
    for ends in itertools.product((0, 1), repeat=3):
        x = [chs[i][ends[i]] for i in range(3)]; xp = [chs[i][1 - ends[i]] for i in range(3)]
        if all((h + x[(i + 1) % 3] + x[(i + 2) % 3] - x[i] - xp[i]) % n == 0 for i in range(3)): return "altitude"
    return "FALSE"
def J1(n):
    w = root(n); P = [pow(w, i, R) for i in range(n)]
    invd = {}
    for d in range(1, n): invd[d] = pow((1 - P[d]) % R, -1, R)                      # 1/(1 - omega^d)
    true_pts = false_pts = fourth = 0; t0 = time.time()
    for b in range(1, n):
        c1 = b % n; s1 = (1 + P[b]) % R; groups = collections.defaultdict(list)
        for x in range(1, n):
            if x == b: continue
            for y in range(x + 1, n):
                if y == b: continue
                c2 = (x + y) % n
                if c2 == c1: continue
                # Y = (s1 - s2) / (c1 - c2) with c_i = omega^(c_i):  c1 - c2 = omega^c1 (1 - omega^(c2 - c1))
                num = (s1 - P[x] - P[y]) % R
                Y = num * invd[(c2 - c1) % n] % R * P[(-c1) % n] % R
                groups[Y].append((x, y))
        for Y, lst in groups.items():
            if len(lst) < 2: continue
            if Y == 0 and (b == n // 2): continue                                     # the centre, on a diameter
            if len(lst) > 2: fourth += 1
            for pair in itertools.combinations(lst, 2):
                kind = classify(n, [(0, b), pair[0], pair[1]])
                if kind == "FALSE": false_pts += 1
                else: true_pts += 1
    want = (n - 4) * (n - 8) + 3 * (n - 4) ** 2 // 4
    assert false_pts == 0 and fourth == 0 and true_pts == want, (n, true_pts, want, false_pts, fourth)
    print(f"PASS J1  n = {n}: every triple point on a chord through the vertex 1 is a true orthocentre or mirror point ({true_pts} = (n-4)(n-8) + 3(n-4)^2/4), no false one, no fourth chord   [{time.time()-t0:.0f} s]")
def J2():
    lr = math.log2(R); rows = []
    for name, s in (("chord x + y (never: a unit times a power of pi)", 2), ("centre of gravity of 3 points", 3), ("concurrency determinant, 12 distinct terms", 12), ("record with s = 100", 100)):
        hmin = math.ceil(2 * lr / math.log2(s)); m = math.ceil(math.log2(hmin)) + 1
        rows.append(f"{name}: h >= {hmin}, i.e. n >= 2^{m}")
    assert math.ceil(2 * lr / math.log2(12)) == 143 and 12 ** 64 < R
    print("PASS J2  an accident at the prize prime needs r <= s^(h/2):  " + ";  ".join(rows))
def lll(B, delta=0.75):
    """textbook LLL with exact rational Gram-Schmidt (small dimensions only)"""
    from fractions import Fraction
    B = [list(map(int, r)) for r in B]; k_ = len(B)
    def gs():
        Bs = []; mu = [[Fraction(0)] * k_ for _ in range(k_)]
        for i in range(k_):
            v = [Fraction(x) for x in B[i]]
            for j2 in range(i):
                d = sum(x * x for x in Bs[j2]); mu[i][j2] = sum(Fraction(a) * b for a, b in zip(B[i], Bs[j2])) / d
                v = [a - mu[i][j2] * b for a, b in zip(v, Bs[j2])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gs(); k = 1
    while k < k_:
        for j2 in range(k - 1, -1, -1):
            q = round(mu[k][j2])
            if q:
                B[k] = [a - q * b for a, b in zip(B[k], B[j2])]; Bs, mu = gs()
        nk = sum(x * x for x in Bs[k]); nk1 = sum(x * x for x in Bs[k - 1])
        if nk >= (Fraction(delta) - mu[k][k - 1] ** 2) * nk1: k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]; Bs, mu = gs(); k = max(k - 1, 1)
    return B
def J3():
    out = []
    for n in (16, 32):
        h = n // 2; w = root(n)
        rows = [[R] + [0] * (h - 1)] + [[(-pow(w, k, R)) % R] + [1 if j == k else 0 for j in range(1, h)] for k in range(1, h)]
        B = lll(rows)
        v = min(B, key=lambda row: sum(c * c for c in row)); best = sum(c * c for c in v)
        assert sum(c * pow(w, k, R) for k, c in enumerate(v)) % R == 0 and best > 0
        out.append((n, math.log2(best), 2 * math.log2(R) / h))
        assert math.log2(best) >= 2 * math.log2(R) / h - 1e-9
    print("PASS J3  shortest vectors found in the prize sheet (exact LLL): " + "; ".join(f"n = {n}: log2 s = {a:.1f} (floor r^(2/h): {b:.1f})" for n, a, b in out))
if __name__ == "__main__":
    J2(); J3()
    for n in (64, 128, 256) + ((512,) if "--big" in sys.argv else ()): J1(n)
