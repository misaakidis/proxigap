#!/usr/bin/env python3
"""cA02 -- the mod-4 relaxation of Conjecture A and the characteristic-2 descent theorem (sections CA5, CA6 of
notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 2.5 min (gcc needed for the fold scan helper cA02_folds.c).

Setting: N = 2^K, rate 1/2, agreement margin 2, t = N/2 - 2; windows D_{j,j'} = e_j e_{j'} - e_{j-1} e_{j'+1} with
(j, j') = (t+1-c_2, t-c_1), 0 <= c_1 < c_2 < t+2 (a coordinate line; j = 0 gives the single window e_{j'}).  Only the
odd windows (j + j' odd) have zeros (round note 198.1(a)).

Claims asserted:

 (1) [P] Relaxation.  Z_0(D) is contained in {T : D(T) = 0 mod 4 Z[zeta_N]}, and |Z[zeta_N]/4| = 2^N is the number of
     subsets of mu_N.  Mod 4 the condition splits into a fold condition mod 2 (only the classes' multiplicities 0/1/2
     matter) and a condition affine over F_2 in the signs of the singles.  [T] At N = 16, for all 12 odd windows, the
     characteristic-zero count equals the mod-4 count (and the mod-8 count), exhaustively over the 8008 six-subsets.
     [T] At N = 32, t = 14 (scratch run, logs in notes/o026_scripts/cA_mod4_20261021/): exact vs mod-4 counts
     e_7: 723 280 / 904 400; e_5: 11 440 / 11 440; e_3: 28 048 / 28 048; D_{2,9}: 555 600 / 568 272; D_{3,6}, D_{4,7}:
     28 048 / 28 048; D_{5,8}: 21 776 / 23 056; D_{1,10}, D_{6,7}: 11 440 / 11 440.

 (2) [P] Characteristic-2 descent theorem.  Put kappa_1 = C(t-1,j-2)C(t-1,j'+1) + C(t-1,j)C(t-1,j'-1) and
     kappa_2 = [y^j z^{j'+1}] (y^2 + z^2)(1 + yz)(1+y)^{t-2}(1+z)^{t-2}, both mod 2.  If kappa_1 = kappa_2 = 1 then
     D(T) is not divisible by 2 for every non-antipodal T, so the zero set of D is exactly the C(N/2, t/2) antipodal
     t-sets.  Checked: at N = 16 and N = 32 exhaustively over all folds, "kappa_1 = kappa_2 = 1" holds on 8 of 12 and
     32 of 56 odd windows and coincides on every window with "no non-antipodal fold survives mod 2"; at N = 64 it holds
     on 128 of 240 odd windows and no criterion window has a surviving non-antipodal fold among 20 000 random folds each
     (a scratch run with 200 000 folds per window found surviving folds on every one of the other 112 windows).

 (3) [P] Step 0 of the proof.  For a fold whose singles have their first odd residue class at level a (mod 2^a),
     the w-adic valuation of ebar_j (j = 1 mod 4) is exactly 2^{a-1} when the number of odd pairs |O'| is odd
     (A = F_2[Z/(N/2)] = F_2[w]/w^{N/2}, w = g - 1).  Checked on 3000 random folds at N = 64.

The prize is not proved.
"""
import itertools
import os
import random
import subprocess
import sys
import tempfile
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
LOGDIR = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_mod4_20261021")


# ---------------- exact arithmetic in Z[zeta_N] (vectors mod x^{N/2}+1) ----------------
def zmul(a, b, h):
    r = [0] * (2 * h)
    for i, ai in enumerate(a):
        if ai:
            for k, bk in enumerate(b):
                if bk:
                    r[i + k] += ai * bk
    return [r[i] - r[i + h] for i in range(h)]


def evec(T, N, kmax):
    h = N // 2
    P = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(kmax)]
    for n, e in enumerate(T):
        x = [0] * h
        x[e % h] = 1 if e < h else -1
        for k in range(min(n + 1, kmax), 0, -1):
            P[k] = [u + v for u, v in zip(P[k], zmul(x, P[k - 1], h))]
    return P


def windows(t):
    for c1 in range(t + 2):
        for c2 in range(c1 + 1, t + 2):
            j, jp = t + 1 - c2, t - c1
            if (j + jp) % 2:
                yield j, jp


def b2(n, k):
    return 1 if 0 <= k <= n and (k & ~n) == 0 else 0


def kappas(t, j, jp):
    k1 = (b2(t - 1, j - 2) & b2(t - 1, jp + 1)) ^ (b2(t - 1, j) & b2(t - 1, jp - 1))
    k2 = ((b2(t - 2, j - 2) & b2(t - 2, jp + 1)) ^ (b2(t - 2, j) & b2(t - 2, jp - 1))
          ^ (b2(t - 2, j - 3) & b2(t - 2, jp)) ^ (b2(t - 2, j - 1) & b2(t - 2, jp - 2)))
    return k1, k2


def check_n16_exact_vs_mod4():
    N, h, t = 16, 8, 6
    E = [evec(T, N, t) for T in itertools.combinations(range(N), t)]
    z = [0] * h
    get = lambda P, k: P[k] if 0 <= k <= t else z
    ncrit = 0
    for j, jp in windows(t):
        ex = m4 = m8 = 0
        for P in E:
            D = [u - v for u, v in zip(zmul(get(P, j), get(P, jp), h), zmul(get(P, j - 1), get(P, jp + 1), h))]
            ex += not any(D)
            m4 += all(c % 4 == 0 for c in D)
            m8 += all(c % 8 == 0 for c in D)
        assert ex == m4 == m8, (j, jp, ex, m4, m8)
        k1, k2 = kappas(t, j, jp)
        if k1 & k2:
            ncrit += 1
            assert ex == comb(8, 3), (j, jp, ex)
    assert ncrit == 8
    print("(1) N = 16: exact = mod-4 = mod-8 on all 12 odd windows; the 8 criterion windows have exactly C(8,3) = 56 zeros")


def check_n32_logs():
    want = {"e7": (723280, 904400), "e5": (11440, 11440), "e3": (28048, 28048), "D2_9": (555600, 568272),
            "D3_6": (28048, 28048), "D4_7": (28048, 28048), "D5_8": (21776, 23056), "D1_10": (11440, 11440),
            "D6_7": (11440, 11440)}
    path = os.path.join(LOGDIR, "n32_t14_exact_vs_mod4.txt")
    got = {}
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        name, ex, m4 = line.split()[:3]
        got[name] = (int(ex), int(m4))
    assert got == want, got
    print("(1) N = 32, t = 14: exact vs mod-4 counts match the scratch-run log (mod 4 within 25 %, exact on 6 of 9)")


def run_helper(binary, N, samples):
    out = subprocess.run([binary, str(N), str(samples)], capture_output=True, text=True, check=True).stdout
    return [tuple(int(x) for x in line.split()) for line in out.strip().splitlines()]


def check_descent(binary):
    for N, samples, nw, nc in ((16, 0, 12, 8), (32, 0, 56, 32)):
        rows = run_helper(binary, N, samples)
        assert len(rows) == nw
        crit = 0
        for j, jp, k1, k2, passing, tested in rows:
            assert (k1, k2) == kappas(N // 2 - 2, j, jp)
            pred = k1 & k2
            crit += pred
            assert pred == (passing == 0), (N, j, jp, k1, k2, passing)
        assert crit == nc
        print("(2) N = %d: criterion on %d of %d odd windows; criterion <=> no non-antipodal fold survives mod 2, on every window" % (N, nc, nw))
    rows = run_helper(binary, 64, 20000)
    crit = 0
    for j, jp, k1, k2, passing, tested in rows:
        if k1 & k2:
            crit += 1
            assert passing == 0, (j, jp, passing)
    assert crit == 128 and len(rows) == 240
    print("(2) N = 64: %d of %d odd windows satisfy the criterion; none has a surviving non-antipodal fold (20 000 samples each)" % (crit, len(rows)))


# ---------------- step 0: w-adic valuation in F_2[Z/M] ----------------
def wcoeffs(alpha, M):
    """alpha = bitmask in the g-basis (bit s = coefficient of g^s); returns bitmask in the w-basis, g = 1 + w"""
    c = alpha
    b = 1
    while b < M:   # superset-sum (zeta) transform over the bits of the exponent: coef_i = XOR_{s superset of i} alpha_s
        for s in range(M):
            if s & b:
                if (c >> s) & 1:
                    c ^= 1 << (s ^ b)
        b <<= 1
    return c


def rot(a, r, M):
    r %= M
    return ((a << r) | (a >> (M - r))) & ((1 << M) - 1) if r else a


def ebar(fold, j, M):
    E = [1] + [0] * j
    for r, m in enumerate(fold):
        for _ in range(m):
            for k in range(j, 0, -1):
                E[k] ^= rot(E[k - 1], r, M)
    return E[j]


def check_step0():
    random.seed(5)
    N = 64; M = 32; t = M - 2; j = 9   # j = 1 mod 4
    done = 0
    while done < 3000:
        d = 2 * random.randint(1, t // 2)
        if d + (t - d) // 2 > M:
            continue
        cls = random.sample(range(M), d + (t - d) // 2)
        fold = [0] * M
        for r in cls[:d]:
            fold[r] = 1
        for r in cls[d:]:
            fold[r] = 2
        S1 = [r for r in range(M) if fold[r] == 1]
        # first level a with an odd residue class of S1
        a = next(a for a in range(1, 6) if any(sum(1 for r in S1 if r % (1 << a) == c) % 2 for c in range(1 << a)))
        H = 1 << (a - 1)
        Op = [c for c in range(H) if sum(1 for r in S1 if r % (1 << a) == c) % 2]
        if len(Op) % 2 == 0:
            continue
        val = wcoeffs(ebar(fold, j, M), M)
        assert val != 0
        v = (val & -val).bit_length() - 1
        assert v == H, (S1, a, v)
        done += 1
    print("(3) N = 64, j = 9: v_w(ebar_j) = 2^{a-1} exactly on 3000 random folds with |O'| odd")


if __name__ == "__main__":
    check_n16_exact_vs_mod4()
    check_n32_logs()
    with tempfile.TemporaryDirectory() as tmp:
        binary = os.path.join(tmp, "cA02_folds")
        subprocess.run(["gcc", "-O3", "-o", binary, os.path.join(HERE, "cA02_folds.c")], check=True)
        check_descent(binary)
    check_step0()
    print("cA02: all claims hold.")
