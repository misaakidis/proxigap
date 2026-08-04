#!/usr/bin/env python3
"""two_places.png -- THE TWO-PLACES ENGINE.

One map, x -> 2x mod N, rendered at the two places:
  LEFT  (archimedean face): odd modulus N = 1048589, the first prime above
        2^20 with 2 a primitive root (the literal 2^20 + 1 is rejected
        in-script: 2^20 = -1 mod it, so the doubling orbit has order 40 and
        cannot equidistribute); the orbit of x0 = 1 embedded as
        e^{2*pi*i*x/N} on the unit circle -- first 4000 states scattered,
        first 24 steps drawn as chords.
  RIGHT (2-adic face): N = 2^20; the 2-adic absolute value |x_t|_2 = 2^{-v2}
        of the state under x -> 2x mod 2^20, for four seeds of different
        initial valuation -- each step multiplies by 2, so |x|_2 halves each
        tick until the state absorbs at 0 after exactly 20 - v2(x0) steps.

Deterministic; exact integer arithmetic for the orbits.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import style

style.apply()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "two_places.png")

# ---------------------------------------------------------------- archimedean
def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def mult_order(a, m):
    o, x = 1, a % m
    while x != 1:
        x = x * a % m
        o += 1
    return o


# 2^20 + 1 itself has ord(2) = 40 (2^20 = -1 mod it): the doubling orbit is
# 40 points and cannot equidistribute.  Take the first prime above 2^20 with
# 2 a primitive root instead ("or similar odd modulus").
N_ODD = 2 ** 20 + 1
while not (is_prime(N_ODD) and mult_order(2, N_ODD) == N_ODD - 1):
    N_ODD += 2
assert N_ODD == 1048589, N_ODD

K = 4000
orbit = np.empty(K, dtype=np.int64)
x = 1
for i in range(K):
    orbit[i] = x
    x = (2 * x) % N_ODD
theta = 2 * np.pi * orbit / N_ODD

# --------------------------------------------------------------------- 2-adic
V = 20
N_TWO = 2 ** V


def v2(x):
    return V if x == 0 else (x & -x).bit_length() - 1


seeds = [823543, 6 * 823543 % N_TWO, 40 * 12345 % N_TWO, 1 << 9]  # v2 = 0,1,3,9
tracks = []
for s0 in seeds:
    xs, x = [], s0
    for t in range(V + 4):
        xs.append(x)
        x = (2 * x) % N_TWO
    tracks.append(xs)

# ------------------------------------------------------------------- the plot
fig, (axL, axR) = plt.subplots(1, 2, figsize=(11.6, 5.4))
fig.suptitle("the same map x ↦ 2x, at the two places", y=0.98)

axL.set_aspect("equal")
axL.grid(False)
circ = plt.Circle((0, 0), 1.0, fill=False, color=style.BASELINE, lw=1.0)
axL.add_patch(circ)
# first steps as chords (the map jumping), then the cloud
NCHORD = 60
for i in range(NCHORD):
    axL.plot([np.cos(theta[i]), np.cos(theta[i + 1])],
             [np.sin(theta[i]), np.sin(theta[i + 1])],
             color=style.ORANGE, lw=0.8, alpha=0.4, zorder=2)
axL.scatter(np.cos(theta), np.sin(theta), s=2.4, color=style.BLUE,
            alpha=0.5, linewidths=0, zorder=3)
# angular occupancy histogram (48 bins), drawn as inner bars: near-equal
# bar lengths = the equidistribution, made readable
NB = 48
counts, edges = np.histogram(theta % (2 * np.pi), bins=NB,
                             range=(0, 2 * np.pi))
r0, rspan = 0.50, 0.32
for c, e0, e1 in zip(counts, edges[:-1], edges[1:]):
    mid = 0.5 * (e0 + e1)
    rr = r0 + rspan * c / counts.max()
    axL.plot([r0 * np.cos(mid), rr * np.cos(mid)],
             [r0 * np.sin(mid), rr * np.sin(mid)],
             color=style.SEQ_250, lw=3.0, solid_capstyle="butt", zorder=1)
axL.set_xlim(-1.28, 1.28)
axL.set_ylim(-1.28, 1.28)
axL.set_xticks([])
axL.set_yticks([])
for sp in axL.spines.values():
    sp.set_visible(False)
axL.set_title(f"archimedean face:  N = {N_ODD} (odd; prime, 2 primitive)\n"
              f"orbit of 1 as e$^{{2\\pi i x/N}}$ — first {K} states")
axL.text(0, 0, "equidistributes;\nnever absorbs\n"
         f"({NB}-bin occupancy:\n{counts.min()}–{counts.max()} per bin)",
         ha="center", va="center", color=style.INK2, fontsize=8)
axL.text(0.03, 0.03, f"first {NCHORD} steps drawn as chords",
         transform=axL.transAxes, color=style.ORANGE, fontsize=8)

for xs, col, s0 in zip(tracks, [style.BLUE, style.ORANGE, style.AQUA,
                                style.MAGENTA], seeds):
    vals = [v2(v) for v in xs]
    absorb = next((t for t, v in enumerate(xs) if v == 0), len(xs))
    tt = np.arange(len(xs))
    y = [2.0 ** (-v) for v in vals]
    axR.plot(tt[:absorb + 1], y[:absorb + 1], marker="o", ms=4,
             color=col, lw=1.6,
             label=f"x$_0$ = {s0}  (v$_2$ = {vals[0]})")
    axR.plot(tt[absorb:], y[absorb:], marker="s", ms=4, color=col,
             lw=1.6, ls=":")
axR.set_yscale("log", base=2)
axR.set_ylim(2.0 ** -21.5, 2.7)
axR.set_xlabel("time t  (applications of x ↦ 2x mod 2$^{20}$)")
axR.set_ylabel("|x$_t$|$_2$   (2-adic absolute value)")
axR.set_title("2-adic face:  N = 2$^{20}$\n"
              "|x$_t$|$_2$ halves every tick — monotone descent")
axR.axhline(2.0 ** -20, color=style.BASELINE, lw=1.0, ls="--")
axR.text(0.5, 2.0 ** -19.4, "absorbing point x = 0 (dotted after absorption)",
         color=style.INK2, fontsize=8)
axR.legend(loc="upper right", fontsize=8)

fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
