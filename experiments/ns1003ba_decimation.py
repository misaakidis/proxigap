"""NS1003 §86 — THE RADIX-(h/4) DECIMATION: THE ℤ[ζ_8]-COMPONENT OF THE MIDDLE RECORD IS A WEIGHTED COMPOSITION SUM OF
CONDUCTOR-8 RECORDS, EVERY SIGNED 4-SET HAS THE SAME VALUATION PROFILE (0,3,2,3,0), THE 3-SETS ARE UNITS, AND THE
LOWEST-WEIGHT LAYER CARRIES THE INVARIANT.

Setting (§85): h = 2^k, ζ = ζ_{2h}, q = h/4, ζ^q = ζ_8. Split [0,h) into the q classes C_ρ = {ρ + qm : m < 4}; a section
T = V + hε of V = ℤ/h∖W restricts to a signed 4-set (or 3-set) on each class, σ^{(ρ)}_m = (−1)^{ε(ρ+qm)}, and
      E_T(X) = ∏_ρ E_ρ(ζ^ρ X),   E_ρ(Y) = ∏_{m∈M_ρ}(1 + σ^{(ρ)}_m ζ_8^m Y) = Σ_t e_t(σ^{(ρ)}) Y^t   (e_t(σ^{(ρ)}) ∈ ℤ[ζ_8]),
so the ℤ[ζ_8]-component is the composition sum
      π_q(e_j(T)) = Σ_{(t_ρ): Σt_ρ = j, q | Σρt_ρ} ζ_8^{(Σρt_ρ)/q} ∏_ρ e_{t_ρ}(σ^{(ρ)})                       (exact).
Lemma (conductor 8, from Pell E(X)E(−X) = 1 − X^8): for EVERY signed 4-set {σ_m ζ_8^m}, v_8(e_0..e_4) = (0,3,2,3,0)
(v_8(1−ζ_8) = 1, v_8(2) = 4), and every signed 3-set has all records units.  Hence each composition has a weight
w = 3#{t_ρ=1} + 2#{t_ρ=2} + 3#{t_ρ=3} over the full classes, independent of the signs, and v(term) ≥ q·w.
Checks: (1) the lemma exhaustively; (2) the decimation identity, slice by slice, against the direct coefficients at
h = 32, 64 (ground and random sections); (3) at h = 64, d = 16: the lowest-weight layer (w = 2) has valuation exactly
9h/4 = 144 for every section tested, all other layers ≥ 176; (4) the family scan of §86(a) at h = 32: the rigid fold is
certified by every component; the four-point folds {0,2,4,18}, {0,4,8,20} by none.  Also verifies the weight-0 recursion of §86(d) at h = 64 (d = 4) and h = 128 (d = 16), and the weight-2 recursion at h = 128. Runs in ≈ 1 minute."""
import sys, os, random, itertools, time
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import v2, delta_exact, val, val_component
rng = random.Random(86); t0 = time.time()
def mul8(a, b):
    c = [0] * 4
    for i, x in enumerate(a):
        if x == 0: continue
        for k, y in enumerate(b):
            if y == 0: continue
            s = i + k
            if s >= 4: c[s - 4] -= x * y
            else: c[s] += x * y
    return c
def add8(a, b): return [x + y for x, y in zip(a, b)]
def val8(D):
    best = 10 ** 6
    for i in range(4):
        r = sum(D[c] * comb(c, i) for c in range(4))
        if r: best = min(best, i + 4 * v2(r))
    return best
def z8pow(e):
    e %= 8; v = [0] * 4
    if e < 4: v[e] = 1
    else: v[e - 4] = -1
    return v
def class_records(elems):
    E = [[1, 0, 0, 0]]
    for s, m in elems:
        z = [0] * 4; z[m] = s; newE = [[0] * 4 for _ in range(len(E) + 1)]
        for t, coef in enumerate(E):
            newE[t] = add8(newE[t], coef); newE[t + 1] = add8(newE[t + 1], mul8(coef, z))
        E = newE
    return E
WT = {0: 0, 1: 3, 2: 2, 3: 3, 4: 0}
# ---- (1) the conductor-8 lemma
prof = set()
for sg in itertools.product((1, -1), repeat=4): prof.add(tuple(val8(e) for e in class_records(list(zip(sg, range(4))))))
assert prof == {(0, 3, 2, 3, 0)}
prof3 = set()
for drop in range(4):
    for sg in itertools.product((1, -1), repeat=3): prof3.add(tuple(val8(e) for e in class_records(list(zip(sg, [m for m in range(4) if m != drop])))))
assert prof3 == {(0, 0, 0, 0)}
print(f"(1) conductor 8: all 16 signed 4-sets have v_8(e_0..e_4) = (0,3,2,3,0); all 32 signed 3-sets are units at every layer  [{time.time()-t0:.0f}s]", flush=True)
# ---- (2), (3) the decimation DP with slices and weights
def decimate(h, W, eps, j):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); classes = []
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * m], m) for m in range(4) if (rho + q * m) not in W]
        classes.append((len(elems) == 4, class_records(elems)))
    state = {(0, 0, 0): [1, 0, 0, 0]}
    for rho, (full, E) in enumerate(classes):
        new = {}
        for (deg, ph, w), x in state.items():
            for t, et in enumerate(E):
                if deg + t > j or not any(et): continue
                key = (deg + t, (ph + rho * t) % (2 * h), w + (WT[t] if full else 0))
                new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    out = {}
    for (deg, ph, w), x in state.items():
        if deg == j: out[(ph % q, w)] = add8(out.get((ph % q, w), [0] * 4), mul8(x, z8pow(ph // q)))
    return out
for h in (32, 64):
    q = h // 4; j = h // 2 - 1; W = {0, 16}; V = [v for v in range(h) if v not in W]; m = len(V); nsec = 0
    for label, eps in (("ground", [0] * m), ("random", [rng.randint(0, 1) for _ in range(m)]), ("random", [rng.randint(0, 1) for _ in range(m)])):
        out = decimate(h, W, eps, j); D = delta_exact(V, eps, h, j)
        for r in range(q):
            tot = [0] * 4
            for (rr, w), x in out.items():
                if rr == r: tot = add8(tot, x)
            assert tot == [D[r + q * a] for a in range(4)], (h, label, r)
        byw = {}
        for (rr, w), x in out.items():
            if rr == 0: byw[w] = q * val8(x)
        wmin = min(byw); nsec += 1
        if h == 64: assert byw[wmin] == 144 == val_component(D, h, q) and wmin == 2 and min(v for w, v in byw.items() if w != wmin) >= 176, (label, byw)
    print(f"h={h}: decimation identity exact on every slice for {nsec} sections; " + ("at d=16 the lowest-weight layer (w=2) has valuation 144 = 9h/4 for every section and all other layers ≥ 176" if h == 64 else "") + f"  [{time.time()-t0:.0f}s]", flush=True)
# ---- (3') the weight-0 recursion (h ≥ 128, both removed points in different classes; also h = 64 with d = 4):
#   L_0(T) = (−i)^{h/8−1} Σ_{t=0..3} e_{3−t}(σ^{(0)}) e_t(σ^{(d)}) · Σ_{c ≡ −(d/4)t (mod h/16)} Δ'_c ζ_8^{(4c+dt)/(h/4)},
#   Δ' = the coefficient vector of the middle record of the class-product section T' of ℤ/(h/4)∖{0,d} at conductor h/2.
def weight0_dp(h, W, eps, j):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); state = {(0, 0): [1, 0, 0, 0]}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]; full = len(elems) == 4; E = class_records(elems); new = {}
        for (deg, ph), x in state.items():
            for t, et in enumerate(E):
                if deg + t > j or not any(et) or (full and WT[t] > 0): continue
                key = (deg + t, (ph + rho * t) % (2 * h)); new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    L0 = [0] * 4
    for (deg, ph), x in state.items():
        if deg == j and ph % q == 0: L0 = add8(L0, mul8(x, z8pow(ph // q)))
    return L0
def weight0_formula(h, W, eps, j, d):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); cls = {}; s = {}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]; cls[rho] = class_records(elems); s[rho] = 1
        for sg, mm in elems: s[rho] *= sg
    hl = q; jl = h // 8 - 1; Vl = [rho for rho in range(q) if rho not in W]; Dl = delta_exact(Vl, [0 if s[rho] == 1 else 1 for rho in Vl], hl, jl)
    F = [0] * 4
    for t0_ in range(4):
        td = 3 - t0_; sl = [0] * 4
        for c in range(hl):
            if (4 * c + d * td) % q == 0: sl = add8(sl, mul8([Dl[c], 0, 0, 0], z8pow((4 * c + d * td) // q)))
        F = add8(F, mul8(mul8(cls[0][t0_], cls[d][td]), sl))
    return mul8(F, z8pow(6 * (h // 8 - 1)))
for h, d in ((64, 4), (128, 16)):
    j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V)
    for eps in ([0] * m, [rng.randint(0, 1) for _ in range(m)], [rng.randint(0, 1) for _ in range(m)]):
        L0 = weight0_dp(h, W, eps, j); assert L0 == weight0_formula(h, W, eps, j, d)
        if (h, d) == (128, 16): assert (h // 4) * val8(L0) == 288 == val_component(delta_exact(V, eps, h, j), h, h // 4)
    print(f"h={h} d={d}: the weight-0 recursion (four lower slices of the class-product section at conductor h/2, unit coefficients) is exact on 3 sections" + ("; v(L_0) = 288 = 9h/4 = G for each" if h == 128 else "") + f"  [{time.time()-t0:.0f}s]", flush=True)
# ---- (3'') the weight-2 recursion at h = 128: L_2 = Σ_{ρ_2 even} e_2(σ^{(ρ_2)}) Σ_{(t_0,t_d)∈{(1,0),(0,1),(2,3),(3,2)}} e_{t_0}(σ^{(0)})e_{t_d}(σ^{(d)})
#   · (−i)^{n_4} Σ_{c: 4c+2ρ_2+dt_d ≡ 0 (q)} Δ''_c ζ_8^{(4c+2ρ_2+dt_d)/q},  Δ'' = e_{n_4}(T'∖ρ_2), n_4 = h/8−1 or h/8−2: the lower-level ONE-POINT-DELETION records
def layer_dp(h, W, eps, j, wtarget):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); state = {(0, 0, 0): [1, 0, 0, 0]}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]; full = len(elems) == 4; E = class_records(elems); new = {}
        for (deg, ph, w), x in state.items():
            for t, et in enumerate(E):
                if deg + t > j or not any(et): continue
                w2 = w + (WT[t] if full else 0)
                if w2 > wtarget: continue
                key = (deg + t, (ph + rho * t) % (2 * h), w2); new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    L = [0] * 4
    for (deg, ph, w), x in state.items():
        if deg == j and ph % q == 0 and w == wtarget: L = add8(L, mul8(x, z8pow(ph // q)))
    return L
def weight2_formula(h, W, eps, j, d):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); cls = {}; s = {}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]; cls[rho] = class_records(elems); s[rho] = 1
        for sg, mm in elems: s[rho] *= sg
    hl = q; jl = h // 8 - 1; F = [0] * 4
    for rho2 in range(2, q, 2):
        if rho2 in W: continue
        Vl = [rho for rho in range(q) if rho not in W and rho != rho2]; epsl = [0 if s[rho] == 1 else 1 for rho in Vl]
        D15 = delta_exact(Vl, epsl, hl, jl); D14 = delta_exact(Vl, epsl, hl, jl - 1)
        for t0_, td, Dl, n4 in ((1, 0, D15, jl), (0, 1, D15, jl), (2, 3, D14, jl - 1), (3, 2, D14, jl - 1)):
            coef = mul8(mul8(cls[0][t0_], cls[d][td]), cls[rho2][2]); sl = [0] * 4
            for c in range(hl):
                if (4 * c + 2 * rho2 + d * td) % q == 0: sl = add8(sl, mul8([Dl[c], 0, 0, 0], z8pow((4 * c + 2 * rho2 + d * td) // q)))
            F = add8(F, mul8(coef, mul8(sl, z8pow(6 * n4))))
    return F
h, d = 128, 16; j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V)
for eps in ([0] * m, [rng.randint(0, 1) for _ in range(m)]):
    L2 = layer_dp(h, W, eps, j, 2); assert L2 == weight2_formula(h, W, eps, j, d) and (h // 4) * val8(L2) >= 320
print(f"h=128 d=16: the weight-2 recursion (lower-level one-point-deletion records of the class-product section, layers h/8−1 and h/8−2) is exact on 2 sections, v(L_2) ≥ 320 > 288  [{time.time()-t0:.0f}s]", flush=True)
# ---- (4) the family scan at h = 32
def certify(h, W, j, qs):
    V = [v for v in range(h) if v not in W]; m = len(V); D0 = delta_exact(V, [0] * m, h, j); G = {q: val_component(D0, h, q) for q in qs}
    mins = {q: 10 ** 6 for q in qs}; Dv = {}
    for idx in range(m):
        e = [0] * m; e[idx] = 1; Dv[idx] = delta_exact(V, e, h, j); D1 = [(a - b) // 2 for a, b in zip(D0, Dv[idx])]
        for q in qs: mins[q] = min(mins[q], val_component(D1, h, q))
    minp = {q: 10 ** 6 for q in qs}
    for a, b in itertools.combinations(range(m), 2):
        e2 = [0] * m; e2[a] = 1; e2[b] = 1; Dvv = delta_exact(V, e2, h, j); D2 = [(x - y - z + w) // 4 for x, y, z, w in zip(Dvv, Dv[a], Dv[b], D0)]
        for q in qs: minp[q] = min(minp[q], val_component(D2, h, q))
    return {q: (G[q], mins[q], minp[q], mins[q] > G[q] - h and minp[q] > G[q] - 2 * h and G[q] < 3 * h) for q in qs}
res = certify(32, {0, 16}, 15, (4, 8, 16)); assert all(v[3] for v in res.values())
res2 = certify(32, {0, 2, 4, 18}, 14, (4, 8, 16)); res3 = certify(32, {0, 4, 8, 20}, 14, (4, 8, 16)); assert not any(v[3] for v in res2.values()) and not any(v[3] for v in res3.values())
res4 = certify(32, {0, 8, 16}, 15, (4, 8, 16)); assert all(v[3] and v[0] < 64 for v in res4.values())
print(f"h=32: rigid fold certified by every component {res}; four-point {{0,2,4,18}} {res2} and {{0,4,8,20}} {res3} by none; three-point {{0,8,16}} certified depth ≤ 1 {res4}  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003ba_decimation  [{time.time()-t0:.0f}s]")
