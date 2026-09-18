"""Two metrics, one theorem: the ultrametric localises, the archimedean metric rigidifies.   Exact arithmetic in Z[zeta_n], n = 2^m.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 3-15/16.
  U1  radius formula: for ANY two non-parallel chords meeting at P,  v(P) = v(P-bar) = v(sigma_1 - sigma_2) - v(c_1 - c_2)
      (sigma = x + x' the doubled midpoint, c = x x' the direction; v(1 - zeta) = 1)
  U2  near the singularity chords are near-diameters:  v(x + x') >= v(P) for every chord through P
  U3  near the horizon chords are near-parallel:       v(c_1 - c_2) >= 1 - v(P)
  U4  the squeeze: every triple point with v(P) != 0 contains a diameter (a consequence of Theorem O; checked exactly here)
"""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006c_orthocentre import multiple_points
INF = 10**9
def el(n, terms):
    h = n // 2; v = [0] * h
    for sg, e in terms:
        e %= n
        if e >= h: v[e - h] -= sg
        else: v[e] += sg
    return v
def val(n, a):
    """pi-adic valuation in Z[X]/(X^h + 1), pi = 1 - X:  a/pi = q + (a(1)/2) * (1 + X + ... + X^{h-1}),  a = a(1) + (1-X) q."""
    h = n // 2; a = list(a)
    if not any(a): return INF
    r = 0
    while sum(a) % 2 == 0:
        m = sum(a) // 2
        # q with a(X) - a(1) = (1 - X) q(X):  q_k = -(a_{k+1} + ... + a_{h-1})
        q = [0] * h; s = 0
        for k in range(h - 1, 0, -1):
            s += a[k]; q[k - 1] = -s
        a = [q[k] + m for k in range(h)]; r += 1
    return r
def run(n):
    chords = [(a, b) for a in range(n) for b in range(a + 1, n)]
    h = n // 2; cnt = 0; hist = collections.Counter()
    for (a, b), (c, d) in itertools.combinations(chords, 2):
        if (a + b - c - d) % n == 0 or len({a, b, c, d}) < 4: continue          # parallel / shared endpoint
        num  = el(n, [(1, a + b + c), (1, a + b + d), (-1, c + d + a), (-1, c + d + b)])      # c1 s2 - c2 s1   -> P
        numb = el(n, [(1, a), (1, b), (-1, c), (-1, d)])                                      # s1 - s2         -> P-bar
        den  = el(n, [(1, a + b), (-1, c + d)])
        vP, vPb = val(n, num) - val(n, den), val(n, numb) - val(n, den)
        if val(n, num) >= INF: continue                                                       # P = centre
        assert vP == vPb, "U1"
        for (x, y) in ((a, b), (c, d)): assert val(n, el(n, [(1, x), (1, y)])) >= vP, "U2"
        assert val(n, den) >= 1 - vP, "U3"
        hist[vP] += 1; cnt += 1
    print(f"PASS U1-U3  n={n}: {cnt} intersection points of chord pairs; radius histogram {dict(sorted(hist.items()))}")
    ch, z, mp = multiple_points(n); bad = 0
    for key, s in mp.items():
        (a, b), (c, d) = ch[s[0]], ch[s[1]]
        vP = val(n, el(n, [(1, a), (1, b), (-1, c), (-1, d)])) - val(n, el(n, [(1, a + b), (-1, c + d)]))
        if vP != 0: assert any((q[1] - q[0]) % n == h for q in (ch[i] for i in s)), "U4"
    print(f"PASS U4     n={n}: every triple point off the unit shell contains a diameter")
if __name__ == "__main__":
    for n in (8, 16, 32): run(n)
