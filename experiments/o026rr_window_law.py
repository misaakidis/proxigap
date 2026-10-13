"""o026rr -- the window law and the two-sided half-turn law: at a live level below the Lucas order, the only coefficients of the real
certificate Q = Psi / y_2 whose action S(e) = e + 2^k v2(Q_e) falls in the Lucas turn [q0 2^k, (q0 + 1) 2^k) are the odd entries of the Lucas
row and the staircase entries below it, the disagreement bit of a ray is the parity of the number of coefficients with that exact action, and
the depth is the first action in the Lucas turn hit by an odd number of coefficients; the Lucas coefficient's tie partner is always the
coefficient one turn below with v2 = 1; and the depth stays within half a turn of the Lucas order in both directions, |d - j| <= 2^(k-1),
on every live reading, which is the uniform Tate-Voloch form of the open statement (framework section 231).

Setting.  As in o026rp / o026rq (level n = 8 2^k, Q from o026rn, j = Lucas order of Q, q0 = floor(j / 2^k)); the same thirty-two sets as
o026rq (seed 230) and a fresh random census at the sets' own level (seed 2311).  Octave identities: sin(2^i theta) = sin theta prod_(j < i)
2 cos(2^j theta), i.e. the sine of octave i is the base sine times the chord product of all lower octaves, the top address beta_(2^i - 1);
and (phi^i)'(c) = 2^i beta_(2^i - 1): the derivative of the fold is i turns times the top address (the different of the level).

Claims.
  (1) [P] window: by the staircase (o026rq) every coefficient has action >= q0 2^k; the coefficients with action in the Lucas turn are the
          Lucas-row odd entries (v2 = 0, row q0) and the staircase entries (row q < q0, v2 = q0 - q exactly); N_k(S) = number of coefficients
          of action S; v2(chi_r) = q0 iff N_k(q0 2^k + r) is odd; the depth is the first S in the turn with N_k(S) odd.  [T] on all 42 live
          readings below the Lucas order.
  (2) [T] multiplicities: max N_k(S) over the turn is 1 on 32 readings, 2 on 7, 3 on 3; the number of even-multiplicity actions (nested ties)
          per reading is 0 on 32 and up to 5; the total count of the turn is odd (which forces an odd action trivially) on only 10 of 42;
          whenever the Lucas action j is tied, its partners are exactly {(j - 2^k, v2 = 1)}: six readings, never any other partner.
  (3) [T] two-sided half turn: d - j in eighths of a turn takes the values 0 (34), +2 (2), +3 (1), +4 (1), -2 (2), -3 (1), -4 (1): |d - j|
          <= 2^(k-1) on all 42 readings, the bound attained on both sides.  [T] random census at the sets' own level (seed 2311): N = 7, 5, 9 at
          level 64 and N = 7 at level 128 (counts printed): |d - j| <= half a turn on every live finite reading.
  (4) [P] the octave identities above (checked numerically at k = 1 .. 5).
  (5) [C] at every live level, |d_n(Q) - ord_c(Q mod 2)| <= 2^(k-1) -- [X] retracted on the loss side by o026rv: (5, 9, 17, 37, 65, 97, 113)
          at 64 loses seven sides inside its turn; the corrected law is q0 2^k <= d <= j + 2^(k-1) (section 235).  As originally stated: in absolute 2-adic terms the clustering excess of the zeros of the
          Pell product at the torsion point c_n is at most one half, uniformly in the configuration (a uniform Tate-Voloch bound), and the
          loss is at most one half as well.  With this, depth(n) <= j0 + n/2 at every live level with no chain, no series and no min.
Runtime: about 8 min.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import beta_poly, coords, phi_iter, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def colpoly(Q, k, r, X):
    return sum(q * X ** (e >> k) for e, q in enumerate(Q) if q and e % 2 ** k == r)


def claim_4():
    import math
    for i in range(1, 6):
        th = 0.3
        lhs = math.sin(2 ** i * th)
        rhs = math.sin(th)
        for jj in range(i):
            rhs *= 2 * math.cos(2 ** jj * th)
        assert abs(lhs - rhs) < 1e-9
        # (phi^i)'(c) = 2^i beta_(2^i - 1)(c) as polynomials
        p = phi_iter(i)
        dp = [e * a for e, a in enumerate(p)][1:]
        b = [2 ** i * x for x in beta_poly(2 ** i - 1)]
        assert dp == b + [0] * (len(dp) - len(b)), i
    return True


def claims_1_2_3():
    base = [1, 5, 9, 17, 33, 37, 49]
    rng = random.Random(230)
    sets = [(base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)], (5, 4, 3)) for bits in itertools.product((0, 1), repeat=4)]
    sets += [(sorted(rng.sample(range(1, 512, 4), 7)), (5, 4, 3)) for _ in range(16)]
    sets += [(sorted(rng.sample(range(1, 256, 4), 5)), (4, 3)) for _ in range(8)]
    maxmult, nested, totpar, partners, diff = Counter(), Counter(), Counter(), Counter(), Counter()
    readings = 0
    for ks, levels in sets:
        Q = pmul([-2, 1], ptilde(ks))
        j = next(e for e, q in enumerate(Q) if q % 2)
        for k in levels:
            if not live(ks, 8 * 2 ** k):
                continue
            d = d_tower(Q, k)
            if d is None:
                continue
            q0, r0 = divmod(j, 2 ** k)
            if q0 == 0:
                continue
            readings += 1
            lo, hi = q0 * 2 ** k, (q0 + 1) * 2 ** k
            acts, who = Counter(), {}
            for e, q in enumerate(Q):
                if q:
                    S = e + 2 ** k * v2(abs(q))
                    assert S >= lo  # staircase
                    if S < hi:
                        acts[S] += 1
                        who.setdefault(S, []).append(e)
                        assert (e >= lo and v2(abs(q)) == 0) or (e < lo and v2(abs(q)) == q0 - (e >> k))  # (1) window membership
            for r in range(2 ** k):  # (1) parity = disagreement
                chi = colpoly(Q, k, r, -2)
                assert ((chi != 0 and v2(abs(chi)) == q0) == (acts[lo + r] % 2 == 1)), (ks, k, r)
            odd = [S for S in sorted(acts) if acts[S] % 2]
            assert odd and odd[0] == d
            maxmult[max(acts.values())] += 1
            nested[sum(1 for S in acts if acts[S] % 2 == 0)] += 1
            totpar[sum(acts.values()) % 2] += 1
            if acts[j] % 2 == 0:
                partners[tuple(sorted((e - j, v2(abs(Q[e]))) for e in who[j] if e != j))] += 1
            diff[(d - j) * 8 // 2 ** k] += 1
            assert abs(d - j) <= 2 ** (k - 1), (ks, k, d, j)  # (3)
    assert readings == 42 and dict(maxmult) == {1: 32, 2: 7, 3: 3} and dict(totpar) == {0: 32, 1: 10}
    assert dict(partners) == {((-8, 1),): 6} and max(nested) == 5 and nested[0] == 32
    assert dict(diff) == {0: 34, 2: 2, 3: 1, 4: 1, -2: 2, -3: 1, -4: 1}, dict(diff)
    return readings, dict(sorted(diff.items()))


def census():
    rng = random.Random(2311)
    out = {}
    for k, N, count in ((3, 7, 300), (3, 5, 150), (3, 9, 40), (4, 7, 80)):
        n = 8 * 2 ** k
        got = dead = sub = 0
        worst = 0
        while got < count:
            ks = sorted(rng.sample(range(1, 2 * n, 4), N))
            if not live(ks, n):
                continue
            got += 1
            Q = pmul([-2, 1], ptilde(ks))
            j = next(e for e, q in enumerate(Q) if q % 2)
            d = d_tower(Q, k)
            if d is None:
                dead += 1
                continue
            sub += j >= 2 ** k
            assert abs(d - j) <= 2 ** (k - 1), (ks, k, d, j)
            worst = max(worst, abs(d - j))
        out[(n, N)] = (got, dead, sub, worst)
    return out


if __name__ == "__main__":
    t0 = time.time()
    claim_4()
    r, diff = claims_1_2_3()
    c = census()
    print(f"(1)(2)(3) window law on {r} live readings below the Lucas order, d - j in eighths of a turn: {diff}; (3) random census (level, N) -> (live sets, exact zeros, below the Lucas order, max |d - j|): {c}; (4) octave identities ok")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
