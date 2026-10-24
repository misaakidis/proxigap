"""o026xo: the heights-proved FRI radius on the fields Ethereum's STARK stacks use (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md).

Rule ([P] in notes/CONDITIONAL_THEOREM_20261022.md 9.2 + 9.7, STARK safety note 2-3, 9): for RS on mu_n inside F_p, b = log2 p,
  delta_H = 1 - rho - log2(n/2)/(2b);
the per-round MCA error is <= 2^(1/g) n^tau / q_line (tube reduction, tau = 2), g = 1 - rho - delta; over the log2 n rounds the commit phase keeps
  ext*b - 1/g - tau*log2 n - log2 log2 n  bits.
The Johnson baseline is Plonky3's JohnsonBound, delta_J = 1 - sqrt(rho) - sqrt(rho)/20; queries t = ceil(128 / -log2(1 - delta)).

Claims asserted:
  1. delta_H > delta_J iff b > log2(n/2)/(2(sqrt(rho) - rho)): 45.9 bits at n = 2^20, rho = 1/2; 55.5 at 2^24.
  2. BabyBear (quintic) and KoalaBear (EF4): no gain at n = 2^20 and 2^24 for every prize rate; at n = 2^12 the radius gains but the commit
     phase fails 128 bits with tau = 2 (121 and 91 bits).
  3. Goldilocks (cubic): queries 205 vs 298 (rho 1/2), 97 vs 138 (1/4), 69 vs 90 (1/8) at n = 2^20; 230 vs 298 at 2^24; commit phase >= 133.8 bits.
  4. BLS12-381 Fr, BN254 Fr, Stark252 (ext 1): 143-147 queries vs 298 at rho = 1/2 for n = 2^20 .. 2^24; commit phase >= 176.5 bits.
  5. The 61-bit ethSTARK field with a quadratic extension gains in radius but its line field (122 bits) cannot meet 128 bits.

Runtime: under 1 s.
"""
import math

LAM = 128
FIELDS = {
    "babybear": (2**31 - 2**27 + 1, 27, 5),
    "koalabear": (2**31 - 2**24 + 1, 24, 4),
    "goldilocks": (2**64 - 2**32 + 1, 32, 3),
    "ethstark61": (2**61 + 20 * 2**32 + 1, 34, 2),
    "bn254": (21888242871839275222246405745257275088548364400416034343698204186575808495617, 28, 1),
    "stark252": (2**251 + 17 * 2**192 + 1, 192, 1),
    "bls12_381": (0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001, 32, 1),
}


def dJ(rho):
    return 1 - math.sqrt(rho) - math.sqrt(rho) / 20


def dH(b, logn, rho):
    return 1 - rho - (logn - 1) / (2 * b)


def q(delta):
    return math.ceil(LAM / -math.log2(1 - delta))


def commit(b, ext, logn, rho, tau=2.0):
    g = 1 - rho - dH(b, logn, rho)
    return ext * b - 1 / g - tau * logn - math.log2(logn)


def main():
    for name, (p, v2, ext) in FIELDS.items():
        assert (p - 1) % 2 ** v2 == 0 and ((p - 1) >> v2) % 2 == 1, name
    b = {k: math.log2(v[0]) for k, v in FIELDS.items()}
    # 1. threshold
    thr = lambda logn, rho: (logn - 1) / (2 * (math.sqrt(rho) - rho))
    assert abs(thr(20, 0.5) - 45.9) < 0.05 and abs(thr(24, 0.5) - 55.5) < 0.05
    # 2. 31-bit fields
    for f in ("babybear", "koalabear"):
        for logn in (20, 24):
            for rho in (1 / 2, 1 / 4, 1 / 8, 1 / 16):
                assert dH(b[f], logn, rho) < dJ(rho), (f, logn, rho)
    assert dH(b["babybear"], 12, 0.25) > dJ(0.25) and 120.5 < commit(b["babybear"], 5, 12, 0.25) < 121.5
    assert 90.5 < commit(b["koalabear"], 4, 12, 0.25) < 91.5
    # 3. Goldilocks cubic
    gl = b["goldilocks"]
    assert (q(dH(gl, 20, 1 / 2)), q(dJ(1 / 2))) == (205, 298)
    assert (q(dH(gl, 20, 1 / 4)), q(dJ(1 / 4))) == (97, 138)
    assert (q(dH(gl, 20, 1 / 8)), q(dJ(1 / 8))) == (69, 90)
    assert q(dH(gl, 24, 1 / 2)) == 230
    assert min(commit(gl, 3, logn, rho) for logn in (20, 24) for rho in (1 / 2, 1 / 4, 1 / 8)) > 133.8
    # 4. large fields
    for f in ("bn254", "stark252", "bls12_381"):
        for logn in (20, 24):
            assert 143 <= q(dH(b[f], logn, 0.5)) <= 147, (f, logn)
            assert commit(b[f], 1, logn, 0.5) > 176.5
    # 5. ethSTARK quadratic
    assert dH(b["ethstark61"], 20, 0.5) > dJ(0.5) and 2 * b["ethstark61"] < LAM
    print("Goldilocks cubic n=2^20: 205/97/69 queries vs Johnson 298/138/90 at rho 1/2, 1/4, 1/8; BLS/BN254/Stark252: 143-147 vs 298")
    print("BabyBear/KoalaBear: delta_H below Johnson at n = 2^20, 2^24 (no gain); threshold b > 45.9 bits at 2^20, 55.5 at 2^24")
    print("o026xo: proved FRI radius on Ethereum's fields verified")


if __name__ == "__main__":
    main()
