r"""Do the divisions reset or move at every octave?   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 143.
  O1  the ruler: the depth of the chord 1 - zeta^d is g(d) = 2^(v_2(d)).  On the octave [2^k, 2^(k+1)) the sequence g is the whole earlier sequence over again, g(2^k + j) = g(j),
      preceded by one new deepest value g(2^k) = 2^k:  every octave RESETS to the pattern of all the octaves before it and MOVES the maximum up by one
  O2  the depth filtration is periodic with period v(2) = h:  v(2 alpha) = v(alpha) + h, i.e. L_(k+h) = 2 L_k: one octave of depth is one division by 2
  O3  going up the tower (Z[zeta_n] inside Z[zeta_2n]) every depth doubles, so w = v / v(2) does not move at all; going down (the fold) w doubles below 1/2 and
      saturates at 1 (section 106)
  O4  first digits move by doubling the index: C(2n, 2j) = C(n, j) and C(2n, 2j+1) = 0 mod 2 (the Sierpinski triangle is its own octave)
  O5  odd primes neither reset nor move, they drop out: p is split for the 2^m-gon iff m <= v_2(p - 1).  The false orthocentres of the 16-gon at p = 97, 193 (= 1 mod 32)
      persist in the 32-gon, which contains two copies of the 16-gon; at p = 17, 113 (= 17 mod 32) the 32-gon has no drawing over F_p at all
"""
import sys, itertools, random, math, collections
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val
def O1234():
    g = lambda d: d & -d
    for k in range(1, 12):
        assert g(1 << k) == 1 << k and all(g((1 << k) + j) == g(j) for j in range(1, 1 << k))
    rng = random.Random(1)
    for n in (16, 32, 64):
        h = n // 2
        for _ in range(200):
            a = [rng.randrange(-4, 5) for _ in range(h)]
            if any(a):
                assert val(n, [2 * x for x in a]) == val(n, a) + h
                up = [0] * (2 * h)
                for i, x in enumerate(a): up[2 * i] = x                      # the same number inside Z[zeta_2n]
                assert val(2 * n, up) == 2 * val(n, a)
    assert all(math.comb(2 * m, 2 * j) % 2 == math.comb(m, j) % 2 and (j == m or math.comb(2 * m, 2 * j + 1) % 2 == 0) for m in range(1, 200) for j in range(m + 1))
    print("PASS O1-O4  the ruler g(2^k + j) = g(j), g(2^k) = 2^k (k <= 11); v(2 alpha) = v(alpha) + h and depth doubles under Z[zeta_n] in Z[zeta_2n] (n = 16, 32, 64); C(2n,2j) = C(n,j), C(2n,2j+1) = 0 mod 2")
def false_triples(n, p):
    gen = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and all(pow(x, (p - 1) // q, p) != 1 for q in (3, 5, 7, 11, 13) if (p - 1) % q == 0)); w = pow(gen, (p - 1) // n, p)
    P = [pow(w, i, p) for i in range(n)]; verts = {(P[i], pow(P[i], p - 2, p)) for i in range(n)}; cnt = collections.Counter()
    for a, b in itertools.combinations(range(n), 2):
        c = P[a] * P[b] % p; s = (P[a] + P[b]) % p
        for Y in range(p): cnt[((s - c * Y) % p, Y)] += 1
    cnt.pop((0, 0), None)
    for v in verts: cnt.pop(v, None)
    return sum(math.comb(m, 3) for m in cnt.values())
def O5():
    v2 = lambda x: (x & -x).bit_length() - 1
    assert [v2(p - 1) for p in (17, 97, 113, 193)] == [4, 5, 4, 6]
    true32 = 32 * 28 * 24 // 6 + 32 * 28 * 28 // 8
    out = {}
    for p in (97, 193):
        f16 = false_triples(16, p) - 544; f32 = false_triples(32, p) - true32
        assert f16 > 0 and f32 >= 2 * f16; out[p] = (f16, f32)
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert v2(r - 1) == 32
    print(f"PASS O5  false concurrent triples (16-gon, 32-gon): {out}; 17 and 113 are split only up to the 16-gon; the prize prime is split for 32 octaves, the domain uses 20")
if __name__ == "__main__":
    O1234(); O5()
