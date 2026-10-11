"""o026lp -- the induction over digits and over N, made explicit and tested: along the fold chain of a configuration the excess is the sum of
the newborn gaps plus the excess of the seed at its birth level (or 0 when the chain reaches five points); the gaps form a geometric series;
so a linear birth bound and the octave rule propagate to a linear bound and to nonvanishing for every N (framework note section 166).

Conventions of o026gi: level n, clock 2n, chiral exponents, floor = 4N + n + E_min, excess = v(G) - floor.  The fold of a configuration at
level n is the same exponents read mod n at level n/2 (zeta_2n^2 = zeta_n).  A quarter-turn pair at level n (difference n/2 mod n) becomes an
antipodal pair of the fold.

Claims.
  (1) [P] Newborn recursion.  If X has exactly one quarter-turn pair (a, a') at level n, its fold has exactly one antipodal pair and
          G_(n/2)(X^2) = -(2 - eta^2)^2 G_(N-2)(rest^2) (section 116), so exactly
              excess_(n/2)(X^2) = gap + excess_(N-2)(rest^2),   gap = E_min(rest^2) - E_min(X^2) >= 0.
          Checked exactly on named rows (seven points: the five-point remainder has excess 0, the five-point lemma).
  (2) [P] The gaps are small and form a geometric series: replacing the pair points of a cheapest committee of X^2 by rest points (possible
          for N >= 7) changes at most seven chords, each non-antipodal and so of energy <= n/4 at the fold level, while removing the antipodal
          chord when both were present; hence 0 <= gap <= 5n/4.  Newborns along one chain happen at distinct levels n_1 > n_2 > ..., so
          sum_j gap_j < (5/2) n.  Measured maxima are far smaller: 56 at level 128 for seven points (all 48,048 one-pair representatives of
          the section 131 census), 24 for nine points (sampled).
  (3) [T] The octave rule at 128 -> 64, exhaustively on all 93,808 representatives with <= 1 quarter-turn pair (lift 0, scratch octave128.py):
          the excess is preserved on 92,977; the one-pair rows whose folded rest has quarter-turn pairs lose 8 (768); the zero-pair rows whose
          fold is the level-64 three-pair orbit deviate on 32 of 2,239, with the excess at 128 equal to another lift of the fold seed in 30
          and above the seed's maximum over lifts in 2 (by 16 and 24: the transients of section 131).  So the octave rule holds in the form
          "excess(X) <= excess(X^2) unless X^2 is a seed, and then excess(X) <= B(n)".
  (4) [T] The recursion predicts the excess of random non-seed configurations: seven points at 128, 268 of 270 exactly and 2 lower by 8; nine
          points at 128, 102 of 103 exactly and 1 lower by 16; eleven points at 128, 25 of 25; nine points at 256, 14 of 14 (scratch induction.py).  Chains end at a seed or at five points; event sequences
          (newborn, five), (seed), (newborn, seed), (newborn, newborn, five).
  (5) [P] Conditional theorem.  Assume (O) the octave rule in the form of claim 3, with its nonvanishing direction (G(X^2) != 0 implies G(X) != 0
          for non-seed X), and (B) every seed at its birth level n_b has excess <= B(n_b), B increasing.  Then for every N and every non-seed
          configuration at level n, excess(X) < (5/2) n + B(n), and G(X) != 0.  Proof: follow the fold chain; fold steps do not increase the
          excess (or are bounded by B(n) when they land on a seed), each newborn adds a gap and lowers N by 2, the chain ends at five points
          (excess 0 and G != 0 by the five-point lemma) or at a seed (excess <= B(n_b) <= B(n)); the gaps sum to less than (5/2) n.  With the
          seven-point data B(n) = 2n - 16 this is excess < 4.5 n.
  (6) [D] What is left: (O) as a theorem (the Graeffe defect lemma of sections 151, 163) including the transient class; (B) at every level,
          which for seven points is (S) skeleton <= W_tree - 4 <= 3n/4 - 4 (sections 131, 156, 164) and (U) via the rotation-zero closeness
          (sections 150, 163); and B uniform in N for a bound uniform in N.
  (7) [T] At all 800 octave exceptions at 128 (scratch octexc.py) the eighth-turn sibling keeps the depth (v(G(zeta_8 X)) = v(G(X))) while the
          Graeffe margin max_omega v(2G(x^2) - omega G(x) G(zeta_8 x)) - v(G(x) G(zeta_8 x)) is <= 0; on 300 regular rows the margin is > 0.  The
          exceptions are Graeffe-defect (carry) events, not rotation-zero approaches.  Named rows re-checked.
Runtime: about 8 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
CS = {}


def cyc(n):
    if n not in CS:
        CS[n] = Cyc(n)
    return CS[n]


def emin(ks, n):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


def excess(ks, n):
    C = cyc(n)
    g = C.G([k % (2 * n) for k in ks])
    return None if not any(g) else C.val(g) - (4 * len(ks) + n + emin(ks, n))


def qpairs(ks, n):
    return [(a, b) for a, b in itertools.combinations(range(len(ks)), 2) if (ks[a] - ks[b]) % n == n // 2]


def decompose(ks, n, trail):
    N = len(ks)
    if N == 5:
        trail.append(("five", n, 0))
        return 0
    P = qpairs(ks, n)
    if len(P) >= 2:
        e = excess(ks, n)
        trail.append(("seed", n, e))
        return e
    f = [k % n for k in ks]
    if len(P) == 1:
        a, b = P[0]
        rest = [f[i] for i in range(N) if i not in (a, b)]
        gap = emin(rest, n // 2) - emin(f, n // 2)
        assert 0 <= gap <= 5 * n // 4
        trail.append(("newborn", n, gap))
        return gap + decompose(rest, n // 2, trail)
    trail.append(("fold", n, 0))
    return decompose(f, n // 2, trail)


if __name__ == "__main__":
    t0 = time.time()
    # (1) newborn recursion, exactly, with the factorisation at the fold level
    n = 128
    X = [1, 5, 25, 69, 97, 113, 125]                 # one quarter-turn pair (5, 69)
    P = qpairs(X, n)
    assert len(P) == 1
    a, b = P[0]
    f = [k % n for k in X]
    rest = [f[i] for i in range(7) if i not in (a, b)]
    C64 = cyc(64)
    y = f[a]
    eta = C64.add(C64.mono(y), C64.mono(-y))
    hole = C64.sub(C64.scal(2, C64.mono(0)), C64.mul(eta, eta))
    assert (f[b] - f[a]) % 128 == 64
    assert C64.G(f) == C64.scal(-1, C64.mul(C64.mul(hole, hole), C64.G(rest)))
    gap = emin(rest, 64) - emin(f, 64)
    assert excess(f, 64) == gap + excess(rest, 64) and excess(rest, 64) == 0 and excess(X, n) == excess(f, 64)
    print(f"(1) {X}: G_64(X^2) = -(2 - eta^2)^2 G_5(rest^2); excess = gap {gap} + 0 at both levels [{time.time() - t0:.0f} s]")
    # (3) octave deviations: the one-pair -8 row and the transients
    assert excess([1, 5, 9, 25, 69, 97, 113], 128) == 40 and excess([k % 128 for k in [1, 5, 9, 25, 69, 97, 113]], 64) == 48
    tr = [1, 5, 17, 41, 49, 97, 101]
    vals128 = {excess([c + 128 * ((L >> i) & 1) for i, c in enumerate(tr)], 128) for L in range(0, 128, 9)}
    fold = sorted(c % 64 for c in tr)
    vals64 = {excess([c + 64 * ((L >> i) & 1) for i, c in enumerate(fold)], 64) for L in range(128)}
    assert vals128 == {112, 136} and max(vals64) == 112 and len(qpairs(fold, 64)) == 3
    print(f"(3) one-pair row loses 8 under the fold; transient {tr}: excess {sorted(vals128)} against the fold seed's {min(vals64)}..{max(vals64)} [{time.time() - t0:.0f} s]")
    # (4) the recursion on random non-seed configurations, seven and nine points at 128
    for N, trials, seed in ((7, 40, 1), (9, 25, 2)):
        random.seed(seed)
        cls = list(range(1, n, 4))
        dev = {}
        done = 0
        while done < trials:
            ks = [c + n * random.randrange(2) for c in random.sample(cls, N)]
            if len(qpairs(ks, n)) >= 2:
                continue
            trail = []
            d = excess(ks, n) - decompose(ks, n, trail)
            dev[d] = dev.get(d, 0) + 1
            done += 1
        assert all(d <= 0 for d in dev) and dev.get(0, 0) >= trials - 2, (N, dev)
        print(f"(4) N = {N}: actual - predicted over {trials} random non-seed configurations: {dict(sorted(dev.items()))} [{time.time() - t0:.0f} s]")
    C = cyc(128)

    def margin(ks):
        g, g8, gf = C.G(ks), C.G([(k + 32) % 256 for k in ks]), C.G([(2 * k) % 256 for k in ks])
        main = C.mul(g, g8)
        two = C.scal(2, gf)
        m = max((C.val(C.sub(two, C.mul(C.mono(e * 64), main))) or 10 ** 6) - C.val(main) for e in range(4))
        return C.val(g8) - C.val(g), m
    for ks, positive in (([1, 5, 9, 25, 69, 97, 113], False), ([1, 5, 17, 41, 49, 97, 101], False), ([1, 5, 25, 69, 97, 113, 125], True)):
        dv, m = margin(ks)
        assert dv == 0 and (m > 0) == positive, (ks, dv, m)
    print(f"(7) octave exceptions: sibling depth equal, Graeffe margin <= 0; regular row: margin > 0 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
