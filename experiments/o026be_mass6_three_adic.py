"""O026 §67 -- THE 3-ADIC LAW PROVED ON THE MASS-6 MEMBERS: the pair's leaf coordinate is a product
of norm-2 cyclotomic factors, hence a unit at 3.

Objects.  q = h/4, iota = zeta^q (order 8), i = iota^2.  The mass-6 phase shadows are exactly
      S = Q_j u {r, r + h/2},   Q_j = {j, j+q, j+2q, j+3q},   r = j + q/2 (mod q),
(e3(S) = (1+x^{2q})(1+x^q) x^{3j} (1 + x^{2(r+q-j)}) in R_h, zero iff v2(r+q-j) >= log2(q) - 1).
Rotating j to 0 and writing theta = zeta^{q/2} (order 16), a sign word is U = Lambda_0 u theta Lambda_1
with Lambda_0 = {eps_a iota^a : a < 4} (a full leaf) and Lambda_1 = {eps_4 iota^k, eps_5 iota^{k+2}} (the pair),
and the two leaf coordinates of e3(U) over Z[zeta_8] are
      C_0 = e3(Lambda_0) + iota e1(Lambda_0) e2(Lambda_1),      C_{q/2} = e2(Lambda_0) e1(Lambda_1).
THEOREM [P].  e1(Lambda_1) = iota^k (eps_4 + eps_5 i) has norm 2 in Z[i]; e2(Lambda_0) reduced mod
(3, iota^2 + iota - 1) has constant coordinate eps_0(eps_2 - eps_3) - eps_1(eps_2 + eps_3) = +-2 != 0.
Hence C_{q/2}/2 is a unit at the prime of Z[zeta_8] above 3 for EVERY sign word, so e3(U) is not in
P3: the 3-adic unit law (§61) holds on every mass-6 member at every conductor h >= 16.

WHAT THIS HARNESS ASSERTS
 (1) the mass-6 phase shadows at h = 16, 32 are exactly the sets Q_j u {r, r+h/2} above [M, census]; at
     h = 64 the phase members of the shape Q_j u antipodal pair are exactly these [P];
 (2) the two leaf coordinates, for all 4 rotations k and 64 sign words: phase (both even), C_{q/2}/2
     a 3-unit always, C_0/2 a 3-unit for 48 of 64 words [P];
 (3) cross-check with the full e3 over Z[zeta_{2h}] and the quarter-fold criterion of §65 at h = 16, 32.
Run: python3 experiments/o026be_mass6_three_adic.py     (~20 s)
"""
import os, sys, itertools
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, e3_words

def ek_mod2(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
def mass6_shadows(h):
    q = h // 4; out = set()
    for j in range(q):
        Q = [j, j + q, j + 2 * q, j + 3 * q]
        for r in range(h):
            if r % q == (j + q // 2) % q: out.add(tuple(sorted(Q + [r, (r + h // 2) % h])))
    return out
for h in (16, 32, 64):
    pred = mass6_shadows(h)
    assert all(ek_mod2(S, 3, h) == 0 for S in pred)
    if h <= 32:
        cen = {S for S in phase_shadows(h) if len(S) == 6}
        assert cen == pred, (h, len(cen), len(pred))
    # and no other 6-set of the shape Q_j u antipodal pair is phase
    q = h // 4; others = 0
    for j in range(q):
        Q = [j, j + q, j + 2 * q, j + 3 * q]
        for r in range(h):
            if r % q != (j + q // 2) % q and r % q != j % q:
                if ek_mod2(sorted(Q + [r, (r + h // 2) % h]), 3, h) == 0: others += 1
    assert others == 0
    print(f"(1) h = {h}: phase members of the shape Q_j u antipodal pair are exactly r = j + h/8 (mod h/4): {len(pred)} of them" + (" (= all mass-6 census members)" if h <= 32 else ""))

# Z[zeta_8] arithmetic
def mul(x, y):
    r = [0] * 8
    for a, xa in enumerate(x):
        for b, yb in enumerate(y): r[a + b] += xa * yb
    return [r[a] - r[a + 4] for a in range(4)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def sc(c, x): return [c * a for a in x]
def ipow(k):
    v = [0, 0, 0, 0]; k %= 8
    if k < 4: v[k] = 1
    else: v[k - 4] = -1
    return v
def modP(x): return ((x[0] + x[2] - x[3]) % 3, (x[1] - x[2] - x[3]) % 3)     # F_9 = F_3[iota]/(iota^2+iota-1)
def esym(pts, k):
    out = [0, 0, 0, 0]
    for cc in itertools.combinations(pts, k):
        p = [1, 0, 0, 0]
        for v in cc: p = mul(p, v)
        out = add(out, p)
    return out
st = Counter()
for k in range(4):
    for eps in itertools.product((1, -1), repeat=6):
        L0 = [sc(eps[a], ipow(a)) for a in range(4)]; L1 = [sc(eps[4], ipow(k)), sc(eps[5], ipow(k + 2))]
        C0 = add(esym(L0, 3), mul(ipow(1), mul(esym(L0, 1), esym(L1, 2)))); Cq = mul(esym(L0, 2), esym(L1, 1))
        assert all(c % 2 == 0 for c in C0 + Cq)
        assert modP([c // 2 for c in Cq]) != (0, 0)
        e2L0 = esym(L0, 2); assert modP(e2L0)[0] == (eps[0] * (eps[2] - eps[3]) - eps[1] * (eps[2] + eps[3])) % 3 != 0
        st[modP([c // 2 for c in C0]) != (0, 0)] += 1
assert st[True] == 4 * 48 and st[False] == 4 * 16
print(f"(2) all 4 rotations x 64 sign words: phase holds, C_(q/2)/2 is a 3-unit always (e2(full leaf) has constant coordinate +-2, e1(pair) has norm 2), C_0/2 a 3-unit for 48/64 words")

def quarter_fold_zero(row, h):
    q = h // 4; Q = [np.array(row[a * q:(a + 1) * q]) for a in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
for h in (16, 32):
    zeros = 0; tot = 0
    for S in mass6_shadows(h):
        words = np.array(list(itertools.product((0, 1), repeat=6)), dtype=np.int64)
        E3 = e3_words(list(S), h, words); tot += 64
        zeros += sum(quarter_fold_zero(row, h) for row in E3)
    assert zeros == 0
    print(f"(3) h = {h}: e3 of every mass-6 word ({tot}) is a unit at the ideal above 3 (quarter-fold criterion)")
print("Safety(3) is not proved; the prize is not proved.")
