"""o026si -- the sheet cube: at level 64 lifting an exponent by 64 flips the point to its antipode (x -> -x, the other sheet of the real
form), and the certificate on the 128 sheet patterns of the orbit base is an EVEN function of the sheet signs (its Walsh transform over the
cube has nonzero coefficients only in degrees 0, 2, 4, 6: 64 of 128), the minimal Walsh charge (68 pi-units) is carried by eight
pair-characters, every live pattern's depth exceeds it by 96 to 160, and the depths over the cube are dyadically distributed: 164 on 64
patterns, 196 on 32, 212 on 16, 220 on 8, 228 on 8 (excess 0, 4, 6, 7, 8 c-units over the base with weights 1/2, 1/4, 1/8, 1/16, 1/16): the
law of the 2-adic valuation of a uniform random element.  Also: the exact collision budget of three-subset sums of the 16-gon (largest odd
part of a norm of a difference 4097 = 17 x 241 against KKH's s^(s/2) = 2^32), the prize primes' 2-adic angles (all of the form 2^a - 1) and
the number of octaves the element 2 generates in each field, and the valuations of Dwork's exponential at 2 (places note section 13).

Claims.
  (1) [T] Walsh spectrum of Psi over the sheet cube of the orbit base at level 64: 64 nonzero coefficients, all of even degree (1, 21, 35, 7 in
          degrees 0, 2, 4, 6), minimal valuation 68 attained by 8 degree-2 characters; the constant term has valuation 284.
  (2) [T] all 128 patterns are live; v(Psi(s)) = 8 d + 4 on each; the depths are 164 (64 patterns), 196 (32), 212 (16), 220 (8), 228 (8):
          P(excess >= 4 c-units) = 1/2, >= 6: 1/4, >= 7: 1/8, >= 8: 1/16; pairs of minimal charges agree to 32, 48 or 56 pi-units
          (half turn, three quarters, seven eighths), never less than the half turn.
  (3) [T] 3-subset sums of mu_16, first 60000 of the 156520 pairs: 115 exact collisions over Z, 2-adic depth of the norm of the difference
          distributed as 2^(1-m) (30038, 15024, 7534, 3746, ...), largest odd part 4097 = 17 x 241, both primes 1 mod 16: no prime above 241
          sees a collision among these pairs.
  (4) [T] v2(p - 1) and the next eight bits of (p - 1)/2^v2: BLS12-381 r (32, 11111111), Goldilocks (32, 11111111), BabyBear (27, 00001111),
          KoalaBear (24, 01111111), Mersenne31 (1, 11111111); the 2-part of ord_p(2): 2^28 in BLS r (index 16), 2^6 in Goldilocks (order 192),
          2^26 in BabyBear (index 2), 2^20 in KoalaBear (index 16), 2^0 in Mersenne31 (order 31).
  (5) [M] v2 of the coefficients of exp(-2(x - x^2)) up to x^24: 0 1 2 4 2 3 4 6 3 4 5 7 5 6 7 9 5 6 7 9 7 8 9 11 8.
Runtime: about 2 min.
"""
import sys, itertools, math, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc
from o026ns_chebyshev_line import psi_poly
from o026rn_octave_ring import pmul, ptilde
from o026sb_orbit_formula import d_tower, live
t0 = time.time()
n = 64; C = Cyc(n)  # Z[zeta_128], v(2) = 64
base = [1, 5, 9, 17, 33, 37, 49]
def psi_elem(ks):
    coeffs, off = psi_poly(ks)
    acc = [0]*n
    for i, c in enumerate(coeffs):
        if c:
            acc = C.add(acc, C.scal(c, C.mono(i - off)))
    return acc
pats = list(itertools.product((0,1), repeat=7))
vals = {}
for s in pats:
    ks = [k + 64*b for k, b in zip(base, s)]
    vals[s] = psi_elem(ks)
print("Psi computed for 128 sheet patterns", f"t {time.time()-t0:.0f}s")
# Walsh transform: 128 * Psi_T = sum_s (-1)^{<T,s>} Psi(s)
walsh = {}
for T in pats:
    acc = [0]*n
    for s in pats:
        sign = (-1) ** sum(a*b for a, b in zip(T, s))
        acc = C.add(acc, C.scal(sign, vals[s]))
    walsh[T] = acc
vW = {T: (None if C.val(w) is None else C.val(w) - 7*64) for T, w in walsh.items()}  # valuation of Psi_T (dividing by 128)
nonzero = {T: v for T, v in vW.items() if v is not None}
by_deg = {}
for T, v in nonzero.items():
    by_deg.setdefault(sum(T), []).append(v)
bd = {d: (len(v), min(v), max(v)) for d, v in sorted(by_deg.items())}
print("Walsh spectrum over the sheet cube: nonzero coefficients by degree:", bd)
assert set(bd) == {0, 2, 4, 6} and [bd[d][0] for d in (0, 2, 4, 6)] == [1, 21, 35, 7] and bd[0][1] == 284 and bd[2][1] == 68 and len(nonzero) == 64  # (1)
print("  zero coefficients:", 128 - len(nonzero))
minT = min(nonzero.items(), key=lambda x: x[1])
print("  minimal charge:", minT, " charges sorted:", sorted(nonzero.values())[:12])
# depth of each pattern (pi-units: v(Psi)) vs min charge
dev = {}
for s in pats:
    ks = [k + 64*b for k, b in zip(base, s)]
    if not live(ks, 64): continue
    v = C.val(vals[s])
    # 8d+4 check
    Q = pmul([-2,1], ptilde(ks)); d = d_tower(Q, 3)
    assert v == 8*d + 4, (s, v, d)
    exc = v - minT[1]
    dev[exc] = dev.get(exc, 0) + 1
print("live patterns: v(Psi(s)) - min charge histogram (pi-units; half turn = 32):", dict(sorted(dev.items())), f"t {time.time()-t0:.0f}s")
assert dev == {96: 64, 128: 32, 144: 16, 152: 8, 160: 8}  # (2)
# pairwise structure of charges: for the charges of minimal valuation, the ratio's angle part: compare v(Psi_T +- Psi_T')
mins = [T for T, v in nonzero.items() if v == minT[1]]
print("  number of charges at the minimal valuation:", len(mins), "their T's:", mins[:8])
agree = set()
for T1, T2 in itertools.combinations(mins, 2):
    vp = C.val(C.add(walsh[T1], walsh[T2])); vm = C.val(C.sub(walsh[T1], walsh[T2]))
    agree.add(vp - 7*64 - minT[1]); agree.add(vm - 7*64 - minT[1])
assert len(mins) == 8 and agree == {32, 48, 56}, (len(mins), agree)  # (2)
print("  pairwise agreement of minimal charges (pi-units):", sorted(agree))
# (5) collision-prime budget: 3-subset sums of the 16-gon
C16 = Cyc(8)  # Z[zeta_16], v(2) = 8
subs = list(itertools.combinations(range(16), 3))
sums = {}
for T in subs:
    e = [0]*8
    for a in T: e = C16.add(e, C16.mono(a))
    sums[T] = e
def norm16(a):
    # product over Galois conjugates u in (Z/16)^x of sigma_u(a); sigma_u: zeta -> zeta^u
    prod = C16.mono(0)
    for u in range(1, 16, 2):
        conj = [0]*8
        for i, c in enumerate(a):
            if c: conj = C16.add(conj, C16.scal(c, C16.mono(i*u)))
        prod = C16.mul(prod, conj)
    assert all(x == 0 for x in prod[1:]), prod
    return prod[0]
maxodd = 0; maxpair = None; depths = {}; zero = 0
pairs = list(itertools.combinations(subs, 2))
for T1, T2 in pairs[:60000]:
    a = C16.sub(sums[T1], sums[T2])
    N = norm16(a)
    if N == 0:
        zero += 1; continue
    v = (N & -N).bit_length() - 1
    odd = abs(N) >> v
    depths[v] = depths.get(v, 0) + 1
    if odd > maxodd: maxodd, maxpair = odd, (T1, T2)
assert zero == 115 and maxodd == 4097 and depths[1] == 30038 and depths[2] == 15024  # (3)
print(f"(5) 3-subsets of the 16-gon, {min(60000, len(pairs))} pairs: exact collisions over Z {zero}; 2-adic depth histogram of N(diff) {dict(sorted(depths.items()))}; "
      f"largest odd part {maxodd} ({maxodd.bit_length()} bits) at {maxpair}; KKH budget s^(s/2) = 2^{16*math.log2(16)/2:.0f}", f"t {time.time()-t0:.0f}s")
# (7) prize primes' 2-adic angles
primes = {"BLS12-381 r": 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001, "Goldilocks": 2**64 - 2**32 + 1,
          "BabyBear": 2**31 - 2**27 + 1, "KoalaBear": 2**31 - 2**24 + 1, "Mersenne31": 2**31 - 1, "M61": 2**61 - 1}
for name, p in primes.items():
    v = ((p - 1) & -(p - 1)).bit_length() - 1
    angle = ((p - 1) >> v) & 0xFF
    # order of 2 mod p: factor p-1 by trial for the small ones; for BLS r use known factorisation
    def order2(p):
        m = p - 1
        fac = {}
        x = m
        for q in [2, 3, 5, 7, 11, 13, 17, 19, 257, 65537, 10177, 125527, 859267, 906349, 2508409, 2529403, 52437899, 254760293]:
            while x % q == 0:
                fac[q] = fac.get(q, 0) + 1; x //= q
        if x > 1:
            if x < 10**7:
                d = 2
                while d*d <= x:
                    while x % d == 0: fac[d] = fac.get(d,0)+1; x //= d
                    d += 1
                if x > 1: fac[x] = fac.get(x,0)+1
            else:
                return None
        o = m
        for q in fac:
            while o % q == 0 and pow(2, o//q, p) == 1:
                o //= q
        return o
    o = order2(p)
    print(f"(7) {name}: v2(p-1) = {v}, next 8 bits (the angle) = {angle:08b}, ord_p(2) = {o if o is None else (o, 'index', (p-1)//o)}")
    exp7 = {"BLS12-381 r": (32, 255, 16), "Goldilocks": (32, 255, None), "BabyBear": (27, 15, 2), "KoalaBear": (24, 127, 16), "Mersenne31": (1, 255, None)}
    if name in exp7:
        ev, ea, ei = exp7[name]
        assert v == ev and angle == ea and (ei is None or (p - 1) // o == ei), (name, v, angle, o)  # (4)
    if name == "Goldilocks": assert o == 192
    if name == "Mersenne31": assert o == 31
# (2) Dwork at 2: coefficients of exp(-2(x - x^2)) in Q_2: valuations
from fractions import Fraction
M = 24
# exp(y) with y = -2x + 2x^2: compute series via exp(a x) exp(b x^2) product
def expser(coef, power, M):
    s = [Fraction(0)]*(M+1); s[0] = Fraction(1)
    term = Fraction(1)
    for m in range(1, M//power + 1):
        term *= Fraction(coef, m)
        s[m*power] += term
    return s
A = expser(-2, 1, M); B = expser(2, 2, M)
ser = [sum(A[i]*B[m-i] for i in range(m+1)) for m in range(M+1)]
def v2f(fr):
    if fr == 0: return None
    num, den = fr.numerator, fr.denominator
    return ((num & -num).bit_length() - 1) - ((den & -den).bit_length() - 1)
dw = [v2f(c) for c in ser]
print("(2) Dwork at 2: v2 of coefficients of exp(-2(x - x^2)):", dw)
assert dw == [0, 1, 2, 4, 2, 3, 4, 6, 3, 4, 5, 7, 5, 6, 7, 9, 5, 6, 7, 9, 7, 8, 9, 11, 8]  # (5)
print(f"runtime {time.time()-t0:.0f} s. The prize is not proved.")
