"""o026mo -- the lift law of the two-pair seeds at level 128 (clock 256), at every lift and on every Galois orbit: the lifts act only through the
handedness, the switch carries over from level 64, and the sizes become cascades of digit conditions rather than XORs (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M22, the level-128 continuation of M18).

Conventions of o026mb / o026md: chiral exponents k = 1 mod 4, class = k mod n, lift bit = [k >= n]; floor = 4N + n + E_min; skeleton
sk = v(S1) - 20 - E_min; u = floor excess - skeleton; orientation bit of a quarter-turn pair = top bit of (k + k' + 2) mod 2n; handedness
h = XOR of the two pairs' orientation bits.  W = n/2 + 2^a, a = v2 of the offset of the two pairs; equality = skeleton W - 4.
Log coordinates: class c = 5^e mod n, e in Z/32; Galois = translation of e; times i = translation by 16; v2(c - c') = 2 + v2(e - e').

Claims.
  (1) [T] Census (scratch census2p.py, all 10,920 two-pair Galois representatives x 128 lifts = 1,397,760 certificates, about 8 min on five
          processes): the lifts act only through h; every seed whose skeleton is not W - 4 has u = 0 at every lift (9,536 representatives);
          equality bands: W = 72 (768 reps: 764 lift-free with u in {4, 12, 20, 28, 36, 44}, 4 with u = 52 + 8b [h = h*], b in {1, 2}),
          W = 80 (480 reps: 448 lift-free with u in {4, 12, 20, 28}, 32 with u = 36 + 8b [h = h*], b in {1, 3}), W = 96 octagons (136 reps:
          all u = 4 + 8b [h = h*], b in {1, ..., 6}).  max u = 68 = n/2 + 4 (W = 72), max excess 144 = n + 16 (octagon).
  (2) [T] The closed rule u_law below (log-coordinate cascades; u depends on the singles only modulo a quarter turn, except the W = 72
          eighth-turn-pair case) is exact on all certificates of (1), on 20,000 random Galois images, and on 2,400 fresh certificates of 600
          random class sets (scratch verify128.py).  The harness re-checks 22 named representatives (one per (W, skeleton, u-values) class)
          at all 128 lifts with the reference Cyc.
  (3) [T] Octagon handedness in intrinsic form, levels 64 and 128: with c0 the octagon class below n/4, m the single at class offset n/8 mod n/4
          from c0 (the edge midpoint), s1, s2 the other singles at class distance 2^v from the octagon (v = 2 or 3), the deep handedness is
          h XOR digit (M - 2) of (m - c0)  =  [v2(s1 - s2) = 3] if v = 2,  [v2(s1 - s2) = 5] if v = 3.
          Every class set and lift: 49,152 at 64, 557,056 at 128 (scratch oct_hand_check.py).  The harness re-checks the named octagons.
  (4) [T] The W = 80 band (one pair-offset below the octagon): dominated seeds are exactly skeleton 32; the cancelling non-equality seeds
          are exactly skeleton 64 = n/2, all with u = 0; the equality seeds (76) all cancel (scratch w80_cancel.py, 1,456 reps x 3 lifts).
  (5) [D] The level-64 form persists only partly.  Same pair offset (W = 72, quad type t = 2): the switch bit (parity of e-digit 1 of the
          midpoint singles, M13's P3) is the same, the one-midpoint sizes are unchanged (u in {4, 12}), the three-midpoint size grows from
          one byte to 2-4 bytes through a cascade of digit conditions; the second quad type t = 6 (t = 2, 6 merge at 64) holds the
          only lift-switched cousins, on an eighth-turn pair of singles.  Octagon: the form u = 4 + 8b[h = h*]
          persists with a one-bit h*, but b is a cascade (not an XOR) with six values; the octave-dilated level-64 octagons (singles at
          class distance 8) all have b = 1 and the opposite deep handedness.
Runtime: about 40 s (reference Cyc).  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, skeleton  # noqa: E402
import itertools  # noqa: E402

n, N2, M, E = 128, 256, 7, 32
LG = {pow(5, e, n): e for e in range(E)}
v2 = lambda x: (x & -x).bit_length() - 1


def orient(k, kp):
    return (((k + kp + 2) % N2) >> M) & 1


def pairs_of(cs):
    return [(x, y) for x, y in itertools.combinations(sorted(cs), 2) if (y - x) % n == n // 2]


def hand(ks):
    cl = {k % n: k for k in ks}
    (p, pp), (q, qp) = pairs_of(list(cl))
    return orient(cl[p], cl[pp]) ^ orient(cl[q], cl[qp])


def normalised_hand(ks, tau):
    A = pow(5, tau % 64, N2)
    return hand([(A * k) % N2 for k in ks])


def octagon_rule(e1, e2):
    """singles e1, e2 (mod 16) of an octagon seed in the frame e(m) = 4, octagon at e = 0, 8, 16, 24.  Returns (h~*, b)."""
    e1, e2 = e1 % 16, e2 % 16
    if e1 % 4 == 2:                                   # both singles at class distance 8 from the octagon
        return int((e1 - e2) % 16 == 8), 1
    if e1 % 4 == e2 % 4:
        if e1 % 4 == 1:
            return 0, 1
        s = {e1, e2}
        return 0, 2 + (s == {3, 11}) + 2 * (s == {7, 15})
    o1, o3 = (e1, e2) if e1 % 4 == 1 else (e2, e1)
    if o1 % 8 == 5:
        return 1, 2
    return 1, 4 + 2 * (o3 == 11) + (o3 == 7) * (1 + (o1 == 1))


def u_law(cs, ks, sk):
    prs = pairs_of(cs)
    assert len(prs) == 2
    a = v2((prs[0][0] - prs[1][0]) % (n // 2))
    W = n // 2 + 2 ** a
    if sk != W - 4:
        return 0                                       # non-equality skeleton: lift-free, u = 0
    ec = {c: LG[c] for c in cs}
    pts = {x for pr in prs for x in pr}
    singles = [c for c in cs if c not in pts]
    if a == 5:
        c0 = min(c for c in cs if all((c + 32 * j) % n in cs for j in range(4)))
        m = [s for s in singles if (s - c0) % 32 == 16][0]
        tau = 4 - ec[m]
        e1, e2 = [(ec[s] + tau) % E for s in singles if s != m]
        hts, b = octagon_rule(e1, e2)
        hstar = 1 ^ hts                                # normalised frame: m = 113, c0 = 1, digit 5 of (m - c0) = 1
        return 4 + 8 * b * (normalised_hand(ks, tau) == hstar)
    # W = 72 or 80: label P, Q by the e-offset t of Q from P
    eP, eQ = ec[prs[0][0]], ec[prs[1][0]]
    t = (eQ - eP) % 16
    want = (2, 6) if a == 3 else (4,)
    if t not in want:
        eP, eQ = eQ, eP
        t = (eQ - eP) % 16
    assert t in want
    tau = -eP
    es = sorted((ec[s] + tau) % E for s in singles)
    s16 = sorted(e % 16 for e in es)
    odd = [e for e in s16 if e % 2]
    if a == 4:
        mids = [e for e in s16 if e % 4 == 2]
        if len(mids) == 3:
            return 20 if {6, 14} <= set(mids) else 4
        mu = mids[0]
        rest = [e for e in s16 if e != mu]
        if sorted(rest) == [8, 12]:
            return 12 if mu % 8 == 2 else 4
        o1, o2 = rest
        if mu % 8 == 2:
            if o1 % 4 != o2 % 4:
                return 4
            if o1 % 4 == 3:
                return 12
            return 28 if (o1 - o2) % 8 == 4 else 20
        if o1 % 4 == o2 % 4:
            return 4
        p1, p3 = (o1, o2) if o1 % 4 == 1 else (o2, o1)
        if p3 % 8 == 3:
            return 20
        if p1 % 8 == 5:
            return 28
        b = 1 + 2 * ((p3 - mu) % 16 == 1)
        hstar = int(p1 == 9)
        return 36 + 8 * b * (normalised_hand(ks, tau) == hstar)
    # a == 3 (W = 72): midpoints are the odd e
    if len(odd) == 1:
        o = odd[0]
        return 12 if o % 4 == (1 if t == 2 else 3) else 4
    n1 = sum(1 for e in odd if e % 4 == 1)
    if t == 2:
        if n1 % 2 == 1:
            return 4
        if n1 == 0:
            missing = ({3, 7, 11, 15} - set(odd)).pop()
            return 20 if missing % 8 == 7 else 28
        o3 = [e for e in odd if e % 4 == 3][0]
        ones = {e for e in odd if e % 4 == 1}
        if o3 % 8 == 3:
            return 20
        return 28 + 8 * (ones == {5, 13})
    if n1 % 2 == 0:
        return 4
    if n1 == 1:
        o1 = [e for e in odd if e % 4 == 1][0]
        threes = {e for e in odd if e % 4 == 3}
        if o1 % 8 == 5:
            return 20
        return 28 + 8 * (threes == {7, 15})
    missing = ({1, 5, 9, 13} - set(odd)).pop()
    if missing % 8 == 1:
        return 20
    # the two singles at e = 1, 9 mod 16 form an eighth-turn pair; its sign (e-offset 8 or 24 mod 32) decides
    x1 = [e for e in es if e % 16 == 1][0]
    x9 = [e for e in es if e % 16 == 9][0]
    if (x9 - x1) % E == 8:
        return 44
    third = [e for e in s16 if e % 8 == 5][0]
    b, hstar = (2, 1) if third == 5 else (1, 0)
    return 52 + 8 * b * (normalised_hand(ks, tau) == hstar)


NAMED = (((1, 5, 9, 13, 21, 65, 73), 68, {4}), ((1, 5, 9, 17, 25, 65, 89), 68, {12}), ((1, 5, 9, 17, 45, 69, 109), 68, {20}),
         ((1, 5, 9, 13, 17, 69, 77), 68, {28}), ((1, 5, 9, 13, 45, 65, 73), 68, {36}), ((1, 5, 9, 21, 65, 73, 101), 68, {44}),
         ((1, 5, 9, 21, 37, 65, 73), 68, {52, 60}), ((1, 5, 9, 37, 53, 65, 73), 68, {52, 68}),
         ((1, 5, 9, 17, 33, 65, 81), 32, {0}), ((1, 5, 9, 17, 21, 69, 85), 64, {0}),
         ((1, 5, 9, 13, 17, 65, 81), 76, {4}), ((1, 5, 9, 21, 57, 73, 121), 76, {12}), ((1, 5, 9, 13, 29, 77, 93), 76, {20}),
         ((1, 5, 9, 13, 25, 73, 89), 76, {28}), ((1, 5, 9, 13, 49, 65, 113), 76, {36, 44}), ((1, 5, 9, 25, 29, 73, 89), 76, {36, 60}),
         ((1, 5, 17, 21, 33, 65, 97), 92, {4, 12}), ((1, 5, 9, 21, 37, 69, 101), 92, {4, 20}), ((1, 5, 21, 33, 53, 85, 117), 92, {4, 28}),
         ((1, 5, 9, 21, 53, 85, 117), 92, {4, 36}), ((1, 5, 13, 17, 33, 65, 97), 92, {4, 44}), ((1, 5, 17, 33, 61, 65, 97), 92, {4, 52}))


def octagon_intrinsic(cs, ks):
    c0 = min(c for c in cs if all((c + 32 * j) % n in cs for j in range(4)))
    octo = {(c0 + 32 * j) % n for j in range(4)}
    sg = [s for s in cs if s not in octo]
    m = [s for s in sg if (s - c0) % 32 == 16][0]
    s1, s2 = [s for s in sg if s != m]
    v = v2((s1 - c0) % n)
    target = int(v2((s1 - s2) % n) == (3 if v == 2 else 5))
    return (hand(ks) ^ ((((m - c0) % n) >> (M - 2)) & 1)) == target


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(n)
    for cs, sk0, us0 in NAMED:
        cs = list(cs)
        E5 = min(energy(S, n) for S in itertools.combinations(cs, 5))
        sk = skeleton(C, cs)
        assert sk == sk0, (cs, sk)
        us = set()
        for L in range(128):
            ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
            u = C.val(C.G(ks)) - (28 + n + E5) - sk
            assert u == u_law(cs, ks, sk), (cs, L, u)
            if sk == 92 and u > 4:
                assert octagon_intrinsic(cs, ks), (cs, L)
            us.add(u)
        assert us == us0, (cs, us)
        print(f"  {tuple(cs)}: skeleton {sk}, u over 128 lifts {sorted(us)} = law [{time.time() - t0:.0f} s]")
    print(f"(1)-(3) the level-128 lift law on all 128 lifts of 22 named representatives [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
