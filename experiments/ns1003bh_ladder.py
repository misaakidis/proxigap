"""NS1003 §93 — THE DEPTH LADDER AFTER THE CRYSTALLINE LAYER.  For a fold V ⊂ ℤ/h, a layer j and the band π_q (q = h/4), with sections
T = V + hε and c_F the flip-derivatives of the band at the ground (c_∅ = ground band, c_v = (c_∅ − band(flip v))/2, c_vv' = (…)/4):
  (a) the quadratic Walsh form, exact modulo 8:  band(ε) ≡ c_∅ − 2 Σ_v ε_v c_v + 4 Σ_{v<v'} ε_v ε_v' c_vv'  (mod 8)  — since flips of order
      three carry 8 — checked with ALL singles and pairs at h = 64 on 20 random sections;
  (b) the affine criterion: in the tie-free coordinates (r_0, r_1) the pairs and triples are invisible modulo 8 (v_8(c_vv') ≥ 2 by Lemma P
      forces r_0, r_1 of 4c_vv' ≡ 0 mod 8) and the singles enter through their half-bits β_v = (r_0(c_v)/2, r_1(c_v)/2) mod 2 (well defined
      by Lemma S), so with γ = (r_0/4, r_1/4)(c_∅) mod 2 and W = span_𝔽_2{β_v}:
          (r_0, r_1)(band(ε)) ≡ 0 (mod 8) for some section  ⟺  c_∅ has r_0, r_1 ≡ 0 (mod 4) and γ ∈ W,
      and otherwise every section has v_8(band) ≤ 9, i.e. depth ≤ 2.  Checked: h = 64, 128 (all singles: W = 0, γ = (0,1)) — §85's
      certificate is the case W = 0; h = 512: γ = (0,1), the bad singles v ≡ ±3, ±5 (mod 16) have β = (1,1), good ones β = 0, so
      W = {0, (1,1)} ∌ γ, and the flipped sections computed directly obey the affine prediction ((0,4) ↔ (4,0) mod 8, depth 2 kept).
Runs in ≈ 2 minutes (plus the import of ns1003ba_decimation)."""
import sys, os, time, random, itertools
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003ba_decimation import val8
t0 = time.time(); rng = random.Random(93); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def band(V, eps, h, j):   # the ℤ[ζ_8]-component of e_j(T), exact (bit-packed subset-sum counts)
    FB = h + 8; n = 2 * h; T = [v + h * e for v, e in zip(V, eps)]; mask = (1 << (FB * n)) - 1; N = [0] * (j + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(j, 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; q = h // 4
    return [((N[j] >> (FB * c)) & f) - ((N[j] >> (FB * (c + h))) & f) for c in (0, q, 2 * q, 3 * q)]
def rs(f): return [sum(f[m] * comb(m, i) for m in range(4)) for i in range(4)]
print("(a) the quadratic Walsh form modulo 8 at h = 64 (all 62 singles, all 1891 pairs)", flush=True)
h = 64; j = 31; V = [v for v in range(h) if v not in (0, 16)]; m = len(V)
c0 = band(V, [0] * m, h, j); R1 = {}
for idx in range(m):
    e = [0] * m; e[idx] = 1; R1[idx] = band(V, e, h, j)
cv = {idx: [(a - b) // 2 for a, b in zip(c0, R1[idx])] for idx in range(m)}
cvv = {}
for a, b in itertools.combinations(range(m), 2):
    e = [0] * m; e[a] = 1; e[b] = 1; Rab = band(V, e, h, j); cvv[(a, b)] = [(w - x - y + z) // 4 for w, x, y, z in zip(c0, R1[a], R1[b], Rab)]
ok = 0
for _ in range(20):
    eps = [rng.randint(0, 1) for _ in range(m)]; ex = band(V, eps, h, j); pred = list(c0)
    for idx in range(m):
        if eps[idx]: pred = [p - 2 * c for p, c in zip(pred, cv[idx])]
    for (a, b), c in cvv.items():
        if eps[a] and eps[b]: pred = [p + 4 * x for p, x in zip(pred, c)]
    ok += all((p - x) % 8 == 0 for p, x in zip(pred, ex))
check(ok == 20, "Walsh form mod 8"); print(f"  identity holds on {ok}/20 random sections; min v_8 of singles {min(val8(c) for c in cv.values())}, of pairs {min(val8(c) for c in cvv.values())}  [{time.time()-t0:.0f}s]", flush=True)
print("(b) the affine criterion: γ, the half-bits β_v and W = span{β_v}", flush=True)
def half_bits(V, h, j, vs):
    m = len(V); pos = {v: i for i, v in enumerate(V)}; g = band(V, [0] * m, h, j); rg = rs(g)
    assert rg[0] % 4 == 0 and rg[1] % 4 == 0
    gamma = ((rg[0] // 4) % 2, (rg[1] // 4) % 2); W = {(0, 0)}; betas = {}
    for v in vs:
        e = [0] * m; e[pos[v]] = 1; c = [(a - b) // 2 for a, b in zip(g, band(V, e, h, j))]; r = rs(c)
        check(r[0] % 2 == 0 and r[1] % 2 == 0, f"Lemma S half-bits h={h} v={v}")
        b = ((r[0] // 2) % 2, (r[1] // 2) % 2); betas[v] = b
        if b != (0, 0): W = W | {(x ^ b[0], y ^ b[1]) for (x, y) in W}
    return gamma, betas, W, g
for h in (64, 128):
    j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; gamma, betas, W, _ = half_bits(V, h, j, V)
    check(gamma == (0, 1) and W == {(0, 0)}, f"affine criterion h={h}")
    print(f"  h={h}: γ = {gamma}, all {len(betas)} singles have β = 0, W = {sorted(W)}: γ ∉ W — every section has v_8(band) ≤ 9 (§85's case)  [{time.time()-t0:.0f}s]", flush=True)
h = 512; j = 255; V = [v for v in range(h) if v not in (0, 16)]
vs = [3, 5, 11, 13, 19, 29, 1, 2, 4, 8]; gamma, betas, W, g = half_bits(V, h, j, vs)
print(f"  h={h}: γ = {gamma}; β_v: {betas}; W (from this sample) = {sorted(W)}; γ ∉ W: {gamma not in W}  [{time.time()-t0:.0f}s]", flush=True)
check(gamma == (0, 1) and all(betas[v] == (1, 1) for v in (3, 5, 11, 13, 19, 29)) and all(betas[v] == (0, 0) for v in (1, 2, 4, 8)), "h=512 half-bits")
m = len(V); pos = {v: i for i, v in enumerate(V)}
for flips in ([3], [3, 5], [3, 19, 35]):
    e = [0] * m
    for v in flips: e[pos[v]] = 1
    f = band(V, e, h, j); r = rs(f); pred = tuple((gamma[i] + sum(1 for v in flips)) % 2 for i in range(2)) if False else ((gamma[0] + len(flips)) % 2, (gamma[1] + len(flips)) % 2)
    got = ((r[0] // 4) % 2, (r[1] // 4) % 2); check(r[0] % 4 == 0 and r[1] % 4 == 0 and got == pred and val8(f) <= 9, f"flip {flips}")
    print(f"  h={h} flips {flips}: (r_0/4, r_1/4) mod 2 = {got}, affine prediction {pred}, v_8(band) = {val8(f)}  [{time.time()-t0:.0f}s]", flush=True)
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
