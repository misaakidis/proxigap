# R630 -- THE PER-PRIME SIDE (TIV), made quantitative.
#
# TIV (R413/R528): a nonzero ternary c in {-1,0,1}^L with sum_i c_i zeta_N^i in a prime above p,
# where L = phi(N) = N/2 and p = 1 (mod N) (smoothness).  Since the residue degree is 1 this is
#     exists c != 0 ternary with  sum_i c_i g^i = 0 (mod p),   g of order N in F_p^*.
# Equivalently p | N(v), v = sum c_i zeta^i, because p | N(v) forces some prime above p to divide (v).
#
# (A) MOMENT IDENTITY      sum_{j odd} |v(zeta_N^j)|^2 = L * weight(c).
# (B) NORM BOUND           |N(v)| <= w^{L/2} <= L^{L/2}   (AM-GM on the L conjugates), and it is TIGHT.
# (C) CERTIFICATE          log2 p > (L/2) log2 L  ==>  TIV-FREE, unconditionally.
# (D) PIGEONHOLE CEILING   2^L > p                ==>  a TIV EXISTS, unconditionally.
# (E) deployed primes against (C)/(D); and the bad-prime density at L = 128.
import itertools, math, cmath, random
from fractions import Fraction

def norm_exact(c, L):
    """N(v) = det of multiplication by v on Z[x]/(x^L+1) (negacyclic circulant)."""
    M = [[0]*L for _ in range(L)]
    for k in range(L):
        for i in range(L):
            j = i + k
            M[j % L][k] += c[i] * (1 if j < L else -1)
    A = [[Fraction(t) for t in row] for row in M]; det = Fraction(1)
    for i in range(L):
        piv = next((r for r in range(i, L) if A[r][i] != 0), None)
        if piv is None: return 0
        if piv != i: A[i], A[piv] = A[piv], A[i]; det = -det
        det *= A[i][i]; inv = A[i][i]
        for r in range(i+1, L):
            f = A[r][i] / inv
            if f:
                for col in range(i, L): A[r][col] -= f * A[i][col]
    return int(det)

def lognorm(c, L):
    """log |N(v)| numerically (for the large-L tightness scan)."""
    N = 2*L; s = 0.0
    for j in range(1, N, 2):
        z = cmath.exp(2j*cmath.pi*j/N); v = 0
        for i in range(L-1, -1, -1): v = v*z + c[i]
        a = abs(v)
        if a == 0: return -1e9
        s += math.log(a)
    return s

def isprime(n):
    if n < 2: return False
    for q in range(2, int(n**0.5)+1):
        if n % q == 0: return False
    return True

print("== (A) moment identity  sum_{j odd} |v(zeta_N^j)|^2 = L * weight ==")
for N in (8, 16, 32, 64):
    L = N//2; random.seed(1); bad = 0
    for _ in range(200):
        c = [random.choice([-1,0,1]) for _ in range(L)]
        w = sum(1 for t in c if t)
        S = sum(abs(sum(c[i]*cmath.exp(2j*cmath.pi*i*j/N) for i in range(L)))**2
                for j in range(N) if j % 2)
        if abs(S - L*w) > 1e-6*max(1, L*w): bad += 1
    print(f"  N={N:3d} L={L:3d}: violations {bad}/200")

print("== (B) |N(v)| <= w^(L/2): exhaustive at L = 4, 8; tightness of the worst case ==")
for L in (4, 8):
    best = 0; arg = None; viol = 0
    for c in itertools.product([-1,0,1], repeat=L):
        if not any(c): continue
        w = sum(1 for t in c if t); n = abs(norm_exact(list(c), L))
        if n > w**(L/2) + 1e-9: viol += 1
        if n > best: best, arg = n, c
    print(f"  L={L:2d}: violations {viol};  max|N(v)| = {best} = {best**(2/L):.4f}^(L/2)"
          f"  [worst-case bound L^(L/2) = {int(L**(L/2))}],  weight of maximiser {sum(1 for t in arg if t)}")
for L in (16,):                                   # weights L-1, L only (the observed maximisers)
    best = -1e18; arg = None
    for zpos in list(range(L)) + [None]:
        idx = [i for i in range(L) if i != zpos]
        for signs in itertools.product([-1,1], repeat=len(idx)):
            c = [0]*L
            for i, s in zip(idx, signs): c[i] = s
            v = lognorm(c, L)
            if v > best: best, arg = v, tuple(c)
    print(f"  L={L:2d}: max|N(v)| over weights {L-1},{L} = {math.exp(best):.6g} = {math.exp(2*best/L):.4f}^(L/2)"
          f"  [bound {L}^(L/2) = {int(L**(L/2))}]  -- the exponent is exact, so (C) cannot be improved")

print("== (C)/(D) exhaustive census at N = 16 (L = 8), all 3^8-1 = 6560 ternary vectors ==")
L = 8; N = 16; thr = int(L**(L/2))
norms = {c: abs(norm_exact(list(c), L)) for c in itertools.product([-1,0,1], repeat=L) if any(c)}
tiv = lambda p: sum(1 for n in norms.values() if n % p == 0)
for p in (17, 97, 193, 257, 353, 449, 577):
    print(f"  p={p:5d} (= 1 mod 16, {'>' if p>thr else '<='} L^(L/2)={thr}):  TIV count = {tiv(p)}")
above = [q for q in range(thr+1, thr+2000) if isprime(q) and q % 16 == 1][:5]
print(f"  max|N(v)| over all ternary v = {max(norms.values())};  primes = 1 mod 16 above L^(L/2): {above}")
print(f"  their TIV counts: {[tiv(q) for q in above]}   <- (C) confirmed exhaustively")

print("== (E) deployed primes against the two unconditional thresholds ==")
primes = [('BabyBear  2^31-2^27+1', 2**31-2**27+1), ('KoalaBear 2^31-2^24+1', 2**31-2**24+1),
          ('Mersenne31 2^31-1', 2**31-1), ('Goldilocks 2^64-2^32+1', 2**64-2**32+1),
          ('Stark252', 2**251+17*2**192+1),
          ('BN254 (Fr)', 21888242871839275222246405745257275088548364400416034343698204186575808495617),
          ('BLS12-381 (Fr)', 52435875175126190479447740508185965837690552500527637822603658699938581184513)]
Ls = (16, 32, 64, 128)
print(f"  {'prime':24s}{'log2 p':>8s}" + "".join(f"{'L='+str(L):>14s}" for L in Ls))
for name, p in primes:
    lp = math.log2(p); row = f"  {name:24s}{lp:8.1f}"
    for L in Ls:
        thrL = L/2*math.log2(L)
        row += f"{('TIV FORCED' if lp < L else ('proved free' if lp > thrL else 'open')):>14s}"
    print(row)
print("  thresholds:")
for L in Ls:
    print(f"    L={L:4d} (domain N={2*L:4d}): certificate needs log2 p > {L/2*math.log2(L):6.1f};"
          f"  pigeonhole forces a TIV below {L} bits;  counting heuristic 3^L/p crosses at {L*math.log2(3):6.1f}")

print("== (E') bad-prime density at L = 128, 256-bit primes ==")
L = 128; K = 256                                        # N = 2L = 256, p in (2^255, 2^256]
maxnorm_bits = (L/2)*math.log2(L-1)                     # log2 (L-1)^{L/2}
big = math.floor(maxnorm_bits/(K-1))                    # prime factors above 2^{255} per N(v)
nbad = L*math.log2(3)                                   # log2 #{ternary v}, an over-count of bad primes
npri = math.log2((2**K/(K*math.log(2)) - 2**(K-1)/((K-1)*math.log(2)))/ (L))   # primes = 1 mod 2L in the window
print(f"  |N(v)| <= (L-1)^(L/2) = 2^{maxnorm_bits:.1f}  =>  at most {big} prime factor(s) above 2^{K-1} per v")
print(f"  #bad primes <= #ternary v = 2^{nbad:.1f};  #primes in (2^{K-1},2^{K}] with p = 1 mod {2*L}"
      f" ~ 2^{npri:.1f}")
print(f"  ==> density of TIV-bad primes <= 2^{nbad-npri:.1f}")
