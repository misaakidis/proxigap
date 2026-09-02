"""O026s -- ESCAPE-DEPTH TRANSFER LAWS along the recursive habitat (measured), and the proof architecture they imply.

O026 §20 classifies phase members with even halves into lifts, paddings (Z/n ⊔ (2B+1), B phase at n), cross-pair paddings
(C_r u C_{r+1} ⊔ (2B+1), B phase to n-6+beta digits) and case (i) (a pair-host ⊔ an odd pair).  This harness measures how
the escape depth d* (O026 §0-§3) moves along each edge of the recursion:
   lift        d*(2B), d*(2B+1) = 2 d*(B)                         [P, §2]
   padding     d*(Z/n ⊔ (2B+1)) = d*(B)      for phase B, |B| >= 6  [M: h = 16, 32 census -- and FALSE at h = 64:
               the families contain paddings with (d*(S), d*(B)) = (3, 1); the padding is NOT depth-preserving in general,
               only bounded (d* <= 5 on all of them)]
               B a pair (class ⊔ pair, S151): d* in {0, 4, 5}         [M]
   cross pair  d*(S) <= 1                                           [M: 128 at h=32; 1024 + the phase-B ones at h=64]
   case (i)    d*(S) = 0                                            [M: 256 at h=32]
   spine       (B̄ doubled, v(e1) = h/2): mixed ones have d* <= 5; the mono-parity ones are lifts with d* up to 20 = 4*5   [M]
So the born bound d* <= 5 on the measured habitat is: base {0,4,5} on class ⊔ pair, preserved by padding, reset by cross
pairs and case (i), doubled by lifts (which leave the born stratum).  Safety(3) on the recursive habitat therefore needs:
the even-split law (no odd-odd members), the near-phase branch, and PROOFS of the padding and cross-pair laws.
Run: python3 experiments/o026s_transfer_laws.py   (~10 min)"""
import sys, os, pickle, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth
from o026_radial_escape import dstar, phase_shadows, families64
from collections import Counter
T0 = time.time()
def vw(f, n): return depth(f, n) if any(f) else 99
def e3zero(S, n): return not any(ek(S, 3, n))
def shape_of(S, h):
    n = h // 2; A = [s // 2 for s in S if s % 2 == 0]; B = [s // 2 for s in S if s % 2]
    al, be = vw(ek(A, 1, n), n), vw(ek(B, 1, n), n)
    if max(al, be) < n - 3: return 'case(i)', None
    X, Y = (A, B) if al >= be else (B, A)
    shape = {0: 'lift', n: 'padding'}.get(len(X), 'crosspair' if len(X) == n // 2 else '?')
    if shape == 'padding' and len(Y) == 2: shape = 'class+pair'
    return shape, Y
mem = {16: phase_shadows(16), 32: phase_shadows(32)}
tab = Counter()
for h, M in mem.items():
    n = h // 2
    for S in M:
        if len(S) < 6: continue
        shape, Y = shape_of(S, h); dS = dstar(list(S), h)[0]
        dY = dstar(list(Y), n)[0] if Y is not None and len(Y) >= 3 and e3zero(Y, n) else None
        tab[(h, shape, dS, dY)] += 1
print("census (h, shape, d*(S), d*(B)):"); [print("   ", k, c) for k, c in sorted(tab.items(), key=str)]
for (h, shape, dS, dY), c in tab.items():
    if shape == 'padding': assert dS == dY
    if shape == 'crosspair': assert dS <= 1
    if shape == 'case(i)': assert dS == 0
    if shape == 'class+pair': assert dS in (0, 4, 5)
    if shape == 'lift': assert dS == 2 * dY
print(f"  laws hold on the h = 16, 32 census  [{time.time()-T0:.0f}s]")
# h = 64: the families (paddings of the h=32 census; class ⊔ pair; spine) and the fifth family
fam = families64(mem[32]); tab64 = Counter()
d32 = {tuple(S): dstar(list(S), 32)[0] for S in mem[32]}
for name in ('padding 2S u odd', 'padding 2S+1 u even', 'class u pair'):
    for S in fam[name]:
        shape, Y = shape_of(S, 64); dS = dstar(list(S), 64)[0]
        dY = d32.get(tuple(Y)) if Y is not None else None
        tab64[(name, shape, dS, dY)] += 1
        if shape == 'class+pair': assert dS in (0, 4, 5)
        assert dS <= 5
print("h = 64 families (family, shape, d*(S), d*(B)):"); [print("   ", k, c) for k, c in sorted(tab64.items(), key=str)]
from o026_radial_escape import mixed
sp = Counter(('mixed' if mixed(S) else 'mono', dstar(list(S), 64)[0]) for S in fam['spine B u (B+32)'])
print("h = 64 spine family (parity, d*):", dict(sorted(sp.items())), f"[{time.time()-T0:.0f}s]")
assert max(d for (par, d) in sp if par == 'mixed') <= 5          # the born bound; mono-parity spine members are lifts (d* doubles)
print("all assertions passed")
