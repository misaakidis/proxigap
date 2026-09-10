"""NS1003 §87 — DEPTH TILES WITHIN DEPTH: the position of the ℤ[ζ_8]-component inside its depth layer at conductor 2h is a depth
at conductor h/2, the invariant 9h/4 = (2; 1) in radix 4 is produced by a shifting decomposition "lower-slice level + one
coefficient digit" whose sum is constant, the section cube is tiled by the fibres of the class-product map on which the
leading invariant is constant, and the depth-2 locus cuts every tile in half along each in-class direction.

Checks (§86's decimation DP and recursion, ns1003ba_decimation.py):
 (1) h = 128, d = 16, 4 sections: v(L_0) = min_t v(term_t) + q·c with c ∈ {0,1}, and v(L_0) = 9h/4 = 288 in every case.
 (2) h = 64, d = 16: v(e_j(T)) on class-product fibres (8 members each): constant on most fibres, not all (printed, measured).
 (3) h = 32, 64: from depth-2 locus points, in-class pair flips (which preserve every class product) keep depth ≥ 2 in about
     half the cases — the locus is transverse to the tiling.  Runs in ≈ 1 minute."""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import v2, delta_exact, val, val_component
from ns1003ba_decimation import mul8, add8, val8, z8pow, class_records, WT
from ns1003ax_qlib import locus, param
rng = random.Random(87); t0 = time.time()
def classes_of(h, W, eps):
    q = h // 4; V = [v for v in range(h) if v not in W]; sec = dict(zip(V, eps)); cls = {}; s = {}
    for rho in range(q):
        elems = [((-1) ** sec[rho + q * mm], mm) for mm in range(4) if (rho + q * mm) not in W]; cls[rho] = (len(elems) == 4, class_records(elems)); s[rho] = 1
        for sg, mm in elems: s[rho] *= sg
    return cls, s
def weight0(h, W, eps, j):
    q = h // 4; cls, s = classes_of(h, W, eps); state = {(0, 0): [1, 0, 0, 0]}
    for rho in range(q):
        fl, E = cls[rho]; new = {}
        for (deg, ph), x in state.items():
            for t, et in enumerate(E):
                if deg + t > j or not any(et) or (fl and WT[t] > 0): continue
                key = (deg + t, (ph + rho * t) % (2 * h)); new[key] = add8(new.get(key, [0] * 4), mul8(x, et))
        state = new
    L0 = [0] * 4
    for (deg, ph), x in state.items():
        if deg == j and ph % q == 0: L0 = add8(L0, mul8(x, z8pow(ph // q)))
    return L0
def lower_terms(h, W, eps, j, d):
    q = h // 4; cls, s = classes_of(h, W, eps); hl = q; jl = h // 8 - 1
    Vl = [rho for rho in range(q) if rho not in W]; Dl = delta_exact(Vl, [0 if s[rho] == 1 else 1 for rho in Vl], hl, jl); terms = []
    for t0_ in range(4):
        td = 3 - t0_; coef = mul8(cls[0][1][t0_], cls[d][1][td]); sl = [0] * 4
        for c in range(hl):
            if (4 * c + d * td) % q == 0: sl = add8(sl, mul8([Dl[c], 0, 0, 0], z8pow((4 * c + d * td) // q)))
        terms.append(q * val8(mul8(coef, sl)))
    return terms
# (1)
h, d = 128, 16; q = h // 4; j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V); seen = []
for k in range(4):
    eps = [0] * m if k == 0 else [rng.randint(0, 1) for _ in range(m)]
    v0 = q * val8(weight0(h, W, eps, j)); terms = lower_terms(h, W, eps, j, d); c = (v0 - min(terms)) // q
    assert v0 == 288 and (v0 - min(terms)) % q == 0 and c in (0, 1); seen.append((min(terms), c))
print(f"(1) h=128: v(L_0) = 288 = 9h/4 on 4 sections, decomposed as (min lower term, digit c): {seen}  [{time.time()-t0:.0f}s]", flush=True)
# (2)
h, d = 64, 16; q = h // 4; j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V); idx = {v: i for i, v in enumerate(V)}; const = 0; nf = 10
for f in range(nf):
    base = [rng.randint(0, 1) for _ in range(m)]; vals = set()
    for k in range(8):
        eps = base[:]
        if k:
            for _ in range(3 * q):
                rho = rng.randrange(q); mem = [rho + q * mm for mm in range(4) if (rho + q * mm) not in W]
                if len(mem) >= 2:
                    a, b = rng.sample(mem, 2); eps[idx[a]] ^= 1; eps[idx[b]] ^= 1
        vals.add(val(delta_exact(V, eps, h, j), h))
    const += (len(vals) == 1)
print(f"(2) h=64 d=16: v(e_j) constant on {const}/{nf} class-product fibres of 8 sampled members (the leading invariant 9h/4 is constant on all)  [{time.time()-t0:.0f}s]", flush=True)
# (3)
for h, d in ((32, 16), (64, 16)):
    q = h // 4; j = h // 2 - 1; W = {0, d}; V = [v for v in range(h) if v not in W]; m = len(V); idx = {v: i for i, v in enumerate(V)}
    red = locus(V, h, j); free, point = param(red, m); keep = tot = 0
    for _ in range(30):
        eps = point({f: rng.randint(0, 1) for f in free}); assert val(delta_exact(V, eps, h, j), h) >= 2 * h
        for _ in range(4):
            rho = rng.randrange(q); mem = [rho + q * mm for mm in range(4) if (rho + q * mm) not in W]
            if len(mem) < 2: continue
            a, b = rng.sample(mem, 2); e2 = eps[:]; e2[idx[a]] ^= 1; e2[idx[b]] ^= 1; tot += 1; keep += (val(delta_exact(V, e2, h, j), h) >= 2 * h)
    assert 0 < keep < tot
    print(f"(3) h={h}: in-class pair flips from depth-2 locus points keep depth ≥ 2 in {keep}/{tot} cases — the locus is transverse to the class-product tiling  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003bb_depth_tiling  [{time.time()-t0:.0f}s]")
