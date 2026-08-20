#!/usr/bin/env python3
# ROUND 437: the Merkle fibre law. At j* = 7, n = 32:
#  (a) deep strata (t >= 4): are cert classes EXACTLY rotation orbits (T + 4r)?
#  (b) class-size histograms per stratum; t=2 sizes /8 vs the n=16 middle-pencil
#      fibre histogram (fibres compose down the tree?).
import numpy as np
from collections import defaultdict, Counter

N, H, M = 32, 16, 14
rec = np.fromfile("/tmp/claude-1000/pr436_n32.bin",
                  dtype=np.dtype([("j", "u1"), ("mask", "<u4"), ("cert", "<i4", (H,))]))
sub = rec[rec["j"] == 7]

def rot_mask(mask, r):
    m = int(mask); out = 0
    for a in range(N):
        if m >> a & 1: out |= 1 << ((a + r) % N)
    return out

def tgrade(mask):
    lo, hi = mask & 0xFFFF, mask >> 16
    return M//2 - bin(lo & hi).count("1")

def shift_cert(certs, s):
    s %= 32
    out = np.empty_like(certs)
    for i in range(H):
        jx = (i - s) % 32
        if jx < H: out[:, i] = certs[:, jx]
        else:      out[:, i] = -certs[:, jx - H]
    return out

classes = defaultdict(list)          # cert bytes -> list of masks
for r in range(N):
    certs = shift_cert(sub["cert"], 8 * r)
    for k in range(len(sub)):
        classes[certs[k].tobytes()].append(rot_mask(sub["mask"][k], r))
print(f"classes: {len(classes)} (expect 15900)")

# (a) deep strata: class = union of (+4)-rotation orbits?
hist_by_t = defaultdict(Counter)
pure_rot = Counter(); mixed_t = 0
for key, masks in classes.items():
    ms = set(masks)
    ts = {tgrade(m) for m in ms}
    if len(ts) > 1: mixed_t += 1
    t = min(ts)
    hist_by_t[t][len(ms)] += 1
    # is ms a union of orbits under rotation by 4?
    orb_ok = all(rot_mask(m, 4) in ms for m in ms)
    if orb_ok: pure_rot[t] += 1
print(f"classes mixing strata: {mixed_t}")
for t in sorted(hist_by_t):
    hist = hist_by_t[t]
    total = sum(hist.values())
    closed = pure_rot.get(t, 0)
    print(f"t={t}: classes={total}, closed under +4 rotation: {closed}, "
          f"size histogram: {sorted(hist.items())[:8]}")

# (b) n=16 middle-pencil fibre histogram for comparison
n2, h2, m2 = 16, 8, 6
def mul_xc(v, c):
    out = [0]*h2; c %= n2
    for i in range(h2):
        j = (i - c) % n2
        if j < h2: out[i] += v[j]
        else: out[i] -= v[j-h2]
    return out
def evec(T, top):
    e = [[0]*h2 for _ in range(top+1)]; e[0][0] = 1; cnt = 0
    for c in T:
        cnt += 1
        for i in range(min(cnt, top), 0, -1):
            sh = mul_xc(e[i-1], c)
            e[i] = [a+b for a, b in zip(e[i], sh)]
    return e
from itertools import combinations
Z = tuple([0]*h2)
fib16 = Counter()
cls16 = defaultdict(int)
for T in combinations(range(n2), m2):
    e = evec(T, 4)
    if tuple(e[3]) == Z:
        cls16[tuple(e[4])] += 1
for key, sz in cls16.items():
    fib16[sz] += 1
print(f"\nn=16 middle pencil: members={sum(k*v for k,v in fib16.items())}, "
      f"classes={sum(fib16.values())}, fibre histogram: {sorted(fib16.items())}")
t2 = hist_by_t.get(2, Counter())
print(f"n=32 t=2 class sizes / 8: {sorted(Counter({k//8: v for k, v in t2.items()}).items())[:10]}")
