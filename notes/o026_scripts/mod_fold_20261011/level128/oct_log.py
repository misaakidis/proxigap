"""Octagon sk = 3n/4 - 4 in log coordinates: classes = 5^e mod n, e in Z/(n/4); Galois = translation in e.
Normalise: octagon = {0, n/16, 2n/16, 3n/16} (step n/16 in e), midpoint single e_m = n/32 (v2(m - c0) = M - 3).
Each Galois orbit <-> unordered (e1, e2) of the other two singles.  Report (e1, e2) -> (h~*, b), h~ = h XOR d_(M-2)(m - c0).
usage: python3 oct_log.py n
"""
import sys
from collections import defaultdict

from lib import bit, lift_profile, lifted, load

n = int(sys.argv[1])
M = n.bit_length() - 1
Q = n // 4
E = n // 4                       # order of the class group {1 mod 4} mod n
lg = {pow(5, e, n): e for e in range(E)}
rows = [r for r in load(n) if r["a"] == M - 2 and r["sk"] == 3 * n // 4 - 4]
out = {}
for r in rows:
    cs = r["cs"]
    c0s = [c for c in cs if all((c + Q * j) % n in cs for j in range(4))]
    octo = {(c0s[0] + Q * j) % n for j in range(4)}
    singles = [s for s in cs if s not in octo]
    m = [s for s in singles if (s - c0s[0]) % Q == Q // 2][0]
    # translate in e so that e_m = E/8 (n/32), via multiplier 5^(t)
    t = (E // 8 - lg[m]) % E
    a = pow(5, t, 2 * n)                      # a = 1 mod 4, acts by translation t on e
    img = {}
    for L in range(128):
        ks = [(a * k) % (2 * n) for k in lifted(cs, L, n)]
        order = sorted(range(7), key=lambda i: ks[i] % n)
        cs2 = tuple(ks[i] % n for i in order)
        L2 = sum((ks[i] >= n) << j for j, i in enumerate(order))
        img[L2] = r["fe"][L]
    prof = lift_profile(cs2, img, r["sk"], n)
    c0 = min(c for c in cs2 if all((c + Q * j) % n in cs2 for j in range(4)))
    oct2 = {(c0 + Q * j) % n for j in range(4)}
    assert sorted(lg[c] % (E // 4) for c in oct2) == [0] * 4
    s2 = [s for s in cs2 if s not in oct2]
    m2 = [s for s in s2 if (s - c0) % Q == Q // 2][0]
    assert lg[m2] == E // 8
    ee = tuple(sorted(lg[s] for s in s2 if s != m2))
    ht = prof[3] ^ bit((m2 - c0) % n, M - 2)
    out[ee] = (ht, (prof[2] - 4) // 8)

print(f"{len(out)} orbits; e_m = {E // 8}, octagon e in {{0, {E // 4}, {E // 2}, {3 * E // 4}}}")
by = defaultdict(list)
for (e1, e2), (ht, b) in sorted(out.items()):
    by[(e1 % 2, e2 % 2)].append(((e1, e2), ht, b))
for k, v in by.items():
    print("parity class", k)
    for ee, ht, b in v:
        print("   ", ee, "h~* =", ht, "b =", b)
import pickle
pickle.dump(out, open(f"oct_log{n}.pkl", "wb"))
