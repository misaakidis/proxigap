"""Cross-ratio spectrum of mu_N (scroll note, section 33).  Exact.

Xi = distinct values of (a-c)(b-d)/((a-d)(b-c)) over four distinct points of mu_N.
Claims asserted:
  [T] characteristic 0 (a 31-bit prime): |Xi| = 267, 2859, 27243 at N = 16, 32, 64, about N^3/10;
  [T] mod p the spectrum is all of F_p minus {0, 1} at p = 97 (N = 16, 32) and p = 193, 257 (N = 32, 64), and is
      sparse only for p well above N^3/10: 267 of 3999 at N = 16, p = 4001; 2847 of 65535 at N = 32, p = 65537;
      22203 of 65535 at N = 64, p = 65537.
Runtime: about a second.
"""
import itertools
def spec(N, p):
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; S = set()
    for b, c, d in itertools.permutations(range(1, N), 3):            # a = 1 by rotation invariance
        S.add((X[0] - X[c]) * (X[b] - X[d]) * pow((X[0] - X[d]) * (X[b] - X[c]), -1, p) % p)
    return len(S)
out = {}
for N in (16, 32, 64):
    big = next(q for q in range(2**31 - 1, 2**31 - 400000, -2) if q % N == 1 and all(q % r for r in range(3, 47000, 2)))
    s0 = spec(N, big); out[(N, 0)] = s0; row = []
    for p in (97, 193, 257, 4001, 65537, 1048577 - 64 * 0):
        if (p - 1) % N or any(p % r == 0 for r in range(2, int(p ** .5) + 1)): continue
        sp = spec(N, p); out[(N, p)] = sp; row.append(f"p={p}: {sp} ({sp / (p - 2):.2f} of F_p)")
    print(f"N={N}: {s0} distinct cross-ratios in characteristic 0 (N^3/{N**3 / s0:.1f});  " + "; ".join(row), flush=True)
assert (out[(16, 0)], out[(32, 0)], out[(64, 0)]) == (267, 2859, 27243)
assert out[(16, 97)] == 95 and out[(32, 97)] == 95 and out[(32, 193)] == 191 and out[(64, 257)] == 255
assert (out[(16, 4001)], out[(32, 65537)], out[(64, 65537)]) == (267, 2847, 22203)
print("PASS")
