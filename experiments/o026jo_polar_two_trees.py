"""o026jo -- the polar form of the chords: difference tree times sum tree, the orientation tie as the half-turn bit of the sum angles,
and the tie chain at level 128 (framework section 125).

Claims.
  (1) [P] prosthaphaeresis: eta_i - eta_j = (x_i - x_j)(1 - 1/(x_i x_j)) = -4 sin((th_i + th_j)/2) sin((th_i - th_j)/2), hence
          v(eta_i - eta_j) = 2^v2(k_i - k_j) + 2^v2(k_i + k_j) (difference tree plus sum tree; the sum tree is 2 for chiral points), and the
          sum chord's unit deviation (1 - x^-(k_i + k_j)) - (1 - zeta^2) has depth 2^v2(k_i + k_j + 2), the sum tree proper (zero exactly
          when k_i + k_j = -2 mod 2n).  200 random chiral pairs at level 64.
  (2) [P] complementarity at the first level: for chiral points, v2(k_i + k_j + 2) >= 3 iff the two points differ mod 8 iff v2(k_i - k_j) = 2.
  (3) [T] the orientation tie of section 110 is the half-turn bit of the sum angles: on the orbit class set (1, 5, 9, 17, 33, 37, 49), over all
          128 lifts, the certificate ties (excess >= 76) exactly when the shifted sums k + k' + 2 of the two same-class quarter-turn pairs
          (1, 33) and (17, 49) have the same top bit mod 128, i.e. both combination tones are sine-type or both cosine-type: 64 and 64.
  (4) [T] tie chain at level 128 along a quarter-turn pair of two-pair seeds: no tie in 6 seeds, v(G) = min(v(h_0), n/2 + v(h_1)) in all,
          the gradient leading in 3 and the one-pair value in 3 (re-checked here on 3 seeds).
Runtime: about 12 s.
"""
import itertools
import random
import sys
import time
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def hs(C, ks, a, b):
    n, N2 = C.n, 2 * C.n
    vals = []
    for m in range(N2):
        kk = list(ks)
        kk[b] = (ks[a] + n + m) % N2
        vals.append(C.G(kk))
    cs = {}
    for e in range(-4, 5):
        s = [0] * n
        for m in range(N2):
            s = C.add(s, C.mul(C.mono((-m * e) % N2), vals[m]))
        cs[e] = [x // N2 for x in s]
    out = []
    for j in range(2):
        h = [0] * n
        for e in range(-4, 5):
            h = C.add(h, C.scal(comb(e + 4, j), cs[e]))
        out.append(h)
    return out


if __name__ == "__main__":
    t0 = time.time()
    n, N2 = 64, 128
    C = Cyc(n)
    random.seed(3)
    for _ in range(200):
        a, b = random.sample(range(1, N2, 4), 2)
        xa, xb, ia, ib = C.mono(a), C.mono(b), C.mono(-a), C.mono(-b)
        chord = C.sub(C.add(xa, ia), C.add(xb, ib))
        assert chord == C.mul(C.sub(xa, xb), C.sub(C.mono(0), C.mul(ia, ib)))
        assert C.val(chord) == 2 ** v2((a - b) % N2) + 2 ** v2((a + b) % N2) and 2 ** v2((a + b) % N2) == 2
        dev = C.sub(C.mono(2), C.mono(-(a + b)))
        assert (C.val(dev) is None and (a + b + 2) % N2 == 0) or C.val(dev) == 2 ** v2((a + b + 2) % N2), (a, b)
        assert (v2((a + b + 2) % N2 or N2) >= 3) == (a % 8 != b % 8) == (v2((a - b) % N2) == 2)
    print(f"(1)-(2) chord = difference chord x sum chord, depth = two trees, deviation 2^v2(k_i + k_j + 2), complementarity mod 8 [{time.time() - t0:.0f} s]")
    cs0 = [1, 5, 9, 17, 33, 37, 49]
    res = Counter()
    for lift in range(128):
        ks = [c + n * ((lift >> i) & 1) for i, c in enumerate(cs0)]
        tie = C.val(C.G(ks)) - (28 + n + 88) >= 76
        top = lambda i, j: ((ks[i] + ks[j] + 2) % N2) >= 64
        res[(tie, top(0, 4) == top(3, 6))] += 1
    assert res == {(True, True): 64, (False, False): 64}, res
    print(f"(3) orbit: tie iff the two same-class pairs' sum angles have the same half-turn bit, 64 + 64 [{time.time() - t0:.0f} s]")
    C128 = Cyc(128)
    random.seed(41)
    classes = list(range(1, 128, 4))
    seen = Counter()
    for trial in range(3):
        while True:
            base = random.sample([c for c in classes if c < 64], 2)
            pts = base + [b_ + 64 for b_ in base]
            others = random.sample([c for c in classes if c not in pts and (c + 64) % 128 not in pts], 3)
            cs_ = sorted(pts + others)
            if len(set(cs_)) == 7:
                break
        lift = random.randrange(128)
        ks = [c + 128 * ((lift >> i) & 1) for i, c in enumerate(cs_)]
        vG = C128.val(C128.G(ks))
        a, b = [(i, j) for i, j in itertools.combinations(range(7), 2) if (ks[j] - ks[i]) % 128 == 64][0]
        h = hs(C128, ks, a, b)
        v0, v1 = C128.val(h[0]), C128.val(h[1])
        assert v1 + 64 != v0 and vG == min(v0, v1 + 64), ("claim 4", ks, v0, v1, vG)
        seen["gradient leads" if v1 + 64 < v0 else "one-pair value leads"] += 1
    print(f"(4) level 128, three two-pair seeds: no tie, v(G) = min(v(h_0), n/2 + v(h_1)) {dict(seen)} [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
