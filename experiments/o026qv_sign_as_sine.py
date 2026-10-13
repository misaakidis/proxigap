"""o026qv -- sign as sine, orbits and their symmetries, and the Jensen shells (fold calculus sections XVIII, XIX).

Claims (level n = 64, Z[zeta_128], valuations in level units, v(2) = n).
  (1) [P] the Galois filtration.  v(zeta^u - zeta) = 2^v2(u - 1) for every odd u != 1 mod 2n: modulo pi^2 only u mod 4 is visible (the
          mirror bit), modulo pi^4 the group mod 8, and the whole group (Z/2n)^x only at one turn.  Raising the modulus reveals the sine one
          harmonic per doubling of the depth; classically sign(sin t) = (4/pi) sum_(u odd) sin(u t)/u is the sine summed over its Galois
          orbit (checked numerically at t = pi/3, 4001 harmonics, error < 1e-3).
  (2) [P] the sine channel.  y_k = zeta^k - zeta^(-k) = -k pi^2 (1 + O(pi)) for every odd k: depth exactly 2, leading unit 1, no sign at the
          top; y_(-k) = -y_k exactly and v(y_k - y_(-k)) = n + 2: the SIGN of the sine (chirality, the mirror bit) is a full turn deep.  For
          k != +-k' and k' != -k - n (y_(-k-n) = y_k exactly: sin(pi - t) = sin t) the sine filtration is
          v(y_k - y_k') = 2^v2(k - k') + 2^v2(k + k' + n).  CORRECTION of a reading given in conversation:
          the chirality is the last digit of the first turn of the sine channel, not its first digit; it is the first digit of the point
          itself (v(zeta^k - zeta^k') = 2 iff k != k' mod 4).
  (3) [T] orbits of the section-110 set S = {1, 5, 9, 17, 33, 37, 49} at 64: 32 images under the chiral Galois group u = 1 mod 4 (trivial
          stabiliser), 64 under the chirality-preserving dihedral group (u = +-1, translations keeping k = 1 mod 4), 256 under the chiral
          affine group k -> uk + c (stabiliser of order 4).  Depth is invariant under all of them (valuation is Galois invariant, and the
          certificate changes by a unit under rotations and reflections).
  (4) [P] the Jensen shell.  For a in Z[zeta] with v(a) != 1, v(pi - a) = min(1, v(a)): a zero inside the shell counts one, outside by its
          valuation; this is the tropical formula of sections 200 and 215 (the ultrametric Jensen formula), checked on a = pi^e times units.
Runtime: about 2 s.
"""
import math
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def run(n=64):
    C = Cyc(n)
    M = 2 * n
    z, v = C.mono, C.val
    pi = C.sub(z(1), z(0))
    # (1)
    assert all(v(C.sub(z(u), z(1))) == 2 ** v2(u - 1) for u in range(3, M, 2))
    t = math.pi / 3
    assert abs(1 - (4 / math.pi) * sum(math.sin(u * t) / u for u in range(1, 4002, 2))) < 1e-3
    # (2)
    y = lambda k: C.sub(z(k), z(-k))  # noqa: E731
    pi2 = C.mul(pi, pi)
    for k in range(1, M, 2):
        assert v(y(k)) == 2 and v(C.add(y(k), C.scal(k, pi2))) == 3
        assert C.add(y(k), y(-k)) == [0] * n and v(C.sub(y(k), y(-k))) == n + 2
        for kp in range(1, M, 2):
            if kp in (k, (M - k) % M, (M - k - n) % M):
                continue
            assert v(C.sub(y(k), y(kp))) == 2 ** v2(k - kp) + 2 ** v2((k + kp + n) % M)
        assert C.sub(y(k), y((M - k - n) % M)) == [0] * n
        assert v(C.sub(z(k), z(k + 2))) == 2 and v(C.sub(z(k), z(k + 4))) == 4
    # (3)
    S = frozenset([1, 5, 9, 17, 33, 37, 49])
    gal = {frozenset((u * k) % M for k in S) for u in range(1, M, 4)}
    dih = {frozenset((u * k + c) % M for k in S) for u in (1, -1) for c in range(0, M, 2) if all(((u * k + c) % M) % 4 == 1 for k in S)}
    aff = {frozenset((u * k + c) % M for k in S) for u in range(1, M, 4) for c in range(0, M, 4)}
    assert (len(gal), len(dih), len(aff)) == (32, 64, 256), (len(gal), len(dih), len(aff))
    base = v(C.G(sorted(S)))
    assert all(v(C.G(sorted(T))) == base for T in list(aff)[:40])
    # (4)
    for e in (0, 2, 3, 5, 9):
        a = z(0)
        for _ in range(e):
            a = C.mul(a, pi)
        a = C.mul(a, C.add(z(0), C.add(z(2), z(5))))  # times a unit
        assert v(a) == e and v(C.sub(pi, a)) == min(1, e)
    return len(gal), len(dih), len(aff)


if __name__ == "__main__":
    t0 = time.time()
    print("(1)-(4) filtration, sine channel (sign a turn deep), orbit sizes", run(), "Jensen shell")
    print(f"runtime {time.time() - t0:.1f} s. The prize is not proved.")
