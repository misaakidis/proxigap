"""o026xd: the parametric form of the safety statement in beta = g b (constraint bits per spin) (notes/STARK_SAFETY_20261024.md 7-8).

Parameters: field bits b, gap g = 1 - rho - delta (odd conditions per spin m/d = g), domain N, level dimension d = N_v/2, security lambda.
  beta = g b,  kappa = beta / log2 3.
Claims [P] for the formulas, [D] for the uSVP costs:
  1. Heights prove the odd sector empty at level d iff d < 2^(2 beta); the slack at level d is d (log2(d)/2 - beta) bits; a level is a knife edge
     iff 0 <= slack <= about 13 bits (the cofactor is then a power of (1 - zeta), decided by the class-group lift); the full proof needs
     beta >= (1/2) log2(N/2), i.e. b >= log2(N/2)/(2g)  (992 bits at g = 1/64, N = 2^32).
  2. The hard odd phase is beta > log2 3 (b > 101.4 at g = 1/64); below it the odd-sector reduction is not sharp (small base fields).
  3. Exploit cost at the first open level d_1 = 2^(floor(2 beta) + 1) with the lightest accident s = 2^(2 beta): beta = 4.5 -> 2^133 (d_1 = 1024),
     beta = 5 -> 2^273 (d_1 = 2048); at BLS (beta = 3.98, d_1 = 256 is the knife edge, 512 the first open) 2^65 with s = 251.
     [X] 9.23 quoted 2^119 and 2^229 at 288 and 320 bits using s = 251; with the correct floor 2^(2 beta) they are 2^133 and 2^273.
  4. Frontier gap g* = c*/(2(b - lambda)) with c* = 3.96, lambda = 128: beta* = 3.98, 3.30, 2.64, 2.26 at b = 255, 320, 512, 1024 -> c*/2 = 1.98:
     designs at the frontier stay at kappa ~ 1.25-2.5 for every field size; protection is bought with beta, not with b.
  5. At BLS12-381 the gap g = 1/32 gives beta = 7.96: heights prove conductors <= 2^16 and the first open level (d = 65536) is beyond estimate.

Runtime: about 2 s.
"""
import math

L3 = math.log2(3)
LOG2R = 254.857


def delta(b):
    return (b / (2 * math.pi * math.e) * (math.pi * b) ** (1 / b)) ** (1 / (2 * (b - 1)))


def ok(b, d, beta_bits, s):
    return math.sqrt(s) * math.sqrt(b / d) <= delta(b) ** (2 * b - d - 1) * 2 ** beta_bits


def usvp_beta(d, beta_bits, s):
    lo, hi = 50, d
    if d <= 60 or not ok(hi, d, beta_bits, s):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid, d, beta_bits, s):
            hi = mid
        else:
            lo = mid + 1
    return lo


def main():
    # 1. heights edge, knife edge, full proof
    beta = LOG2R / 64
    assert 128 < 2 ** (2 * beta) < 256 and abs(256 * (4 - beta) - 4.6) < 0.2          # BLS: d = 256 is a knife edge (4.6 bits of slack)
    assert 512 * (4.5 - beta) > 200                                                   # d = 512 is open
    assert 31 / (2 / 64) == 992 and abs(31 / (2 / 32) - 496) < 1e-9
    # 2. hard odd phase
    assert beta > L3 and (1 / 64) * 64 < L3 and abs(L3 / (1 / 64) - 101.4) < 0.05
    # 3. exploit cost at the first open level with the lightest accident 2^(2 beta)
    for bb, d1, cost in ((4.5, 1024, 133), (5.0, 2048, 273)):
        assert 2 ** (math.floor(2 * bb) + 1) == d1
        assert abs(0.292 * usvp_beta(d1, bb, 2 ** (2 * bb)) - cost) <= 2
    assert abs(0.292 * usvp_beta(512, beta, 251) - 65) <= 2                           # BLS first open level (conductor 1024)
    # 4. frontier
    for b, bstar in ((255, 3.98), (320, 3.30), (512, 2.64), (1024, 2.26)):
        g = 3.96 / (2 * (b - 128))
        assert abs(g * b - bstar) < 0.02, (b, g * b)
    # 5. g = 1/32 at BLS
    assert 2 ** (2 * LOG2R / 32) > 32768 and 2 ** (2 * LOG2R / 32) < 65536
    print("beta(BLS) = %.2f; knife edge d = 256 (slack 4.6 bits); first open d = 512: 2^65; beta = 4.5 -> 2^133; beta = 5 -> 2^273" % beta)
    print("frontier beta* -> c*/2 = 1.98 as b grows; g = 1/32 at 255 bits: proved to conductor 2^16, protected above")
    print("o026xd: parametric safety formulas verified")


if __name__ == "__main__":
    main()
