"""NS1003 §90 — THE GROUND TOWER: the ground record of ℤ/h∖{0,16} at conductor 2h, its ℤ[ζ_8]-component G(h) and its four feeding slices
(the input of the lowest layer one level up, §86(d)), computed exactly for h = 32 … 1024 with bit-packed subset-sum counts, and the
lowest layer of the ground section at h = 1024 and 2048 through the recursion L_0 = (−i)^{h/8−1} Σ_t u_t s_t.  Findings:
  the component: v_8 G = 8, 9, 9, 9, 9, 8 at h = 32, 64, 128, 256, 512, 1024 — the invariant 9h/4 (§85(d)) holds at 64–512 and
    BREAKS at conductor 2048, where G(1024) = 2h; depth ≤ 2 is unaffected (G < 3h), the certificate's margin improves;
  the ground feeding slices (s_0, s_1, s_2, s_3): (8,11,8,11), (9,9,10,9), (9,8,10,8), (9,7,10,7), (9,6,8,6), (8,7,8,7) —
    the odd slices descend 9, 8, 7, 6 from conductor 128 to 1024, and the rule of §89(a) applied to them predicts the break:
    at h = 1024 the two odd terms are minimal (v = 7, N = 2) and the second-digit parity fires, v_8(L_0) = 8 (exact);
    at h = 2048 (from the slices at 512: N = 2, P + M even) the rule gives ≥ 8 and the exact value is 9 again;
  the ground tail π_q e_j − L_0 has v_8 = 10, 10 at h = 128, 256 and ≥ 9 at 1024 (component 8 = L_0 there).
  the involution c ↦ 16−c of the fold gives r_h(a) = r_h(16−a) for the rotation spectrum r_h(a) = v_8 π_q(ζ^a e_j(V)) (proved), so the
    odd feeding slices s_1 = r(4), s_3 = r(12) always tie — the ground lowest layer is decided by the seam digit of that pair.
Runs in ≈ 2.5 minutes (plus the import of ns1003ba_decimation)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003ba_decimation import mul8, add8, val8, z8pow, class_records
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def divpi(x):
    y = mul8(mul8(mul8(x, [1, 0, 0, -1]), [1, 1, 0, 0]), [1, 0, 0, 1]); assert all(c % 2 == 0 for c in y); return [c // 2 for c in y]
def digits(x, k):
    v = val8(x)
    if v >= 10**5: return (v, [0] * k)
    y = list(x)
    for _ in range(v): y = divpi(y)
    ds = []
    for _ in range(k):
        d = sum(y) % 2; ds.append(d); y[0] -= d; y = divpi(y)
    return (v, ds)
def rule(states):
    vmin = min(v for v, _ in states); N = sum(1 for v, _ in states if v == vmin)
    if N % 2 == 1: return vmin
    s = sum(ds[1] for v, ds in states if v == vmin) + sum(1 for v, _ in states if v == vmin + 1)
    return vmin + 1 if s % 2 == 1 else ('>=', vmin + 2)
def record_packed(V, eps, h, j):   # exact record coefficients Δ_c = N_c − N_{c+h}, one (h+8)-bit field per residue mod 2h
    FB = h + 8; n = 2 * h; T = [v + h * e for v, e in zip(V, eps)]; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in range(h)]
def feed_slices(D, h, d=16):   # the four feeding slices of a conductor-2h record for the level h_up = 4h: c ≡ −(d/4)t mod h/4, phase (4c+dt)/h
    out = []
    for t in range(4):
        sl = [0] * 4
        for c in range(h):
            if (4 * c + d * t) % h == 0: sl = add8(sl, mul8([D[c], 0, 0, 0], z8pow((4 * c + d * t) // h)))
        out.append(sl)
    return out
def comp(D, h): q = h // 4; return [D[0], D[q], D[2 * q], D[3 * q]]
E3 = class_records([(1, 1), (1, 2), (1, 3)])   # ground 3-class (m = 0 removed), the same for the classes of 0 and of d = 16
U = [mul8(E3[3 - t], E3[t]) for t in range(4)]
print("(a) ground records: component G(h) and feeding slices, h = 32 … 1024", flush=True)
S = {}; G = {}
for h in (32, 64, 128, 256, 512, 1024):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; D = record_packed(V, [0] * len(V), h, j)
    S[h] = feed_slices(D, h); G[h] = comp(D, h)
    print(f"  h={h}: v_8 G = {val8(G[h])}; feeding slices (v_8, digits) = {[digits(s, 3) for s in S[h]]}  [{time.time()-t0:.0f}s]", flush=True)
check([val8(G[h]) for h in (32, 64, 128, 256, 512, 1024)] == [8, 9, 9, 9, 9, 8], "component law")
check([[val8(s) for s in S[h]] for h in (64, 128, 256, 512, 1024)] == [[9, 9, 10, 9], [9, 8, 10, 8], [9, 7, 10, 7], [9, 6, 8, 6], [8, 7, 8, 7]], "slice spectrum")
print("(b) the lowest layer of the ground section through the recursion, and the rule", flush=True)
L0 = {}
for h in (128, 256, 512, 1024, 2048):
    terms = [mul8(U[t], S[h // 4][t]) for t in range(4)]; x = [0] * 4
    for y in terms: x = add8(x, y)
    L0[h] = mul8(x, z8pow(6 * (h // 8 - 1))); pred = rule([digits(y, 2) for y in terms])
    print(f"  h={h}: term valuations {[val8(y) for y in terms]}, rule → {pred}, exact v_8(L_0^gr) = {val8(L0[h])}  [{time.time()-t0:.0f}s]", flush=True)
    if h <= 1024:
        tail = [a - b for a, b in zip(G[h], L0[h])]; print(f"         tail π_q e_j − L_0: v_8 = {val8(tail)}", flush=True)
        check(val8(tail) > val8(L0[h]), f"tail domination h={h}")
check(val8(L0[1024]) == 8 and val8(L0[2048]) == 9, "L_0 at 1024, 2048")
print("(c) the ground rotation spectrum r_h(a) = v_8 π_q(ζ^a e_j(V)) and the involution r(a) = r(16 − a), h = 64 … 512", flush=True)
def shift(D, s, h):
    out = [0] * h
    for c, x in enumerate(D):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        out[cc] += sg * x
    return out
for h in (64, 128, 256, 512):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; D = record_packed(V, [0] * len(V), h, j); q = h // 4
    r = [val8(comp(shift(D, a, h), h)) for a in range(h)]
    check(all(r[a] == r[(16 - a) % h] for a in range(h)), f"involution h={h}")
    check([r[0], r[4], r[8], r[12]] == [val8(s) for s in S[h]], f"feeding slices = r(0), r(4), r(8), r(12) at h={h}")
    print(f"  h={h}: r(a) = r(16−a) for all a; (r(0), r(4), r(8), r(12)) = {(r[0], r[4], r[8], r[12])} = the feeding slices; min_a r(a) = {min(r)}; r on 16ℤ: {sorted(set(r[a] for a in range(0, h, 16)))}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
