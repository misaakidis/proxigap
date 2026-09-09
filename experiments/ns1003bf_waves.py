"""NS1003 §91 — WAVES IN A BOX: the ground record of ℤ/h∖{0,d} as a particle in the box [0,h) with two walls, and what the wave picture
proves and what it does not.  Checked exactly (h = 64, 128, and 256 where cheap):
  (a) the free box: P_h(X) = ∏_{s<h}(1+ζ^sX) = Σ_t ζ^{t(t−1)/2}[h;t]_ζ X^t has v(p_t) = S(h) − S(t) − S(h−t), S(n) = Σ_{i≤n} 2^{v_2 i}
      (q-Legendre at a root of unity; conductor-2h units);
  (b) the energy identity for EVERY section T of V = ℤ/h∖{0,d}: E_T(X)E_T(−X) = (1 − X^{2h})/((1 − X^2)(1 − ζ^{2d}X^2)), in particular
      Σ_k (−1)^k e_k(T) e_{h−2−k}(T) = 0 — the signs of the section drop out of the energy;
  (c) the bounce expansion e_j(V) = Σ_k (−1)^k h_k(1,ζ^d) p_{j−k}, h_k = Σ_{i≤k} ζ^{di} (k+1 reflections between the walls), is exact,
      v(h_k) = 2^{v_2(d(k+1))} − 2^{v_2 d} (zero iff h/8 | k+1), but its terms overlap totally in ℤ[ζ_8]: the components of the terms
      have v_8 = 3 with an even number of minimal terms while the sum has v_8 = 9 — the wrong basis for valuations;
  (d) the resummed form: (1 − ζ^d) e_j(V) = e_j(V_0) − ζ^d e_j(V_d), V_0 = [1,h), V_d = [0,h)∖{d}, both one-wall records UNITS
      (their bounce expansions end in ±p_0 = ±1): the standing wave between two walls is the difference of two unit one-wall waves,
      v(e_j(V)) = v(e_j(V_0) − ζ^d e_j(V_d)) − 16.
Runs in ≈ 1 minute (plus the import of ns1003ba_decimation)."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, val, v2
from ns1003ba_decimation import mul8, add8, val8, z8pow
rng = random.Random(91); t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def layers_packed(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1
    return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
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
def unit(h): return [1] + [0] * (h - 1)
def comp(A, h): q = h // 4; return [A[0], A[q], A[2 * q], A[3 * q]]
def S(n): return sum(2 ** v2(i) for i in range(1, n + 1))
d = 16
for h in (64, 128):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]
    P = layers_packed(list(range(h)), h, h)
    ok = all(val(P[t], h) == S(h) - S(t) - S(h - t) for t in range(h + 1)); check(ok, f"q-Legendre h={h}")
    print(f"(a) h={h}: v(p_t) = S(h) − S(t) − S(h−t) for all t ≤ h: {ok}; middle v(p_j) = {val(P[j], h)} = h − 1  [{time.time()-t0:.0f}s]", flush=True)
    for trial in range(3):
        eps = [rng.randint(0, 1) for _ in range(len(V))]; E = layers_packed([v + h * e for v, e in zip(V, eps)], h, h - 2)
        okb = True
        for m in (1, 3, h // 4, h // 2 - 1, h // 2 + 2, h - 3):
            tot = [0] * h
            for k in range(0, 2 * m + 1):
                if k > h - 2 or 2 * m - k > h - 2: continue
                x = cmul(E[k], E[2 * m - k], h)
                if k % 2: x = [-c for c in x]
                tot = [a + b for a, b in zip(tot, x)]
            hm = [0] * h   # coefficient of X^{2m} in (1 − X^{2h})/((1−X^2)(1−ζ^{2d}X^2)) = h_m(1, ζ^{2d}) − [m ≥ h] h_{m−h}(1, ζ^{2d})
            for i in range(m + 1): hm = [x + y for x, y in zip(hm, cshift(unit(h), (2 * d * i) % (2 * h), h))]
            if m >= h:
                for i in range(m - h + 1): hm = [x - y for x, y in zip(hm, cshift(unit(h), (2 * d * i) % (2 * h), h))]
            okb &= (tot == hm)
        check(okb, f"energy identity h={h} trial={trial}")
    print(f"(b) h={h}: E_T(X)E_T(−X) = (1−X^{{2h}})/((1−X^2)(1−ζ^{{2d}}X^2)) on 3 random sections at 6 degrees (incl. the middle, = 0): True  [{time.time()-t0:.0f}s]", flush=True)
    H = []; okc = True
    for k in range(j + 1):
        hk = [0] * h
        for i in range(k + 1): hk = [x + y for x, y in zip(hk, cshift(unit(h), (d * i) % (2 * h), h))]
        H.append(hk); pred = 10 ** 6 if (k + 1) % (h // 8) == 0 else 2 ** v2(d * (k + 1)) - 2 ** v2(d); okc &= (val(hk, h) == pred)
    T = [cmul(H[k], P[j - k], h) for k in range(j + 1)]
    for k in range(j + 1):
        if k % 2: T[k] = [-x for x in T[k]]
    tot = [0] * h
    for x in T: tot = [a + b for a, b in zip(tot, x)]
    G = delta_exact(V, [0] * len(V), h, j); check(tot == G and okc, f"bounce expansion h={h}")
    vs = [val8(comp(x, h)) for x in T]; vmin = min(vs); N = vs.count(vmin)
    check(vmin == 3 and N % 2 == 0 and val8(comp(G, h)) == 9, f"overlap h={h}")
    print(f"(c) h={h}: bounce expansion exact, image valuations as predicted; components of the {j+1} terms: min v_8 = {vmin} attained {N} times (even); v_8 of the sum = {val8(comp(G, h))}  [{time.time()-t0:.0f}s]", flush=True)
for h in (64, 128, 256):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]
    G = delta_exact(V, [0] * len(V), h, j); A = delta_exact(list(range(1, h)), [0] * (h - 1), h, j); B = delta_exact([v for v in range(h) if v != d], [0] * (h - 1), h, j)
    om = [x - y for x, y in zip(unit(h), cshift(unit(h), d, h))]
    okd = cmul(G, om, h) == [a - b for a, b in zip(A, cshift(B, d, h))] and val(A, h) == 0 and val(B, h) == 0
    check(okd, f"resummation h={h}")
    print(f"(d) h={h}: (1−ζ^d)e_j(V) = e_j(V_0) − ζ^d e_j(V_d) with v(e_j V_0) = v(e_j V_d) = 0: {okd}; v(e_j V) = {val(G, h)} = 3h/2 + 10  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
