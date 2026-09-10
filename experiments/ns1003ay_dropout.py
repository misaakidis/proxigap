"""NS1003 §84 — THE SECTION DROPS OUT OF THE ℚ(i)-TRACE: FOR THE TWO-POINT FOLDS AT THE MIDDLE LAYER AND c ≡ 0 (mod 8),
Δ_j(ε)(c) + Δ_j(ε)(c+h/2) ≡ F_0(c) (mod 8) FOR EVERY SECTION ε — SO A GROUND-STATE CONGRUENCE F_0(c) ≡ 4 (mod 8) PROVES
DEPTH ≤ 2 FOR ALL 2^m SECTIONS AT ONCE.

Layers (§83(a)): Δ_j(ε) ≡ D_0 − 2Σ_v ε_v D_1^v + 4Σ_{v<v'} ε_vε_{v'} D_2^{vv'} (mod 8).  Mod 2 the linear and quadratic
layers are the shifted GROUP-RING records of the one- and two-point deletions of the fold:
      D_1^v ≡ u^v·ē^{grp}_{j−1}(V∖v),   D_2^{vv'} ≡ u^{v+v'}·ē^{grp}_{j−2}(V∖{v,v'})   in 𝔽_2[ℤ/h]      (exact).
Drop-out lemma (verified completely at h = 32, 64; sampled at 128): for V = ℤ/h∖{0,d}, j = h/2−1, c ≡ 0 (mod 8):
      F_1^v(c) := D_1^v(c) + D_1^v(c+h/2) ≡ 0 (mod 4) for every v,   F_2^{vv'}(c) := D_2^{vv'}(c) + D_2^{vv'}(c+h/2) ≡ 0 (mod 2) for every pair,
hence Δ_j(ε)(c) + Δ_j(ε)(c+h/2) ≡ F_0(c) := D_0(c) + D_0(c+h/2) (mod 8) for every section.  With F_0(0) ≡ 4 (mod 8):
  conductor 64, rigid fold ℤ/32∖{0,16}: every section has Δ(0)+Δ(16) ≡ 4 (mod 8) — depth ≤ 2 for all 2^30 sections;
  conductor 128, fold ℤ/64∖{0,16}:      every section has Δ(0)+Δ(32) ≡ 4 (mod 8) — depth ≤ 2 for all 2^62 sections
  (the 1,891 pairs completed in the scratch run dropout64.log; this harness checks all singles and 300 pairs).
For the rigid fold at conductor 128, F_0(c) ≡ 0 (mod 8) at every c ≡ 0 (mod 8): the trace carries no certificate there.
Runs in ≈ 3 minutes."""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003ax_qlib import delta, family
rng = random.Random(1); t0 = time.time()
def grp_record_mod2(V, k, h):
    P = [[0] * h for _ in range(k + 1)]; P[0][0] = 1
    for v in V:
        for t in range(k, 0, -1):
            for c in range(h):
                if P[t - 1][c]: P[t][(c + v) % h] ^= 1
    return P[k]
def shift(bits, s, h): s %= h; return bits[-s:] + bits[:-s] if s else bits[:]
# (1) the layers mod 2 are shifted group-ring deletion records — random folds
for h in (16, 32):
    ok = tot = 0
    for _ in range(12):
        m = rng.randint(4, h - 1); V = sorted(rng.sample(range(h), m)); j = rng.randint(2, m - 1); D0 = delta(V, [0] * m, h, j, 8)
        for idx in rng.sample(range(m), 3):
            v = V[idx]; e = [0] * m; e[idx] = 1; Dv = delta(V, e, h, j, 8)
            assert [((D0[c] - Dv[c]) // 2) % 2 for c in range(h)] == shift(grp_record_mod2([x for x in V if x != v], j - 1, h), v, h)
            idx2 = rng.choice([i for i in range(m) if i != idx]); v2 = V[idx2]
            e2 = [0] * m; e2[idx] = 1; e2[idx2] = 1; Dvv = delta(V, e2, h, j, 8); e3 = [0] * m; e3[idx2] = 1; Dv2 = delta(V, e3, h, j, 8)
            assert [((Dvv[c] - Dv[c] - Dv2[c] + D0[c]) // 4) % 2 for c in range(h)] == shift(grp_record_mod2([x for x in V if x not in (v, v2)], j - 2, h), v + v2, h)
            tot += 1
    print(f"h={h}: linear and quadratic layers ≡ shifted group-ring deletion records on {tot} random (fold, v, v') triples  [{time.time()-t0:.0f}s]", flush=True)
# (2) drop-out lemma and the ground-state congruence
def dropout(h, fam, pairs_cap):
    V, j = family(h, fam); m = len(V); D0 = delta(V, [0] * m, h, j, 8); cs = [c for c in range(h // 2) if c % 8 == 0]
    F0 = {c: (D0[c] + D0[c + h // 2]) % 8 for c in cs}; Dv = {}; v1 = v2 = 0
    for idx in range(m):
        e = [0] * m; e[idx] = 1; Dv[idx] = delta(V, e, h, j, 8); f1 = [((D0[c] - Dv[idx][c]) % 8) // 2 for c in range(h)]
        v1 += sum(1 for c in cs if (f1[c] + f1[c + h // 2]) % 4)
    allp = list(itertools.combinations(range(m), 2)); pairs = allp if len(allp) <= pairs_cap else rng.sample(allp, pairs_cap)
    for a, b in pairs:
        e2 = [0] * m; e2[a] = 1; e2[b] = 1; Dvv = delta(V, e2, h, j, 8); f2 = [((Dvv[c] - Dv[a][c] - Dv[b][c] + D0[c]) % 8) // 4 for c in range(h)]
        v2 += sum(1 for c in cs if (f2[c] + f2[c + h // 2]) % 2)
    return m, j, len(pairs), len(allp), v1, v2, F0
m, j, np_, na, v1, v2, F0 = dropout(32, "rigid", 10 ** 6); assert (v1, v2) == (0, 0) and F0[0] == 4
print(f"h=32 rigid (m={m}, j={j}): all {m} singles and all {np_} pairs drop out at c ≡ 0 mod 8; F_0 mod 8 = {F0} — every one of the 2^{m} sections has Δ(0)+Δ(16) ≡ 4 mod 8: depth ≤ 2 at conductor 64  [{time.time()-t0:.0f}s]", flush=True)
m, j, np_, na, v1, v2, F0 = dropout(64, "two16", 300); assert (v1, v2) == (0, 0) and F0[0] == 4
print(f"h=64 ℤ/h∖{{0,16}} (m={m}, j={j}): all {m} singles and {np_}/{na} pairs drop out; F_0 mod 8 = {F0} — with the complete pair run (scratch), every one of the 2^{m} sections has Δ(0)+Δ(32) ≡ 4 mod 8: depth ≤ 2 at conductor 128  [{time.time()-t0:.0f}s]", flush=True)
m, j, np_, na, v1, v2, F0 = dropout(64, "rigid", 120); assert (v1, v2) == (0, 0) and all(x == 0 for x in F0.values())
print(f"h=64 rigid: drops out too, but F_0 ≡ 0 mod 8 at every c ≡ 0 mod 8 — the trace carries no certificate for the rigid fold at conductor 128  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003ay_dropout  [{time.time()-t0:.0f}s]")
