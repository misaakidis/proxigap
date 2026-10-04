import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from galois1 import *
from galois1b import build_a
from shadow import lp_sub_it
P = (1 << 61) - 1
def to_poly(f):            # Laurent {e:(re,im)} over Z[i] -> we need integer polys; use re+im*W with W a square root of -1 mod P? simpler: use P = 1 mod 4 prime
    lo = min(f); d = max(f) - lo; out = [0] * (d + 1)
    for e, (a, b) in f.items(): out[e - lo] = (a + b * I) % P
    return out
# choose a prime p = 1 mod 4 with sqrt(-1): P = 2^61-1 is 3 mod 4; use p = 2^62 - 57? find one quickly
def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37): 
        if n % q == 0: return n == q
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
P = (1 << 61) + 1
while not (is_prime(P) and P % 4 == 1): P += 4
I = pow(3, (P - 1) // 4, P)
assert I * I % P == P - 1
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def pmod(a, b):
    a = a[:]; db = len(b) - 1; inv = pow(b[-1], P - 2, P)
    while len(a) - 1 >= db and a:
        c = a[-1] * inv % P; k = len(a) - 1 - db
        for j, bj in enumerate(b): a[k + j] = (a[k + j] - c * bj) % P
        trim(a)
    return a
def pgcd(a, b):
    a = trim(a[:]); b = trim(b[:])
    while b: a, b = b, pmod(a, b)
    return a
n0 = int(sys.argv[1])
for s in sys.argv[2:]:
    ks = eval(s); Q1, Q2, G = build(ks); a, b, s21 = build_a(ks)
    G2 = {e: (x // 2, y // 2) for e, (x, y) in G.items()}
    tQ1 = lp_sub_it(Q1); ts21 = lp_sub_it(s21); ta = lp_sub_it(a)
    polys = {"G''": to_poly(G2), "Q1": to_poly(Q1), "tQ1": to_poly(tQ1), "s21": to_poly(s21), "ts21": to_poly(ts21), "a": to_poly(a), "ta": to_poly(ta), "b": to_poly(b)}
    print(f"ks={ks}  degrees: " + ", ".join(f"{k}={len(v)-1}" for k, v in polys.items()))
    pairs = [("Q1","s21"), ("Q1","a"), ("Q1","tQ1"), ("G''","Q1"), ("G''","tQ1"), ("G''","s21"), ("G''","ts21"), ("G''","a"), ("G''","ta"), ("s21","ts21"), ("Q1","ts21")]
    print("  gcd degrees: " + ", ".join(f"({x},{y})={len(pgcd(polys[x], polys[y]))-1}" for x, y in pairs))
