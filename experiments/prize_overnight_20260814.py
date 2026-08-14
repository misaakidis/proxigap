#!/usr/bin/env python3
r"""OVERNIGHT INSTRUMENT (Round 10) -- proximity-prize exploration suite.

Self-contained: python3 + numpy only. Run on a laptop, e.g.:

    python3 prize_overnight_20260814.py --hours 8
    python3 prize_overnight_20260814.py --parts D --hours 1     # just the laws
    python3 prize_overnight_20260814.py --parts AF --hours 4

Output: overnight_results.jsonl (append-only, resume-safe: re-running skips
completed work) + printed summaries.  SEND BACK: the .jsonl file and the
final printed summary block.

Parts (all exact computations; no heuristics in the engines):
  A  detachment sweep: B-statistics of random/structured/hill-climbed lines
     across (n,k,s) grids spanning the GV crossing.  Exhaustive witness
     enumeration via the support-side syndrome engine (numpy-batched).
  B  hidden arithmetic of measured bad sets (character bias, subgroup
     concentration) vs null models.
  C  witness-geometry census for high-B lines: unions, overlaps, antipodal
     content, twisted rank U, deficiency, qualifying triples.
  D  three complete m-term resonance laws by exhaustive scan below proved
     ceilings: (7,16) to 7^8, (9,16) to 9^8, (3,32) to 3^16.
  E  trace-span formula hunt + rank-growth curves rank_U(b).
  F  rigidity->entropy transition: sweep k at fixed (n,s).
"""
import argparse
import json
import math
import os
import sys
import time
from itertools import combinations

import numpy as np

Q = 97
OUT = "overnight_results.jsonl"
T_START = time.time()
DEADLINE = None
DONE = set()


def log(rec):
    rec["t"] = round(time.time() - T_START, 1)
    with open(OUT, "a") as f:
        f.write(json.dumps(rec) + "\n")


def timeleft():
    return DEADLINE - time.time()


# ---------------- number theory utils ------------------------------------
def is_prime(nn):
    if nn < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if nn % p == 0:
            return nn == p
    d, r = nn - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, nn)
        if x in (1, nn - 1):
            continue
        for _ in range(r - 1):
            x = x * x % nn
            if x == nn - 1:
                break
        else:
            return False
    return True


def sieve(limit):
    bs = bytearray([1]) * (limit + 1)
    bs[0] = bs[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(bs[i * i::i]))
    return bs


def mk_domain(q, n):
    def ok(g):
        if pow(g, n, q) != 1:
            return False
        for p in (2, 3):
            if n % p == 0 and pow(g, n // p, q) == 1:
                return False
        return True
    for g in range(2, q):
        if ok(g):
            return np.array([pow(g, i, q) for i in range(n)],
                            dtype=np.int64)
    raise ValueError


def arr_pow(a, e, q):
    r = np.ones_like(a)
    b = a % q
    while e:
        if e & 1:
            r = r * b % q
        b = b * b % q
        e >>= 1
    return r


# ---------------- the support-side syndrome engine ------------------------
def line_scan(f1, f2, dom, k, s, chunk=120000, want_wit=False):
    """Exhaustive over agreement sets S (|S| = k+s).  Returns
    (pages dict gamma->count, spine count, wit dict gamma->one S)."""
    n = len(dom)
    m = k + s
    pages, wit = {}, {}
    spine = 0
    f1 = np.asarray(f1, dtype=np.int64)
    f2 = np.asarray(f2, dtype=np.int64)
    it = combinations(range(n), m)
    while True:
        blk = []
        for S in it:
            blk.append(S)
            if len(blk) >= chunk:
                break
        if not blk:
            break
        idx = np.array(blk, dtype=np.int64)
        xs = dom[idx]                                    # (c, m)
        diff = (xs[:, :, None] - xs[:, None, :]) % Q
        diff[:, np.arange(m), np.arange(m)] = 1
        P = np.ones((len(blk),), dtype=np.int64)
        Pm = np.ones((len(blk), m), dtype=np.int64)
        for j in range(m):
            Pm = Pm * diff[:, :, j] % Q
        c = arr_pow(Pm, Q - 2, Q)                        # (c, m)
        F1 = f1[idx]
        F2 = f2[idx]
        u = np.empty((len(blk), s), dtype=np.int64)
        v = np.empty((len(blk), s), dtype=np.int64)
        xj = np.ones_like(xs)
        for j in range(s):
            u[:, j] = (c * F1 * xj % Q).sum(1) % Q
            v[:, j] = (c * F2 * xj % Q).sum(1) % Q
            xj = xj * xs % Q
        uz = ~u.any(1)
        vz = ~v.any(1)
        spine += int((uz & vz).sum())
        act = ~vz
        if act.any():
            ua, va = u[act], v[act]
            j0 = (va != 0).argmax(1)
            r = np.arange(len(va))
            g = (-ua[r, j0] * arr_pow(va[r, j0], Q - 2, Q)) % Q
            par = ~((ua + g[:, None] * va) % Q).any(1)
            gs = g[par]
            rows = idx[act][par]
            for gg, cnt in zip(*np.unique(gs, return_counts=True)):
                pages[int(gg)] = pages.get(int(gg), 0) + int(cnt)
            if want_wit:
                for ii, gg in enumerate(gs):
                    if int(gg) not in wit:
                        wit[int(gg)] = rows[ii].tolist()
        if len(blk) < chunk:
            break
    return pages, spine, wit


def selftest():
    n, k, t, s = 16, 8, 6, 2
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(0)
    f1 = rng.integers(0, Q, n)
    f2 = rng.integers(0, Q, n)
    pages, spine, _ = line_scan(f1, f2, dom, k, s)
    # independent check via polynomial/Hankel route on 200 sampled S
    winv = pow(int(dom[1]), Q - 2, Q)
    ninv = pow(n % Q, Q - 2, Q)
    pw = [pow(winv, j, Q) for j in range(n)]
    def hb(f):
        return [sum(int(f[i]) * pw[(i * j) % n] for i in range(n))
                * ninv % Q for j in range(k, n)]
    A, Bw = hb(f1), hb(f2)
    HA = np.array([[A[i + j] for j in range(t + 1)] for i in range(s)],
                  dtype=np.int64)
    HB = np.array([[Bw[i + j] for j in range(t + 1)] for i in range(s)],
                  dtype=np.int64)
    pages2 = {}
    for T in combinations(range(n), t):
        poly = [1]
        for i in T:
            r0 = pow(int(dom[i]), Q - 2, Q)
            poly = [(a - r0 * b) % Q
                    for a, b in zip(poly + [0], [0] + poly)]
        D = np.array(list(reversed(poly)), dtype=np.int64)
        u, v = HA @ D % Q, HB @ D % Q
        if not v.any():
            continue
        i0 = int(np.nonzero(v)[0][0])
        g = (-int(u[i0]) * pow(int(v[i0]), Q - 2, Q)) % Q
        if not ((u + g * v) % Q).any():
            pages2[g] = pages2.get(g, 0) + 1
    assert set(pages) == set(pages2), "ENGINE MISMATCH"
    print(f"[selftest] engines agree: B = {len(pages)} pages  OK")


# ---------------- line families -------------------------------------------
def fam_random(rng, n):
    return rng.integers(0, Q, n), rng.integers(0, Q, n)


def fam_planted(rng, n, t):
    T0 = sorted(rng.choice(n, size=min(t + 1, n), replace=False).tolist())
    gams = rng.choice(np.arange(1, Q), size=len(T0), replace=False)
    f1 = np.zeros(n, dtype=np.int64)
    f2 = np.zeros(n, dtype=np.int64)
    f2[T0] = 1
    f1[T0] = (-gams) % Q
    return f1, f2


def fam_descended(rng, n, k, h, dom):
    if h <= k or n % h:
        return None
    M = n // h
    wval = arr_pow(dom, h, Q)
    ws = sorted(set(int(x) for x in wval))
    f1 = np.zeros(n, dtype=np.int64)
    f2 = np.zeros(n, dtype=np.int64)
    for f in (f1, f2):
        P = {(r, w): int(rng.integers(0, Q)) for r in range(k) for w in ws}
        for i in range(n):
            x, w = int(dom[i]), int(wval[i])
            f[i] = sum(P[(r, w)] * pow(x, r, Q) for r in range(k)) % Q
    return f1, f2


def fam_halfcircle(rng, n, k, dom):
    c1 = np.array([sum(int(rng.integers(0, Q)) * pow(int(x), j, Q)
                       for j in range(k)) % Q for x in dom], dtype=np.int64)
    c2 = np.array([sum(int(rng.integers(0, Q)) * pow(int(x), j, Q)
                       for j in range(k)) % Q for x in dom], dtype=np.int64)
    f1, f2 = c1.copy(), c2.copy()
    for i in range(1, n, 2):
        f1[i] = int(rng.integers(0, Q))
        f2[i] = int(rng.integers(0, Q))
    return f1, f2


def hillclimb(rng, n, k, s, dom, steps):
    f1, f2 = fam_random(rng, n)
    best, _, _ = line_scan(f1, f2, dom, k, s)
    bestB = len(best)
    for _ in range(steps):
        g1, g2 = f1.copy(), f2.copy()
        for _ in range(1 + int(rng.integers(0, 2))):
            tgt = g1 if rng.integers(0, 2) else g2
            tgt[int(rng.integers(0, n))] = int(rng.integers(0, Q))
        pages, _, _ = line_scan(g1, g2, dom, k, s)
        if len(pages) >= bestB:
            f1, f2, bestB = g1, g2, len(pages)
    return f1, f2, bestB


# ---------------- rank / census utils -------------------------------------
def rref_rank(rows):
    rows = [list(map(int, r)) for r in rows]
    if not rows:
        return 0
    cols = len(rows[0])
    rk = 0
    for c0 in range(cols):
        pr = next((r for r in range(rk, len(rows)) if rows[r][c0] % Q),
                  None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        iv = pow(rows[rk][c0], Q - 2, Q)
        rows[rk] = [x * iv % Q for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][c0] % Q:
                fct = rows[r][c0]
                rows[r] = [(x - fct * y) % Q
                           for x, y in zip(rows[r], rows[rk])]
        rk += 1
        if rk == len(rows):
            break
    return rk


def twisted_rows(T, gam, dom, L, s):
    poly = [1]
    for i in T:
        r0 = pow(int(dom[i]), Q - 2, Q)
        poly = [(a - r0 * b) % Q for a, b in zip(poly + [0], [0] + poly)]
    lam = list(reversed(poly))
    out = []
    for j in range(s):
        vec = [0] * j + lam + [0] * (L - len(lam) - j)
        out.append([x % Q for x in vec] + [x * gam % Q for x in vec])
    return out


def census(pages_wit, n, k, s, dom):
    L = n - k
    items = list(pages_wit.items())
    Ts = {g: sorted(set(range(n)) - set(S)) for g, S in items}
    rows = []
    for g, S in items:
        rows += twisted_rows(Ts[g], g, dom, L, s)
    rk = rref_rank(rows)
    B = len(items)
    Ss = [set(S) for _, S in items]
    uni, anti = [], 0
    for i in range(min(B, 60)):
        for j in range(i + 1, min(B, 60)):
            uni.append(len(Ss[i] | Ss[j]))
    half = n // 2
    for _, S in items:
        anti += sum(1 for x in S if (x + half) % n in S)
    qual = 0
    idxs = range(min(B, 40))
    for a, b, c0 in combinations(idxs, 3):
        TU = set(Ts[items[a][0]]) | set(Ts[items[b][0]]) \
            | set(Ts[items[c0][0]])
        if len(TU) <= L - 1:
            qual += 1
    return dict(B=B, rankU=rk, ambient=2 * L, defic=B * s - rk,
                mean_wit_union=(float(np.mean(uni)) if uni else None),
                antipodal_pairs_per_wit=anti / max(B, 1), qual_triples=qual)


# ================= PART A (+C integrated) =================================
def part_A(budget):
    print(f"\n=== PART A: detachment sweep ({budget/60:.0f} min) ===")
    t_end = time.time() + budget
    cfgs = []
    for nn, ks in ((16, (4, 8, 12)), (32, (4,))):
        for k in ks:
            smax = 6 if nn == 16 else 5
            for s in range(1, smax + 1):
                t = nn - k - s
                m = k + s
                if t < 1 or m > (14 if nn == 16 else 9):
                    continue
                cfgs.append((nn, k, s))
    for nn, k, s in cfgs:
        key = f"A:{nn}:{k}:{s}"
        if key in DONE:
            continue
        if time.time() > t_end:
            print("  [A] out of time")
            break
        dom = mk_domain(Q, nn)
        t = nn - k - s
        mu = math.comb(nn, t) / Q ** s
        rng = np.random.default_rng(hash(key) % 2 ** 31)
        NL = 400 if nn == 16 else 24
        Bs, occmax, badsets = [], 0, []
        t0 = time.time()
        for i in range(NL):
            if time.time() > t_end:
                break
            f1, f2 = fam_random(rng, nn)
            pages, spine, _ = line_scan(f1, f2, dom, k, s)
            Bs.append(len(pages))
            if pages:
                occmax = max(occmax, max(pages.values()))
                badsets.append(sorted(pages))
        strB = {}
        for name, mk in (("planted", lambda: fam_planted(rng, nn, t)),
                         ("half", lambda: fam_halfcircle(rng, nn, k, dom)),
                         ("desc8", lambda: fam_descended(rng, nn, k, 8, dom)),
                         ("desc16", lambda: fam_descended(rng, nn, k, 16,
                                                          dom))):
            r = mk()
            if r is None:
                continue
            pages, spine, wit = line_scan(*r, dom, k, s, want_wit=True)
            strB[name] = len(pages)
            if len(pages) > 3 and len(pages) >= max(Bs, default=0):
                log(dict(part="C", cfg=key, family=name,
                         **census(wit, nn, k, s, dom)))
        hcB = None
        if nn == 16 and time.time() < t_end:
            _, _, hcB = hillclimb(rng, nn, k, s, dom,
                                  steps=250 if s <= 3 else 120)
        Bs = np.array(Bs) if Bs else np.array([0])
        rec = dict(part="A", n=nn, k=k, s=s, mu=mu, NL=int(len(Bs)),
                   B_mean=float(Bs.mean()), B_var=float(Bs.var()),
                   B_max_random=int(Bs.max()), B_structured=strB,
                   B_hillclimb=hcB, occ_max=occmax,
                   poisson_floor=Q * (1 - math.exp(-mu)),
                   badsets=badsets[:40], secs=round(time.time() - t0, 1))
        log(rec)
        print(f"  A {key}: mu={mu:.2e} Bmean={rec['B_mean']:.2f} "
              f"Bmax={rec['B_max_random']} str={strB} hc={hcB} "
              f"floor={rec['poisson_floor']:.2f}")


# ================= PART B ================================================
def part_B(budget):
    print(f"\n=== PART B: bad-set arithmetic ({budget/60:.0f} min) ===")
    if not os.path.exists(OUT):
        return
    sets_by_cfg = {}
    with open(OUT) as f:
        for ln in f:
            r = json.loads(ln)
            if r.get("part") == "A" and r.get("badsets"):
                sets_by_cfg.setdefault((r["n"], r["k"], r["s"]),
                                       []).extend(r["badsets"])
    g0 = next(g for g in range(2, Q)
              if all(pow(g, 96 // p, Q) != 1 for p in (2, 3)))
    dlog = {pow(g0, i, Q): i for i in range(96)}
    for cfg, sets in sets_by_cfg.items():
        sets = [s for s in sets if len(s) >= 5][:200]
        if not sets:
            continue
        mb, ab, nb = [], [], []
        rng = np.random.default_rng(7)
        for bs in sets:
            v = np.zeros(96)
            for g in bs:
                if g:
                    v[dlog[g]] += 1
            sp = np.abs(np.fft.fft(v))[1:]
            mb.append(float(sp.max() / math.sqrt(len(bs))))
            w = np.zeros(Q)
            for g in bs:
                w[g] += 1
            ab.append(float(np.abs(np.fft.fft(w))[1:].max()
                            / math.sqrt(len(bs))))
            null = rng.choice(Q, size=len(bs), replace=False)
            wn = np.zeros(Q)
            for g in null:
                wn[g] += 1
            nb.append(float(np.abs(np.fft.fft(wn))[1:].max()
                            / math.sqrt(len(bs))))
        rec = dict(part="B", cfg=list(cfg), nsets=len(sets),
                   mult_bias_mean=float(np.mean(mb)),
                   add_bias_mean=float(np.mean(ab)),
                   null_bias_mean=float(np.mean(nb)))
        log(rec)
        print(f"  B {cfg}: mult={rec['mult_bias_mean']:.2f} "
              f"add={rec['add_bias_mean']:.2f} "
              f"null={rec['null_bias_mean']:.2f}  (units of sqrt(B))")


# ================= PART D ================================================
def order_elt(p, n):
    for _ in range(200):
        x = np.random.randint(2, p - 1)
        z = pow(int(x), (p - 1) // n, p)
        if pow(z, n // 2, p) != 1:
            return z
    return None


def part_D(budget):
    print(f"\n=== PART D: complete m-term laws ({budget/60:.0f} min) ===")
    t_end = time.time() + budget
    LIM9 = 9 ** 8
    LIM7 = 7 ** 8
    LIM3 = 3 ** 16
    lim = max(LIM9, LIM3)
    print(f"  sieving to {lim} ...")
    bs = sieve(lim)
    laws = [("7_16", 16, LIM7, 3), ("9_16", 16, LIM9, 4),
            ("3_32", 32, LIM3, 1)]
    for tag, nn, LIM, half in laws:
        key = f"D:{tag}"
        if key in DONE:
            print(f"  {tag}: already complete, skipping")
            continue
        if time.time() > t_end:
            print("  [D] out of time")
            break
        found = []
        t0 = time.time()
        cnt = 0
        for p in range(nn + 1, LIM + 1, nn):
            if not bs[p]:
                continue
            cnt += 1
            z = order_elt(p, nn)
            if z is None:
                continue
            roots = [1]
            for _ in range(nn - 1):
                roots.append(roots[-1] * z % p)
            if half == 1:
                rs = set(roots)
                hit = any((-1 - r) % p in rs for r in roots)
            else:
                sums = {}
                for comb in combinations(range(nn + half - 1), half):
                    idx = [c - i for i, c in enumerate(comb)]
                    v = sum(roots[i] for i in idx) % p
                    sums[v] = comb
                hit = any((-1 - u) % p in sums for u in sums)
            if hit:
                found.append(p)
                log(dict(part="D", law=tag, sporadic_p=p))
        secs = time.time() - t0
        rec = dict(part="D", law=tag, complete=True, ceiling=LIM,
                   admissible=cnt, sporadics=found, count=len(found),
                   maxp=(max(found) if found else None), secs=round(secs))
        log(rec)
        print(f"  {tag}: COMPLETE. {len(found)} sporadic primes of {cnt} "
              f"admissible; max = {rec['maxp']}  ({secs:.0f}s)")
        print(f"    list: {found[:40]}{' ...' if len(found) > 40 else ''}")


# ================= PART E ================================================
def part_E(budget):
    print(f"\n=== PART E: span hunt + rank growth ({budget/60:.0f} min) ===")
    t_end = time.time() + budget
    for nn, k, s, h in ((32, 2, 6, 8), (32, 2, 6, 4), (32, 2, 6, 16),
                        (16, 4, 2, 8)):
        if time.time() > t_end:
            break
        key = f"E:{nn}:{k}:{s}:{h}"
        if key in DONE:
            continue
        dom = mk_domain(Q, nn)
        L = nn - k
        rng = np.random.default_rng(hash(key) % 2 ** 31)
        r = fam_descended(rng, nn, k, h, dom)
        if r is None:
            continue
        pages, spine, wit = line_scan(*r, dom, k, s, want_wit=True) \
            if nn == 16 else (None, None, None)
        if nn == 32:
            # crossing-calculus catch list (exact for M < k+s)
            f1, f2 = r
            wval = arr_pow(dom, h, Q)
            gam_wit = {}
            ws = sorted(set(int(x) for x in wval))
            cosets = {w: [i for i in range(nn) if int(wval[i]) == w]
                      for w in ws}
            for w0 in ws:
                for i in range(nn):
                    w = int(wval[i])
                    if w == w0:
                        continue
                    x = int(dom[i])
                    cw0 = cosets[w0]
                    a = (int(f1[i]) - (int(f1[cw0[0]])))
                    # per-coset affine coefficients from two points
                    x0, x1 = int(dom[cw0[0]]), int(dom[cw0[1]])
                    for f, arr in ((f1, 'a'), (f2, 'b')):
                        pass
                    def coef(f):
                        c1 = (int(f[cw0[0]]) - int(f[cw0[1]])) \
                            * pow((x0 - x1) % Q, Q - 2, Q) % Q
                        c0 = (int(f[cw0[0]]) - c1 * x0) % Q
                        return c0, c1
                    (a0, a1), (b0, b1) = coef(f1), coef(f2)
                    aa = (int(f1[i]) - (a0 + a1 * x)) % Q
                    bb = (int(f2[i]) - (b0 + b1 * x)) % Q
                    if bb and not (aa == 0 and bb == 0):
                        g = (-aa) * pow(bb, Q - 2, Q) % Q
                        if g not in gam_wit:
                            S = cw0[1:] + [i]
                            gam_wit[g] = S
            wit = gam_wit
        B = len(wit)
        rows = []
        order = list(wit.items())
        rng.shuffle(order)
        curve = []
        for g, S in order:
            T = sorted(set(range(nn)) - set(S))
            rows += twisted_rows(T, g, dom, L, s)
            if len(rows) // s in (1, 2, 3, 5, 8, 12, 18, 26, 40, 60, B):
                curve.append((len(rows) // s, rref_rank(rows)))
        rec = dict(part="E", n=nn, k=k, s=s, h=h, B=B,
                   rank_growth=curve, ambient=2 * L)
        log(rec)
        print(f"  E {key}: B={B} rank-growth {curve}")


# ================= PART F ================================================
def part_F(budget):
    print(f"\n=== PART F: k-transition ({budget/60:.0f} min) ===")
    t_end = time.time() + budget
    nn, s = 16, 2
    dom = mk_domain(Q, nn)
    for k in (2, 4, 6, 8, 10, 12):
        key = f"F:{k}"
        if key in DONE or time.time() > t_end:
            continue
        t = nn - k - s
        mu = math.comb(nn, t) / Q ** s
        rng = np.random.default_rng(k)
        Bs = []
        for _ in range(600):
            f1, f2 = fam_random(rng, nn)
            pages, _, _ = line_scan(f1, f2, dom, k, s)
            Bs.append(len(pages))
        _, _, hcB = hillclimb(rng, nn, k, s, dom, steps=200)
        rec = dict(part="F", n=nn, k=k, s=s, mu=mu,
                   B_mean=float(np.mean(Bs)), B_max=int(np.max(Bs)),
                   B_hillclimb=hcB,
                   floor=Q * (1 - math.exp(-mu)),
                   rigidity_n_k1=nn ** (k + 1))
        log(rec)
        print(f"  F k={k}: mu={mu:.2e} Bmean={rec['B_mean']:.2f} "
              f"Bmax={rec['B_max']} hc={hcB} floor={rec['floor']:.2f}")


# ================= main ==================================================
def main():
    global DEADLINE
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=8.0)
    ap.add_argument("--parts", type=str, default="DABEF")
    ap.add_argument("--out", type=str, default=OUT)
    args = ap.parse_args()
    globals()["OUT"] = args.out
    DEADLINE = time.time() + args.hours * 3600
    if os.path.exists(args.out):
        with open(args.out) as f:
            for ln in f:
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                if r.get("part") == "A":
                    DONE.add(f"A:{r['n']}:{r['k']}:{r['s']}")
                if r.get("part") == "D" and r.get("complete"):
                    DONE.add(f"D:{r['law']}")
                if r.get("part") == "E":
                    DONE.add(f"E:{r['n']}:{r['k']}:{r['s']}:{r['h']}")
                if r.get("part") == "F":
                    DONE.add(f"F:{r['k']}")
        print(f"[resume] {len(DONE)} completed units found in {args.out}")
    selftest()
    total = args.hours * 3600
    weights = dict(D=0.15, A=0.55, B=0.05, E=0.15, F=0.10)
    for p in args.parts:
        w = weights.get(p, 0.1)
        budget = min(w * total, max(timeleft(), 0))
        if budget <= 0:
            break
        {"A": part_A, "B": part_B, "D": part_D,
         "E": part_E, "F": part_F}.get(p, lambda b: None)(budget)
    print(f"\nDONE in {(time.time()-T_START)/60:.0f} min. "
          f"Send back: {args.out} (+ this printed output).")


if __name__ == "__main__":
    main()
