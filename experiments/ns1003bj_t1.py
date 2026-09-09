"""NS1003 §95 — (T1) ANALYSED, AND THE EXACT RANGE OF (T2).  Two-point fold V = [0,h)∖{0,16}, j = h/2−1, tower reading of §94 with
L = [0,h/2)∖{0,16} (lower fold at conductor h), j' = h/4−1, term_0 = (1+ζ^16) e_j'(L).  Checked exactly:
  (a) the first-order form of the tower step:  e_j(V) = i·term_0 − 2i·e_j'(L)/(1−ζ) + (1−i)·Var + (1+i)² B_2 + …,
      Var = Σ_{s∈L} ζ^s (iζ^16 − ζ^{2s}) e_{j'−1}(L∖s)   (h = 64: the residual after subtracting (1+i)²B_2 has valuation ≥ 3h/2);
  (b) the bands of the pieces (h = 64, 128): term_0 at 9, the two first-order pieces at 11, the tail ≥ 11 — (T1) = three bounds
      (T1a) v_8 band(e_j'(L)/(1−ζ_h)) ≥ 6, (T1b) v_8 band(Var) ≥ 8, (T1c) v_8 band(tail) ≥ 10, each holding with margin 1;
  (c) (T1) at rotation 0 at every level 128 → 2048: the band of term_0, read off the lower record's coefficients at (h/4)m and (h/4)m−8,
      has the true (r_0,r_1) mod 8 and the true v_8 (9, 9, 9, 8 at conductors 256 … 2048 — the drop at 2048 predicted by term_0 alone);
  (d) (T1) for rotated records: holds for rotations 0, 8, 16, FAILS for rotations 4, 12 (and all odd rotations, where term_0 is empty) —
      so the linear chain of (T2) is exactly two radix-2 steps deep (§86(d)'s four slices) and the remainder enters through rotation 4;
  (e) on bands of depth ≥ 2 the pair (r_0, r_1) mod 8 is invariant under the unit i (so γ is well defined up to units of ℤ[ζ_8]).
Runs in ≈ 1.5 minutes (plus the import of ns1003ba_decimation)."""
import sys, os, time, itertools, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, val
from ns1003ba_decimation import val8, mul8
t0 = time.time(); fails = []; rng = random.Random(95)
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
def layers_all(T, h):
    E = [unit(h)]
    for s in T:
        z = cshift(unit(h), s % (2 * h), h); newE = [[0] * h for _ in range(len(E) + 1)]
        for m, c in enumerate(E):
            newE[m] = [x + y for x, y in zip(newE[m], c)]; newE[m + 1] = [x + y for x, y in zip(newE[m + 1], cmul(c, z, h))]
        E = newE
    return E
def band(A, h): return [A[c * h // 4] for c in range(4)]
def rs(f): return [sum(f[m] * comb(m, i) for m in range(4)) for i in range(4)]
def record_packed(V, h, j):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in V:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in range(h)]
def coef(D, c, h): c %= 2 * h; return D[c] if c < h else -D[c - h]
print("(a,b) the first-order form of the tower step and the bands of its pieces", flush=True)
for h in (64, 128):
    j = h // 2 - 1; d = 16; jp = h // 4 - 1; L = [s for s in range(h // 2) if s not in (0, d)]
    I = cshift(unit(h), h // 2, h); one = unit(h); opi = [x + y for x, y in zip(one, I)]; omi = [x - y for x, y in zip(one, I)]
    G = delta_exact([v for v in range(h) if v not in (0, d)], [0] * (h - 2), h, j)
    El = layers_all([2 * s for s in L], h); ejp = El[jp]; term0 = cmul([x + y for x, y in zip(one, cshift(one, d, h))], ejp, h)
    Ssum = [0] * h
    for i in range(h): Ssum = [x + y for x, y in zip(Ssum, cshift(ejp, i, h))]
    check(all(x % 2 == 0 for x in Ssum), "division"); quot = [x // 2 for x in Ssum]   # e_j'(L)/(1−ζ) = Σ_{i<h} ζ^i e_j'(L) / 2
    Var = [0] * h
    for s in L:
        e1 = layers_all([2 * t for t in L if t != s], h)[jp - 1]; w = [a - b for a, b in zip(cmul(I, cshift(one, d, h), h), cshift(one, 2 * s, h))]
        Var = [a + b for a, b in zip(Var, cmul(cmul(cshift(one, s, h), w, h), e1, h))]
    A = cmul(cmul([2] + [0] * (h - 1), I, h), quot, h); B = cmul(omi, Var, h)
    tail = [g - a + b - c for g, a, b, c in zip(G, cmul(I, term0, h), A, B)]
    check(val(tail, h) >= h, f"first-order form h={h}")
    bt, bA, bB, btail = val8(band(term0, h)), val8(band(A, h)), val8(band(B, h)), val8(band(tail, h))
    check(bt == 9 and bA >= 10 and bB >= 10 and btail >= 10, f"pieces' bands h={h}")
    print(f"  h={h}: v(e_j(V) − i·term_0 + 2i·e_j'/(1−ζ) − (1−i)Var) = {val(tail, h)} ≥ h; bands v_8: term_0 {bt}, 2i·e_j'/(1−ζ) {bA} (⇒ (T1a) = {bA-4} ≥ 6), (1−i)Var {bB} (⇒ (T1b) = {bB-2} ≥ 8), tail {btail} (⇒ (T1c) ≥ 10)  [{time.time()-t0:.0f}s]", flush=True)
    if h == 64:
        def bracket_coef(Sset):
            k = len(Sset); E = layers_all([2 * s for s in L if s not in Sset], h); n = j - k
            def em(m): return cmul(E[m], cshift(one, (h // 2) * m % (2 * h), h), h) if 0 <= m < len(E) else [0] * h
            if n % 2 == 0: return [x - y for x, y in zip(em(n // 2), cmul(cshift(one, d, h), em(n // 2 - 1), h))]
            return cmul(cmul(I, [x + y for x, y in zip(one, cshift(one, d, h))], h), em((n - 1) // 2), h)
        B2 = [0] * h
        for Sset in itertools.combinations(L, 2): B2 = [a + b for a, b in zip(B2, cmul(bracket_coef(Sset), cshift(one, sum(Sset) % (2 * h), h), h))]
        rest = [a - b for a, b in zip(tail, cmul(cmul(opi, opi, h), B2, h))]; check(val(rest, h) >= 3 * h // 2, "tail = (1+i)^2 B_2 + …")
        print(f"  h=64: tail − (1+i)²B_2 has valuation {val(rest, h)} ≥ 3h/2: the identity is exact  [{time.time()-t0:.0f}s]", flush=True)
print("(c,d) (T1) at rotation 0 at every level, and for rotated records", flush=True)
for h in (64, 128, 256, 512):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; D = record_packed(V, h, j)
    hl = h // 2; Dl = record_packed([v for v in range(hl) if v not in (0, 16)], hl, hl // 2 - 1); q = h // 4; res = {}
    for a in (0, 8, 16, 4, 12):
        true = [coef(D, q * m - a, h) for m in range(4)]; pred = [coef(Dl, (q * m - a) // 2, hl) + coef(Dl, (q * m - a) // 2 - 8, hl) for m in range(4)]
        rt, rp = rs(true), rs(pred); res[a] = ((rt[0] - rp[0]) % 8 == 0 and (rt[1] - rp[1]) % 8 == 0, val8(true), val8(pred))
    check(all(res[a][0] for a in (0, 8, 16)) and res[0][1] == res[0][2], f"(T1) rotations 8ℤ h={h}")
    if h >= 128: check(not res[4][0] and not res[12][0], f"(T1) fails at rotations 4, 12 h={h}")
    print(f"  h={h} (conductor {2*h}): rotation a → ((T1) holds, v_8 true, v_8 term_0): {res}  [{time.time()-t0:.0f}s]", flush=True)
h = 1024; j = 511; D = record_packed([v for v in range(h) if v not in (0, 16)], h, j); Dl = record_packed([v for v in range(512) if v not in (0, 16)], 512, 255); q = 256
true = [coef(D, q * m, h) for m in range(4)]; pred = [coef(Dl, q * m // 2, 512) + coef(Dl, q * m // 2 - 8, 512) for m in range(4)]
rt, rp = rs(true), rs(pred); ok = (rt[0] - rp[0]) % 8 == 0 and (rt[1] - rp[1]) % 8 == 0 and val8(true) == val8(pred) == 8
check(ok, "(T1) at 1024"); print(f"  h=1024 (conductor 2048): v_8 true {val8(true)}, term_0 {val8(pred)}; (r_0,r_1) mod 8 true {(rt[0]%8, rt[1]%8)}, term_0 {(rp[0]%8, rp[1]%8)} — the drop to 8 is predicted by term_0  [{time.time()-t0:.0f}s]", flush=True)
print("(e) (r_0, r_1) mod 8 invariant under the unit i on bands ≡ 0 mod 4", flush=True)
ok = True
for _ in range(500):
    f = [4 * rng.randint(-9, 9) for _ in range(4)]; g = mul8(f, [0, 0, 1, 0]); r1, r2 = rs(f), rs(g)
    ok &= (r1[0] - r2[0]) % 8 == 0 and (r1[1] - r2[1]) % 8 == 0
check(ok, "unit invariance"); print(f"  500 random bands ≡ 0 mod 4: invariant: {ok}", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
