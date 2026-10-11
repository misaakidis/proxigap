"""o026my -- the seed between two octaves: the exact decomposition of a seed over its open pairs, the octave dilation that carries the lift law
up one level (u - 4 doubles), the shallow base as a geometric series over the rungs, and the two places where the fold cannot reach a seed
(mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M24).

Conventions of o026gi / o026kj / o026mt.  For a set J of a seed's quarter-turn pairs, G_J = G with the pairs outside J closed into diameters
(partner -> antipode of the leader); Delta_J = sum_{K subset J} (-1)^{|J - K|} G_K (inclusion-exclusion over open pairs), so G = sum_J Delta_J.
The octave dilation D: exponent k at level n -> k^2 mod 4n at level 2n (classes c -> c^2).  u = fe - skeleton.

Claims.
  (1) [P] Open-pair decomposition.  G = sum_J Delta_J exactly; Delta_J = 0 when |J| < e = (5 - s)/2 (M23); Delta_J vanishes when any pair of J is
          closed, so it carries one opening factor (depth n/2) per open pair; for |J| = e, Delta_J = G_J = (product of -h^2 over closed pairs) x
          a five-point certificate, of depth exactly 4N + n + 20 + E(open pairs and singles) - 20 = 28 + n + E at every lift (five-point lemma).
          Checked on the section 110 orbit at 64 (three pairs, e = 2) at eight lifts.
  (2) [P] The octave dilation D doubles every chord valuation (v2(k^2 - k'^2) = v2(k - k') + 1 for odd k, k') and maps quarter-turn pairs to
          quarter-turn pairs; [T] on equality seeds sk(DX) = 2 sk(X) + 4 (lane check on all 56 level-64 equality seeds).  The shallow base of
          (3) is homogeneous: base(2n, a + 1) - 4 = 2 (base(n, a) - 4), the alignment half-byte 4 is not scaled (M21) and the octagon base 4 is the
          fixed point.  Individual lift parts do not simply double: the new octave brings a new (sum-angle) digit, and [T] the octagon
          (9, 13, 29, 37, 45, 49, 61) goes from u in {4, 28} to {4, 12}, the cousin (1, 5, 9, 29, 37, 57, 61) from 12 to 4, the cousin
          (1, 9, 33, 37, 41, 45, 53) from 4 to 20.  Checked here on these three seeds and one more octagon.
  (3) [P] The shallow base as a series over the rungs.  n/2 + 4 - 2^(a+1) = 4 + sum_{j=1..d} n/2^(j+1) with d = M - 2 - a (n = 2^M,
          W = n/2 + 2^a): one term per octave between the pairs' scale and the quarter turn, bounded by n/2 + 4.  [T] It is the shallow lift part
          on every lift-dependent equality seed at 64 and 128 (lane derivation given one observed input; M22's 52, 36, 4 at 128).
  (4) [X] / [P] Where the fold cannot reach a seed.  (a) In the carry-free model of section 179 a seed is not the tie A = I B: the model has no
          level relation (x^n = 1 + pi^n), and ord(A + I B) - ord(B) is n/2 on the octagon seeds at 64 and 128 and the W = 72 cousin, but 22 on the
          orbit and 30 on the cousin (1, 5, 9, 29, 37, 57, 61).  (b) In the true ring the fold of a seed is an exact zero (the orbit folds onto three
          diameters and a single at 32), so the octave law gives no recursion at a seed: its excess must come from the birth-level expansion.
Runtime: about 25 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted, skeleton  # noqa: E402
import o026mg_octave_product_rule as pr  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def u_values(C, cs):
    n = C.n
    sk = skeleton(C, cs)
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    return sk, [C.val(C.G(lifted(cs, L, n))) - (28 + n + E) - sk for L in range(128)]


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    # (1) open-pair decomposition on the orbit
    S0, pairs = [1, 5, 9, 17, 33, 37, 49], {"A": (1, 33), "B": (17, 49), "T": (5, 37)}
    for L in range(0, 128, 16):
        ks = dict(zip(S0, lifted(S0, L, n)))

        def GJ(J):
            kk = dict(ks)
            for X in "ABT":
                if X not in J:
                    b, p = pairs[X]
                    kk[p] = (kk[b] + n) % (2 * n)
            return C.G([kk[c] for c in S0])

        Gs = {J: GJ(J) for r in range(4) for J in itertools.combinations("ABT", r)}
        Delta = {}
        for J in Gs:
            d = [0] * n
            for r in range(len(J) + 1):
                for K in itertools.combinations(J, r):
                    d = C.add(d, C.scal((-1) ** (len(J) - r), Gs[K]))
            Delta[J] = d
        tot = [0] * n
        for d in Delta.values():
            tot = C.add(tot, d)
        assert tot == Gs[("A", "B", "T")]
        for J, d in Delta.items():
            if len(J) < 2:
                assert not any(d), J
            if len(J) == 2:
                five = [ks[c] for X in J for c in pairs[X]] + [ks[9]]
                assert C.val(d) == 28 + n + energy(five, n), J
    print(f"(1) G = sum over open pairs, Delta_J = 0 below e = 2, minimal Delta_J = holes x five-point certificate at its exact depth [{time.time() - t0:.0f} s]")
    # (2) the octave dilation
    C2 = Cyc(128)
    for cs, before, after in (([9, 13, 29, 37, 45, 49, 61], {4, 28}, {4, 12}), ([1, 9, 17, 33, 45, 49, 61], {4, 12}, {4, 12}),
                              ([1, 5, 9, 29, 37, 57, 61], {12}, {4}), ([1, 9, 33, 37, 41, 45, 53], {4}, {20})):
        sk, u = u_values(C, cs)
        cd = sorted((k * k) % 256 % 128 for k in cs)
        assert len([1 for x, y in itertools.combinations(cd, 2) if (y - x) % 128 == 64]) == 2
        for x, y in itertools.combinations(cs, 2):
            assert v2(abs(x * x - y * y)) == v2(abs(x - y)) + 1
        skd, ud = u_values(C2, cd)
        assert skd == 2 * sk + 4 and set(u) == before and set(ud) == after, (cs, sk, skd, set(u), set(ud))
    for M in range(6, 12):
        for a in range(2, M - 1):
            base = lambda nn, aa: nn // 2 + 4 - 2 ** (aa + 1)
            assert base(2 ** (M + 1), a + 1) - 4 == 2 * (base(2 ** M, a) - 4)
    print(f"(2) D doubles chords, keeps pairs, sk(DX) = 2 sk + 4; the base is homogeneous, individual u reset by the new digit [{time.time() - t0:.0f} s]")
    # (3) the shallow base as a geometric series
    for M in range(6, 12):
        nn = 2 ** M
        for a in range(2, M - 1):
            d = M - 2 - a
            assert nn // 2 + 4 - 2 ** (a + 1) == 4 + sum(nn >> (j + 1) for j in range(1, d + 1))
    print(f"(3) n/2 + 4 - 2^(a+1) = 4 + sum_(j=1..d) n/2^(j+1), d = M - 2 - a [{time.time() - t0:.0f} s]")
    # (4) the fold cannot reach a seed
    sw = pr.sw
    for nn, ks, want in ((64, [9, 13, 29, 37, 45, 49, 61], 32), (64, [1, 9, 17, 33, 45, 49, 61], 32), (128, [1, 5, 9, 37, 53, 65, 73], 64),
                         (128, [1, 5, 13, 17, 33, 65, 97], 64), (64, [1, 5, 9, 17, 33, 37, 49], 22), (64, [1, 5, 9, 29, 37, 57, 61], 30)):
        q1, q2, Dq1, Dq2 = pr.pieces(ks)
        A, B = sw.clmul(q2, Dq1), sw.clmul(q1, Dq2)
        assert sw.order(A ^ sw.clmul(sw.xpow(nn // 2), B)) - sw.order(B) == want, ks
    assert not any(Cyc(32).G([k % 64 for k in S0]))
    print(f"(4) the model's A + I B at seeds: n/2 on octagons and the W = 72 cousin, 22 on the orbit, 30 on a cousin; the true fold of the orbit is 0 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
