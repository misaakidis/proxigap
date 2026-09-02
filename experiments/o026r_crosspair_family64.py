"""O026r -- A FIFTH FAMILY AT h = 64, predicted by the classification and found: cross pair of classes ⊔ NEAR-PHASE half.

O026 §20's classification (Lemma B read structurally): a phase member S = 2A u (2B+1) with even halves has either a half with
an odd number of odd elements, or a half that is a union of an even number of residue classes mod 4 of Z/n (n = h/2):
empty, a class mod 2, a CROSS PAIR C_r u C_{r+1}, or all of Z/n.  In the cross-pair case (O) reads  e3(B) = y^{-1} b e2(A)
with e2(A) = y^{2r} w^{n-6} (unit), so B need not be phase: it is phase to n-6+beta digits ("near-phase").  At h = 32 every
such B is phase (beta = 8 >= 6).  At h = 64 we look for B in Z/32 with beta < 6:  B = 2B' u (2B''+1) with (B',B'') in Z/16
even-even and pincer depth >= 13 (13,233 such pairs, exhaustive), then S = 2A u (2B+1) and its mirror for the 4 cross pairs A.

FOUND: 1024 phase members of Z/64, mass 30, NONE in the corpus's four constructible families (lifts, class ⊔ pair, spine, padding).
  B: |B| = 14, beta = 4, v(e3(B)) = 30 (not phase), halves (6, 8): the 8-half is itself a cross pair of classes mod 4 of Z/16
  (depth 13) and the 6-half has depth 2 -- the shape recurses one octave down.
  Escape depth d* in {0, 1} on all 1024: the born bound holds; nothing dark.
Run: python3 experiments/o026r_crosspair_family64.py   (~6 min)"""
import sys, os, itertools, time, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, superset_zeta, depth
from o026_radial_escape import dstar, families64, phase_shadows
from collections import Counter
T0 = time.time()
def b2i(v): return sum(b << i for i, b in enumerate(v))
def vw(f, n): return depth(f, n) if any(f) else 99
N = 16; mask = (1 << N) - 1
ctz = np.full(1 << N, N, dtype=np.int8)
for x in range(1, 1 << N): ctz[x] = (x & -x).bit_length() - 1
sets = [m for m in range(1 << N) if bin(m).count('1') % 2 == 0 and m]
E1 = np.zeros(len(sets), dtype=np.int64); E2 = np.zeros(len(sets), dtype=np.int64); E3 = np.zeros(len(sets), dtype=np.int64)
for i, m in enumerate(sets):
    A = [j for j in range(N) if m >> j & 1]
    E1[i] = b2i(superset_zeta(ek(A, 1, N), N)); E2[i] = b2i(superset_zeta(ek(A, 2, N), N)); E3[i] = b2i(superset_zeta(ek(A, 3, N), N))
ymul = lambda f: (f ^ (f << 1)) & mask
def mulc(c, V):
    r = np.zeros_like(V)
    for k in range(N):
        if c >> k & 1: r ^= (V << k) & mask
    return r
YE3 = ymul(E3); pairs = []
for i in range(len(sets)):
    b1, e21, e31 = int(E1[i]), int(E2[i]), int(E3[i])
    Ep = e31 ^ ymul(mulc(b1, E2)); Op = mulc(e21, E1) ^ YE3
    ok = (ctz[Ep ^ Op] >= 13) & (ctz[Op] >= 13)
    for j in np.nonzero(ok)[0]: pairs.append((sets[i], sets[int(j)]))
assert len(pairs) == 13233
print(f"even-even pairs in Z/16 with pincer depth >= 13: {len(pairs)}  [{time.time()-T0:.0f}s]")
def e3zero(S, h):
    v = [0] * h
    for a, b, c in itertools.combinations(S, 3): v[(a + b + c) % h] ^= 1
    return not any(v)
new = set(); Bs = set()
for (m1, m2) in pairs:
    B1 = [j for j in range(16) if m1 >> j & 1]; B2 = [j for j in range(16) if m2 >> j & 1]
    B = sorted([2 * x for x in B1] + [2 * x + 1 for x in B2])
    if len(B) % 4 != 2 or e3zero(B, 32): continue
    for r in range(4):
        A = [i for i in range(32) if i % 4 in (r, (r + 1) % 4)]
        for S in (sorted([2 * a for a in A] + [2 * b + 1 for b in B]), sorted([2 * b for b in B] + [2 * a + 1 for a in A])):
            if e3zero(S, 64): new.add(tuple(S)); Bs.add(tuple(B))
new = sorted(new); assert len(new) == 1024 and len(Bs) == 256
fam = families64(phase_shadows(32)); known = set(S for F in fam.values() for S in F)
assert not any(S in known for S in new)
print(f"new members at h=64: {len(new)} (256 distinct near-phase B), none in the four families  [{time.time()-T0:.0f}s]")
st = Counter()
for B in Bs:
    B1 = [b // 2 for b in B if b % 2 == 0]; B2 = [b // 2 for b in B if b % 2]
    st[(len(B), tuple(sorted((len(B1), len(B2)))), vw(ek(B, 1, 32), 32), tuple(sorted((vw(ek(B1, 1, 16), 16), vw(ek(B2, 1, 16), 16)))), vw(ek(B, 3, 32), 32))] += 1
assert st == Counter({(14, (6, 8), 4, (2, 13), 30): 256}), st
print("B: (|B|, half sizes, beta, half depths, v(e3(B))) ->", dict(st))
ds = Counter()
for S in new:
    d, t, basis = dstar(list(S), 64); ds[d] += 1
assert max(ds) <= 5 and sum(ds.values()) == 1024
print(f"escape depth d* on all 1024: {dict(sorted(ds.items()))}  [{time.time()-T0:.0f}s]")
print("all assertions passed")
