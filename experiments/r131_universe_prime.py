#!/usr/bin/env python3
"""R131: the universe-prime function F(v) = least prime p with v2(p-1) = v EXACTLY
(Proth form p = c*2^v + 1, c odd).  Verifies F(v) for v = 1..20, the c=1
elimination at v = 408 (257 | 2^408+1), and the off-tuning bit-length check.
Own Miller-Rabin (no sympy in this environment).  House conventions."""
import random
def mr(n, k=30):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, r = n-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for _ in range(k):
        x = pow(random.randrange(2, n-1), d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def F(v):
    c = 1
    while not mr(c*(1<<v)+1): c += 2
    return c, c*(1<<v)+1
for v in range(1, 21):
    c, p = F(v); print(f"v={v:>2}: c={c:>3}  F(v)={p}")
print("\nv=408: (2^408+1) mod 257 =", (pow(2,408,257)+1) % 257, "-> c=1 COMPOSITE")
ps = 3*(1<<408)+1
bl = ps.bit_length(); o = bl
while o % 2 == 0: o //= 2
print(f"p* = 3*2^408+1: bit length {bl} = 2 * {o} with {o} ODD -> log2(p*) is NOT a 2-power,")
print("so NO knife-edge q*log2(p) = n with n a 2-power can hold over p*.")
