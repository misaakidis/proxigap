"""o026yc: the carry automaton plotted and classified (notes/CONDITIONAL_THEOREM_20261022.md 9.42; figure tex/figures/carry_automaton.png,
script notes/o026_scripts/carry_automaton/plot_carry.py).

Claims (C_8 = Z_2[zeta_16], digits modulo pi^M).
  1. [P] Sandpile form.  Carry resolution is chip-firing with threshold 2 and toppling kernel u z^d (two chips at i -> the digits of u from
     position i + d); every toppling preserves the represented element (2 pi^i = pi^(i+d) u) and the stable configuration (all digits <= 1) is the
     unique pi-adic expansion, so the process is abelian: 200 random digit sums resolved in 5 random toppling orders give the same normal form.
  2. [T] The two pictures.  In Z_2 the digits of 3^t are periodic in t at the bottom (period >= 2, 4, ..., 64 first at positions 1, 3, 4, 5, 6, 7) and
     finite at the top (front of slope log2 3); in C_8 the period doubles once per 8 digits (positions 8, 24, 32, 40, 48, 56) and the expansion of 3^t
     is infinite (ones beyond position 200 for every 1 <= t < 256): a structured band and no front.  Densities 0.345 and 0.451 on 256 x 256.
  3. [P] Locality.  For d = 1 the kernel is a single chip one position up: a radius-1 automaton on the alphabet {0, 1, 2}, the binary counter.
     For d > 1 the kernel u has infinitely many digits (u is a unit with a non-terminating pi-adic expansion: 2 = pi^d u and u is not a finite sum),
     so the automaton is local only modulo pi^M, with information flowing upward: digit i of the result depends on digits <= i of the inputs.

Runtime: about 4 minutes.
"""
import random
import numpy as np

N, d, M = 16, 8, 96
rng = random.Random(9)
def zadd(x, y): return [a + b for a, b in zip(x, y)]
def zneg(x): return [-a for a in x]
def zmul(x, y):
    out = [0] * d
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj:
                    k = i + j
                    if k < d: out[k] += xi * yj
                    else: out[k - d] -= xi * yj
    return out
def zeta_pow(e):
    v = [0] * d; e %= N
    if e < d: v[e] = 1
    else: v[e - d] = -1
    return v
ONE = [1] + [0] * (d - 1); PI = zadd(ONE, zneg(zeta_pow(1)))
def div_pi(a):
    assert sum(a) % 2 == 0
    b = [0] * d; b[0] = (a[0] - sum(a[1:])) // 2
    for j in range(1, d): b[j] = b[j - 1] + a[j]
    return b
def digits(x, M):
    out = []
    for _ in range(M):
        bit = sum(x) % 2; out.append(bit)
        x = div_pi(zadd(x, zneg(ONE)) if bit else x)
    return out
u = ONE
for k in range(1, N, 2):
    qk = [0] * d
    for j in range(k): qk = zadd(qk, zeta_pow(j))
    u = zmul(u, qk)
udig = digits(u, M)

# ---- claim 1: abelian chip-firing
def stabilise(conf, order_rng):
    conf = conf[:] + [0] * (M + d)
    while True:
        hot = [i for i in range(M) if conf[i] >= 2]
        if not hot:
            break
        i = order_rng.choice(hot)
        conf[i] -= 2
        for j, ub in enumerate(udig):
            if i + d + j < len(conf):
                conf[i + d + j] += ub
    return conf[:M - 2 * d]                                                      # positions safe from truncation
for _ in range(200):
    x = [rng.randint(-40, 40) for _ in range(d)]; y = [rng.randint(-40, 40) for _ in range(d)]
    conf0 = [a + b for a, b in zip(digits(x, M), digits(y, M))]
    forms = {tuple(stabilise(conf0, random.Random(s))) for s in range(5)}
    assert len(forms) == 1
    assert list(forms.pop()) == digits(zadd(x, y), M)[:M - 2 * d]
print("claim 1: chip-firing with kernel u z^%d is abelian and stabilises to the pi-adic expansion (200 sums, 5 orders each)" % d)

# ---- claim 2: the two pictures
T, L = 256, 256
rowsC = []; x = ONE
for t in range(T):
    rowsC.append(digits(x, L)); x = [3 * c for c in x]
A3 = np.array(rowsC, dtype=np.uint8)
B3 = np.array([[(pow(3, t) >> i) & 1 for i in range(L)] for t in range(T)], dtype=np.uint8)
def period(col):
    for P in (1, 2, 4, 8, 16, 32, 64, 128):
        if np.array_equal(col[:-P], col[P:]): return P
    return None
firsts = lambda A: [next((i for i in range(L) if (period(A[:, i]) or 10 ** 9) >= q), None) for q in (2, 4, 8, 16, 32, 64)]
fC, fB = firsts(A3), firsts(B3)
assert fC == [8, 24, 32, 40, 48, 56] and fB == [1, 3, 4, 5, 6, 7], (fC, fB)
assert all(A3[t, 200:].any() for t in range(1, T))                                 # infinite expansion in C_8
assert all(not B3[t, int(t * np.log2(3)) + 2:].any() for t in range(T))            # finite in Z_2, front of slope log2 3
print("claim 2: first positions with period >= 2..64: C_8 %s, Z_2 %s; 3^t infinite in C_8, finite in Z_2 (front slope log2 3); densities C_8 %.3f, Z_2 %.3f"
      % (fC, fB, A3.mean(), B3.mean()))
assert abs(A3.mean() - 0.451) < 0.01 and abs(B3.mean() - 0.345) < 0.01
# ---- claim 3: u is not a finite digit string
assert sum(udig[M // 2:]) > 0
print("claim 3: u has ones beyond position %d (non-terminating): the kernel is infinite for d > 1; for d = 1 it is one chip, radius 1 on {0,1,2}" % (M // 2))
print("o026yc: all claims hold")
