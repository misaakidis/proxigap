"""O026 §120(b) — the terminal family at N = 64 and the two mechanisms of a silent middle record.

(a) [P] THE MIRROR THEOREM.  If Y ⊆ Z/N (|Y| = 2m even) is symmetric under the reflection x -> 2c - x and contains both fixed
    points c and c + N/2, then e_m(Y) = 0.  Proof: with X = zeta^{-c} Z, E_Y = (1 + Z)(1 - Z) prod_i (1 + 2cos(theta_i) Z + Z^2) times
    self-reciprocal quartics for the non-fixed antipodal pairs; the product is ANTI-self-reciprocal, so its middle coefficient is
    its own negative.  Checked on random symmetric sets at N = 64, 128.
(b) [T] Two mechanisms, counted exactly at N = 32 (total 11,188, §119(d)) and N = 64 (|Y| = 16, e_8 = 0):
    class A (top-record cancellation): P = a coset of the subgroup of order N/8 (e_i(P) = 0 for 0 < i < N/8), D = any (N/8)-set of the
      other points with sum D ≡ sum P + N/2 — one LINEAR condition; count by DP: 5,176 at N = 32, 177,561,912 = 2^27.4 at N = 64.
    class M (anti-palindromes with exactly one antipodal pair): (N/2) * C(N/4 - 1, N/8 - 1) * 2^{N/8 - 1}: 4,480 at N = 32 (exact match
      with the census of §119), 26,357,760 = 2^24.7 at N = 64.
    So the terminal family at N = 64 has at least ~2.0e8 = 2^27.6 members, against 3^{N/4} = 2^25.4: the bound (L2) of §119 as stated
    (N^{O(1)} 3^{N/4}) is FALSE — the terminal family is binomial, C(7N/8, N/8)/N ~ 2^{0.52 N}, not 3^{N/4} = 2^{0.40 N}.
    Both stay below the two-term family's 3^{N/2}/N = 2^{0.79 N}, which is what the answer point needs.
"""
import numpy as np, itertools, math, random
random.seed(9)
def rec(Y, N):
    w = np.exp(2j*np.pi/N); E = [1+0j] + [0j]*len(Y)
    for x in Y:
        for i in range(len(Y), 0, -1): E[i] = E[i] + E[i-1]*w**x
    return E
# (a)
for N in (64, 128):
    for _ in range(200):
        c = random.randrange(N); half = N//2
        m = random.randrange(2, N//8)
        ds = random.sample([d for d in range(1, half) if d != half//2], m-1)
        Y = set([c, (c+half) % N]);
        for d in ds: Y |= {(c+d) % N, (c-d) % N}
        Y = sorted(Y); assert len(Y) % 2 == 0
        E = rec(Y, N); assert abs(E[len(Y)//2]) < 1e-9*math.comb(len(Y), len(Y)//2), (N, Y, E[len(Y)//2])
print("(a) mirror theorem: reflection-symmetric with both fixed points => middle record silent [P, checked at N=64,128]")
# (b)
def classA(N):
    S = N//8; total = 0
    for c0 in range(8):
        P = [(c0+8*q) % N for q in range(S)]; need = (sum(P) + N//2) % N
        rest = [x for x in range(N) if x not in P]
        dp = np.zeros((S+1, N), dtype=np.int64); dp[0, 0] = 1
        for x in rest:
            new = dp.copy()
            for k in range(S): new[k+1] = new[k+1] + np.roll(dp[k], x)
            dp = new
        total += int(dp[S, need])
    return total
def classM(N): return (N//2) * math.comb(N//4 - 1, N//8 - 1) * 2**(N//8 - 1)
A32, A64 = classA(32), classA(64); M32, M64 = classM(32), classM(64)
assert A32 == 5176 and A64 == 177561912 and M32 == 4480 and M64 == 26357760
# class A sets really have e_{N/8}... check a sample at N=32: coset of order 4 + 4-set with the sum condition
N = 32; P = [1, 9, 17, 25]; need = (sum(P) + 16) % 32; hits = 0; tries = 0
for D in itertools.combinations([x for x in range(32) if x not in P], 4):
    if sum(D) % 32 == need:
        tries += 1; assert abs(rec(sorted(P+list(D)), 32)[4]) < 1e-8
assert tries == 5176//8
print(f"(b) class A: {A32} (N=32), {A64} = 2^{math.log2(A64):.1f} (N=64); class M: {M32} (N=32, = the one-pair symmetric census of §119), {M64} = 2^{math.log2(M64):.1f} (N=64); 3^(N/4) at N=64 = 2^{16*math.log2(3):.1f} [T]")
print("OK")
