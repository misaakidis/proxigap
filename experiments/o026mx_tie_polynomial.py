"""o026mx -- the tie polynomial: an even tie of openings is resolved by the (1 + z)-adic order k of its generating polynomial over F_2,
the binary digits of k (Lucas) are the moves of the cube along which the tied openings are differenced, and with the cube law of section
188 the orientation-free tie depth is below n for every N (framework note section 190).

Conventions of o026mf / o026mu: level n, clock 2n, a pair {a, a + n/2} at position t = (a - 1)/4 in Z/(n/8), singles r, minimal openings
r + P (one pair, three singles), tie set T = the positions of the cheapest openings, e_open their energy, skeleton = v(S1) - 20 - E_min,
tau = skeleton - (e_open - E_min) the orientation-free tie depth.  A move by 2^s positions is a rotation of the pair by 4 * 2^s clock
steps, of depth 2^(s+2) ticks.

Claims.
  (1) [P] Algebra.  In F_2[z]/(z^M - 1) = F_2[z]/(1 + z)^M (M = n/8 a power of two), T(z) = sum_(t in T) z^t = (1 + z)^k U(z) with U(1) = 1,
      k = ord_(1+z) T, and (1 + z)^k = prod_(s in bits k) (1 + z^(2^s)) (Lucas).  So for any function phi of the position, modulo 2,
          sum_(t in T) phi(t) = sum_t U_t (Delta_(2^s_1) ... Delta_(2^s_j) phi)(t),   Delta_d phi(t) = phi(t + d) + phi(t),  j = popcount(k):
      an odd number of j-th differences along the moves 2^(s_i).  k = 0 (|T| odd) is the parity law; in the true model the identity holds
      modulo one turn (2 = 0 costs depth n).  Checked: the factorisation on random sets and Lucas; with phi(t) the true five-point cosine
      Vandermonde of the opening, the identity is exact on a named tie (T is a 1-cube) and holds with defect exactly 2 phi(2), one turn
      deeper, on the non-cube T = {0, 1, 3, 4} = (1 + z)^2 (1 + z + z^2).
  (2) [T] The order decides the scale.  Seven points at 128, every even tie with three singles (section 131 census, scratch tiepoly.py):
      k = 2 (move 8): tau = 12 on all 768; k = 4 (move 16): tau in {16, 28}; k = 8 (move 32): tau in {32, 48, 60}; that is, move or
      2 move - 4 or in between, the landings S, 2S - 1, 2S - 2d1 of sections 164, 172 in ticks.  Eleven points at 64, the four-way tie of
      pairs 1, 9, 17, 25: k = 6, moves 8 and 16, tau = 28 = 12 + 16, the cube law of section 188.  (Nine points at 64 with k = 4 also
      show tau = 8, where the third opening is cheaper than the tie's landing and takes over.)  Named rows re-checked.
  (3) [D] for tied cubes / [X] as stated for every tie set (section 190 addendum).  Given the cube law of section 188 (a tied cube sums at
      the sum of its one-step increments, each at most 2 move - 4), a tie set that is a tied cube has tau <= sum_(s in bits k)
      (2^(s+3) - 4) < 8k <= n - 8 for one-pair openings, whatever N and p.  For an arbitrary tie set the inference from claim 1 fails: the
      expansion uses phantom corners outside T, and cube sums of equal cost at different base points can cancel; the general bound is
      [C].
  (4) [D] With section 182 (the survivors are P_X mod (1 + t)^m) the combinatorial skeleton of the core statement is read from
      (1 + t)-adic expansions over F_2: the survivors from the reduction of the configuration, the lead of a tie from the order of the tie set.
  (5) [T] / [P] given digit-multiplicativity: general tie sets inside a tied ball.  Group the positions of equal opening order by their
      closeness profile to the singles; positions agreeing beyond the largest closeness form a ball (a coset of 2^s0 Z) in which every
      position is tied, phantoms included.  On such a ball the cube law at every base makes phi multiplicative over the binary digits of the
      offset, phi(y0 + sum_(s in S) 2^s) = phi(y0) prod_(s in S) (1 + mu_s) up to deeper terms, so for any T inside the ball
          sum_(y in T) phi(y) = phi(y0) sum_S m_S(T - y0) prod_(s in S) mu_s,   m_S = #{y : offset digits contain S} mod 2,
      and the tie lands at e + min{sum_(s in S) f_s : m_S odd} when that minimum is unique (f_s = v(mu_s), read from single moves).
      Exact on 960 random tie sets in tied balls at 256 and 512 (scratch ballties.py), all with a unique minimum; re-checked here on
      random sets at 256.  So caveat (i) of the section 190 addendum (phantom corners) is void inside a ball; what remains open is a tie
      spread over balls of different closeness profiles (the swapped, dipole regime).
  (6) [T] / [P] given the cube law (sections 188, 192, 193): every tie set of one-pair openings.  Every level set of the opening energy is
      one tied ball or two balls of equal radius that are translates by a dipole move d below the balls' digits (all two-profile level
      sets of 600 random triples of singles at 256 and 512, scratch zstruct3.py; the two balls are the two closeness profiles that swap
      S <-> D' along d, proxigap-0f's classification).  With the extended digit system {d} + {2^s : s >= k} the opening function is
      multiplicative on the union (the dipole cube law of section 193), so the moment formula of claim 5 holds for every tie set of
      one-pair openings: exact on 3,720 random tie sets spread over two balls at 256 and 512 (scratch crossties.py), all with a unique
      cheapest odd moment.  Re-checked here on the level sets of random triples at 256.
Runtime: about 5 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026mf_opening_parity import skeleton, energy  # noqa: E402


def polymul2(a, b, M):
    out = [0] * M
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[(i + j) % M] ^= 1
    return out


def order_and_unit(ts, M):
    """k = ord_(1+z) T and U with T = (1+z)^k U in F_2[z]/(z^M - 1)."""
    poly = [0] * M
    for t in ts:
        poly[t % M] ^= 1
    k = 0
    while sum(poly) % 2 == 0:
        acc, q = 0, []
        for c in poly:
            acc ^= c
            q.append(acc)
        poly, k = q, k + 1
    return k, poly


def tie(cs, n):
    S = set(cs)
    P = [c for c in cs if c < n // 2 and c + n // 2 in S]
    sing = [c for c in cs if c not in P and c - n // 2 not in P]
    ops = {a: energy(sing + [a, a + n // 2], n) for a in P}
    m = min(ops.values())
    return sing, [a for a in P if ops[a] == m], m


if __name__ == "__main__":
    t0 = time.time()
    # (1) algebra: T = (1+z)^k U, U(1) = 1, Lucas
    random.seed(1)
    for M in (8, 16, 32):
        one_z = [1, 1] + [0] * (M - 2)
        for _ in range(200):
            ts = random.sample(range(M), random.randrange(1, M))
            k, U = order_and_unit(ts, M)
            T = [0] * M
            for t in ts:
                T[t] ^= 1
            back = U
            for _ in range(k):
                back = polymul2(back, one_z, M)
            assert back == T and sum(U) % 2 == 1
            luc = [1] + [0] * (M - 1)
            for s in range(k.bit_length()):
                if k >> s & 1:
                    luc = polymul2(luc, [1] + [0] * (2 ** s - 1) + [1] + [0] * (M - 2 ** s - 1), M)
            pk = [1] + [0] * (M - 1)
            for _ in range(k):
                pk = polymul2(pk, one_z, M)
            assert luc == pk
    print(f"(1) T = (1+z)^k U with U(1) = 1 and Lucas on 600 random sets [{time.time() - t0:.0f} s]")
    # (1) the identity modulo one turn on a named tie, phi = the true five-point cosine Vandermonde of the opening
    n = 128
    C = Cyc(n)
    cs = [1, 5, 25, 37, 53, 69, 101]
    sing, T, m = tie(cs, n)
    M = n // 8

    def phi(t):
        a = 4 * (t % M) + 1
        pts = sing + [a, a + n // 2]
        eta = [C.add(C.mono(x), C.mono(-x)) for x in pts]
        vd = C.mono(0)
        for i, j in itertools.combinations(range(5), 2):
            vd = C.mul(vd, C.sub(eta[i], eta[j]))
        return vd
    ts = [(a - 1) // 4 for a in T]
    k, U = order_and_unit(ts, M)
    lhs = [0] * n
    for t in ts:
        lhs = C.add(lhs, phi(t))
    moves = [2 ** s for s in range(k.bit_length()) if k >> s & 1]
    rhs = [0] * n
    for t in range(M):
        if U[t]:
            for eps in itertools.product((0, 1), repeat=len(moves)):
                rhs = C.add(rhs, phi(t + sum(e * d for e, d in zip(eps, moves))))
    assert lhs == rhs                                                   # T is itself a cube here: the identity is exact
    print(f"    {cs}: T at positions {ts}, k = {k}, U = z^t0: the tie is exactly a {len(moves)}-cube [{time.time() - t0:.0f} s]")
    # a set that is not a cube: T = {0, 1, 3, 4} = (1+z)^2 (1 + z + z^2); the identity holds modulo one turn, the defect being 2 phi(2)
    ts = [0, 1, 3, 4]
    k, U = order_and_unit(ts, M)
    assert k == 2 and [t for t in range(M) if U[t]] == [0, 1, 2]
    lhs = [0] * n
    for t in ts:
        lhs = C.add(lhs, phi(t))
    rhs = [0] * n
    for t in (0, 1, 2):
        rhs = C.add(rhs, C.add(phi(t), phi(t + 2)))
    assert C.sub(rhs, lhs) == C.scal(2, phi(2)) and C.val(C.sub(rhs, lhs)) == C.val(phi(2)) + n
    print(f"    T = {{0, 1, 3, 4}}: k = 2, U = 1 + z + z^2; sum over T = sum_t U_t Delta_2 phi(t) - 2 phi(2), one turn deeper [{time.time() - t0:.0f} s]")
    # (2) named rows: tau against the moves of k
    rows = ((128, [1, 5, 9, 25, 61, 69, 125], 2, 12), (128, [1, 5, 25, 53, 69, 113, 117], 4, 16), (128, [1, 5, 9, 25, 73, 89, 125], 4, 28),
            (128, [1, 5, 25, 33, 65, 97, 125], 8, 32), (128, [1, 5, 25, 33, 65, 97, 113], 8, 48), (128, [1, 5, 25, 37, 53, 69, 101], 8, 60),
            (64, [1, 5, 9, 13, 17, 21, 25, 33, 41, 49, 57], 6, 28))
    CS = {128: C, 64: Cyc(64)}
    for n, cs, k_want, tau_want in rows:
        sing, T, m = tie(cs, n)
        k, _ = order_and_unit([(a - 1) // 4 for a in T], n // 8)
        E = min(energy(B, n) for B in itertools.combinations(cs, 5))
        tau = skeleton(CS[n], cs) - (m - E)
        mv = [2 ** (s + 2) for s in range(k.bit_length()) if k >> s & 1]
        assert (k, tau) == (k_want, tau_want) and tau <= sum(2 * d - 4 for d in mv) < 8 * k <= n - 8, (cs, k, tau)
        print(f"    n = {n}, {cs}: {len(T)} tied openings, k = {k}, moves {mv}, tau = {tau} <= {sum(2 * d - 4 for d in mv)} [{time.time() - t0:.0f} s]")
    print(f"(2) the order of the tie polynomial sets the scale of the tie [{time.time() - t0:.0f} s]")
    # (5) the moment formula inside a tied ball, random tie sets at 256
    from o026na_square_wave_sampling import opening_function
    n = 256
    C256 = Cyc(n)
    M = n // 8
    random.seed(17)
    cls = [c for c in range(1, n, 4) if c < n // 2]
    checked = 0
    for _ in range(3):
        r = [c + (n // 2) * random.randrange(2) for c in random.sample(cls, 3)]
        phi = opening_function(C256, n, r)
        vals = {y: phi(y) for y in range(M)}
        dep = {y: (C256.val(v) if any(v) else 10 ** 9) for y, v in vals.items()}
        e = min(dep.values())
        y0 = min(y for y in dep if dep[y] == e)
        digs = [s for s in range(M.bit_length() - 1) if dep[(y0 + 2 ** s) % M] == e]
        offs = {}
        for k in range(len(digs) + 1):
            for S in itertools.combinations(digs, k):
                offs[(y0 + sum(2 ** s for s in S)) % M] = sum(2 ** s for s in S)
        assert all(dep[y] == e for y in offs)                          # the ball is fully tied
        cost = {s: C256.val(C256.sub(vals[(y0 + 2 ** s) % M], vals[y0])) - e for s in digs}
        for _ in range(20):
            T = random.sample(sorted(offs), random.randrange(2, len(offs) + 1))
            cands = [sum(cost[s] for s in S) for k in range(len(digs) + 1) for S in itertools.combinations(digs, k)
                     if sum(1 for y in T if all(offs[y] >> s & 1 for s in S)) % 2]
            tot = [0] * n
            for y in T:
                tot = C256.add(tot, vals[y])
            assert cands.count(min(cands)) == 1 and C256.val(tot) - e == min(cands), (r, T)
            checked += 1
        print(f"    n = 256, r = {r}: ball of {len(offs)} tied positions, digit costs {cost}; 20 random tie sets land at the cheapest odd moment [{time.time() - t0:.0f} s]")
    print(f"(5) the moment formula inside a tied ball on {checked} random tie sets [{time.time() - t0:.0f} s]")
    # (6) level sets are one ball or two dipole-translate balls; the moment formula across them
    from collections import defaultdict
    import functools
    v2 = lambda x: (x & -x).bit_length() - 1
    random.seed(31)
    checked, levels_seen = 0, 0
    while checked < 120:
        r = [c + (n // 2) * random.randrange(2) for c in random.sample(cls, 3)]
        rc = {c % (n // 2) for c in r}
        E = {y: energy(r + [4 * y + 1, 4 * y + 1 + n // 2], n) for y in range(M) if (4 * y + 1) % (n // 2) not in rc}
        lev = defaultdict(list)
        for y, ee in E.items():
            lev[ee].append(y)
        twos = []
        for ee, Z in lev.items():
            prof = defaultdict(list)
            for y in Z:
                prof[tuple(2 ** v2((4 * y + 1 - c) % (2 * n)) for c in r)].append(y)
            assert len(prof) <= 2
            Ps = [sorted(P) for P in prof.values()]
            ks = []
            for P in Ps:
                g = functools.reduce(lambda u, w: u | w, [(y - P[0]) % M for y in P], 0)
                ks.append(v2(g) if g else M.bit_length() - 1)
                assert all(((P[0] + j * 2 ** ks[-1]) % M) in P for j in range(M // 2 ** ks[-1]))   # each profile class is a ball
            levels_seen += 1
            if len(Ps) == 2:
                assert ks[0] == ks[1]
                d = next(dd for dd in range(1, 2 ** ks[0]) if (Ps[0][0] + dd) % M in Ps[1])
                assert sorted((y + d) % M for y in Ps[0]) == Ps[1]                             # translates by a dipole move below the digits
                twos.append((Ps[0], Ps[1], ks[0], d))
        if not twos:
            continue
        phi = opening_function(C256, n, r)
        for P1, P2, k, d in twos[:1]:
            y0 = P1[0]
            coord = {(y0 + eps * d + j * 2 ** k) % M: (eps, j * 2 ** k) for eps in (0, 1) for j in range(len(P1))}
            vals = {y: phi(y) for y in coord}
            e0 = C256.val(vals[y0])
            cost = {"d": C256.val(C256.sub(vals[(y0 + d) % M], vals[y0])) - e0}
            if len(P1) > 1:
                for s in range(k, M.bit_length() - 1):
                    cost[s] = C256.val(C256.sub(vals[(y0 + 2 ** s) % M], vals[y0])) - e0
            keys = list(cost)
            for _ in range(30):
                T = random.sample(sorted(coord), random.randrange(2, len(coord) + 1))
                cands = [sum(cost[s] for s in S) for kk in range(len(keys) + 1) for S in itertools.combinations(keys, kk)
                         if sum(1 for y in T if all((coord[y][0] == 1) if s == "d" else (coord[y][1] >> s & 1) for s in S)) % 2]
                tot = [0] * n
                for y in T:
                    tot = C256.add(tot, vals[y])
                assert cands.count(min(cands)) == 1 and C256.val(tot) - e0 == min(cands), (r, T)
                checked += 1
    print(f"(6) {levels_seen} level sets: one ball or two dipole-translate balls; the moment formula across two balls on {checked} random tie sets [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
