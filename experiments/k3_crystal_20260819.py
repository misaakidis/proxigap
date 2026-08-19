"""k >= 3 via the slice-difference reduction.  CORRECTED classification (354-B):
a {-1,0,1}-valued additive matrix N(b,c) = alpha(b)+gamma(c) is either
   (i)  constant in c: N(b,c) = f(b) for an ARBITRARY f : Z/q -> {-1,0,1}   [3^q of them]
   (ii) constant in b: N(b,c) = g(c), arbitrary                              [3^s]
   (iii) -1 + 1_S(b) + 1_T(c), S,T nonempty proper                           [(2^q-2)(2^s-2)]
count = 3^q + 3^s - 3 + (2^q-2)(2^s-2).
Then (354-C):  |K(mu_{pqs})| = sum_{A in {0,1}^{q x s}} v(A)^{p-1},
      v(A) = #{such N : A+N in {0,1}}  = #{N : A & plus(N) = 0 and A & minus(N) = minus(N)}."""
from itertools import product

def additive_signed(q, s):
    out = set()
    for f in product((-1, 0, 1), repeat=q):                       # (i) constant in c
        out.add(tuple(tuple(f[b] for _ in range(s)) for b in range(q)))
    for g in product((-1, 0, 1), repeat=s):                       # (ii) constant in b
        out.add(tuple(tuple(g[c] for c in range(s)) for _ in range(q)))
    for S in range(1, (1 << q) - 1):                              # (iii) two-sided
        for T in range(1, (1 << s) - 1):
            out.add(tuple(tuple(-1 + ((S >> b) & 1) + ((T >> c) & 1) for c in range(s))
                          for b in range(q)))
    return sorted(out)

def brute_additive_signed(q, s, rng=4):
    seen = set()
    for al in product(range(-rng, rng + 1), repeat=q):
        for ga in product(range(-rng, rng + 1), repeat=s):
            M = tuple(tuple(al[b] + ga[c] for c in range(s)) for b in range(q))
            if all(-1 <= x <= 1 for row in M for x in row): seen.add(M)
    return seen

print("354-B (CORRECTED) CHECK")
for (q, s) in [(2, 3), (3, 5), (2, 5), (3, 3), (2, 2)]:
    cls = set(additive_signed(q, s)); bf = brute_additive_signed(q, s)
    formula = 3**q + 3**s - 3 + (2**q - 2) * (2**s - 2)
    print(f"  {q}x{s}: classification {len(cls):>5}  brute {len(bf):>5}  formula {formula:>5}"
          f"   {'OK' if cls == bf == set(additive_signed(q,s)) and len(cls) == formula else 'FAIL'}")

def masks(q, s):
    out = []
    for M in additive_signed(q, s):
        pl = mi = 0
        for b in range(q):
            for c in range(s):
                if M[b][c] == 1: pl |= 1 << (b * s + c)
                elif M[b][c] == -1: mi |= 1 << (b * s + c)
        out.append((pl, mi))
    return out

def crystal_k3(p, q, s):
    ms = masks(q, s); tot = 0
    for A in range(1 << (q * s)):
        v = 0
        for pl, mi in ms:
            if not (A & pl) and (A & mi) == mi: v += 1
        tot += v ** (p - 1)
    return tot

print()
print("354-C CHECK at r = 30 (R351 exhaustive census: 146854) -- all three directions")
for (p, q, s) in [(2, 3, 5), (3, 2, 5), (5, 2, 3)]:
    v = crystal_k3(p, q, s)
    print(f"  p={p}, slice {q}x{s}:  |K| = {v:>8}   {'OK' if v == 146854 else 'MISMATCH'}")

print()
print("NEW VALUES at 3-prime squarefree orders (far beyond exhaustive reach)")
print(f"{'r':>6} {'primes':>13} {'|K(mu_r)|':>22}   {'pure-union (incl-excl)':>22}  exotic+mixed excess")
for (p, q, s) in [(2, 3, 5), (7, 2, 3), (7, 2, 5), (7, 3, 5), (11, 2, 3), (11, 2, 5), (13, 2, 3)]:
    r = p * q * s
    tot = crystal_k3(p, q, s)
    pu = (2**(r // p) + 2**(r // q) + 2**(r // s)
          - 2**(r // (p * q)) - 2**(r // (p * s)) - 2**(r // (q * s)) + 2)
    print(f"{r:>6} {str(sorted([p,q,s])):>13} {tot:>22} {pu:>22}  {tot - pu:>+}")
