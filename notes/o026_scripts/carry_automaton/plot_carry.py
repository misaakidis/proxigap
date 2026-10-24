import sys, math, itertools
import numpy as np
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
# ---- reuse the exact Z[zeta_16] digit machinery
N, d, M = 16, 8, 256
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
    b = [0] * d; b[0] = (a[0] - sum(a[1:])) // 2
    for j in range(1, d): b[j] = b[j - 1] + a[j]
    return b
def digits(x, M):
    out = []
    for _ in range(M):
        bit = sum(x) % 2; out.append(bit)
        x = div_pi(zadd(x, zneg(ONE)) if bit else x)
    return out
T = 256
rows = []; x = ONE
for t in range(T):
    rows.append(digits(x, M)); x = [3 * c for c in x]
A3 = np.array(rows, dtype=np.uint8)                                  # digits of 3^t in C_8
# d = 1: binary digits of 3^t
B3 = np.array([[(pow(3, t) >> i) & 1 for i in range(M)] for t in range(T)], dtype=np.uint8)
# Rule 30 and Rule 60 single seed, T rows, centred/one-sided
def ca(rule, T, W):
    row = np.zeros(W, dtype=np.uint8); row[W // 2] = 1
    out = []
    for t in range(T):
        out.append(row.copy())
        L = np.roll(row, 1); R = np.roll(row, -1)
        row = rule(L, row, R)
    return np.array(out)
R30 = ca(lambda L, C, R: L ^ (C | R), T, 2 * T + 1)[:, T - 255:T + 1]        # left half: columns -255..0 (edge to centre)
R60 = ca(lambda L, C, R: L ^ C, T, 2 * T + 1)[:, T:T + 256]                 # Rule 60 grows to the right from the seed
# carry-save (sandpile) relaxation of a single pile: start with x = 3^t digits unnormalised? instead show the toppling kernel u
u_dig = None
try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 2, figsize=(12, 12))
    for ax, img, title in zip(axes.ravel(),
                              [R60, R30, B3, A3],
                              ["Rule 60 (single seed): Pascal mod 2, no carries",
                               "Rule 30 (single seed, left edge to centre): carry folded back",
                               r"digits of $3^t$ in $\mathbb{Z}_2$ ($d=1$): carries jump 1",
                               r"digits of $3^t$ in $\mathbb{Z}_2[\zeta_{16}]$ ($d=8$): carries jump 8 as the pattern $u$"]):
        ax.imshow(img, cmap="Greys", interpolation="nearest", aspect="auto")
        ax.set_title(title, fontsize=10); ax.set_xlabel("digit / cell"); ax.set_ylabel("t")
    plt.tight_layout()
    out = "/home/marios/source/proxigap/tex/figures/carry_automaton.png"
    plt.savefig(out, dpi=110); print("saved", out)
except Exception as e:
    print("matplotlib unavailable:", e)
# ascii view of the C_8 automaton: first 32 rows x 96 digits
print("ASCII: digits of 3^t in Z_2[zeta_16], rows t = 0..31, columns = pi-adic digit 0..95 (# = 1)")
for t in range(32):
    print("".join("#" if b else "." for b in A3[t, :96]))
# periods of digits and density by digit position band
def period(col):
    for P in (1, 2, 4, 8, 16, 32, 64, 128):
        if np.array_equal(col[:-P], col[P:]): return P
    return None
per = [period(A3[:, i]) for i in range(M)]
print("C_8: first digit position with period >= 2, 4, 8, 16, 32, 64:", [next((i for i, p in enumerate(per) if p is not None and p >= q), None) for q in (2, 4, 8, 16, 32, 64)])
perB = [period(B3[:, i]) for i in range(M)]
print("Z_2: first digit position with period >= 2, 4, 8, 16, 32, 64:", [next((i for i, p in enumerate(perB) if p is not None and p >= q), None) for q in (2, 4, 8, 16, 32, 64)])
print("density of ones: C_8 %.3f, Z_2 %.3f (over the %d x %d window)" % (A3.mean(), B3.mean(), T, M))
