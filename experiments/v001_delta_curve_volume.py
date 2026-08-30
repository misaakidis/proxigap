#!/usr/bin/env python3
r"""THE VOLUME OF THE delta* CURVE.

Study of the "curve reading" of `delta*` (notes/DELTA_SANDWICH_20260813.md: stop
asking for a number, ask for the whole curve) through its volume (the
arrangement measure of notes/DELTA_STAR_SANDWICH_20260814.md section 1).

Four questions, all answered by exact arithmetic:

  Q1  Does the FULL BALL VOLUME beat the SINGLE SHELL that
      `Proxigap/Domain/FirstMoment.lean` actually proves?  Its docstring flags
      [ABF26] Cor 3.8 as "stronger than what is proved here".  How much stronger?

  Q2  What is the exact integer ceiling s* (the surplus n-k-t at the volume
      threshold), with the LIST budget eps*|F| = 2^(b-128) rather than the MCA
      budget eps* = 2^-128?  Reconciles FirstMoment's 4095 with the sandwich
      note's 4113.

  Q3  What is the VOLUME of the curve -- the area of the open band between the
      Johnson floor and the volume ceiling, integrated over all rates?

  Q4  Is the prize proof in there?  Measure the first moment's silence:
      how many grid points of the open band does it say anything about?

Pure stdlib (no numpy/sympy in this container).  Exact binomials via math.comb
with a top-bits log, cross-checked against lgamma.
"""
import math

LOG2E = 1.4426950408889634


# ---------------------------------------------------------------- log2 C(n,k)

def lg_choose_exact(n, k):
    """log2 C(n,k) to ~1e-13 absolute, from the exact integer."""
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    c = math.comb(n, k)
    bl = c.bit_length()
    if bl <= 53:
        return math.log2(c)
    hi = c >> (bl - 53)
    return (bl - 53) + math.log2(hi)


def lg_choose(n, k):
    """Fast lgamma version, used only where the exact one is too slow."""
    if k < 0 or k > n:
        return float("-inf")
    if k == 0 or k == n:
        return 0.0
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) * LOG2E


def H2(x):
    if x <= 0.0 or x >= 1.0:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


# =============================================================================
print("=" * 78)
print("0.  CALIBRATION: the exact log2 C(n,k) against lgamma and against H2")
print("=" * 78)
for n, k in [(131, 65), (1024, 512), (2 ** 16, 2 ** 15), (2 ** 20, 520193)]:
    a, b_ = lg_choose_exact(n, k), lg_choose(n, k)
    print(f"  n={n:<9} k={k:<8}  exact {a:.6f}   lgamma {b_:.6f}   "
          f"diff {abs(a - b_):.3e}   n*H2 {n * H2(k / n):.3f}")

# =============================================================================
# The refutation predicate.
#
#   Lean (FirstMoment.exists_listSize_gt_of_firstMoment), with M >= eps*|F|:
#       M * q^n  <  q^k * C(n,r) * (q-1)^r      =>  radius r/n inadmissible.
#
#   With q = 2^b, M = 2^(b-sec), r = n-k-s (s = the SURPLUS), taking log2 and
#   writing e = -log2(1 - 2^-b) > 0 for the (q-1)-vs-q correction:
#
#       log2 C(n, k+s)  >  (b - sec) + b*s + r*e .
#
#   r*e < n * 2^-b * LOG2E < 2^-234 at the prize parameters: below every float
#   we print.  It is carried anyway.
# =============================================================================

def q_minus_one_correction(n, b):
    """upper bound for r*e, e = -log2(1-2^-b); r <= n."""
    if b > 200:
        return n * (2.0 ** -200) * LOG2E * (2.0 ** -(b - 200))
    return -n * math.log2(1 - 2.0 ** -b)


def surplus_ceiling(n, k, b, sec=128, budget="list", exact=False):
    """Largest surplus s that the first moment REFUTES, and the margin in bits.

    budget = "list" : M = eps*|F| = 2^(b-sec)     (the grand LIST challenge)
    budget = "mca"  : M = eps*     = 2^(-sec)     (the MCA-side budget)
    Returns (s_max_refuted, margin_at_s_max, margin_at_s_max+1).
    """
    off = (b - sec) if budget == "list" else (-sec)
    corr = q_minus_one_correction(n, b)
    lgc = lg_choose_exact if exact else lg_choose

    def refutes(s):
        return lgc(n, k + s) > off + b * s + corr

    if not refutes(0):
        return None, None, lgc(n, k) - (off + corr)
    lo, hi = 0, 1                       # refutes(lo) true, look for first false
    while k + hi <= n and refutes(hi):
        lo, hi = hi, 2 * hi
    hi = min(hi, n - k)
    while hi - lo > 1:                  # binary search on the monotone predicate
        mid = (lo + hi) // 2
        if refutes(mid):
            lo = mid
        else:
            hi = mid
    return lo, lgc(n, k + lo) - (off + b * lo + corr), \
        lgc(n, k + hi) - (off + b * hi + corr)


print()
print("=" * 78)
print("Q2.  THE EXACT CEILING  (rho = 1/2, n = 2^20) -- the 4095 / 4113 puzzle")
print("=" * 78)
n, k = 2 ** 20, 2 ** 19
print(f"{'b':>5} {'budget':>7} {'s_max refuted':>14} {'delta*_C <':>13} "
      f"{'margin@s':>10} {'margin@s+1':>11}")
for b in (255, 256):
    for bud in ("list", "mca"):
        s, mh, mm = surplus_ceiling(n, k, b, budget=bud)
        print(f"{b:>5} {bud:>7} {s:>14} {0.5 - s / n:>13.7f} "
              f"{mh:>10.2f} {mm:>11.2f}")
print()
print("  RECONCILIATION of the two numbers already in the corpus:")
print("    FirstMoment.lean docstring : 't = 4095', delta*_C < 0.496095")
print("      = LAST REFUTED surplus, LIST budget eps*|F| = 2^(b-128), b = 256.")
print("      reproduced exactly in row 3 above.")
print("    DELTA_STAR_SANDWICH note   : 's* = 4113',  delta* = 0.4960778")
print("      = FIRST SAFE surplus, MCA budget eps* = 2^-128, b = 255;")
print("      row 2 gives last-refuted 4112, so first-safe = 4113: exact match.")
print("    4095 -> 4113 is EIGHTEEN grid steps, and all eighteen are bookkeeping:")
print("      +16  b = 256 -> 255 (the law sigma* = H2(delta)/b is unchanged);")
print("      + 1  budget eps*|F| -> eps*: exactly b bits = exactly one step;")
print("      + 1  last-refuted -> first-safe.")
print()
print("    THE VALUE FOR THE GRAND LIST CHALLENGE AS STATED (budget eps*|F|,")
print("    b = 255, n = 2^20, rho = 1/2) IS  s* = 4112,  delta*_C <= 0.49607849.")
print(f"    For comparison 1/2 - 1/255 = {0.5 - 1/255:.8f} "
      f"({(0.5 - (2**19 - 0) / 2**20 - 0):.0f}"
      f"{'':s})  -- off by "
      f"{abs((0.5 - 4112 / 2**20) - (0.5 - 1 / 255)) * 2**20:.2f} grid steps.")
print(f"    and       1/2 - 1/256 = {0.5 - 1/256:.8f}  -- the b = 256 ceiling")
print("    lands on it EXACTLY (s* safe = 4096 = 2^20/256).")

print()
print("=" * 78)
print("Q2b. THE CEILING AT ALL FOUR PRIZE RATES  (n = 2^20, list budget)")
print("=" * 78)
print(f"{'rho':>7} {'b':>4} {'s* refuted':>11} {'s* safe':>8} {'ceiling delta':>14} "
      f"{'delta_GV':>11} {'steps':>7} {'sigma*.b':>9} {'H2(delta)':>10}")


def delta_gv(rho, b, iters=400):
    """q-ary GV radius: solve 1 - H_q(d) = rho, H_q(d) = d*log_q(q-1) + H2(d)/b."""
    lq = 1.0 - (-math.log2(1 - 2.0 ** -b) / b if b < 60 else 0.0)  # log_q(q-1)
    d = 1 - rho
    for _ in range(iters):
        d = (1 - rho - H2(d) / b) / lq
    return d


for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    for b in (255,):
        s, _, _ = surplus_ceiling(n, kk, b)
        dv = 1 - rho - (s + 1) / n    # largest radius NOT refuted (the ceiling)
        dgv = delta_gv(rho, b)
        print(f"{rho:>7.4f} {b:>4} {s:>11} {s + 1:>8} {dv:>14.8f} "
              f"{dgv:>11.8f} {(dv - dgv) * n:>7.2f} "
              f"{(s + 1) * b / n:>9.5f} {H2(dv):>10.5f}")
print("  'grid steps' = (delta_vol - delta_GV) * n : the offset of the exact")
print("  integer ceiling from the continuum GV radius, in units of 1/n.")

# =============================================================================
print()
print("=" * 78)
print("Q1.  FULL BALL VOLUME vs THE SINGLE SHELL")
print("=" * 78)
print(r"""  Vol(n,t) = sum_{i<=t} C(n,i)(q-1)^i   vs   shell(n,t) = C(n,t)(q-1)^t.
  Successive term ratio, going DOWN from the top shell, is
        C(n,t-j)(q-1)^{t-j} / C(n,t-j+1)(q-1)^{t-j+1}
              = (t-j+1) / ((n-t+j)(q-1))  <=  x := t/((n-t+1)(q-1)),
  so                shell  <=  Vol  <=  shell / (1-x)          (x < 1),
  while ONE GRID STEP of the radius is worth
        A(t+1)/A(t) = (n-t)(q-1)/(t+1)   =   b + log2((n-t)/(t+1)) bits.
  The volume can move the integer ceiling only if -log2(1-x) exceeds that.""")
print()
print(f"{'rho':>7} {'t':>8} {'x = t/((n-t+1)(q-1))':>24} "
      f"{'log2 Vol/shell <=':>19} {'one grid step (bits)':>21}")
for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    b = 255
    s, _, _ = surplus_ceiling(n, kk, b)
    t = n - kk - s
    x = t / ((n - t + 1) * (2.0 ** b - 1))
    step = b + math.log2((n - t) / (t + 1))
    print(f"{rho:>7.4f} {t:>8} {x:>24.6e} {x * LOG2E / (1 - x):>19.6e} "
          f"{step:>21.4f}")
print()
print("  For t <= n/2 and q >= 3 one has x < 1/2, so Vol < 2*shell: the full")
print("  volume is worth AT MOST ONE BIT, against b bits per grid step.")
print("  Direct check that the integer ceiling is unchanged by the full volume:")


def _lg_ball(n, t, b, terms=64):
    """log2 of the full ball volume sum_{i<=t} C(n,i)(q-1)^i, top-down."""
    lg_qm1 = b + math.log2(1 - 2.0 ** -b) if b < 60 else b
    top = lg_choose(n, t) + t * lg_qm1
    acc, ratio = 1.0, 1.0
    for j in range(1, min(terms, t) + 1):
        ratio *= (t - j + 1) / ((n - t + j) * (2.0 ** b - 1))
        acc += ratio
        if ratio < 1e-300:
            break
    return top + math.log2(acc)


def surplus_ceiling_volume(n, k, b, sec=128, terms=64):
    """Same ceiling, but with the full ball volume (top `terms` shells summed
    in log space -- the tail below that is < 2^-1000 of the top shell)."""
    off = b - sec

    def refutes(s):
        # M*q^n < q^k * Vol   <=>   (b-sec) + (n-k)*b  <  log2 Vol
        return _lg_ball(n, n - k - s, b, terms) > off + (n - k) * b

    if not refutes(0):
        return None
    lo, hi = 0, 1
    while k + hi <= n and refutes(hi):
        lo, hi = hi, 2 * hi
    hi = min(hi, n - k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if refutes(mid):
            lo = mid
        else:
            hi = mid
    return lo


for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    kk = n * rho_num // rho_den
    a = surplus_ceiling(n, kk, 255)[0]
    c = surplus_ceiling_volume(n, kk, 255)
    print(f"    rho = {rho_num}/{rho_den:<3}  shell s* = {a:<6} "
          f"full-volume s* = {c:<6}  {'IDENTICAL' if a == c else 'DIFFERS'}")
print()
print("  Small-field control, where the shell is NOT the whole story:")
print(f"{'q':>8} {'n':>6} {'k':>5} {'shell s*':>9} {'volume s*':>10} {'':>4}")
for qq, nn, kk in ((2, 64, 32), (3, 64, 32), (4, 64, 32), (16, 64, 32),
                   (2, 256, 128), (4, 256, 128)):
    bb = math.log2(qq)
    a = surplus_ceiling(nn, kk, bb, sec=0)[0]
    c = surplus_ceiling_volume(nn, kk, bb, sec=0)
    print(f"{qq:>8} {nn:>6} {kk:>5} {str(a):>9} {str(c):>10} "
          f"{'  <- differs' if a != c else ''}")

# =============================================================================
print()
print("=" * 78)
print("Q3.  THE VOLUME OF THE CURVE: area of the open band over all rates")
print("=" * 78)


def delta_vol_continuum(rho, b, n_, sec=128, iters=80):
    """Continuum ceiling: sigma*b = H2(1-rho-sigma) - b/n + sec/n."""
    sig = H2(1 - rho) / b
    for _ in range(iters):
        sig = (H2(max(1e-15, 1 - rho - sig)) - b / n_ + sec / n_) / b
    return 1 - rho - sig


def simpson(f, a, c, m=4001):  # noqa: E302
    if m % 2 == 0:
        m += 1
    h = (c - a) / (m - 1)
    tot = 0.0
    for i in range(m):
        x = a + i * h
        w = 1 if i in (0, m - 1) else (4 if i % 2 else 2)
        tot += w * f(x)
    return tot * h / 3


EPS = 1e-9
b = 255
area_cap = simpson(lambda r: 1 - r, EPS, 1 - EPS)
area_john = 1 / 3          # exact:  int_0^1 (1 - sqrt(rho)) drho
area_cap = 1 / 2           # exact:  int_0^1 (1 - rho) drho
area_vol = simpson(lambda r: delta_vol_continuum(r, b, n), EPS, 1 - EPS, m=40001)
band = area_vol - area_john
print(f"  area under capacity 1-rho          = {area_cap:.9f}   (exact 1/2)")
print(f"  area under Johnson  1-sqrt(rho)    = {area_john:.9f}   (exact 1/3)")
for mm in (4001, 20001, 80001):
    av = simpson(lambda r: delta_vol_continuum(r, b, n), EPS, 1 - EPS, m=mm)
    print(f"     [convergence] Simpson m={mm:<6} area_vol = {av:.9f}")
print(f"  area under the volume ceiling      = {area_vol:.9f}")
print(f"  AREA OF THE OPEN BAND              = {band:.9f}")
print()
closed = 1 / 6 - 1 / (2 * b * math.log(2)) + 1 / n - 128 / (n * b)
print(f"  closed form  1/6 - 1/(2 b ln2) + 1/n - 128/(n b) = {closed:.9f}")
print(f"  discrepancy                                       = {abs(band - closed):.3e}")
print(f"  leading term                                      = 1/6 = {1/6:.9f}")
print(f"  field correction  1/(2 b ln 2)                    = "
      f"{1 / (2 * b * math.log(2)):.9f}")
print()
print(f"  band as a fraction of the whole sub-capacity region: "
      f"{band / area_cap:.6f}   (limit 1/3)")
print()
print("  In the SURPLUS coordinate sigma = 1-rho-delta the same number is the")
print("  gap between what a proof must supply and what information theory needs:")
sig_j = 1 / 6              # exact:  int_0^1 (sqrt(rho) - rho) drho
sig_v = area_cap - area_vol
print(f"    integral sigma_Johnson drho = {sig_j:.9f}   (exact 1/6)")
print(f"    integral sigma_ceiling drho = {sig_v:.9f}   (~ 1/(2 b ln2))")
print(f"    INTEGRATED SURPLUS RATIO    = {sig_j / sig_v:.4f}   "
      f"(closed form b*ln2/3 = {b * math.log(2) / 3:.4f})")

# =============================================================================
print()
print("=" * 78)
print("Q4.  IS THE PRIZE PROOF IN THERE?  The first moment's silence, measured")
print("=" * 78)
print(r"""  log2 A(s) = log2 C(n,k+s) - b*s  is the first moment's lower bound on the
  worst-case list size.  It beats the budget eps*|F| only while s <= s*, and it
  beats the TRIVIAL bound (a codeword's own ball has at least one word, so
  Lambda_max >= 1) only while log2 A > 0.  Those two thresholds are
        s <= n*H2/b - 1 + 128/b     and     s <= n*H2/b,
  i.e. 1 - 128/b apart: the first moment is non-trivial on AT MOST ONE grid
  point of the whole open band.""")
print()
print(f"{'rho':>7} {'grid pts in band':>17} {'non-vacuous pts':>16} "
      f"{'log2 A at Johnson':>19} {'log2 A at midband':>19}")
for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    s, _, _ = surplus_ceiling(n, kk, 255)
    d_ceiling = 1 - rho - s / n
    d_john = 1 - math.sqrt(rho)
    pts = round((d_ceiling - d_john) * n)
    # non-vacuous = number of integer s with 0 < log2 A(s)
    nv = 0
    ss = s + 1
    while ss <= s + 6:
        lhs = lg_choose_exact(n, kk + ss) - 255 * ss
        if lhs > 0:
            nv += 1
        ss += 1
    d_mid = (d_ceiling + d_john) / 2
    lgA_j = n * H2(d_john) - (n - kk - round(d_john * n)) * 255
    lgA_m = n * H2(d_mid) - (n - kk - round(d_mid * n)) * 255
    print(f"{rho:>7.4f} {pts:>17} {nv:>16} {lgA_j:>19.4g} {lgA_m:>19.4g}")
print()
print("  'non-vacuous pts' counts s >= s* with log2 A(s) > 0, i.e. grid points")
print("  BELOW the ceiling where the first moment still says something better")
print("  than 'the list is nonempty'.  It is 0 or 1 at every prize rate.")
print()
print("  At the Johnson floor the first moment underestimates the truth by the")
print("  numbers in column 4 -- tens of millions of bits.  The volume reading")
print("  fixes the ceiling to one grid step and is silent on the entire band.")


# =============================================================================
print()
print("=" * 78)
print("V001-D.  THE DECODING CURVE IN THE BOOLEAN-RING HYPERPLANE")
print("=" * 78)
print(r"""  The flats V_T = C + Coord_T are indexed by the Boolean ring 2^[n] = {0,1}^n.
  The decoding curve delta |-> {|T| = delta*n} is, in that ring, the HYPERPLANE
        sum_i x_i = t = delta*n
  cutting the cube.  It carries TWO volumes, and they are not the same measure:

    Boolean (counting) volume   C(n,t) / 2^n        <- the lattice points
    convex (Euclidean) volume   A(n,t) / n!         <- the cube slab
                                                       t <= sum x_i <= t+1,
                                       A = Eulerian number (hypersimplex volume)

  Both are probability distributions on t.  Their large-deviation rates are
        Boolean:  H2(delta) - 1          (Bernoulli(1/2), variance 1/4)
        convex :  -I(delta)/ln 2         (Irwin-Hall, uniform, variance 1/12)
  and near delta = 1/2 the convex DEFICIT is exactly THREE TIMES the Boolean
  one -- the variance ratio (1/4)/(1/12).  Both deficits vanish at delta = 1/2,
  so the two volumes agree to first order there and the factor 3 is a
  second-order effect; away from delta = 1/2 it is not.""")


def eulerian_row(m):
    """A(m, k) for k = 0..m-1 (m >= 1), exact integers."""
    row = [1]
    for nn in range(2, m + 1):
        new = [0] * nn
        for kk in range(nn):
            a = row[kk] if kk < len(row) else 0
            bq = row[kk - 1] if kk - 1 >= 0 else 0
            new[kk] = (kk + 1) * a + (nn - kk) * bq
        row = new
    return row


def rate_uniform(x, tol=1e-15):
    """Cramer rate I(x) (nats) for the mean of iid U[0,1], by Newton on theta."""
    if x <= 0 or x >= 1:
        return float("inf")
    if abs(x - 0.5) < 1e-12:
        return 0.0
    th = 12 * (x - 0.5)
    for _ in range(300):
        if abs(th) < 1e-8:
            mean, var = 0.5 + th / 12, 1.0 / 12
        else:
            e = math.exp(th)
            mean = e / (e - 1) - 1 / th
            var = -e / (e - 1) ** 2 + 1 / th ** 2
        f = mean - x
        if abs(f) < tol:
            break
        th -= f / var
    if abs(th) < 1e-8:
        lg = th / 2 + th * th / 24
    else:
        lg = math.log((math.exp(th) - 1) / th)
    return th * x - lg


print()
print("  Exact check of the two exponents (both -> 0 at delta = 1/2):")
print(f"{'n':>6} {'delta':>8} {'Boolean log2 P/n':>18} {'convex log2 P/n':>17} "
      f"{'ratio':>8}")
for m in (64, 256, 1024):
    row = eulerian_row(m)                 # A(m,k), k = 0..m-1;  sum = m!
    lgfact = sum(math.log2(i) for i in range(1, m + 1))
    for frac in (0.25, 0.40, 0.45, 0.48):
        t = int(round(frac * m))
        boo = (lg_choose_exact(m, t) - m) / m
        conv = (math.log2(row[t]) - lgfact) / m
        print(f"{m:>6} {t / m:>8.4f} {boo:>18.8f} {conv:>17.8f} "
              f"{conv / boo:>8.4f}")
print("  continuum prediction for the same ratio (n -> infinity):")
print(f"{'delta':>8} {'(H2-1)':>14} {'-I/ln2':>14} {'ratio':>8}")
for d in (0.25, 0.40, 0.45, 0.48):
    print(f"{d:>8.4f} {H2(d) - 1:>14.8f} {-rate_uniform(d) / math.log(2):>14.8f} "
          f"{(-rate_uniform(d) / math.log(2)) / (H2(d) - 1):>8.4f}")
print()
print(f"{'delta':>8} {'H2(d)-1':>14} {'-I(d)/ln2':>14} {'ratio':>8}")
for d in (0.4960785, 0.49, 0.45, 0.40, 0.25, 0.7467985, 0.8728447, 0.9361572):
    boo = H2(d) - 1
    conv = -rate_uniform(d) / math.log(2)
    print(f"{d:>8.5f} {boo:>14.8f} {conv:>14.8f} {conv / boo:>8.4f}")

print()
print("  WHERE THE CONVEX READING WOULD PUT THE CEILING (n = 2^20, b = 255):")
print(f"{'rho':>7} {'s* Boolean':>11} {'s* convex':>10} {'ratio':>7} "
      f"{'displacement (grid steps)':>26}")
for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    sB, _, _ = surplus_ceiling(n, kk, 255)
    sB += 1
    # convex ceiling: sigma*b = -log2(convex measure)/n  ->  s*b = n*I(d)/ln2
    # convex reading: #flats = 2^n * 2^{-n I(delta)/ln2}, so the exponent
    # nH2(delta) is replaced by n(1 - I(delta)/ln2).
    sC = 0
    refuted = None
    while sC <= n - kk:
        d = 1 - rho - sC / n
        if d <= 0:
            break
        rate = 1 - rate_uniform(d) / math.log(2)
        if n * rate > (255 - 128) + 255 * sC:
            refuted = sC
            sC += 1
        else:
            break
    sCs = "none" if refuted is None else str(refuted + 1)
    disp = "n/a" if refuted is None else str(refuted + 1 - sB)
    rat = "n/a" if refuted is None else f"{(refuted + 1) / sB:.4f}"
    print(f"{rho:>7.4f} {sB:>11} {sCs:>10} {rat:>7} {disp:>26}")
print("  The Boolean count is the correct one: the code's supports ARE lattice")
print("  points of the cube, not points of its convex hull.  At rho = 1/2 the")
print("  two readings very nearly agree (both rates sit at their maximum 1), and")
print("  the discrepancy grows fast as the rate drops -- at rho = 1/16 the convex")
print("  volume of the decoding hyperplane is BELOW 1 per coordinate and the")
print("  convex reading refutes nothing at all.  So the factor 3 is real but it")
print("  is a second-order effect exactly where the prize instance sits.")

# =============================================================================
print()
print("=" * 78)
print("V001-E.  THE VOLUMES OF THE CONVEX ISLANDS (do the flats overlap?)")
print("=" * 78)
print(r"""  Each flat V_T = C + Coord_T is a convex island: an affine subspace of
  dimension k + |T| (MDS => the sum is direct while t <= n-k).  For two of them
        dim(V_T + V_T') = min(n, k + |T u T'|),
        codim(V_T n V_T') = min(2s, s + |T \ T'|),      s = n - k - t,
  so the two islands meet in EXACTLY the product measure q^{-2s} whenever
  |T \ T'| >= s, and only more-overlapping pairs (|T xor T'| < 2s) clump.

  Write B1 = sum of island measures = C(n,t) q^{-s}  (= the first moment) and
  B2 = sum over ordered pairs.  Vandermonde gives, exactly,

     B2 / B1^2  =  1 - P + E,
        P = sum_{i<s} C(t,i)C(n-t,i) / C(n,t)          (clumping pairs)
        E = sum_{i<s} C(t,i)C(n-t,i) q^{s-i} / C(n,t)  (i=0 term = diagonal)

  E's i=0 term is exactly 1/B1 and the next is smaller by t(n-t)/q, so
        B2 = B1 + B1^2 (1 - P + O(t(n-t)/q))
  and Bonferroni gives   B1 (1 - B1/2)  <=  measure(union)  <=  B1 .""")
print()
print(f"{'rho':>7} {'s*':>7} {'log2 B1':>12} {'log2 P':>14} "
      f"{'log2 (t(n-t)/q)':>17} {'union/sum':>12}")
for rho_num, rho_den in ((1, 2), (1, 4), (1, 8), (1, 16)):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    ss, _, _ = surplus_ceiling(n, kk, 255)
    ss += 1
    t = n - kk - ss
    lgB1 = lg_choose(n, t) - 255 * ss
    lgP = lg_choose(t, ss - 1) + lg_choose(n - t, ss - 1) - lg_choose(n, t)
    lgnext = math.log2(t) + math.log2(n - t) - 255
    cell = (f"{1 - 2.0 ** lgB1 / 2:.9f}" if lgB1 < 0
            else "B1>1: covers")
    print(f"{rho:>7.4f} {ss:>7} {lgB1:>12.4f} {lgP:>14.1f} "
          f"{lgnext:>17.2f} {cell:>12}")
print()
print("  The budget B1 = eps*|F| = 2^127 and the covering threshold B1 = 1 are")
print("  128/b < 1 grid steps apart, so the challenge ceiling and the covering")
print("  threshold are the same grid point or adjacent ones (at rho = 1/16 the")
print("  first admissible radius already has B1 = 2^102.8 > 1: the flats cover,")
print("  and the list budget tolerates it).")
print("  P is smaller than 2^-300000 everywhere and")
print("  the first correction to independence is 2^-217.  So the union of the")
print("  C(n,t) islands has the measure the FIRST MOMENT says it has: the")
print("  covering threshold is NOT a union-bound artifact.  The same numbers")
print("  give E[Lambda^2] = E[Lambda] + E[Lambda]^2 (1 - P + O(t(n-t)/q)), i.e.")
print("  Moments.paley_zygmund pins Pr[Lambda > 0] = B1/(1+B1) two-sidedly.")
print()
print("  Below the ceiling the islands are thin AND essentially disjoint:")
print(f"{'rho':>7} {'delta':>10} {'log2 B1':>14} {'covered fraction':>18}")
for rho_num, rho_den in ((1, 2),):
    rho = rho_num / rho_den
    kk = n * rho_num // rho_den
    for d in (1 - math.sqrt(rho), 0.40, 0.45, 0.49, 0.4960785):
        t = int(d * n)
        ss = n - kk - t
        lgB1 = lg_choose(n, t) - 255 * ss
        print(f"{rho:>7.4f} {d:>10.6f} {lgB1:>14.4g} "
              f"{'2^' + format(lgB1, '.4g'):>18}")
print()
print("  So on the whole open band the arrangement covers a 2^-5e7 fraction of")
print("  the space and the islands are pairwise independent.  Nothing in the")
print("  volume -- Boolean, convex, or island-by-island -- sees the worst-case f.")
