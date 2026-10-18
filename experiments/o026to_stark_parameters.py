"""o026to -- what the answer point means for STARK parameters (framework section 387).
The attack family of O026 section 115 (two-term lines, certificates = subset sums e_1(Y) of roots of unity in the domain's field) pierces
every coset union of mu_M at every rung a in [M+1, 2M] with log2 census(M) = (n/2M) log2 3 - log2(n/M).  A proximity-gap instance with
challenge field F and commit-phase target 2^-lambda has budget 2^A, A = log2|F| - lambda; when the domain lies in a base field F_q of an
extension F, the certificates lie in F_q, so the number of distinct bad challenges is capped at q.  The answer rung is a* = 2 M_max + 1 with
M_max the largest 2-power M whose capped census exceeds the budget, and delta* = 1 - rho - a*/n.  Query counts use the query-phase error
(1 - delta)^q <= 2^-lambda.

Claims ([T] arithmetic on the stated model; the attack's distinctness is a theorem only for p > 2^249, section 351, and heuristic for the
small fields; rates 1/2, 1/4, 1/8, n = 2^20).
  (1) 256-bit prime fields (BLS12-381, BN254 scalar), lambda = 128: a* = 8193, delta* = 0.49219 / 0.74219 / 0.86719; queries at
          unique decoding / Johnson / delta* / capacity: rate 1/2: 309 / 256 / 131 / 128; rate 1/4: 189 / 128 / 66 / 64;
          rate 1/8: 155 / 86 / 44 / 43.
  (2) BabyBear quartic extension (|F| = 2^123.6), lambda = 100: a* = 32769, delta* = 0.46875 / 0.71875 / 0.84375; queries rate 1/2:
          241 / 200 / 110 / 100; rate 1/4: 148 / 100 / 55 / 50; rate 1/8: 121 / 67 / 38 / 34.  BabyBear quintic (2^154.5), lambda = 128,
          and Goldilocks quadratic (2^128), lambda = 100: also a* = 32769.  Goldilocks cubic (2^192), lambda = 128: borderline -- the base
          field exceeds the budget q^3/2^128 by the factor 2^128/q^2 = 1 + 2^-31, so the family attacks rung 16385 only if its certificates
          fill essentially the whole base field; in practice this family does not attack there.
  (3) the cost of the corrected threshold against the folklore capacity parameter: +3 queries (2.3%) at the 256-bit fields at rate 1/2,
          +10 (10%) at BabyBear quartic at rate 1/2; against proven Johnson, delta* would save 49% (256-bit) and 45% (BabyBear) of the
          queries at rate 1/2, if its safety half were proved.
Runtime: under a second.
"""
import math

N = 2**20
LOG3 = math.log2(3)
P = {"BabyBear": 2**31 - 2**27 + 1, "Goldilocks": 2**64 - 2**32 + 1,
     "BLS12-381": 52435875175126190479447740508185965837690552500527637822603658699938581184513,
     "BN254": 21888242871839275222246405745257275088548364400416034343698204186575808495617}


def census_bits(M, n=N):
    return (n / (2 * M)) * LOG3 - math.log2(n / M)


def answer_rung(log_F, lam, log_base, n=N):
    A = log_F - lam
    best = None
    s = 1
    while 2**s <= n // 2:
        M = 2**s
        if min(census_bits(M, n), log_base) > A:
            best = M
        s += 1
    return None if best is None else 2 * best + 1


def queries(delta, lam):
    return math.ceil(lam / -math.log2(1 - delta) - 1e-9)


def run():
    lb = {k: math.log2(v) for k, v in P.items()}
    settings = {
        "BLS12-381": (lb["BLS12-381"], 128, lb["BLS12-381"]),
        "BN254": (lb["BN254"], 128, lb["BN254"]),
        "BabyBear^4": (4 * lb["BabyBear"], 100, lb["BabyBear"]),
        "BabyBear^5": (5 * lb["BabyBear"], 128, lb["BabyBear"]),
        "Goldilocks^2": (2 * lb["Goldilocks"], 100, lb["Goldilocks"]),
        "Goldilocks^3": (3 * lb["Goldilocks"], 128, lb["Goldilocks"]),
    }
    rungs = {k: answer_rung(*v) for k, v in settings.items()}
    assert rungs == {"BLS12-381": 8193, "BN254": 8193, "BabyBear^4": 32769, "BabyBear^5": 32769, "Goldilocks^2": 32769, "Goldilocks^3": 16385}, rungs
    table = {}
    for name in ("BLS12-381", "BabyBear^4"):
        lam = settings[name][1]
        for rho in (0.5, 0.25, 0.125):
            ud, jo, ds, cap = (1 - rho) / 2, 1 - math.sqrt(rho), 1 - rho - rungs[name] / N, 1 - rho
            table[(name, rho)] = (round(ds, 5), [queries(d, lam) for d in (ud, jo, ds, cap)])
    assert table[("BLS12-381", 0.5)] == (0.49219, [309, 256, 131, 128])
    assert table[("BLS12-381", 0.25)] == (0.74219, [189, 128, 66, 64])
    assert table[("BLS12-381", 0.125)] == (0.86719, [155, 86, 44, 43])
    assert table[("BabyBear^4", 0.5)] == (0.46875, [241, 200, 110, 100])
    assert table[("BabyBear^4", 0.25)] == (0.71875, [148, 100, 55, 50])
    assert table[("BabyBear^4", 0.125)] == (0.84375, [121, 67, 38, 34])
    print("answer rungs:", rungs)
    for (name, rho), (ds, q) in table.items():
        print(f"  {name} rate {rho}: delta* = {ds}; queries UD / Johnson / delta* / capacity = {q}")
    print("The prize is not proved.")


if __name__ == "__main__":
    run()
