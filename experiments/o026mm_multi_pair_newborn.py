"""o026mm -- the multi-pair newborn step for every N, uniform in N: the gap after deleting p antipodal pairs is at most 5n/4 - 64 for
every p, sharp from p >= 1, 2, 3, 4 at n = 64, 128, 256, >= 512; the floor energy is fold-invariant, so the gaps of a whole fold chain
telescope to e(survivors) - E_min(X); and the survivors are the odd classes of X, the support of sum_x t^x mod (1 + t)^m over F_2
(framework note section 182).

Conventions of o026gi / o026lp: level m, clock 2m, chiral exponents (= 1 mod 4), no two opposite (difference m mod 2m), chord energy
2^v2(difference mod 2m), floor = 4N + m + E_min, excess = v(G) - floor.  A quarter-turn pair at level n (difference n/2 mod n) is an antipodal
pair of the fold X^2 (the exponents read mod n at level n/2).

Claims.
  (1) [P] Energy range.  Write e(B) = 40 + sum_{i >= 1} 2^(i+1) sum_u C(b_u, 2), with b_u the number of points of B in the class u mod 2^(i+2)
          (a chord meeting at depth j costs 4 + 4 + 8 + ... + 2^(j+1) = 2^(j+2)).  For five points at level m >= 32 with no two opposite,
          64 <= e(B) <= 5m/2.  Maximum: no opposites means b_u <= 1 mod m, so b_u <= 2 mod m/2, <= 4 mod m/4, <= 8 mod m/8, and the best
          is all five in one class mod m/8 (a ball of 16 classes), split 4 + 1 mod m/4 and 2 + 2 mod m/2.  Minimum: a 3 + 2 split mod 8, one double mod 16, all distinct
          mod 32; e(B) = 64 iff B covers the four classes mod 16 and is distinct mod 32.  Checked exhaustively at levels 32 and 64 (and at 128,
          scratch multipair.py, 90 s).
  (2) [P] Multi-pair newborn.  If X has p >= 1 quarter-turn pairs at level n and r = N - 2p >= 5 other points, then section 116 applied p times
          gives G_(n/2)(X^2) = (-1)^p prod_j (2 - eta_j^2)^2 G_r(rest^2), each hole of depth 8 = 4 + 4, so exactly
              excess_(n/2)(X^2) = gap + excess_(n/2)(rest^2),   gap = E_min(rest^2) - E_min(X^2),   0 <= gap <= 5n/4 - 64,
          by (1) at the fold level, since rest^2 has no antipodal pair.  The bound depends on neither p nor N.  Checked exactly: the
          factorisation of an eleven-point, three-pair fold at level 128.
  (3) [P] Sharpness.  gap = 5n/4 - 64 iff rest is five points forming the maximal cluster and X^2 has a 64-committee.  A 64-committee takes at
          most one point of each pair (the two agree mod 32) and the cluster supplies 3, 2, 1, 1 classes mod 16 at n = 64, 128, 256, >= 512
          (at most one point at n >= 512, where the cluster agrees mod 32), so it needs p >= p_min(n) = 1, 2, 3, 4 pairs, and p_min suffices.
          Rows with N = 7, 9, 11, 13 at n = 64, 128, 256, 512 have gap 16, 96, 256, 576 = 5n/4 - 64; in the true model the fold-level excess
          equals the gap on all four; on lifts to the original level the excess is 16 (n = 64), 96, 240, 496 (the octave transfer
          loses 0, 0, 16, 80 here, in the safe direction).  Necessity checked exhaustively over all maximal clusters at n = 128 (p = 1)
          and n = 256 (p = 2).
  (4) [P] Telescoping.  E_min is fold-invariant: without opposite points every chord has v2 < log2(clock), so reading the exponents mod
          the next power of two keeps every chord energy.  Along a fold chain E_min therefore changes only at newborns, by the gap, and
              sum of the gaps = E_min(end) - E_min(X) <= 5 n_last / 4 - 64,
          with n_last the level of the last newborn (the end is sibling-free there).  This replaces the geometric series of section 166
          (sum < 5n/2) by 5n/4 - 64.
  (5) [P] Parity survivors.  After the folds down to level m the surviving points are, as classes mod m, exactly the classes holding an odd
          number of points of X: the support of P_X(t) = sum_x t^x reduced mod t^m - 1 = (1 + t)^m over F_2.  The weights w(m) of these
          reductions are odd and non-increasing; the chain is a plain fold where w stays, a newborn where it drops and stays >= 5, a five-point
          end where it reaches 5, and a seed where it jumps from >= 7 to <= 3.  Checked on random chains (N = 9, 11, 13 at 128 and 256).
  (6) [M] Survivor depth.  For chains that reach five points, excess(X) = e(S_5) - E_min(X) - loss with loss in {0, 8, 16, ...} >= 0, where
          S_5 is the five-point survivor set: v(G(X)) <= 4N + n + e(S_5), with loss 0 on 1106 and 8 on 6 of 1112 random five-ending chains
          (N = 7..13 at n = 128, 256, 512; scratch survivors_big.py), loss 0 on the 40 rows here, and the losses of claim 3.  The loss is
          the octave transfer of the newborn folds.
  (7) [T] / [M] The quarter-turn factor and the five-point expansion.  Section 116's antipodal factor is -eta(x^2)^2, since 2 - eta(x)^2 =
          -eta(x^2).  Its level-n analogue: a quarter-turn pair {x, ix} contributes eta(x^4) = x^4 + x^-4 (depth 8) to leading order,
              G(X) = eps prod_j eta(x_j^4) G(rest) + E,   eps in mu_8,
          and under the fold eta(x^4)^2 is the antipodal factor eta(y^2)^2 of y = x^2.  Newborns [M]: E is deeper on all 383 loss-free rows
          of 390 random ones (p = 1, 2, 3 at 64, 128, 256; scratch qturn2.py); a loss occurs only when a non-split committee containing a whole
          pair (an opening) is cheaper than the survivors, and on 500 rows at 128 (qturn3.py) it equals the energy difference when the cheapest
          openings are odd in number (6 of 6) and lies between 0 and it when they are even (11 rows).  Seeds [M]: G(rest) = 0, and
              G(S) = eps sum_{|I| = i0} eps_I prod_(j not in I) eta(x_j^4) G_5(r + P_I) + R,   eps in mu_8, eps_I in mu_4,
          with R deeper than G(S) on 131 of 135 random seeds (seven and nine points at 64 and 128; scratch seedfive.py), including rows where
          the five-point terms cancel each other by up to 64; the 4 exceptions are deep even ties (24, 48, 48, 88) that no root-of-unity
          combination reaches (seedfive2.py), where the mixed terms set the depth.  Named rows re-checked.
Runtime: about 50 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
CS = {}


def cyc(m):
    if m not in CS:
        CS[m] = Cyc(m)
    return CS[m]


def energy(S, clock):
    return sum(2 ** v2((a - b) % clock) for a, b in itertools.combinations(S, 2))


def emin(ks, m):
    return min(energy(T, 2 * m) for T in itertools.combinations(ks, 5))


def excess(ks, m):
    C = cyc(m)
    g = C.G([k % (2 * m) for k in ks])
    return None if not any(g) else C.val(g) - (4 * len(ks) + m + emin(ks, m))


def tree_energy(B, clock):
    e = 40
    i = 1
    while 2 ** (i + 2) <= clock:
        cnt = {}
        for x in B:
            cnt[x % 2 ** (i + 2)] = cnt.get(x % 2 ** (i + 2), 0) + 1
        e += 2 ** (i + 1) * sum(k * (k - 1) // 2 for k in cnt.values())
        i += 1
    return e


def odd_classes(X, m):
    cnt = {}
    for x in X:
        cnt[x % m] = cnt.get(x % m, 0) + 1
    return sorted(c for c, k in cnt.items() if k % 2)


def chain(X, n):
    """Peel the antipodal pairs fold by fold: (kind, level, survivors, gaps)."""
    S, m, gaps = list(X), n, []
    while True:
        if len(S) == 5:
            return "five", m, S, gaps
        f = [x % m for x in S]
        paired = {x for x in f if (x + m // 2) % m in f}
        rest = [x for x in f if x not in paired]
        if len(rest) <= 3:
            return "seed", m, S, gaps
        if paired:
            gaps.append(emin(rest, m // 2) - emin(f, m // 2))
        S, m = rest, m // 2


def has_64_committee(pts):
    return any(len({x % 16 for x in T}) == 4 and len({x % 32 for x in T}) == 5 for T in itertools.combinations(pts, 5))


if __name__ == "__main__":
    t0 = time.time()
    # (1) energy range, exhaustively at levels 32 and 64
    for m in (32, 64):
        clock = 2 * m
        cls = list(range(1, clock, 4))
        mx, mn = 0, 10 ** 9
        for B in itertools.combinations(cls, 5):
            e = energy(B, clock)
            assert e == tree_energy(B, clock)
            assert (e == 64) == (len({x % 16 for x in B}) == 4 and len({x % 32 for x in B}) == 5)
            mn = min(mn, e)
            if not any((a - b) % clock == m for a, b in itertools.combinations(B, 2)):
                mx = max(mx, e)
        assert (mn, mx) == (64, 5 * m // 2)
        print(f"(1) level {m}: five points without opposites have energy in [{mn}, {mx}] = [64, 5m/2] [{time.time() - t0:.0f} s]")
    # (2) factorisation of an eleven-point, three-pair fold at level 128
    rest, pp = [1, 65, 33, 97, 17], [9, 137, 5, 133, 13, 141]
    C = cyc(128)
    g = C.G(rest + pp)
    rhs = C.G(rest)
    for y in pp[::2]:
        e_ = C.add(C.mono(y), C.mono(-y))
        h = C.sub(C.scal(2, C.mono(0)), C.mul(e_, e_))
        rhs = C.scal(-1, C.mul(C.mul(h, h), rhs))
    assert g == rhs and any(g)
    print(f"(2) G_128(X^2) = (-1)^3 prod (2 - eta_j^2)^2 G_5(rest^2) for three pairs [{time.time() - t0:.0f} s]")
    # (3) sharp rows at 64, 128, 256, 512 and their true-model excess
    rows = ((64, [1, 17, 9, 25, 5], [13, 45], 16),
            (128, [1, 33, 17, 49, 9], [5, 69, 13, 77], 96),
            (256, [1, 65, 33, 97, 17], [9, 137, 5, 133, 13, 141], 240),
            (512, [1, 129, 65, 193, 33], [17, 273, 9, 265, 5, 261, 13, 269], 496))
    for n, rest, pp, ex_orig in rows:
        f = rest + pp
        gap = emin(rest, n // 2) - emin(f, n // 2)
        assert gap == 5 * n // 4 - 64 and emin(rest, n // 2) == 5 * n // 4 and emin(f, n // 2) == 64
        assert excess(f, n // 2) == gap and excess(rest, n // 2) == 0
        for L in (0, 2 ** len(f) - 1):
            X = [c + n * ((L >> i) & 1) for i, c in enumerate(f)]
            assert excess(X, n) == ex_orig, (n, L, excess(X, n))
        print(f"    n = {n}, N = {len(f)}, p = {len(pp) // 2}: gap {gap} = 5n/4 - 64; excess {gap} at the fold level, {ex_orig} at level {n} [{time.time() - t0:.0f} s]")
    # necessity of p_min: over all maximal clusters, p_min - 1 pairs never give a 64-committee
    for n, p in ((128, 1), (256, 2)):
        cls = list(range(1, n, 4))
        ball_mod = n // 16
        clusters = []
        for c in range(1, ball_mod, 4):
            ball = [x for x in cls if x % ball_mod == c]
            for R in itertools.combinations(ball, 5):
                if not any((a - b) % n == n // 2 for a, b in itertools.combinations(R, 2)) and energy(R, n) == 5 * n // 4:
                    clusters.append(R)
        bad = 0
        for R in clusters:
            used = {x % (n // 2) for x in R}
            free = sorted({x % (n // 2) for x in cls} - used)
            for P in itertools.combinations(free, p):
                pts = list(R) + [y for c in P for y in (c, c + n // 2)]
                bad += has_64_committee(pts)
        assert clusters and bad == 0
        print(f"    n = {n}: {len(clusters)} maximal clusters, none reaches gap 5n/4 - 64 with {p} pair(s) [{time.time() - t0:.0f} s]")
    print(f"(3) the bound 5n/4 - 64 is attained exactly from p_min = 1, 2, 3, 4 pairs [{time.time() - t0:.0f} s]")
    # (4), (5), (6) chains: parity survivors, telescoping, survivor depth
    random.seed(7)
    dev = {}
    for n, N, trials in ((128, 9, 30), (128, 11, 20), (256, 9, 12), (256, 13, 6)):
        cls = list(range(1, n, 4))
        for _ in range(trials):
            X = [c + n * random.randrange(2) for c in random.sample(cls, N)]
            kind, m, S, gaps = chain(X, n)
            assert sorted(x % m for x in S) == odd_classes(X, m)
            w = [len(odd_classes(X, 2 ** j)) for j in range(n.bit_length(), 1, -1)]
            assert all(a >= b for a, b in zip(w, w[1:])) and all(x % 2 for x in w) and w[-1] == 1
            assert (kind == "five") == (5 in w)
            assert sum(gaps) == emin(S, m) - emin(X, n) <= 5 * n // 4 - 64
            assert emin(X, n) == emin([x % n for x in X], n // 2)
            if kind == "five":
                d = excess(X, n) - (energy(S, 2 * m) - emin(X, n))
                dev[d] = dev.get(d, 0) + 1
    assert all(d <= 0 for d in dev)
    print(f"(4),(5) parity survivors, telescoping and fold-invariant E_min on 68 random chains; (6) excess - (e(S_5) - E_min): {dict(sorted(dev.items()))} [{time.time() - t0:.0f} s]")
    # (7) the quarter-turn factor eta(x^4) and the five-point expansion of seeds
    def eta4(C, a):
        return C.add(C.mono(4 * a), C.mono(-4 * a))

    def newborn_row(n, rest, pair):
        C = cyc(n)
        X = rest + list(pair)
        g = C.G(X)
        main = C.mul(eta4(C, pair[0]), C.G(rest))
        margin = max((C.val(C.sub(g, C.mul(C.mono(k * n // 4), main))) if any(C.sub(g, C.mul(C.mono(k * n // 4), main))) else 10 ** 6) for k in range(8)) - C.val(g)
        loss = energy(rest, 2 * n) - emin(X, n) - excess(X, n)
        opens = sorted(energy(list(R) + list(pair), 2 * n) for R in itertools.combinations(rest, 3))
        return C.val(main) - C.val(g), margin, loss, energy(rest, 2 * n) - opens[0], opens.count(opens[0])
    for rest, pair, want in (([57, 229, 85, 145, 201], (45, 109), (0, None, None)), ([213, 197, 29, 237, 117], (41, 233), (8, 8, 1)),
                             ([29, 129, 81, 241, 161], (169, 105), (0, 16, 0)), ([53, 93, 13, 237, 21], (33, 97), (8, 24, 0))):
        d, margin, loss, gain, cnt = newborn_row(128, rest, pair)
        assert loss == want[0] and d == loss and (margin > 0) == (loss == 0)
        assert (gain <= 0) if want[1] is None else (gain == want[1] and cnt % 2 == want[2]), (rest, pair, d, margin, loss, gain, cnt)
        print(f"    newborn {rest} + {pair}: loss {loss}; e(survivors) - e(cheapest opening) = {gain} ({cnt} cheapest); eta(x^4) margin {margin} [{time.time() - t0:.0f} s]")

    def seed_row(n, r, pairs):
        C = cyc(n)
        S = r + [y for pr in pairs for y in pr]
        g = C.G(S)
        i0 = (5 - len(r)) // 2
        terms = []
        for I in itertools.combinations(range(len(pairs)), i0):
            t = C.G(r + [y for j in I for y in pairs[j]])
            for j in range(len(pairs)):
                if j not in I:
                    t = C.mul(t, eta4(C, pairs[j][0]))
            terms.append(t)
        best = -10 ** 6
        for ks in itertools.product(range(4), repeat=len(terms) - 1):
            sm = terms[0]
            for k, t in zip(ks, terms[1:]):
                sm = C.add(sm, C.mul(C.mono(2 * k * n // 4), t))
            for k0 in range(8):
                dd = C.sub(g, C.mul(C.mono(k0 * n // 4), sm))
                best = max(best, (C.val(dd) if any(dd) else 10 ** 6) - C.val(g))
        return C.val(g) - min(C.val(t) for t in terms), best
    for r, pairs, want in (([13, 9, 97], [(29, 61), (81, 113)], (0, True)), ([45, 97, 61], [(69, 37), (21, 53)], (16, True)),
                           ([109], [(85, 53), (5, 37), (65, 97)], (40, True)), ([117, 49, 109], [(89, 57), (73, 41)], (48, False))):
        d, best = seed_row(64, r, pairs)
        assert (d, best > 0) == want, (r, pairs, d, best)
        print(f"    seed {r} + {pairs}: the five-point terms cancel by {d}; expansion margin {best} [{time.time() - t0:.0f} s]")
    print(f"(7) quarter-turn factor eta(x^4) on newborns, five-point expansion of seeds (one deep even tie outside it) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
