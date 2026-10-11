"""The octagon handedness law in intrinsic (Galois-invariant) form, at levels 64 and 128, on every class set and every lift.

Octagon two-pair seeds with skeleton 3n/4 - 4: c0 = the octagon class below n/4, m = the single at class offset n/8 mod n/4 from c0
(the edge midpoint), s1, s2 = the other two singles, both at class distance 2^v from the octagon (v = 2 or 3).  The claim: the deep
handedness (the one carrying u = 4 + 8b, the other giving u = 4) is
    h XOR digit (M - 2) of (m - c0)  =  [v2(s1 - s2) = 3]  if v = 2,   [v2(s1 - s2) = 5]  if v = 3,
h = XOR of the two octagon pairs' orientation bits on the lifted exponents.  Every Galois orbit is expanded to all its class sets with
lifts moved along (lib.expand), so this checks every (class set, lift) of the family.
Input: c64.pkl, c128.pkl from census2p.py (run in this directory).  Output: one line per level with the number of checked certificates
and mismatches (expected: 64 -> 49,152 ok, 128 -> 557,056 ok, 0 bad).  Runtime: about 1 min.
"""
from lib import bit, expand, hand_ks, lift_profile, lifted, load, v2

for n in (64, 128):
    M = n.bit_length() - 1
    Q = n // 4
    rows = [r for r in load(n) if r["a"] == M - 2 and r["sk"] == 3 * n // 4 - 4]
    ok = bad = 0
    sets = 0
    for cs, img, r in expand(rows, n):
        sets += 1
        c0 = min(c for c in cs if all((c + Q * j) % n in cs for j in range(4)))
        octo = {(c0 + Q * j) % n for j in range(4)}
        sg = [s for s in cs if s not in octo]
        m = [s for s in sg if (s - c0) % Q == Q // 2][0]
        s1, s2 = [s for s in sg if s != m]
        v = v2((s1 - c0) % n)
        assert v == v2((s2 - c0) % n) and v in (2, 3)
        target = int(v2((s1 - s2) % n) == (3 if v == 2 else 5))
        prof = lift_profile(cs, img, r["sk"], n)
        assert prof[0] == "h" and prof[1] == 4
        for L, f in img.items():
            deep = (hand_ks(lifted(cs, L, n), n) ^ bit((m - c0) % n, M - 2)) == target
            if 4 + (prof[2] - 4) * deep == f - r["sk"]:
                ok += 1
            else:
                bad += 1
    print(f"n = {n}: {len(rows)} Galois representatives, {sets} class sets, {ok} certificates ok, {bad} bad")
    assert bad == 0
