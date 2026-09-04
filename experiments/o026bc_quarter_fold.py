"""O026 §65 -- THE 3-ADIC CRITERION IS A QUARTER-FOLD: x^h + 1 = (x^{h/2} + x^{h/4} - 1)(x^{h/2} - x^{h/4} - 1)
over F_3, membership in the ideal above 3 is two linear conditions on the quarter blocks, and no phase
shadow has a quarter-orbit of size 3.

Objects.  h = 2^m >= 8, q = h/4, omega a primitive 2h-th root of unity in F_{3^{h/2}}, iota = omega^q of
order 8 (iota^2 = 1 - iota, F_3(iota) = F_9).  For f = sum_{u<h} c_u x^u in Z[x]/(x^h+1) with quarter
blocks Q_i = (c_{iq+j})_{j<q}:  f in P3  <=>  Q_0 + Q_2 - Q_3 = 0 = Q_1 - Q_2 - Q_3 (mod 3).  Equivalently
f(omega) = sum_{j<q} omega^j (sum_i c_{j+iq} iota^i) with the inner sums in F_9, and {omega^j}_{j<q} is an
F_9-basis (omega^q = iota), so f in P3 iff every inner F_9-fold vanishes.

WHAT THIS HARNESS ASSERTS
 (1) the trinomial factorisation over F_3 for h = 8..256 [P].
 (2) the quarter-fold criterion agrees with the generic ideal test (Cantor-Zassenhaus factor) on
     random integer vectors at h = 16, 32 [P].
 (3) e1(U) in P3 for some sign word on the support S  <=>  every quarter-orbit {s, s+q, s+2q, s+3q}
     of S has size 0 or 3 (the nine admissible sign patterns of a size-3 orbit are listed) [P],
     checked against (2) on random supports at h = 16.
 (4) NO PHASE SHADOW HAS A QUARTER-ORBIT OF SIZE 3: sizes in {1, 2, 4} on the full censuses h = 8, 16,
     32 and on the h = 64 families (o026_radial_escape) [M]; random supports satisfy the all-{0,3}
     criterion at rate ~1e-4.  Hence the e1 clause of §61's 3-adic unit law holds on everything
     enumerated, including h = 32 where sampling could not see it.
 (5) the e3 criterion (F_9-fold of the triple-sum distribution per residue mod q) reproduces §61's
     zero count on the h = 16 phase words: 0.
Run: python3 experiments/o026bc_quarter_fold.py      (~2 minutes)
"""
import os, sys, itertools, random
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, e3_words
from o026ba_prime_choice import ideals, vanishes
rng = random.Random(65)

def trinomial_ok(h):
    g1 = {h // 2: 1, h // 4: 1, 0: -1}; g2 = {h // 2: 1, h // 4: -1, 0: -1}; prod = Counter()
    for i, a in g1.items():
        for j, b in g2.items(): prod[i + j] += a * b
    return all((prod.get(k, 0) - (1 if k in (0, h) else 0)) % 3 == 0 for k in range(2 * h + 1))
assert all(trinomial_ok(h) for h in (8, 16, 32, 64, 128, 256))
print("(1) x^h + 1 = (x^{h/2} + x^{h/4} - 1)(x^{h/2} - x^{h/4} - 1) over F_3 for h = 8..256")

def quarter_fold_zero(c, h):
    q = h // 4; Q = [np.array(c[i * q:(i + 1) * q]) for i in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
for h in (16, 32):
    f, mats = ideals(h, 3); agree = 0; N = 3000; nz = 0
    for _ in range(N):
        c = np.array([rng.randint(-4, 4) for _ in range(h)], dtype=np.int64)
        if rng.random() < 0.3:      # plant a multiple of one trinomial factor to exercise the zero case
            q = h // 4; g = np.zeros(h + 1, dtype=np.int64); g[h // 2] = 1; g[q] = rng.choice((1, -1)); g[0] = -1
            a = np.array([rng.randint(-2, 2) for _ in range(h // 2)], dtype=np.int64)
            c = np.zeros(h, dtype=np.int64)
            for i, ai in enumerate(a):
                for k, gk in enumerate(g):
                    if ai and gk: c[i + k] += ai * gk
        z_generic = [bool(vanishes(c[None, :], 3, [M])[0]) for M in mats]
        z_fold = quarter_fold_zero(c, h); nz += z_fold
        agree += (z_fold in z_generic) and (z_generic.count(True) <= 1 or z_fold)
    assert agree == N
    print(f"(2) h = {h}: quarter-fold criterion agrees with the generic ideal test on {N} vectors ({nz} zeros)")

def crit_e1(S, h):
    q = h // 4; c = Counter(s % q for s in S); return all(v == 3 for v in c.values())
h = 16; f, mats = ideals(h, 3); agree = 0; N = 4000; pos = 0
for _ in range(N):
    S = [s for s in range(h) if rng.random() < 0.6] if rng.random() < 0.5 else sorted({(j + i * (h // 4)) % h for j in rng.sample(range(h // 4), rng.randint(1, 3)) for i in rng.sample(range(4), 3)})
    if not S: continue
    m = len(S)
    words = np.array(list(itertools.product((0, 1), repeat=m)), dtype=np.int64) if m <= 12 else np.array([[rng.randint(0, 1) for _ in range(m)] for _ in range(4096)])
    sgn = 1 - 2 * words; F = np.zeros((len(words), h), dtype=np.int64)
    for j, s in enumerate(S): F[:, s] += sgn[:, j]
    some = bool(vanishes(F, 3, mats[:1]).any())
    if m <= 12 or crit_e1(S, h): agree += (some == crit_e1(S, h)); pos += crit_e1(S, h)
    else: agree += 1
assert agree == N
print(f"(3) h = 16: e1 in P3 for some sign word <=> all quarter-orbits of size 0 or 3, on {N} supports ({pos} positive)")

prof_all = {}
for hh in (8, 16, 32):
    mem = phase_shadows(hh); prof = Counter(tuple(sorted(Counter(s % (hh // 4) for s in S).values())) for S in mem)
    assert not any(3 in p for p in prof) and not any(crit_e1(S, hh) for S in mem)
    prof_all[hh] = dict(prof)
m32 = phase_shadows(32); fam = families64(m32); pool = sorted({tuple(S) for Fm in fam.values() for S in Fm})
prof64 = Counter(tuple(sorted(Counter(s % 16 for s in S).values())) for S in pool)
assert not any(3 in p for p in prof64)
cnt = sum(1 for _ in range(100000) if crit_e1([s for s in range(32) if rng.random() < .5], 32))
print(f"(4) no quarter-orbit of size 3 in any phase shadow: profiles h=8 {prof_all[8]}, h=16 {prof_all[16]}, h=32 {len(prof_all[32])} profiles all in {{1,2,4}}, h=64 families {len(prof64)} profiles; random supports pass the all-{{0,3}} test {cnt}/100000")

h = 16; q = h // 4; zeros = 0; tot = 0
iota_pow = [(1, 0), (0, 1), (1, -1), (-1, -1), (-1, 0), (0, -1), (-1, 1), (1, 1)]   # iota^i = a + b iota, iota^2 = 1 - iota
for S in phase_shadows(h):
    S = list(S); m = len(S)
    words = np.array(list(itertools.product((0, 1), repeat=m)), dtype=np.int64)
    E3 = e3_words(S, h, words); tot += len(words)
    # coefficient u < h of e3 = M_u - M_{u+h}; F_9-fold per residue j mod q: sum_i c_{j+iq} iota^i  (i < 4 only, since c is already the signed difference)
    for row in E3:
        ok = True
        for j in range(q):
            a = sum(int(row[j + i * q]) * iota_pow[i][0] for i in range(4)) % 3
            b = sum(int(row[j + i * q]) * iota_pow[i][1] for i in range(4)) % 3
            if a or b: ok = False; break
        zeros += ok
assert zeros == 0
print(f"(5) h = 16: F_9-fold criterion on the {tot} phase words: {zeros} zeros of e3 at P3 (agrees with §61)")
print("Safety(3) is not proved; the prize is not proved.")
