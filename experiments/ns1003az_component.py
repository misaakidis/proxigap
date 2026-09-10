"""NS1003 §85 — THE DROP-OUT IN COMPONENT FORM, AND THE MOD-2 HALF PROVED.

Setting (§§82–84): h = 2^k, ζ = ζ_{2h}, 𝔭 = (1−ζ), v(2) = h; V = ℤ/h∖{0,d} with 16 | d, middle layer j = h/2−1;
Δ_j(T) ∈ ℤ^h the coefficient vector of e_j(T) = Σ_c Δ(c)ζ^c for a section T = V + hε; D_1^v = ζ^v e_{j−1}(V∖v),
D_2^{vv'} = ζ^{v+v'} e_{j−2}(V∖{v,v'}) (ground section), so e_j(T) = e_j(V) − 2Σε_v D_1^v + 4Σε_vε_{v'}D_2^{vv'} − 8(…).
π_q(β) := the ℤ[ζ^q]-component of β (coefficients at c ≡ 0 mod q) = (1/q)·Tr_{ℚ(ζ_{2h})/ℚ(ζ_{2h/q})}(β).

(1) The mod-2 lemmas (proved in §85(c) from the divided-difference identities below), stated in 𝔽_2[ℤ/h'] = ℤ[ζ]/(1−i),
    h' = h/2, y = image of ζ, z = 1+y, for 8 | d:
      singles:  y^v h_{h'−2}(1, y^d, y^v)            = [v odd]·y z^{h'−2}
      pairs:    y^{v+v'} h_{h'−3}(1, y^d, y^v, y^{v'}) = 0                 if v ≡ v' (mod 4) or v, v' both even,
                                                     = y z^{h'−2}         if v, v' odd, v ≢ v' (mod 4),
                                                     = y z^{h'−3}         if {v mod 4, v' mod 4} = {1,0} or {3,2},
                                                     = y² z^{h'−3}        if {v mod 4, v' mod 4} = {3,0} or {1,2}.
    By §67(FS) these are the images of D_1^v and D_2^{vv'}; none is supported on 4ℤ/h' (the pairs) resp. on the even
    residues (the singles), so π_q(D_2^{vv'}) ≡ 0 (mod 1−i) for every q ∈ 4ℤ and π_q(D_1^v) ≡ 0 (mod 1−i) for every even q.
(2) The exact identities behind them (bialternant = divided difference of x^{h'} at the nodes ζ^w, i^w = (ζ^w)^{h'}):
      A_v := h_{h'−2}(1, ζ^d, ζ^v) = (i^v − 1)/((ζ^v − 1)(ζ^v − ζ^d))        (4 | d),
      ζ^{v+v'} h_{h'−3}(1, ζ^d, ζ^v, ζ^{v'}) = ζ^{v+v'}(A_v − A_{v'})/(ζ^v − ζ^{v'}).
(3) The component certificate (§85(b), a theorem): if G := v(π_q e_j(V)) < 3h, v(π_q D_1^v) > G − h for all v and
    v(π_q D_2^{vv'}) > G − 2h for all pairs, then v(π_q e_j(T)) = G for every section T, so v(e_j(T)) ≤ G < 3h: depth ≤ 2.
    The pairs' condition is implied by (1) whenever G < 5h/2. Checked here with q = h/4 (the ℤ[ζ_8]-component: the four
    coefficients Δ(0), Δ(h/4), Δ(h/2), Δ(3h/4)) at h = 32, 64, 128 (all singles; scratch explore85d_256_16.log adds h = 256), for
    d = 16 (Galois dilation covers d = 16·odd): G = 9h/4 for h ≥ 64 and every single ≥ 3h/2. Elementary form of the certificate:
    r_1(Δ) := Δ(h/4) + 2Δ(h/2) + 3Δ(3h/4) ≡ 4 (mod 8) for every section (h ≥ 64), checked on random sections.
(4) Ground-state laws (measured): v(e_j(V)) = 3h/2 + 2^{v_2 d} − 6 for 3 ≤ v_2 d ≤ k−2; v(π_16 e_j(V)) = 5h/2 − 16 (v_2 d = 4).
(5) The [X] of §84(b): at h = 128 the trace drop-out fails at c ∈ {8, 40} (d = 16) — recorded here.
Runs in ≈ 1 minute."""
import sys, os, random, itertools, time
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
rng = random.Random(85); t0 = time.time()
def v2(x):
    if x == 0: return 10 ** 6
    return (x & -x).bit_length() - 1
# ---- exact records over ℤ, coefficient vectors in ℤ[ζ_{2h}] = ℤ[x]/(x^h + 1)
def counts_exact(T, n, j):
    N = [[0] * n for _ in range(j + 1)]; N[0][0] = 1
    for s in T:
        for jj in range(j, 0, -1):
            row = N[jj]; prev = N[jj - 1]
            for c in range(n):
                if prev[c]: row[(c + s) % n] += prev[c]
    return N[j]
def delta_exact(V, eps, h, j):
    n = 2 * h; T = [v + h * e for v, e in zip(V, eps)]; N = counts_exact(T, n, j)
    return [N[c] - N[c + h] for c in range(h)]
def val(D, h):
    best = 10 ** 6
    for i in range(h):
        r = sum(D[c] * comb(c, i) for c in range(h))
        if r: best = min(best, i + h * v2(r))
    return best
def val_component(D, h, q): hq = h // q; return q * val([D[q * c] for c in range(hq)], hq)
def zmul(a, b, h):
    c = [0] * h
    for i, x in enumerate(a):
        if x == 0: continue
        for k, y in enumerate(b):
            if y == 0: continue
            s = i + k
            if s >= h: c[s - h] -= x * y
            else: c[s] += x * y
    return c
def zpow(e, h):
    e %= 2 * h; v = [0] * h
    if e < h: v[e] = 1
    else: v[e - h] = -1
    return v
def zadd(a, b): return [x + y for x, y in zip(a, b)]
def zsub(a, b): return [x - y for x, y in zip(a, b)]
def hs_zeta(ws, s, h):
    P = [[0] * h for _ in range(s + 1)]; P[0][0] = 1
    for w in ws:
        Q = [[0] * h for _ in range(s + 1)]
        for a in range(s + 1):
            if not any(P[a]): continue
            for i in range(s + 1 - a): Q[a + i] = zadd(Q[a + i], zmul(P[a], zpow(w * i, h), h))
        P = Q
    return P[s]
# ---- group ring 𝔽_2[ℤ/hp]
def hs_grp(ws, s, hp):
    P = [[0] * hp for _ in range(s + 1)]; P[0][0] = 1
    for w in ws:
        Q = [[0] * hp for _ in range(s + 1)]
        for a in range(s + 1):
            if not any(P[a]): continue
            for i in range(s + 1 - a):
                sh = (w * i) % hp; row = Q[a + i]; src = P[a]
                for c in range(hp):
                    if src[c]: row[(c + sh) % hp] ^= 1
        P = Q
    return P[s]
def shift(vec, s, hp): s %= hp; return vec[-s:] + vec[:-s] if s else vec[:]
def ypow_z(a, m, hp):   # y^a z^m as a coefficient vector in 𝔽_2[ℤ/hp], y = 1+z
    vec = [0] * hp
    for c in range(hp):
        if comb(m, c) % 2: vec[(c + a) % hp] ^= 1
    return vec
def pairs_form(v, vp, hp):
    r, rp = v % 4, vp % 4
    if r == rp or (r % 2 == 0 and rp % 2 == 0): return [0] * hp
    if r % 2 == 1 and rp % 2 == 1: return ypow_z(1, hp - 2, hp)
    return ypow_z(1, hp - 3, hp) if {r, rp} in ({1, 0}, {3, 2}) else ypow_z(2, hp - 3, hp)
if __name__ == "__main__":
    # ================= (1) the mod-2 lemmas, exactly, in 𝔽_2[ℤ/h']
    for hp, dlist, pcap in ((16, (16, 8, 0), 10 ** 6), (32, (16, 48, 8, 32), 10 ** 6), (64, (16, 48, 80, 24), 150)):
        ns = npairs = 0
        for d in dlist:
            pts = [v for v in range(1, hp) if v != d % hp] if d % hp else list(range(1, hp))
            for v in pts:
                g = shift(hs_grp([0, d, v], hp - 2, hp), v, hp)
                assert g == (ypow_z(1, hp - 2, hp) if v % 2 else [0] * hp), ("singles", hp, d, v); ns += 1
            allp = list(itertools.combinations(pts, 2)); sel = allp if len(allp) <= pcap else rng.sample(allp, pcap)
            for v, vp in sel:
                g = shift(hs_grp([0, d, v, vp], hp - 3, hp), v + vp, hp)
                assert g == pairs_form(v, vp, hp), ("pairs", hp, d, v, vp); npairs += 1
                assert not any(g[c] for c in range(0, hp, 4))
        print(f"h'={hp}: the mod-2 lemmas hold exactly — {ns} singles ([v odd]·y z^(h'-2)) and {npairs} pairs (the four-line table; never supported on 4ℤ) over d ∈ {dlist}  [{time.time()-t0:.0f}s]", flush=True)
    # ================= (2) the divided-difference identities in ℤ[ζ_{2h}]
    for h in (16, 32, 64):
        hp = h // 2; ok = 0
        for d in range(4, h, 4):
            for v in rng.sample([x for x in range(1, h) if x != d], 3):
                A = hs_zeta([0, d, v], hp - 2, h)
                lhs = zmul(zmul(A, zsub(zpow(v, h), zpow(0, h)), h), zsub(zpow(v, h), zpow(d, h)), h)
                assert lhs == zsub(zpow(v * hp, h), zpow(0, h)); ok += 1
                vp = rng.choice([x for x in range(1, h) if x not in (d, v)]); Ap = hs_zeta([0, d, vp], hp - 2, h)
                P = zmul(zpow(v + vp, h), hs_zeta([0, d, v, vp], hp - 3, h), h)
                assert zmul(P, zsub(zpow(v, h), zpow(vp, h)), h) == zmul(zpow(v + vp, h), zsub(A, Ap), h)
        print(f"h={h}: A_v(ζ^v−1)(ζ^v−ζ^d) = i^v − 1 and P_vv'(ζ^v−ζ^v') = ζ^(v+v')(A_v − A_v') exactly, {ok} (d, v, v') triples  [{time.time()-t0:.0f}s]", flush=True)
    # ================= (3) the component certificate, and (5) the trace positions
    def certificate(h, d, qs, pair_cap):
        j = h // 2 - 1; V = [v for v in range(h) if v not in (0, d)]; m = len(V); D0 = delta_exact(V, [0] * m, h, j)
        G = {q: val_component(D0, h, q) for q in qs}; mins = {q: 10 ** 6 for q in qs}; viol = set(); Dv = {}
        for idx in range(m):
            e = [0] * m; e[idx] = 1; Dv[idx] = delta_exact(V, e, h, j); D1 = [(a - b) // 2 for a, b in zip(D0, Dv[idx])]
            for q in qs: mins[q] = min(mins[q], val_component(D1, h, q))
            F1 = [D1[c] + D1[c + h // 2] for c in range(h // 2)]; viol |= {c for c in range(0, h // 2, 8) if F1[c] % 4}
        minp = {q: 10 ** 6 for q in qs}; allp = list(itertools.combinations(range(m), 2)); sel = allp if len(allp) <= pair_cap else rng.sample(allp, pair_cap)
        for a, b in sel:
            e2 = [0] * m; e2[a] = 1; e2[b] = 1; Dvv = delta_exact(V, e2, h, j); D2 = [(x - y - z + w) // 4 for x, y, z, w in zip(Dvv, Dv[a], Dv[b], D0)]
            for q in qs: minp[q] = min(minp[q], val_component(D2, h, q))
        return val(D0, h), G, mins, minp, len(sel), len(allp), sorted(viol)
    vfull, G, mins, minp, ns, na, viol = certificate(32, 16, (8, 16), 10 ** 6)
    assert G[8] == 64 and mins[8] == 48 > G[8] - 32 and minp[8] == 16 > G[8] - 64 and viol == []
    print(f"h=32 d=16: v(e_j(V))={vfull}; q=h/4=8: G={G[8]} < 3h, all 30 singles v(π_8 D_1) ≥ {mins[8]} > G−h, all 435 pairs v(π_8 D_2) ≥ {minp[8]} > G−2h — every one of the 2^30 sections has v(π_8 e_j(T)) = {G[8]}: depth ≤ 2 at conductor 64  [{time.time()-t0:.0f}s]", flush=True)
    vfull, G, mins, minp, ns, na, viol = certificate(64, 16, (8, 16), 300)
    assert vfull == 106 and G[16] == 144 and mins[16] == 112 > G[16] - 64 and minp[16] > G[16] - 128 and G[8] == 144 and mins[8] == 96 > 80 and viol == []
    print(f"h=64 d=16: v(e_j(V))={vfull} = 3h/2+16−6; q=h/4=16: G={G[16]}, all 62 singles v(π_16 D_1) ≥ {mins[16]} > G−h={G[16]-64}, {ns}/{na} pairs v(π_16 D_2) ≥ {minp[16]} (the lemma gives ≥ h/2 = 32 > G−2h={G[16]-128}) — every one of the 2^62 sections has v(π_16 e_j(T)) = 144 = 9h/4: depth ≤ 2 at conductor 128; the ℤ[ζ_16]-component (q=8) certifies too (G=144, singles ≥ 96)  [{time.time()-t0:.0f}s]", flush=True)
    vfull, G, mins, minp, ns, na, viol = certificate(128, 16, (8, 16, 32), 40)
    assert vfull == 202 and G[16] == 304 and mins[16] == 208 > G[16] - 128 and mins[8] == 160 <= G[8] - 128 and viol == [8, 40]
    assert G[32] == 288 and mins[32] == 192 > G[32] - 128
    print(f"h=128 d=16: v(e_j(V))={vfull} = 3h/2+16−6; q=16 (ℤ[ζ_16]): G={G[16]} = 5h/2−16 < 3h, all 126 singles v(π_16 D_1) ≥ {mins[16]} > G−h={G[16]-128}, pairs by the lemma (≥ 64 > {G[16]-256}; {ns} sampled: ≥ {minp[16]}) — every one of the 2^126 sections of ℤ/128∖{{0,16}} (and of ℤ/128∖{{0,d}}, d = 16·odd, by Galois dilation) has v(π_16 e_j(T)) = 304: depth ≤ 2 at conductor 256, the prize conductor; the ℤ[ζ_32]-component (q=8) does NOT certify (singles reach {mins[8]} ≤ {G[8]-128}); q=32 (ℤ[ζ_8]): G={G[32]}, singles ≥ {mins[32]}  [{time.time()-t0:.0f}s]", flush=True)
    print(f"   [X] for §84(b): at h=128 the trace drop-out F_1^v(c) ≡ 0 (mod 4) fails at c ∈ {viol} (and holds at c = 0, so §84(c)'s c = 0 certificate stands)", flush=True)
    # ================= (3') the elementary certificate r_1 = Δ(h/4) + 2Δ(h/2) + 3Δ(3h/4) ≡ 4 (mod 8) on random sections
    def r1(D, h): return D[h // 4] + 2 * D[h // 2] + 3 * D[3 * h // 4]
    for h, nsec in ((64, 20), (128, 6)):
        j = h // 2 - 1; V = [v for v in range(h) if v not in (0, 16)]; m = len(V); seen = set()
        for _ in range(nsec):
            eps = [rng.randint(0, 1) for _ in range(m)]; D = delta_exact(V, eps, h, j); seen.add(r1(D, h) % 8)
            assert r1(D, h) % 8 == 4 and val_component(D, h, h // 4) == 9 * h // 4
        print(f"h={h}: r_1(Δ_T) = Δ(h/4)+2Δ(h/2)+3Δ(3h/4) ≡ 4 (mod 8) and v(π_(h/4) e_j(T)) = 9h/4 on {nsec} random sections (values mod 8 seen: {sorted(seen)})  [{time.time()-t0:.0f}s]", flush=True)
    # ================= (4) the ground-state law
    for h in (64, 128):
        j = h // 2 - 1; law = {}
        for d in range(8, h // 2, 8):
            V = [v for v in range(h) if v not in (0, d)]; vv = val(delta_exact(V, [0] * len(V), h, j), h)
            assert vv == 3 * h // 2 + 2 ** v2(d) - 6, (h, d, vv); law[d] = vv
        print(f"h={h}: v(e_j(ℤ/h∖{{0,d}})) = 3h/2 + 2^v2(d) − 6 for every non-antipodal d ∈ 8ℤ: {law}  [{time.time()-t0:.0f}s]", flush=True)
    print(f"PASS ns1003az_component  [{time.time()-t0:.0f}s]")
