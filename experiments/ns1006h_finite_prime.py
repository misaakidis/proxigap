"""Chord pencils over a split prime p = 1 mod n: where the rigidity of Theorem O survives and where accidents start.
A chord {x,x'} of mu_n in F_p is the line  sigma = w + w' c  in the plane F_p^2 (sigma = x+x', c = xx'; w, w' independent: no conjugation mod p).
For each p: the largest number of pairwise disjoint chords through a point other than the centre (0,0), and the number of points with >= 4.
Heuristic threshold: points with 4 chords are expected while  C(n,2)^4 / (24 p^2) >~ 1,  i.e. p <~ n^4 / 10.
"""
import sys, itertools, collections
def primes_1_mod(n, lo, count):
    out = []; p = lo - lo % n + 1
    while len(out) < count:
        if p > 2 and all(p % q for q in range(2, int(p**.5) + 1)): out.append(p)
        p += n
    return out
def run(n, p):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p-1)//n*(n//2), p) != 1)
    w = pow(g, (p - 1) // n, p); assert pow(w, n // 2, p) == p - 1
    X = [pow(w, i, p) for i in range(n)]
    ch = [(a, b, (X[a] + X[b]) % p, X[a] * X[b] % p) for a in range(n) for b in range(a + 1, n)]
    pts = collections.defaultdict(set)
    for i, j in itertools.combinations(range(len(ch)), 2):
        a, b, s1, c1 = ch[i]; c, d, s2, c2 = ch[j]
        if c1 == c2 or len({a, b, c, d}) < 4: continue
        wp = (s1 - s2) * pow(c1 - c2, p - 2, p) % p; ww = (s1 - wp * c1) % p
        if ww == 0 and wp == 0: continue
        pts[(ww, wp)].add(i); pts[(ww, wp)].add(j)
    hist = collections.Counter(len(s) for s in pts.values())
    return max(hist), sum(v for k, v in hist.items() if k >= 4), hist[3]
if __name__ == "__main__":
    for n, los in ((16, (17, 300, 1500, 6000, 30000, 10**6)), (32, (97, 3000, 30000, 120000, 10**6))):
        tri = n*(n-4)*(n-8)//6 + n*(n-4)**2//8
        print(f"n={n}: over Q-bar max = 3 with {tri} triple points; n^4/10 = {n**4//10}")
        for lo in los:
            for p in primes_1_mod(n, lo, 2):
                m, big, t3 = run(n, p)
                print(f"   p={p:8d}  max chords through a point = {m:2d}   points with >=4: {big:6d}   triple points: {t3:6d}  (accidental: {t3 - tri if big == 0 else '-'})")
