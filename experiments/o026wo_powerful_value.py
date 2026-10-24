"""o026wo: the powerful-value statement (PV) -- placement constants (notes/CONDITIONAL_THEOREM_20261022.md 9.10).

Setting.  K = Q(zeta_{2d}), a ternary element T of weight s, A(T) = s / N(T)^(2/d) its AM/GM ratio (AM over GM of
(|sigma T|^2)_sigma), the prize ratio m = h_o = d/64, p the BLS12-381 scalar prime (log2 p = 254.857).  (PV) at conductor 2d:
no pair-free ternary T lies in a_W = prod_{k in W} p_k with |W| = m.

Claims.
  1. [P] AM-GM floor.  Every nonzero alpha in a_W has coefficient norm^2 >= p^(2m/d) = p^(1/32) = 249.7 at every d; this excludes
     ternary vectors iff d < 249.7; the AM-GM gap sqrt(d/2 pi e) equals the ternary gap below the Gaussian heuristic,
     sqrt(2 pi e) p^(-1/32)^(-1) = 3.82, exactly at d = p^(1/32).  Asserted.
  2. [D] Extremality threshold.  A random +-1 polynomial has A -> e^gamma = 1.78; T in a_W forces A <= s/249.7; typical T satisfy it
     once d >= 1.78 * 249.7 = 445, i.e. from conductor 1024 on.  Asserted.
  3. [D] Sanov count of flat ternary vectors.  #{T of weight s : A(T) <= A} ~ C(d,s) 2^s exp(-(d/2) D(A)) to exponential order, with
     D(A) the relative entropy to Exp(1) of Gamma(y, y), ln y - psi(y) = ln A (mean 1 forced by Parseval), D(e^gamma) = 0.
     Asserted: at d = 256 the count of T flat enough for N(T) >= p^4 is < 1 for s <= 252 and > 1 for s >= 253; at d = 512 it is
     > 2^60 already at s = 251; at d = 1024 it crosses between s = 252 and 253.
  4. [D] Enumeration cost of the first open instance at r (d = 512, det = r^8, radius^2 = 512) in the GSA model with a BKZ-beta basis:
     max_k nodes = max_k (35/k)^(k/2) delta_beta^(k(d-k)): 2^715 (beta 70), 2^507 (120), 2^329 (200), 2^219 (300), 2^185 (350);
     no beta <= 800 brings the tree to 2^64.  Asserted.

Runtime: under 1 s.
"""
import math

G = 0.5772156649015329
LOG2R = 254.857


def digamma(y):
    s = 0.0
    while y < 8:
        s -= 1 / y
        y += 1
    return s + math.log(y) - 1 / (2 * y) - 1 / (12 * y * y) + 1 / (120 * y ** 4) - 1 / (252 * y ** 6)


def tilt(A):
    lnA = math.log(A)
    lo, hi = 1e-6, 1e9
    for _ in range(200):
        y = math.sqrt(lo * hi)
        if math.log(y) - digamma(y) > lnA:
            lo = y
        else:
            hi = y
    y = math.sqrt(lo * hi)
    return y, y * math.log(y) - y + 1 - math.lgamma(y) - (y - 1) * lnA


def log2_flat_count(d, s, floor):
    y, D = tilt(s / floor)
    return math.log2(math.comb(d, s)) + s - (d / 2) * D / math.log(2)


def delta(beta):
    return (beta / (2 * math.pi * math.e) * (math.pi * beta) ** (1 / beta)) ** (1 / (2 * (beta - 1)))


def log2_max_nodes(beta, d=512, logdet=8 * LOG2R, R2=512.0):
    ld = math.log2(delta(beta))
    best = -1e9
    for k in range(1, d + 1):
        lvol = (k / 2) * math.log2(math.pi * R2) - math.lgamma(k / 2 + 1) / math.log(2)
        sgs = k * logdet / d - ld * k * (d - k)       # sum of log2 of the last k Gram-Schmidt norms (GSA)
        best = max(best, lvol - sgs)
    return best


def main():
    floor = 2 ** (LOG2R / 32)
    # 1. AM-GM floor and the two gaps
    assert abs(floor - 249.7) < 0.1, floor
    gap_t = 1 / math.sqrt(2 * math.pi * math.e / floor)        # GH / ternary, in lambda
    assert abs(gap_t - 3.82) < 0.01, gap_t
    for d in (128, 256, 512, 1024, 2 ** 31):
        assert (floor > d) == (d < 249.7)
    assert abs(math.sqrt(249.7 / (2 * math.pi * math.e)) - gap_t) < 0.01   # the gaps cross at d = p^(1/32)
    # 2. extremality threshold
    y, D = tilt(math.exp(G))
    assert abs(y - 1) < 1e-3 and abs(D) < 1e-4, (y, D)
    thr = math.exp(G) * floor
    assert 440 < thr < 450, thr
    # 3. Sanov counts
    assert log2_flat_count(256, 252, floor) < 0 < log2_flat_count(256, 253, floor)
    assert log2_flat_count(256, 250, floor) < -200
    assert log2_flat_count(512, 251, floor) > 60
    assert log2_flat_count(1024, 252, floor) < 0 < log2_flat_count(1024, 253, floor)
    # 4. enumeration cost model
    nodes = {b: log2_max_nodes(b) for b in (70, 120, 200, 300, 350)}
    assert nodes[70] > 700 and nodes[120] > 500 and nodes[200] > 320 and nodes[300] > 210 and nodes[350] > 180, nodes
    assert all(log2_max_nodes(b) > 64 for b in range(50, 801, 50))
    print("floor p^(1/32) = %.1f, ternary gap GH/%.2f, typical T fail once d >= %.0f" % (floor, gap_t, thr))
    for d in (256, 512, 1024):
        print("d=%d:" % d, " ".join("s=%d:%+.0f" % (s, log2_flat_count(d, s, floor)) for s in (250, 251, 252, 253, 254, 255)))
    print("enumeration log2 nodes:", {b: round(v) for b, v in nodes.items()})
    print("o026wo: powerful-value placement constants verified")


if __name__ == "__main__":
    main()
