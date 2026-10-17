"""o026ta -- the first-turn images of the records on unsigned configurations (framework section 362).
Unsigned configurations of conductor 2h are the multisets M of Z/h of size h - 1 with multiplicities at most 2 (the exponents of a
pair-free-or-paired (h-1)-subset of mu_(2h) modulo the antipode); the first turn of the record e_j(M) lives in R = F_2[eps]/eps^h,
y = 1 + eps, and is e_j of the locator prod_{m in M} (1 + y^m X).  By the Lucas transform of the statistics (framework section 343.1,
size h - 1 = all ones) digit k of e_j(M) is sum over u subset of j, u <= k, of S_u^(k)(M), so for even j the digits 1 .. 2^v2(j) - 1
vanish identically and e_j(M) lies in 1 + eps^(2^v2(j)) R; the top record e_(h-1)(M) = y^(sum M) lies in the cyclic group <y> of order h.

Claims.
  (1) [P] for even j with 0 < j < h, e_j(M) is in 1 + eps^(2^v2(j)) R; e_(h-1)(M) is in <y>.
  (2) [T] at h = 8 (1016 configurations) and h = 16 (4969152 configurations) the image of e_j has exactly 2^(h - d(j)) elements with
          d(j) = 2^v2(j) for even j (the inclusion of (1) is an equality) and d(j) = 2^b - b for odd j with b trailing ones in binary
          (d = 1, 2, 5, 12 for b = 1, 2, 3, 4), the top j = h - 1 being the case b = log2 h with image h; d(0) = h.
  (3) [T] the fibres are not uniform: at h = 16 the most common value of e_8 (image 256) is taken by 1/19.8 of the configurations, of
          e_15 (image 16) by exactly 1/16, of e_1 (image 32768) by 1/772; the middle record is as coarse as the product.
  (4) [D] the coarse first-turn statistics of the unsigned configurations are the records at the 2-power layers, j with large v2(j),
          each blind to its first 2^v2(j) digits: the dual of the degenerate depth of a pencil (section 332), the layer's shell in the
          digit table of section 347.
Runtime: about 60 s (the h = 16 enumeration).
"""
import time

import numpy as np


def census(h):
    size, mask = h - 1, (1 << h) - 1

    def clmul_vec(A, c):
        r = np.zeros_like(A)
        for k in range(h):
            if (c >> k) & 1:
                r ^= (A << k) & mask
        return r

    def ypow(m):
        v = 1
        for b in range(h.bit_length()):
            if (m >> b) & 1:
                v = int(clmul_vec(np.array([v], dtype=np.uint32), 1 | (1 << (1 << b)))[0])
        return v

    Y = [ypow(m) for m in range(h)]
    states = {0: np.zeros((1, h), dtype=np.uint32)}
    states[0][0, 0] = 1
    for m in range(h):
        new = {}
        remaining = h - 1 - m
        for s, P in states.items():
            for c in (0, 1, 2):
                s2 = s + c
                if s2 > size or size - s2 > 2 * remaining:
                    continue
                Q = P
                for _ in range(c):
                    Q2 = Q.copy()
                    Q2[:, 1:] ^= clmul_vec(Q[:, :-1], Y[m])
                    Q = Q2
                new.setdefault(s2, []).append(Q)
        states = {s: np.concatenate(v, axis=0) for s, v in new.items()}
    return states[size]


def v2(j):
    return (j & -j).bit_length() - 1


def run():
    t0 = time.time()
    out = {}
    for h in (8, 16):
        E = census(h)
        n = E.shape[0]
        images, fibres = {}, {}
        for j in range(h):
            u, cnt = np.unique(E[:, j], return_counts=True)
            images[j] = len(u)
            fibres[j] = cnt.max() / n
            # (1): membership in 1 + eps^(2^v2(j)) R, i.e. digits 1..2^v2(j)-1 equal 0 and digit 0 equal 1
            if 0 < j < h and j % 2 == 0:
                low = (1 << (1 << v2(j))) - 1
                assert np.all((E[:, j] & low) == 1), (h, j)  # (1)
        for j in range(h):
            if j == 0:
                d = h
            elif j % 2 == 0:
                d = 2 ** v2(j)
            else:
                b = ((j + 1) & -(j + 1)).bit_length() - 1   # trailing ones of j
                d = 2 ** b - b
            assert images[j] == 2 ** (h - d), (h, j, images[j], 2 ** (h - d))  # (2)
        out[h] = (n, images, fibres)
    n16, _, f16 = out[16]
    assert n16 == 4969152 and abs(1 / f16[15] - 16.0) < 1e-9 and 19 < 1 / f16[8] < 21 and 700 < 1 / f16[1] < 850, (n16, f16[15], f16[8], f16[1])  # (3)
    for h in (8, 16):
        n, images, fibres = out[h]
        print(f"h = {h}: {n} configurations; images " + ", ".join(f"e_{j}:{images[j]}" for j in range(h)))
        print(f"        max fibres 1/" + ", 1/".join(f"{1/fibres[j]:.1f}" for j in range(h)))
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
