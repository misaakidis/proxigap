"""o026ja -- the lift bits enter the wound signal one layer at a time with doubling degree: layer log2(512/n) affinely, then degree
2, 4, 8 up to N - 1 (framework section 111).

Setting: a class set at level n (N chiral classes mod n) has 2^N lifts (top bit of each point, k -> k + n, x -> -x); flipping all of them is
the half turn, which fixes G, so the effective lift space has N - 1 bits.  For each 2-adic layer L take the bit L of every wound count
(G mod 2^(L+1)) as a Boolean function of the N lift bits and record the largest algebraic degree over the n coefficients.
Claims.
  (1) [T] the degree is a function of the layer and the level only: d(L) = 0 for L < L0 + 1, then 1, 2, 4, 8, ... doubling per layer and
          capped at N - 1, with L0 + 1 = log2(512 / n): levels 32, 64, 128 give first lift-dependent layer 4, 3, 2.  Seven points: level 32
          (4, 1), (5, 2), (6, 4), (7, 6); level 64 (2, 0), (3, 1), (4, 2), (5, 4), (6, 6); level 128 (1, 0), (2, 1), (3, 2), (4, 4), (5, 6).
          Nine points at level 64: (2, 0), (3, 1), (4, 2), (5, 4), (6, 8).  Independent of the class set's content and of N (three class sets per
          level, two with nine points).
  (2) [T] consequence: the lifts of a class set whose content exceeds L0 + 1 form an affine subspace of the lift space, so at most half of the
          lifts can tie at the first lift-dependent layer; the tying orbit of o026iz has exactly half.  [X]-precision of o026iy claim 4: the
          content is not a class-set invariant in general; it is constant across lifts exactly when no lift reaches the affine layer, and on
          the tying orbit it is 3 on 64 lifts and 4 on the other 64.
  (3) [C] the number 512 = 2^9 and the doubling are unexplained; the doubling is the Frobenius of the digit calculus (the lift bit squared
          per fold), the 512 should be 4N + 20 + ... read as a layer, to be derived from the committee expansion.
Runtime: about 11 s.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def anf_deg(tt, V):
    a = tt[:]
    for b in range(V):
        for p in range(1 << V):
            if not (p >> b) & 1:
                a[p | (1 << b)] ^= a[p]
    mons = [p for p in range(1 << V) if a[p]]
    return max(bin(p).count("1") for p in mons) if mons else -1


def degree_law(C, cs, layers):
    n, N = C.n, len(cs)
    Gs = [C.G([c + n * ((lift >> i) & 1) for i, c in enumerate(cs)]) for lift in range(1 << N)]
    conts = [min(v2(abs(c)) for c in G if c) for G in Gs]
    out = []
    for L in layers:
        out.append(max(0, max(anf_deg([((G[e] % (1 << (L + 1))) >> L) & 1 for G in Gs], N) for e in range(n))))   # -1 (layer empty) counts as constant
    return conts, out


if __name__ == "__main__":
    t0 = time.time()
    random.seed(11)
    expect = {32: ([4, 5, 6, 7], [1, 2, 4, 6]), 64: ([2, 3, 4, 5, 6], [0, 1, 2, 4, 6]), 128: ([1, 2, 3, 4, 5], [0, 1, 2, 4, 6])}
    for n, (layers, degs) in expect.items():
        C = Cyc(n)
        classes = list(range(1, n, 4))
        for _ in range(3):
            cs = sorted(random.sample(classes, 7))
            conts, got = degree_law(C, cs, layers)
            assert got == degs, ("claim 1", n, cs, got)
        print(f"   level {n}: layers {layers} -> degrees {degs} on 3 class sets [{time.time() - t0:.0f} s]")
    C = Cyc(64)
    for cs in ([1, 13, 25, 29, 41, 45, 49, 53, 61], [5, 13, 17, 21, 25, 37, 41, 49, 53]):
        conts, got = degree_law(C, cs, [3, 4, 5, 6])
        assert got == [1, 2, 4, 8], ("claim 1 nine points", cs, got)
    print(f"(1) first lift-dependent layer log2(512/n), degree doubling 1, 2, 4, 8 capped at N - 1 [{time.time() - t0:.0f} s]")
    conts, got = degree_law(C, [1, 5, 9, 17, 33, 37, 49], [3])
    assert sorted(set(conts)) == [3, 4] and conts.count(4) == 64 and got == [1]
    conts, _ = degree_law(C, [1, 9, 13, 37, 49, 53, 57], [2])
    assert set(conts) == {2}
    print("(2) tying orbit: content 3 on 64 lifts and 4 on 64, the tie an affine condition at layer 3; generic class set: content constant")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
