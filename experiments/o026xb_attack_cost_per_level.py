"""o026xb: safety as a computational problem -- the cost of exploiting a failure of B, level by level
(notes/CONDITIONAL_THEOREM_20261022.md 9.23).

At level N_v = 2d the odd-sector lattice a_W in Z^d has determinant p^(d/64), so det^(1/d) = p^(1/32) = 249.7 at the prize prime at every level.
A bad odd part is a planted vector of norm^2 s in [251, d].  The 2016 unique-SVP estimate: BKZ-beta finds it iff
sqrt(s) sqrt(beta/d) <= delta_beta^(2 beta - d - 1) p^(1/32), with core-SVP cost 2^(0.292 beta) classical and 2^(0.265 beta) quantum.

Claims [D] (standard lattice-estimate heuristics; the asserts pin the numbers of the note):
  1. At b = 254.857 the minimal beta for the lightest / heaviest accident is 222 / 259 at d = 512 (2^65 / 2^76), 458 at d = 1024 (2^134),
     934 at d = 2048 (2^273): conductor 1024 is the one open level below 2^128; from 2048 on the attack exceeds 2^128 classically.
  2. The knife edge is d = 2^(b/32) (250 at BLS12-381); the first open level is conductor 2^(floor(b/32) + 2); its lightest-accident
     classical cost is 2^64 for b in [256, 288), 2^119 for [288, 320), 2^229 for [320, 352), 2^446 at 352.
  3. Certifying emptiness at d = 512 is exact-SVP-sized (about 2^150, 9.10) while finding a planted vector costs 2^65: breaking is cheaper
     than certifying by 85 bits.

Runtime: about 5 s.
"""
import math

LOG2R = 254.857


def delta(b):
    return (b / (2 * math.pi * math.e) * (math.pi * b) ** (1 / b)) ** (1 / (2 * (b - 1)))


def usvp_beta(d, log2p, s):
    for b in range(50, d + 1):
        if math.sqrt(s) * math.sqrt(b / d) <= delta(b) ** (2 * b - d - 1) * 2 ** (log2p / 64):
            return b
    return None


def main():
    assert abs(2 ** (LOG2R / 32) - 249.7) < 0.1
    for d, s, beta_ref in ((512, 251, 222), (512, 512, 259), (1024, 251, 458), (2048, 251, 934)):
        b = usvp_beta(d, LOG2R, s)
        assert abs(b - beta_ref) <= 3, (d, s, b)
    assert 0.292 * usvp_beta(512, LOG2R, 251) < 128 < 0.292 * usvp_beta(1024, LOG2R, 251)
    assert 0.265 * usvp_beta(1024, LOG2R, 251) < 128                      # quantum-marginal at 2048
    for log2p, cond, cost in ((256, 1024, 64), (288, 2048, 119), (320, 4096, 229), (352, 8192, 446)):
        d_first = 2 ** (math.floor(log2p / 32) + 1)
        assert 2 * d_first == cond
        assert abs(0.292 * usvp_beta(d_first, log2p, 251) - cost) <= 2, (log2p, 0.292 * usvp_beta(d_first, log2p, 251))
    assert 0.292 * 512 > 140 > 0.292 * usvp_beta(512, LOG2R, 251)         # certification (exact SVP in dim 512) versus attack
    rows = [(2 * d, d, round(0.292 * usvp_beta(d, LOG2R, 251)), round(0.265 * usvp_beta(d, LOG2R, 251))) for d in (256, 512, 1024, 2048)]
    print("BLS12-381, lightest accident: (conductor, d, classical bits, quantum bits):", rows)
    print("first open level by field size:", {b: 2 ** (math.floor(b / 32) + 2) for b in (256, 288, 320, 352)})
    print("o026xb: attack costs per level verified")


if __name__ == "__main__":
    main()
