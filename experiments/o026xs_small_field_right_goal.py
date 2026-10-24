"""o026xs: the right goal for small-field STARKs (31-bit domain field, extension challenges) (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 5).

Two field sizes: b_dom (the prime holding the 2-power domain; it prices accidents) and b_line = e * b_dom (the challenge field; its slack
e*b_dom - lambda prices how many bad challenges a line may have). rho = 1/2, n = 2^20, lambda = 128 unless stated.

Claims:
  1. [D] "Few accidents" buys nothing: the gas edge (random count C(n,(1-delta)n)/p^(gn) = 2^slack) and the zero-accident edge (= 1) differ by
     less than 1e-6 in delta for BabyBear quintic, Goldilocks cubic and BLS12-381.
  2. [P]/[D] Crystal versus gas at extension budgets: KoalaBear EF5 proved attack delta* <= 0.463, conjectured frontier 0.427 (c* = 3.96), gas edge
     0.468; Goldilocks cubic 0.484 / 0.469 / gas 0.484; the crystal (set by the line field) binds before the gas (set by the domain field).
  3. [D] At the conjectured frontier the arithmetic is in the hard phase near the transition: kappa = 1.46 (BabyBear quintic), 1.43 (KoalaBear EF5),
     1.25 (Goldilocks cubic), against 2.51 at the prize.
  4. [P] for the heights part, [D] for the lattice costs: proved-or-protected radius delta = 1 - rho - 4.5/b_dom (heights for levels d <= 512,
     planted-uSVP cost >= 2^133 from d = 1024; the lightest-accident cost does not depend on beta) beats Johnson iff b_dom > 4.5/(sqrt(rho) - rho)
     = 21.7 bits (rho = 1/2), for every n: 31-bit fields reach 0.354 (BabyBear) / 0.355 (KoalaBear), 203 queries against 298 (Plonky3 Johnson);
     Goldilocks 0.430, 158 queries.
  5. [D] Its commit phase needs 1/g + log2(1/g) + tau*log2 n + log2 log2 n bits of slack at g = 4.5/b: 14.0 bits on 31-bit fields with tau = 0,
     34.0 with tau = 1: quintic extensions (slack 26-27) work only with a lossless line-to-set reduction (tau = 0); sextic works up to tau = 2.

Runtime: under 1 s.
"""
import math

LAM, LOGN = 128, 20
N = 2 ** LOGN
L3 = math.log2(3)


def H(x):
    return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def gas_gap(b, slack, rho=0.5):
    lo, hi = 1e-9, 0.5
    for _ in range(200):
        g = (lo + hi) / 2
        if N * (H(rho + g) - g * b) > slack:
            lo = g
        else:
            hi = g
    return hi


def q(d):
    return math.ceil(LAM / -math.log2(1 - d))


def main():
    cfg = {"babybear5": (30.9, 5), "koalabear5": (31.0, 5), "goldilocks3": (64.0, 3), "bls": (254.857, 1)}
    # 1. few accidents buys nothing
    for k in ("babybear5", "goldilocks3", "bls"):
        b, e = cfg[k]
        assert abs(gas_gap(b, e * b - LAM) - gas_gap(b, 0)) < 1e-6, k
    # 2. crystal vs gas
    b, e = cfg["koalabear5"]
    s = e * b - LAM
    assert abs((0.5 - H(0.5) / s) - 0.463) < 1e-3 and abs((0.5 - 3.96 / (2 * s)) - 0.4267) < 1e-3
    assert abs((0.5 - gas_gap(b, s)) - 0.468) < 1e-3
    b, e = cfg["goldilocks3"]
    s = e * b - LAM
    assert abs((0.5 - 1 / s) - 0.4844) < 1e-3 and abs((0.5 - 3.96 / (2 * s)) - 0.4691) < 1e-3
    assert abs((0.5 - gas_gap(b, s)) - 0.4844) < 1e-3
    # 3. kappa at the conjectured frontier
    kap = {k: (3.96 / (2 * (e * b - LAM))) * b / L3 for k, (b, e) in cfg.items()}
    assert abs(kap["babybear5"] - 1.46) < 0.01 and abs(kap["koalabear5"] - 1.43) < 0.01
    assert abs(kap["goldilocks3"] - 1.25) < 0.01 and abs(kap["bls"] - 2.51) < 0.01
    # 4. proved-or-protected radius
    assert abs(4.5 / (math.sqrt(0.5) - 0.5) - 21.7) < 0.05
    pj = 1 - math.sqrt(0.5) - math.sqrt(0.5) / 20
    for k, val, qq in (("babybear5", 0.354, 203), ("koalabear5", 0.355, 203), ("goldilocks3", 0.430, 158)):
        d = 0.5 - 4.5 / cfg[k][0]
        assert abs(d - val) < 1e-3 and q(d) == qq and d > 1 - math.sqrt(0.5), k
    assert q(pj) == 298
    # 5. commit-phase slack at g = 4.5/b
    need = lambda b, tau: b / 4.5 + math.log2(b / 4.5) + tau * LOGN + math.log2(LOGN)
    assert abs(need(31.0, 0) - 14.0) < 0.1 and abs(need(31.0, 1) - 34.0) < 0.1
    assert need(30.9, 0) <= 5 * 30.9 - LAM < need(30.9, 1)
    assert need(30.9, 2) <= 6 * 30.9 - LAM
    print("few accidents: < 1e-6 in delta; KoalaBear EF5: attack 0.463, conjectured 0.427, gas 0.468; kappa at frontier 1.43-1.46 (31-bit), 1.25 (Goldilocks)")
    print("proved-or-protected delta = 1 - rho - 4.5/b: 0.354 on 31-bit fields (203 vs 298 queries), 0.430 on Goldilocks; quintic needs tau = 0")
    print("o026xs: small-field right goal verified")


if __name__ == "__main__":
    main()
