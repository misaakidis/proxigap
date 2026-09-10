"""NS1003 §96 — THE WALL FUNCTION (the smooth domain, 2-adically).  G_m(x) := [X^m] P_h(X)/(1+xX) = Σ_k (−x)^k p_{m−k} is one polynomial
in the wall position x; every record of every fold and deletion set is a value or a divided difference of it.  Checked exactly:
  (a) Lagrange: for walls W = {w_1,…,w_r} (x_i = ζ^{w_i}),  ∏_{a<b}(x_a−x_b)·e_m([0,h)∖W) = Σ_i (−1)^{i−1} x_i^{r−1} G_m(x_i) ∏_{a<b; a,b≠i}(x_a−x_b)
      — the record with r walls is the (r−1)-st divided difference of x^{r−1}G_m(x) at the wall positions (r = 2, 3, 4);
  (b) the smooth laws (h = 64, 128, 256): two walls {0,d}: v(Q(ζ^d)) = 3h/2 − 6 + v(1−ζ^d) for 8 ≤ v(1−ζ^d) ≤ h/4, h/2−1 / h−2 / 3h/2−4 at
      v(1−ζ^d) = 1, 2, 4, and 5h/2 − 6 at the antipodal wall d = h/2 (the rigid fold: a tie); coincident walls Q(1) = [X^j]P_h/(1+X)^2
      has v = 2h − 6; the singles obey v(e_{j−1}([0,h)∖{0,16,v})) = v(Q_{j−1}-type law) − v(1−ζ^v): h/2−2, h−4, 3h/2−8, 3h/2−6 for v_2(v) = 0, 1, 2, ≥ 3;
  (c) the band: e_j(V) = Q(1) + (ζ^{16}−1)Q_1(ζ^{16}); the band of Q(1) has v_8 ≥ 10 (11, 12, 15) and the band of the divided-difference
      piece carries the digit and the pair (r_0,r_1) mod 8 of the ground band, at h = 64, 128, 256.
Runs in ≈ 2.5 minutes (plus the import of ns1003ba_decimation)."""
import sys, os, time, random, itertools
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, val, v2
from ns1003ba_decimation import val8
t0 = time.time(); fails = []; rng = random.Random(96)
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def unit(h): return [1] + [0] * (h - 1)
def cmul(A, B, h):
    C = [0] * h
    for i, a in enumerate(A):
        if a == 0: continue
        for k, b in enumerate(B):
            if b == 0: continue
            s = i + k
            if s >= h: C[s - h] -= a * b
            else: C[s] += a * b
    return C
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        out[cc] += sg * x
    return out
def band(D, h): return [D[c * h // 4] for c in range(4)]
def rs(f): return [sum(f[m] * comb(m, i) for m in range(4)) for i in range(4)]
def record_packed(V, h, j):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in V:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in range(h)]
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def G(m, w, h): return record_packed([v for v in range(h) if v != w], h, m)          # G_m(ζ^w) = e_m([0,h)∖{w})
def xw(w, h): return cshift(unit(h), w, h)
def diff(a, b, h): return [x - y for x, y in zip(xw(a, h), xw(b, h))]                 # x_a − x_b
print("(a) Lagrange: the record with r walls is the (r−1)-st divided difference of x^{r−1}G_m at the walls", flush=True)
for h in (64, 128):
    j = h // 2 - 1; ok = True; tested = 0
    Ws = [(0, 16), (0, 16, 5), (0, 16, 24), (0, 16, 5, 40), (3, 7, 20)] if h == 64 else [(0, 16), (0, 16, 9), (0, 16, 40, 77)]
    for W in Ws:
        r = len(W); m = j - (r - 2); rec = record_packed([v for v in range(h) if v not in W], h, m)
        lhs = rec
        for a, b in itertools.combinations(range(r), 2): lhs = cmul(lhs, diff(W[a], W[b], h), h)
        rhs = [0] * h
        for i in range(r):
            term = G(m, W[i], h)
            for _ in range(r - 1): term = cmul(term, xw(W[i], h), h)
            for a, b in itertools.combinations([k for k in range(r) if k != i], 2): term = cmul(term, diff(W[a], W[b], h), h)
            if i % 2: term = [-x for x in term]
            rhs = [x + y for x, y in zip(rhs, term)]
        ok &= (lhs == rhs); tested += 1
    check(ok, f"Lagrange h={h}"); print(f"  h={h}: exact for {tested} wall sets of sizes 2, 3, 4: {ok}  [{time.time()-t0:.0f}s]", flush=True)
print("(b) the smooth laws", flush=True)
for h in (64, 128, 256):
    j = h // 2 - 1; C = 3 * h // 2 - 6; law = {}
    for d in (1, 2, 4, 8, 16, 24, 32, 48, h // 4, h // 2):
        if d >= h: continue
        vq = val(record_packed([v for v in range(h) if v not in (0, d)], h, j), h); s = 2 ** v2(d)
        pred = {1: h // 2 - 1, 2: h - 2, 4: 3 * h // 2 - 4}.get(s, C + s if d != h // 2 else 5 * h // 2 - 6); law[d] = (vq, pred); 
    check(all(a == b for a, b in law.values()), f"two-wall law h={h}")
    E = layers_packed_all(list(range(1, h)), h, j); Q1 = [0] * h
    for k in range(j + 1): Q1 = [a + (b if k % 2 == 0 else -b) for a, b in zip(Q1, E[j - k])]
    check(val(Q1, h) == 2 * h - 6, f"coincident walls h={h}")
    print(f"  h={h}: two walls (d: v, law) {law}; coincident walls v(Q(1)) = {val(Q1, h)} = 2h−6  [{time.time()-t0:.0f}s]", flush=True)
    if h <= 128:
        V = [v for v in range(h) if v not in (0, 16)]; oks = True
        for v in V:
            vv = val(record_packed([u for u in V if u != v], h, j - 1), h); t = v2(v)
            pred = h // 2 - 2 if t == 0 else h - 4 if t == 1 else 3 * h // 2 - 8 if t == 2 else 3 * h // 2 - 6
            oks &= (vv == pred)
        check(oks, f"singles' law h={h}"); print(f"  h={h}: singles v(e_(j−1)(V∖v)) = h/2−2, h−4, 3h/2−8, 3h/2−6 by v_2(v) = 0, 1, 2, ≥3 for all {len(V)} v: {oks}  [{time.time()-t0:.0f}s]", flush=True)
print("(c) the band: Q(1) invisible, the divided-difference piece carries the digit", flush=True)
for h in (64, 128, 256):
    j = h // 2 - 1; Gv = record_packed([v for v in range(h) if v not in (0, 16)], h, j)
    E = layers_packed_all(list(range(1, h)), h, j); Q1 = [0] * h
    for k in range(j + 1): Q1 = [a + (b if k % 2 == 0 else -b) for a, b in zip(Q1, E[j - k])]
    piece = [a - b for a, b in zip(Gv, Q1)]; bg, bq, bp = band(Gv, h), band(Q1, h), band(piece, h)
    ok = val8(bq) >= 10 and val8(bp) == val8(bg) and all((x - y) % 8 == 0 for x, y in zip(rs(bg)[:2], rs(bp)[:2]))
    check(ok, f"band decomposition h={h}"); print(f"  h={h}: v_8 bands: ground {val8(bg)}, Q(1) {val8(bq)}, (ζ^16−1)Q_1 {val8(bp)}; (r_0,r_1) mod 8 ground {tuple(x % 8 for x in rs(bg)[:2])} = piece {tuple(x % 8 for x in rs(bp)[:2])}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
