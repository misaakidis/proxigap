"""Brute-force cross-check of Proxigap/Domain/BlockPacking.lean.

Two claims, both proved termwise in Lean:

  blocks_never_help    C(B*d,k)*C(b,k) <= C(d,k)*C(B*b,k)      for k <= b <= d, B >= 1
  shrink_never_helps   C(s+b+e,k)*C(b,k) <= C(b+e,k)*C(s+b,k)  for k <= b

Together: localising the packing bound to a sub-arena NEVER sharpens it unless
the agreement density strictly increases.  This script checks both exhaustively
on small parameters, and then measures how much localisation actually costs.
"""
from math import comb

bad = 0
n_checked = 0
for B in range(1, 7):
    for d in range(1, 22):
        for b in range(0, d + 1):
            for k in range(0, b + 1):
                n_checked += 1
                if comb(B * d, k) * comb(b, k) > comb(d, k) * comb(B * b, k):
                    bad += 1
                    print("blocks_never_help FAILS", B, d, b, k)
print(f"blocks_never_help: {n_checked} cases, {bad} failures")

bad2 = 0
m_checked = 0
for s in range(0, 14):
    for b in range(0, 20):
        for e in range(0, 14):
            for k in range(0, b + 1):
                m_checked += 1
                if comb(s + b + e, k) * comb(b, k) > comb(b + e, k) * comb(s + b, k):
                    bad2 += 1
                    print("shrink_never_helps FAILS", s, b, e, k)
print(f"shrink_never_helps: {m_checked} cases, {bad2} failures")

print()
print("how much localisation costs, at the prize shape (rho = 1/2):")
print(f"{'n':>7} {'k':>6} {'a':>6} {'B':>4} {'global bound':>16} {'block bound':>16}  ratio")
for n in (256, 512, 1024):
    k = n // 2
    a = int(0.65 * n)          # agreement, i.e. delta = 0.35
    for B in (2, 4, 8):
        d, b = n // B, a // B
        if b < k:
            print(f"{n:>7} {k:>6} {a:>6} {B:>4} {'--':>16} {'vacuous (b<k)':>16}")
            continue
        g = comb(n, k) / comb(a, k)
        l = comb(d, k) / comb(b, k)
        print(f"{n:>7} {k:>6} {a:>6} {B:>4} {g:>16.3e} {l:>16.3e}  {l/g:.3e}")

print()
print("the same at a low rate, where blocks are not immediately vacuous:")
print(f"{'n':>7} {'k':>6} {'a':>6} {'B':>4} {'global':>14} {'block':>14}  block/global")
for n in (256, 1024):
    k = n // 8
    a = int(0.6 * n)
    for B in (2, 4):
        d, b = n // B, a // B
        if b < k:
            continue
        g = comb(n, k) / comb(a, k)
        l = comb(d, k) / comb(b, k)
        print(f"{n:>7} {k:>6} {a:>6} {B:>4} {g:>14.3e} {l:>14.3e}  {l/g:.3e}")
