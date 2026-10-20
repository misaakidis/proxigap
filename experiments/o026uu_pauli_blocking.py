#!/usr/bin/env python3
"""
o026uu — Conjecture A as a free-fermion problem: Pauli blocking, the padding lemma, the Bloch-sector rank formula, and the failure of
random-wave statistics on the descent targets (round note §186).

Runtime: about 5 s.  numpy only.

Dictionary [P].  Single-particle space: the syndrome band B of D = N - k momentum modes; the error position x = zeta^a becomes the
band-projected position orbital nu(x) = sum_{m in B} x^m |m> (a parity-check column); an error set T is the Slater determinant
|T> = c^dag_{nu(x_1)} ... c^dag_{nu(x_t)} |0>, whose momentum amplitudes are <R|T> = det[zeta^{a r}] = V(T) s_lambda(R)(T); a line is the
two-fermion probe c^dag_{s(u)} c^dag_{s(w)}.  Exterior algebra = fermionic Fock space, so
    T is bad (including correlated agreement)  iff  c^dag_{s(u)} c^dag_{s(w)} |T> = 0   (Pauli blocking),
and the bad challenge is the probe direction s(u) + gamma s(w) already occupied by |T>.

Claims.
(1) [P] Padding lemma (monotonicity of Pauli blocking).  For a core C and s further points, the family {C ⊔ Y : Y generic} lies in the
    bad set of a line at margin a iff C alone is bad for the same line, i.e. span(s(u), s(w)) meets span{nu(x) : x in C}; free single
    points of a positive-dimensional coset are spectators.  (Wedging with all s-subsets of basis vectors detects a nonzero
    (|C| + 2)-vector when |C| + 2 + s <= D, i.e. margin >= 2.)  Checked on 150 random cores and lines at each of N = 16 and 32.
(2) [P] Bloch-sector rank formula.  If the core is a union of cosets of the translation subgroup of order M, the matrix
    F = [x^r]_{r in R, x in core} block-diagonalises by crystal momentum r mod M, each block a generalised Vandermonde in the M-th
    powers of the coset representatives (the quotient problem), so rank F = sum_q rank F_q and a sector q with fewer probe modes than
    cosets blocks the core (Bloch-sector Pauli blocking).  Checked: rank F = sum of sector ranks on 300 random coset unions at N = 32,
    M in {2, 4, 8}.
(3) [T] Random-wave (Berry) statistics fail on the descent targets.  For h_2 at N = 32 the zeros with a closed odd class solve
    h_2(T_e) = -zeta_16 S at level 16; counting them with the Gaussian lattice density of h_2 at level 16 (bulk-calibrated) predicts
    546, 1642, 2593, 4236, 5016 solutions with S != 0 at t = 7, 9, 11, 13, 15; the exact counts are 0, 0, 192, 0, 704.  Reason [P]: the
    target is purely odd at level 16, so its even component is again a homogeneous node condition; the 896 surviving solutions have
    neither class closed at the next level (they solve p_1(X_e)p_1(X_o) = -S, the open step of §182).

The prize is not proved.
"""
import math
import numpy as np

rng = np.random.default_rng(186)


def band_matrix(N, D, pts):
    z = np.exp(2j * np.pi / N)
    return np.array([[z ** (a * m) for a in pts] for m in range(D)])   # D x |pts|, columns nu(x)


def blocked(N, D, pts, probe):
    """span(probe) meets span{nu(x)}: rank [nu | probe] < |pts| + rank(probe)"""
    A = band_matrix(N, D, pts)
    r1 = np.linalg.matrix_rank(A, tol=1e-8)
    r2 = np.linalg.matrix_rank(np.hstack([A, probe]), tol=1e-8)
    return r2 < r1 + probe.shape[1]


def check_padding(N, trials):
    ok = 0
    for _ in range(trials):
        k = N // 2
        D = N - k
        s = int(rng.integers(1, 4))
        tc = int(rng.integers(2, D - 2 - s + 1))            # core size, t = tc + s <= D - 2 (margin >= 2)
        core = rng.choice(N, size=tc, replace=False).tolist()
        # a line: either a coordinate line or one built to make the core bad (a vector of the core span plus a random vector)
        if rng.random() < 0.5:
            c1, c2 = rng.choice(D, size=2, replace=False)
            probe = np.zeros((D, 2), complex)
            probe[c1, 0] = 1
            probe[c2, 1] = 1
        else:
            A = band_matrix(N, D, core)
            probe = np.stack([A @ rng.normal(size=tc), rng.normal(size=D) + 1j * rng.normal(size=D)], axis=1)
        core_bad = blocked(N, D, core, probe)
        rest = [x for x in range(N) if x not in core]
        fam = all(blocked(N, D, core + rng.choice(rest, size=s, replace=False).tolist(), probe) for _ in range(6))
        # the family is "all Y bad"; generic Y bad iff core bad (a single Y can be bad by accident, six random Y essentially never)
        assert fam == core_bad, (N, core, s)
        ok += 1
    return ok


def check_bloch(N, trials):
    z = np.exp(2j * np.pi / N)
    ok = 0
    for _ in range(trials):
        M = int(rng.choice([2, 4, 8]))
        reps = rng.choice(N // M, size=int(rng.integers(1, N // M)), replace=False)
        core = sorted(int(c + (N // M) * j) for c in reps for j in range(M))
        D = N // 2
        R = sorted(rng.choice(D, size=int(rng.integers(len(core) // 2, D)), replace=False).tolist())
        F = np.array([[z ** (a * r) for a in core] for r in R])
        total = np.linalg.matrix_rank(F, tol=1e-8)
        # sector q: rows r = q mod M, columns = one Bloch combination per coset: sum_j omega^{-q j} x_{c + jN/M}
        sec = 0
        for q in range(M):
            rows = [r for r in R if r % M == q]
            if not rows:
                continue
            G = np.array([[z ** (int(c) * r) for c in reps] for r in rows])
            sec += np.linalg.matrix_rank(G, tol=1e-8)
        assert total == sec, (M, reps, R, total, sec)
        ok += 1
    return ok


def random_wave_h2():
    M = 16
    h = M // 2
    S = np.arange(1 << M, dtype=np.int64)
    bits = ((S[:, None] >> np.arange(M)) & 1).astype(np.int64)
    size = bits.sum(1)
    p2h = np.zeros((len(S), M), dtype=np.int64)
    for a in range(M):
        p2h[:, (2 * a) % M] += bits[:, a]
    Fb = np.fft.fft(bits, axis=1)
    p1sq = np.rint(np.real(np.fft.ifft(Fb * Fb, axis=1))).astype(np.int64)
    tot = p1sq + p2h
    h2 = (tot[:, :h] - tot[:, h:]) // 2
    xi = np.array([1, 3, 5, 7])
    zz = np.exp(2j * np.pi / M)
    Emb = zz ** np.outer(np.arange(h), xi)
    vals = h2.astype(float) @ Emb
    covol = (M / 4) ** (M / 4)
    key = {}
    for i in range(len(S)):
        key.setdefault((int(size[i]), h2[i].tobytes()), []).append(i)
    s2 = {te: np.mean(np.abs(vals[size == te]) ** 2, axis=0) for te in range(1, 16)}

    def predicted(te, v):
        w = np.array(v, float) @ Emb
        return math.comb(M, te) * covol * np.prod(np.exp(-np.abs(w) ** 2 / s2[te]) / (np.pi * s2[te]))

    calib = {}
    for te in range(2, 15):
        d = {}
        for i in np.nonzero(size == te)[0]:
            d[h2[i].tobytes()] = d.get(h2[i].tobytes(), 0) + 1
        calib[te] = sum(d.values()) / sum(predicted(te, np.frombuffer(b, dtype=np.int64)) for b in d)
    rows = []
    for pm in range(1 << 8):
        Y = [b for b in range(8) if pm >> b & 1]
        To = Y + [b + 8 for b in Y]
        Sv = h2[sum(1 << a for a in To)]
        target = -np.concatenate([[-Sv[-1]], Sv[:-1]])
        rows.append((len(To), Sv, target))
    out = {}
    for t in (7, 9, 11, 13, 15):
        obs = 0
        pred = 0.0
        for to, Sv, target in rows:
            te = t - to
            if te < 2 or te > 14 or not Sv.any():
                continue
            obs += len(key.get((te, target.astype(np.int64).tobytes()), []))
            pred += calib[te] * predicted(te, target)
        out[t] = (obs, round(pred))
    # the survivors at t = 11, 15: neither parity class closed one level further down (subsets of mu_8)
    def closed8(e):
        st = set(e)
        return bool(st) and all((x + 4) % 8 in st for x in st)
    neither = 0
    for t in (11, 15):
        for to, Sv, target in rows:
            te = t - to
            if te < 2 or te > 14 or not Sv.any():
                continue
            for i in key.get((te, target.astype(np.int64).tobytes()), []):
                ex = [a for a in range(16) if i >> a & 1]
                Xe = [a // 2 for a in ex if a % 2 == 0]
                Xo = [(a - 1) // 2 for a in ex if a % 2 == 1]
                neither += not (closed8(Xe) or closed8(Xo))
    out["survivors with neither class closed"] = neither
    return out


def main():
    print("(1) padding lemma: %d random cores and lines at N=16, %d at N=32" % (check_padding(16, 150), check_padding(32, 150)))
    print("(2) Bloch-sector rank formula: %d random coset unions at N=32" % check_bloch(32, 300))
    rw = random_wave_h2()
    surv = rw.pop("survivors with neither class closed")
    assert surv == 896, surv
    assert {t: v[0] for t, v in rw.items()} == {7: 0, 9: 0, 11: 192, 13: 0, 15: 704}, rw
    assert all(v[1] > 10 * max(v[0], 1) / 2 for v in rw.values()), rw
    print("    all %d survivors have neither parity class antipodally symmetric one level down" % surv)
    print("(3) h_2 at N=32, closed odd class, S != 0: observed vs random-wave prediction:", rw)
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
