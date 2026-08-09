"""The bit budget for the prize, from the prize statement and Stirling only.

Prize: determine the largest delta* with |Lambda(C^{=m}, delta*)| <= eps*|F|,
in the regime |F| < 2^256, eps* = 2^-128, with n = 2^20 and q = 4096.
"""
from math import log2, lgamma
L2 = 0.6931471805599453
n, q, lgF, eps = 2**20, 4096, 256, -128
def log2C(n, k): return (lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)) / L2

box, synd = log2C(n, n // 2), q * lgF
ann, allow = box - synd, eps + lgF
head = allow - ann
print(f"n = 2^20 = {n}, q = {q}, log2|F| = {lgF}, eps* = 2^{eps}")
print(f"  configurations C(n,n/2)        log2 = {box:>12,.1f}")
print(f"  checksum tuples q*log2|F|      log2 = {synd:>12,.1f}   <- equal: this DEFINES q")
print(f"  annealed average per tuple     log2 = {ann:>12,.1f}")
print(f"  prize permits eps*|F|          log2 = {allow:>12,.1f}")
print(f"  TOTAL BUDGET                        = {head:>12,.1f} bits")
print(f"  per coordinate                      = {head/n:.3e} bits "
      f"(inflation <= {2**(head/n):.7f}x)")
print()
print("  what each route costs, per coordinate and in total:")
for name, per in [("difference collapse 0/1 -> ternary", 1.5),
                  ("trivial volume count 3^n", 3.0),
                  ("no inflation at all", 1.0)]:
    c = n * log2(per)
    print(f"    {name:<36} {per:>5}x  {c:>12,.1f} bits  "
          f"{'over by ' + format(c/head, ',.0f') + 'x' if c > head else 'FITS'}")
print()
print("  what the budget permits:")
for c in (1, 2, 3, 6, 7):
    cost = c * log2(n)
    print(f"    Lambda_max <= n^{c} * annealed        {cost:>6.0f} bits  "
          f"{'FITS' if cost < head else 'does not fit'}")
print()
print("  => THE PRIZE IS: prove Lambda_max <= poly(n) * annealed, degree up to 6.")
