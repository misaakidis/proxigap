"""How far the ball test function is from the Delsarte floor.

`Proxigap/Domain/Delsarte.lean` proves two things about the test-function method
with an autocorrelation `g = h * h~`:

    delsarte_le               max_f |Lambda(C,delta,f)|  <=  sum_{e in C} g(e)
    average_le_sum_autocorr   sum_{e in C} g(e)  >=  |C| * V(delta) / q^n

The second is the FLOOR: the method can never certify below the average list
size, which is exactly what FirstMoment.lean already refutes with.  This script
measures the gap between the floor and the only test function available without
Krawtchouk machinery: a scaled ball indicator.

    h = lambda * 1_{B_s},  s = r/2
    g(u) = lambda^2 * |B_s ∩ (B_s - u)|
    constraint g(u) >= 1 for wt(u) <= r  =>  lambda^2 = 1 / m_r,
        m_r = min overlap = C(2s, s)  (attained at wt(u) = 2s)
    bound = sum_{e in C} g(e)  >=  g(0) = V_s / m_r        (the e = 0 term alone)

All in log2.  V_j = sum_{i<=j} C(n,i)(q-1)^i, dominated by its last term.
"""
from math import lgamma, comb, log2

LOG2E = 1.4426950408889634

def lg_choose(n, k):
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E

for n, k in [(64, 32), (256, 128), (1000, 500)]:
    assert abs(lg_choose(n, k) - log2(comb(n, k))) < 1e-6

def lg_ball(n, j, Q):
    """log2 of the Hamming ball volume of radius j in F^n, |F| = 2^Q.

    Dominated by its last term C(n,j)(q-1)^j; the correction is below one bit.
    """
    return lg_choose(n, j) + j * Q

print("=== the ball test function vs the Delsarte floor (rho = 1/2, eps* = 2^-128) ===")
print(f"{'n':>7} {'|F|':>7} {'r':>6} {'floor':>12} {'ball bound >=':>14} {'overshoot':>12}")
for Q in (256, 384):
    for n in (256, 1024, 4096, 2 ** 16):
        k = n // 2
        r = n - k                      # the capacity radius
        s = r // 2
        lg_floor = k * Q + lg_ball(n, r, Q) - n * Q          # |C| V_r / q^n
        lg_m = lg_choose(2 * s, s)
        lg_ball_bound = lg_ball(n, s, Q) - lg_m              # g(0) = V_s / m_r
        print(f"{n:>7} {'2^'+str(Q):>7} {r:>6} {'2^%.1f'%lg_floor:>12} "
              f"{'2^%.1f'%lg_ball_bound:>14} {'2^%.1f'%(lg_ball_bound-lg_floor):>12}")
    print()

print("=== and at the radius the first moment actually certifies ===")
Q = 256
print(f"{'n':>7} {'t':>6} {'r':>7} {'floor':>12} {'ball bound >=':>14} {'overshoot':>12}")
for n in (1024, 4096, 2 ** 16, 2 ** 20):
    k = n // 2
    # t_max from experiments/first_moment_vs_kkh.py: largest t with
    # lg C(n,k+t) > (Q-128) + Q*t
    t = 0
    while k + t <= n and lg_choose(n, k + t) > (Q - 128) + Q * t:
        t += 1
    t -= 1
    r = n - k - t
    s = r // 2
    lg_floor = k * Q + lg_ball(n, r, Q) - n * Q
    lg_ball_bound = lg_ball(n, s, Q) - lg_choose(2 * s, s)
    print(f"{n:>7} {t:>6} {r:>7} {'2^%.1f'%lg_floor:>12} "
          f"{'2^%.1f'%lg_ball_bound:>14} {'2^%.1f'%(lg_ball_bound-lg_floor):>12}")

print()
print("budget eps*|F| = 2^128.  The floor sits just above it (that is what the")
print("first moment refutes with); the ball test function overshoots by ~|F|^{(n-k)/2},")
print("so it certifies nothing at all.  Closing that gap needs the Levenshtein/MRRW")
print("test functions built from Christoffel-Darboux kernels of Krawtchouk")
print("polynomials -- which do require the character theory Delsarte.lean avoids.")
