"""NS1003 §108 — THE CRYSTAL AND ITS DEFECTS.  P_h(X) = ∏_{s<h}(1+ζ^sX) = 1 + Σ_{t≥1} p_t X^t with v(p_t) = h − 2^{v_2 t} ≥ 3h/4 for 1 ≤ t < h/2,
so to precision 𝔭^{3h/4} the domain is invisible and the record of [0,h)∖W_0 is the record of the virtual NEGATIVE wall set:
  (1) e_r([0,h)∖W_0) ≡ (−1)^r h_r(ζ^w : w ∈ W_0)  (mod 𝔭^{3h/4}),  r < h/2, with the minimum exactly 3h/4 (attained at r = h/4)   — |W_0| = 2, 3, 4; h = 32, 64;
  (2) two walls: the depth-0 rung fails iff the q-integer [j+1]_{ζ^d} = h_j(1, ζ^d) is even, iff 2^{v_2 d}(2^{v_2(j+1)} − 1) ≥ h or d(j+1) ≡ 0 (2h):
      the predicted set equals the census set at h = 32, 64 and the count 80 at h = 128;
  (3) three walls: the depth-0 rung fails iff h_j(1, ζ^{d1}, ζ^{d2}) is even: predicted counts 54, 318 = the direct census at h = 32, 64 (computed here);
      at h = 128 the predicted set equals the 1 566 cases of census3_128_even.txt (explore108.log);
  (4) singles: c_s = ζ^s e_{j−1}(V∖{s}) ≡ (−1)^{j−1} ζ^s h_{j−1}(ζ^{W_0∪{s}}) with the difference at valuation exactly h − 2, and the F_2-rank of the
      approximation equals the rank of the singles (h/8 + 2)                                                                   — (h,d) = (32,16), (64,16).
Runs in ≈ 2 min."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import val
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(x): return (x & -x).bit_length() - 1
def unit(h): return [1] + [0] * (h - 1)
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def add(A, B): return [a + b for a, b in zip(A, B)]
def sub(A, B): return [a - b for a, b in zip(A, B)]
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def hseries(W, h, rmax):
    ser = [unit(h)] + [[0] * h for _ in range(rmax)]
    for w in W:
        for r in range(1, rmax + 1): ser[r] = add(ser[r], cshift(ser[r - 1], w, h))
    return ser
def bitsv(vec): return sum(((x % 2) & 1) << i for i, x in enumerate(vec))
def rank_of(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p]
            else: basis[p] = v; break
    return len(basis)
ok1 = True
for h in (32, 64):
    for W in ([0, 16], [0, 4], [0, 5, 17], [0, 3, 8, 21]):
        V = [v for v in range(h) if v not in W]; Lv = layers_packed_all(V, h, len(V)); H = hseries(W, h, h // 2)
        mv = min(val(D, h) if any(D) else 10**6 for D in (sub(Lv[r], H[r] if r % 2 == 0 else [-x for x in H[r]]) for r in range(1, h // 2)))
        ok1 = ok1 and mv == 3 * h // 4
check(ok1, "negative wall identity"); print(f"(1) e_r(V) ≡ (−1)^r h_r(ζ^W) mod 𝔭^(3h/4), minimum exactly 3h/4, |W| = 2,3,4, h = 32, 64: {ok1}  [{time.time()-t0:.0f}s]", flush=True)
ok2 = True
for h in (32, 64, 128):
    pred = set()
    for d in range(1, h // 2 + 1):
        s = 1 << v2(d)
        for j in range(1, h - 2):
            if (d * (j + 1)) % (2 * h) == 0 or s * ((1 << v2(j + 1)) - 1) >= h: pred.add((d, j))
    if h <= 64:
        actual = set()
        for d in range(1, h // 2 + 1):
            Lv = layers_packed_all([v for v in range(h) if v not in (0, d)], h, h - 2)
            for j in range(1, h - 2):
                if not any(c % 2 for c in Lv[j]): actual.add((d, j))
        ok2 = ok2 and pred == actual and len(pred) == {32: 12, 64: 32}[h]
    else: ok2 = ok2 and len(pred) == 80
check(ok2, "two-wall D0 rule"); print(f"(2) two walls: D0 fails iff [j+1]_ζ^d even iff 2^(v_2 d)(2^(v_2(j+1)) − 1) ≥ h: exact sets at h = 32, 64 (12, 32 cases), count 80 at h = 128: {ok2}  [{time.time()-t0:.0f}s]", flush=True)
ok3 = True
for h in (32, 64):
    pred = 0; actual = 0
    for d1 in range(1, h):
        for d2 in range(d1 + 1, h):
            H = hseries([0, d1, d2], h, h - 4); V = [v for v in range(h) if v not in (0, d1, d2)]; Lv = layers_packed_all(V, h, h - 3)
            for j in range(1, h - 3):
                p_ = not any(x % 2 for x in H[j]); a_ = not any(c % 2 for c in Lv[j]); pred += p_; actual += a_; ok3 = ok3 and p_ == a_
    ok3 = ok3 and pred == {32: 54, 64: 318}[h]
    print(f"(3) three walls h={h}: D0 fails iff h_j(1,ζ^d1,ζ^d2) even — case by case equal to the census, {pred} cases  [{time.time()-t0:.0f}s]", flush=True)
check(ok3, "three-wall D0 rule")
ok4 = True
for h, d in ((32, 16), (64, 16)):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    cs = {s: cshift(layers_packed_all([v for v in V if v != s], h, j - 1)[j - 1], s, h) for s in V}
    hp = {s: cshift(hseries([0, d, s], h, j - 1)[j - 1], s, h) for s in V}
    vs = [val(D, h) if any(D) else 10**6 for D in (sub(cs[s], hp[s] if (j - 1) % 2 == 0 else [-x for x in hp[s]]) for s in V)]
    ok4 = ok4 and min(vs) == h - 2 and rank_of([bitsv(cs[s]) for s in V]) == rank_of([bitsv(hp[s]) for s in V]) == h // 8 + 2
check(ok4, "singles"); print(f"(4) singles ≡ ±ζ^s h_(j−1)(ζ^{{0,d,s}}) to valuation exactly h − 2, same F_2-rank h/8 + 2, (h,d) = (32,16), (64,16): {ok4}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
