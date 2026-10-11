"""o026mh -- the proof chain of the core statement as of section 178: anchors of every link re-checked (framework note section 178).

Target (CORE2): for every odd N >= 5 and every n = 2^M >= 32, every configuration of N chiral points (k = 1 mod 4) with no two opposite has
G != 0; with it, a depth bound excess < (5/2) n + B(n).

Anchors re-checked here (each a small exact computation; the full checks are in the harnesses named):
  (1) [P] five-point lemma: v(G_5) = n + 20 + E for a five-point configuration (Theorems note; o026ic claim 2).
  (2) [P] antipodal factorisation G_N(x, -x, rest) = -(2 - eta^2)^2 G_(N-2)(rest) (section 116, o026jf).
  (3) [P] newborn recursion and gap: excess_(n/2)(X^2) = gap + excess_(N-2)(rest^2), 0 <= gap <= 5n/4 (section 166, o026lp).
  (4) [T] octave rule, regular class: Graeffe margin positive (sections 151, 166, o026kn, o026lp claim 7).
  (5) [P]/[T] seed dichotomy: a dominated seed is nonzero with v(G) = v(h0) (section 173, o026lz).
  (6) [P]/[T] parity law of openings: an odd number of cheapest openings gives the exact skeleton (section 176, o026mf).
  (7) [P] the multi-pair newborn (N >= 9): G_9(a, -a, b, -b, rest5) = (2 - eta_a^2)^2 (2 - eta_b^2)^2 G_5(rest5), section 116 applied twice
          (section 178 addendum, item 5).
Runtime: about 5 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def emin(S, n):
    return min(energy(T, n) for T in itertools.combinations(S, 5))


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    # (1) five-point lemma
    for ks in ([1, 9, 21, 45, 101], [5, 13, 29, 61, 85]):
        assert C.val(C.G(ks)) == n + 20 + energy(ks, n)
    # (2) antipodal factorisation (N = 7 -> 5)
    x, rest = 13, [1, 21, 45, 61, 117]
    eta = C.add(C.mono(x), C.mono(-x))
    hole = C.sub(C.scal(2, C.mono(0)), C.mul(eta, eta))
    assert C.G([x, x + n] + rest) == C.scal(-1, C.mul(C.mul(hole, hole), C.G(rest)))
    print(f"(1),(2) five-point lemma and antipodal factorisation [{time.time() - t0:.0f} s]")
    # (3) newborn recursion at 128 -> 64
    C128 = Cyc(128)
    X = [1, 5, 25, 69, 97, 113, 125]
    f = [k % 128 for k in X]
    rest2 = [f[i] for i in range(7) if X[i] not in (5, 69)]
    gap = emin(rest2, 64) - emin(f, 64)
    ex = lambda Cc, ks, m: Cc.val(Cc.G([k % (2 * m) for k in ks])) - (4 * len(ks) + m + emin(ks, m))
    assert ex(C128, X, 128) == ex(C, f, 64) == gap + ex(C, rest2, 64) and 0 <= gap <= 5 * 128 // 4
    print(f"(3) newborn recursion: excess {ex(C128, X, 128)} = gap {gap} + 0 [{time.time() - t0:.0f} s]")
    # (4) Graeffe margin on a regular row at 128
    ks = [1, 5, 25, 69, 97, 113, 125]
    g, g8, gf = C128.G(ks), C128.G([(k + 32) % 256 for k in ks]), C128.G([(2 * k) % 256 for k in ks])
    main, two = C128.mul(g, g8), C128.scal(2, gf)
    assert max((C128.val(C128.sub(two, C128.mul(C128.mono(e * 64), main))) or 10 ** 6) - C128.val(main) for e in range(4)) > 0
    print(f"(4) Graeffe margin positive on a regular row [{time.time() - t0:.0f} s]")
    # (5) dominated seed
    cs = [1, 5, 25, 33, 37, 49, 61]
    G = C.G(cs)
    k2 = list(cs)
    k2[cs.index(33)] = 1 + n
    h0 = C.G(k2)
    assert C.val(C.sub(G, h0)) > C.val(h0) == C.val(G)
    print(f"(5) dominated seed {cs}: v(G) = v(h0) = {C.val(G)} [{time.time() - t0:.0f} s]")
    # (6) parity law of openings: an odd (three-way) tie is exact
    cs = [1, 5, 17, 25, 33, 49, 53, 57, 61]
    eta = [C.add(C.mono(k), C.mono(-k)) for k in cs]
    s = [0] * n
    for B in itertools.combinations(range(9), 5):
        r = C.mono(0)
        for i, j in itertools.combinations(B, 2):
            r = C.mul(r, C.sub(eta[i], eta[j]))
        s = C.add(s, r)
    sk = C.val(s) - 20 - emin(cs, n)
    S = set(cs)
    P = [(c, c + 32) for c in cs if c < 32 and c + 32 in S]
    sing = [c for c in cs if c not in {x for pq in P for x in pq}]
    ops = sorted(energy(sing + list(pq), n) for pq in P)
    assert ops.count(ops[0]) == 3 and sk == ops[0] - emin(cs, n)
    print(f"(6) three-way tie of openings: skeleton {sk} = cheapest opening - E_min [{time.time() - t0:.0f} s]")
    a_, b_, rest5 = 13, 41, [1, 21, 45, 61, 117]

    def hole_of(k):
        e = C.add(C.mono(k), C.mono(-k))
        return C.sub(C.scal(2, C.mono(0)), C.mul(e, e))
    lhs = C.G([a_, a_ + n, b_, b_ + n] + rest5)
    rhs = C.mul(C.mul(C.mul(hole_of(a_), hole_of(a_)), C.mul(hole_of(b_), hole_of(b_))), C.G(rest5))
    assert lhs == rhs and lhs != [0] * n
    print(f"(7) multi-pair newborn: G_9 with two antipodal pairs = (2 - eta_a^2)^2 (2 - eta_b^2)^2 G_5(rest), nonzero [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
