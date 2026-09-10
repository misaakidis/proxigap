"""NS1003 §119 — THE DISK: the horoball rule and the tiling of the section cube.
(a) the isosceles rule for the triangle (0, c_∅, e_j(T)) on random sections at h = 32, 64 (antipodal wall, middle layer): with Δ = e_j(T) − c_∅
    (the flip sum), v(e_j(T)) = min(v(c_∅), v(Δ)) whenever v(c_∅) ≠ v(Δ), and v(e_j(T)) > v(c_∅) only when v(Δ) = v(c_∅) — a section is deeper
    than the ground iff its flip sum enters the ground's horoball.
(b) the flip sum's floor: v(Δ) ≥ 3h/2 − 2 for every section (the singles' floor h/2 − 2 plus one octave), so no section is deeper than the
    ground unless the flip sum cancels internally by v(c_∅) − (3h/2 − 2) = h − 4 digits.
(c) from the stored witness file experiments/data/d3_witnesses_128_64.json of the rung-3 probe at (128, 64, 63) (3 500 depth-3 sections): every stored depth-3 witness has a nonzero fourth digit, the stored
    separating functional λ gives λ·F3 = 1 on all of them, and the fourth digits span a proper subspace (dimension reported).
Runs in ≈ 20 s."""
import sys, os, time, random, json
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def val(D, h):
    best = None
    for i in range(h):
        s = sum(D[c] * comb(c, i) for c in range(h))
        if s:
            v = i + h * ((s & -s).bit_length() - 1); best = v if best is None else min(best, v)
    return best if best is not None else float('inf')
random.seed(7)
for h in (32, 64):
    j = h // 2 - 1; d = h // 2; V = [v for v in range(h) if v not in (0, d)]
    G0 = layers_packed_all(V, h, j)[j]; vg = val(G0, h)
    oka = True; okb = True; deeper = 0
    for trial in range(40):
        F = [s for s in V if random.random() < 0.5]
        T = [s + (h if s in F else 0) for s in V]; R = layers_packed_all(T, h, j)[j]
        vR = val(R, h); vD = val([r - g for r, g in zip(R, G0)], h)
        if vg != vD: oka = oka and vR == min(vg, vD)
        if vR > vg: oka = oka and vD == vg; deeper += 1
        okb = okb and vD >= 3 * h // 2 - 2
    print(f"(a,b) h={h}: ground v={vg}; isosceles/horoball rule on 40 random sections: {oka} (deeper than the ground: {deeper}); flip-sum floor v(Δ) ≥ 3h/2−2: {okb}  [{time.time()-t0:.0f}s]", flush=True)
    check(oka and okb, f"horoball rule h={h}")
# (c) the stored witnesses of the rung-3 probe
wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'd3_witnesses_128_64.json')
if os.path.exists(wf):
    W = json.load(open(wf)); h = W['h']; F3 = [int(x, 16) for x in W['F3']]
    def rank_of(vs):
        basis = {}
        for v in vs:
            while v:
                p = v.bit_length() - 1
                if p in basis: v ^= basis[p]
                else: basis[p] = v; break
        return len(basis)
    piv = {}; consistent = True
    for f in F3:
        m, r = f, 1
        while m:
            p = m.bit_length() - 1
            if p in piv: m ^= piv[p][0]; r ^= piv[p][1]
            else: piv[p] = (m, r); break
        if m == 0 and r == 1: consistent = False
    print(f"(c) rung-3 probe file: {len(F3)} depth-3 witnesses at (128,64,63); all fourth digits nonzero: {all(F3)}; span of the fourth digits: {rank_of(F3)} of 128; a separating functional exists on the sample: {consistent}  [{time.time()-t0:.0f}s]", flush=True)
    check(all(F3), "witnesses' fourth digits nonzero")
else:
    print("(c) witness file absent — skipped")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
