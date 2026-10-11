"""o026ju -- the level-128 seven-point census by Galois orbits, read through the octagon and the right angle (framework note section 131).

Scratch run census128g.py of this session: all 105,183 Galois representatives at level 128 (necklaces of 32 beads with 7 set; every orbit
is free because 7 is odd), seeds (>= 2 quarter-turn pairs) with all 128 lifts and the skeleton v(S1) - 20 - E_min, class sets with <= 1 pair
at lift 0 plus 4 random lifts.  Conventions of o026gi; floor = 4N + n + E_min, content bound = excess < 2n - (floor mod n) (section 109).

Claims (table numbers are those of the scratch run; the harness re-checks named rows).
  (1) [T] Lemma (S) holds on every seed at 128 with 16 ticks to spare: the maximal skeleton is 92 = 3n/4 - 4, attained only with a full octagon
          {c, c+32, c+64, c+96} (76 without one); with 44 = 3n/4 - 4 at 64 and the carry-free 188 = 3n/4 - 4 at 256 on the top ball (section 159)
          this is the 3n/4 - 4 law at three levels.  Lemma (U) holds with room: max u = excess - skeleton is 68 (two-pair, no octagon), 52 (two
          pairs with an octagon), 36 and 20 (three pairs).  Counts: 45,760 / 48,048 / 10,920 / 455 representatives with 0 / 1 / 2 / 3 pairs.
  (2) [T] The content bound of section 109 fails at 128 exactly on 18 Galois orbits of two-pair seeds (576 class sets): 16 octagon orbits
          (excess up to 144 = n + 16) and 2 orbits without an octagon whose pairs are offset by v2 = 3, (1,5,29,69,81,93,113) and
          (1,5,9,37,53,65,73) (skeleton 68, excess 120 / 136).  No class set with <= 1 pair violates it on the sampled lifts.
  (3) [T] By the square-wave order W_tree of section 156 (largest pair 2^b or complete quad 2^a + 2^b on the 2-adic tree) the maximal seed
          skeleton is 56, 68, 76, 92 at W = 68, 72, 80, 96: exactly section 156's prediction; lift dependence occurs only on orbits with
          skeleton = W - 4 on a top quad (both pairs at the quarter-turn depth; 4 orbits at W = 72, 32 at W = 80, 148 at W = 96), and no orbit with
          skeleton != W - 4 depends on the lifts (the peer's section 162 at 128; an earlier phrasing "not confined to the top quads" is [X]).  By the offset of the two quarter-turn pairs the maximal skeleton is 56, 68, 76, 92
          for v2(offset) = 2, 3, 4, 5: the depth grows with the interlacing (Cheung-Marks, section 149).
  (4) [T] The right angle and the octagon in binary.  For every two-pair seed whose depth depends on the orientation word, the 128 lifts act
          through ONE bit: the XOR of the four pair-orientation bits, i.e. whether the two quarter turns (right angles) of the seed turn the
          same way or opposite ways.  40/40 two-pair octagon class sets at 64 (16 of them lift-independent) and 40/40 lift-dependent two-pair
          seeds at 128 (26 octagon, 14 not); the singles' orientations never matter.  Which handedness is deep depends on the singles (12
          same-handed and 12 opposite-handed deep at 64).  The fold sends each right angle to a straight angle (bit M-1 shifts into the
          orientation bit) and pushes the handedness bit out of the word: it is the bit the fold erases at death.
  (5) [P] Binary dictionary.  sigma = sigma_(1+n/2) adds n/2 to every chiral exponent (flips bit M-1: the quarter turn); sigma_8 = sigma_(1+n/4)
          adds n/4 or 5n/4 (the top two-bit counter, with an orientation flip when k = 5 mod 8), sigma_8^2 = sigma on the fold plane, and
          sigma_8(zeta_n) = i zeta_n = sqrt(-d): the octagon's counter step carries the fold plane's odd axis onto its missing right angle
          (section 157).  The Galois lift pattern of sigma_8 is depth-neutral on all 7,040 octagon configurations at 64.
  (6) [T] Octave-rule transients at 128: 4 zero-pair orbits change depth under lifts (sampled); two zero-pair class sets that are lifts of the level-64 orbit have excess 112 / 136 and 112 / 128
          (64 lifts each), above the level-64 maximum 112, again a single-bit dependence (o026jt's "birth-level transients").
  (7) [T] The size of the one-bit gap is set by one more bit of the singles at the eighth-turn scale: at W = 80 (Galois-normalised pairs {1, 17}) it
          is 8 when the singles at 25 and 29 mod 32 agree in bit 5 and 24 when they differ (16 + 16 orbits); at W = 72 (pairs {1, 9}, singles
          {5, 37, x}) it is 8 for x = 21 mod 64 and 16 for x = 53 mod 64 (2 + 2).  Four named rows re-checked.
  (8) [T] The rotation zeros behind the bit (section 150's Lagrange inversion on all 184 lift-dependent orbits, scratch closeness128.py):
          non-octagon seeds keep kappa and move one unpaired zero by 1, 2 or 3 bytes ((32,8) -> (40,8) or (56,8) at W = 80); octagon seeds
          of type A switch between an escaped pair (kappa 104, rho -8) and an approaching zero or equal pair (kappa 96, rho = gap, closeness
          <= 48); octagon seeds of type B (28 orbits, gap 8) switch between generic (kappa 96, rho 0) and escaped (kappa 112, rho -8).
          Three named rows re-checked.
  (9) [T] The closed octagon formula of section 164 on every octagon seed orbit at 128 (Q = n/16 = 8 in m-units, d = 2^v2(m_s - m_c0)): 8Q = 64
          when the number of singles at the edge midpoints d = Q/2 is not one, 12Q - 4 = 92 when it is one and the other two closenesses agree,
          12Q - 8 d1 = 80 otherwise with d1 the larger of the other two (728 two-pair and 91 three-pair orbits, no exception).  Named rows.
Runtime: about 40 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402
from o026kj_rotation_pencil import energy, skeleton  # noqa: E402


def excess(C, cs, L):
    n = C.n
    ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
    return C.val(C.G(ks)) - (28 + n + min(energy(T, n) for T in itertools.combinations(cs, 5)))


if __name__ == "__main__":
    t0 = time.time()
    n = 128
    C = Cyc(n)
    cs = [1, 5, 13, 17, 33, 65, 97]                         # a two-pair octagon content-bound violator
    E = min(energy(T, n) for T in itertools.combinations(cs, 5))
    fl = 28 + n + E
    ex = excess(C, cs, 0)
    assert (E, ex, skeleton(C, cs)) == (96, 136, 92) and ex >= 2 * n - fl % n
    nb = {excess(C, [1, 5, 29, 69, 81, 93, 113], L) for L in range(0, 128, 3)}
    assert nb == {120, 136} and skeleton(C, [1, 5, 29, 69, 81, 93, 113]) == 68
    print(f"(1),(2) (1,5,13,17,33,65,97): E_min 96, excess 136 >= {2 * n - fl % n} (content bound fails), skeleton 92 = 3n/4 - 4 [{time.time() - t0:.0f} s]")
    # (4) one bit: the relative handedness of the two quarter turns
    for cs in ([1, 5, 13, 17, 33, 65, 97],):
        S = set(cs)
        ps = [c for c in cs if c < n // 2 and c + n // 2 in S]
        idx = {c: i for i, c in enumerate(cs)}
        o = [idx[ps[0]], idx[ps[0] + n // 2], idx[ps[1]], idx[ps[1] + n // 2]]
        by = {}
        for L in range(128):
            par = sum((L >> i) & 1 for i in o) % 2
            by.setdefault(par, set()).add(excess(C, cs, L))
        assert all(len(v) == 1 for v in by.values()), by
        print(f"(4) {cs}: excess by handedness parity {dict((k, sorted(v)) for k, v in by.items())}: one bit [{time.time() - t0:.0f} s]")
    # (5) binary dictionary
    for k in range(1, 2 * n, 4):
        assert (k * (1 + n // 2) - k) % (2 * n) == n // 2
        assert (k * (1 + n // 4) - k) % (2 * n) == (n // 4 if k % 8 == 1 else 5 * n // 4)
    s8 = 1 + n // 4
    zn = C.mono(2)
    assert galois(C, galois(C, zn, s8), s8) == galois(C, zn, 1 + n // 2) == C.scal(-1, zn)
    assert galois(C, zn, s8) == C.mul(C.mono(n // 2), zn)
    sq = C.mul(galois(C, zn, s8), galois(C, zn, s8))
    assert sq == C.scal(-1, C.mono(4))                      # (i zeta_n)^2 = -d
    print(f"(5) sigma flips bit M-1, sigma_8 steps the top two-bit counter, sigma_8^2 = sigma on zeta_n, sigma_8(zeta_n) = i zeta_n = sqrt(-d) [{time.time() - t0:.0f} s]")
    # (6) octave-rule transients
    for cs, vals in (([1, 5, 17, 41, 49, 97, 101], {112, 136}), ([1, 5, 9, 33, 37, 49, 81], {112, 128})):
        S = set(cs)
        assert not any(c < n // 2 and c + n // 2 in S for c in cs)
        got = {excess(C, cs, L) for L in range(0, 128, 9)}
        assert got == vals, (cs, got)
    print(f"(6) zero-pair lifts of the level-64 orbit: excess 112/136 and 112/128 [{time.time() - t0:.0f} s]")
    for cs, vals in (([1, 17, 21, 25, 29, 65, 81], {112, 120}), ([1, 17, 21, 25, 61, 65, 81], {112, 136}),
                     ([1, 5, 9, 21, 37, 65, 73], {120, 128}), ([1, 5, 9, 37, 53, 65, 73], {120, 136})):
        assert {excess(C, cs, L) for L in range(128)} == vals, cs
    print(f"(7) the gap's size is an eighth-turn bit of the singles: 8 / 24 at W = 80, 8 / 16 at W = 72 [{time.time() - t0:.0f} s]")
    from o026km_lagrange_pencil import pencil, newton

    def zeros(cs, L):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        co, Gs = pencil(C, ks)
        mu = min(v for (s_, v) in co.values() if v is not None)
        pts, roots = newton(C, ks, co)
        E = min(energy(T, n) for T in itertools.combinations(cs, 5))
        return C.val(Gs[1]) - (28 + n + E), mu - n - E, sorted((r for r in roots if r != 4), reverse=True)
    assert zeros([1, 5, 17, 33, 61, 65, 97], 0) == (144, 96, [48, 8]) and zeros([1, 5, 17, 33, 61, 65, 97], 1) == (96, 104, [0, -24])
    assert zeros([1, 9, 17, 25, 33, 65, 97], 0) == (96, 96, []) and zeros([1, 9, 17, 25, 33, 65, 97], 1) == (104, 112, [0, -16])
    assert zeros([1, 5, 9, 25, 29, 73, 89], 0) == (112, 80, [32, 8]) and zeros([1, 5, 9, 25, 29, 73, 89], 4) == (136, 80, [56, 8])
    print(f"(8) rotation zeros behind the bit: type A (escaped <-> (48,8)), type B (generic <-> escaped), W = 80 ((32,8) <-> (56,8)) [{time.time() - t0:.0f} s]")
    for cs, sk in (([1, 5, 25, 37, 69, 101, 113], 64), ([1, 5, 25, 37, 53, 69, 101], 92), ([1, 5, 25, 33, 65, 97, 113], 80),
                   ([1, 5, 33, 65, 81, 97, 113], 64), ([1, 33, 49, 65, 81, 97, 113], 64)):
        assert skeleton(C, cs) == sk, cs
    print(f"(9) the octagon formula: 64 / 92 / 80 / 64 / 64 on the named rows [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
