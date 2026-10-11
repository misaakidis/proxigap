"""o026kn -- the fold polar: the fold is the parent map of the rotation tree and acts on the rotation pencil as Graeffe root-squaring
(the norm over the eighth-turn fiber s -> -s), so the reduced certificate H = G/2 squares in 2-adic polar form, H(x^2) = omega H(x)^2 to many
digits, and content, residue, closeness of the rotation zeros and excess are fold invariants; seeds are where squaring lands on the zero
locus (framework note section 151).

Conventions of o026gi / o026kj: clock 2n, chiral k = 1 mod 4, G(x t) = t^(-2N) P_x(t^4) (section 147), eighth turn zeta_8 x = exponents
k + n/4, fold x -> x^2 = exponents 2k.  The folded configuration's pencil is taken over the rotations of x^2 by zeta_n = zeta_2n^2, so its
variable is u = s^2.

Claims.
  (1) [P] The rotation tree.  Rotating x by a clock steps is the node s = zeta^(4a) of the pencil; v(zeta^(4a) - 1) = 4 * 2^v2(a): the chiral
          translates (a = 0 mod 4) sit at 16 * 2^v2(a/4) from the configuration, the eighth turn (a = n/4) is the node s = -1 at distance n, the
          sibling of s = 1.  The fold sends t -> t^2, so s -> s^2 = u: it is the parent map of the tree, identifying the siblings s and -s, and
          v(s^2 - 1) = v(s - 1) + v(s + 1) = 2 v(s - 1) for v(s - 1) < n, so every distance below one turn is preserved in the folded level's
          own units (half the valuation).
  (2) [P] Gauss and Frobenius.  For Q(u) = P(s) P(-s) = E(u)^2 - u O(u)^2 (P(s) = E(s^2) + s O(s^2): one radix-2 butterfly of the
          coefficients, combined by the hyperbolic norm of the fold plane), content(Q) = 2 mu exactly (Gauss's lemma, the residue is
          Pbar(s) Pbar(-s) = Pbar(s)^2 != 0), and the residue of Q is Pbar(u) (Frobenius in F_2[s]: Pbar(s)^2 = Pbar(s^2)).  Checked.
  (3) [T] The fold is Graeffe on the pencil: 2 P_fold(u) = omega Q(u) to leading order coefficientwise, omega a fourth root of unity
          (+-1 on the level-64 rows, +-i on the level-128 row), every one of the N + 1 coefficients at the same depth, the defect deeper by
          48 and 56 (level 64) and 96 (level 128) on the named configurations, the same margins as claim 4 at the configuration;
          at a seed P_fold vanishes identically while Q does not, so the defect is the whole main term.  Since the residue field is F_2,
          leading-order agreement is the octave rule for every rotation of the configuration at once; the substance is the margin.
  (4) [T] The fold polar at the configuration: 2 G(x^2) = omega G(x)^2 with omega a fourth root of unity (-1 or -i in the samples), to
          relative depth 48..60 at level 64 (22 non-seeds) and 16..124 at level 128 (20 non-seeds; the small margins 16, 32 only with one
          quarter-turn pair), scratch run foldsq.py; and G(zeta_8 x) = -i G(x) to relative depth exactly n - 4 on the named rows (the eighth
          turn is the sibling node at distance n and the generic rotation zeros sit at distance 4, so the ratio is 1 mod pi^(n - 4)).  With
          H = G/2: H(x^2) = omega H(x)^2, |H(x^2)|_2 = |H(x)|_2^2 and the unit part squares: the fold is z -> z^2 in 2-adic polar form.
  (5) [P] given (3) for content and residue, [D] for the zeros (they follow the squares to the precision of the margin): the folded pencil has content 2 mu - n (level n units), i.e. mu - n/2 in its own units, so the content excess kappa
          is fold-invariant; its residue is Pbar (escapes, residue s(s+1)^5, persist); its zeros are the squares of the zeros, so a closeness
          c < n is preserved in own units and rho is fold-invariant; a zero within one turn of the configuration (c >= n) is where the
          eighth-turn sibling and the configuration disagree, and is the only way the polar law can break off seeds.
Runtime: about 10 s.  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def pencil(C, ks, step):
    """Pencil coefficients of the configuration ks (mod 2n) over the rotations by zeta^(step m)."""
    n, N2 = C.n, 2 * C.n
    M, N = N2 // step, len(ks)
    vals = [C.G([(k + step * m) % N2 for k in ks]) for m in range(M)]
    out = []
    for j in range(N + 1):
        d = 4 * j - 2 * N
        s = [0] * n
        for m in range(M):
            s = C.add(s, C.mul(C.mono((-step * m * d) % N2), vals[m]))
        assert all(c % M == 0 for c in s)
        out.append([c // M for c in s])
    return out


def polymul(C, a, b):
    out = [[0] * C.n for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = C.add(out[i + j], C.mul(x, y))
    return out


def graeffe(C, P):
    E, O = P[0::2], P[1::2]
    Q = [[0] * C.n for _ in range(len(P))]
    for j, c in enumerate(polymul(C, E, E)):
        Q[j] = C.add(Q[j], c)
    for j, c in enumerate(polymul(C, O, O)):
        Q[j + 1] = C.sub(Q[j + 1], c)
    return Q


def content(C, P):
    vs = [C.val(c) for c in P]
    mu = min(v for v in vs if v is not None)
    return mu, "".join("1" if v == mu else "0" for v in vs)


def best_margin(C, target, base):
    """max over omega in mu_4 of v(target - omega base) - v(base)."""
    n = C.n
    return max((C.val(C.sub(target, C.mul(C.mono(e * n // 2), base))) or 10 ** 6) - C.val(base) for e in range(4))


if __name__ == "__main__":
    t0 = time.time()
    # (1) tree distances
    for n in (64, 128):
        C = Cyc(n)
        for a, d in ((4, 16), (8, 32), (12, 16), (n // 4, n), (1, 4), (2, 8)):
            assert C.val(C.sub(C.mono(4 * a), C.mono(0))) == d, (n, a)
        s = C.mono(4 * 3)
        assert C.val(C.sub(C.mul(s, s), C.mono(0))) == 2 * C.val(C.sub(s, C.mono(0)))
    print(f"(1) rotation tree: chiral translates at 16 * 2^v2, eighth turn = sibling at distance n, squaring doubles distances below a turn [{time.time() - t0:.0f} s]")
    # (2), (3) pencil level
    C64 = Cyc(64)
    rows = (([1, 13, 41, 57, 85, 101, 117], 64, 48), ([5, 9, 29, 45, 81, 93, 117], 64, 56))
    for ks, n, margin in rows:
        C = C64
        P = pencil(C, ks, 1)
        Q = graeffe(C, P)
        mu, res = content(C, P)
        muQ, resQ = content(C, Q)
        assert muQ == 2 * mu and resQ == res, ("claim 2", ks, mu, muQ, res, resQ)
        F = pencil(C, [(2 * k) % (2 * n) for k in ks], 2)
        twoF = [C.scal(2, f) for f in F]
        assert [C.val(a) for a in twoF] == [C.val(b) for b in Q], ("claim 3 depths", ks)
        best = max(min(C.val(C.sub(a, C.mul(C.mono(e * n // 2), b))) for a, b in zip(twoF, Q)) for e in range(4))
        assert best - muQ == margin, ("claim 3 margin", ks, best - muQ)
    seed = [1, 33, 17, 49, 5, 9, 21]
    F = pencil(C64, [(2 * k) % 128 for k in seed], 2)
    assert all(not any(c) for c in F) and content(C64, graeffe(C64, pencil(C64, seed, 1)))[0] > 0
    print(f"(2)-(3) level 64: content(Q) = 2 mu, residue(Q) = residue(P); 2 P_fold = omega Q coefficientwise, defect 48 and 56 deeper; seed: P_fold = 0 [{time.time() - t0:.0f} s]")
    C128 = Cyc(128)
    ks = [1, 13, 41, 57, 85, 101, 117]
    P = pencil(C128, ks, 1)
    Q = graeffe(C128, P)
    F = pencil(C128, [(2 * k) % 256 for k in ks], 2)
    eps = C128.mono(64)  # omega = i
    twoF = [C128.scal(2, f) for f in F]
    epsQ = [C128.mul(eps, q) for q in Q]
    assert [C128.val(a) for a in twoF] == [C128.val(b) for b in epsQ] == [384] * 8
    assert min(C128.val(C128.sub(a, b)) for a, b in zip(twoF, epsQ)) == 480
    print(f"(3) level 128: all eight coefficients at 384 on both sides, defect at 480 (96 deeper) [{time.time() - t0:.0f} s]")
    # (4) fold polar at the configuration
    named = ((64, [1, 13, 41, 57, 85, 101, 117], 48, 48), (64, [5, 9, 29, 45, 81, 93, 117], 56, 56),
             (128, [1, 13, 41, 57, 85, 101, 117], 96, 96), (128, [1, 9, 37, 45, 77, 97, 213], 96, 96))
    for n, ks, msq, mpart in named:
        C = C64 if n == 64 else C128
        N2 = 2 * n
        g, g8, gf = C.G(ks), C.G([(k + n // 4) % N2 for k in ks]), C.G([(2 * k) % N2 for k in ks])
        two = C.scal(2, gf)
        assert C.val(two) == 2 * C.val(g) and C.val(g8) == C.val(g)  # the octave rule and the sibling's depth
        assert best_margin(C, two, C.mul(g, g)) == msq and best_margin(C, two, C.mul(g, g8)) == mpart, (n, ks)
        assert C.val(C.sub(g8, C.mul(C.mono(3 * n // 2), g))) - C.val(g) == n - 4, (n, ks)
    print(f"(4) 2 G(x^2) = omega G(x)^2 to 48, 56 (level 64) and 96, 96 (level 128) digits; G(zeta_8 x) = -i G(x) to exactly n - 4 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
