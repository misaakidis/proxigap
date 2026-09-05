"""O026 §108 — the prize modulo one hypothesis: CHAIN_PAPER.md Theorem B at an admissible prime, with safety now proved.

CHAIN_PAPER.md item 67 (Theorem B): delta*_mca = 1 - rho - a*/n at the instance (n, rho, Q, E) = (256, 1/2, ~255, 128),
MODULO (i) the census/collision law (item 68) — superseded by the SAFETY lane's statement (SAFETY.md §7, THE_PROTOCOL.md §9),
which O026 §79/§86 prove (Z-safety(3)), and (ii) cleanness at the named prime (item 62):
    TIV(n, P): no nonzero {0,±1} vector of weight <= n/4 in the prime ideal P = (p, zeta - g) of Z[zeta_n], power basis.
Admissible prize prime (corpus, R399-R417, AUDIT synthesis): p in (2^254, 2^256), 256 | p - 1; BLS12-381's scalar field
r (254.86 bits, 2-adicity 32) is one; the deployed FRI fields are not.

Asserted here:
(a) the four instance inequalities of item 58 hold at (256, 1/2, Q, 128) for r and for random admissible primes, except
    cleanness-unconditional (needs Q >= 384): the certificate is exactly what is left;
(b) the floor: weight >= p^{4/n} = 15.8, so weight <= 15 is certified;
(c) a weight-<=64 ternary vector has |v|^2 <= 64 < GH^2 ~ 118: cleanness follows from lambda_1(P)^2 > 64, decidable by
    exact enumeration; the enumeration is exact (self-check at dim 8 against brute force, up to sign), and the certificate
    is demonstrated at a toy admissible-shaped instance (n = 32, 32-bit p: lambda_1^2 > n/4 = 8 certified);
(d) evidence at r: LLL/BKZ-30 shortest basis vectors have |v|^2 in the hundreds, no ternary vector seen (not a certificate).
The full certified enumeration at r (dim 128, radius^2 = 64) is run separately (scratchpad cert.py); its outcome is reported
in the note.
"""
import math, random, itertools
from math import comb, log2
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError, FPLLL
import flint
FPLLL.set_precision(200); random.seed(11)
def order_elem(N, p):
    while True:
        a = random.randrange(2, p); g = pow(a, (p-1)//N, p)
        if pow(g, N//2, p) != 1: return g
def basis(p, h, g):
    B = IntegerMatrix(h, h); B[0, 0] = p
    for i in range(1, h): B[i, 0] = (-pow(g, i, p)) % p; B[i, i] = 1
    return B
def shortest(B):
    return min((sum(B[i, j]**2 for j in range(B.ncols)), max(abs(B[i, j]) for j in range(B.ncols))) for i in range(B.nrows))
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
assert flint.fmpz(r).is_probable_prime() and (r-1) % 256 == 0 and 2**254 < r < 2**256
adm = [r]
while len(adm) < 3:
    p = 256*random.randrange(2**254//256, 2**256//256) + 1
    if flint.fmpz(p).is_probable_prime(): adm.append(p)
# (a),(b)
n, rho, E = 256, 0.5, 128; k = n//2; h = n//2
for p in adm:
    Q = log2(p); A = Q - E
    assert log2(comb(n, k+3)) < Q and log2(comb(h, h//2)) <= A and log2(comb(n, k+1)/n) > A + 1 and not ((n/4)*log2(n/4) <= Q)
    assert 15 < p**(4/n) < 16
print(f"(a),(b) at (256, 1/2, Q, 128) for r and two random admissible primes: collapse, census, attack hold; cleanness needs the certificate; floor w >= p^(4/n) in (15, 16) [P]")
# (c) exactness self-check at dim 8 and the toy certificate
p = 65537; hh = 8; g = order_elem(16, p); B = basis(p, hh, g); LLL.reduction(B); M = GSO.Mat(B, float_type="mpfr"); M.update_gso()
sols = Enumeration(M, nr_solutions=10**6).enumerate(0, hh, 27.5, 0); xs = [pow(g, i, p) for i in range(hh)]
brute = [v for v in itertools.product(range(-5, 6), repeat=hh) if any(v) and sum(a*b for a, b in zip(v, xs)) % p == 0 and sum(x*x for x in v) <= 27]
assert 2*len(sols) == len(brute) and sorted(round(d) for d, _ in sols) == sorted(sum(x*x for x in v) for v in brute)[::2]
print("(c) enumeration exact at dim 8 (one of each ± pair) [T]")
# toy instance: n = 32 (h = 16), p ~ 2^32 with 32 | p-1: certify lambda_1^2 > n/4 = 8 by enumeration
while True:
    p = 32*random.randrange(2**32//32, 2**33//32) + 1
    if flint.fmpz(p).is_probable_prime(): break
g = order_elem(32, p); B = basis(p, 16, g); BKZ.reduction(B, BKZ.Param(block_size=16)); M = GSO.Mat(B, float_type="mpfr"); M.update_gso()
try:
    Enumeration(M).enumerate(0, 16, 8.5, 0); cert = False
except EnumerationError: cert = True
assert cert
print(f"(c) toy instance n=32, p={p}: no lattice vector with |v|^2 <= 8 = n/4 — cleanness CERTIFIED by exact enumeration [T]")
# (d) evidence at r
h = 128; g = order_elem(256, r); B = basis(r, h, g); LLL.reduction(B); s0 = shortest(B)
BKZ.reduction(B, BKZ.Param(block_size=30, max_loops=3, flags=BKZ.MAX_LOOPS|BKZ.AUTO_ABORT)); s1 = shortest(B)
assert s0[0] > 64 and s1[0] > 64
print(f"(d) r, dim 128: LLL shortest |v|^2 = {s0[0]}, BKZ-30 shortest |v|^2 = {s1[0]} (GH^2 ~ {h/(2*math.pi*math.e)*r**(2/h):.0f}); no vector near the ternary ball — evidence only [M]")
print("OK")
