"""NS1003 §113 — THE DEPTH THEOREM FOR WALL PAIRS.  For V_d = [0,h)∖{0,d}, every layer j:
    e_j(V_d) ≡ Σ_{r=0}^{j} 1_{⟨r⟩} · [j+1−r]_{ζ^d}   (mod 2),   term r of valuation
    val(r) = [r>0]·(h − 2^{v_2 r}) + 2^{v_2 d}(2^{v_2(j+1−r)} − 1)   (∞ when d(j+1−r) ≡ 0 mod 2h).
(a) D0 holds whenever v_2(d) + v_2(j+1) < log2 h (the r = 0 term is the unique minimum): every section of the wall pair has a
    nonvanishing record at every such layer.  Checked for all (d, j) at h = 32, 64, 128 and sampled d at h = 256.
(b) the complete law: D0 fails iff 2h | d(j+1), i.e. v_2 d + v_2(j+1) ≥ log2 h + 1 (proved); equivalently the tie at the minimum is even.
(c) the antipodal wall: D0 fails exactly at the layers j ≡ 3 (mod 4) (from the explicit product of §110(e)).
Runs in ≈ 2 min."""
import sys, os, time, random
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def rot(a, s, h): s %= h; return ((a << s) | (a >> (h - s))) & ((1 << h) - 1)
def mulR(a, b, h):
    out = 0
    while b:
        c = b & -b; out ^= rot(a, c.bit_length() - 1, h); b ^= c
    return out
def eser_bits(S, h, rmax):
    ser = [1] + [0] * rmax
    for s in S:
        for r in range(min(rmax, len(S)), 0, -1): ser[r] ^= rot(ser[r - 1], s, h)
    return ser
def ind(pred, h): return sum(1 << x for x in range(h) if pred(x))
def v2(x): return (x & -x).bit_length() - 1
def qint(n, d, h):   # [n]_{ζ^d} mod 2 in ζ-bits
    out = 0
    for l in range(n): out ^= rot(1, d * l, h)
    return out
random.seed(5)
for h in (32, 64, 128, 256):
    k = h.bit_length() - 1
    ds = list(range(1, h)) if h <= 128 else sorted(set([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192] + random.sample(range(1, h), 6)))
    sub = [0] + [ind(lambda x, r=r: x % (r & -r) == 0, h) for r in range(1, h)]
    okf = True; oka = True; okb = True; okc = True; conv = True; n_fail = 0; tot = 0
    for d in ds:
        V = [v for v in range(h) if v not in (0, d)]; EV = eser_bits(V, h, h - 2)
        delta = d & -d; a = v2(d)
        Q = [qint(n, d, h) for n in range(0, h)]
        for j in range(0, h - 2):
            tot += 1
            # formula
            pred = Q[j + 1]
            for r in range(1, j + 1): pred ^= mulR(sub[r], Q[j + 1 - r], h)
            okf = okf and pred == EV[j]
            D0 = EV[j] != 0; b = v2(j + 1)
            vals = []
            for r in range(0, j + 1):
                n = j + 1 - r
                if (d * n) % (2 * h) == 0: continue
                vr = (0 if r == 0 else h - (r & -r)) + delta * ((1 << v2(n)) - 1)
                if vr < h: vals.append(vr)
            odd = bool(vals) and sum(1 for v in vals if v == min(vals)) % 2 == 1
            if a + b < k: oka = oka and D0 and odd
            if odd: okb = okb and D0
            conv = conv and (D0 == odd)
            law = (d * (j + 1)) % (2 * h) == 0
            conv = conv and ((not D0) == law)
            if not D0: n_fail += 1
            if d == h // 2: okc = okc and (D0 == (j % 4 != 3))
    print(f"h={h}: formula e_j(V_d) ≡ Σ_r 1_<r>[j+1−r]: {okf}; (a) v2 d + v2(j+1) < k ⟹ D0: {oka}; (b) odd count ⟹ D0: {okb}, converse for all (d,j): {conv}; D0 failures {n_fail} of {tot}; (c) antipodal law j≢3(4): {okc}  [{time.time()-t0:.0f}s]", flush=True)
    check(okf and oka and okb and okc, f"depth theorem h={h}")
    if h <= 128: check(conv, f"converse h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
