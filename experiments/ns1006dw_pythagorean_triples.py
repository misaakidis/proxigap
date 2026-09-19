r"""Pythagorean triples and the polygon.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 160.
  PT1  THALES / PYTHAGORAS.  For every vertex: (1 - zeta)(1 - 1/zeta) + (1 + zeta)(1 + 1/zeta) = 4: the two chords to the ends of the diameter [-1, 1] are the legs of a right
       triangle of hypotenuse 2.  The legs themselves live one octave up: with xi^2 = zeta (a vertex of the 2n-gon), A = xi + 1/xi, B = -I(xi - 1/xi), A^2 + B^2 = 4, and
       EUCLID'S FORMULA IS THE FOLD:  (zeta + 1/zeta)/2 = (A^2 - B^2)/4,  (zeta - 1/zeta)/(2I) = 2AB/4      -- the double-angle formula, (m, n) -> (m^2 - n^2, 2mn; m^2 + n^2)
  PT2  HILBERT 90 / CAYLEY.  zeta = z / zbar with z = 1 + zeta (the chord from the vertex -1); t = -I (zeta - 1)/(zeta + 1) = tan(theta/2) is the slope n/m of Euclid's
       parameters; the fold is t -> 2t/(1 - t^2) and the rotation group is the tangent addition law
  PT3  THE SINGULARITY IN EUCLID'S FORMULA.  For coprime (m, n): both odd <=> the triple is twice a primitive one <=> (1 + i) | m + ni.  A turn by 45 degrees,
       (m, n) -> (m - n, m + n), multiplies by 1 + i and doubles the hypotenuse; in Z[zeta_n], v_pi(1 + i) = h/2: the diagonal of section 106
  PT4  EVERY VERTEX MOD p IS A PYTHAGOREAN TRIPLE, AND NONE IS IN CHARACTERISTIC 0.  Gauss reduction of the lattice {(m, n): m = t_k n mod p}: zeta^k = (m + nI)/(m - nI) mod p
       with hypotenuse c_k = m^2 + n^2 <= 2p/sqrt(3); c_k >= p^(2/h_k)/4 (norm of z - zeta^k zbar; h_k = phi(order)); c_k = c_(-k) = c_(k + n/2), c_(k + n/4)/c_k in [1/2, 2].
       Thermal check at the prize prime (n = 2^12): #{k : c_k < eps r} against the Gaussian heuristic 0.955 eps per lattice
  PT5  [measured] the Pythagorean vectors are the 2-parameter, large-coefficient end of ONE lattice, the ideal P above p; accidents are its many-term, unit-coefficient end.
       Smallest sup-norm B of a vector of P with s terms (h = 16, p = 1179649), against the count heuristic  B ~ (1/2) (2 s p / binom(h-1, s-1))^(1/s)
       (vectors up to rotation and sign: an s-term vector has s normalisations with a term at position 0)
  PT6  [measured] the count is thermal: 5-term vectors with coefficients <= 3, thirteen primes = 1 mod 32 near 2^20: every count is a multiple of 5 (the s rotations),
       80/5 = 16 classes found against 62.3/5 = 12.5 expected (Poisson)
"""
import math, random, itertools
import numpy as np
P0 = 1179649
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
def root(n, p):
    g = next(x for x in range(2, 200) if pow(x, (p - 1) // 2, p) != 1); z = pow(g, (p - 1) // n, p); assert pow(z, n // 2, p) == p - 1; return z
def gauss(p, t):
    """shortest vector of the lattice {(m, n) : m = t n mod p}"""
    u, v = (p, 0), (t % p, 1)
    while True:
        if u[0] * u[0] + u[1] * u[1] < v[0] * v[0] + v[1] * v[1]: u, v = v, u
        d = v[0] * v[0] + v[1] * v[1]; k = (2 * (u[0] * v[0] + u[1] * v[1]) + d) // (2 * d)
        if k == 0: return v
        u = (u[0] - k * v[0], u[1] - k * v[1])
        if u[0] * u[0] + u[1] * u[1] >= d: return v
def PT12():
    p = P0; n = 64; xi = root(2 * n, p); z = xi * xi % p; I = pow(xi, n // 2, p); assert I * I % p == p - 1; inv = lambda x: pow(x, -1, p); cnt = 0
    for k in range(n):
        ze = pow(z, k, p); x = pow(xi, k, p)
        assert ((1 - ze) * (1 - inv(ze)) + (1 + ze) * (1 + inv(ze))) % p == 4
        A = (x + inv(x)) % p; B = (-I * (x - inv(x))) % p; assert (A * A + B * B) % p == 4
        assert (ze + inv(ze)) * inv(2) % p == (A * A - B * B) * inv(4) % p and (ze - inv(ze)) * inv(2 * I) % p == 2 * A * B * inv(4) % p; cnt += 1
        if k != n // 2: assert (1 + ze) * inv(1 + inv(ze)) % p == ze
    T = {k: (-I * (pow(z, k, p) - 1) * inv(pow(z, k, p) + 1)) % p for k in range(n) if k != n // 2}
    for k in T:
        if 2 * k % n in T and (1 - T[k] * T[k]) % p: assert T[2 * k % n] == 2 * T[k] * inv(1 - T[k] * T[k]) % p
    rng = random.Random(1)
    for _ in range(300):
        j, k = rng.randrange(n), rng.randrange(n)
        if j in T and k in T and (j + k) % n in T and (1 - T[j] * T[k]) % p: assert T[(j + k) % n] == (T[j] + T[k]) * inv(1 - T[j] * T[k]) % p
    print(f"PASS PT1  Thales: |1-zeta|^2 + |1+zeta|^2 = 4 at every vertex; the legs live on the 2n-gon and Euclid's formula (m,n) -> (m^2-n^2, 2mn) is the fold ({cnt} vertices, n = 64)")
    print("PASS PT2  Hilbert 90: zeta = (1+zeta)/(1+1/zeta); Cayley slope t = tan(theta/2); fold = 2t/(1-t^2); rotations = tangent addition")
def PT3():
    cnt = 0
    for m in range(1, 60):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            g = math.gcd(math.gcd(m * m - n * n, 2 * m * n), m * m + n * n); assert g == (2 if (m * n) % 2 else 1); cnt += 1
            assert (m - n) ** 2 + (m + n) ** 2 == 2 * (m * m + n * n)
    for mm in range(3, 12):
        n = 1 << mm; h = n // 2; d = 3 * n // 4; assert (1 << ((d & -d).bit_length() - 1)) == h // 2      # 1 + i = 1 - zeta^(3n/4): v_pi = 2^(v_2(3n/4)) = h/2
    print(f"PASS PT3  (m, n) both odd <=> the triple is twice a primitive one <=> (1+i) | m+ni ({cnt} pairs); a turn by 45 degrees doubles the hypotenuse; v_pi(1+i) = h/2")
def triples(n, p):
    z = root(n, p); I = pow(z, n // 4, p); out = {}
    for k in range(n):
        ze = pow(z, k, p)
        if k == n // 2: out[k] = (0, 1); continue
        t = (-I * (ze - 1) * pow(ze + 1, -1, p)) % p                                  # n/m = t  <=>  n = t m: lattice {(n_, m_)}: n_ = t m_
        nn, mm = gauss(p, t); out[k] = (mm, nn)
        assert (mm + nn * I) % p != 0 and (mm - nn * I) % p != 0 and (mm + nn * I) * pow(mm - nn * I, -1, p) % p == ze
    return out
def PT4():
    p = P0
    for n in (8, 16, 64):
        tr = triples(n, p); c = {k: m * m + nn * nn for k, (m, nn) in tr.items()}
        for k in range(1, n):
            if k == n // 2: continue
            order = n // math.gcd(k, n); hk = max(order // 2, 1)
            if order <= 4: assert c[k] == 2; continue                                 # i = (1+i)/(1-i): the four torsion points of the rational circle are exact
            assert c[k] <= 2 * p / math.sqrt(3) + 1 and c[k] ** (hk / 2) * 2 ** hk >= p and c[k] == c[(-k) % n]
            if (k + n // 2) % n != n // 2 and k + n // 2 != n: assert c[k] == c[(k + n // 2) % n]
            k4 = (k + n // 4) % n
            if k4 != n // 2 and k4 != 0: assert c[k] <= 2 * c[k4] and c[k4] <= 2 * c[k]
        if n == 16:
            ex = {k: (abs(m * m - nn * nn), abs(2 * m * nn), m * m + nn * nn) for k, (m, nn) in tr.items() if k in (1, 2, 3)}
            print(f"         p = {p}, n = 16: the vertices zeta^1, zeta^2, zeta^3 are the triples {ex}")
    n = 1 << 12; tr = triples(n, R); cs = sorted(m * m + nn * nn for k, (m, nn) in tr.items() if k % 2 == 1 and k < n // 2)
    K = len(cs); fr = [c / R for c in cs]
    line = ", ".join(f"eps = {e}: {sum(1 for x in fr if x < e)} (heuristic {0.955 * e * K:.0f})" for e in (0.01, 0.05, 0.2, 0.5))
    assert all(abs(sum(1 for x in fr if x < e) - 0.955 * e * K) < 5 * math.sqrt(0.955 * e * K) + 3 for e in (0.05, 0.2, 0.5))
    print(f"PASS PT4  every vertex mod p is (m+nI)/(m-nI) with p^(2/h_k)/4 <= c_k <= 2p/sqrt(3); symmetries of c_k; prize prime, n = 4096, {K} primitive vertices (k odd, k < n/2):")
    print(f"         min c_k / r = {fr[0]:.2e} (thermal: ~{1 / (0.955 * K):.1e});  counts below eps r -- {line}")
def PT5():
    p = P0; n = 32; h = 16; z = root(n, p); zp = [pow(z, a, p) for a in range(h)]; zi = [pow(x, -1, p) for x in zp]; rows = []
    for s, Bmax in ((2, 0), (3, 40), (4, 9), (5, 4), (6, 2), (7, 2), (8, 1)):
        best = None
        if s == 2:
            for a in range(1, h):
                if a == h // 2: continue                                              # zeta^(h/2) = i: c0 + c1 i = 0 mod p is p = m^2 + n^2 itself
                m, nn = gauss(p, (-zp[a]) % p); assert (m + nn * zp[a]) % p == 0
                b = max(abs(m), abs(nn)); best = (b, (m, nn, a)) if best is None or b < best[0] else best
            wit = best[1]; best = best[0]
        else:
            co = np.array([c for c in range(-Bmax, Bmax + 1) if c], dtype=np.int64); flat = [g.ravel() for g in np.meshgrid(*([co] * (s - 2)), indexing="ij")]
            sup = np.zeros(flat[0].shape, dtype=np.int64)
            for g in flat: sup = np.maximum(sup, np.abs(g))
            for S in itertools.combinations(range(1, h), s - 1):
                part = np.zeros(flat[0].shape, dtype=np.int64)
                for g, a in zip(flat, S[:-1]): part = (part + g * zp[a]) % p
                for c0 in range(1, Bmax + 1):
                    last = (-(part + c0) * zi[S[-1]]) % p; last = np.where(last > p // 2, last - p, last)
                    tot = np.maximum(np.maximum(sup, np.abs(last)), c0)[last != 0]; m = int(tot.min())
                    if m <= Bmax and (best is None or m < best): best = m
        rows.append((s, best, round(0.5 * (2 * s * p / math.comb(h - 1, s - 1)) ** (1 / s), 1)))
    print(f"PASS PT5  [measured] smallest sup-norm of an s-term vector of the ideal above p (h = 16, p = {p})  (s, found, count heuristic):", rows)
    print(f"         the 2-term champion: {wit[0]} + {wit[1]} zeta^{wit[2]} = 0 mod p")
    assert [r[1] for r in rows] == [53, 15, 4, 4, 2, 2, None] and (53 ** 16 + 5 ** 16) % p == 0
def PT6():
    import sympy
    h = 16; co = [c for c in range(-3, 4) if c]; G = np.array(list(itertools.product(co, repeat=4)), dtype=np.int64)
    primes = [q for q in range(1100000, 1400000) if q % 32 == 1 and sympy.isprime(q)][:12] + [P0]; found = []; exp = 0.0
    for p in primes:
        z = root(32, p); zp = [pow(z, a, p) for a in range(h)]; hits = tot = 0
        for S in itertools.combinations(range(1, h), 4):
            val = (G @ np.array([zp[a] for a in S], dtype=np.int64)) % p
            for c0 in (1, 2, 3): tot += len(val); hits += int(np.count_nonzero((val + c0) % p == 0))
        assert hits % 5 == 0; found.append(hits // 5); exp += tot / p / 5
    assert sum(found) == 16 and abs(exp - 12.5) < 0.1
    print(f"PASS PT6  [measured] 5-term vectors with coefficients <= 3 in the ideal above p, 13 primes = 1 mod 32 near 2^20: classes found {found}, total {sum(found)} against {exp:.1f} expected (Poisson)")
if __name__ == "__main__":
    PT12(); PT3(); PT4(); PT5(); PT6()
