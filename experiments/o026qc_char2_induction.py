"""o026qc -- induction in characteristic 2 for lemma (S): exact recursions, a tie law, and where the induction does not close
(note KUMMER_TRACE_POINT_FORM_20261011.md, sections 10-13).

Model (framework sections 154, 156): over F_2[[pi]], x = 1 + pi, T = x + 1/x, the point of class j is y(j) = Box_(1+4j)(x); the
committee sum S(J) = sum_(|B|=5) prod_(a<b in B) (y_a + y_b) is s_(4321)(y) for odd |J|; chord orders c(a, b) = 2^v2(a-b) (T-units);
skeleton = ord_T S - e_min.  Square-wave law (peer conjecture, section 156): skeleton <= W - 1.

Claims.
  (1) [P] Hankel lemma (any field of characteristic 2): for n points and d = n - r, sigma_r = sum_(|B|=r) V(B) vanishes for odd d and
      equals Vand * det[q_(2(i+j)+1)]_(i,j<d/2) for even d, q_k = sum_a y_a^k / F'(y_a)^2.  Checked as a polynomial identity on 132 random
      instances in GF(2^31) (n <= 9, every d).
  (2) [P] Two-branch recursion of the points: every class j has a parent c (j = 2c or j = -1 - 2c) with T y(j) = T y(c)^2 + D_j^2,
      D_j = x^j + x^-j; so y(j) = alpha^2 + T beta^2 with alpha = y(c), beta = D_j/T, and S(J) = S(Y^)^2, Y^ = y(c) + sqrt(T) beta, for
      every configuration (the dilation butterfly of section 158 is the case of even classes).  Exact for |j| <= 17.
  (3) [P] Twin identity and pair recursion: for any pair (p, p') of an odd configuration the committees containing exactly one of p, p'
      sum to 0, so S = V(R) + delta h with R the other N - 2 points, delta = y_p + y_p'.  For N = 7, with F_R = prod_(c in R)(Y + y_c) and
      Psi(Y) = sigma_4(R + {Y}):  S = [F_R(y_p') Psi(y_p) + F_R(y_p) Psi(y_p')] / delta,  (F_R Psi)' = V(R),  h(Y, Y) = F_R^[2] Psi + F_R Psi^[2].
  (4) [P] Tie law: if R is a cheapest committee then either the skeleton is 0 or ord(delta h) = e_min.  Checked on the samples.
  (5) [T] Where the induction does not close: (a) "unique deepest pair => skeleton = e(R) - e_min" holds on all 2352 such class sets at
      level 64 but fails at level 128: J = (0, 64, 1, 33, 17, 49, 9) has e(R) - e_min = 68 and skeleton 57; (b) the two-pair analogue of the twin
      identity is false (0/40); (c) the square-wave law itself survives: 0 violations on 450 tree-structured configurations at levels 6, 7, 8
      (scratch stress.py), re-checked here on 30 at level 6, and on the counterexample of (a) (57 <= 63).
Runtime: about 25 s.  The prize is not proved.
"""
import itertools
import random
import time
P = 700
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


# ----------------------------------------------------------------- GF(2^31) for the Hankel lemma
# GF(2^31) with x^31 + x^3 + 1 (primitive trinomial)
MOD = (1 << 31) | (1 << 3) | 1
def gmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> 31: a ^= MOD
    return r
def gpow(a, e):
    r = 1
    while e:
        if e & 1: r = gmul(r, a)
        a = gmul(a, a); e >>= 1
    return r
def ginv(a): return gpow(a, (1 << 31) - 2)
def gV(ys):
    t = 1
    for a, b in itertools.combinations(ys, 2): t = gmul(t, a ^ b)
    return t
def gsigma(ys, r):
    if r == 0: return 1
    s = 0
    for B in itertools.combinations(ys, r): s ^= gV(B)
    return s
def gq(ys, k):
    s = 0
    for a in ys:
        Fp = 1
        for c in ys:
            if c != a: Fp = gmul(Fp, a ^ c)
        s ^= gmul(gpow(a, k), ginv(gmul(Fp, Fp)))
    return s
def det(Mx):
    Mx = [row[:] for row in Mx]; n = len(Mx); d = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if Mx[r][i]), None)
        if piv is None: return 0
        Mx[i], Mx[piv] = Mx[piv], Mx[i]
        d = gmul(d, Mx[i][i]); inv = ginv(Mx[i][i])
        for r in range(i + 1, n):
            if Mx[r][i]:
                f = gmul(Mx[r][i], inv)
                Mx[r] = [x ^ gmul(f, y) for x, y in zip(Mx[r], Mx[i])]
    return d


def Vf(ys):
    t = 1
    for a, b in itertools.combinations(ys, 2):
        t = mul(t, a ^ b)
    return t


def e_of(B):
    return sum(chord_T(a, b) for a, b in itertools.combinations(B, 2))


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


def poly_mul(Pp, Qq):
    r = [0] * (len(Pp) + len(Qq) - 1)
    for i, a in enumerate(Pp):
        if a:
            for j, b in enumerate(Qq):
                if b:
                    r[i + j] ^= mul(a, b)
    return r


def poly_add(Pp, Qq):
    n = max(len(Pp), len(Qq))
    return [(Pp[i] if i < len(Pp) else 0) ^ (Qq[i] if i < len(Qq) else 0) for i in range(n)]


def poly_ev(Pp, y):
    r, t = 0, 1
    for a in Pp:
        r ^= mul(a, t)
        t = mul(t, y)
    return r


def hasse(Pp, k):
    from math import comb
    return [(Pp[i] if comb(i, k) % 2 else 0) for i in range(k, len(Pp))]


if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(1)
    cnt = 0
    for n in range(2, 10):
        for d in range(0, n - 1 + 1):
            r = n - d
            if r < 1:
                continue
            for _ in range(3):
                ys = [rnd.randrange(1, 1 << 31) for _ in range(n)]
                s = gsigma(ys, r) if r > 1 else n % 2
                if d % 2:
                    want = 0
                else:
                    H = [[gq(ys, 2 * (i + j) + 1) for j in range(d // 2)] for i in range(d // 2)]
                    want = gmul(gV(ys), det(H)) if d else gV(ys)
                assert s == want, (n, d)
                cnt += 1
    print(f"(1) Hankel lemma: {cnt} instances in GF(2^31) [{time.time() - t0:.0f} s]")
    T = xpow(1) ^ xpow(-1)
    y_of = lambda j: box(abs(1 + 4 * j))
    D = lambda j: xpow(j) ^ xpow(-j)
    for c in range(-8, 9):
        for j in (2 * c, -1 - 2 * c):
            assert mul(T, y_of(j)) == mul(T, mul(y_of(c), y_of(c))) ^ mul(D(j), D(j))
    print(f"(2) two-branch recursion T y(j) = T y(c)^2 + D_j^2 for both branches [{time.time() - t0:.0f} s]")
    rnd = random.Random(5)
    for _ in range(25):
        J = rnd.sample(range(128), 7)
        ys = [boxj(j) for j in J]
        S = committee_sum(ys)
        p, q = 0, 1
        R = ys[2:]
        one = 0
        for B in itertools.combinations(range(7), 5):
            if len({0, 1} & set(B)) == 1:
                one ^= Vf([ys[i] for i in B])
        assert one == 0                                                    # twin identity
        F = [1]
        for c in R:
            F = poly_mul(F, [c, 1])
        Ps = [0]
        for B in itertools.combinations(R, 3):
            Fb = [1]
            for c in B:
                Fb = poly_mul(Fb, [c, 1])
            Ps = poly_add(Ps, poly_mul([Vf(list(B))], Fb))
        Y, Yp = ys[0], ys[1]
        assert mul(S, Y ^ Yp) == mul(poly_ev(F, Yp), poly_ev(Ps, Y)) ^ mul(poly_ev(F, Y), poly_ev(Ps, Yp))
        P1 = hasse(poly_mul(F, Ps), 1)
        assert P1[0] == Vf(R) and all(a == 0 for a in P1[1:])                 # (F Psi)' = V(R)
        # tie law with a cheapest committee
        em = min(e_of(B) for B in itertools.combinations(J, 5))
        for pq in itertools.combinations(range(7), 2):
            Rj = [J[i] for i in range(7) if i not in pq]
            if e_of(Rj) == em:
                dh = S ^ Vf([ys[i] for i in range(7) if i not in pq])
                sk = tord(S) - em
                assert sk == 0 or tord(dh) == em
    print(f"(3), (4) twin identity, pair formula, (F Psi)' = V(R), tie law: 25 configurations at level 128 [{time.time() - t0:.0f} s]")
    J = [0, 64, 1, 33, 17, 49, 9]
    S = committee_sum([boxj(j) for j in J])
    em = min(e_of(B) for B in itertools.combinations(J, 5))
    assert e_of(J[2:]) - em == 68 and tord(S) - em == 57 and W_T(J) == 64
    print(f"(5a) unique deepest pair (0, 64): e(R) - e_min = 68 but skeleton = 57 <= W - 1 = 63 [{time.time() - t0:.0f} s]")
    rnd = random.Random(6)
    for _ in range(30):
        pts = {0}
        while len(pts) < 7:
            base = rnd.choice(sorted(pts)); dd = rnd.randrange(0, 6)
            pts.add((base + (1 << dd) * (2 * rnd.randrange(0, 1 << max(0, 5 - dd)) + 1)) % 64)
        J = sorted(pts)
        S = committee_sum([boxj(j) for j in J])
        em = min(e_of(B) for B in itertools.combinations(J, 5))
        assert tord(S) - em <= W_T(J) - 1, J
    print(f"(5c) square-wave law on 30 tree-structured configurations at level 6 [{time.time() - t0:.0f} s]")
    print("The prize is not proved.")
