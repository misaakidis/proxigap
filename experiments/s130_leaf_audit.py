# S130: the leaf audit for the mass-6 lift law (connectivity case 1).
# Split-decoupled exhaustive audits at h=32 (validation vs known truth: zero mixed
# members) and h=64 (new), the parametric solve of the 15 generic-branch matchings,
# and the pair-phase-alone census for 5-sets.

import itertools, time
T0 = time.time()

def rot(m, r, h):
    r %= h
    return ((m << r) | (m >> (h - r))) & ((1 << h) - 1) if r else m

def pair_parity(S, h):
    p = 0
    n = len(S)
    for i in range(n):
        for j in range(i+1, n):
            p ^= 1 << ((S[i] + S[j]) % h)
    return p

def triple_parity(S, h):
    p = 0
    for t in itertools.combinations(S, 3):
        p ^= 1 << (sum(t) % h)
    return p

def phase_direct(S, h):
    return triple_parity(S, h) == 0

# ---------- validation of the decoupled criteria at h=16 (direct brute) ----------
print("== V: criteria validation at h=16 ==")
h = 16
n_direct = 0
for S0 in itertools.combinations(range(0, h, 2), 3):
    for S1 in itertools.combinations(range(1, h, 2), 3):
        S = S0 + S1
        direct = phase_direct(S, h)
        p0, p1 = pair_parity(S0, h), pair_parity(S1, h)
        c1 = 0
        for o in S1: c1 ^= rot(p0, o, h)
        c2 = 0
        for e in S0: c2 ^= rot(p1, e, h)
        crit = (c1 == 1 << (sum(S1) % h)) and (c2 == 1 << (sum(S0) % h))
        assert direct == crit, (S0, S1)
        n_direct += direct
print(f"  (3,3) criteria == direct on all {3136} pairs; mixed (3,3) phase at h=16: {n_direct}")

# ---------- A: (5,1)/(1,5) -- double-rigid 5-sets, gauge x1=0, one parity class ----------
print("== A: (5,1) audit -- 5-sets pair-phase AND triple-phase ==")
for h in (16, 32, 64):
    n_pp = n_both = 0
    pp_examples = []
    for rest in itertools.combinations(range(1, h), 4):
        S = (0,) + rest
        if pair_parity(S, h) == 0:
            n_pp += 1
            if len(pp_examples) < 6: pp_examples.append(S)
            if triple_parity(S, h) == 0:
                n_both += 1
                print(f"  DOUBLE-RIGID 5-SET at h={h}: {S}")
    print(f"  h={h}: pair-phase 5-sets={n_pp}, double-rigid={n_both}; pp examples: {pp_examples[:4]} [{time.time()-T0:.0f}s]")

# ---------- B: (4,2) audit ----------
print("== B: (4,2) audit ==")
for h in (32, 64):
    sols = 0
    evens = list(range(0, h, 2))
    for S0r in itertools.combinations([e for e in evens if e > 0], 3):
        S0 = (0,) + S0r
        q3 = triple_parity(S0, h)
        supp = [a for a in range(h) if (q3 >> a) & 1]
        if len(supp) != 4: continue
        # need supp == S0 + s
        s = (supp[0] - S0[0]) % h
        cands = set()
        for base in supp:
            sc = (base - S0[0]) % h
            if sorted(((x + sc) % h) for x in S0) == supp:
                cands.add(sc)
        if not cands: continue
        p0 = pair_parity(S0, h)
        for s in cands:
            if s % 2: continue
            for d in range(2, h, 2):
                o1 = ((s - d) // 2) % h
                o2 = ((s + d) // 2) % h
                if o1 % 2 == 1 and o2 % 2 == 1 and o1 != o2 and rot(p0, d, h) == p0:
                    S = sorted(S0) + sorted({o1, o2})
                    if len(set(S)) == 6 and phase_direct(S, h):
                        sols += 1
                        print(f"  (4,2) MIXED MEMBER at h={h}: {S}")
    print(f"  h={h}: (4,2) mixed phase members: {sols} [{time.time()-T0:.0f}s]")

# ---------- C: (3,3) audit, gauge min(S0)=0 ----------
print("== C: (3,3) audit ==")
for h in (32, 64):
    sols = 0
    evens = [e for e in range(2, h, 2)]
    odds = list(range(1, h, 2))
    for ab in itertools.combinations(evens, 2):
        S0 = (0,) + ab
        p0 = pair_parity(S0, h)
        s0 = sum(S0) % h
        for S1 in itertools.combinations(odds, 3):
            c1 = 0
            for o in S1: c1 ^= rot(p0, o, h)
            if c1 != 1 << (sum(S1) % h): continue
            p1 = pair_parity(S1, h)
            c2 = 0
            for e in S0: c2 ^= rot(p1, e, h)
            if c2 == 1 << s0:
                sols += 1
                print(f"  (3,3) MIXED MEMBER at h={h}: {sorted(S0+S1)}")
    print(f"  h={h}: (3,3) mixed phase members: {sols} [{time.time()-T0:.0f}s]")

# ---------- D: parametric solve of the 15 generic-branch matchings ----------
print("== D: parametric generic-branch solve ==")
# X = {0, c-g, c, c+g, h-g} (Case-B rigid family), values needing a perfect matching:
# V = [c+g, h-g, 2c-g, 2c, c-2g, 2c+g] mod h
from itertools import permutations
def matchings(items):
    if not items: yield []
    else:
        a = items[0]
        for i in range(1, len(items)):
            for rest in matchings(items[1:i] + items[i+1:]):
                yield [(a, items[i])] + rest
IDX = list(range(6))
for h in (16, 32, 64, 128, 256):
    surv_pp = surv_both = 0
    fam = {}
    for c in range(2, h, 2):
        for g in range(2, h, 2):
            X = [0, (c-g) % h, c % h, (c+g) % h, (h-g) % h]
            if len(set(X)) != 5: continue
            V = [(c+g) % h, (h-g) % h, (2*c-g) % h, (2*c) % h, (c-2*g) % h, (2*c+g) % h]
            ok_any = False
            for M in matchings(IDX):
                if all(V[i] == V[j] for i, j in M):
                    ok_any = True; break
            if not ok_any: continue
            if pair_parity(sorted(X), h) == 0:
                surv_pp += 1
                key = (c * 4 // h, g * 4 // h)  # coarse (c/h, g/h) signature
                fam[key] = fam.get(key, 0) + 1
                if triple_parity(sorted(X), h) == 0:
                    surv_both += 1
                    print(f"  PARAMETRIC DOUBLE-RIGID at h={h}: c={c} g={g} X={sorted(X)}")
    print(f"  h={h}: matched (c,g) with full pair-phase: {surv_pp}, double-rigid: {surv_both}; "
          f"(4c/h,4g/h) signature: {dict(sorted(fam.items()))} [{time.time()-T0:.0f}s]")
print(f"\nDONE [{time.time()-T0:.0f}s]")
