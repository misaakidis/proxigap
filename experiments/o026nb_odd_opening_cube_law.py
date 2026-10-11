"""o026nb -- the cube law in the main regime: a one-pair opening is an odd Laurent polynomial in the doubled angle up to n/2, so the
cross-ratio of a tied square is a square starting at the square of the larger move, and the increments are poles (framework section 192).

Square-wave model (o026ly, o026mv) written over F_2((w)): u = 1 + w, x = u^2 = 1 + pi (pi = w^2), T = x + 1/x = w^4 / x, so ord_w = 4 ord_T
(w-units are ticks).  Points y_j = Box_{4j+1}(T) = (x^{2j+1} + x^{-2j}) / (x + 1).  One-pair opening (three singles r, pair class p, partner
p + 2Q): phi_r(p) = Vand(r + {p, p + 2Q}).  Orders below are in T-units unless stated.

Claims.
  (1) [P] the exact form.  With Phi(m) = u^m + u^-m one has y_j + y_k = (u / (x + 1)) Phi(2j + 2k + 1) Phi(2j - 2k) and
          Phi(m) = u^-m (1 + u^{2m}), so
          phi_r(p) = C_r u^{-28 p} prod_{i=1}^{14} (1 + u^{4p + m_i}),
          m_i in {4Q + 1 (twice), 4c + 2, 4c + 2 + 8Q, -4c, -4c + 8Q : c in r}:  phi is R(z) = z^-7 prod (1 + X_i z), z = x^{2p}, a Laurent
          polynomial, and a move by S = 2^s classes multiplies z by 1 + pi^{2S} (order 4S ticks).  Checked as a cross-multiplied identity
          between every two pair classes of every configuration through 0 at 64 and 40 configurations at 128 (precision w^1400).
  (2) [P] the poles.  Each 1/(1 + u^{4p + m_i}) has an exact polar part: w^-1 (m odd: the pair's own chord), w^-2 (m = 2 mod 4: the chords to
          2c + 1), w^{-4 cl(p, c)} (m = -4c: the chord to the single c), with no other negative powers.  Checked on every root at 64 and 128.
  (3) [P] regime (i): a cube x0 + span{2^s : s in D} whose smallest move S exceeds the closeness of x0 to every single.  Closing each
          near-pair (partners differ by u^{8Q} = 1 + pi^{4Q}, n/2 deep) gives the odd polynomial R0 = z H(z)^2, so K_T(R0) = K_T(H)^2 for
          every mixed multiplicative difference, and with h1 = sum of the seven L_k = X_k / (1 + X_k) of H, eps = pi^S,
              mu_s = a (1 + h1 eps)^2 + O(w^{2 alpha}),   a = eps^2,  alpha = 4S,
          so the increment is decided by the polar part of h1 + 1/eps = w^-1 + w^-2 + sum_c w^{-4 cl_c} + w^{-2S}:
              f_min = S if the number of midpoint singles (cl = S/2) is even, else 2S - D/2, D = max(2, 4 cl over closeness values other than
              S/2 occurring an odd number of times);
              f_s = S exactly for every larger digit;
              the cube sum lies at exactly e + sum f_s (by section 188 claim 2 with ord(K_T(H) - 1) >= sum_T (alpha_s - d_max)).
          [T] all regime-(i) cubes through 0: 64 and 128 asserted (128: 3840 edges, 996 squares, 84 three-cubes); 256 in scratch regime1.py
          (59520 edges, 27012 squares, 5556 three-cubes, 420 four-cubes).  On regime-(i) squares ord(K - 1) = 2S' exactly when the midpoints are
          odd and > 2S' otherwise, so the margin is S' - f_min >= 1.
  (4) [T] regime (ii) (some single's closeness changes along a move: a swapped dipole of roots straddling the move): on every tied regime-(ii)
          square, ord(K - 1) >= 2S' and f_s + f_t <= 2S' - 1, so the square lemma holds there too.  128: all 96 asserted; 256: all 2016 in
          scratch regimes.py.
Runtime: about 1 minute.
"""
import itertools
import random

# ---------- F_2[[w]] arithmetic (bit i = coefficient of w^i) ----------
PREC = 1400
LANE = 12
_SP = str.maketrans({'0': '0' * LANE, '1': '0' * (LANE - 1) + '1'})


def mul(a, b):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_SP), 2) * int(bin(b)[2:].translate(_SP), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % LANE) + s
    return int(s[LANE - 1::LANE], 2) & ((1 << PREC) - 1)


def inv(a):
    res, rem = 0, 1
    for i in range(PREC):
        if rem >> i & 1:
            res |= 1 << i
            rem ^= (a << i) & ((1 << PREC) - 1)
    return res


def pw(a, e):
    if e < 0:
        return inv(pw(a, -e))
    r = 1
    while e:
        if e & 1:
            r = mul(r, a)
        a = mul(a, a)
        e >>= 1
    return r


def val(a):
    return (a & -a).bit_length() - 1 if a else None


def v2(a):
    return (a & -a).bit_length() - 1


U = 0b11
X = pw(U, 2)
XI = inv(X)


def box_w(j):
    s, t = 0, pw(XI, 2 * j)
    for _ in range(4 * j + 1):
        s ^= t
        t = mul(t, X)
    return s


def vand_w(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = mul(p, a ^ b)
    return p


def roots(r, Q):
    return [4 * Q + 1, 4 * Q + 1] + [t for c in r for t in (4 * c + 2, 4 * c + 2 + 8 * Q, -4 * c, -4 * c + 8 * Q)]


# (1) exact form, (2) poles
for m, sample in ((4, None), (5, 40)):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    BW = [box_w(j) for j in range(M2)]
    confs = [r for r in itertools.combinations(range(M2), 3) if r[0] == 0 and len({c % P for c in r}) == 3]
    if sample:
        confs = random.Random(192).sample(confs, sample)
    npairs = 0
    for r in confs:
        ms = roots(r, Q)
        ps = [p for p in range(P) if p not in {c % P for c in r}]
        side = {}
        for p in ps:
            ph = vand_w([BW[c] for c in r] + [BW[p], BW[p + P]])
            prod = 1
            for mi in ms:
                prod = mul(prod, 1 ^ pw(U, 4 * p + mi))
            side[p] = (mul(ph, pw(U, 28 * p)), prod)
            for mi in ms:                                                           # (2) polar parts
                e = 4 * p + mi
                one_plus = 1 ^ pw(U, e)
                k = val(one_plus)
                if e % 2:
                    want = 1
                elif e % 4 == 2:
                    want = 2
                else:
                    c = [c for c in r if (-4 * c) % (8 * Q) == mi % (8 * Q)][0]
                    want = 4 * (1 << v2((p - c) % P))
                assert k == want
                unit_inv = inv(one_plus >> k)                                       # 1/(1+u^e) = w^-k * unit_inv
                assert unit_inv & ((1 << k) - 1) == 1                               # polar part is exactly w^-k
        for p, q in itertools.combinations(ps, 2):
            assert mul(side[p][0], side[q][1]) == mul(side[q][0], side[p][1])
            npairs += 1
    print(f"(1),(2) level {4 << m}: exact form on {npairs} class pairs of {len(confs)} configurations; polar parts w^-1, w^-2, w^-4cl exact")

# (3), (4) in the T-model (o026mv arithmetic)
W = 1 << 9
TL = 8
_TS = str.maketrans({'0': '0' * TL, '1': '0' * (TL - 1) + '1'})


def clmul(a, b, w=W):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_TS), 2) * int(bin(b)[2:].translate(_TS), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % TL) + s
    return int(s[TL - 1::TL], 2) & ((1 << w) - 1)


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


_B = {}


def box(j):
    w = 4 * j + 1
    if w not in _B:
        s = 1
        for i in range(1, (w - 1) // 2 + 1):
            s ^= dickson(i)
        _B[w] = s
    return _B[w]


def vand(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = clmul(p, a ^ b)
    return p


for m, want_i, want_ii in ((4, None, 0), (5, {1: 3840, 2: 996, 3: 84}, 96)):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    got, n_ii = {}, 0
    for r in itertools.combinations(range(M2), 3):
        if r[0] != 0:
            break
        cls = {c % P for c in r}
        if len(cls) < 3:
            continue
        phi = {x: vand([box(j) for j in list(r) + [x, x + P]]) for x in range(P) if x not in cls}
        for k in range(1, m):
            for D in itertools.combinations(range(m - 1), k):
                S = 1 << D[0]
                for x0 in phi:
                    if any(x0 >> s & 1 for s in D):
                        continue
                    C = [x0 ^ sum(1 << D[i] for i in range(k) if mk >> i & 1) for mk in range(1 << k)]
                    if any(x not in phi for x in C):
                        continue
                    e = val(phi[x0])
                    if any(val(phi[x]) != e for x in C):
                        continue
                    fs = [val(phi[x0] ^ phi[x0 ^ (1 << s)]) - e for s in D]
                    cl = [1 << v2((x0 - c) % P) for c in r]
                    if max(cl) < S:                                                 # regime (i)
                        mids = cl.count(S // 2)
                        if mids % 2 == 0:
                            pred = S
                        else:
                            odd = [c for c in set(cl) if c != S // 2 and cl.count(c) % 2]
                            pred = 2 * S - max([2] + [4 * c for c in odd]) // 2
                        assert fs[0] == pred and all(fs[i] == 1 << D[i] for i in range(1, k))
                        tot = 0
                        for x in C:
                            tot ^= phi[x]
                        assert val(tot) - e == sum(fs)
                        if k == 2:
                            num = clmul(phi[C[3]], phi[C[0]]) ^ clmul(phi[C[1]], phi[C[2]])
                            kk = val(num) - 2 * e
                            S2 = 1 << D[1]
                            assert (kk == 2 * S2) if mids % 2 else (kk > 2 * S2)
                        got[k] = got.get(k, 0) + 1
                    elif k == 2:                                                    # regime (ii) squares
                        S2 = 1 << D[1]
                        num = clmul(phi[C[3]], phi[C[0]]) ^ clmul(phi[C[1]], phi[C[2]])
                        assert val(num) - 2 * e >= 2 * S2 and sum(fs) <= 2 * S2 - 1
                        tot = phi[C[0]] ^ phi[C[1]] ^ phi[C[2]] ^ phi[C[3]]
                        assert val(tot) - e == sum(fs)
                        n_ii += 1
    if want_i:
        assert got == want_i
    assert n_ii == want_ii
    print(f"(3) level {4 << m}: regime-(i) cubes {got}: increment poles, f = S above the lowest digit, cube law, ord(K-1) vs 2S' exact; "
          f"(4) regime-(ii) squares {n_ii}: ord(K-1) >= 2S', f_s + f_t <= 2S' - 1")
