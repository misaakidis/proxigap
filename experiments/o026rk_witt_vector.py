"""o026rk -- the Witt vector of the certificate: with the Frobenius lift phi(zeta) = zeta^2, Z[zeta] is a delta-ring, the chain of folds
Psi(S^(2^h)) = phi^h(Psi) is the ghost vector of one Witt vector whose coordinates are the arithmetic jets of the certificate (Buium's
p-derivations), integral and never undefined; the depth at every fold is the ghost odometer min_i (i n + 2^(h-i) v(x_i)) off ties, a
conserved fold has no tie, a lift accident is a two-term tie cancelling by half a turn of the level entered, and a death is a total tie
(framework section 224).

Setting.  Level 256 so that S, S^2, S^4, S^8 are read in one ring Z[zeta_512]; Psi = i G/2; phi(a) = a(S^2), delta(a) = (phi(a) - a^2)/2.
Ghosts w_h = phi^h(Psi); Witt coordinates x_0 = Psi, w_1 = x_0^2 + 2 x_1, w_2 = x_0^4 + 2 x_1^2 + 4 x_2, w_3 = x_0^8 + 2 x_1^4 + 4 x_2^2 + 8 x_3.

Claims.
  (1) [P] (Dwork-Joyal) x_1, x_2, x_3 are integral for every configuration; [T] on the orbit, its accident lift and four random chiral
          7-sets below 512.
  (2) [P] the jets: x_1 = delta Psi (= -e_2 of the monomial cloud, section 222) and x_2 = Psi^2 delta Psi + (delta Psi)^2 + delta^2 Psi,
          checked exactly.
  (3) [T] ghosts are the chain: v_256(w_h) = 2^h x (depth at level 256/2^h in its own units) whenever that level is live and finite, and
          v(w_h) = min_i (i n + 2^(h-i) v(x_i)) at every fold without a tie (the odometer).
  (4) [T] the orbit's accident lift (1, 5, 9, 17, 33, 37, 113): at h = 2 the terms x_0^4 and 2 x_1^2 tie at 784 and cancel to 848, a gain of
          64 = half a turn of the level 128 entered; at h = 3 (the dead fold, level 32) the two minimal terms 2 x_1^4 and 8 x_3 tie at 1312
          (the others sit at 1568 and 1440) and w_3 = 0: death is a tie of the minimal terms cancelling completely.  The plain orbit: no
          tie at h = 1, 2; at h = 3 all four terms tie at 1312 and w_3 = 0.
Runtime: about 5 s.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n = 256
C = Cyc(n)


def psi(ks):
    return [x // 2 for x in C.mul(C.mono(n // 2), C.G([k % (2 * n) for k in ks]))]


def pw(a, e):
    r = C.mono(0)
    for _ in range(e):
        r = C.mul(r, a)
    return r


def half(a, m):
    assert all(x % m == 0 for x in a)
    return [x // m for x in a]


def witt(ks):
    w = [psi([(2 ** h) * k for k in ks]) for h in range(4)]
    x0 = w[0]
    x1 = half(C.sub(w[1], pw(x0, 2)), 2)
    x2 = half(C.sub(C.sub(w[2], pw(x0, 4)), C.scal(2, pw(x1, 2))), 4)
    x3 = half(C.sub(C.sub(C.sub(w[3], pw(x0, 8)), C.scal(2, pw(x1, 4))), C.scal(4, pw(x2, 2))), 8)
    return w, [x0, x1, x2, x3]


def delta(ks, a_of):
    """delta(a) = (phi(a) - a^2)/2 where a_of(ks) computes a and phi shifts the exponents."""
    a = a_of(ks)
    return half(C.sub(a_of([2 * k for k in ks]), pw(a, 2)), 2)


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def term_vals(w, x, h):
    return [(i * n + 2 ** (h - i) * C.val(x[i])) if C.val(x[i]) is not None else None for i in range(h + 1)]


def run():
    orbit = [1, 5, 9, 17, 33, 37, 49]
    acc = [1, 5, 9, 17, 33, 37, 113]
    rng = random.Random(3)
    sets = [orbit, acc] + [sorted(rng.sample(range(1, 512, 4), 7)) for _ in range(4)]
    for ks in sets:
        w, x = witt(ks)  # integrality asserted inside
        # (2) jets
        d1 = delta(ks, psi)
        assert d1 == x[1]
        d2 = delta(ks, lambda s: delta(s, psi))
        assert C.add(C.add(C.mul(pw(x[0], 2), x[1]), pw(x[1], 2)), d2) == x[2]
        # (3) ghosts are the chain, odometer off ties
        for h in range(4):
            L = n >> h
            if live(ks, L):
                d = Cyc(L).val(Cyc(L).G([k % (2 * L) for k in ks]))
                assert d is not None and C.val(w[h]) == 2 ** h * (d - L), (ks, h)
            tv = term_vals(w, x, h)
            if len(set(tv)) == len(tv):
                assert C.val(w[h]) == min(tv), (ks, h, tv)
    # (4) the orbit and its accident lift
    w, x = witt(acc)
    tv2 = term_vals(w, x, 2)
    assert tv2[0] == tv2[1] == 784 and tv2[2] == 976 and C.val(w[2]) == 848 and 848 - 784 == 64 == (n // 2) // 2
    tv3 = term_vals(w, x, 3)
    assert tv3 == [1568, 1312, 1440, 1312] and C.val(w[3]) is None  # the two minimal terms tie and cancel completely
    w, x = witt(orbit)
    assert len(set(term_vals(w, x, 1))) == 2 and len(set(term_vals(w, x, 2))) == 3
    tv3 = term_vals(w, x, 3)
    assert len(set(tv3)) == 1 and C.val(w[3]) is None
    return len(sets)


if __name__ == "__main__":
    t0 = time.time()
    k = run()
    print(f"(1)-(4) Witt coordinates integral and equal to the arithmetic jets on {k} configurations; ghosts = chain; odometer off ties; accident = tie of the minimal terms (784 -> 848, gain 64); death = minimal terms cancelling completely at 1312")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
