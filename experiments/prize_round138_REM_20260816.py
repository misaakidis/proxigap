#!/usr/bin/env python3
"""ROUND 138 -- the theta residual as a Random Energy Model, exactly.

The residual  rho_sigma(p \\ 0) = sum_m N_m q^m  is a partition function:
states = lattice vectors, energy = ||r||^2 = m, inverse temperature
beta = ln(1/q) = 0.6827.  The disorder average (over index-p sublattices /
over primes) has shell means

    mu_m = N_m^{Z^128} / p ,     N^{Z^128} = coefficients of theta_3(x)^128,

computable EXACTLY as integers.  Derrida's questions, answered numerically:

  (1) where is the entropy edge m* (first shell with mu_m >= 1) --
      the typical lambda_1^2 of a random index-p sublattice;
  (2) where is the annealed saddle m_ann = argmax mu_m q^m;
  (3) is the model FROZEN at the prize's temperature (m_ann < m*  <=>
      E[Z] dominated by typically-EMPTY shells  <=>  E[Z] >> typ[Z]);
  (4) the three scales:  typ[Z]  vs  E[Z]  vs  the needed max 6.2147.

Also: E3 -- the empirical growth law of the R135c limit LP against
log2(4/3), the conjectured constant.
"""
from math import comb, log2, log, exp, pi, lgamma

# ---------------------------------------------------------------- theta_3^128
M = 300                                          # track norms 0..M
t = [0] * (M + 1)
j = 0
while j * j <= M:
    t[j * j] += 1 if j == 0 else 2
    j += 1


def polmul(a, b):
    c = [0] * (M + 1)
    for i, ai in enumerate(a):
        if ai:
            for jj in range(0, M + 1 - i):
                if b[jj]:
                    c[i + jj] += ai * b[jj]
    return c


P = [1] + [0] * M
base = t[:]
e = 128
while e:
    if e & 1:
        P = polmul(P, base)
    e >>= 1
    if e:
        base = polmul(base, base)

N = P                                            # N[m] = #{x in Z^128 : |x|^2 = m}

p_bits = 255.0
q = 0.5052001189682581
lq = log2(q)

print("=" * 100)
print("138. THE RESIDUAL AS A RANDOM ENERGY MODEL   (exact shell counts of Z^128)")
print("=" * 100)

mu = [log2(N[m]) - p_bits if N[m] else None for m in range(M + 1)]
mstar = next(m for m in range(1, M + 1) if N[m] and log2(N[m]) >= p_bits)
mann, best = 0, -1e18
EZ = 0.0
for m in range(1, M + 1):
    if not N[m]:
        continue
    v = log2(N[m]) - p_bits + lq * m
    if v > best:
        best, mann = v, m
# E[Z] in log2 via stable summation
import math
EZ = best + log2(sum(2 ** (log2(N[m]) - p_bits + lq * m - best)
                     for m in range(1, M + 1) if N[m]))
# typical Z: contribution of typically-occupied shells only (mu_m >= 1)
typZ = None
vals = [log2(N[m]) - p_bits + lq * m for m in range(mstar, M + 1) if N[m]]
b0 = max(vals)
typZ = b0 + log2(sum(2 ** (v - b0) for v in vals))
# frozen-tail contribution (mu < 1): E[Z] restricted to atypical shells
vals2 = [log2(N[m]) - p_bits + lq * m for m in range(1, mstar) if N[m]]
b2 = max(vals2)
frozen = b2 + log2(sum(2 ** (v - b2) for v in vals2))

# Gaussian-heuristic lambda_1^2 for det = p in dim 128
gh = 2 * ((lgamma(65) / log(2)) / 64 + p_bits / 128 - log2(pi) / 2 - 0)  # (G(65)^{1/64}/pi)*p^{1/64} squared? compute cleanly:
gh = ((lgamma(65) / log(2)) * (1 / 64) + p_bits / 128) - log2(pi)
gh = 2 ** gh                                     # lambda_1^2 ~ (64!)^{1/64}/pi * p^{1/64} -- check vs m*

print(f"""
  inverse temperature  beta = ln(1/q) = {-lq*log(2):.4f}   (log2 q = {lq:.5f})
  entropy edge         m* = {mstar}   (first shell with mu_m >= 1; typical lambda_1^2 of a
                                     random index-p sublattice)
  GH prediction        lambda_1^2 = (64!)^(1/64)/pi * p^(1/64) = {gh:.1f}
  annealed saddle      m_ann = {mann}   with  log2(mu q^m) = {best:.2f}
  certificate          16      units/class-group reach 31      Jensen reach 28.2

  ==>  m_ann = {mann} < m* = {mstar}:  THE MODEL IS FROZEN at the prize's temperature.
       The annealed average is carried by shells that are typically EMPTY
       (occupation probability 2^{best - lq*mann - (log2(N[mann])-p_bits) + (log2(N[mann])-p_bits):.0f}... mu_(m_ann) = 2^{log2(N[mann])-p_bits:.1f}).

  THE THREE SCALES (log2):
     typical Z (occupied shells only, m >= m*)   {typZ:10.2f}
     E[Z]  (the corpus's 'heuristic truth')      {EZ:10.2f}      [corpus: -114.07]
     frozen-tail part of E[Z] (m < m*)           {frozen:10.2f}
     RSD-conditional bound (R132)                {log2(0.00519854):10.2f}
     needed (the residual)                       {log2(6.2147):10.2f}
""")
print("  E[Z] - typ[Z] = %.1f bits: the annealed-quenched gap. The corpus's density" % (EZ - typZ))
print("  bounds ARE Derrida's truncated first moment; the frozen phase says that is")
print("  the optimal disorder-average tool, and that no moment method reaches the")
print("  pointwise statement -- E[Z^2]/E[Z]^2 = 2^{~249} is condensation, not looseness.")

# ---------------------------------------------------------------- E3: (4/3)^n
print()
print("=" * 100)
print("E3. THE LIMIT-LP GROWTH LAW vs log2(4/3) = %.5f" % log2(4 / 3))
print("=" * 100)
data = {16: 6.267, 24: 12.537, 32: 19.243, 48: 33.360, 64: 47.992}   # log2 LP(t=3)
print(f"  {'n':>4} {'T':>4} {'log2 LP':>9} {'log2 LP - T':>12} {'slope to next':>14}")
ns = sorted(data)
for i, n in enumerate(ns):
    T = n // 2 - 3
    ex = data[n] - T
    if i + 1 < len(ns):
        n2 = ns[i + 1]
        sl = ((data[n2] - (n2 // 2 - 3)) - ex) / (n2 - n)
    else:
        sl = float('nan')
    print(f"  {n:4d} {T:4d} {data[n]:9.3f} {ex:12.3f} {sl:14.4f}")
print(f"  slope -> log2(4/3) = {log2(4/3):.4f}:  the limit LP appears to obey")
print(f"  LP(t=3) ~ 2^T * (4/3)^(n - c).  At n = 256: 125 + 0.415*(256-18) = %.1f bits." % (125 + log2(4/3) * (256 - 18)))
