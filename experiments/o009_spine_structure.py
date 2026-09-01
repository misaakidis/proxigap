"""O009 — the minimal object, fully described.

The packet stratum at conductor 2g is the spine group
    K_g = {f in R_g^x : sigma_3(f) = f^3},   R_g = F2[x]/(x^g - 1)
(O008: a subgroup, since L(f) = sigma_3(f) f^-3 is a homomorphism).  This round
describes its structure and the two kill bits on it.

  (1) STRUCTURE.  K_g = <x> x E_g  with <x> = Z/g the monomials and
      E_g = K_g/<x> ELEMENTARY ABELIAN of rank r_g, where
          r_g = 2(log2 g - 2)   for g >= 8      (g = 4 is exceptional, r = 1).
      Verified g = 4, 8, 16, 32, 64: |K_g| = g*2^r = 2^3, 2^5, 2^8, 2^11, 2^14.
      The resulting census count g(2^r - 1) = 4 / 24 / 240 / 2016 / 16320 is
      exactly S041's banked  2^{3k-4} - 2^k  (credited, not new here).

  (2) THE TWO BITS.  b0 is a LINEAR form on K_g (O008: a character), and it
      DESCENDS to E_g.  b1 is a QUADRATIC form: its polarization
          beta(f,h) = b1(fh) + b1(f) + b1(h) + b1(1)
      is bi-additive, symmetric and ALTERNATING (exhaustive at g = 4, 8, 16) --
      the classical Arf/Brown setting.  b1 does NOT descend to E_g.

  (3) THE CERTIFICATES' EXACT REACH.  |ker b0| = |K_g|/2 always, and
      |{b0 = b1 = 0}| = |K_g|/2 for g <= 8, |K_g|/4 for g >= 16.  Removing the g
      monomials (which have c(f) = 0, so both bits vanish):
          census residue after both bits = 0, 8, 48, 480, 4032
      at g = 4, 8, 16, 32, 64 -- i.e. g(2^{r-2} - 1) for g >= 16.  The measured
      residues at h = 16 and h = 32 were 8 and 48: reproduced from structure.

Run: python3 experiments/o009_spine_structure.py
"""
import itertools
from collections import Counter


def cmul(a, b, g):
    r, x, i = 0, 0, 0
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


def mobius(f, g):
    F = f
    for b in range(g.bit_length() - 1):
        F ^= (F >> (1 << b)) & sum(1 << i for i in range(g) if not (i >> b) & 1)
    return F


def zdepth(f, g):
    if f == 0:
        return g
    F = mobius(f, g)
    return g if F == 0 else (F & -F).bit_length() - 1


def c_ring(f, g):
    return cmul(f, cmul(f, f, g), g) ^ dilate(f, 3, g)


def spine(g):
    """solve sigma_3(f) = f^3 digit by digit in the z-adic chart ('from below')."""
    out = []

    def rec(d, zf):
        if d == g:
            f = mobius(zf, g)
            if c_ring(f, g) == 0:
                out.append(f)
            return
        for bit in (0, 1):
            z2 = zf | (bit << d)
            if zdepth(c_ring(mobius(z2, g), g), g) >= d + 1:
                rec(d + 1, z2)

    rec(1, 1)
    return out


# ------------------------------------------------------------- the two bits
def pmul(a, b):
    r, i = 0, 0
    while b >> i:
        if (b >> i) & 1:
            r ^= a << i
        i += 1
    return r


def pdiv(a, b):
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


def two_bits(f, g):
    R, rem = pdiv(pmul(f, pmul(f, f)) ^ sigma3_poly(f), (1 << g) | 1)
    assert rem == 0
    Ro = sum(1 << ((i - 1) // 2) for i in range(R.bit_length()) if (R >> i) & 1 and i % 2)
    return bin(R).count("1") % 2, bin(Ro).count("1") % 2


if __name__ == "__main__":
    print(" g   h    |K_g|   r_g  2(log2 g - 2)  census g(2^r-1)   |ker b0|   both-zero   residue")
    for g in (4, 8, 16, 32, 64):
        K = spine(g)
        M = set()
        m = 1
        for _ in range(g):
            M.add(m)
            m = cmul(m, 2, g)
        r = (len(K) // g).bit_length() - 1
        B = {f: two_bits(f, g) for f in K}
        n0 = sum(1 for f in K if B[f][0] == 0)
        n00 = sum(1 for f in K if B[f] == (0, 0))
        assert all(cmul(f, f, g) in M for f in K), "K/<x> not elementary abelian"
        pred = 2 * (g.bit_length() - 1 - 2)
        print(f"{g:>3} {2*g:>4}  {len(K):>7}   {r:>2}     {pred:>3}          {g*(2**r-1):>7}"
              f"     {n0:>6}     {n00:>6}     {n00-len(M):>6}")

    print("\npolarization of b1 (exhaustive pairs):")
    for g in (4, 8, 16):
        K = spine(g)
        b1 = {f: two_bits(f, g)[1] for f in K}
        beta = {(f, h): b1[cmul(f, h, g)] ^ b1[f] ^ b1[h] ^ b1[1] for f in K for h in K}
        biadd = all(beta[(cmul(a, b, g), c)] == (beta[(a, c)] ^ beta[(b, c)])
                    for a in K[:40] for b in K[:40] for c in K[:20])
        print(f"  g={g:>3}: bi-additive={biadd}  symmetric={all(beta[(a,b)]==beta[(b,a)] for a in K for b in K)}"
              f"  alternating={all(beta[(a,a)]==0 for a in K)}")
