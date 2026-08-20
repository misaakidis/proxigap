#!/usr/bin/env python3
# ROUND 438: classify the certificate collisions at n=32, j*=7 by the dichotomy:
#   within each multi-orbit class, for cross-orbit pairs (T, T'):
#     (a) is T' a dihedral image of T (rotation already excluded; check reflections)?
#     (b) |T ∩ T'|  (same-codeword needs the pair to share the true disagreement set;
#         two-codeword forces |T∩T'| <= m-3)
#     (c) exact same-codeword test: w_gamma mod V_T == w_gamma mod V_T' in Z[zeta_32]
import numpy as np
from collections import defaultdict, Counter

N, H, M, J = 32, 16, 14, 7
rec = np.fromfile("/tmp/claude-1000/pr436_n32.bin",
                  dtype=np.dtype([("j", "u1"), ("mask", "<u4"), ("cert", "<i4", (H,))]))
sub = rec[rec["j"] == 7]

def rot_mask(mask, r):
    m = int(mask); out = 0
    for a in range(N):
        if m >> a & 1: out |= 1 << ((a + r) % N)
    return out
def refl_mask(mask, c):
    m = int(mask); out = 0
    for a in range(N):
        if m >> a & 1: out |= 1 << ((c - a) % N)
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

classes = defaultdict(set)
for r in range(N):
    certs = shift_cert(sub["cert"], 8 * r)
    for k in range(len(sub)):
        classes[certs[k].tobytes()].add(rot_mask(sub["mask"][k], r))

# ring ops in Z[x]/(x^16+1)
def rmul(u, v):
    out = [0]*H
    for i, a in enumerate(u):
        if a:
            for k, b in enumerate(v):
                if b:
                    idx = i + k
                    if idx < H: out[idx] += a*b
                    elif idx < 2*H: out[idx-H] -= a*b
                    else: out[idx-2*H] += a*b
    return out
def xpow(c):
    v = [0]*H; c %= 2*H
    if c < H: v[c] = 1
    else: v[c-H] = -1
    return v
def locator(mask, deg_expect):
    coeffs = [[0]*H]; coeffs[0][0] = 1
    deg = 0
    for a in range(N):
        if mask >> a & 1:
            za = xpow(a)
            new = [[0]*H for _ in range(deg+2)]
            for i in range(deg+1):
                prod = rmul(za, coeffs[i])
                for k in range(H):
                    new[i][k] -= prod[k]
                    new[i+1][k] += coeffs[i][k]
            coeffs = new; deg += 1
    assert deg == deg_expect
    return coeffs
def polymod(wcoeffs, V, degV):
    # reduce w (dict deg->ring elt) mod monic V of degree degV; return remainder (list up to degV)
    wc = {d: v[:] for d, v in wcoeffs.items()}
    for d in range(max(wc), degV-1, -1):
        lead = wc.get(d)
        if lead is None or all(v == 0 for v in lead): continue
        for i in range(degV+1):
            if any(V[i]):
                prod = rmul(lead, V[i])
                tgt = wc.setdefault(d - degV + i, [0]*H)
                for k in range(H):
                    tgt[k] -= prod[k]
    return [tuple(wc.get(d, [0]*H)) for d in range(degV)]

FULL = (1 << N) - 1
def codeword(maskT, gamma):
    # c = w mod V_S, S = complement of T (degree s = 18); witness condition: deg c < 16
    S = FULL & ~maskT
    V = locator(S, N - M)
    w = {24: [0]*H, 16: gamma[:]}
    w[24] = [0]*H; w[24][0] = 1
    r = polymod(w, V, N - M)
    ok = all(all(v == 0 for v in r[d]) for d in range(16, N - M))
    return r[:16], ok

def same_codeword(mA, mB, cert):
    gamma = [-v for v in cert]                     # records store e_8(T); gamma = -e_8
    cA, okA = codeword(mA, gamma); cB, okB = codeword(mB, gamma)
    if not (okA and okB):
        return None                                # witness self-check failed
    return cA == cB

stats = Counter(); inter_hist = Counter(); checked = 0; sc_results = Counter()
import random
random.seed(438)
multi = [(key, ms) for key, ms in classes.items() if len(ms) > 8 or (min(tgrade(m) for m in ms) == 0 and len(ms) > 4)]
print(f"multi-orbit classes: {len(multi)}")
sample = random.sample(multi, min(400, len(multi)))
for key, ms in sample:
    ms = sorted(ms)
    T0 = ms[0]
    orbit0 = {rot_mask(T0, r) for r in range(N)}
    others = [m for m in ms if m not in orbit0]
    if not others: continue
    T1 = others[0]
    # (a) dihedral?
    dih = any(refl_mask(T0, c) == T1 for c in range(N))
    inter = bin(T0 & T1).count("1")
    inter_hist[inter] += 1
    stats["dihedral" if dih else "non-dihedral"] += 1
    # (c) same-codeword test on a subsample
    if checked < 150:
        cert = np.frombuffer(key, dtype=np.int32).tolist()
        sc = same_codeword(T0, T1, cert)
        verdict = "BADWITNESS" if sc is None else ("same-cw" if sc else "two-cw")
        sc_results[(tgrade(T0), verdict, inter)] += 1
        checked += 1
print("cross-orbit pair stats (one pair per sampled class):", dict(stats))
print("|T ∩ T'| histogram:", sorted(inter_hist.items()))
print(f"m - 3 = {M-3} (two-codeword bound: |T∩T'| <= {M-3})")
print("same-codeword test results (t, verdict, dihedral?):")
for k, v in sorted(sc_results.items()):
    print("  ", k, v)
