"""NS1003 §115 — THE ATOM.  q_m := 2/(1 − ζ^m) = ∏_{a=0}^{k−1−v_2 m} (1 + ζ^{2^a m}) ∈ Z[ζ]  (the Cayley transform 1 + i·cot(πm/2h) of the root).
Laws, exact in Z[ζ] (h = 16, 32, 64, 128):
 (D) (1 − ζ^m) q_m = 2;  ζ^m q_m = q_m − 2  (the root is a Möbius function of its atom);
 (R) q_m + q_{−m} = 2  (reflection);  (F) q_m + q_{m+h} = q_m·q_{m+h} = 2 q_{2m}  (fold: the fibre's atoms are the roots of Z² − 2q_{2m}Z + 2q_{2m});
 (V) v(q_m) = h − 2^{v_2 m}  (the ruler; follows from (F) by induction);  (M) q_m ≡ 1_{⟨m⟩} (mod 2)  (§110(c));
 (P) the half-circle: p_r = ζ^{C(r,2)}[h;r]_ζ = q_r · ∏_{m=1}^{r−1} (1 + ζ^m q_m);   (Q) the q-integer: [n]_{ζ^d} · q_{dn} = q_d;
 (K) Klein quadruple: q_s + q_{−s} + q_{s+h/2} + q_{−s+h/2} = 2(q_{s+h/2} + q_{−2s−h}) ≡ 0 (mod 2);
 (S) the exact single records at the antipodal wall satisfy the quadruple law to three octaves: v(c_s + c_{−s} + c_{s+h/2} + c_{−s+h/2}) ≥ 3h for h ≥ 32;
 (I) the mirror-wall involution at the middle layer: c_G^{(d)} = i ζ^{−d} · e_j(V_{h−d} ∖ (h − G)) for every wall pair (exact, |G| ≤ 2);
 (II) at d = h/2: c_s + c_{h−s} = c_∅ and c_{ss'} + c_{h−s,h−s'} = c_∅ − c_s − c_{s'} + 2c_{ss'} (exact).
Runs in ≈ 1 min."""
import sys, os, time
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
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
def scal(c, A): return [c * a for a in A]
def cmul(A, B, h):
    out = [0] * h
    for a, x in enumerate(A):
        if x == 0: continue
        for b, y in enumerate(B):
            if y == 0: continue
            c = a + b
            if c >= h: out[c - h] -= x * y
            else: out[c] += x * y
    return out
def zpow(s, h): return cshift(unit(h), s % (2 * h), h)
def val(D, h):
    best = None
    for i in range(h):
        s = sum(D[c] * comb(c, i) for c in range(h))
        if s:
            v = i + h * ((s & -s).bit_length() - 1); best = v if best is None else min(best, v)
    return best
def v2(x): return (x & -x).bit_length() - 1
def atom(m, h):
    k = h.bit_length() - 1; m %= 2 * h
    assert m != 0
    if m == h: return unit(h)
    out = unit(h)
    for a in range(0, k - v2(m)): out = cmul(out, add(unit(h), zpow((1 << a) * m, h)), h)
    return out
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
for h in (16, 32, 64, 128):
    k = h.bit_length() - 1; two = scal(2, unit(h))
    ms = [m for m in range(1, 2 * h) if m != h]
    okD = all(cmul(sub(unit(h), zpow(m, h)), atom(m, h), h) == two and cmul(zpow(m, h), atom(m, h), h) == sub(atom(m, h), two) for m in ms)
    okR = all(add(atom(m, h), atom(-m, h)) == two for m in ms)
    okF = all(add(atom(m, h), atom(m + h, h)) == scal(2, atom(2 * m, h)) and cmul(atom(m, h), atom(m + h, h), h) == scal(2, atom(2 * m, h)) for m in range(1, h) if m != h // 2)
    okV = all(val(atom(m, h), h) == h - (1 << v2(m)) for m in range(1, h))
    okM = all([x % 2 for x in atom(m, h)] == [1 if x % (m & -m) == 0 else 0 for x in range(h)] for m in range(1, h))
    P = layers_packed_all(list(range(h)), h, h); okP = True
    for r in range(1, h):
        rhs = atom(r, h)
        for m in range(1, r): rhs = cmul(rhs, add(unit(h), cmul(zpow(m, h), atom(m, h), h)), h)
        okP = okP and P[r] == rhs
    okQ = True
    for d in (1, 2, 3, 4, 6, 8, h // 2, h // 2 + 1):
        for n in range(1, 2 * h):
            if (d * n) % (2 * h) == 0: continue
            qi = [0] * h
            for l in range(n): qi = add(qi, zpow(d * l, h))
            okQ = okQ and cmul(qi, atom(d * n, h), h) == atom(d, h)
    okK = all(add(add(atom(s, h), atom(-s, h)), add(atom(s + h // 2, h), atom(-s + h // 2, h))) == scal(2, add(atom(s + h // 2, h), atom(-2 * s - h, h))) for s in range(1, h, 2))
    j = h // 2 - 1; d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    def single(s):
        L = layers_packed_all([v for v in V if v != s], h, j - 1); return cshift(L[j - 1], s, h)
    qv = {}
    for s in (1, 3, 5):
        Q4 = add(add(single(s), single((-s) % h)), add(single((s + d) % h), single((-s + d) % h)))
        R2 = add(single(s), single((-s) % h)); H2 = add(single(s), single((s + d) % h))
        qv[s] = (val(Q4, h), val(R2, h), val(H2, h))
    okS = all(v[0] >= 3 * h for v in qv.values()) if h >= 32 else True
    print(f"h={h}: (D) {okD}; (R) {okR}; (F) {okF}; (V) {okV}; (M) {okM}; (P) {okP}; (Q) {okQ}; (K) {okK}; (S) valuations of (quadruple, reflection pair, half-turn pair) sums of exact singles at d=h/2: {qv} — quadruple ≥ 3h: {okS}  [{time.time()-t0:.0f}s]", flush=True)
    check(okD and okR and okF and okV and okM and okP and okQ and okK and okS, f"atom laws h={h}")
# (I) the mirror-wall involution at the middle layer: c_G^{(d)} = i ζ^{−d} e_j(V_{h−d} ∖ (h−G)), exact, |G| ≤ 2;  (II) at d = h/2 the reflection laws
for h in (16, 32, 64):
    j = h // 2 - 1; okI = True
    for d in sorted(set([h // 2, h // 4, 4, 3, 1, h - 3])):
        Vd = [v for v in range(h) if v not in (0, d)]; Vm = [v for v in range(h) if v not in (0, h - d)]
        for G in ([], [1], [2], [5], [1, 2], [1, 3], [2, 6], [3, 7]):
            if any(g in (0, d) for g in G) or any((h - g) % h in (0, h - d) for g in G): continue
            L = layers_packed_all([v for v in Vd if v not in G], h, j - len(G)); lhs = cshift(L[j - len(G)], sum(G), h)
            M = layers_packed_all([v for v in Vm if v not in [(h - g) % h for g in G]], h, j); rhs = cshift(M[j], h // 2 - d, h)
            okI = okI and lhs == rhs
    d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    def crec(G): L = layers_packed_all([v for v in V if v not in G], h, j - len(G)); return cshift(L[j - len(G)], sum(G), h)
    c0 = crec([]); okII = all(add(crec([s]), crec([h - s])) == c0 for s in (1, 2, 3, 5, 6, 7))
    for s, sp in ((1, 3), (1, 5), (2, 3), (3, 7), (2, 6), (1, 2)):
        okII = okII and add(crec([s, sp]), crec([h - s, h - sp])) == add(sub(sub(c0, crec([s])), crec([sp])), scal(2, crec([s, sp])))
    print(f"h={h}: (I) c_G^(d) = iζ^(−d)·e_j(V_(h−d)∖(h−G)) for six walls, |G| ≤ 2: {okI}; (II) c_s + c_(h−s) = c_∅ and the pair law at d=h/2: {okII}  [{time.time()-t0:.0f}s]", flush=True)
    check(okI and okII, f"mirror law h={h}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
