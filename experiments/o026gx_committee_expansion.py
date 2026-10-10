"""o026gx -- the committee expansion of the certificate and the tier law (framework section 58, technique note section XVI).

Let G_N(ks) be the certificate of N chiral points x_k = zeta_{2n}^k (Cyc.G, o026gi) and E(S) the energy of a five-point committee S
(sum over pairs of 2^{v_2(k - k')}).  Spectator weight of a point outside the committee: w_k = x_k^{-2} - x_k^2 = i * eta_k * tau(eta_k)
(the imaginary coordinate of the folded point x_k^2), of depth exactly 4.
Claims.
  (1) [T] committee expansion: v(G_N - sum_{|S|=5} G_5(S) prod_{k not in S} w_k) >= 4N + n + E_min + n + 32 on every checked configuration
          (levels 32 and 64, N = 7; level 64, N = 9), while v(G_N) <= 4N + n + E_min + 48 there: the certificate of N points is, to more than one
          turn below the energy floor, the sum over its five-point committees of the five-point certificate times the spectator weights.
          (With the weight eta_k tau(eta_k) instead of w_k the sign of the sum is (-1)^{(N-5)/2}: -1 at seven points, +1 at nine.)
  (2) [T] every committee term has depth exactly 4N + n + E(S) (the five-point lemma for G_5(S) plus 4 per spectator), so the depth of the
          certificate is the depth of a sum of C(N, 5) terms of known depth and the excess over the floor is the cancellation in that sum.
  (3) [T] tier law: grouping the committees by energy, the partial sums over tiers reproduce v(G) and the following hold in the named cases:
          - an odd number of cheapest committees gives excess 0: (29, 37, 49, 61, 89, 109, 117) at level 64 (7 cheapest, v(G) = 156 = floor);
          - (37, 41, 45, 65, 69, 73, 125) at level 64: tiers 64:4, 80:8, 88:3; the two even tiers cancel to depth 212 and 228, the odd tier
            at 88 sets v(G) = 4N + n + 88 = 180 (excess 24 over the floor 156);
          - (21, 33, 41, 45, 49, 57, 61) at level 32: tiers 64:12, 72:6, 80:3; cheapest tier cancels by 56 (to 180), second by 16 (to 148),
            the odd third tier sets v(G) = 140 = 60 + 80 (excess 16);
          - (5, 13, 45, 61, 85, 117, 121) at level 64: tiers 80:4, 96:4, 104:6, 112:1, ...; the even tiers' residue lands at depth 204, the
            same as the single committee at 112, and cancels it to v(G) = 220 (excess 48): the depth is not always the first odd tier.
  (4) [T] N = 9 at level 64, (5, 25, 29, 41, 57, 65, 73, 97, 117): 126 committees, 24 cheapest, v(G) = v(sum) = 188, remainder 324.
Runtime: seconds.
"""
import itertools
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def weight(C, ks, S):
    w = C.mono(0)
    for k in ks:
        if k not in S:
            w = C.mul(w, C.sub(C.mono(-2 * k), C.mono(2 * k)))
    return w


def expand(C, ks):
    n, N = C.n, len(ks)
    G = C.G(list(ks))
    terms = []
    for S in itertools.combinations(ks, 5):
        t = C.mul(C.G(list(S)), weight(C, ks, S))
        E = energy(S, n)
        assert C.val(t) == 4 * N + n + E, ("claim 2", ks, S, C.val(t), 4 * N + n + E)
        terms.append((E, t))
    tot = [0] * n
    for _, t in terms:
        tot = C.add(tot, t)
    Emin = min(E for E, _ in terms)
    floor = 4 * N + n + Emin
    vG, vR = C.val(G), C.val(C.sub(G, tot))
    assert vG == C.val(tot) and vR >= floor + n + 32 and vG <= floor + 48, ("claim 1", ks, vG, C.val(tot), vR, floor)
    tiers = []
    acc = [0] * n
    for E in sorted({E for E, _ in terms}):
        cnt = 0
        for EE, t in terms:
            if EE == E:
                acc = C.add(acc, t)
                cnt += 1
        tiers.append((E, cnt, C.val(acc)))
    return vG, floor, vR, tiers


if __name__ == "__main__":
    import time

    t0 = time.time()
    C32, C64 = Cyc(32), Cyc(64)
    vG, floor, vR, tiers = expand(C32, (21, 33, 41, 45, 49, 57, 61))
    assert (vG, floor, vR) == (140, 124, 188) and tiers == [(64, 12, 180), (72, 6, 148), (80, 3, 140)], tiers
    for ks in ((1, 9, 17, 29, 37, 45, 57), (5, 13, 21, 25, 29, 33, 49)):
        assert expand(C32, ks)[:3] == (140, 124, 188)
    print("(1)-(3) level 32, three seven-point configurations: v(G) = 140 = floor + 16, remainder 188; tiers 64:12 -> 180, 72:6 -> 148, 80:3 -> 140")
    vG, floor, vR, tiers = expand(C64, (29, 37, 49, 61, 89, 109, 117))
    assert vG == floor == 156 and tiers[0][1] == 7 and vR >= 156 + 64 + 32, (vG, floor, vR, tiers)
    print(f"(3) level 64, odd cheapest tier (7 committees): v(G) = floor = 156, remainder {vR}")
    vG, floor, vR, tiers = expand(C64, (37, 41, 45, 65, 69, 73, 125))
    assert (vG, floor) == (180, 156) and tiers[:3] == [(64, 4, 212), (80, 8, 228), (88, 3, 180)], tiers
    print(f"(3) level 64, (37, 41, 45, 65, 69, 73, 125): tiers {tiers[:3]} -> v(G) = 180 set by the odd tier at 88; remainder {vR}")
    vG, floor, vR, tiers = expand(C64, (5, 13, 45, 61, 85, 117, 121))
    assert (vG, floor) == (220, 172) and tiers[:4] == [(80, 4, 204), (96, 4, 204), (104, 6, 204), (112, 1, 220)], tiers
    print(f"(3) level 64, (5, 13, 45, 61, 85, 117, 121): tiers {tiers[:4]} -> even tiers' residue cancels the single committee at 112; v(G) = 220; remainder {vR}")
    vG, floor, vR, tiers = expand(C64, (5, 25, 29, 41, 57, 65, 73, 97, 117))
    assert (vG, floor, vR) == (188, 164, 324) and tiers[0][1] == 24, (vG, floor, vR, tiers)
    print(f"(4) level 64, nine points: 126 committees, 24 cheapest, v(G) = 188 = floor + 24, remainder 324")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
