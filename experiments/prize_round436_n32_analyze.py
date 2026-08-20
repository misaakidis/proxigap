#!/usr/bin/env python3
# ROUND 436 experiment 4: analyze the n=32 records — images per pencil (vs corpus F1),
# image-by-stratum, reflection classification at j* = 7.
import numpy as np
from collections import defaultdict

N, H, M = 32, 16, 14
rec = np.fromfile("/tmp/claude-1000/pr436_n32.bin",
                  dtype=np.dtype([("j", "u1"), ("mask", "<u4"), ("cert", "<i4", (H,))]))
print(f"records: {len(rec)}")

def rot_mask(mask, r):
    m = int(mask)
    out = 0
    for a in range(N):
        if m >> a & 1: out |= 1 << ((a + r) % N)
    return out

def tgrade(mask):
    lo, hi = mask & 0xFFFF, mask >> 16
    return M//2 - bin(lo & hi).count("1")

def shift_cert(certs, s):
    # multiply by x^s in Z[x]/(x^16+1): out[i] = ±cert[(i-s) mod 32]
    s %= 32
    idx = [(i - s) % 32 for i in range(H)]
    out = np.empty_like(certs)
    for i, jx in enumerate(idx):
        if jx < H: out[:, i] = certs[:, jx]
        else:      out[:, i] = -certs[:, jx - H]
    return out

crystal = 11440
for j in sorted(set(rec["j"].tolist())):
    sub = rec[rec["j"] == j]
    # full member set and per-stratum images via 32 rotations
    img = set(); img_t = defaultdict(set); members = set()
    for r in range(N):
        certs = shift_cert(sub["cert"], (j + 1) * r)
        for k in range(len(sub)):
            key = certs[k].tobytes()
            img.add(key)
            mrot = rot_mask(sub["mask"][k], r)
            members.add(mrot)
            img_t[tgrade(mrot)].add(key)
    print(f"j={j:>2}: |F_j|={len(members):>7}  |image|={len(img):>6}  "
          f"img by t: {sorted((t, len(s)) for t, s in img_t.items())}")

# --- reflection classification at j* = 7 ---
print("\n--- reflections at j* = 7 ---")
sub = rec[rec["j"] == 7]
members = set()
memcert = {}
for r in range(N):
    certs = shift_cert(sub["cert"], 8 * r)
    for k in range(len(sub)):
        mrot = rot_mask(sub["mask"][k], r)
        members.add(mrot)
        memcert[mrot] = certs[k].tobytes()
print(f"|F_7| reconstructed = {len(members)} (expect 723280)")

def refl_sym(mask, c):
    for a in range(N):
        if (mask >> a & 1) != (mask >> ((c - a) % N) & 1): return False
    return True

pole_refl_members = set()
per_fam = []
for c in range(0, N, 2):
    p1, p2 = (c//2) % N, (c//2 + 16) % N
    fam = [m for m in members if refl_sym(m, c) and (m >> p1 & 1) and (m >> p2 & 1)]
    imgs = {memcert[m] for m in fam}
    per_fam.append((c, len(fam), len(imgs)))
    pole_refl_members.update(fam)
polefree = set()
for c in range(N):
    for m in members:
        if refl_sym(m, c) and m not in pole_refl_members:
            # symmetric but pole-free (or odd c)
            polefree.add(m)
print("pole-reflection families (c, size, |image|):", per_fam[:4], "...")
print(f"total pole-reflection solutions: {len(pole_refl_members)}  "
      f"(raw 16*C(15,6) = {16*5005})")
print(f"other reflection-symmetric solutions (pole-free/odd-c): {len(polefree)}")
strat = defaultdict(int); strat_refl = defaultdict(int); strat_sym = defaultdict(int)
allsym = pole_refl_members | polefree
for m in members:
    t = tgrade(m); strat[t] += 1
    if m in pole_refl_members: strat_refl[t] += 1
    if m in allsym: strat_sym[t] += 1
print("stratum: total / pole-refl / any-refl-sym:")
for t in sorted(strat):
    print(f"  t={t}: {strat[t]:>7} / {strat_refl.get(t,0):>6} / {strat_sym.get(t,0):>6}")
unexplained = [m for m in members if tgrade(m) >= 2 and m not in allsym]
print(f"deep (t>=2) solutions with NO reflection symmetry: {len(unexplained)}")
