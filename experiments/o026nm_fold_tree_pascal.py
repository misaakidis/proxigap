"""o026nm -- one configuration through the fold, and the certificate's whole binary as a Pascal row: the tree of a configuration never
changes under the fold, only the waterline it is read against; the certificate's depth beyond one turn is one binary number the fold re-wraps;
and the leading 2-adic digit is x^a (x + 1)^c (unit), so the bit matrix's column is a Pascal row index and every accident is a row skip or a
column doubling (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M28).

Conventions of o026gi / o026kj.  Level n = 2^M, clock 2n, chiral exponents k = 1 mod 4 (M + 1 bits, low bits 01).  The fold x -> x^2 takes
level n to n/2 and k to k mod n: it drops the top bit.  Branching depth of two points: v2(k_i - k_j) (the depth of their last common ancestor in
the binary tree of the low bits).  Content m = min v2 of G's coefficients; odd part f(x) = sum of x^e over the exponents e where G/2^m is odd,
a polynomial over F_2.

Claims.
  (1) [P] The tree is fold-invariant.  v2(k_i - k_j) does not change under k -> k mod n unless k_i = k_j mod n; only the waterline M drops.
          A branching at depth M - 2 is an eighth-turn chord, M - 1 a quarter turn, M a diameter, deeper a coincidence.  So each fold moves every
          chord one step: eighth turn -> quarter turn -> diameter.  Checked on the chain below (256 -> 128 -> 64 -> 32), which passes through
          the section 110 orbit at its deepest lift (three branchings at depth 5: eighth turns at 128, quarter turns at 64, diameters at 32).
  (2) [T] The certificate is one binary number the fold re-wraps.  D = v(G) - n = 4N + E_min + excess (own units); E_min is a tree quantity.
          Where the excess is conserved D is the same number at every level and only the row length halves: D = 196 = 11000100 at 256 and 128
          on the orbit chain (excess 80), 108 = 1101100 at 256, 128, 64 on a generic chain (excess 16).  At the orbit's birth level D becomes
          228 = 11100100: the accident sets exactly bit 5 = 32 = n/2.  Two-pair seeds keep their excess one level up at every lift and unfold;
          the orbit does not (80 at 64 becomes 96 one level up on the same lift class).
  (3) [P] The depth is a Pascal row index.  f(x) = x^a (x + 1)^c h(x) over F_2 with h(1) = 1, and v(G) = n m + c whenever c < n (h(zeta) is a
          unit; 2-adic digits beyond the first row are one turn deeper).  By Lucas (x + 1)^c = prod over the bits 2^j of c of (1 + x^(2^j)), a
          Pascal row mod 2: the column's binary digits are its doublings.  Checked on the rows below and on 200 random configurations at 64.
  (4) [T] The accidents read off.  Generic: floor cell 2.28, first 1 at 2.28.  Cluster (1, 5, ..., 25): f = x^10 (x + 1)^44 = x^10 (1 + x^4)
          (1 + x^8)(1 + x^32), a pure cube, first 1 at 2.44 against floor 2.28 (doubling 16 replaced by 32 = n/2, the quarter turn).  Orbit, deepest
          lift: f = x^10 (1 + x^12)(1 + x^32) = {10, 22, 42, 54}, first 1 at 4.36 against floor 2.52: two row skips, and the pattern is invariant
          under multiplication by i.  Orbit, lift 0: 3.36 (one row skip, same column): the lift adds one whole row.  An accident is either a row
          skip (the leading Pascal pattern cancels mod 2, an even count, one turn each) or a column doubling (an extra factor 1 + x^(2^j), the top
          one 1 + x^(n/2) = 1 + i the quarter turn).
Runtime: about 2 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def floor_(ks, n):
    return 4 * len(ks) + n + min(energy(S, n) for S in itertools.combinations(ks, 5))


def odd_part(G):
    m = min(v2(c) for c in G if c)
    return m, sum(1 << e for e, c in enumerate(G) if c and (c >> m) & 1)


def pmod_x1(f):
    """multiplicity of (x + 1) in the F_2 polynomial f (bit e = coefficient of x^e)"""
    c = 0
    while f and bin(f).count("1") % 2 == 0:                  # f(1) = 0
        q, r, d = 0, f, f.bit_length() - 1                   # divide by (x + 1): synthetic division over F_2
        acc = 0
        for i in range(d, 0, -1):
            acc ^= (f >> i) & 1
            q |= acc << (i - 1)
        f, c = q, c + 1
    return c


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


if __name__ == "__main__":
    t0 = time.time()
    # (1) + (2) the orbit chain
    chain = [129, 389, 265, 145, 353, 37, 49]
    mat = lambda ks, N2: [[v2((a - b) % N2) if (a - b) % N2 else None for b in ks] for a in ks]
    ref = mat(chain, 512)
    ks, n, Ds = chain, 256, {}
    while n >= 32:
        assert mat(ks, 2 * n) == ref or n == 32
        C = Cyc(n)
        G = C.G(ks)
        if n == 32:
            assert not any(G)
            diam = [(a, b) for a, b in itertools.combinations(ks, 2) if (a - b) % (2 * n) == n]
            assert len(diam) == 3
        else:
            Ds[n] = C.val(G) - n
            assert C.val(G) - floor_(ks, n) == {256: 80, 128: 80, 64: 112}[n]
        ks, n = [k % n for k in ks], n // 2
    assert Ds == {256: 196, 128: 196, 64: 228}
    gen, n, Dg = [461, 477, 193, 189, 485, 97, 457], 256, set()
    for _ in range(3):
        Dg.add(Cyc(n).val(Cyc(n).G(gen)) - n)
        gen, n = [k % n for k in gen], n // 2
    assert Dg == {108}
    print(f"(1)-(2) the branching matrix is the same at 256, 128, 64; D = 196, 196, 228 on the orbit chain (bit 5 set at birth); generic D = 108 [{time.time() - t0:.0f} s]")
    # (3) v(G) = n m + c on random configurations
    rng = random.Random(4)
    C = Cyc(64)
    for _ in range(200):
        ks = rng.sample(range(1, 128, 4), 7)
        if len({k % 64 for k in ks}) < 7:
            continue
        G = C.G(ks)
        if not any(G):
            continue
        m, f = odd_part(G)
        c = pmod_x1(f)
        if c < 64:
            assert C.val(G) == 64 * m + c
    print(f"(3) v(G) = n m + (x+1)-multiplicity of the odd part, on random configurations at 64 [{time.time() - t0:.0f} s]")
    # (4) named rows
    X = lambda *es: sum(1 << e for e in es)
    for ks, cell, fpoly in (([1, 5, 9, 13, 17, 21, 25], (2, 44), pmul(pmul(pmul(X(10), X(0, 4)), X(0, 8)), X(0, 32))),
                            (lifted([1, 5, 9, 17, 33, 37, 49], 16, 64), (4, 36), pmul(pmul(X(10), X(0, 12)), X(0, 32))),
                            ([1, 5, 9, 17, 33, 37, 49], (3, 36), None),
                            ([1, 13, 41, 57, 85, 101, 117], (2, 28), None)):
        G = C.G(ks)
        m, f = odd_part(G)
        assert divmod(C.val(G), 64) == cell and (m, pmod_x1(f)) == cell
        if fpoly is not None:
            assert f == fpoly
    print(f"(4) cluster x^10 (1+x^4)(1+x^8)(1+x^32) at 2.44; orbit deepest x^10 (1+x^12)(1+x^32) at 4.36; orbit lift 0 at 3.36; generic at 2.28 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
