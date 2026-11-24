"""MDS(3) defects by additive structure. RS on mu_N, D checks, supports of size e (disjoint triples E1,E2,E3).
Defect: rank [[B1,-B2,0],[B1,0,-B3]] < 3e (B_i = D x e columns h_x). Requires D < 3e <= 2D and 2e > D (D=5, e=3).
Classes of a triple (exponent sets): 'fold' = the union contains an antipodal pair {i, i+N/2}; 'reflection' = some
c with i -> c - i preserving each E_j; 'other' = neither. Additive energy of the union I: #{(a,b,c,d) in I^4 :
a+b = c+d mod N}. Counts defects in characteristic 0 (p ~ 2^30) and accidental defects (defect mod p, none in char 0)
at small split primes. Rotation representatives (0 in E1).
usage: python3 additive_mds3.py N D e p_char0 p1 p2 ...
"""
import sys, itertools
import numpy as np
from collections import Counter, defaultdict

N, D, e, P0 = map(int, sys.argv[1:5]); smallp = list(map(int, sys.argv[5:]))
subs = list(itertools.combinations(range(N), e))
import random, os
SAMPLE = int(os.environ.get("SAMPLE", "0"))
cfg = []
if SAMPLE:
    rng = random.Random(85)
    # stratified: half unconstrained random triples, half forced pair-free (no antipodal pair in the union)
    while len(cfg) < SAMPLE:
        if len(cfg) % 2 == 0:
            pts = rng.sample(range(N), 3 * e)
        else:
            cls = rng.sample(range(N // 2), 3 * e); pts = [c + (N // 2) * rng.randrange(2) for c in cls]
        rng.shuffle(pts); cfg.append(tuple(pts))
else:
    for E1 in subs:
        if E1[0] != 0: continue
        rest = [S for S in subs if not set(S) & set(E1)]
        for E2, E3 in itertools.combinations(rest, 2):
            if not set(E2) & set(E3): cfg.append(E1 + E2 + E3)
cfg = np.array(cfg, dtype=np.int64)
print("triples (rotation reps):", len(cfg), flush=True)

def label(row):
    I = set(row.tolist()); E = [set(row[0:e].tolist()), set(row[e:2*e].tolist()), set(row[2*e:].tolist())]
    if any((i + N // 2) % N in I for i in I): return 'fold'
    for c in range(N):
        if all({(c - i) % N for i in S} == S for S in E): return 'reflection'
    return 'other'
def energy(row):
    I = row.tolist(); s = Counter((a + b) % N for a in I for b in I)
    return sum(v * v for v in s.values())
labels = np.array([label(r) for r in cfg]); en = np.array([energy(r) for r in cfg])

def root(p):
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
    return pow(g, (p - 1) // N, p)

def batched_rank(M, p):
    """M: (B, R, C) int64 mod p -> ranks (B,)"""
    M = M % p; B, R, C = M.shape; rk = np.zeros(B, dtype=np.int64); ar = np.arange(B)
    for col in range(C):
        # candidate pivot rows: index >= rk with nonzero entry in col
        rows = np.arange(R)[None, :]
        cand = (M[:, :, col] != 0) & (rows >= rk[:, None])
        has = cand.any(1)
        piv = np.where(has, cand.argmax(1), 0)
        # swap pivot row into position rk
        idx = np.where(has)[0]
        if len(idx) == 0: continue
        r0 = rk[idx]; r1 = piv[idx]
        tmp = M[idx, r0, :].copy(); M[idx, r0, :] = M[idx, r1, :]; M[idx, r1, :] = tmp
        pv = M[idx, r0, col]
        inv = np.ones_like(pv); b = pv.copy(); ex = p - 2
        while ex:
            if ex & 1: inv = inv * b % p
            b = b * b % p; ex >>= 1
        M[idx, r0, :] = M[idx, r0, :] * inv[:, None] % p
        f = M[idx, :, col].copy(); f[np.arange(len(idx)), r0] = 0
        M[idx] = (M[idx] - f[:, :, None] * M[idx, r0, :][:, None, :]) % p
        rk[idx] += 1
    return rk

def defects(p):
    w = root(p); pw = np.array([[pow(w, (i * j) % N, p) for i in range(N)] for j in range(1, D + 1)], dtype=np.int64)  # D x N
    out = np.zeros(len(cfg), dtype=bool); CH = 100000
    for s in range(0, len(cfg), CH):
        c = cfg[s:s + CH]
        B1 = pw[:, c[:, 0:e]].transpose(1, 0, 2); B2 = pw[:, c[:, e:2*e]].transpose(1, 0, 2); B3 = pw[:, c[:, 2*e:]].transpose(1, 0, 2)
        Z = np.zeros_like(B1)
        top = np.concatenate([B1, (-B2) % p, Z], axis=2); bot = np.concatenate([B1, Z, (-B3) % p], axis=2)
        M = np.concatenate([top, bot], axis=1)
        out[s:s + CH] = batched_rank(M, p) < 3 * e
    return out

d0 = defects(P0)
print(f"char-0 proxy p={P0}: defects by class:", {k: int(((labels == k) & d0).sum()) for k in ('fold', 'reflection', 'other')},
      "| class sizes:", {k: int((labels == k).sum()) for k in ('fold', 'reflection', 'other')}, flush=True)
emin = en.min()
for k in ('fold', 'reflection', 'other'):
    sel = labels == k
    if sel.any():
        print(f"  {k}: mean energy all={en[sel].mean():.1f}, mean energy of char-0 defects={en[sel & d0].mean() if (sel & d0).any() else float('nan'):.1f}, min energy={en[sel].min()}")
for p in smallp:
    dp = defects(p); acc = dp & ~d0
    print(f"p={p}: accidental defects by class:", {k: int(((labels == k) & acc).sum()) for k in ('fold', 'reflection', 'other')}, flush=True)
