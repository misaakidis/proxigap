"""NS1003 §89 — THE CANCELLATION RULE ON THE COARSE STATES AND THE DOMINATION OF THE LOWEST LAYER.
Two-point folds ℤ/h∖{0,d}, 16 | d, v_2(d) = 4, middle layer j = h/2−1, conductor 2h, q = h/4; ℤ[ζ_8]-valuation v_8 (v_8(1−ζ_8) = 1,
v_8(2) = 4); the lowest layer L_0 = (−i)^{h/8−1} Σ_t u_t s_t with u_t = e_{3−t}(σ^{(0)}) e_t(σ^{(d)}) units and s_t the four feeding
slices of the middle record of the class-product section T' one level down (§86(d)).  What is checked:
  (a) the digit calculus of ℤ[ζ_8]: exact division by π = 1−ζ_8, the π-adic digits, and the cancellation rule
      v(Σa_t) = v_min if #minimal is odd, = v_min+1 if #minimal is even and the second-digit parity fires, ≥ v_min+2 otherwise —
      tested against the exact valuation on random sums;
  (b) the coset-coincidence lemma s_{t+q/16} = ζ_8^{d/16} s_t: at conductor 128 the four terms pair, L_0 = (−i)^{15}[s_0 U^{(0)} + s_1 U^{(1)}]
      with U^{(0)} = u_0 + ζ_8^{d/16} u_2, U^{(1)} = u_1 + ζ_8^{d/16} u_3 (exact identity, four d, sections);
  (c) the unit lemma: v_8(U^{(0)}) = v_8(U^{(1)}) = 1 for all 64 sign patterns of the two 3-classes and all four d (exhaustive);
  (d) the conductor-64 slice theorem, a finite perturbative certificate over all 2^30 sections of ℤ/32∖{0,16}:
      s_0 = the ℤ[ζ_8]-component (ground 8, singles ≥ 6 > 4, pairs ≥ 2 > 0 ⟹ v_8(s_0(T')) = 8 for every T'),
      s_1 = the odd slice (ground 11, singles ≥ 5, pairs ≥ 3, triples carry v_8(8) = 12 ⟹ v_8(s_1(T')) ≥ 9 for every T');
  (e) hence v_8(L_0(T)) = 9 for every section of every fold ℤ/128∖{0,d}, d ∈ {16,48,80,112} — spot-checked on random sections;
  (f) conductor 256: the second-order rule on the four terms' coarse states (v_8, second digit) predicts v_8(L_0) exactly;
  (g) domination: the per-configuration layer identity Σ_configs = L_2 (exact), the valuation histogram of the weight-2 configurations
      (cancellation across the even classes, not termwise), and the collapse identity
      Σ_{ρ even, ρ ∉ {0, q/2}} sl_{2ρ+φ}(β) = (1+ζ_8)·[ceil_φ(β) − sl_φ(β)] for every β ∈ ℤ[ζ_{2q}], φ ≡ 0 mod 4.
Runs in ≈ 2.5 minutes (plus the import of ns1003ba_decimation).  (g5): the tail R = π_q e_j − L_0 is multilinear in the signs; its perturbative
certificate (ground 10, all 126 singles ≥ 6, sampled pairs ≥ 2; all pairs ≥ 2 by Lemma P and the chain rule) gives v_8(R(T)) ≥ 10 for all 2^126 sections."""
import sys, os, random, time, itertools
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import delta_exact, v2
from ns1003ba_decimation import mul8, add8, val8, z8pow, class_records
rng = random.Random(89); t0 = time.time(); fails = []
def check(cond, msg):
    if not cond: fails.append(msg); print("  FAIL:", msg, flush=True)
# ---------------------------------------------------------------- (a) digit calculus
def divpi(x):   # exact x/(1−ζ_8) for v_8(x) ≥ 1:  (1−ζ)^{-1} = (1−ζ^3)(1−ζ^5)(1−ζ^7)/2 = (1−ζ^3)(1+ζ)(1+ζ^3)/2
    y = mul8(mul8(mul8(x, [1, 0, 0, -1]), [1, 1, 0, 0]), [1, 0, 0, 1])
    assert all(c % 2 == 0 for c in y), (x, y)
    return [c // 2 for c in y]
def digits(x, k):   # (v_8(x), [1, d_1, …, d_{k−1}]): the π-adic digits of x from its leading position
    v = val8(x)
    if v >= 10**5: return (v, [0] * k)
    y = list(x)
    for _ in range(v): y = divpi(y)
    ds = []
    for _ in range(k):
        d = sum(y) % 2; ds.append(d); y[0] -= d; y = divpi(y)
    return (v, ds)
def rule(states):   # the cancellation rule on coarse states (v, [1, d_1]); returns v(Σ) or ('>=', v_min+2)
    vmin = min(v for v, _ in states); N = sum(1 for v, _ in states if v == vmin)
    if N % 2 == 1: return vmin
    s = sum(ds[1] for v, ds in states if v == vmin) + sum(1 for v, _ in states if v == vmin + 1)
    return vmin + 1 if s % 2 == 1 else ('>=', vmin + 2)
print("(a) digit calculus and the cancellation rule on random sums in ℤ[ζ_8]", flush=True)
cases = {}
for _ in range(400):
    m = rng.randint(2, 6); base = rng.randint(0, 6)
    xs = [mul8([rng.randint(-9, 9) for _ in range(4)], [0, 0, 0, 0]) for _ in range(m)]
    xs = []
    for _ in range(m):
        e = base + rng.choice([0, 0, 0, 1, 1, 2, 3]); x = [rng.randint(-9, 9) for _ in range(4)]
        while val8(x) != 0: x = [rng.randint(-9, 9) for _ in range(4)]
        for _ in range(e): x = mul8(x, [1, -1, 0, 0])
        xs.append(x)
    tot = [0] * 4
    for x in xs: tot = add8(tot, x)
    for x in xs:   # digits reproduce x modulo π^{v+3}
        v, ds = digits(x, 3); y = [0] * 4
        for k, dk in enumerate(ds):
            if dk:
                t = [1, 0, 0, 0]
                for _ in range(v + k): t = mul8(t, [1, -1, 0, 0])
                y = add8(y, t)
        check(val8(add8(x, [-c for c in y])) >= v + 3, f"digits of {x}")
    pred = rule([digits(x, 2) for x in xs]); vt = val8(tot)
    ok = (pred == vt) if isinstance(pred, int) else (vt >= pred[1])
    check(ok, f"rule {pred} vs {vt} on {xs}"); key = pred if isinstance(pred, int) else pred[0]; cases[key if not isinstance(key, int) else 'exact'] = cases.get(key if not isinstance(key, int) else 'exact', 0) + 1
print(f"  400 random sums: rule exact or bound satisfied in all; cases {cases}  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (b) the four terms and the pairing
WT = {0: 0, 1: 3, 2: 2, 3: 3, 4: 0}
def classes_of(h, W, eps):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); cls = {}; s = {}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]
        cls[rho] = (len(elems) == 4, class_records(elems)); s[rho] = 1
        for sg, mm in elems: s[rho] *= sg
    return cls, s
def layers(h, W, eps, j, maxw):   # the composition DP of §86(b), by weight
    q = h // 4; cls, s = classes_of(h, W, eps); state = {(0, 0, 0): [1, 0, 0, 0]}
    for rho in range(q):
        fl, E = cls[rho]; new = {}
        for (deg, ph, w), x in state.items():
            for t, et in enumerate(E):
                if deg + t > j or not any(et): continue
                w2 = w + (WT[t] if fl else 0)
                if w2 > maxw: continue
                key = (deg + t, (ph + rho * t) % (2 * h), w2); new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    out = {}
    for (deg, ph, w), x in state.items():
        if deg == j and ph % q == 0: out[w] = add8(out.get(w, [0] * 4), mul8(x, z8pow(ph // q)))
    return out
def slices_units(h, W, eps, j, d):   # s_t, u_t indexed by t = t_d (§86(d)); lower fold ℤ/q∖{0, d mod q} at conductor h/2
    q = h // 4; cls, s = classes_of(h, W, eps); rd = d % q
    Vl = [rho for rho in range(q) if rho not in (0, rd)]; Dl = delta_exact(Vl, [0 if s[rho] == 1 else 1 for rho in Vl], q, h // 8 - 1)
    S = []; U = []
    for td in range(4):
        U.append(mul8(cls[0][1][3 - td], cls[rd][1][td])); sl = [0] * 4
        for c in range(q):
            if (4 * c + rd * td) % q == 0: sl = add8(sl, mul8([Dl[c], 0, 0, 0], z8pow((4 * c + rd * td) // q)))
        S.append(sl)
    return S, U
print("(b) conductor 128: s_{t+2} = ζ_8^{d/16} s_t and L_0 = (−i)^15 [s_0 U^(0) + s_1 U^(1)], four d, 3 sections each", flush=True)
h = 128; q = 32; j = 63; pat = {}
for d in (16, 48, 80, 112):
    W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V); rd = d % q
    for k in range(3):
        eps = [0] * m if k == 0 else [rng.randint(0, 1) for _ in range(m)]
        S, U = slices_units(h, W, eps, j, d); L0 = layers(h, W, eps, j, 0)[0]
        check(S[2] == mul8(S[0], z8pow(rd // 16)) and S[3] == mul8(S[1], z8pow(rd // 16)), f"pairing d={d} k={k}")
        U0 = add8(U[0], mul8(U[2], z8pow(rd // 16))); U1 = add8(U[1], mul8(U[3], z8pow(rd // 16)))
        rhs = mul8(add8(mul8(S[0], U0), mul8(S[1], U1)), z8pow(6 * (h // 8 - 1)))
        check(rhs == L0, f"L_0 identity d={d} k={k}")
        key = (val8(S[0]), val8(S[1]), val8(U0), val8(U1), val8(L0)); pat[key] = pat.get(key, 0) + 1
print(f"  (v s_0, v s_1, v U0, v U1, v L_0) counts: {pat}  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (c) the unit lemma, exhaustive
print("(c) unit lemma: v_8(U^(0)) = v_8(U^(1)) = 1 over all 64 sign patterns × 4 removed positions", flush=True)
res = {}
for md in range(4):
    for sg0 in itertools.product((1, -1), repeat=3):
        for sgd in itertools.product((1, -1), repeat=3):
            E0 = class_records(list(zip(sg0, [1, 2, 3]))); Ed = class_records(list(zip(sgd, [mm for mm in range(4) if mm != md])))
            u = [mul8(E0[3 - td], Ed[td]) for td in range(4)]
            U0 = add8(u[0], mul8(u[2], z8pow(1))); U1 = add8(u[1], mul8(u[3], z8pow(1)))
            key = (val8(U0), val8(U1)); res[key] = res.get(key, 0) + 1
check(res == {(1, 1): 256}, f"unit lemma {res}")
print(f"  (v U0, v U1) counts {res}", flush=True)
# ---------------------------------------------------------------- (d) the conductor-64 slice theorem
print("(d) conductor 64 (h = 32): finite perturbative certificate for the two feeding slices over all 2^30 sections", flush=True)
hl = 32; jl = 15; Vl = [v for v in range(hl) if v not in (0, 16)]
def shift(D, s, h):
    out = [0] * h
    for c, x in enumerate(D):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        out[cc] += sg * x
    return out
def sl0(D):
    out = [0] * 4
    for c in range(0, hl, 8): out = add8(out, mul8([D[c], 0, 0, 0], z8pow(c // 8)))
    return out
def sl1(D):
    out = [0] * 4
    for c in range(4, hl, 8): out = add8(out, mul8([D[c], 0, 0, 0], z8pow((c + 4) // 8)))
    return out
G = delta_exact(Vl, [0] * 30, hl, jl); g0, g1 = val8(sl0(G)), val8(sl1(G))
s0 = []; s1 = []
for v in Vl:
    D1 = shift(delta_exact([u for u in Vl if u != v], [0] * 29, hl, jl - 1), v, hl); s0.append(val8(sl0(D1))); s1.append(val8(sl1(D1)))
p0 = []; p1 = []
for v, w in itertools.combinations(Vl, 2):
    D2 = shift(delta_exact([u for u in Vl if u not in (v, w)], [0] * 28, hl, jl - 2), v + w, hl); p0.append(val8(sl0(D2))); p1.append(val8(sl1(D2)))
print(f"  s_0: ground {g0}, singles min {min(s0)}, pairs min {min(p0)}  →  v_8(s_0(T')) = {g0} for all sections iff singles > {g0-4} and pairs > {g0-8}")
print(f"  s_1: ground {g1}, singles min {min(s1)}, pairs min {min(p1)}  →  v_8(s_1(T')) ≥ min({g1}, 4+{min(s1)}, 8+{min(p1)}, 12) = {min(g1, 4+min(s1), 8+min(p1), 12)}")
check(g0 == 8 and min(s0) > 4 and min(p0) > 0, "s_0 certificate"); check(min(g1, 4 + min(s1), 8 + min(p1), 12) >= 9, "s_1 bound")
bad = 0
for _ in range(150):
    eps = [rng.randint(0, 1) for _ in range(30)]; D = delta_exact(Vl, eps, hl, jl)
    if val8(sl0(D)) != 8 or val8(sl1(D)) < 9: bad += 1
check(bad == 0, "conductor-64 spot check"); print(f"  150 random conductor-64 sections: v_8 s_0 = 8 and v_8 s_1 ≥ 9 in all but {bad}  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (e) conductor 128: v_8(L_0) = 9 for all sections (theorem), spot check
print("(e) conductor 128: v_8(L_0(T)) = 9, 8 random sections per d", flush=True)
bad = 0
for d in (16, 48, 80, 112):
    W = {0, d}; V = [v for v in range(h) if v not in W]
    for _ in range(8):
        eps = [rng.randint(0, 1) for _ in range(len(V))]
        if val8(layers(h, W, eps, j, 0)[0]) != 9: bad += 1
check(bad == 0, "conductor-128 L_0"); print(f"  failures {bad}/32  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (f) conductor 256: the rule on the four coarse states
print("(f) conductor 256: the second-order rule on (v_8, d_1) of the four terms versus the exact v_8(L_0)", flush=True)
h2 = 256; q2 = 64; j2 = 127; W = {0, 16}; V = [v for v in range(h2) if v not in W]; out = []
for k in range(4):
    eps = [0] * len(V) if k == 0 else [rng.randint(0, 1) for _ in range(len(V))]
    S, U = slices_units(h2, W, eps, j2, 16); L0 = layers(h2, W, eps, j2, 0)[0]
    terms = [mul8(U[t], S[t]) for t in range(4)]; st = [digits(x, 2) for x in terms]; pred = rule(st); v0 = val8(L0)
    ok = (pred == v0) if isinstance(pred, int) else (v0 >= pred[1]); check(ok, f"rule at 256 k={k}: {pred} vs {v0}")
    out.append((tuple(v for v, _ in st), pred, v0))
print(f"  (valuations of the four terms, rule, exact): {out}  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (g) domination: the layer identity and the collapse identity
print("(g) conductor 128, d = 16: weight-2 layer per even full class; Σ_configs = L_2; valuation histogram", flush=True)
def config_contrib(h, W, eps, j, D):
    q = h // 4; cls, s = classes_of(h, W, eps); state = {(0, 0): [1, 0, 0, 0]}
    for rho in range(q):
        fl, E = cls[rho]
        if rho in D: opts = [(D[rho], E[D[rho]])]
        elif fl: opts = [(0, E[0]), (4, E[4])]
        else: opts = list(enumerate(E))
        new = {}
        for (deg, ph), x in state.items():
            for t, et in opts:
                if deg + t > j or not any(et): continue
                key = (deg + t, (ph + rho * t) % (2 * h)); new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    out = [0] * 4
    for (deg, ph), x in state.items():
        if deg == j and ph % q == 0: out = add8(out, mul8(x, z8pow(ph // q)))
    return out
W = {0, 16}; V = [v for v in range(h) if v not in W]
for k in range(2):
    eps = [0] * len(V) if k == 0 else [rng.randint(0, 1) for _ in range(len(V))]; L2 = layers(h, W, eps, j, 2)[2]
    tot = [0] * 4; hist = {}
    for rho in range(2, q, 2):
        if rho == 16: continue
        x = config_contrib(h, W, eps, j, {rho: 2}); tot = add8(tot, x)
        if any(x): hist[val8(x)] = hist.get(val8(x), 0) + 1
    check(tot == L2, f"layer identity w=2 k={k}")
    print(f"  section {k}: configuration valuations {dict(sorted(hist.items()))}, v_8(L_2) = {val8(L2)} (≥ 10 needed; L_0 has 9)  [{time.time()-t0:.0f}s]", flush=True)
print("(g') collapse identity Σ_{ρ even full} sl_{2ρ+φ}(β) = (1+ζ_8)[ceil_φ(β) − sl_φ(β)], random β, q = 32, 64", flush=True)
def sl(beta, q, phi):
    out = [0] * 4
    for c in range(q):
        if (4 * c + phi) % q == 0: out = add8(out, mul8([beta[c], 0, 0, 0], z8pow((4 * c + phi) // q)))
    return out
def ceil_phi(beta, q, phi):
    out = [0] * 4
    for c in range(q): out = add8(out, mul8([beta[c], 0, 0, 0], z8pow(-((-(4 * c + phi)) // q))))
    return out
for qq in (32, 64):
    for phi in (0, 16, 32, 48):
        for _ in range(3):
            beta = [rng.randint(-20, 20) for _ in range(qq)]
            lhs = [0] * 4
            for rho in range(0, qq, 2):
                if rho in (0, qq // 2): continue
                lhs = add8(lhs, sl(beta, qq, 2 * rho + phi))
            rhs = mul8([1, 1, 0, 0], add8(ceil_phi(beta, qq, phi), [-c for c in sl(beta, qq, phi)]))
            check(lhs == rhs, f"collapse q={qq} phi={phi}")
print(f"  verified  [{time.time()-t0:.0f}s]", flush=True)
# ---------------------------------------------------------------- (g5) domination at the prize conductor: the tail R = π_q e_j − L_0 over all 2^126 sections
print("(g5) conductor 128, d = 16: perturbative certificate of the tail R(T) = π_q(e_j(T)) − L_0(T) (multilinear in the 126 signs)", flush=True)
FB = 128   # bit-packed exact subset-sum counts: one 128-bit field per residue (counts ≤ binom(126,63) < 2^123)
def component_exact(V, eps, h, j):   # the ℤ[ζ_8]-component of e_j(T), exact, via packed big integers
    n = 2 * h; T = [v + h * e for v, e in zip(V, eps)]; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    fld = lambda c: (N[j] >> (FB * c)) & ((1 << FB) - 1)
    return [fld(c) - fld(c + h) for c in (0, h // 4, h // 2, 3 * h // 4)]
def sym(x): return list(x)
W = {0, 16}; V = [v for v in range(h) if v not in W]; m = len(V)
eps = [rng.randint(0, 1) for _ in range(m)]; Dx = delta_exact(V, eps, h, j)
check([Dx[c] for c in (0, 32, 64, 96)] == component_exact(V, eps, h, j), "component_exact vs delta_exact")
def R(eps):   # the tail π_q(e_j(T)) − L_0(T), exact
    P = component_exact(V, eps, h, j); L0 = layers(h, W, eps, j, 0)[0]; return [a - b for a, b in zip(P, L0)]
def v8m(x): return val8(x)
R0 = R([0] * m); g = v8m(R0)
singles = {}
for idx in range(m):
    e = [0] * m; e[idx] = 1; Rv = R(e); c1 = [(a - b) for a, b in zip(R0, Rv)]
    check(all(c % 2 == 0 for c in c1), f"single {idx} parity"); singles[V[idx]] = v8m([c // 2 for c in c1])
pairs = []
Rs = {}
for _ in range(40):
    a, b = sorted(rng.sample(range(m), 2)); e = [0] * m; e[a] = 1; e[b] = 1; Rab = R(e)
    for idx in (a, b):
        if idx not in Rs: ee = [0] * m; ee[idx] = 1; Rs[idx] = R(ee)
    c2 = [(w - x - y + z) for w, x, y, z in zip(R0, Rs[a], Rs[b], Rab)]
    check(all(c % 4 == 0 for c in c2), f"pair {a},{b} parity"); pairs.append(v8m([c // 4 for c in c2]))
spot = [v8m(R([rng.randint(0, 1) for _ in range(m)])) for _ in range(10)]
print(f"  ground v_8(R(V)) = {g}; all 126 singles v_8(c_v) ≥ {min(singles.values())} (values {sorted(set(singles.values()))}); 40 sampled pairs v_8(c_vv') ≥ {min(pairs)}; 10 random sections v_8(R(T)) = {spot}  [{time.time()-t0:.0f}s]", flush=True)
check(g >= 10 and min(singles.values()) >= 6 and min(pairs) >= 2 and min(spot) >= 10, "tail certificate")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
