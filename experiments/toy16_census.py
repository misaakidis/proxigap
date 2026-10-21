"""Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 2): every binomial pencil, every rung, characteristic 0 and mod p.

Code RS[F, mu_16, k = 8], syndromes s_j(u) = sum_x u(x) x^j for j = 1..8 (the word x^i has syndrome 16 e_{16-i}).
Rung a (margin), t = 8 - a. For an error set T with locator sigma_T = prod (z - x), the window of a syndrome s is the
a x (t+1) Hankel product A_T(s)[r] = sum_i sigma_T[i] s_{r+i}, r = 1..a. A challenge gamma is bad for the line (u, w)
with error set T iff the 2 x a matrix [A_T(s_u), A_T(s_w)] has rank one and A_T(s_w) != 0; then gamma = -A_T(s_u)/A_T(s_w).
Lambda(u, w; a) = number of distinct bad gamma.

Class: every pencil (s_u, s_w) whose two syndromes have support <= 2 with coefficients in mu_16 (the "binomial pencils"),
reduced modulo rotation x -> zeta x, reversal j -> 9 - j, Galois zeta -> zeta^c and scaling of s_u and s_w.
Characteristic 0 is computed exactly in Z[zeta_16] through the 8 embeddings modulo P0 = 469762049 (all window minors have
coefficients far below P0/2, so a minor is zero iff it vanishes in all 8 embeddings); the named prime is p = 114689 with
all 8 embeddings (= the 8 Galois-conjugate lines). Output: JSON with per-rung maxima, histograms and the extremal lines.
Usage: python3 toy16_census.py OUT.json        (about 5-10 minutes)
"""
import itertools, json, sys, time
import numpy as np

N, K, M = 16, 8, 8
P0, P = 469762049, 114689


def root16(q):
    for h in range(2, q):
        g = pow(h, (q - 1) // 16, q)
        if pow(g, 8, q) != 1:
            return g


def embeddings(q):
    g = root16(q)
    return [pow(g, j, q) for j in range(1, 16, 2)]  # zeta -> g^j, j odd


EMB = [(P0, z) for z in embeddings(P0)] + [(P, z) for z in embeddings(P)]
NE = len(EMB)
MODS = np.array([q for q, _ in EMB], dtype=np.int64)


def sigma_table(t):
    """sigma[e, T, i] = coefficient of z^i in prod_{x in T}(z - zeta^x) under embedding e."""
    Ts = list(itertools.combinations(range(N), t))
    out = np.zeros((NE, len(Ts), t + 1), dtype=np.int64)
    for e, (q, z) in enumerate(EMB):
        pw = [pow(z, i, q) for i in range(N)]
        for n_, T in enumerate(Ts):
            c = [1]
            for x in T:
                r = pw[x]
                c = [((c[i - 1] if i >= 1 else 0) - r * (c[i] if i < len(c) else 0)) % q for i in range(len(c) + 1)]
            out[e, n_] = c
    return Ts, out


def modpow(b, ex, q):
    r = np.ones_like(b)
    b = b % q
    while ex:
        if ex & 1:
            r = r * b % q
        b = b * b % q
        ex >>= 1
    return r


def window(sig, s, a, t):
    """s: list of (j, exp) with coefficient zeta^exp at syndrome position j (1..8). Returns A[e, T, r]."""
    ne, nT, _ = sig.shape
    A = np.zeros((ne, nT, a), dtype=np.int64)
    for e, (q, z) in enumerate(EMB):
        for (j, ex) in s:
            c = pow(z, ex % 16, q)
            for r in range(1, a + 1):
                i = j - r
                if 0 <= i <= t:
                    A[e, :, r - 1] = (A[e, :, r - 1] + c * sig[e, :, i]) % q
    return A


def census(sig, su, sw, a, t, keep_sets=False):
    A = window(sig, su, a, t)
    B = window(sig, sw, a, t)
    q = MODS[:, None]
    rank1 = np.ones(A.shape[:2], dtype=bool)
    for r in range(a):
        for r2 in range(r + 1, a):
            rank1 &= ((A[:, :, r] * B[:, :, r2] - A[:, :, r2] * B[:, :, r]) % q) == 0
    Bnz = (B != 0).any(axis=2)
    # characteristic 0: embeddings 0..7
    bad0 = rank1[:8].all(axis=0) & Bnz[:8].any(axis=0)
    flag = int((bad0 & ~Bnz[:8].all(axis=0)).sum())  # B nonzero in Z[zeta] but zero under some embedding mod P0
    res = {}
    idx0 = np.nonzero(bad0 & Bnz[:8].all(axis=0))[0]
    if len(idx0):
        G = np.zeros((len(idx0), 8), dtype=np.int64)
        for e in range(8):
            Be, Ae = B[e, idx0], A[e, idx0]
            rs = np.argmax(Be != 0, axis=1)
            b = Be[np.arange(len(idx0)), rs]
            aa = Ae[np.arange(len(idx0)), rs]
            G[:, e] = (-aa * modpow(b, P0 - 2, P0)) % P0
        lam0 = len(np.unique(G, axis=0))
    else:
        lam0 = 0
    res["sets0"] = int(bad0.sum())
    res["lam0"] = lam0 + (1 if flag else 0) * 0
    res["flag"] = flag
    lamp, setsp = [], []
    for e in range(8, NE):
        bp = rank1[e] & Bnz[e]
        idx = np.nonzero(bp)[0]
        setsp.append(int(len(idx)))
        if len(idx):
            Be, Ae = B[e, idx], A[e, idx]
            rs = np.argmax(Be != 0, axis=1)
            b = Be[np.arange(len(idx)), rs]
            aa = Ae[np.arange(len(idx)), rs]
            g = (-aa * modpow(b, P - 2, P)) % P
            lamp.append(int(len(np.unique(g))))
        else:
            lamp.append(0)
    res["lamp"] = lamp
    res["setsp"] = setsp
    if keep_sets:
        res["badsets0"] = [list(map(int, x)) for x in idx0]
    return res


SUPPS = [(j,) for j in range(1, 9)] + [(i, j) for i in range(1, 9) for j in range(i + 1, 9)]
SCODE = {s: n for n, s in enumerate(SUPPS)}


def lines():
    """Orbit representatives of binomial pencils, as ((j, exp), ...) pairs. A two-term syndrome e_i + zeta^d e_j (i < j)
    goes to relative exponent eps*(c*d - r*(j - i)) under Galois c, rotation r and reversal (eps = -1, support j -> 9 - j)."""
    syn = [(s, 16) for s in SUPPS[:8]] + [(s, d) for s in SUPPS[8:] for d in range(16)]
    U = np.array([(SCODE[su], du, SCODE[sw], dw) for (su, du) in syn for (sw, dw) in syn
                  if not (su == sw and (len(su) == 1 or du == dw))], dtype=np.int64)
    rev_s = np.array([SCODE[tuple(sorted(9 - j for j in s))] for s in SUPPS])
    delta = np.array([0 if len(s) == 1 else s[1] - s[0] for s in SUPPS])
    best = None
    for r in range(16):
        for rev in (0, 1):
            for c in range(1, 16, 2):
                cols = []
                for (sc, dc) in ((0, 1), (2, 3)):
                    s, d = U[:, sc], U[:, dc]
                    dn = (c * d - r * delta[s]) % 16
                    if rev:
                        dn = (-dn) % 16
                        s = rev_s[s]
                    dn = np.where(d == 16, 16, dn)
                    cols += [s, dn]
                key = ((cols[0] * 17 + cols[1]) * 64 + cols[2]) * 17 + cols[3]
                best = key if best is None else np.minimum(best, key)
    reps = []
    for key in np.unique(best):
        key = int(key)
        dw = key % 17; key //= 17
        sw = key % 64; key //= 64
        du = key % 17; su = key // 17
        def syn_terms(s, d):
            s = SUPPS[s]
            return [(s[0], 0)] if len(s) == 1 else [(s[0], 0), (s[1], d)]
        reps.append((syn_terms(su, du), syn_terms(sw, dw)))
    return reps


if __name__ == "__main__":
    out = sys.argv[1]
    t0 = time.time()
    reps = lines()
    print(f"{len(reps)} orbit representatives of binomial pencils ({time.time() - t0:.0f}s)", flush=True)
    result = {"p": P, "P0": P0, "nlines": len(reps), "rungs": {}}
    for a in range(2, 8):
        t = M - a
        Ts, sig = sigma_table(t)
        rows = []
        for L in reps:
            su, sw = [list(x) for x in L]
            r = census(sig, su, sw, a, t)
            rows.append((L, r))
        lam0 = [r["lam0"] for _, r in rows]
        lamp = [max(r["lamp"]) for _, r in rows]
        flags = sum(r["flag"] for _, r in rows)
        mism = sum(1 for _, r in rows if min(r["lamp"]) != r["lam0"] or max(r["lamp"]) != r["lam0"])
        top = sorted(rows, key=lambda x: (-x[1]["lam0"], -max(x[1]["lamp"])))[:25]
        topp = sorted(rows, key=lambda x: -max(x[1]["lamp"]))[:10]
        hist0 = {int(v): int(c) for v, c in zip(*np.unique(lam0, return_counts=True))}
        histp = {int(v): int(c) for v, c in zip(*np.unique(lamp, return_counts=True))}
        result["rungs"][a] = {"t": t, "max_lam0": max(lam0), "max_lamp": max(lamp), "hist0": hist0, "histp": histp, "flags": flags, "mismatch_lines": mism,
                              "top": [{"line": L, **{k: v for k, v in r.items()}} for L, r in top],
                              "topp": [{"line": L, **{k: v for k, v in r.items()}} for L, r in topp],
                              "all": [[L, r["sets0"], r["lam0"], r["setsp"], r["lamp"]] for L, r in rows]}
        print(f"rung {a} (t={t}): max Lambda char0 = {max(lam0)}, max at p = {max(lamp)}, flags {flags}, lines with Lambda_p != Lambda_0 under some embedding: {mism}, hist0 {hist0}  ({time.time() - t0:.0f}s)", flush=True)
        json.dump(result, open(out, "w"), indent=1, default=int)
