"""o026nn -- the proof chain read through the 2-adic Pascal triangle: Lucas (Pascal modulo 2, the Sierpinski triangle) carries every
carry-free statement, Kummer (v2 of a binomial = the number of binary carries) carries the turns, and the one carry left in the chain is the
Witt carry delta of the fold's Frobenius lift (framework note section 201).

Claims.
  (1) [P] Lucas.  In F_2[[pi]] a point x = (1 + pi)^k has the expansion sum_(j subset of k) pi^j: row k of Pascal's triangle modulo 2.  Its first
      entry after the leading 1 sits at 2^v2(k), the chord energy of sections 182, 191; and row 2k is row k spread out (Frobenius,
      (1 + pi)^(2k) = (1 + pi^2)^k), the Sierpinski self-similarity, which is the fold.  Checked for k < 2000 and k < 300.
  (2) [P] Kummer.  v2 C(a + b, a) = the number of carries when a and b are added in binary.  An even binomial costs a turn (section 191 claim 5)
      for exactly this reason: each carry is one factor 2.  Checked for a, b < 300.
  (3) [P] The Witt carry of the fold.  With phi(P)(x) = P(x^2) (the fold) and delta P = (phi P - P^2)/2 on Laurent polynomials,
          delta(a + b) = delta a + delta b - a b,      delta(eta) = -1,
      so delta is the 2-derivation (Fermat quotient) whose failure to be additive is the product a b, the AND of the two digits: the carry of
      binary addition, i.e. the second Witt coordinate.  delta(eta) = -1 is the -2 of the double-angle formula eta(x^2) = eta^2 - 2, i.e. the
      middle entry C(2, 1) = 2 of row 2.  Two half-turn carries make one turn: (1 - i)^2 = -2i.  Checked on 200 random Laurent polynomials.
  (4) [D] The map.  Lucas side (carry-free): the survivors, parity, square-wave moments, Mahler cube sums, the cube law and the moment
      formula, and the twist-free model F0 in F_2[[pi]] in which (W*) and (D) are now stated (sections 182, 190-198).  Kummer / Witt side: the
      turn of the floor (2 = prod (1 - x), section 191) and the octave inequality v(delta Psi) > 2 v(Psi) - n (section 199).  So the chain is
      Lucas everywhere plus one inequality on a Witt carry.
Runtime: about 2 s.  The prize is not proved.
"""
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def carries(a, b):
    return bin(a).count("1") + bin(b).count("1") - bin(a + b).count("1")


def lmul(a, b):
    out = {}
    for i, c in a.items():
        for j, d in b.items():
            out[i + j] = out.get(i + j, 0) + c * d
    return {k: v for k, v in out.items() if v}


def ladd(a, b, s=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v}


def delta(a):
    d = ladd({2 * k: v for k, v in a.items()}, lmul(a, a), -1)
    assert all(v % 2 == 0 for v in d.values())
    return {k: v // 2 for k, v in d.items()}


if __name__ == "__main__":
    t0 = time.time()
    # (1) Lucas: the first odd entry of row k after the 1 is at 2^v2(k); row 2k is row k spread out
    assert all(next(j for j in range(1, k + 1) if comb(k, j) % 2) == 2 ** v2(k) for k in range(1, 2000))
    assert all([comb(2 * k, j) % 2 for j in range(2 * k + 1)] == [comb(k, j // 2) % 2 if j % 2 == 0 else 0 for j in range(2 * k + 1)]
               for k in range(1, 300))
    print(f"(1) Lucas: first odd entry at 2^v2(k) (the chord energy); row 2k = row k spread (the fold) [{time.time() - t0:.0f} s]")
    # (2) Kummer
    assert all(v2(comb(a + b, a)) == carries(a, b) for a in range(1, 300) for b in range(1, 300))
    print(f"(2) Kummer: v2 C(a + b, a) = number of binary carries [{time.time() - t0:.0f} s]")
    # (3) the Witt carry of the fold
    random.seed(1)
    for _ in range(200):
        a = {k: v for k, v in {random.randrange(-6, 7): random.randrange(-3, 4) for _ in range(5)}.items() if v}
        b = {k: v for k, v in {random.randrange(-6, 7): random.randrange(-3, 4) for _ in range(5)}.items() if v}
        assert delta(ladd(a, b)) == ladd(ladd(delta(a), delta(b)), lmul(a, b), -1)
    assert delta({1: 1, -1: 1}) == {0: -1}
    C = Cyc(64)
    one, I = C.mono(0), C.mono(32)
    assert C.mul(C.sub(one, I), C.sub(one, I)) == C.scal(-2, I)
    print(f"(3) delta(a + b) = delta a + delta b - a b; delta(eta) = -1; (1 - i)^2 = -2i [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
