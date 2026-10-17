"""o026tc -- the entropy profile of the first turn by layer (framework section 365).
On the unsigned configurations of o026ta (multisets of Z/h, size h - 1, multiplicities at most two; 1016 at h = 8, 4969152 at h = 16),
for each layer j the Shannon entropy H_1, the collision entropy H_2 = -log2 sum P^2 (the clumping factor of section 354 is 2^(image bits - H_2))
and the min-entropy H_inf = -log2 max P of the first turn of e_j, in bits, against the image bound h - d(j) of sections 362-363.

Claims.
  (1) [T] at h = 16 the entropies are maximal at the odd layers with few trailing ones and minimal at the 2-power layers and the top:
          H_1(e_8) = 7.2 against an image of 8 bits (H_inf = 4.3), H_1(e_15) = 4.0 = log2 16 exactly (equidistributed product),
          H_1(e_1) = 13.8 against 15 (H_inf = 9.6), H_1(e_4) = H_1(e_12) = 11.6 against 12, H_1(e_7) = 10.2 against 11, H_1(e_5) = 14.8 against 15.
  (2) [T] the Shannon deficit, image bits minus H_1, is at most 1.3 bits at every layer at h = 16 (0.6 at h = 8), while the min-entropy deficit
          reaches 5.4 bits (e_1) and 3.7 (e_8): every layer is nearly uniform in the Shannon sense on its image and far from it in the
          min-entropy sense; the temperature of a layer is its image, h - d(j), the shell law, and its cold spots are the concentrated fibres.
  (3) [T] the mutual information between e_a and e_8 at h = 16 is 2.6, 3.1, 4.1, 4.3, 3.0, 3.6, 6.6 bits for a = 1 .. 7 (0 for the constant e_0):
          largest for the neighbour e_7 and next for e_4; the middle record is shared heat of every half-period pair (section 363.4).
Runtime: about 30 s.
"""
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026ta_first_turn_images import census  # noqa: E402


def entropies(col):
    _, cnt = np.unique(col, return_counts=True)
    P = cnt / cnt.sum()
    return -np.sum(P * np.log2(P)), -np.log2(np.sum(P * P)), -np.log2(P.max())


def run():
    t0 = time.time()
    out = {}
    for h in (8, 16):
        E = census(h)
        rows = []
        for j in range(h):
            if j == 0:
                d = h
            elif j % 2 == 0:
                d = 1 << ((j & -j).bit_length() - 1)
            else:
                b = ((j + 1) & -(j + 1)).bit_length() - 1
                d = (1 << b) - b
            H1, H2, Hi = entropies(E[:, j])
            rows.append((j, h - d, H1, H2, Hi))
        pairs = []
        if h == 16:
            for a in range(8):
                joint = E[:, a].astype(np.int64) * (1 << 16) + E[:, a + 8].astype(np.int64)
                Hj = entropies(joint)[0]
                pairs.append(rows[a][2] + rows[8][2] - Hj)
        out[h] = (rows, pairs)
        print(f"h = {h}: layer (image bits, H1, H2, Hinf): " + "; ".join(f"e_{j}: ({ib}, {H1:.1f}, {H2:.1f}, {Hi:.1f})" for j, ib, H1, H2, Hi in rows))
        if pairs:
            print("  mutual information of the half-period pairs (e_a, e_8): " + " ".join(f"{I:.1f}" for I in pairs))
    r16 = {j: (ib, H1, H2, Hi) for j, ib, H1, H2, Hi in out[16][0]}
    assert abs(r16[8][1] - 7.2) < 0.1 and abs(r16[8][3] - 4.3) < 0.1 and abs(r16[15][1] - 4.0) < 1e-6 and abs(r16[1][1] - 13.8) < 0.1 and abs(r16[1][3] - 9.6) < 0.1
    assert abs(r16[4][1] - 11.6) < 0.1 and abs(r16[12][1] - 11.6) < 0.1 and abs(r16[7][1] - 10.2) < 0.1 and abs(r16[5][1] - 14.8) < 0.1  # (1)
    assert max(ib - H1 for j, ib, H1, H2, Hi in out[16][0]) < 1.3 and max(ib - H1 for j, ib, H1, H2, Hi in out[8][0]) < 0.6  # (2)
    assert abs(r16[1][0] - r16[1][3] - 5.4) < 0.1 and abs(r16[8][0] - r16[8][3] - 3.7) < 0.1
    I = out[16][1]
    assert [round(x, 1) for x in I] == [0.0, 2.6, 3.1, 4.1, 4.3, 3.0, 3.6, 6.6]  # (3)
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
