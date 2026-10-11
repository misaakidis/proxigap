"""o026nc -- the dipole lemma: in a tied cube whose smallest move exchanges the closeness of two singles, the two roots cancel in every
mixed difference, so the cube law holds for every tied cube of one-pair openings (framework section 193).

Conventions of o026nb: F_2((w)), u = 1 + w, ord_w = ticks = 4 ord_T; one-pair opening phi_r(p) = C u^{-28p} prod (1 + u^{4p + m_i}); the root
of the single c at base x0 is Y_c = u^{4(x0 - c)}; a move by S classes is Z = u^{4S} = 1 + a, ord a = alpha = 4S; the larger move has
b, beta = 4S'.  For one linear factor K - 1 = Y a b / ((1 + Y Z_a)(1 + Y Z_b)) exactly (kappa_Y).

Claims.
  (1) [P] classification.  Along a tied edge (move S) exactly two singles change closeness, exchanging S and one D' > S (a balance of powers
          of two); the third single stays below S.  Hence every tied cube x0 + span{2^s : s in D} is
            regime (i): every single closer than the smallest move (section 192), or
            regime (ii): one swapped dipole c, c' on the smallest move, cl(x0, c) = cl(x0 + S, c') = S, cl(x0, c') = cl(x0 + S, c) = D',
                         and D' below every larger move (c' alone changing along a larger move would break the tie).
          [T] every tied cube through 0 at 64 and 128 is one of the two.
  (2) [P] the dipole cancellation.  Both x0 + S - c and x0 - c' have 2-adic valuation exactly log D', so S + c' - c = 0 mod 2D' and
              ord(Y_c Z_a + Y_c') >= 8D',   ord(Y_c + Y_c') = 4S,   ord(Y_c + Y_c' Z_a) >= 8S,
          and kappa_c + kappa_c' = b (A + A') / (A A') + b (Y_c + Y_c') / (Y_c Y_c' a) + ... (A = 1 + Y_c Z_a, A' = 1 + Y_c') has order >= beta,
          while each term alone has order beta - 4D'.  So ord(K - 1) >= 2 beta = 2S' T-units on every regime-(ii) square, as for regime (i).
          For cubes, K over {s} + T' is K_{T'} of the s-ratio, a product of two near-cancelling root pairs (distances 4D' and alpha,
          separations >= 8D' and >= 8S), so ord(K_T - 1) >= sum_{T'} beta - (|T'| - 1) 4D', enough for section 188 claim 2.
          [T] the three valuations and ord(kappa_c + kappa_c') >= beta on every regime-(ii) square at 128.
  (3) [P] the increments in regime (ii): the dipole edge costs 2S - 1 if the third single is a midpoint (cl = S/2), else S; the next digit costs
          2S' - 2S if D' = S'/2 (the far single is then its midpoint), else S'; every further digit costs its move.  So f_s + f_t <= 2S' - 1 and
          the square margin is >= 1.  [T] all regime-(ii) cubes through 0 at 128 (312 edges, 96 squares) asserted with the cube law; at 256
          (scratch regime2.py) 2904 edges, 2016 squares, 384 three-cubes, all exact.
  Consequence: with section 192, the cube law is a theorem for every tied cube of one-pair openings (the near-pair corrections, n/2 deep, by
  the routine bound sketched in section 192).
Runtime: about 2 seconds.
"""
import itertools

# ---------- T-model (o026mv arithmetic) ----------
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


def val(a):
    return (a & -a).bit_length() - 1 if a else None


def v2(a):
    return (a & -a).bit_length() - 1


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


# ---------- F_2[[w]] (o026nb arithmetic) ----------
PREC = 700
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


def vinf(a):
    """valuation, with an exact zero (to the working precision) counted as infinite."""
    return val(a) if a else 10 ** 9


def div_val(num, den):
    """valuation of num/den for den with known valuation (num, den power series)."""
    return val(num) - val(den)


U = 0b11

for m, want_ii in ((4, {}), (5, {1: 312, 2: 96})):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    got_i, got_ii = {}, {}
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
                    cl0 = [1 << v2((x0 - c) % P) for c in r]
                    if max(cl0) < S:
                        got_i[k] = got_i.get(k, 0) + 1
                        continue
                    # (1) classification
                    cl1 = [1 << v2((x0 + S - c) % P) for c in r]
                    ch = [i for i in range(3) if cl0[i] != cl1[i]]
                    assert len(ch) == 2 and sorted(cl0[i] for i in ch) == sorted(cl1[i] for i in ch)
                    i_c = [i for i in ch if cl0[i] == S][0]
                    i_cp = [i for i in ch if i != i_c][0]
                    Dp = cl0[i_cp]
                    E = [i for i in range(3) if i not in ch][0]
                    assert Dp > S and cl0[E] < S and all(Dp < (1 << t) for t in D[1:])
                    # (3) increments and the cube law
                    fs = [val(phi[x0] ^ phi[x0 ^ (1 << s)]) - e for s in D]
                    assert fs[0] == (2 * S - 1 if cl0[E] == S // 2 else S)
                    if k >= 2:
                        S2 = 1 << D[1]
                        assert fs[1] == (2 * S2 - 2 * S if Dp == S2 // 2 else S2)
                        assert all(fs[i] == 1 << D[i] for i in range(2, k))
                    tot = 0
                    for x in C:
                        tot ^= phi[x]
                    assert val(tot) - e == sum(fs)
                    if k == 2:
                        num = clmul(phi[C[3]], phi[C[0]]) ^ clmul(phi[C[1]], phi[C[2]])
                        assert val(num) - 2 * e >= 2 * S2 and sum(fs) <= 2 * S2 - 1
                        # (2) the dipole valuations and the cancellation, in F_2[[w]]
                        c, cp = r[i_c], r[i_cp]
                        Y, Yp = pw(U, 4 * (x0 - c)), pw(U, 4 * (x0 - cp))
                        Za, Zb = pw(U, 4 * S), pw(U, 4 * S2)
                        a, b = Za ^ 1, Zb ^ 1
                        assert vinf(mul(Y, Za) ^ Yp) >= 8 * Dp and val(Y ^ Yp) == 4 * S and vinf(Y ^ mul(Yp, Za)) >= 8 * S

                        def kappa_parts(Yk):
                            return mul(mul(Yk, a), b), mul(1 ^ mul(Yk, Za), 1 ^ mul(Yk, Zb))
                        n1, d1 = kappa_parts(Y)
                        n2, d2 = kappa_parts(Yp)
                        assert div_val(n1, d1) == 4 * S2 - 4 * Dp == div_val(n2, d2)
                        s_num = mul(n1, d2) ^ mul(n2, d1)              # kappa_c + kappa_c' = s_num / (d1 d2)
                        assert vinf(s_num) - val(d1) - val(d2) >= 4 * S2
                    got_ii[k] = got_ii.get(k, 0) + 1
    if want_ii:
        assert got_ii == want_ii
    print(f"level {4 << m}: tied cubes regime (i) {got_i}, regime (ii) {got_ii}: classification, dipole valuations and cancellation, "
          f"increments, cube law, ord(K-1) >= 2S' and f_s + f_t <= 2S' - 1")
