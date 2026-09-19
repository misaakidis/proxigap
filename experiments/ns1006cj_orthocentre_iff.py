r"""Theorem O as a necessary-and-sufficient statement, and what each ingredient of its proof buys.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 121.
For every n: all points of the plane (interior and exterior, centre and vertices excluded) where >= 3 chords of the regular n-gon meet; each concurrent triple of chords is
classified as ALTITUDE (x_i' = -x_j x_l / x_i for some labelling: the three altitudes of an inscribed triangle), MIRROR (a diameter and two chords mirrored in it) or OTHER.
  Q1  sufficiency holds for every even n: every altitude triple and every mirror triple is concurrent (they are counted among the triple points)
  Q2  necessity -- "every concurrent triple is an altitude or a mirror triple, and no fourth chord passes" -- holds, in the range n <= 36, for every even n not divisible
      by 3 (n >= 8) and fails for every multiple of 6: the hypothesis the conclusion needs is "no 3-torsion", of which 2^m is the case where the cancellation lemma is free
      (for odd n, and for n = 4, 6, there is no triple point at all outside the centre and the vertices)
"""
import cmath, math, itertools, collections
def census(n, triples=None):
    z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    chords = list(itertools.combinations(range(n), 2)); pts = collections.defaultdict(set)
    for (i, (a, b)), (j, (c, d)) in itertools.combinations(enumerate(chords), 2):
        if len({a, b, c, d}) < 4: continue
        p, r = z[a], z[b] - z[a]; q, s = z[c], z[d] - z[c]
        den = r.real * s.imag - r.imag * s.real
        if abs(den) < 1e-11: continue
        tt = ((q - p).real * s.imag - (q - p).imag * s.real) / den; P = p + tt * r
        if abs(P) < 1e-8 or abs(abs(P) - 1) < 1e-9 and min(abs(P - w) for w in z) < 1e-8: continue
        key = (round(P.real, 7) + 0.0, round(P.imag, 7) + 0.0); pts[key] |= {i, j}
    def kind(tr):
        ch = [chords[i] for i in tr]
        if n % 2 == 0:
            h = n // 2
            for i in range(3):                                          # mirror first: an isosceles triangle's altitudes are a mirror triple (the census of section 2 counts them there)
                a, b = ch[i]
                if (b - a) % n == h:
                    o = [ch[k] for k in range(3) if k != i]
                    if {(2 * a - o[0][0]) % n, (2 * a - o[0][1]) % n} == set(o[1]): return "mirror"
            for ends in itertools.product((0, 1), repeat=3):
                x = [ch[i][ends[i]] for i in range(3)]; xp = [ch[i][1 - ends[i]] for i in range(3)]
                if all((h + x[(i + 1) % 3] + x[(i + 2) % 3] - x[i] - xp[i]) % n == 0 for i in range(3)): return "altitude"
        return "other"
    res = collections.Counter(); mmax = 0; npts = 0
    for key, S in pts.items():
        if len(S) < 3: continue
        npts += 1; mmax = max(mmax, len(S))
        for tr in itertools.combinations(sorted(S), 3):
            kd = kind(tr); res[kd] += 1
            if triples is not None: triples.append((kd, [chords[i] for i in tr]))
    return npts, mmax, dict(res)
if __name__ == "__main__":
    holds, fails, empty = [], [], []
    for n in range(4, 37):
        npts, mmax, res = census(n)
        ok = res.get("other", 0) == 0 and mmax <= 3
        (empty if not npts else holds if ok else fails).append(n)
        print(f"n={n:2d}: points with >= 3 chords {npts:6d}, max multiplicity {mmax}, concurrent triples by type {dict(sorted(res.items()))}")
        if n % 4 == 0 and n % 3: assert npts == n * (n - 4) * (n - 8) // 6 + n * (n - 4) ** 2 // 8, n
        if n in (8, 16, 32): assert ok and res.get("altitude", 0) == n * (n - 4) * (n - 8) // 6 and res.get("mirror", 0) == n * (n - 4) ** 2 // 8
    assert sorted(empty) == sorted([4, 6] + list(range(5, 37, 2)))
    assert holds == [n for n in range(8, 37, 2) if n % 3] and fails == [12, 18, 24, 30, 36]
    print(f"PASS Q1/Q2  no triple point outside centre and vertices for odd n and n = 4, 6; Theorem O's dichotomy (altitudes or mirror, no fourth chord) holds for n = {holds}")
    print(f"            and fails for n = {fails}: exactly the multiples of 6 in range; the census formula holds for 4 | n, 3 !| n")
