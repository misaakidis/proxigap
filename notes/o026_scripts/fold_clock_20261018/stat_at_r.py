"""Statistical look at the real prime: the distribution of the horizon-type minor s_(2,2,1)(T) = e3 e2 - e4 e1 modulo the prime above r,
over random 126-subsets T of mu_256 in F_r.  The zero count (2^-3 expected among 2^252) is invisible to sampling; the distributional
content of (G0) at coarse scales is not: uniformity in bins, low-frequency Fourier coefficients, 16th-power residue classes, small-value tail."""
import random, math, cmath, sys
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
random.seed(5)
while True:
    x0 = random.randrange(2, r); w = pow(x0, (r-1)//256, r)
    if pow(w, 128, r) != 1: break
H = [pow(w, j, r) for j in range(256)]
S = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
B = 1024; bins = [0]*B; T_FREQ = 64; F = [0j]*T_FREQ; cls = [0]*16; small = [0]*8; g16 = pow(w, 16, r)   # g16 has order 16
vals = []
for n in range(S):
    T = random.sample(range(256), 126)
    e = [1, 0, 0, 0, 0]
    for t in T:
        y = H[t]
        for j in range(4, 0, -1): e[j] = (e[j] + e[j-1]*y) % r
    d = (e[3]*e[2] - e[4]*e[1]) % r
    bins[d * B // r] += 1
    for k in range(8):
        if d < r >> (k+1): small[k] += 1
    x = d / r
    for t in range(1, T_FREQ): F[t] += cmath.exp(2j*math.pi*t*x)
    if d:
        c = pow(d, (r-1)//16, r); k = 0; z = 1
        while z != c: z = z*g16 % r; k += 1
        cls[k] += 1
mean = S / B; chi = sum((b-mean)**2/mean for b in bins)
print("samples", S)
print("uniformity in %d bins: chi2/dof = %.3f (1 expected), max |dev|/sqrt(mean) = %.2f" % (B, chi/(B-1), max(abs(b-mean) for b in bins)/math.sqrt(mean)))
fm = [abs(F[t])/math.sqrt(S) for t in range(1, T_FREQ)]
print("low-frequency Fourier |sum e(tD/r)|/sqrt(n), t = 1..%d: mean %.3f (random: ~0.89), max %.2f" % (T_FREQ-1, sum(fm)/len(fm), max(fm)))
m16 = S/16; print("16th-power classes: chi2/dof = %.3f, max |dev|/sqrt(mean) = %.2f" % (sum((c-m16)**2/m16 for c in cls)/15, max(abs(c-m16) for c in cls)/math.sqrt(m16)))
print("small-value tail P(D < r/2^k), k=1..8:", ["%.4f" % (s/S) for s in small], "(expected 2^-k)")
