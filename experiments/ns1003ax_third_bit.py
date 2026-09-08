"""NS1003 §83 — THE THIRD BIT ON THE DEPTH-2 LOCUS IS A QUADRATIC MAP OVER 𝔽_2, AND NULLSTELLENSATZ CERTIFICATES
PROVE (K1⁺⁺) ON WHOLE FAMILIES AT CONDUCTORS 64 AND 128.

With §82's Δ_j(c) = N_j(c) − N_j(c+h) (counts mod 8 by DP): depth ≥ 2 ⟺ Δ_j ≡ 0 (mod 4), an affine condition on the
section ε ∈ 𝔽_2^m (§69, §77(d)); on that locus the third bit b_2 = (Δ_j/4) mod 2 is an exact quadratic map of the locus
coordinates; depth 3 ⟺ b_2 = 0, a system of h quadratic equations over 𝔽_2.  A degree-0 Nullstellensatz certificate
— λ ∈ 𝔽_2^h with Σ_c λ_c b_2(c) ≡ 1 identically — proves (K1⁺⁺) on the family for EVERY section.
  h = 32 (conductor 64): rigid fold ℤ/h∖{0,h/2}, middle layer: locus dim 24, certificate λ = 1_{0,h/2};
                          four-point fold ℤ/h∖{0,2,4,18}, layer h/2−2: locus dim 21, no degree-0 but a degree-1 certificate;
  h = 64 (conductor 128): two-point fold ℤ/h∖{0,16}, middle layer: locus dim 52, certificates 1_{c, c+h/2} for c ∈ ⟨16⟩.
Also: no depth 3 on sampled points of the two-point locus at h = 128 (conductor 256).  Runs in ≈ 3 minutes."""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003ax_qlib import *
rng = random.Random(23); t0 = time.time()
def check_quadratic(V, h, j, red, trials=8):
    free, point, b2, q0, qi, qik = interpolate(V, h, j, red); d = len(free)
    def Q(y):
        out = list(q0)
        for a in range(d):
            if y[a]:
                for c in range(h): out[c] ^= qi[a][c]
                for b_ in range(a + 1, d):
                    if y[b_]:
                        for c in range(h): out[c] ^= qik[(a, b_)][c]
        return out
    for _ in range(trials):
        y = [rng.randint(0, 1) for _ in range(d)]; assert Q(y) == b2({free[a]: y[a] for a in range(d)})
    return free, b2, q0, qi, qik, d
# (a) h = 32, rigid family
h = 32; V, j = family(h, "rigid"); red = locus(V, h, j); free, b2, q0, qi, qik, d = check_quadratic(V, h, j, red)
assert d == 24; vecs = form_vectors(h, d, q0, qi, qik); combo, kern = certificate(vecs); assert combo is not None
assert vecs[0] ^ vecs[16] == 1, "λ = 1_{0,h/2} is a certificate"
print(f"h=32 rigid (m=30, j=15): depth-2 locus dim {d}; third bit exactly quadratic; degree-0 certificate λ = 1_{{0,16}}: Δ(0)+Δ(16) ≡ 4 mod 8 on the whole locus — no depth 3 for any of the 2^{d} sections  [{time.time()-t0:.0f}s]", flush=True)
# (b) h = 32, four-point family: no degree-0, but degree-1
V, j = family(h, "four2"); red = locus(V, h, j); free, b2, q0, qi, qik, d = check_quadratic(V, h, j, red)
assert d == 21; vecs = form_vectors(h, d, q0, qi, qik); combo, kern = certificate(vecs); assert combo is None
ix = {(): 0}; k = 1
for a in range(d): ix[(a,)] = k; k += 1
for a in range(d):
    for b_ in range(a + 1, d): ix[(a, b_)] = k; k += 1
for a in range(d):
    for b_ in range(a + 1, d):
        for c_ in range(b_ + 1, d): ix[(a, b_, c_)] = k; k += 1
Qm = []
for c in range(h):
    s = set()
    if q0[c]: s ^= {()}
    for a in range(d):
        if qi[a][c]: s ^= {(a,)}
    for (a, b_), val in qik.items():
        if val[c]: s ^= {(a, b_)}
    Qm.append(s)
vecs1 = []
for c in range(h):
    for mult in [()] + [(a,) for a in range(d)]:
        v = 0
        for mono in Qm[c]: v ^= 1 << ix[tuple(sorted(set(mono) | set(mult)))]
        vecs1.append(v)
combo1, _ = certificate(vecs1); assert combo1 is not None
print(f"h=32 four-point ℤ/h∖{{0,2,4,18}} (m=28, j=14): locus dim {d}; no degree-0 certificate; degree-1 certificate exists — no depth 3 for any of the 2^{d} sections  [{time.time()-t0:.0f}s]", flush=True)
# (c) h = 64, two-point family W = {0,16}
h = 64; V, j = family(h, "two16"); red = locus(V, h, j); free, b2, q0, qi, qik, d = check_quadratic(V, h, j, red, trials=4)
assert d == 52; vecs = form_vectors(h, d, q0, qi, qik)
certs = [(c, c + 32) for c in (0, 16) if vecs[c] ^ vecs[c + 32] == 1]; assert certs == [(0, 32), (16, 48)]
print(f"h=64 two-point ℤ/h∖{{0,16}} (m=62, j=31): locus dim {d}; certificates 1_{{c,c+h/2}} for c ∈ {{0,16}} — no depth 3 for any of the 2^{d} sections at conductor 128  [{time.time()-t0:.0f}s]", flush=True)
# (d) conductor 256: sampled locus points of the two-point family, no depth 3
h = 128; V, j = family(h, "two16"); red = locus(V, h, j); m = len(V); piv = {pc for _, _, pc in red}
zero3 = 0; anti = 0; tot = 0
for _ in range(12):
    x = 0
    for c in range(m):
        if c not in piv and rng.randint(0, 1): x |= 1 << c
    for r, bb, pc in red:
        val = bb
        for c in range(m):
            if c != pc and r >> c & 1 and x >> c & 1: val ^= 1
        if val: x |= 1 << pc
        else: x &= ~(1 << pc)
    D = delta(V, [x >> c & 1 for c in range(m)], h, j, 8); assert all(t % 4 == 0 for t in D)
    b = [(t // 4) % 2 for t in D]; tot += 1; zero3 += (not any(b)); anti += (b[0] ^ b[64] == 1 and b[16] ^ b[80] == 1)
assert zero3 == 0
print(f"h=128 two-point ℤ/h∖{{0,16}} (m=126, j=63, conductor 256): locus dim {m - len(red)}; {tot} sampled sections, depth 3 in {zero3}, antisymmetry b_2(c) ≠ b_2(c+h/2) on ⟨16⟩ in {anti}  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003ax_third_bit  [{time.time()-t0:.0f}s]")
