"""o026qd -- the law behind all accidents (carry-free model and its exact 2-adic lift; note KUMMER_TRACE_POINT_FORM_20261011.md,
addendum 3, sections 14-17).

Model as in o026qc: y(j) = Box_(1+4j)(x) over F_2[[pi]], T = x + 1/x, S(J) = sum_(|B|=5) prod (y_a + y_b) = s_4321(y), skeleton = ord_T S - e_min.

Claims.
  (1) [P] Atom law: Box_(1+4j) = sum_(i subset j) a_i with universal atoms a_i = T^i Box_(2i+1) (Moebius over the bits of j; proof in the note).
      Exact for j < 70.
  (2) [P] Exact 2-adic lift: eta_(1+4j) = zeta^k + zeta^-k = sum_(i subset j) A_i in Z[zeta_2n] with
      A_i = zeta prod_(b in i)(zeta^(2^(b+2)) - 1) + zeta^-1 prod_(b in i)(zeta^(-2^(b+2)) - 1),  v(A_i) = 4i + 2.  Exact at n = 64 for j < 32.
      So every chord is a signed sum of universal atoms over the symmetric difference of the submask lattices of the two words, over Z.
  (3) [P] Valuated code: for even A, w(A) = ord_T sum_(a in A) y_a = min{ i : #{a in A : i subset j_a} odd } (distinct atom orders).  Checked
      against direct orders on every even subset of the samples.  [T] The square-wave W of section 156 equals the largest w over 2- and 4-subsets.
  (4) [P] Parity law: skeleton = 0 iff the number of cheapest committees is odd.  Checked on the samples.
  (5) [T] The two kinds of accident.  Expanding S formally in the atoms (weight of a_i = i), call an accident combinatorial when the depth is
      the first level with an odd formal count, universal otherwise (even formal layers resolved by the atoms' own digits).  On the samples:
      every case with skeleton = W - 1 is universal, and no combinatorial accident reaches W - 1.  (Scratch census on 1100 tree-structured
      configurations at levels 32, 64, 128: 1027 combinatorial, all below W - 1; 73 universal, 71 of them at W - 1, the lowest formal level then
      being the deep pair order 2^b and the atom digits adding 2^a - 1.)
  (6) [P] Moore expansion: with d_a = y_a + y_7, a_E = s_4321 Vand = det[d, d^2, d^4, d^8, d^2 d^4, d^2 d^8] (6 x 6) and Laplace along the last two
      columns gives a_E = sum_(a<b<7) d_a^6 d_b^6 (d_a + d_b)^4 Mo(J - {a, b}), Mo(Q) = product of the 15 linear forms sum_A y over even A in Q.
      Exact on the first 12 samples (the minimal term is never unique, so the expansion still needs a tie analysis).
Runtime: about 80 s.  The prize is not proved.
"""
import itertools
import random
import time
import collections
P = 1000
MASK = (1 << P) - 1
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = (a << 1) & MASK; b >>= 1
    return r
def ordp(a):
    return (a & -a).bit_length() - 1 if a else None
def inv(a):  # a unit (bit0 = 1): Newton or long division
    # solve a*r = 1 mod pi^P
    r = 0; cur = 1  # remainder target
    rem = 1
    for i in range(P):
        if (rem >> i) & 1:
            r |= 1 << i
            rem ^= (a << i) & MASK
    return r
X = 0b11                  # x = 1 + pi
XI = inv(X)
def xpow(e):
    base = X if e >= 0 else XI
    e = abs(e); r = 1; b = base
    while e:
        if e & 1: r = mul(r, b)
        b = mul(b, b); e >>= 1
    return r
def box(k):  # sum_{|i|<=(k-1)/2} x^i
    h = (k - 1) // 2
    r = 0
    for i in range(-h, h + 1): r ^= xpow(i)
    return r
_boxc = {}
def boxj(j):  # class j: k = 1 + 4j
    if j not in _boxc: _boxc[j] = box(1 + 4 * j)
    return _boxc[j]
def committee_sum(ys, size=5):
    s = 0
    for B in itertools.combinations(range(len(ys)), size):
        t = 1
        for a, b in itertools.combinations(B, 2):
            t = mul(t, ys[a] ^ ys[b])
        s ^= t
    return s
def tord(a):  # T-order = pi-order / 2  (T = pi^2 * unit)
    o = ordp(a); return None if o is None else o / 2
def chord_T(i, j):
    d = abs(i - j); return 1 << ((d & -d).bit_length() - 1)
def emin(J, size=5):
    return min(sum(chord_T(a, b) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(J, size))
def skeleton_T(J):
    ys = [boxj(j) for j in J]
    o = tord(committee_sum(ys))
    return None if o is None else o - emin(J)


def W_T(J):
    v2 = lambda d: (abs(d) & -abs(d)).bit_length() - 1
    best = max(1 << v2(p - q) for p, q in itertools.combinations(J, 2))
    for P4 in itertools.combinations(J, 4):
        for (p, pp), (q, qq) in (((P4[0], P4[1]), (P4[2], P4[3])), ((P4[0], P4[2]), (P4[1], P4[3])), ((P4[0], P4[3]), (P4[1], P4[2]))):
            b1, b2 = v2(p - pp), v2(q - qq)
            if b1 == b2:
                a = min(v2(p - q), v2(p - qq), v2(pp - q), v2(pp - qq))
                if a < b1:
                    best = max(best, (1 << a) + (1 << b1))
    return best


def submasks(j):
    s, x = set(), j
    while True:
        s.add(x)
        if x == 0:
            return s
        x = (x - 1) & j


def formal_layers(J, budget):
    """F_2-counts of the formal committee polynomial in the atoms, by weight, up to the budget."""
    tot = collections.Counter()
    subs = [submasks(j) for j in J]
    for B in itertools.combinations(range(len(J)), 5):
        pairs = list(itertools.combinations(B, 2))
        mins = [min(subs[a] ^ subs[b]) for a, b in pairs]
        if sum(mins) > budget:
            continue
        polys = {(): 1}
        for k, (a, b) in enumerate(pairs):
            D = sorted(subs[a] ^ subs[b])
            rest = sum(mins[k + 1:])
            new = collections.Counter()
            for m in polys:
                wm = sum(m)
                for i in D:
                    if wm + i + rest > budget:
                        break
                    new[tuple(sorted(m + (i,)))] ^= 1
            polys = {m: 1 for m, c in new.items() if c}
        for m in polys:
            tot[m] ^= 1
    layers = collections.Counter()
    for m, c in tot.items():
        if c:
            layers[sum(m)] += 1
    return layers


def e_of(B):
    return sum(chord_T(a, b) for a, b in itertools.combinations(B, 2))


def tree_config(rnd, M):
    pts = {0}
    while len(pts) < 7:
        base = rnd.choice(sorted(pts)); d = rnd.randrange(0, M)
        pts.add((base + (1 << d) * (2 * rnd.randrange(0, 1 << max(0, M - d - 1)) + 1)) % (1 << M))
    return sorted(pts)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from o026gi_coset_law import Cyc
    t0 = time.time()
    T = xpow(1) ^ xpow(-1)

    def Tp(e):
        r = 1
        for _ in range(e):
            r = mul(r, T)
        return r
    for j in range(70):
        s = 0
        for i in submasks(j):
            s ^= mul(Tp(i), box(2 * i + 1))
        assert s == boxj(j)
    print(f"(1) Box_(1+4j) = sum_(i subset j) T^i Box_(2i+1) for j < 70 [{time.time() - t0:.0f} s]")
    n = 64; C = Cyc(n); one = C.mono(0)

    def A(i):
        p, q, b = C.mono(1), C.mono(-1), 0
        while (1 << b) <= i:
            if i >> b & 1:
                p = C.mul(p, C.sub(C.mono(1 << (b + 2)), one)); q = C.mul(q, C.sub(C.mono(-(1 << (b + 2))), one))
            b += 1
        return C.add(p, q)
    for j in range(32):
        s = [0] * n
        for i in submasks(j):
            s = C.add(s, A(i))
        assert s == C.add(C.mono(1 + 4 * j), C.mono(-1 - 4 * j))
    assert all(C.val(A(i)) == 4 * i + 2 for i in range(1, 15))
    print(f"(2) eta_(1+4j) = sum_(i subset j) A_i in Z[zeta_128], v(A_i) = 4i + 2 [{time.time() - t0:.0f} s]")
    rnd = random.Random(20261012)
    samples = [tree_config(rnd, 5) for _ in range(80)] + [tree_config(rnd, 6) for _ in range(80)] + [tree_config(rnd, 7) for _ in range(30)]
    kinds = collections.Counter()
    for J in samples:
        ys = [boxj(j) for j in J]
        for k in (2, 4, 6):
            for Aset in itertools.combinations(range(7), k):
                s = 0
                for a in Aset:
                    s ^= ys[a]
                wf = min(i for i in range(1 << 9) if sum(1 for a in Aset if (i & J[a]) == i) % 2)
                assert tord(s) == wf, (J, Aset)
        W = W_T(J)
        assert W == max(min(i for i in range(1 << 9) if sum(1 for a in Aset if (i & J[a]) == i) % 2)
                        for k in (2, 4) for Aset in itertools.combinations(range(7), k))
        S = committee_sum(ys)
        em = min(e_of(B) for B in itertools.combinations(J, 5))
        ncheap = sum(1 for B in itertools.combinations(J, 5) if e_of(B) == em)
        sk = tord(S) - em
        assert (sk == 0) == (ncheap % 2 == 1)
        layers = formal_layers(J, em + sk + 2)
        odd = [w for w, c in layers.items() if c % 2]
        kind = "combinatorial" if odd and min(odd) == em + sk else "universal"
        if sk == W - 1:
            assert kind == "universal", J
        if kind == "combinatorial":
            assert sk < W - 1, J
        kinds[(kind, sk == W - 1)] += 1
    print(f"(3), (4) code formula on all even subsets, W = max over 2- and 4-sums, parity law: {len(samples)} configurations [{time.time() - t0:.0f} s]")
    print(f"(5) (kind, skeleton = W - 1): {dict(kinds)} [{time.time() - t0:.0f} s]")
    def lin(ys, Aset):
        r = 0
        for a in Aset:
            r ^= ys[a]
        return r

    def pw(a, k):
        r = 1
        for _ in range(k):
            r = mul(r, a)
        return r
    for J in samples[:12]:
        ys = [boxj(j) for j in J]
        Vand = 1
        for a, b in itertools.combinations(range(7), 2):
            Vand = mul(Vand, ys[a] ^ ys[b])
        tot = 0
        for a, b in itertools.combinations(range(6), 2):
            Q = [c for c in range(7) if c not in (a, b)]
            Mo = 1
            for k in (2, 4):
                for Aset in itertools.combinations(Q, k):
                    Mo = mul(Mo, lin(ys, Aset))
            tot ^= mul(mul(pw(ys[a] ^ ys[6], 6), pw(ys[b] ^ ys[6], 6)), mul(pw(ys[a] ^ ys[b], 4), Mo))
        assert tot == mul(committee_sum(ys), Vand)
    print(f"(6) Moore expansion of a_E into 15 terms: exact on 12 configurations [{time.time() - t0:.0f} s]")
    print("The prize is not proved.")
