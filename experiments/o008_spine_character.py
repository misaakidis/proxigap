"""O008 — the Gaussian spine is a GROUP, and the epsilon certificate is a CHARACTER of it.

SAFETY.md 4 (S001) proves: B u (B+h) is a phase member at conductor 2h  <=>
sigma_3(f) = f^3 in F2[x]/(x^g - 1), f = e1(B).  It records the solution counts
(4 / 24 / 240 at g = 4, 8, 16) but not the structure of the solution set.

  (i)   THE SPINE IS A SUBGROUP.  sigma_3 is a ring automorphism of R_g (3 is a
        unit mod g), so L(f) = sigma_3(f) * f^-3 is a group homomorphism on
        R_g^x, and  K_g = {f : sigma_3(f) = f^3} = ker L  is a subgroup.
        |K_g| = 2^3, 2^5, 2^8, 2^11 at g = 4, 8, 16, 32 (measured).

  (ii)  THE EPSILON BIT IS A CHARACTER.  For f in K_g write
        c(f) = f^3 + sigma_3(f) = (x^g + 1) * R_f  in F2[x]  (the division is
        exactly the spine condition).  Then b0(f) = R_f(1) is SAFETY.md 5's
        epsilon-certificate bit, and b0 : K_g -> F2 is a HOMOMORPHISM:
            sigma_3(f) = f^3 + c(f)
          => c(fg) = f^3 c(g) + g^3 c(f) + c(f) c(g)
          => divide by (x^g + 1), evaluate at x = 1, where x^g + 1 vanishes and
             f(1) = g(1) = 1  (units have odd weight)
          => R_fg(1) = R_f(1) + R_g(1).

  (iii) MONOMIALS ARE IN THE KERNEL.  c(x^b) = x^3b + x^3b = 0, so <x> = Z/g
        lies in ker b0.

  (iv)  CONSEQUENCE.  Whenever b0 is not identically zero it is surjective, so
        the epsilon certificate kills EXACTLY HALF of K_g, and the packet
        stratum's epsilon-residue has size |K_g|/2 - g:
            h = 8 -> 0,  h = 16 -> 8,  h = 32 -> 112,  h = 64 -> 992 (predicted).
        The first three match the census measurements exactly.

Run: python3 experiments/o008_spine_character.py
"""
import itertools
from collections import Counter


# --------------------------------------------------------------- R_g = F2[x]/(x^g-1)
def cmul(a, b, g):
    r, x, i = 0, a, 0
    while x:
        if x & 1:
            r ^= (((b << i) | (b >> (g - i))) & ((1 << g) - 1)) if i else b
        x >>= 1
        i += 1
    return r


def dilate(f, r, g):
    o, i, x = 0, 0, f
    while x:
        if x & 1:
            o ^= 1 << ((r * i) % g)
        x >>= 1
        i += 1
    return o


def in_spine(f, g):
    return cmul(f, cmul(f, f, g), g) == dilate(f, 3, g)


def spine(g):
    return [f for f in range(1, 1 << g) if bin(f).count("1") % 2 and in_spine(f, g)]


# ------------------------------------------------------------------ F2[x] (no modulus)
def pmul(a, b):
    r, i = 0, 0
    while b >> i:
        if (b >> i) & 1:
            r ^= a << i
        i += 1
    return r


def pdivmod(a, b):
    q, db = 0, b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def sigma3_poly(f):
    r, i = 0, 0
    while f >> i:
        if (f >> i) & 1:
            r ^= 1 << (3 * i)
        i += 1
    return r


def cocycle(f):
    return pmul(f, pmul(f, f)) ^ sigma3_poly(f)


def R_of(f, g):
    q, rem = pdivmod(cocycle(f), (1 << g) | 1)
    assert rem == 0, "c(f) not divisible by x^g+1 -- f is not on the spine"
    return q


def ev1(p):
    return bin(p).count("1") % 2


def b0(f, g):
    return ev1(R_of(f, g))


# ------------------------------------------------------------------ the packet's bit
def b0_direct(B, g):
    """SAFETY.md 5's epsilon bit, computed from the packet's triple counts."""
    h, N = 2 * g, 4 * g
    M = [0] * N
    S = sorted([b + j * g for b in B for j in (0, 1)])
    for a, b, c in itertools.combinations(S, 3):
        M[(a + b + c) % N] += 1
    return sum(((M[s] - M[s + h]) // 2) % 2 for s in range(h)) % 2


if __name__ == "__main__":
    for g in (4, 8, 16):
        K = spine(g)
        Ks = set(K)
        closed = all(cmul(a, b, g) in Ks for a in K for b in K)
        agrees = all(b0(f, g) == b0_direct([i for i in range(g) if (f >> i) & 1], g) for f in K)
        hom = sum(b0(cmul(a, b, g), g) == (b0(a, g) ^ b0(b, g)) for a in K for b in K)
        mono = all(cocycle(1 << i) == 0 for i in range(g))
        split = Counter(b0(f, g) for f in K)
        census = [f for f in K if bin(f).count("1") >= 3]
        print(f"g={g:>3} (h={2*g:>3}): |K_g| = {len(K)} = 2^{len(K).bit_length()-1}")
        print(f"    (i)   subgroup, exhaustive closure       : {closed}")
        print(f"    (ii)  b0 == SAFETY.md's epsilon bit      : {agrees}")
        print(f"          b0 homomorphism, all {len(K)**2} pairs : {hom}/{len(K)**2}")
        print(f"    (iii) c(x^b) = 0 for every monomial      : {mono}")
        print(f"    (iv)  character split of K_g             : {dict(split)}")
        print(f"          census {len(census)} -> killed {sum(1 for f in census if b0(f,g))}, "
              f"residue {sum(1 for f in census if not b0(f,g))}  (= |K_g|/2 - g = {len(K)//2 - g})")
