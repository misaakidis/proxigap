"""The zeroth Fourier coefficient as a refutation, against the KKH construction.

`Proxigap/Domain/FirstMoment.lean` proves

    M * q^n  <  q^k * C(n,r) * (q-1)^r     ==>   radius r/n is inadmissible

for any M >= eps*|F|.  Taking logs with q = 2^Q, M = 2^(Q-128), and writing
r = n - k - t, the condition is exactly

    log2 C(n, k+t)  >  (Q - 128) + Q*t        (*)

so the first moment refutes every radius above (1-rho) - t_max/n, where t_max is
the largest t satisfying (*).  Asymptotically t/n -> 1/Q = 1/log2|F|.

`Tower.isDeltaStarGrid_lt_coset_of_eq` (KKH coset family) refutes above
(1-rho) - (c-1)/n whenever the family C(u-1, k/c) exceeds eps*|F|, with
u = n/c.  Asymptotically (c-1)/n -> 1/log2(eps*|F|) = 1/(Q-128).

The first moment is QUANTIZATION-FREE; the KKH family is not, because on a
smooth domain the block count u = n/c must be a power of two.  That is what
decides which wins.
"""
from math import lgamma, comb, log2

LOG2E = 1.4426950408889634

def lg_choose(n, k):
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E

# exact cross-check of the log approximation
for n, k in [(131, 65), (256, 128), (1000, 500)]:
    assert abs(lg_choose(n, k) - log2(comb(n, k))) < 1e-6

def first_moment_t(n, k, Q, eps_exp=128):
    """largest t with log2 C(n,k+t) > (Q-eps_exp) + Q*t;  None if t=0 fails."""
    best = None
    t = 0
    while k + t <= n:
        if lg_choose(n, k + t) > (Q - eps_exp) + Q * t:
            best = t
            t += 1
        else:
            break
    return best

def kkh_u_min(rho_num, rho_den, Q, eps_exp=128):
    """smallest block count u with C(u-1, u*rho) > eps*|F| = 2^(Q-eps_exp)."""
    budget = Q - eps_exp
    u = 2
    while u < 100000:
        t = u * rho_num // rho_den
        if t >= 1 and lg_choose(u - 1, t) > budget:
            return u
        u += 1
    return None

print("=== the constant Tower.lean's corollary quotes, checked ===")
for Q in (256, 320, 512):
    u = kkh_u_min(1, 2, Q)
    print(f"  |F| = 2^{Q}:  eps*|F| = 2^{Q-128};  smallest block count u with "
          f"C(u-1, u/2) > 2^{Q-128} is u = {u}")
    print(f"      -> KKH gain (c-1)/n up to ~1/{u} = {1/u:.5f}"
          f"   (asymptote 1/(Q-128) = {1/(Q-128):.5f})")
print("  BUT on a smooth domain n = 2^v the block count u = n/c is a POWER OF TWO,")
print("  so u >= 133 really means u >= 256 -- which is exactly what Tower.lean quotes.")
print("  The KKH gain is therefore 1/256 at Q = 256, not 1/133.")

print()
print("=== first-moment refutation vs KKH, rho = 1/2, |F| = 2^256 ===")
Q = 256
umin = kkh_u_min(1, 2, Q)
print(f"{'n':>8} {'t_fm':>6} {'fm gain':>10} {'fm δ<':>9} {'KKH gain':>10} {'KKH δ<':>9}"
      f"  {'ratio':>7}")
for v in range(7, 21):
    n = 2 ** v
    k = n // 2
    t = first_moment_t(n, k, Q)
    if t is None:
        print(f"{n:>8} {'--':>6}  (first moment refutes nothing at or below capacity)")
        continue
    fm_gain = t / n
    # KKH: c must divide n, u = n/c >= umin, and k = t*c needs c | k
    c_best = max((c for c in range(1, n + 1)
                  if n % c == 0 and k % c == 0 and n // c >= umin), default=1)
    kkh_gain = (c_best - 1) / n
    ratio = fm_gain / kkh_gain if kkh_gain > 0 else float("nan")
    print(f"{n:>8} {t:>6} {fm_gain:>10.6f} {0.5-fm_gain:>9.6f} "
          f"{kkh_gain:>10.6f} {0.5-kkh_gain:>9.6f}  {ratio:>7.4f}")
print(f"  first-moment gain -> 1/{Q} = {1/Q:.6f} (quantization-free).")
print(f"  KKH gain would tend to 1/{Q-128} = {1/(Q-128):.6f} but the block count")
print(f"  must be a power of two, which rounds it to 1/256 -- the two COINCIDE.")

print()
print("=== the ratio as the field grows (rho = 1/2, n = 2^16) ===")
n, k = 2 ** 16, 2 ** 15
print(f"{'log2|F|':>9} {'fm gain':>10} {'KKH gain':>10} {'ratio':>8} {'(Q-128)/Q':>11}")
for Q in (192, 256, 384, 512, 1024, 4096):
    t = first_moment_t(n, k, Q)
    umin = kkh_u_min(1, 2, Q)
    c_best = max((c for c in range(1, n + 1)
                  if n % c == 0 and k % c == 0 and n // c >= umin), default=1)
    fm, kk = t / n, (c_best - 1) / n
    print(f"{Q:>9} {fm:>10.6f} {kk:>10.6f} {fm/kk:>8.4f} {(Q-128)/Q:>11.4f}")

print()
print("=== so where does delta*_C actually sit? (rho = 1/2, |F| = 2^256) ===")
print("   proven lower bound  = packing reach (experiments/capacity_reach.py)")
print("   proven upper bound  = min(first moment, KKH)")
for n in (128, 256, 1024, 2 ** 20):
    k = n // 2
    t = first_moment_t(n, k, 256)
    umin = kkh_u_min(1, 2, 256)
    c_best = max((c for c in range(1, n + 1)
                  if n % c == 0 and k % c == 0 and n // c >= umin), default=1)
    if t is None:
        print(f"   n = {n:>8}:  delta*_C  =  0.500000 EXACTLY "
              f"(capacity; PerCode.isDeltaStarGrid_eq_capacity)")
        continue
    up = 0.5 - max(t / n, (c_best - 1) / n)
    print(f"   n = {n:>8}:  delta*_C  <  {up:.6f}   (capacity 0.5, Johnson 0.2929)")
