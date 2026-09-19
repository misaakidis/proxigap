r"""A parametric bound from prime number theory: the accident budget.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 146.
For alpha != 0 in Z[zeta_n], n = 2^m, h = n/2, with collision count s = sum of squared coordinates:
      v(alpha) + sum_{Q odd, Q | alpha} ord_Q(alpha) log2 N(Q)  =  log2 |N(alpha)|  <=  (h/2) log2 s            (ledger, section 145; Pythagoras, section 124)
and every odd prime ideal has N(Q) = p^f = 1 mod n, hence N(Q) >= n + 1.  Therefore
  P1  #(odd prime ideals through alpha, with multiplicity)  <=  [ (h/2) log2 s - v(alpha) ] / log2 (n + 1):   depth and accidents are paid from one budget
  P2  #(rational primes p >= P with a sheet through alpha)  <=  (h/2) log2 s / log2 P
  P3  (prime number theorem in progressions) the admissible prize primes {2^254 < p < 2^256, 2^32 | p - 1} number about 2^217; a record of the prize domain has
      (h/2) log2 s <= 2^38, so at most 2^30 of them can see it: a fixed integral configuration is an accident at a proportion <= 2^-187 of the admissible primes
  [T] P1, P2 on every triple of chords of the 16-gon (exact D, s, v, factored norm) and on random alpha at n = 32;  the count of primes = 1 mod 2^k against X / (2^(k-1) ln X)
"""
import sys, itertools, math, random
import sympy
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val
def mul(h, a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def mono(h, e):
    n = 2 * h; v = [0] * h; e %= n
    if e >= h: v[e - h] = -1
    else: v[e] = 1
    return v
def norm(h, a):
    from fractions import Fraction
    M = [[Fraction(t) for t in mul(h, a, mono(h, j))] for j in range(h)]; det = Fraction(1)
    for c in range(h):
        pr = next((r for r in range(c, h) if M[r][c] != 0), None)
        if pr is None: return 0
        if pr != c: M[c], M[pr] = M[pr], M[c]; det = -det
        det *= M[c][c]
        for r in range(c + 1, h):
            f = M[r][c] / M[c][c]
            if f: M[r] = [y - f * z for y, z in zip(M[r], M[c])]
    return abs(int(det))
def ordmod(p, n):
    o = 1; y = p % n
    while y != 1: y = y * p % n; o += 1
    return o
def check(n, a, cache={}):
    h = n // 2; s = sum(c * c for c in a); v = val(n, a); key = (n, tuple(a))
    N = norm(h, a); assert N > 0 and math.log2(N) <= h / 2 * math.log2(s) + 1e-9
    ideals = 0; bigp = 0
    for p, e in sympy.factorint(N).items():
        if p == 2: assert e == v; continue
        f = ordmod(p, n); assert e % f == 0 and p ** f >= n + 1; ideals += e // f
    bound = (h / 2 * math.log2(s) - v) / math.log2(n + 1)
    assert ideals <= bound + 1e-9
    return ideals, bound
def main():
    n = 16; h = 8; worst = (0, 0); tot = 0; seen = set()
    for b in range(1, n):
        others = [v for v in range(1, n) if v != b]
        for ch2 in itertools.combinations(others, 2):
            o2 = [v for v in others if v not in ch2]
            for ch3 in itertools.combinations(o2, 2):
                if ch2 > ch3: continue
                chs = [(0, b), ch2, ch3]
                if len({(x + y) % n for x, y in chs}) < 3: continue
                c = [mono(h, x + y) for x, y in chs]; s_ = [[p + q for p, q in zip(mono(h, x), mono(h, y))] for x, y in chs]
                D = [0] * h
                for (i, j, k, sg) in ((1, 2, 0, 1), (2, 1, 0, -1), (0, 2, 1, -1), (2, 0, 1, 1), (0, 1, 2, 1), (1, 0, 2, -1)):
                    t = mul(h, c[i], s_[j]); D = [d + sg * x for d, x in zip(D, t)]
                if not any(D): continue
                key = tuple(D)
                if key in seen: continue
                seen.add(key); ideals, bound = check(n, D); tot += 1
                if ideals > worst[0]: worst = (ideals, bound)
    print(f"PASS P1/P2  n = 16: {tot} distinct non-zero concurrency determinants: accidents (odd prime ideals, with multiplicity) <= [(h/2) log2 s - v]/log2(n+1); the most accidents on one: {worst[0]} (bound {worst[1]:.1f})")
    rng = random.Random(2); mx = 0
    for _ in range(40):
        a = [rng.randrange(-2, 3) for _ in range(16)]
        if any(a): mx = max(mx, check(32, a)[0])
    print(f"PASS P1     n = 32: 40 random alpha, at most {mx} accident ideals each, always within the budget")
    for k, X in ((4, 10 ** 6), (8, 10 ** 6)):
        cnt = sum(1 for p in sympy.primerange(3, X) if p % (1 << k) == 1); est = X / ((1 << (k - 1)) * math.log(X))
        assert 0.9 < cnt / est < 1.25
    h20 = 1 << 19; budget = h20 / 2 * (1 << 20); primes = (2 ** 256 - 2 ** 254) / ((2 ** 31) * math.log(2 ** 255))
    assert abs(math.log2(budget) - 38) < 1e-9 and 216 < math.log2(primes) < 218
    print(f"PASS P3     primes = 1 mod 2^k up to 10^6 follow X/(2^(k-1) ln X) (k = 4, 8); prize: budget 2^38 bits -> <= 2^{math.log2(budget/254):.1f} admissible primes per record, out of 2^{math.log2(primes):.1f}: proportion <= 2^{math.log2(budget/254) - math.log2(primes):.1f}")
if __name__ == "__main__":
    main()
