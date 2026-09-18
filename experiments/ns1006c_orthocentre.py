"""The orthocentre theorem: the triple points of the regular 2^m-gon, exactly.

Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md.  Stdlib + numpy; every concurrency is re-checked exactly in Z[zeta_n]
(a signed sum of n-th roots of unity, n = 2^m, vanishes iff its coefficient vector on 1, zeta, ..., zeta^{n/2-1} is zero).
  O1  no point of the plane other than the centre and the vertices lies on more than 3 chords            (n = 8 .. 64)
  O2  six-sine lemma: at every triple point the six numbers k = (s_j - s_l) +- d_i cancel in pairs under sin k = sin(n-k) = -sin(-k)
  O3  a triple point with no diameter is the orthocentre x1+x2+x3 of a unique inscribed triangle, whose altitudes are the three chords:
      x_j x_l = -x_i x_i'  (chord from x_i perpendicular to the opposite side)
  O4  a triple point on a diameter: the other two chords are mirror images across that diameter
  O5  the census  #triple points = n(n-4)(n-8)/6 + n(n-4)^2/8   (16, 544, 6720, 64640)
  O6  the hidden symmetry: x -> x^g (g odd) permutes the concurrent triples (a Galois action, not an isometry)
  O7  why 2^m: at n = 12 points with 4 chords exist (the step "rho^3 = 1 => rho = 1" of the proof fails when 3 | n)
Run: python3 experiments/ns1006c_orthocentre.py        (~10 s)
"""
import sys, itertools, collections
import numpy as np

def zvec(n, terms):
    h = n // 2; v = [0] * h
    for sg, e in terms:
        e %= n
        if e >= h: v[e - h] -= sg
        else: v[e] += sg
    return v

def concurrent_exact(n, ch):
    """det of rows (1, a+b, ab) over Z[zeta_n]; exponents."""
    (a, b), (c, d), (e, f) = ch
    T = [(1, c+e+f), (1, d+e+f), (-1, c+d+e), (-1, c+d+f), (-1, a+e+f), (-1, b+e+f),
         (1, a+c+d), (1, b+c+d), (1, a+b+e), (1, a+b+f), (-1, a+b+c), (-1, a+b+d)]
    return not any(zvec(n, T))

def multiple_points(n):
    """points off the centre, the circle and infinity lying on >= 3 chords -> list of chord-index sets."""
    z = np.exp(2j * np.pi * np.arange(n) / n)
    chords = [(a, b) for a in range(n) for b in range(a + 1, n)]
    L = np.array([(z[a].imag - z[b].imag, z[b].real - z[a].real,
                   -((z[a].imag - z[b].imag) * z[a].real + (z[b].real - z[a].real) * z[a].imag)) for a, b in chords])
    pts = collections.defaultdict(set)
    for i in range(len(chords) - 1):
        cr = np.cross(L[i], L[i + 1:])
        w = cr[:, 2]; ok = np.abs(w) > 1e-9
        X = np.where(ok, cr[:, 0] / np.where(ok, w, 1), 0); Y = np.where(ok, cr[:, 1] / np.where(ok, w, 1), 0)
        r2 = X * X + Y * Y
        ok &= (r2 > 1e-12) & (np.abs(r2 - 1) > 1e-9)
        for j in np.nonzero(ok)[0]:
            key = (round(float(X[j]), 7), round(float(Y[j]), 7))
            pts[key].add(i); pts[key].add(i + 1 + int(j))
    return chords, z, {k: sorted(s) for k, s in pts.items() if len(s) >= 3}

def six_sines_cancel(n, ch):
    """k = (s_j - s_l) +- d_i  in units of pi/n, mod 2n; sin k = sin(n-k), sin(-k) = sin(n+k) = -sin k."""
    s = [a + b for a, b in ch]; d = [a - b for a, b in ch]
    coef = collections.Counter()
    for i in range(3):
        t = s[(i + 1) % 3] - s[(i + 2) % 3]
        for k in (t + d[i], t - d[i]):
            k %= 2 * n; sg = 1
            if k >= n: k -= n; sg = -1
            if k > n // 2: k = n - k
            if k: coef[k] += sg
    return not any(coef.values())

def altitude_labelling(n, ch):
    """labellings (x1,x2,x3), x_i an endpoint of chord i, with x_j + x_l = n/2 + x_i + x_i' (exponents)."""
    out = []
    for lab in itertools.product(*ch):
        if all((lab[(i+1) % 3] + lab[(i+2) % 3] - n // 2 - sum(ch[i])) % n == 0 for i in range(3)): out.append(lab)
    return out

def run(n):
    chords, z, mp = multiple_points(n)
    h = n // 2
    assert max(len(s) for s in mp.values()) == 3, "O1"
    nod = dia = 0
    for key, s in mp.items():
        ch = [chords[i] for i in s]
        assert concurrent_exact(n, ch)
        assert six_sines_cancel(n, ch), "O2"
        diam = [c for c in ch if (c[1] - c[0]) % n == h]
        if not diam:
            labs = altitude_labelling(n, ch)
            assert len(labs) == 1, "O3 unique triangle"
            H = sum(z[x] for x in labs[0])
            assert abs(H.real - key[0]) < 1e-6 and abs(H.imag - key[1]) < 1e-6, "O3 orthocentre"
            nod += 1
        else:
            assert len(diam) == 1
            c = 2 * diam[0][0]                       # reflection x -> c - x fixes the diameter's endpoints
            (a, b), (a2, b2) = [q for q in ch if q != diam[0]]
            assert {(c - a) % n, (c - b) % n} == {a2, b2}, "O4"
            dia += 1
    assert nod == n * (n - 4) * (n - 8) // 6 and dia == n * (n - 4) ** 2 // 8, "O5"
    print(f"PASS O1-O5  n={n:3d}: max 3 chords through a point; {nod} orthocentres + {dia} mirror points = {nod + dia} triple points")
    return chords, mp

def galois(n, chords, mp):
    trip = {frozenset(chords[i] for i in s) for s in mp.values()}
    for g in range(3, n, 2):
        for T in trip:
            img = frozenset(tuple(sorted(((g * a) % n, (g * b) % n))) for a, b in T)
            assert img in trip, "O6"
    print(f"PASS O6     n={n:3d}: x -> x^g permutes the {len(trip)} concurrent triples for every odd g")

def twelve():
    chords, z, mp = multiple_points(12)
    big = [s for s in mp.values() if len(s) >= 4]
    assert big, "O7"
    print(f"PASS O7     n= 12: {len(big)} points with >= 4 chords (max {max(map(len, big))}) - the step x^3 = 1 => x = 1 fails when 3 | n")

if __name__ == "__main__":
    for n in (8, 16, 32, 64):
        chords, mp = run(n)
        if n <= 32: galois(n, chords, mp)
    twelve()
