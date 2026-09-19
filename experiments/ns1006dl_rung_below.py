r"""The incidences come from the rungs below, multiplied by symmetry.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 149.
A line l inside W_R, |R| = t + j, is a CORRELATED AGREEMENT at the rung a - j.  Write its points as sum_{x in R} (a_x + gamma b_x) tone(x), rho(x) = -a_x / b_x.
  I1  seen from the rung a, its bad points are exactly the values of rho taken at least j times (the level sets of size >= j), at most (t + j)/j of them; j = 1 (the rung
      immediately below) gives the t + 1 facets of the simplex; for j = 2 a generic line gives none, a line whose ratios are paired gives (t + 2)/2
  I2  symmetry supplies the pairing for free: if R and the coefficients are invariant under a symmetry of the drawing (here the mirror x -> 1/x, which survives at every
      prime, section 148) then rho is constant on orbits, so a correlated agreement TWO rungs below shows up as (t + 2)/2 incidences at the rung a without any design
  [(n, k) = (16, 8), a = 4, t = 4, p = 1179649]
"""
import sys, random, itertools, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
n, k, p, a = 16, 8, 1179649, 4; N = n - k
def line(D, R, A, B):
    u = [sum(A[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]; w = [sum(B[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]
    return u, w
def main():
    D = Dom(n, p, k, a); t = D.t; rng = random.Random(3); inv = lambda z: pow(z, p - 2, p)
    res = collections.Counter()
    for _ in range(20):                                                       # j = 1: the rung immediately below
        R = rng.sample(range(n), t + 1); A = {x: rng.randrange(1, p) for x in R}; B = {x: rng.randrange(1, p) for x in R}
        bp, ca = bad_points(D, *line(D, R, A, B)); rho = {(-A[x] * inv(B[x])) % p for x in R}
        assert ca == 0 and set(bp) == rho and len(bp) == t + 1
    for _ in range(20):                                                       # j = 2, generic: nothing
        R = rng.sample(range(n), t + 2); A = {x: rng.randrange(1, p) for x in R}; B = {x: rng.randrange(1, p) for x in R}
        bp, ca = bad_points(D, *line(D, R, A, B)); assert len(bp) == 0 and ca == 0
    for _ in range(20):                                                       # j = 2, ratios paired by design
        R = rng.sample(range(n), t + 2); A = {}; B = {}
        for x, y in zip(R[0::2], R[1::2]):
            g = rng.randrange(1, p); B[x] = rng.randrange(1, p); B[y] = rng.randrange(1, p); A[x] = (-g * B[x]) % p; A[y] = (-g * B[y]) % p
        bp, ca = bad_points(D, *line(D, R, A, B)); assert len(bp) == (t + 2) // 2 and ca == 0
    print(f"PASS I1  t = {t}: a correlated agreement one rung below gives exactly t+1 = {t+1} incidences (the values of rho); two rungs below: none generically, (t+2)/2 = {(t+2)//2} when the ratios are paired")
    cnt = 0
    for _ in range(30):                                                       # j = 2, mirror-symmetric line: the pairing comes for free
        ks = rng.sample(range(1, n // 2), (t + 2) // 2); R = [x for kk in ks for x in (kk, n - kk)]; A = {}; B = {}
        for kk in ks:
            A[kk] = A[n - kk] = rng.randrange(1, p); B[kk] = B[n - kk] = rng.randrange(1, p)
        bp, ca = bad_points(D, *line(D, R, A, B))
        assert ca == 0 and len(bp) == (t + 2) // 2
        for g, L in bp.items():
            kk = next(q for q in ks if (-A[q] * inv(B[q])) % p == g)
            assert any(set(T) == set(R) - {kk, n - kk} for T in L)
        cnt += 1
    print(f"PASS I2  {cnt} mirror-symmetric lines inside W_R, |R| = t+2 (three mirror pairs, coefficients equal on each pair): exactly (t+2)/2 = {(t+2)//2} incidences at the rung a, each certificate = R minus one mirror pair -- no design needed")
if __name__ == "__main__":
    main()
