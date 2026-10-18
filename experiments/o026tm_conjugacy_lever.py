"""o026tm -- the conjugacy lever: where the norm bound closes every level of the coordinate line's mod-p content (framework section 385).
O026 section 125 reduces the mod-p content of the coordinate line at rung a (window e_1 = ... = e_(a-1) = 0) to one statement per level
k < s = ceil(log2 a): (TIV^(k)) no nonzero ternary vector on Z/(N_k/2) lies in the intersection of the K_k = floor(h_k/2) conjugate primes
P_j = (p, zeta_(N_k) - g^j), j odd <= 2K_k - 1, of Z[zeta_(N_k)], with N_k = n/2^k, h_0 = a, h_(k+1) = ceil(h_k/2).  The odd power sums of a
pair-free defect are Galois conjugates of the first one, so "many window equations at one prime" become "one element in many primes".

Claims.
  (1) [P] multi-place norm bound: a nonzero alpha in the intersection of K distinct degree-one primes of Z[zeta_N] (phi = N/2) has
          coefficient norm ||a||_2^2 >= p^(2K/phi) (Parseval on the canonical embedding, AM-GM, N(alpha) divisible by p^K); [T] checked by
          exhaustive enumeration of ternary vectors at N = 16 (all 6560) and at N = 32 (weight <= 5) for several p and K.
  (2) [P] TIV^(k) holds for every k < s as soon as p^(2 K_k / phi_k) > phi_k at every level (the maximal weight of a ternary vector is phi_k);
          then the F_p-pierced family of the coordinate line equals its C-family (section 125(c)), the C-family is the periodic staircase
          (section 125(b)), and the coordinate line is safe at rung a at that prime.  The certified rungs form an up-set from a threshold
          a_cert(p), computed here exactly: BN254 scalar 39282, BLS12-381 scalar 39088, Goldilocks 155650, BabyBear 322306 (about 2^15.26,
          2^15.25, 2^17.25, 2^18.30), so at rate 1/2 the coordinate line is safe at every delta <= 0.4625 (BN254), 0.4627 (BLS12-381), 0.3516
          (Goldilocks), 0.1926 (BabyBear), against Johnson 0.2929 and the answer point 0.4922: beyond Johnson for the 256-bit and 64-bit fields,
          2.26 brackets above the answer rung 8193 at the 256-bit fields.
  (3) [T] at the answer rung 8193 the floor is about 16 (weight) at the levels k <= 12 and those are uncertified, the last one being O3 at
          conductor 256 (one prime, 128 classes); the level k = 13 at conductor 128 is closed (section 368).  At rung 16385 the floor is
          about 249 and the levels k <= 11 are uncertified, k = 11 by a hair (floor 249 against 256 classes): the band between 8193 and
          a_cert is where the lever does not reach.
Runtime: about 30 s.
"""
import itertools
import math
import time

N_DOMAIN = 2**20
FIELDS = {
    "BN254 scalar": 21888242871839275222246405745257275088548364400416034343698204186575808495617,
    "BLS12-381 scalar": 52435875175126190479447740508185965837690552500527637822603658699938581184513,
    "Goldilocks": 2**64 - 2**32 + 1,
    "BabyBear": 2**31 - 2**27 + 1,
}


def prim_root(p, order):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // order, p)
        if pow(r, order // 2, p) != 1:
            return r


def min_weight_in_intersection(N, p, K, max_weight=None):
    """smallest weight of a nonzero ternary vector on Z/(N/2) with sum v_x g^(jx) = 0 mod p for all odd j <= 2K-1."""
    phi = N // 2
    g = prim_root(p, N)
    rows = [[pow(g, j * x, p) for x in range(phi)] for j in range(1, 2 * K, 2)]
    best = None
    weights = range(1, (max_weight or phi) + 1)
    for w in weights:
        for supp in itertools.combinations(range(phi), w):
            for signs in itertools.product((1, -1), repeat=w - 1):
                sg = (1,) + signs
                if all(sum(s * row[x] for s, x in zip(sg, supp)) % p == 0 for row in rows):
                    return w
    return best


def certified(a, logp, n=N_DOMAIN):
    """all levels k < ceil(log2 a) satisfy p^(2K/phi) > phi; returns (ok, list of failing levels)."""
    h, k, fails = a, 0, []
    s = (a - 1).bit_length()
    while k < s:
        K = h // 2
        phi = n >> (k + 1)
        if not (K >= 1 and 2 * K * logp > phi * math.log2(phi)):
            fails.append(k)
        h = (h + 1) // 2
        k += 1
    return not fails, fails


def run():
    t0 = time.time()
    # (1) exhaustive checks of the multi-place norm bound
    checks = 0
    for p in (17, 97, 113, 193, 241, 257, 337, 353):
        for K in (1, 2, 3, 4):
            w = min_weight_in_intersection(16, p, K)
            floor = p ** (2 * K / 8)
            assert w is None or w >= floor - 1e-9, (16, p, K, w, floor)
            checks += 1
    for p in (97, 193, 449, 577):
        for K in (1, 2):
            w = min_weight_in_intersection(32, p, K, max_weight=5)
            floor = p ** (2 * K / 16)
            assert w is None or w >= floor - 1e-9, (32, p, K, w, floor)
            checks += 1
    # (2) thresholds
    out = {}
    for name, p in FIELDS.items():
        logp = math.log2(p)
        top = N_DOMAIN // 2
        a = top
        while a >= 2 and certified(a, logp)[0]:
            a -= 1
        a_cert = a + 1
        out[name] = (a_cert, logp)
    assert out["BN254 scalar"][0] == 39282 and out["BLS12-381 scalar"][0] == 39088, out
    assert out["Goldilocks"][0] == 155650 and out["BabyBear"][0] == 322306, out
    # (3) the band
    logp = math.log2(FIELDS["BLS12-381 scalar"])
    _, f8193 = certified(8193, logp)
    _, f16385 = certified(16385, logp)
    assert f8193 == list(range(0, 13)) and f16385 == list(range(0, 12)), (f8193, f16385)
    johnson = 1 - math.sqrt(0.5)
    print(f"multi-place norm bound confirmed on {checks} exhaustive cases; thresholds a_cert and delta' at rate 1/2 (Johnson {johnson:.4f}, answer 0.4922):")
    for name, (a_cert, lp) in out.items():
        print(f"  {name} (log2 p = {lp:.2f}): a_cert = {a_cert} = 2^{math.log2(a_cert):.2f}, delta' = {0.5 - a_cert / N_DOMAIN:.4f}")
    print(f"uncertified levels at rung 8193: k = {f8193}; at rung 16385: k = {f16385}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
