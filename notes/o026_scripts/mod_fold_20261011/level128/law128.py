"""The lift law of the two-pair seeds at level 128 (clock 256), in log coordinates.

Log coordinates: every class c = 1 mod 4 (mod n = 128) is c = 5^e mod n for a unique e in Z/32; the Galois group {a = 1 mod 4} acts by
translation of e (a = 5^tau), multiplication by i (exponent + n/2) is translation by 16, and v2(c - c') = 2 + v2(e - e').  A quarter-turn
pair is {e, e + 16}; two pairs with class offset v2 = a sit at e-offset v2 = a - 2.  Handedness h = XOR of the two pairs' orientation bits
(top bit of k + k' + 2 mod 2n) on the lifted exponents, measured in the NORMALISED frame (the exponents multiplied by 5^tau mod 2n):
  W = 72 (a = 3), W = 80 (a = 4): tau = -e(P), P = the pair from which Q sits at e-offset t = 2 or 6 (W = 72), t = 4 (W = 80) mod 16;
  W = 96 (octagon, a = 5): tau = 4 - e(m), m = the single at class offset 16 mod 32 from the octagon (the edge midpoint).
Multiplying every exponent by i (translation by 16) flips both orientation bits, so h is well defined in these frames.

u_law(cs, ks, sk) -> predicted u = floor excess - skeleton.  sk = the skeleton (v(S1) - 20 - E_min), computed separately.
"""
import itertools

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
