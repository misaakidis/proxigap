"""o026nz -- the root approximation on the section-110 orbit: the Hensel square root of the norm product, the two distances of the
anti-certificate to the two roots, the lift accidents as the square sign patterns, the losses as non-squares one digit under Hensel's bound,
and the square class as an affine function of the orientation bits (framework section 212).

Setting (sections 49, 57, 211).  M~ = -N(q1) N(q~2)/y in K = Q_2(zeta_(n/2)); in the square case M~ = m^2 and T~^2 = -y (m - D)(m + D), so the excess
over the tie is e_tie = [v(D - m) + v(D + m)]/2 - v(m).  The square root is built by the Hensel peel (o026ny) continued past 2e by the correction
s -> s(1 + pi^(v - e)).  The orbit (1, 5, 9, 17, 33, 37, 49) at level 64 has three quarter-turn pairs (1, 33), (5, 37), (17, 49); its sixteen
sign patterns add 64 to the last four points with bits (l1, l2, l3, l4).

Claims.
  (1) [T] the sixteen patterns fall into three classes.  l1 = 0 and l2 != l4 (four patterns): M~ is a square, the certificate is deeper than its
          carry-free order (v(G) - n = 212, 212, 228, 220 against j0 = 196: the lift accidents of section 200), e_tie = 68, 68, 84, 76 > n, and
          D sits within 72, 72, 104, 88 level-n units of one root while the other root is at exactly one turn, 64, so that e_tie is the mean of
          the two distances.  l1 = 1 and l2 = l4 (four patterns): non-squares with e_tie = 52, carry-free orders 228, 220, 212, 212 above the
          depth 196 (clusters beyond the circle, the losses of section 200), one digit under Hensel's one-turn bound.  The other eight: depth 164
          = j0, e_tie = 20, non-squares.
  (2) [P] in the square case e_tie = [v(D - m) + v(D + m)]/2 - v(m) exactly, and the far root is at one turn exactly because D + m = (D - m) + 2m
          with v(D - m) > v(2m); the near root's distance is e_tie + (e_tie - n): 72 = 68 + 4, 104 = 84 + 20, 88 = 76 + 12.
  (3) [T] with o1 = l2 and o3 = l1 xor l4 the orientations of the two same-class pairs (1, 33) and (17, 49), and l1 the half-turn translation
          of the pair (17, 49): o1 xor o3 = 0 is the plain class; o1 xor o3 = 1 is the square (accident) when l1 = 0 and the loss when l1 = 1
          (section 110's orientation-parity law with its second bit named); l3 never enters.
  (4) [T] the two five-point squares at 64, (5, 21, 25, 93, 117) and (13, 25, 65, 105, 121): e_tie = 68, distances 72 and 64, no accident
          (depth = j0 = 124): a square without a tie, the root approximation being the whole excess.
  (5) [T] census: on 96 random seven-point sets at 64 and 128 with 0..3 quarter-turn pairs (12 each) the squares are two-pair seeds with
          e_tie = n + 4 (three) or n + 12 (one), near-root distance 2 e_tie - n, and no accident (depth = j0); non-squares have e_tie <= n - 12;
          e_tie is 4 mod 8 in the tie case and 0 in the no-tie case.
Runtime: about 1 min.
"""
import itertools
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from o026gi_coset_law import Cyc
import o026ny_fold_plane_radii as ny
from o026nr_mod2_closed_form import psibar_t

def sqrt_hensel(K, u, e, extra=40):
    """square root of a unit u (if square): continue the peel beyond 2e by Newton-type correction; returns s with v(u - s^2) >= 2e + extra, or None."""
    s = K.mono(0); pi = K.sub(K.mono(1), K.mono(0))
    def pw(k):
        p = K.mono(0)
        for _ in range(k): p = K.mul(p, pi)
        return p
    while True:
        r = K.sub(u, K.mul(s, s)); v = K.val(r)
        if v is None or v >= 2 * e + extra: return s
        if v < 2 * e:
            if v % 2: return None
            s = K.add(s, K.mul(s, pw(v // 2)))
        elif v == 2 * e: return None
        else:
            # v > 2e: correction delta with 2 s delta ~ r: delta = r/(2s): v(delta) = v - e; use delta = s * pi^(v - e) * c with residue match:
            # (s + d)^2 - s^2 = 2 s d + d^2; take d = s * pi^(v-e): 2 s d has valuation e + (v - e) = v ok, d^2 valuation 2v - 2e > v.
            s = K.add(s, K.mul(s, pw(v - e)))

def analyse_root(n, ks):
    C = Cyc(n); K = Cyc(n // 4); e = n // 4
    q1, q2t = ny.pell_coords(C, ks)
    A1, B1 = ny.channels(C, q1); A2, B2 = ny.channels(C, q2t)
    y = K.mono(1)
    N1 = K.sub(K.mul(A1, A1), K.mul(y, K.mul(B1, B1))); N2 = K.sub(K.mul(A2, A2), K.mul(y, K.mul(B2, B2)))
    T = K.sub(K.mul(A1, A2), K.mul(y, K.mul(B1, B2))); D = K.sub(K.mul(A1, B2), K.mul(A2, B1))
    yinv = K.scal(-1, K.mono(K.n - 1)); M = K.scal(-1, K.mul(K.mul(N1, N2), yinv))
    vM = K.val(M); vD = K.val(D); vT = K.val(T)
    um = ny.div_pi(K, M, vM)
    s = sqrt_hensel(K, um, e)
    out = dict(vG=n + 4 * vT, j0=psibar_t(ks).ordp1(), e_tie=4 * (vT - vM // 2), square=s is not None)
    if s is not None:
        # m = pi^(vM/2) * s ; distances v(D - m), v(D + m) in level-n units
        pi = K.sub(K.mono(1), K.mono(0)); m = s
        for _ in range(vM // 2): m = K.mul(m, pi)
        out['v(D-m)'] = 4 * (K.val(K.sub(D, m)) - vM // 2); out['v(D+m)'] = 4 * (K.val(K.add(D, m)) - vM // 2)
    return out

if __name__ == "__main__":
    base = [1, 5, 9, 17, 33, 37, 49]
    n = 64
    classes = {"square": [], "loss": [], "inside": []}
    for lifts in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [k + 64 * l for k, l in zip(base[3:], lifts)]
        r = analyse_root(n, ks)
        l1, l2, l3, l4 = lifts
        depth = r['vG'] - n
        if r['square']:
            near, far = max(r['v(D-m)'], r['v(D+m)']), min(r['v(D-m)'], r['v(D+m)'])
            assert far == n and r['e_tie'] == (near + far) // 2 and near == 2 * r['e_tie'] - n   # claim 2
            assert depth > r['j0'] and r['e_tie'] > n                                              # a lift accident, beyond one turn
            assert l1 == 0 and l2 != l4                                                             # claim 3
            classes["square"].append((lifts, depth, r['j0'], r['e_tie'], near))
        elif r['j0'] > depth:
            assert r['e_tie'] == 52 < n and l1 == 1 and l2 == l4
            classes["loss"].append((lifts, depth, r['j0'], r['e_tie']))
        else:
            assert depth == r['j0'] == 164 and r['e_tie'] == 20
            classes["inside"].append(lifts)
    assert len(classes["square"]) == 4 and len(classes["loss"]) == 4 and len(classes["inside"]) == 8
    print("claim 1-3: squares (lifts, depth, j0, e_tie, near-root distance):", classes["square"])
    print("           losses (lifts, depth, j0, e_tie):", classes["loss"])
    print("           inside:", len(classes["inside"]), "patterns at depth 164")
    for ks in ([5, 21, 25, 93, 117], [13, 25, 65, 105, 121]):
        r = analyse_root(n, ks)
        assert r['square'] and r['e_tie'] == 68 and {r['v(D-m)'], r['v(D+m)']} == {72, 64} and r['vG'] - n == r['j0'] == 124, (ks, r)
    print("claim 4: the five-point squares at 64 have e_tie = 68 with distances 72 and 64 and no tie")
    import random
    rng = random.Random(212)
    v2 = lambda x: (x & -x).bit_length() - 1
    tally = []
    for n2 in (64, 128):
        for pairs in (0, 1, 2, 3):
            got = 0
            while got < 12:
                ks = sorted(rng.sample(range(1, 2 * n2, 4), 7))
                if len({k % n2 for k in ks}) < 7:
                    continue
                if sum(1 for a, b in itertools.combinations(ks, 2) if 2 ** v2(a - b) == n2 // 2) != pairs:
                    continue
                got += 1
                r = analyse_root(n2, ks)
                assert r['e_tie'] == 0 or r['e_tie'] % 8 == 4, (ks, r)   # 4 odd in the tie case, 0 in the no-tie case
                if r['square']:
                    near = max(r['v(D-m)'], r['v(D+m)'])
                    assert pairs == 2 and r['e_tie'] > n2 and near == 2 * r['e_tie'] - n2 and r['vG'] - n2 == r['j0'], (ks, r)
                    tally.append((n2, ks, r['e_tie'] - n2))
                else:
                    assert r['e_tie'] <= n2 - 12, (ks, r)
    assert tally
    print(f"claim 5: census of 96 sets: squares (n, ks, e_tie - n) = {tally}, all two-pair seeds, near root 2 e_tie - n, no accident; non-squares <= n - 12; e_tie = 4 mod 8 or 0")
    print("o026nz: all claims hold. The prize is not proved.")
