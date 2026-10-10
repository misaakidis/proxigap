"""o026il -- the plot folds into one vector: the dihedral group of the square on the vector angle (framework note section 96).
Runtime about 60 s.

Archimedean (the chiral plot).  A point zeta_{2n}^k, k odd, is a vector at angle alpha = pi k / n.  The dihedral group D4 of the hole square
acts on alpha by alpha -> alpha + j pi/2 (rotations) and alpha -> j pi/2 - alpha (reflections: the sign flip j = 0, the diagonal flip j = 1).
(1) [P] The Klein class {+-k + j n/2} is exactly the D4-orbit of the line through zeta^k; each class has one representative line in the
    wedge 0 < alpha < pi/4 (one odd k < n/4), and there are n/8 classes.
(2) [P] The glued wave W(alpha) = min(|tan alpha|, |cot alpha|) is D4-invariant, and sin 2 alpha = +- 2W/(1 + W^2), cos 4 alpha = 1 - 8W^2/(1+W^2)^2
    are the invariant harmonics; the pair (tan, cot) transforms in the two-dimensional representation: sign flip -> (-tan, -cot),
    diagonal flip -> (cot, tan), quarter turn -> (-cot, -tan).  The depth d = |log2 tan alpha| (octaves from the diagonal) is the
    folded coordinate; the accident zone of threshold 2^-k is d >= k.
Fold plane (the certificate's vector Z = T + zeta_n D, hyp^2 = N(Z) = T^2 - d D^2, d = zeta_{n/2}).
(3) [T] The quarter turn of the configuration, global (all k -> k + n/2) or on one point (a change of lift), left (exc_T, exc_D) unchanged on
    40 random configurations (N = 5, 7) at level 64, all of them tie cases (exc_D = 0): the lifts never made the anti-certificate the deep leg.
    (Section 67 found lift-dependent excesses in the rare capped tail; the sample here is generic, and the claim is about the legs, not the value.)
(4) [P]/[T] The diagonal flip is not an isometry of the fold plane: swapping the legs sends the form T^2 - d D^2 to D^2 - d T^2.  Composed with the
    plane's conjugation kappa (d -> 1/d) it is a similarity: Z* = kappa(D) + zeta_n kappa(T) has N(Z*) = -d kappa(N(Z)) exactly, so it swaps
    v(sec) and v(csc), i.e. exc_T <-> exc_D, and the D4-invariant of the vector angle, v(sin 2 phi) - n = exc_T + exc_D = max(exc_T, exc_D),
    is the excess.  Checked exactly on the same 40 configurations.
"""
import random
import sys
from mpmath import mp, mpf, pi, tan, cot, sin, cos, fabs, log
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026hf_conjugation_parity import kappa  # noqa: E402
mp.dps = 30


def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


def W(a):
    return min(fabs(tan(a)), fabs(cot(a)))


# (1), (2)
for n in (16, 32, 64, 128):
    chir = range(1, 2 * n, 4)
    classes = set(klein(k, n) for k in chir)
    wedge = [k for k in range(1, n // 4, 2)]            # 0 < pi k / n < pi/4
    assert len(classes) == n // 8 == len(wedge)
    assert sorted(klein(k, n) for k in wedge) == sorted(classes)   # one representative per class in the wedge
    for k in wedge:
        a = pi * k / n
        for j in range(4):
            for b in (a + j * pi / 2, j * pi / 2 - a):
                assert fabs(W(b) - W(a)) < mpf(10) ** -25
                assert fabs(fabs(sin(2 * b)) - 2 * W(a) / (1 + W(a) ** 2)) < mpf(10) ** -25
                assert fabs(cos(4 * b) - (1 - 8 * W(a) ** 2 / (1 + W(a) ** 2) ** 2)) < mpf(10) ** -25
        assert fabs(tan(-a) + tan(a)) < 1e-25 and fabs(tan(pi / 2 - a) - cot(a)) < 1e-25 and fabs(tan(a + pi / 2) + cot(a)) < 1e-25
print("(1),(2) Klein classes = D4-orbits, one representative per wedge; W, sin 2a, cos 4a invariant; (tan, cot) is the 2-dim representation")


def legs(C, ks):
    N, d = len(ks), C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    w = C.val(q1) + C.val(q2t)
    return T, D, C.val(T) - w, C.val(D) - w


n = 64
C = Cyc(n)
d, zn = C.mono(4), C.mono(2)
chir = list(range(1, 2 * n, 4))
classes = sorted(set(klein(k, n) for k in chir))
rng = random.Random(7)
cases = {"tie": 0, "no-tie": 0}
for N in (5, 7):
    for _ in range(20):
        cls = rng.sample(classes, N)
        ks = [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]
        T, D, eT, eD = legs(C, ks)
        assert min(eT, eD) == 0
        cases["tie" if eD == 0 else "no-tie"] += 1
        # (3) lifts
        rot = [(k + n // 2) % (2 * n) for k in ks]
        one = ks[:]
        idx = rng.randrange(N)
        one[idx] = (one[idx] + n // 2) % (2 * n)
        for ks2 in (rot, one):
            _, _, eT2, eD2 = legs(C, ks2)
            assert (eT2, eD2) == (eT, eD), (ks, ks2, (eT, eD), (eT2, eD2))
        # (4) similarity
        NZ = C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
        Ts, Ds = kappa(C, D), kappa(C, T)
        NZs = C.sub(C.mul(Ts, Ts), C.mul(d, C.mul(Ds, Ds)))
        assert NZs == C.scal(-1, C.mul(d, kappa(C, NZ))), ks
        w = (C.val(NZ)) // 2
        assert C.val(NZs) == C.val(NZ) and (C.val(Ts) - w, C.val(Ds) - w) == (eD, eT)
        vsin = n + C.val(T) + C.val(D) - C.val(NZ)
        assert vsin - n == eT + eD == max(eT, eD)
print("(3) lifts (global and single quarter turns) leave (exc_T, exc_D) unchanged on 40 configurations; cases", cases)
print("(4) N(kappa D + zeta_n kappa T) = -d kappa(N(Z)) exactly; the flip swaps the excesses; v(sin 2phi) - n = exc_T + exc_D = max")
print("o026il OK")
