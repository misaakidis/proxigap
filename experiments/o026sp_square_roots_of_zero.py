"""o026sp -- square roots of zero: the rigid fold V = [0,h) minus {0, h/2} at conductor 2h (h = 2^k), all of whose sections T_s = {+-zeta^v}
share one norm E(X)E(-X) = (1 - X^2h)/(1 - X^4) (the fold of V is mu_h minus {+-1}, pair-complete, so the odd records are square roots of
zero one fold up).  Everything below is exact arithmetic in Z[zeta_2h] (coefficient lists, zeta^h = -1, v(2) = h pi-units).

Claims.
  (A) [P] CERTIFICATE at conductor 128, middle layer j = 31: content two is the kernel of the force matrix mod 2 (rank 10, dimension 52) and
          the third digit, a quadric on the kernel, satisfies sum over the zeta-basis coordinates m in {2,6,10,12,14,16,18,20,22,26,30} of
          Q_m(s) = 1 identically: expanded exactly in the 52 kernel coordinates the quadratic function has constant 1, no linear and no
          bilinear part.  In the pi-basis (Pascal transform) a certificate with support {2,4,12,20,24,32} (all even positions, the Frobenius
          image) is exact as well.  Hence no section of the rigid fold reaches three turns at this conductor and layer: (K1++) holds on this
          family at 128.  The quadrics span 29 dimensions on the kernel (35 relations), so the certificate is not unique.
  (B) [P]/[T] norm identity E(X)E(-X) = sum X^(4r) for every section; half-turn lemma e_m == [m even] mod pi^(h/2), sharp (minimum exactly h/2);
          energy identity |e_j|^2 = 2 sum_(i<j) (-1)^i |e_i|^2 at j = h/2 - 1 (particle-hole e_(n-i) = +-conj e_i): exact on random sections
          at h = 16, 32.
  (C) [P]/[T] the jet recursion: with E = N0 + pi^(h/2) G, N0 = 1 + X^2 + ... + X^(h-2), G satisfies G(X)G(-X) + pi^(h/2) w N0 G_even = -w Lambda,
          Lambda = (N0^2 - N)/2 = sum c_n X^(2n), c_n = #{m < m' < h/2 : m + m' = n}; hence e_n(T_s) == [n even] + [c_n odd] pi^(h/2) mod pi^(3h/4)
          for every section and layer (universal digit at the half turn), exact at h = 32, 64.  The force F_v = zeta^v e_(j-1)(V minus v) is a
          Dirichlet kernel to a half turn, F_v == zeta^v (1 - i^v)/(1 - zeta^(2v)) = zeta^v sum_(r<h/4) zeta^(2vr) mod pi^(h/2), with valuation
          exactly h/2 - 2 on odd v, exactly h - 4 on v = 2 mod 4, and beyond one turn on the 16-gon (4 | v); F_(h-v) = -conj(F_v) exactly;
          the double removal e_(j-2)(V minus {u,v}) is the double Dirichlet kernel mod pi^(h/2).  These reproduce the 18 force classes of o026so.
  (D) [T] the ladder: e_j^(2^a)(V) = [X^j] (1 - X^(2^a))^(h/2^a)/(1 + X)^2 at every conductor 2^a <= h/2, middle layer = +-2^a C(h/2^a - 2,
          h/2^(a+1) - 1) with 2-adic valuation k - 1 (Kummer); the record is exactly 0 at conductor h; at 2h the base's depth is 24, 64, 154, 314
          at h = 16, 32, 64, 128, i.e. min((k-1)h/2, 5h/2 - 6): the alternating energy has valuation min((k-2)h, 4h - 12), the constant h/4 against
          the half-turn corrections, whose valuation is exactly 4h - 12 at every h (deficit 12 universal).
  (E) [P]/[T] Graeffe is the tower: [X^(2j)] E_T(X)E_T(-X) = (-1)^j e_j(T^2) exactly on random pair-free sets at h = 16; Dwork at 2: the partial
          sums of exp(-2(x - x^2)) at x = 1 converge 2-adically to -1 (v2 of the error at degree 120 is 33).
Runtime: about 20 s.
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def mulmono(a, e, h):
    e %= 2 * h
    sgn = 1
    if e >= h:
        e -= h
        sgn = -1
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            q = i + e
            if q < h:
                r[q] += sgn * p
            else:
                r[q - h] -= sgn * p
    return r


def add(a, b):
    return [p + q for p, q in zip(a, b)]


def neg(a):
    return [-p for p in a]


def conj(a, h):
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            if i == 0:
                r[0] += p
            else:
                r[h - i] -= p
    return r


def records(pts, h):
    E = [[0] * h]
    E[0][0] = 1
    for e, sg in pts:
        ee = e + (h if sg < 0 else 0)
        new = [row[:] for row in E] + [[0] * h]
        for q in range(len(E)):
            new[q + 1] = add(new[q + 1], mulmono(E[q], ee, h))
        E = new
    return E


def vmin(C, a):
    v = C.val(a)
    return 10 ** 9 if v is None else v


def pipow(C, m, h):
    r = [0] * h
    r[0] = 1
    base = C.sub(C.mono(1), C.mono(0))
    for _ in range(m):
        r = C.mul(r, base)
    return r


def certificate():
    h, j = 64, 31
    C = Cyc(h)
    V = [v for v in range(h) if v not in (0, 32)]
    E = [C.mono(0)] + [[0] * h for _ in range(j)]
    for v in V:
        x = C.mono(v)
        for i in range(j, 0, -1):
            E[i] = C.add(E[i], C.mul(x, E[i - 1]))
    b = [((c - 2 * ((c // 2) % 2)) // 4) % 2 for c in E[j]]
    F = {}
    for v in V:
        acc, xp = [0] * h, C.mono(v)
        for m in range(j):
            acc = C.add(acc, C.scal((-1) ** m, C.mul(xp, E[j - 1 - m])))
            xp = C.mul(xp, C.mono(v))
        F[v] = acc
    f = {v: [c % 2 for c in F[v]] for v in V}
    g = {v: [((c - (c % 2)) // 2) % 2 for c in F[v]] for v in V}
    Aser = {}
    for u in V:
        xu, a = C.mono(u), [E[0]]
        for m in range(1, j):
            a.append(C.sub(E[m], C.mul(xu, a[-1])))
        Aser[u] = a

    def cross(u, v):
        xv, c = C.mono(v), [Aser[u][0]]
        for m in range(1, j - 1):
            c.append(C.sub(Aser[u][m], C.mul(xv, c[-1])))
        return C.mul(C.mul(C.mono(u), C.mono(v)), c[j - 2])

    Gm = {(u, v): [c % 2 for c in cross(u, v)] for u, v in itertools.combinations(V, 2)}
    n = len(V)
    M = np.array([[f[v][m] for v in V] for m in range(h)], dtype=np.uint8)
    aug = M.copy()
    pivcols, r = [], 0
    for c in range(n):
        piv = next((i for i in range(r, h) if aug[i, c]), None)
        if piv is None:
            continue
        aug[[r, piv]] = aug[[piv, r]]
        for i in range(h):
            if i != r and aug[i, c]:
                aug[i] ^= aug[r]
        pivcols.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivcols]
    d = len(free)
    A = np.zeros((n, d), dtype=np.uint8)
    for q, c in enumerate(free):
        A[c, q] = 1
    for i, c in enumerate(pivcols):
        for q, cc in enumerate(free):
            A[c, q] = aug[i, cc]

    def expand(S):
        const = sum(b[m] for m in S) % 2
        lin = np.zeros(d, dtype=np.uint8)
        bil = np.zeros((d, d), dtype=np.uint8)
        for vi, v in enumerate(V):
            if sum(g[v][m] for m in S) % 2:
                lin ^= A[vi]
        for (ui, u), (vi, v) in itertools.combinations(enumerate(V), 2):
            if sum((Gm[(u, v)][m] ^ (f[u][m] & f[v][m])) for m in S) % 2:
                bil ^= np.outer(A[ui], A[vi])
        lin ^= np.array([bil[a, a] for a in range(d)], dtype=np.uint8)
        up = sum(int(bil[a, c] ^ bil[c, a]) for a in range(d) for c in range(a + 1, d))
        return int(const), int(lin.sum()), up

    S_zeta = [2, 6, 10, 12, 14, 16, 18, 20, 22, 26, 30]
    S_pi = [2, 4, 12, 20, 24, 32]
    S_pi_zeta = [m for m in range(h) if sum(comb(m, q) for q in S_pi) % 2]
    res_z, res_p = expand(S_zeta), expand(S_pi_zeta)
    assert (r, d) == (10, 52) and res_z == (1, 0, 0) and res_p == (1, 0, 0), (r, d, res_z, res_p)  # (A)
    # rank of the quadric space on the kernel (sampled)
    rng = random.Random(5)

    def Qvals(y):
        x = (A @ y) % 2
        flipped = [v for i, v in enumerate(V) if x[i]]
        Qs = list(b)
        for v in flipped:
            Qs = [p ^ q for p, q in zip(Qs, g[v])]
        for u, v in itertools.combinations(flipped, 2):
            Qs = [p ^ q ^ (f[u][i] & f[v][i]) for i, (p, q) in enumerate(zip(Qs, Gm[(u, v)]))]
        return Qs

    R = np.array([Qvals(np.array([rng.randrange(2) for _ in range(d)], dtype=np.uint8)) for _ in range(600)], dtype=np.uint8)
    Rr = R.copy()
    rank, rr = 0, 0
    for c in range(h):
        p = next((i for i in range(rr, R.shape[0]) if Rr[i, c]), None)
        if p is None:
            continue
        Rr[[rr, p]] = Rr[[p, rr]]
        for i in range(R.shape[0]):
            if i != rr and Rr[i, c]:
                Rr[i] ^= Rr[rr]
        rr += 1
    rank = rr
    assert rank == 29, rank
    return r, d, rank


def identities(h, nsec, rng):
    C = Cyc(h)
    j = h // 2 - 1
    V = [v for v in range(h) if v not in (0, h // 2)]
    n = len(V)
    norm_ok = half_ok = energy_ok = 0
    minhalf = None
    for _ in range(nsec):
        s = [rng.randint(0, 1) for _ in V]
        E = records([(v, -1 if bb else 1) for v, bb in zip(V, s)], h)
        ok = True
        for m in range(2 * n + 1):
            acc = [0] * h
            for i in range(max(0, m - n), min(n, m) + 1):
                term = C.mul(E[i], E[m - i])
                acc = add(acc, term if i % 2 == 0 else neg(term))
            want = [0] * h
            if m % 4 == 0 and m < 2 * h:
                want[0] = 1
            if acc != want:
                ok = False
                break
        norm_ok += ok
        ok = True
        for m in range(n + 1):
            dd = E[m][:]
            if m % 2 == 0:
                dd[0] -= 1
            vd = C.val(dd)
            if vd is not None:
                minhalf = vd if minhalf is None else min(minhalf, vd)
                if vd < h // 2:
                    ok = False
        half_ok += ok
        energy = [C.mul(E[i], conj(E[i], h)) for i in range(j + 1)]
        rhs = [0] * h
        for i in range(j):
            rhs = add(rhs, energy[i] if i % 2 == 0 else neg(energy[i]))
        energy_ok += ([2 * x for x in rhs] == energy[j])
    assert norm_ok == half_ok == energy_ok == nsec and minhalf == h // 2, (h, norm_ok, half_ok, energy_ok, minhalf)  # (B)


def jets(h, rng):
    C = Cyc(h)
    j = h // 2 - 1
    V = [v for v in range(h) if v not in (0, h // 2)]
    pih2 = pipow(C, h // 2, h)
    ok = tot = 0
    for _ in range(12):
        s = [rng.randrange(2) for _ in V]
        E = records([(v, -1 if bb else 1) for v, bb in zip(V, s)], h)
        for nn in range(len(V) + 1):
            cn = sum(1 for m in range(h // 2) for mp in range(m + 1, h // 2) if m + mp == nn)
            dd = E[nn][:]
            if nn % 2 == 0:
                dd[0] -= 1
            tot += 1
            ok += vmin(C, C.sub(dd, C.scal(cn % 2, pih2))) >= 3 * h // 4
    assert ok == tot, (h, ok, tot)  # (C) universal half-turn digit
    Ebase = records([(v, 1) for v in V], h)
    F, vals = {}, {"odd": set(), "2mod4": set(), "0mod4": []}
    ok2 = 0
    for v in V:
        Ev = records([(w, 1) for w in V if w != v], h)
        F[v] = mulmono(Ev[j - 1], v, h)
        dirich = [0] * h
        for r in range(h // 4):
            dirich = add(dirich, C.mono(2 * v * r))
        ok2 += vmin(C, C.sub(F[v], mulmono(dirich, v, h))) >= h // 2
        key = "odd" if v % 2 else ("2mod4" if v % 4 == 2 else "0mod4")
        if key == "0mod4":
            vals[key].append(vmin(C, F[v]))
        else:
            vals[key].add(vmin(C, F[v]))
    ok3 = sum(F[h - v] == neg(conj(F[v], h)) for v in V)
    assert ok2 == ok3 == len(V) and vals["odd"] == {h // 2 - 2} and vals["2mod4"] == {h - 4} and min(vals["0mod4"]) > h, (h, ok2, ok3, vals)  # (C)
    ok4 = tot4 = 0
    for (u, v) in rng.sample([(u, v) for u in V for v in V if u < v], 25):
        Euv = records([(w, 1) for w in V if w not in (u, v)], h)
        rhs = [0] * h
        for a in range(j - 1):
            for bb in range(j - 1 - a):
                if (j - 2 - a - bb) % 2 == 0:
                    rhs = add(rhs, C.mono(u * a + v * bb))
        tot4 += 1
        ok4 += vmin(C, C.sub(Euv[j - 2], rhs)) >= h // 2
    assert ok4 == tot4, (h, ok4, tot4)  # (C) double Dirichlet kernel
    return vmin(C, Ebase[j])


def ladder():
    out = {}
    for h in (16, 32, 64, 128):
        k = h.bit_length() - 1
        j = h // 2 - 1
        V = [v for v in range(h) if v not in (0, h // 2)]
        for a in range(2, k):
            n2 = 2 ** (a - 1)
            Ca = Cyc(n2)
            ej = records([(v % (2 ** a), 1) for v in V], n2)[j]
            closed = 2 ** a * comb(h // 2 ** a - 2, h // 2 ** (a + 1) - 1)
            assert all(x == 0 for x in ej[1:]) and abs(ej[0]) == closed and Ca.val(ej) == (k - 1) * n2, (h, a, ej[0], closed)  # (D)
        assert all(x == 0 for x in records([(v % h, 1) for v in V], h // 2)[j]), h  # (D) dead at conductor h
        C = Cyc(h)
        E = records([(v, 1) for v in V], h)
        v2h = C.val(E[j])
        assert v2h == min((k - 1) * h // 2, 5 * h // 2 - 6), (h, v2h)  # (D)
        corr = [0] * h
        for i in range(j):
            en = C.mul(E[i], conj(E[i], h))
            if i % 2 == 0:
                en[0] -= 1
                corr = add(corr, en)
            else:
                corr = add(corr, neg(en))
        assert C.val(corr) == 4 * h - 12, (h, C.val(corr))  # (D) deficit 12
        out[h] = v2h
    assert [out[h] for h in (16, 32, 64, 128)] == [24, 64, 154, 314], out
    return out


def graeffe_and_dwork(rng):
    h = 16
    C = Cyc(h)
    ok = tot = 0
    for _ in range(40):
        base = sorted(rng.sample(range(h), rng.randint(3, 10)))
        T = [(bb + h * rng.randint(0, 1), 1) for bb in base]
        E = records(T, h)
        n = len(T)
        Es = records([(e, 1) for e, _ in T], h // 2)
        for jj in range(n + 1):
            acc = [0] * h
            for i in range(max(0, 2 * jj - n), min(n, 2 * jj) + 1):
                term = C.mul(E[i], E[2 * jj - i])
                acc = add(acc, term if i % 2 == 0 else neg(term))
            emb = [0] * h
            for m, c in enumerate(Es[jj]):
                if c:
                    emb = add(emb, [c * x for x in C.mono(2 * m)])
            if jj % 2:
                emb = neg(emb)
            tot += 1
            ok += (acc == emb)
    assert ok == tot, (ok, tot)  # (E)
    D = 120
    coef = [Fraction(0)] * (D + 1)
    coef[0] = Fraction(1)
    gpoly = {1: Fraction(-2), 2: Fraction(2)}
    for n in range(1, D + 1):
        coef[n] = sum(m * gpoly[m] * coef[n - m] for m in gpoly if n - m >= 0) / n
    S = sum(coef) + 1
    v2 = ((S.numerator & -S.numerator).bit_length() - 1) - ((S.denominator & -S.denominator).bit_length() - 1)
    assert v2 == 33, v2  # (E)
    return ok, v2


def run():
    t0 = time.time()
    rng = random.Random(2026)
    r, d, rank = certificate()
    print(f"(A) conductor 128, layer 31: force rank {r}, kernel dimension {d}, quadrics span {rank}; zeta-certificate {{2,6,10,12,14,16,18,20,22,26,30}} and "
          f"pi-certificate {{2,4,12,20,24,32}} are exactly the constant 1 on the kernel: content three excluded on the whole family [t {time.time()-t0:.0f}s]")
    for h, nsec in ((16, 150), (32, 60)):
        identities(h, nsec, rng)
    print(f"(B) norm identity, sharp half-turn lemma, energy identity exact on 150 + 60 random sections at h = 16, 32 [t {time.time()-t0:.0f}s]")
    base = {h: jets(h, rng) for h in (32, 64)}
    print(f"(C) universal half-turn digit [c_n odd] to 3h/4, forces = Dirichlet kernels (odd h/2-2, 2mod4 h-4, 16-gon beyond a turn), mirror identity, "
          f"double kernels exact at h = 32, 64; base depths {base} [t {time.time()-t0:.0f}s]")
    out = ladder()
    print(f"(D) ladder exact (closed form, Kummer value, death at h, deficit 12): base depths at 2h {out} = min((k-1)h/2, 5h/2-6) [t {time.time()-t0:.0f}s]")
    ok, v2 = graeffe_and_dwork(rng)
    print(f"(E) Graeffe = tower {ok}/{ok} exact; Dwork at 2: v2(partial sum + 1) = {v2} at degree 120 [t {time.time()-t0:.0f}s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
