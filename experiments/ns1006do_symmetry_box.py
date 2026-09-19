r"""Every symmetry makes a box.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 152.
A symmetry group H of the polygon has a fundamental domain (the box) and boundary conditions given by its fixed points: a rotation group mu_M acts freely -> a ring of n/M
sites, periodic; the mirror x -> 1/x fixes +-1 -> an interval of n/2 + 1 sites with two WALLS (the Chebyshev nodes x + 1/x); invariant objects live in the box.
  X1  the energy levels: the Laplacian of the n-cycle has eigenvalues |1 - zeta^k|^2 (squared chords), eigenvectors the tones; the mirror box (path with n/2 + 1 sites,
      reflecting walls) has the same levels, each once, with cosine modes; prod_{k != 0} |1 - zeta^k| = n and sum_{k=1}^{n-1} 2^(v_2(k)) = m 2^(m-1): the depths of all the
      levels add up to m octaves (the ruler of section 143 is the 2-adic spectrum of the box)
  X2  walls are half sites: a mirror-symmetric set has |T| = 2 (interior sites) + (walls); this is the (t + 2 - f)/2 of section 151
  X3  the mirror splits the syndrome space into even (cosine) and odd (sine) parts; on a line u even, w odd the mirror sends gamma to -gamma, so the bad gammas are a
      standing pattern, symmetric about 0: checked on the mirror lines of (8,4,2) and (16,8,4)
  X4  quantisation: a mu_M-invariant word has syndromes only at multiples of M -- level spacing M -- so a window of a < M consecutive rows between two levels sees nothing
"""
import sys, math, cmath, random, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
def X1():
    for m in (4, 5, 6):
        n = 1 << m
        C = np.zeros((n, n)); 
        for i in range(n): C[i, i] = 2; C[i, (i + 1) % n] -= 1; C[i, (i - 1) % n] -= 1
        ev = np.sort(np.linalg.eigvalsh(C)); chords = np.sort([abs(1 - cmath.exp(2j * math.pi * k / n)) ** 2 for k in range(n)]); assert np.allclose(ev, chords)
        L = n // 2 + 1; Pm = np.zeros((L, L))                                  # quotient by the mirror: weighted path, walls have weight 1, interior sites weight 2
        for i in range(L):
            for j in (i - 1, i + 1):
                jj = abs(j) if j < L else 2 * (L - 1) - j                        # reflect at the walls
                Pm[i, jj] -= 1
            Pm[i, i] += 2
        evp = np.sort(np.linalg.eigvals(Pm).real); assert np.allclose(evp, np.sort([abs(1 - cmath.exp(2j * math.pi * k / n)) ** 2 for k in range(L)]))
        assert abs(math.prod(abs(1 - cmath.exp(2j * math.pi * k / n)) for k in range(1, n)) - n) < 1e-6
        assert sum((k & -k) for k in range(1, n)) == m * (n // 2)
    print("PASS X1  cycle Laplacian: levels = squared chords |1 - zeta^k|^2; the mirror box (path with reflecting walls) has the same levels once each; prod chords = n, sum of ruler depths = m h  (n = 16, 32, 64)")
def X2():
    rng = random.Random(1); n = 32
    for _ in range(1000):
        S = {k for k in range(n) if rng.random() < .4}; T = S | {(-k) % n for k in S}
        walls = sum(1 for k in (0, n // 2) if k in T); interior = sum(1 for k in range(1, n // 2) if k in T)
        assert len(T) == 2 * interior + walls
    print("PASS X2  mirror-symmetric sets: |T| = 2 (interior sites of the box) + (walls): a wall is half a site")
def X3():
    for (n, k, a, u, w, p) in ((8, 4, 2, [1, 0, 0, 1], [0, 1, -1, 0], 41), (8, 4, 2, [1, 0, 0, 1], [0, 1, -1, 0], 73), (16, 8, 4, [1, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 1, -1, 0, 0, 0], 97), (16, 8, 3, [1, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 1, -1, 0, 0, 0], 1179649)):
        D = Dom(n, p, k, a); N = n - k
        assert u == u[::-1] and [(-x) for x in w] == w[::-1]                      # u even, w odd under the reversal
        bp, ca = bad_points(D, [x % p for x in u], [x % p for x in w]); G = {g for g in bp if g != 'inf'}
        assert G == {(-g) % p for g in G}
        print(f"PASS X3  (n,k,a) = ({n},{k},{a}), p = {p}: mirror line (even, odd): {len(bp)} bad points, the finite ones closed under gamma -> -gamma")
def X4():
    p = 97; n = 32; g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); wv = pow(g, (p - 1) // n, p); rng = random.Random(2)
    for M in (2, 4, 8):
        c = [rng.randrange(p) for _ in range(n // M)]                           # a mu_M-invariant word: constant on cosets
        word = [c[x % (n // M)] for x in range(n)]
        syn = [sum(word[x] * pow(wv, x * i, p) for x in range(n)) % p for i in range(n)]
        assert all(syn[i] == 0 for i in range(n) if i % M)
    print("PASS X4  a mu_M-invariant word has syndromes only at multiples of M (M = 2, 4, 8): level spacing M; a window of fewer than M rows between two levels is blind to it")
if __name__ == "__main__":
    X1(); X2(); X3(); X4()
