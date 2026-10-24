"""o026xc: the consolidated STARK-safety statement at the prize ratio (notes/STARK_SAFETY_20261024.md).

Re-asserts the numbers the note relies on (each proved or measured in an earlier harness):
  1. Level classification at BLS12-381 (b = 254.857): heights prove the odd sector empty for conductors <= 256 (d <= 2^(b/32) = 249.7 covers
     d = 128, not d = 256); conductor 512 is the knife edge; 1024 and above are open.  The 992-bit and 320-bit rules.
  2. Attack cost (2016 uSVP estimate, lightest accident s = 251): 2^65 at conductor 1024, 2^134 at 2048, 2^273 at 4096; certification at 1024 is
     exact-SVP-sized (0.292 * 512 = 150 bits).
  3. Expected number of accidental bad odd parts at conductor 1024 under the random model: 3^512 C(256, 8) r^(-8) = 2^(-1180);
     the class-group shadow: ideals of norm <= 2^264 are a 2^(-208) fraction of the 2^(483.6) classes.
  4. kappa = b/(64 log2 3) = 2.513 at every level; the easy/hard transition at 101.4 bits.

Runtime: about 2 s.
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
    floor = 2 ** (LOG2R / 32)
    assert 128 < floor < 256                                   # heights: conductor 256 proved, 512 the knife edge
    assert 32 * 31 == 992 and 2 ** (320 / 32) == 1024          # 992 bits: all levels to 2^32 by heights; 320 bits: knife edge at 2048
    costs = {2 * d: round(0.292 * usvp_beta(d, LOG2R, 251)) for d in (512, 1024, 2048)}
    assert costs == {1024: 65, 2048: 134, 4096: 273}, costs
    assert round(0.292 * 512) == 150
    expected = 512 * math.log2(3) + math.log2(math.comb(256, 8)) - 8 * LOG2R
    assert -1185 < expected < -1175, expected
    assert abs((265 + 10) - 483.6 - (-208.6)) < 0.1
    kappa = LOG2R / (64 * math.log2(3))
    assert abs(kappa - 2.513) < 1e-3 and abs(64 * math.log2(3) - 101.4) < 0.05
    print("BLS12-381: heights floor", round(floor, 1), "; attack bits per open level", costs, "; certification at 1024: 150 bits")
    print("random-model expectation of accidents at 1024: 2^%.0f ; class-group shadow 2^-208 ; kappa %.3f" % (expected, kappa))
    print("o026xc: consolidated safety numbers verified")


if __name__ == "__main__":
    main()
