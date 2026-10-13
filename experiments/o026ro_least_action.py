"""o026ro -- least action and Noether for the fold: the depth of the real certificate Q = Psi / y_2 at level n = 8 2^k is the least action
over its coefficients, S_k(e) = e + 2^k v2(Q_e) (position plus turns), attained when the minimiser is unique; the action is invariant under
trading a turn of position for a factor two, (e, m) -> (e - 2^k, m + 1), and this symmetry is anomalous: it is realised by the unit
u_n = c_n^(2^k) / 2, which is -1 to exactly one and a half turns; hence a two-coefficient tie cancels by exactly one turn, or one and a half
when the tied residues agree modulo 4, and the depth after a tie is the least action of the remaining coefficients (framework section 228).

Setting.  c = t^4 + t^-4, c_n = 2 cos(4 pi / n), v(c_n) = 1, v(2) = 2^k (one turn); Q = (c - 2) P~ in Z[c] (o026rn), depth(Psi) = 4 + 8 d_n(Q);
d_n(Q) computed exactly by the octave coordinates of o026rn.  Lucas order of Q: j = ord_c (Q mod 2).

Claims.
  (1) [P] d_n(Q) >= min_e S_k(e), with equality when the minimiser is unique (ultrametric; the Newton polygon of section 205 with the fold
          slope -2^k; the depth as a function of the level is the Legendre transform of the polygon {(e, v2(Q_e))} and the slope conjugate
          to the level is the turn count).  [T] on the sixteen lifts of the orbit at 256, 128, 64: the minimiser is unique on 44 of the 48
          readings and the depth equals the least action there; the four others are two-coefficient ties at 64 on the lifts with Lucas
          order 24 of Q, between (24, Q_24 odd) and (16, Q_16 = 2 mod 4).
  (2) [T] the anomaly: v(u_n - 1) = one turn and v(u_n + 1) = three halves of a turn, exactly, for k = 2 .. 6 (at k = 1, u = 1).  [P] from the
          adder: c^(2^k) is the sum of the runs of 2^k ones, the classical run reaching the top and dropping there is 2, the next runs are
          deeper, and the sign comes from c^(2^(k-1)) = phi^(k-1)(c) + 2A: c^(2^k) - 2 = 4 A (phi^(k-1)(c) + A) has exactly two turns.
  (3) [P] a tie between e (Q_e odd) and e - 2^k (Q_(e-2^k) = 2 mod 4) sums to 2 c^(e - 2^k) (u_n Q_e + Q_(e-2^k)/2), whose valuation beyond the
          action is one turn times v2(Q_(e-2^k)/2 - Q_e) when that is 1, and exactly three halves of a turn otherwise.  [T] the four ties at
          64: on three the tied residues agree modulo 4 and the pair alone cancels by exactly three halves of a turn, to 36, on one they
          differ and it cancels by exactly one turn, to 32, always deeper than the rest; the depth is the depth of the remaining
          coefficients, 26, 26, 28 and 27 against the tie at 24, whose own least action 25 is itself a tie that cancels: ties nest, and
          the depth is the first action at which the interference is not complete.
  (4) [D] what turn conservation needs in this language: after a tie at action S inside turn q, some other coefficient must have action
          below (q + 1) 2^k.  On the orbit the next odd coefficients of the Lucas skeleton provide it.  Not proved in general.
Runtime: about 10 s.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def actions(Q, k):
    return {e: e + 2 ** k * v2(abs(q)) for e, q in enumerate(Q) if q}


def claim_2():
    out = {}
    for k in range(1, 7):
        P = [-2] + [0] * (2 ** k - 1) + [1]
        vm = d_tower(P, k)
        P[0] = 2
        vp = d_tower(P, k)
        out[k] = (vm, vp)
        if k == 1:
            assert vm is None and vp == 4
        else:
            assert vm == 2 * 2 ** k and vp == 5 * 2 ** (k - 1), (k, vm, vp)  # v(u - 1) = turn, v(u + 1) = 3/2 turn
    return out


def claims_1_3():
    base = [1, 5, 9, 17, 33, 37, 49]
    unique, ties = 0, []
    for bits in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)]
        Q = pmul([-2, 1], ptilde(ks))
        j = next(e for e, q in enumerate(Q) if q % 2)
        for k in (5, 4, 3):
            A = actions(Q, k)
            S = min(A.values())
            tied = sorted(e for e, s in A.items() if s == S)
            d = d_tower(Q, k)
            assert d >= S
            if len(tied) == 1:
                assert d == S, (ks, k, d, S)
                unique += 1
                continue
            assert k == 3 and j == 24 and tied == [16, 24] and Q[24] % 2 and Q[16] % 4 == 2, (ks, tied)
            pair = [0] * 25
            pair[16], pair[24] = Q[16], Q[24]
            vpair = d_tower(pair, k)
            pred = 2 ** k * v2(abs(Q[16] // 2 - Q[24])) if v2(abs(Q[16] // 2 - Q[24])) == 1 else 3 * 2 ** (k - 1)
            assert vpair == S + pred, (ks, vpair, S, pred)
            rest = [q if e not in tied else 0 for e, q in enumerate(Q)]
            drest = d_tower(rest, k)
            least = min(s for e, s in A.items() if e not in tied)
            assert drest < vpair and d == drest and least <= drest, (ks, d, drest, least, vpair)
            ties.append((S, vpair - S, least, drest))
    assert unique == 44 and sorted(ties) == [(24, 8, 25, 27), (24, 12, 25, 26), (24, 12, 25, 26), (24, 12, 25, 28)], sorted(ties)
    return unique, sorted(ties)


if __name__ == "__main__":
    t0 = time.time()
    an = claim_2()
    u, t = claims_1_3()
    print(f"(2) anomaly v(c^(2^k) -+ 2) = {an}: u_n = -1 to three halves of a turn, u_n = 1 to one turn")
    print(f"(1)(3) least action = depth on {u} readings with a unique minimiser; the ties (action, cancellation of the pair, least action of the rest, depth): {t}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
