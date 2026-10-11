"""o026nq -- the coefficient side of the zero confinement H (section 202): the carry ladder of the certificate series, the confinement
located in the second Witt digit (where the pieces are squares), the square root as the unfolded configuration's carry-free certificate, and
H as the fold's delta-carry inequality on the whole valid annulus (framework note section 203).

Conventions of o026nl (section 200): g = g_k(pi) = Psi((1 + pi)^k) in Z[[pi]], j0 its first odd coefficient (the Weierstrass degree), d the
finest chord max 2^v2(k_a - k_b), "collision-free" = no quarter-turn pair at the level; v_m(f) = min_j (v2(f_j) + j/m) its valuation on the
circle of level m.  T1 = q2 Dq1 - q1 Dq2 (D = sum xbar_c d/d eta_c), T2 its second Hasse order, Z = q2 R1 - q1 R2 with R = (q^- - q^+)/4 the
J^2-sign term (proxigap-88's mod-4 formula).

Claims (all [T] on collision-free configurations at level 64, random lifts; named rows re-checked here; scratch runs ladder.py, ladder2.py,
hasse3.py, hasse4.py, hasse5.py, digits.py, unfold2.py, deltaring.py):
  (1) The carry ladder: j0 - ord(g mod 2^t) <= (t - 1) d for t = 2..5, with equality at some t on every row (a chord factor
      (1 + pi)^D + 1 saturates it: constant term 2, first odd coefficient at D = 2^v2(D')).  Products of chord factors keep every Newton slope
      >= 1/d; only the committee sum can break it.
  (2) The first-order Wronskian does not confine: T1 == Psi mod 2 (same j0), but on many rows T1's top zero lies beyond d (22 or 30 for
      d = 16; 38 to 70 for d = 32 in scratch ladder2.py), while Psi's top zero is never beyond d.  The confinement is in the second digit:  Psi == -T1 + 2 (T2 + Z + ((N - 1)/2) q1^2)  (mod 4).
  (3) Squares: Psi mod 2 and T2 + Z (mod 2) are squares in F_2[[pi]] (even powers only), and the second binary digit of Psi below j0 is a
      square too; T2 + Z ties with T1's carry digit and the sum starts at j0 - d.  So the second rung is a Frobenius statement.
  (4) The square root is the unfolded configuration: with w = (1 + pi)^((k - 1)/2), every chiral letter is (1 + pi)^-1 times a square,
      eta = (1 + pi)^-1 ((1 + pi) w + 1/w)^2 and xbar = (1 + pi)^-1 (1/w)^2, with the same unit for every point; the root letters
      (1 + pi) w + 1/w and 1/w are (1 + varpi) times the letters of sqrt X (varpi^2 = pi); and sqrt(Psi mod 2) = (1 + pi)^e F0(root letters)
      mod 2 exactly (e between -138 and -134).
  (5) H as the fold's carry inequality.  With the delta-ring identity of the fold, g(phi(pi)) = g(pi)^2 + 2 delta g(pi), phi(pi) = 2 pi + pi^2
      (so g o phi = g_(2k)):  1 + v_m(delta g) > 2 v_m(g) for every level m > 2d, a tie at m = 2d, failures below.  [P] equivalence: at a point
      of level m, phi lands at level m/2, so the inequality at m says "no zero of g between levels m/2 and m"; the intervals (m/2, m), m > 2d,
      cover (d, infinity).  So H is the octave inequality of section 199 continued from the dyadic fold points to the whole valid annulus, and
      the tie at 2d is the fold landing on the chord zeros at level d.
Runtime: about 20 s.  The prize is not proved.
"""
import glob
import importlib.util
import itertools
import random
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
spec = importlib.util.spec_from_file_location("nl", glob.glob(__file__.rsplit("/", 1)[0] + "/o026nl_*.py")[0])
nl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nl)

v2 = lambda x: (x & -x).bit_length() - 1
K = 3


def lmul(S, A, B):
    out = [[0] * S.M for _ in range(K)]
    for i in range(K):
        for j in range(K - i):
            if any(A[i]) and any(B[j]):
                out[i + j] = S.add(out[i + j], S.mul(A[i], B[j]))
    return out


def ladd(S, A, B, s=1):
    return [S.add(a, S.scal(s, b)) for a, b in zip(A, B)]


def pell_lam(S, alph, wts):
    """Pell coordinates over Z[[pi]][s]/(s^3) with letters alph + s * wts: q = q0 + s Dq + s^2 D^[2] q."""
    z = [0] * S.M
    one = [1] + [0] * (S.M - 1)
    Z, ONE = [z] * K, [one] + [z] * (K - 1)
    a, b, e = Z, ONE, [ONE, Z, Z, Z]
    for al, w in zip(alph, wts):
        v = [al, w] + [z] * (K - 2)
        a, b = ladd(S, b, lmul(S, v, a), -1), ladd(S, [S.scal(2, x) for x in a], lmul(S, v, b), -1)
        for r in (3, 2, 1):
            e[r] = ladd(S, e[r], lmul(S, v, e[r - 1]))
    return ladd(S, lmul(S, e[1], a), b), ladd(S, lmul(S, e[3], a), lmul(S, e[2], b))


def pell_sign(S, alph, sign):
    z = [0] * S.M
    one = [1] + [0] * (S.M - 1)
    a, b, e = z, one, [one, z, z, z]
    for v in alph:
        a, b = S.sub(b, S.mul(v, a)), S.sub(S.scal(2 * sign, a), S.mul(v, b))
        for r in (3, 2, 1):
            e[r] = S.add(e[r], S.mul(v, e[r - 1]))
    return S.add(S.mul(e[1], a), b), S.add(S.mul(e[3], a), S.mul(e[2], b))


def vm(c, m, cut):
    return min(Fraction(v2(x)) + Fraction(j) / m for j, x in enumerate(c[:cut]) if x)


def top_zero(c):
    jmin, j0, segs = nl.polygon(c)
    return max((1 / s for L, s in segs if s), default=0)


def mul2(a, b, M):
    out = [0] * M
    for i, x in enumerate(a):
        if x:
            for j in range(M - i):
                if b[j]:
                    out[i + j] ^= 1
    return out


if __name__ == "__main__":
    t0 = time.time()
    n, M = 64, 330
    random.seed(41)
    rows = []
    while len(rows) < 3:
        N = random.choice([5, 7])
        ks = [k + n * random.randint(0, 1) for k in random.sample(range(1, n, 4), N)]
        if not any((a - b) % n == n // 2 for a, b in itertools.combinations(ks, 2)):
            rows.append(ks)
    t1_tops = []
    for ks in rows:
        N = len(ks)
        S = nl.Ser(M)
        g = nl.series(ks, M)
        j0 = next(j for j, x in enumerate(g) if x & 1)
        d = max(2 ** v2(abs(a - b)) for a, b in itertools.combinations(ks, 2))
        # (1) the carry ladder
        gaps = [j0 - next(j for j, x in enumerate(g) if x % 2 ** t) for t in range(1, 6)]
        assert gaps[0] == 0 and all(gaps[t - 1] <= (t - 1) * d for t in range(2, 6)) and any(gaps[t - 1] == (t - 1) * d for t in range(2, 6))
        assert top_zero(g) <= d
        # (2), (3) the Wronskian pieces
        eta = [S.add(S.mono(k), S.mono(-k)) for k in ks]
        xbar = [S.mono(-k) for k in ks]
        q1, q2 = pell_lam(S, eta, xbar)
        qm1, qm2 = pell_sign(S, eta, -1)
        R1 = [(x - y) // 4 for x, y in zip(qm1, q1[0])]
        R2 = [(x - y) // 4 for x, y in zip(qm2, q2[0])]
        T1 = S.sub(S.mul(q2[0], q1[1]), S.mul(q1[0], q2[1]))
        T2 = S.sub(S.mul(q2[0], q1[2]), S.mul(q1[0], q2[2]))
        Zt = S.sub(S.mul(q2[0], R1), S.mul(q1[0], R2))
        U = S.add(S.add(T2, Zt), S.scal((N - 1) // 2, S.mul(q1[0], q1[0])))
        pred = S.add(S.scal(-1, T1), S.scal(2, U))
        assert all((x - y) % 4 == 0 for x, y in zip(g, pred))
        assert all((x - y) % 2 == 0 for x, y in zip(g, T1))
        t1_tops.append(top_zero(T1) > d)
        cut = M - 40
        assert all(g[j] % 2 == 0 for j in range(1, cut, 2))
        assert all((T2[j] + Zt[j]) % 2 == 0 for j in range(1, cut, 2))
        assert all((g[j] >> 1) & 1 == 0 for j in range(1, j0, 2))
        # (4) the square root is the unfolded configuration's carry-free certificate, up to a unit
        alph = [S.add(S.mono((k + 1) // 2), S.mono(-(k - 1) // 2)) for k in ks]
        wts = [S.mono(-(k - 1) // 2) for k in ks]
        qa1, qa2 = pell_lam(S, alph, wts)
        A = [x % 2 for x in S.add(S.mul(qa2[0], qa1[1]), S.mul(qa1[0], qa2[1]))][: M // 2]
        root = [g[2 * j] % 2 for j in range(M // 2)]
        L = M // 2 - 20
        es = [e for e in range(-160, -100) if mul2([x % 2 for x in S.mono(e)][: M // 2], A, M // 2)[:L] == root[:L]]
        assert es
        # (5) the fold's carry inequality on the valid annulus
        g2k = nl.series([2 * k for k in ks], M)
        dg = [(a - b) // 2 for a, b in zip(g2k, S.mul(g, g))]
        for m in (Fraction(3 * d), Fraction(4 * d), Fraction(n), Fraction(2 * n)):
            assert 1 + vm(dg, m, cut) > 2 * vm(g, m, cut)
        assert 1 + vm(dg, Fraction(2 * d), cut) == 2 * vm(g, Fraction(2 * d), cut)
        assert 1 + vm(dg, Fraction(d), cut) < 2 * vm(g, Fraction(d), cut)
        print(f"    {ks}: d = {d}, j0 = {j0}, ladder {gaps[1:]}, T1 top zero {float(top_zero(T1)):.0f}, mod-4 formula, squares, root = (1+pi)^{es[0]} F0(root letters), "
              f"carry inequality for m > 2d, tie at 2d [{time.time() - t0:.0f} s]")
    assert any(t1_tops)                               # the first-order term alone breaks H on some rows; Psi never does
    print(f"(1)-(5) on {len(rows)} collision-free configurations at 64; T1 alone beyond the chord on {sum(t1_tops)} [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
