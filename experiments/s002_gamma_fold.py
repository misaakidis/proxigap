#!/usr/bin/env python3
"""S002 Part 6: THE γ-BRIDGE UNDER FOLDING, AND THE BOTTOM SYSTEM.

Hypothesis (from Part 5's identical spectra for targets Q and γ+Q): although
γ ∈ im(A) fails unfolded for 384/656 members at h=32, the γ-difference is shallow —
it enters the image after folding, so at folded scales KILL ⟺ DESCENT-STERILITY
(one law, two digits, at every operative scale). Measured here per member, per fold.
Also: per-member equality of the two fold depths; the closed shape of the
bottom (conductor-2/4) systems; and the C-letter's proper-coset kernels.
"""

import itertools
from collections import defaultdict

def build_system(S, h):
    m = len(S)
    cols = [0] * m
    Q = 0
    c = [0] * h
    for i, j, k in itertools.combinations(range(m), 3):
        sig = S[i] + S[j] + S[k]
        s = sig % h
        c[s] += 1
        if sig // h == 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    gamma = 0
    for s in range(h):
        if (c[s] // 2) & 1:
            gamma |= 1 << s
    return cols, Q, gamma

def span_has(cols, t):
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def fold_vec(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def fold_depth(cols, t, h):
    depth, j, ch = -1, 0, h
    while ch >= 2:
        if not span_has(cols, t):
            depth = j
        else:
            break
        if ch == 2:
            break
        cols = [fold_vec(v, ch) for v in cols]
        t = fold_vec(t, ch)
        ch //= 2
        j += 1
    return depth

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        cnt = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            cnt[(i + j + k) % h] += 1
        if all(v % 2 == 0 for v in cnt):
            out.append(tuple(S))
    return out

for h, members in ((16, censusN(16)), (32, load32())):
    print(f"== h={h}: {len(members)} members ==")
    depth_pairs = defaultdict(int)
    gamma_in_at = defaultdict(int)
    for S in members:
        cols, Q, gamma = build_system(S, h)
        dF = fold_depth(list(cols), gamma ^ Q, h)
        dQ = fold_depth(list(cols), Q, h)
        depth_pairs[(dF, dQ)] += 1
        ch, cc, gg = h, list(cols), gamma
        j = 0
        while ch >= 2:
            if span_has(cc, gg):
                gamma_in_at[j] += 1
            if ch == 2:
                break
            cc = [fold_vec(v, ch) for v in cc]
            gg = fold_vec(gg, ch)
            ch //= 2
            j += 1
    print(f"(depth_F, depth_Q) pairs: {dict(sorted(depth_pairs.items()))}")
    print(f"members with fold^j(γ) ∈ im(fold^j A), per j: {dict(sorted(gamma_in_at.items()))} "
          f"(out of {len(members)})")

print("\n== the bottom systems of the depth-4 members at h=32 ==")
members = load32()
bot2 = defaultdict(int)
bot4 = defaultdict(int)
for S in members:
    cols, Q, gamma = build_system(S, 32)
    F = gamma ^ Q
    if fold_depth(list(cols), F, 32) != 4:
        continue
    ch, cc, tt = 32, list(cols), F
    for _ in range(4):
        cc = [fold_vec(v, ch) for v in cc]
        tt = fold_vec(tt, ch)
        ch //= 2
    bot2[(tuple(sorted(set(cc))), tt)] += 1
    # conductor-4 snapshot after 3 folds
    ch, cc, tt = 32, list(cols), F
    for _ in range(3):
        cc = [fold_vec(v, ch) for v in cc]
        tt = fold_vec(tt, ch)
        ch //= 2
    bot4[(tuple(sorted(set(cc))), tt)] += 1
print(f"conductor-2 (cols-set, target) patterns: {dict(bot2)}")
print(f"conductor-4 patterns (top 6): "
      f"{sorted(bot4.items(), key=lambda kv: -kv[1])[:6]}")

print("\n== C-letter proper-coset kernels (three examples) ==")
def solve_affine(cols, t):
    rows, kernel = [], []
    for i, v in enumerate(cols):
        combo = 1 << i
        for bv, bc in rows:
            if v ^ bv < v:
                v ^= bv; combo ^= bc
        if v:
            rows.append((v, combo)); rows.sort(key=lambda rc: -rc[0])
        else:
            kernel.append(combo)
    combo = 0
    for bv, bc in rows:
        if t ^ bv < t:
            t ^= bv; combo ^= bc
    return (t == 0), combo, kernel

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

shown = 0
seen_states = set()
for S in members:
    mv = [0] * 16
    for s in S:
        mv[s % 16] += 1
    if sum(1 for v in mv if v == 1) != 4 or tuple(mv) in seen_states:
        continue
    seen_states.add(tuple(mv))
    cells1 = [u for u in range(16) if mv[u] == 1]
    cells2 = [u for u in range(16) if mv[u] == 2]
    E1 = E2 = E3 = 0
    pts = cells1 + cells2 + [u + 16 for u in cells2]
    for a in pts:
        E3 ^= rot(E2, a, 32); E2 ^= rot(E1, a, 32); E1 ^= 1 << a
    colsL = []
    for u in cells1:
        e1, e2 = E1 ^ (1 << u), 0
        # recompute E2 without u cheaply: remove u
        e1b, e2b, e3b = E1, E2, E3
        e1b ^= 1 << u; e2b ^= rot(e1b, u, 32); e3b ^= rot(e2b, u, 32)
        t2 = rot(e2b, u, 32)
        colsL.append(t2 ^ rot(t2, 16, 32))
    ok, part, kernel = solve_affine(colsL, E3)
    if ok and kernel and len(kernel) < len(cells1):
        gaps = [(cells1[i], cells1[j]) for i in range(4) for j in range(i+1, 4)]
        print(f"state mult2={cells2} free={cells1}: dim={len(kernel)}, "
              f"kernel(d-combos)={[bin(k) for k in kernel]}, free-cell gaps mod 16: "
              f"{[ (b-a)%16 for a,b in gaps]}")
        shown += 1
        if shown >= 3:
            break
