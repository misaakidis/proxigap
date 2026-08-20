#!/usr/bin/env python3
# ROUND 436 experiment 1: n = 16 exhaustive, exact in Z[zeta_16] = Z[x]/(x^8+1).
# Tests: (1) B43 free-orbit congruence |F_j| = C(8,3) mod 16 for odd j;
#        (2) B44 reflection stratum at j* = 3: membership, size, carry grades, image collapse;
#        (3) family stratum profiles Xi_t per pencil (K2's family-level question);
#        (4) image vs family per pencil (two-horn budget);
#        (5) B10 digital theorem (even pencils empty).
from itertools import combinations
from math import comb

n, h, m = 16, 8, 6
jstar = m // 2

def mul_xc(v, c):
    out = [0]*h
    c %= n
    for i in range(h):
        j = (i - c) % n
        if j < h: out[i] += v[j]
        else:     out[i] -= v[j - h]
    return out

def evec(T, top):
    e = [[0]*h for _ in range(top+1)]; e[0][0] = 1
    cnt = 0
    for c in T:
        cnt += 1
        for i in range(min(cnt, top), 0, -1):
            sh = mul_xc(e[i-1], c)
            e[i] = [a+b for a, b in zip(e[i], sh)]
    return e

Z = tuple([0]*h)
fam = {j: [] for j in range(1, m)}
for T in combinations(range(n), m):
    e = evec(T, m)
    for j in range(1, m):
        if tuple(e[j]) == Z:
            fam[j].append((T, tuple(e[j+1])))

def tgrade(T):
    s = set(T)
    full = sum(1 for c in range(h) if c in s and c+h in s)
    return m//2 - full

crystal = comb(h, m//2)
print(f"n={n} m={m} crystal C({h},{m//2}) = {crystal}")
print(f"{'j':>2} {'|F_j|':>7} {'mod n':>6} {'crys mod n':>10}  strata t:count           |image|  img(t=0) img(t>0)")
for j in range(1, m):
    mem = fam[j]
    prof = {}
    img_all, img_t0, img_deep = set(), set(), set()
    for T, cert in mem:
        t = tgrade(T)
        prof[t] = prof.get(t, 0) + 1
        img_all.add(cert)
        (img_t0 if t == 0 else img_deep).add(cert)
    print(f"{j:>2} {len(mem):>7} {len(mem)%n:>6} {crystal%n:>10}  {str(sorted(prof.items())):<24} {len(img_all):>6} {len(img_t0):>8} {len(img_deep):>8}")

print("\nEven pencils empty (B10):", all(len(fam[j]) == 0 for j in range(2, m, 2)))
for j in (1, 3, 5):
    ok = len(fam[j]) % n == crystal % n
    print(f"free-orbit congruence at j={j}: |F_j| = {len(fam[j])} = {len(fam[j])%n} mod {n}; crystal mod {n} = {crystal%n}  -> {'OK' if ok else 'FAIL'}")

# --- reflections at the crystal pencil ---
print(f"\n--- reflection stratum at j* = {jstar} ---")
F3 = {T for T, _ in fam[jstar]}
certmap = {T: c for T, c in fam[jstar]}
refl_union = set()
per_family = []
for c in range(0, n, 2):                      # even c: reflection a -> c - a has two poles
    p1, p2 = (c//2) % n, (c//2 + h) % n
    rest = [a for a in range(n) if a not in (p1, p2)]
    pairs = []
    seen = set()
    for a in rest:
        b = (c - a) % n
        if a not in seen and b not in seen and a != b:
            pairs.append((a, b)); seen.update((a, b))
    fams = []
    for chosen in combinations(pairs, (m-2)//2):
        T = tuple(sorted((p1, p2) + tuple(x for pr in chosen for x in pr)))
        fams.append(T)
    inside = sum(1 for T in fams if T in F3)
    imgs = {certmap[T] for T in fams if T in F3}
    tprof = {}
    for T in fams:
        if T in F3:
            t = tgrade(T); tprof[t] = tprof.get(t, 0)+1
    per_family.append((c, len(fams), inside, len(imgs), sorted(tprof.items())))
    refl_union.update(T for T in fams if T in F3)
for c, tot, ins, ni, tp in per_family:
    print(f"  refl c={c:>2}: sets={tot} in F_{jstar}={ins}  |image|={ni}  t-profile={tp}")
deepF3 = [T for T, _ in fam[jstar] if tgrade(T) > 0]
print(f"union of reflection solutions: {len(refl_union)}; |F_{jstar}| = {len(fam[jstar])}; "
      f"stratum-0 = {sum(1 for T,_ in fam[jstar] if tgrade(T)==0)}; deep (t>0) total = {len(deepF3)}")
in_deep = sum(1 for T in refl_union if tgrade(T) > 0)
print(f"reflection solutions in deep strata: {in_deep} / {len(refl_union)}; "
      f"deep solutions NOT from any pole-reflection: {len([T for T in deepF3 if T not in refl_union])}")
