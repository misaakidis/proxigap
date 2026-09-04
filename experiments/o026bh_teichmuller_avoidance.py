"""O026 §70 -- THE DEEP-BRANCH 3-ADIC LAW IS TEICHMULLER AVOIDANCE: e1(S) = (1+i) G with G a quarter-lift,
(1+i)^{q-1} = -2 (mod 9), and e3(S) in P3 iff G is a Teichmuller representative mod P3^2.

Objects.  p2(S) = 0  <=>  the support is antipodally symmetric, S = pi^{-1}(S-bar), S-bar subset Z/(h/2).
Then e1(S) = sum_{s in S-bar} zeta^s (eps + eps' i) = (1+i) G, G = sum_{s in S-bar} zeta^{t(s)} a QUARTER-LIFT of S-bar
(one of the four lifts s, s+h/2, s+h, s+3h/2 of each point).  Exact facts:
   w(x) := (x^3 - sigma3(x))/3 = e1 e2 - e3 of the summands (Newton), the Frobenius carry at 3;
   F^{3^k} = sigma3^k(F) + 3 sigma3^{k-1}(w(F)) (mod 9), so F^q = F + 3 sigma3^{-1}(w(F)) (mod 9), q = 3^{h/2};
   (1+i)^{q-1} = 2^{(q-1)/2} i^{(q-1)/2} = -2 (mod 9).
Hence for full-like S:  e3(S) in P3  <=>  w(e1 S) = -e1(S)^3 (mod P3)  <=>  e1(S)^q = -2 e1(S) (mod P3^2)
                        <=>  w(G) in P3  <=>  G^q = G (mod P3^2)  <=>  e3(G) = e1(G) e2(G) (mod P3).
WHAT THIS HARNESS ASSERTS
 (1) w = e1 e2 - e3 exactly; (1+i)^{q-1} = -2 mod 9 at h = 16, 32, 64; the chain of equivalences on random
     full-like S at h = 16, 32 and on all 544 full-like S at h = 8 [P].
 (2) full-like PHASE shadows are exactly pi^{-1}(S-bar) with c(e1(S-bar)) = 0 in R_{h/2} (e3(pi^{-1} S-bar) =
     W x^{h/2} c(e1(S-bar)) in R_h), checked against the census at h = 16, 32 [P].
 (3) n = 2, 3 points: w = x1 x2 (x1 + x2) and w = (x1+x2)(x1+x3)(x2+x3), products of 1 + zeta^c with c != 0
     mod h/2, all 3-units [P].
 (4) TEICHMULLER AVOIDANCE [M]: no quarter-lift G of >= 2 points is Teichmuller mod P3^2 -- exhaustive at
     h = 8 (all) and h = 16 (390,592 lifts; random expectation 59.5 zeros).
Run: python3 experiments/o026bh_teichmuller_avoidance.py     (~4 minutes)
"""
import os, sys, itertools, random
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows
from o026az_reverse_direction import negmul, mono, esym
from o026ai_kernel_census import pmul, sig
rng = random.Random(70)
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def inP3(v, h):
    q = h // 4; Q = [np.array(v[i * q:(i + 1) * q]) for i in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
def inP3sq(v, h):
    gb = np.zeros(h, dtype=np.int64); gb[h // 2] += 1; gb[h // 4] -= 1; gb[0] -= 1      # generator of P3-bar mod 3
    y = negmul(v, gb, h)
    return (not (y % 3).any()) and inP3((y // 3) % 9, h)
def powmod9(F, e, h):
    r = np.zeros(h, dtype=np.int64); r[0] = 1; b = F % 9
    while e:
        if e & 1: r = negmul(r, b, h) % 9
        b = negmul(b, b, h) % 9; e >>= 1
    return r
def wcarry(pts, H):
    G = e1(pts, H); v = negmul(negmul(G, G, H), G, H) - sig3(pts, H); assert not (v % 3).any(); return v // 3
def predicates(pts, h, q):
    F = e1(pts, h); F3 = negmul(negmul(F, F, h), F, h); w = wcarry(pts, h)
    assert np.array_equal(w, negmul(F, esym(pts, 2, h), h) - esym(pts, 3, h))            # w = e1 e2 - e3
    a = inP3(esym(pts, 3, h), h); b = inP3(w + F3, h); c = inP3sq((powmod9(F, q, h) + 2 * F) % 9, h)
    Gp = negmul(F, mono(0, h) - mono(h // 2, h), h); assert not (Gp % 2).any(); Gp //= 2       # G = F/(1+i)
    gpts = [(u if cc > 0 else u + h) for u, cc in enumerate(Gp) if cc]; assert np.array_equal(e1(gpts, h), Gp)
    wG = wcarry(gpts, h); d = inP3(wG, h); e = inP3sq((powmod9(Gp, q, h) - Gp) % 9, h)
    f = inP3(esym(gpts, 3, h) - negmul(Gp, esym(gpts, 2, h), h), h)
    assert a == b == c == d == e == f, (pts, a, b, c, d, e, f)
    return a
for h in (16, 32, 64):
    q = 3 ** (h // 2); onei = mono(0, h) + mono(h // 2, h)
    assert np.array_equal(powmod9(onei, q - 1, h), (-2 * mono(0, h)) % 9)
print("(1) (1+i)^{q-1} = -2 (mod 9) at h = 16, 32, 64")
def full_like_random(h):
    Sbar = [s for s in range(h // 2) if rng.random() < .5]
    if len(Sbar) < 2: return None
    pts = [t for s in Sbar for t in (s + h * rng.randint(0, 1), (s + h // 2) % h + h * rng.randint(0, 1))]
    return sorted(pts)
for h in (16, 32):
    q = 3 ** (h // 2); tot = 0; zeros = 0
    for _ in range(150):
        pts = full_like_random(h)
        if pts is None: continue
        assert not p2(pts, h).any(); zeros += predicates(pts, h, q); tot += 1
    print(f"(1) h = {h}: the six predicates agree on {tot} random full-like S ({zeros} zeros)")
h = 8; q = 81; tot = 0; zeros = 0
for mask in range(1, 16):
    Sbar = [s for s in range(4) if mask >> s & 1]
    if len(Sbar) < 2: continue
    for signs in itertools.product((0, 1), repeat=2 * len(Sbar)):
        pts = sorted(s + 8 * signs[2 * k] if j == 0 else (s + 4) % 8 + 8 * signs[2 * k + 1] for k, s in enumerate(Sbar) for j in (0, 1))
        zeros += predicates(pts, h, q); tot += 1
assert zeros == 0
print(f"(1) h = 8: all {tot} full-like S with |S-bar| >= 2: predicates agree, and none has e3 in P3")
# (2)
def c_map(u, n): return pmul(pmul(u, u, n), u, n) ^ sig(u, 3, n)
def ek2(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
for h in (16, 32):
    n = h // 2; sym = {S for S in phase_shadows(h) if all((s + n) % h in S for s in S)}
    pred = set()
    for mask in range(1, 1 << n):
        Sb = [s for s in range(n) if mask >> s & 1]
        if len(Sb) >= 2 and c_map(ek2(Sb, 1, n), n) == 0: pred.add(tuple(sorted(Sb + [s + n for s in Sb])))
    assert sym == pred, (h, len(sym), len(pred))
    print(f"(2) h = {h}: the {len(sym)} antipodally symmetric phase shadows are exactly pi^-1(S-bar) with c(e1(S-bar)) = 0")
# (3)
for h in (16, 32):
    for _ in range(50):
        pts = rng.sample(range(2 * h), 3)
        while len({t % (h // 2) for t in pts}) < 3: pts = rng.sample(range(2 * h), 3)
        x = [mono(t, h) for t in pts]
        assert np.array_equal(wcarry(pts[:2], h), negmul(negmul(x[0], x[1], h), x[0] + x[1], h))
        assert np.array_equal(wcarry(pts, h), negmul(negmul(x[0] + x[1], x[0] + x[2], h), x[1] + x[2], h))
        for a, b in itertools.combinations(range(3), 2): assert not inP3(x[a] + x[b], h)
print("(3) n = 2, 3: w = x1 x2 (x1+x2), w = (x1+x2)(x1+x3)(x2+x3), factors 1 + zeta^c are 3-units")
# (4)
h = 16; zeros = 0; tot = 0
for mask in range(1, 1 << 8):
    Sbar = [s for s in range(8) if mask >> s & 1]
    if len(Sbar) < 2: continue
    for ks in itertools.product(range(4), repeat=len(Sbar)):
        pts = [s + 8 * k for s, k in zip(Sbar, ks)]
        zeros += inP3(wcarry(pts, h), h); tot += 1
assert zeros == 0 and tot == 390592
print(f"(4) h = 16 exhaustive: {tot} quarter-lifts of >= 2 points, {zeros} Teichmuller mod P3^2 (random expectation {tot / 6561:.1f})")
print("Safety(3) is not proved; the prize is not proved.")
