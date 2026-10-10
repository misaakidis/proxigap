"""o026hl -- chirality decides the boundary: the square-class dichotomy is a theorem (framework section 71).

Setting (o026hd): K = Q_2(zeta_{n/2}), e = n/4, d = zeta_{n/2}, pi = d - 1, kappa complex conjugation, q_1, q~2 the Pell coordinates,
T~ = <q_1, q~2>, D = det(q_1, q~2), M~ = -N(q_1)N(q~2)/d = D^2 - T~^2/d, r = v_K(M~ - D^2) - v_K(M~) (tie excess = 2r), t = T~/(dD).
Claims.
  (1) [P]/[T] chirality of the fold plane: the Pell coordinates are real polynomials in the real coordinates divided by zeta_{2n}, so
          kappa q_j = zeta_n q_j: conjugation acts on each Pell vector as the plane's quarter turn (in channels kappa A = d B).  Hence
          kappa T~ = -d T~, kappa D = -d^2 D, kappa G = G (the certificate is real), and kappa t = d t.  Exact at levels 32, 64, 128.
  (2) [P]/[T] the digit form: the Pell product z of o026gt has kappa z = -zeta_n^2 z; modulo (1 + i), z = A(w) + (1 + u) B(w) with
          A(w/(1 + w)) = (1 + w) A(w), so the lowest w-degree of A is odd and the first broken digit pair sits at a u-position = 2 mod 4
          (v(A') = 4 mod 8: the 4*odd law in digits).  The eigenspace has dimension n/8 + 1 and allows only these break positions; the data's
          breaks are 2, 6, 10, ... .  Chirality does not force the full pairing (the mirror relation of section 33 is extra).
  (3) [P] the boundary lemma: for every real unit tau of K, X = 1 - d pi^(2e-2) tau^2 is a square in K.  Proof: a real unit is 1 mod pi^2
          (the real subfield has residue field F_2 and uniformiser of K-depth 2), and w = 2/pi^e = -1 mod pi^(e/2), so w = 1 mod pi^2; with
          y = 1 + pi^(e-1) tau, X - y^2 = -pi^(2e-1) tau (tau + w) - w pi^(3e-2) tau^2 has depth >= 2e + 1, and the local square theorem applies.
          [T] 150 random real units at each of levels 32, 64, 128 give squares; general units give square or unramified about half and half.
  (4) [P]/[T] the dichotomy: at the boundary r = 2e - 2 (v_K(t) = e - 1) chirality makes t = pi^(e-1) tau with tau real, so M~/D^2 =
          1 - d t^2 is a square, and Y = D + T~/d (= D(1 + t)) satisfies v(M~ - Y^2) - v(M~) >= 2e + 1.  With r = 2e excluded (section 66)
          and r < 2e - 2 ramified (section 64): M~ is a square iff the tie excess is >= n - 4, and the unramified class never occurs.
          Data: every one of the 1024 boundary configurations at level 32 and all boundary samples at 64, 128; in the ramified range Y reaches
          exactly the defect, v(M~ - Y^2) - v(M~) = r + 1.
Runtime: about 30 s.
"""
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gt_digit_fold import normalise, pell_product, u_coeffs, v1pi  # noqa: E402
from o026gv_fold_plane_angle import pell_coords  # noqa: E402
from o026gw_square_class import admissible, power  # noqa: E402
from o026hd_quadratic_defect import defect, random_configs  # noqa: E402
from o026hh_level_independence import fold_plane  # noqa: E402


def kappa(C, x):
    m, y = C.n, [0] * C.n
    for i, a in enumerate(x):
        if a:
            if i == 0:
                y[0] += a
            else:
                y[m - i] -= a
    return y


def rot(C, x, e):
    m, y = C.n, [0] * C.n
    for i, a in enumerate(x):
        if a:
            j = (i + e) % (2 * m)
            if j < m:
                y[j] += a
            else:
                y[j - m] -= a
    return y


def claim_1(n, cfgs):
    C, CK = Cyc(n), Cyc(n // 4)
    d = CK.mono(1)
    md, md2 = CK.scal(-1, d), CK.scal(-1, CK.mul(d, d))
    for ks in cfgs:
        N = len(ks)
        q1, q2 = pell_coords(C, ks)
        q2t = C.add(q2, C.scal(N - 1, q1))
        for q in (q1, q2t):
            assert kappa(C, q) == rot(C, q, 2), ("claim 1 Pell", ks)
        T, D, M = fold_plane(C, CK, ks)
        assert kappa(CK, T) == CK.mul(md, T) and kappa(CK, D) == CK.mul(md2, D), ("claim 1 legs", ks)
        G = C.G(ks)
        assert kappa(C, G) == G, ("claim 1 G real", ks)


def pmul(a, b, Q):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = (a << 1) & ((1 << Q) - 1), b >> 1
    return r


def kappa_model(x, Q):
    ku = sum(1 << j for j in range(1, Q))      # u/(1+u) in F_2[u]/(u^Q)
    r, p = 0, 1
    for j in range(Q):
        if x >> j & 1:
            r ^= p
        p = pmul(p, ku, Q)
    return r


def eigenspace(Q):
    lam = 0b101                                # (1+u)^2 = 1 + u^2
    red, basis = [], []
    for j in range(Q):
        img, comb = kappa_model(1 << j, Q) ^ pmul(1 << j, lam, Q), 1 << j
        for p_img, p_comb, bit in red:
            if img >> bit & 1:
                img, comb = img ^ p_img, comb ^ p_comb
        if img == 0:
            basis.append(comb)
        else:
            red.append((img, comb, img.bit_length() - 1))
    return basis


def first_break(bits):
    return next((j for j in range(0, len(bits) - 1, 2) if bits[j] != bits[j + 1]), None)


def claim_2(n, cfgs):
    C, Q = Cyc(n), n // 4
    basis = eigenspace(Q)
    assert len(basis) == Q // 2 + 1
    model = set()
    for mask in range(1 << len(basis)):
        x = 0
        for i, b in enumerate(basis):
            if mask >> i & 1:
                x ^= b
        model.add(first_break([x >> j & 1 for j in range(Q)]))
    assert model == set(range(2, Q - 1, 4)) | {None}, ("claim 2 model", n, model)
    seen = Counter()
    for ks in cfgs:
        z, _, _ = pell_product(C, ks)
        assert kappa(C, z) == rot(C, z, C.n + 4), ("claim 2 eigen", ks)
        jb = first_break([1 if v1pi(*c) == 0 else 0 for c in u_coeffs(C, normalise(C, z))])
        assert jb is None or jb % 4 == 2, ("claim 2 break", ks, jb)
        seen[jb] += 1
    return dict(seen)


def claim_3(n, count, seed):
    CK = Cyc(n // 4)
    e, one, d = CK.n, CK.mono(0), CK.mono(1)
    pi = CK.sub(d, one)
    assert CK.val(CK.sub(CK.scal(2, one), power(CK, pi, e))) >= e + 2          # w = 2/pi^e = 1 mod pi^2
    base = CK.mul(d, power(CK, pi, 2 * e - 2))
    rng, tab = random.Random(seed), Counter()
    for kind in ("real", "general"):
        got = 0
        while got < count:
            r = [rng.randint(-3, 3) for _ in range(e)]
            tau = CK.add(one, CK.add(r, kappa(CK, r))) if kind == "real" else r
            if CK.val(tau) != 0:
                continue
            got += 1
            dl = defect(CK, CK.sub(one, CK.mul(base, CK.mul(tau, tau))))
            cls = "square" if dl is None else ("unramified" if dl == 2 * e else "ramified")
            if kind == "real":
                assert cls == "square", ("claim 3", n, tau)
            tab[(kind, cls)] += 1
    assert tab[("general", "unramified")] > 0
    return dict(tab)


def claim_4(n, cfgs):
    C, CK = Cyc(n), Cyc(n // 4)
    e, dinv = CK.n, CK.mono(2 * CK.n - 1)
    tab = Counter()
    for ks in cfgs:
        T, D, M = fold_plane(C, CK, ks)
        vM = CK.val(M)
        r = CK.val(CK.sub(M, CK.mul(D, D))) - vM
        Y = CK.add(D, CK.mul(dinv, T))
        dY = CK.val(CK.sub(M, CK.mul(Y, Y)))
        rY = 10 ** 9 if dY is None else dY - vM
        dl = defect(CK, M)
        assert r != 2 * e and dl != 2 * e, ("claim 4: unramified", ks)
        if r == 2 * e - 2:
            assert rY >= 2 * e + 1 and dl is None, ("claim 4 boundary", ks, rY, dl)
            tab["boundary, square"] += 1
        elif r < 2 * e - 2:
            assert dl == r + 1 == rY, ("claim 4 ramified", ks, r, rY, dl)
            tab["ramified"] += 1
        else:
            assert dl is None, ("claim 4 r > 2e", ks)
            tab["square above one turn"] += 1
    return dict(tab)


if __name__ == "__main__":
    t0 = time.time()
    c32 = [ks for N in (5, 7) for ks in admissible(range(1, 64, 4), 32, N)]
    c64 = [ks for N in (5, 7, 9) for ks in random_configs(64, N, 100, 6500 + N)]
    c128 = [ks for N in (5, 7, 9) for ks in random_configs(128, N, 40, 12900 + N)]
    for n, cfgs in ((32, c32[::8]), (64, c64[::3]), (128, c128[::4])):
        claim_1(n, cfgs)
    print("(1) kappa q_j = zeta_n q_j, kappa T = -d T, kappa D = -d^2 D, kappa G = G at levels 32, 64, 128")
    for n, cfgs in ((32, c32[::8]), (64, c64[::3]), (128, c128[::4])):
        print(f"(2) level {n}: eigenspace allows breaks only at 2 mod 4; observed first breaks {claim_2(n, cfgs)}")
    for n in (32, 64, 128):
        print(f"(3) level {n}: 1 - d pi^(2e-2) tau^2: {claim_3(n, 150, n)}")
    for n, cfgs in ((32, c32), (64, c64), (128, c128)):
        print(f"(4) level {n}, {len(cfgs)} configurations: {claim_4(n, cfgs)}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
