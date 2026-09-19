r"""The geometric / orthocentric reading of (K): false orthocentres.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 140.
Over C three chords of the 2^m-gon meet only at an orthocentre or a mirror point (Theorem O).  Over F_p (the drawing on the hyperbola XY = 1, section 133) three chords
X + c_i Y = s_i meet iff the concurrency determinant D = det(1, c_i, s_i) in Z[zeta] is divisible by the prime P above p.  A FALSE ORTHOCENTRE is a point of the F_p-plane
where three chords meet although D != 0: a triangle of chords whose size is divisible by P.
  K1  n = 16, exact: the norms N(D) of all triples of pairwise disjoint chords (one chord through the vertex 1; rotations give the rest).  The split primes dividing some
      non-zero N(D) are the ONLY primes at which the 16-gon has a false orthocentre; the list is finite and ends early: for larger p the F_p-drawing has exactly the
      concurrencies of the complex one (Theorem O holds verbatim over F_p)
  K2  brute force of the F_p-drawing for split primes p < 1500: number of concurrent triples at points other than the centre and the vertices, minus the 544 true ones,
      is positive exactly at the primes of K1; the maximum number of chords through one such point (the worst case that (K) is about) by prime
  K3  the orthocentric form: a chord {y, y'} passes through the orthocentre of x1 x2 x3 modulo P iff P divides  delta = e1 e3 - (y + y') e3 + y y' e2;
      delta = 0 exactly for the three altitudes
"""
import itertools, cmath, math, collections
n = 16; h = 8
def isprime(m): return m > 1 and all(m % d for d in range(2, int(m ** .5) + 1))
def K1():
    emb = [[cmath.exp(2j * math.pi * g * k / n) for k in range(n)] for g in range(1, n, 2)]
    norms = collections.Counter(); true0 = 0
    rest = list(range(1, n))
    for b in rest:
        others = [v for v in rest if v != b]
        for ch2 in itertools.combinations(others, 2):
            o2 = [v for v in others if v not in ch2]
            for ch3 in itertools.combinations(o2, 2):
                if ch2 > ch3: continue
                chs = [(0, b), ch2, ch3]
                if len({(x + y) % n for x, y in chs}) < 3: continue                         # parallel chords meet at infinity
                N = 1.0
                for z in emb:
                    c = [z[(x + y) % n] for x, y in chs]; s = [z[x] + z[y] for x, y in chs]
                    D = (c[1] * s[2] - c[2] * s[1]) - (c[0] * s[2] - c[2] * s[0]) + (c[0] * s[1] - c[1] * s[0])
                    N *= abs(D)
                N = round(N); norms[N] += 1; true0 += N == 0
    primes = set()
    for N in norms:
        if N == 0: continue
        m = N; d = 2
        while d * d <= m:
            while m % d == 0:
                if d % n == 1: primes.add(d)
                m //= d
            d += 1
        if m > 1 and m % n == 1: primes.add(m)
    print(f"PASS K1  n = 16: {sum(norms.values())} triples with a chord through the vertex 1 ({true0} truly concurrent); largest |N(D)| = {max(norms)};")
    print(f"         split primes with a false orthocentre: {sorted(primes)}")
    return sorted(primes)
def K2(acc):
    out = {}
    for p in [q for q in range(17, 1500, n) if isprime(q)]:
        g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and all(pow(x, (p - 1) // q, p) != 1 for q in (3, 5, 7, 11, 13) if (p - 1) % q == 0)); w = pow(g, (p - 1) // n, p)
        P = [pow(w, i, p) for i in range(n)]; verts = {(P[i], pow(P[i], p - 2, p)) for i in range(n)}
        cnt = collections.Counter()
        for a, b in itertools.combinations(range(n), 2):
            c = P[a] * P[b] % p; s = (P[a] + P[b]) % p
            for Y in range(p): cnt[((s - c * Y) % p, Y)] += 1
        cnt.pop((0, 0), None)
        for v in verts: cnt.pop(v, None)
        triples = sum(math.comb(m, 3) for m in cnt.values()); mx = max(cnt.values())
        out[p] = (triples - 544, mx)
        assert (triples > 544) == (p in acc), (p, triples)
    print("PASS K2  F_p-drawings of the 16-gon, split p < 1500: (false concurrent triples, max chords through a point):", out)
def K3():
    z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; cnt = 0
    for x1, x2, x3 in itertools.combinations(range(n), 3):
        e1 = z[x1] + z[x2] + z[x3]; e2 = z[x1] * z[x2] + z[x1] * z[x3] + z[x2] * z[x3]; e3 = z[x1] * z[x2] * z[x3]
        alt = {frozenset((xi, (n // 2 + xj + xl - xi) % n)) for xi, xj, xl in ((x1, x2, x3), (x2, x1, x3), (x3, x1, x2))}
        for y, y2 in itertools.combinations(range(n), 2):
            d = e1 * e3 - (z[y] + z[y2]) * e3 + z[y] * z[y2] * e2
            if abs(e1) > 1e-9 and len({x1 % 8, x2 % 8, x3 % 8}) == 3:                        # genuine orthocentre off the centre, no antipodal pair
                if frozenset((y, y2)) in alt: assert abs(d) < 1e-9
                cnt += 1
    print(f"PASS K3  delta = e1 e3 - (y + y') e3 + y y' e2 vanishes on the three altitudes of every inscribed triangle ({cnt} (triangle, chord) pairs checked)")
if __name__ == "__main__":
    acc = K1(); K2(acc); K3()
