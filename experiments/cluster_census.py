"""Exact cluster-count census N_t over full lines (dichotomy_lemma.md section 6).

Setting: C = RS[F_p, mu_32, k=5], lines g_gam = f0 + gam*f1. The open object is
N_t = #{codewords c : some challenge gam collects >= t sporadic (off-Z)
agreements of c with g_gam}, Z = zeros of f1.

Method (exact, all challenges at once): any cluster of size >= 6 contains a
6-subset of domain points; six values lie on a deg<5 polynomial iff the
6-point annihilator functional vanishes: sum_i w_i (f0+gam*f1)(x_i) = 0,
affine in gam. So each 6-subset yields exactly one candidate (gam, c), or
none, or an all-gam family (degenerate: both f0,f1 restricted are on deg<5
polynomials -- the Inv-type gamma-families, e.g. scalar lines). Enumerating
all C(32,6)=906192 subsets finds every cluster of size >= 6 at every gam.

Annealed prediction for random lines: E[N_t] ~ C(32,t) * p^(6-t).

PREDICTIONS (recorded before first run):
 P1 random lines: N_t tracks annealed; N_t = 0 for t >= 11 (p=193) / t >= 12
    (p=97); zero degenerate subsets.
 P2 planted line (f0 = b - gam* f1, b = codeword corrupted to agreement 12):
    plant visible as maxspor ~ 12 at gam*; background N_t as in P1;
    no secondary challenge elevated.
 P3 scalar line (f1 = 3*f0): non-degenerate candidates collapse to the zero
    word's challenge; the u-cluster family appears as ~C(12,6)=924
    degenerate subsets (the q-family the Inv term must absorb).
 P4 zero-rich f1 (|Z|=8): background falls to ~C(24,t)*p^(6-t); no blowup.
"""
import itertools
import numpy as np

rng = np.random.default_rng(20260718)
K = 5
N = 32
SUB = np.array(list(itertools.combinations(range(N), 6)), dtype=np.int64)


def primitive_root(p):
    fac, x, q = [], p - 1, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    return next(g for g in range(2, p)
                if all(pow(g, (p - 1) // f, p) != 1 for f in fac))


class Census:
    def __init__(self, p):
        self.p = p
        g = primitive_root(p)
        xi = pow(g, (p - 1) // N, p)
        self.X = np.array([pow(xi, i, p) for i in range(N)], dtype=np.int64)
        assert len(set(self.X)) == N
        self.inv = np.zeros(p, dtype=np.int64)
        for v in range(1, p):
            self.inv[v] = pow(v, p - 2, p)
        d = (self.X[:, None] - self.X[None, :]) % p
        self.Tinv = np.where(d > 0, self.inv[d], 0)  # inv(x_a - x_b), a != b

    def line_census(self, f0, f1, chunk=120000):
        p, X, inv = self.p, self.X, self.inv
        Zmask = (f1 == 0)
        rows_g, rows_c, rows_s = [], [], []
        n_deg = n_none = 0
        for lo in range(0, len(SUB), chunk):
            S = SUB[lo:lo + chunk]
            m = len(S)
            # annihilator weights w_i = prod_{j != i} inv(x_i - x_j) over S
            W = np.ones((m, 6), dtype=np.int64)
            for i in range(6):
                for j in range(6):
                    if i != j:
                        W[:, i] = W[:, i] * self.Tinv[S[:, i], S[:, j]] % p
            alpha = (W * f0[S]).sum(1) % p
            beta = (W * f1[S]).sum(1) % p
            deg = (alpha == 0) & (beta == 0)
            none = (beta == 0) & (alpha != 0)
            n_deg += int(deg.sum())
            n_none += int(none.sum())
            ok = ~deg & ~none
            S, W = S[ok], W[ok]
            gam = (p - alpha[ok]) * inv[beta[ok]] % p
            m = len(S)
            if m == 0:
                continue
            # interpolate c through first 5 subset points, evaluate on all 32
            xs = X[S[:, :5]]                                   # (m,5)
            vs = (f0[S[:, :5]] + gam[:, None] * f1[S[:, :5]]) % p
            diff = (X[None, None, :] - xs[:, :, None]) % p      # (m,5,32)
            P = np.ones((m, N), dtype=np.int64)
            for i in range(5):
                P = P * diff[:, i, :] % p
            C = np.zeros((m, N), dtype=np.int64)
            for i in range(5):
                den = np.ones(m, dtype=np.int64)
                for j in range(5):
                    if j != i:
                        den = den * self.Tinv[S[:, i], S[:, j]] % p
                li = P * np.where(diff[:, i, :] > 0, inv[diff[:, i, :]], 0) % p
                C = (C + vs[:, i, None] * (li * den[:, None] % p)) % p
            for i in range(5):  # fix columns where x equals an interp node
                C = np.where(diff[:, i, :] == 0, vs[:, i, None], C)
            G = (f0[None, :] + gam[:, None] * f1[None, :]) % p
            agr = (C == G)
            spor = agr.sum(1) - agr[:, Zmask].sum(1)
            rows_g.append(gam.astype(np.uint8))
            rows_c.append(C.astype(np.uint8))
            rows_s.append(spor.astype(np.int64))
        gam = np.concatenate(rows_g)
        C = np.vstack(rows_c)
        spor = np.concatenate(rows_s)
        # max sporadic cluster per codeword (over all challenges)
        uc, uinv = np.unique(C, axis=0, return_inverse=True)
        maxspor = np.zeros(len(uc), dtype=np.int64)
        np.maximum.at(maxspor, uinv, spor)
        # challenge of each codeword's best cluster (for display)
        best_g = np.zeros(len(uc), dtype=np.int64) - 1
        order = np.argsort(spor)
        best_g[uinv[order]] = gam[order]
        return maxspor, best_g, n_deg, n_none


def word_rand(p):
    return rng.integers(0, p, N, dtype=np.int64)


def report(tag, cen, f0, f1, gam_star=None):
    p = cen.p
    maxspor, best_g, n_deg, n_none = cen.line_census(f0, f1)
    Zc = int((f1 == 0).sum())
    line = [f"{tag}: |Z|={Zc} degenerate-subsets={n_deg}"]
    tab = []
    for t in range(7, 15):
        Nt = int((maxspor >= t).sum())
        ann = 0
        from math import comb
        ann = comb(N - Zc, t) * p ** (6 - t)
        tab.append(f"t={t}:{Nt}(ann~{ann:.2g})")
    line.append("  N_t " + " ".join(tab))
    top = np.argsort(maxspor)[::-1][:3]
    tops = ", ".join(f"spor={int(maxspor[i])}@gam={int(best_g[i])}" for i in top)
    line.append(f"  top clusters: {tops}"
                + (f"  [plant at gam*={gam_star}]" if gam_star is not None else ""))
    print("\n".join(line))


def main():
    for p in (97, 193):
        cen = Census(p)
        print(f"===== p={p}, mu_32, k=5, C(32,6)={len(SUB)} subsets/line =====")
        for i in range(3):
            report(f"E1.{i} random", cen, word_rand(p), word_rand(p))
        # planted: b = codeword corrupted to agreement 12, planted at gam*=17
        for i in range(3):
            coef = rng.integers(0, p, K, dtype=np.int64)
            u = np.zeros(N, dtype=np.int64)
            for c in coef[::-1]:
                u = (u * cen.X + c) % p
            b = u.copy()
            corrupt = rng.permutation(N)[:N - 12]
            b[corrupt] = (b[corrupt] + rng.integers(1, p, len(corrupt))) % p
            f1 = word_rand(p)
            f0 = (b - 17 * f1) % p
            report(f"E2.{i} planted(agr12)", cen, f0, f1, gam_star=17)
        # scalar line through the same kind of bad word
        report("E3 scalar f1=3*f0", cen, b, (3 * b) % p)
        # zero-rich f1: 8 zeros
        f1z = word_rand(p)
        f1z[rng.permutation(N)[:8]] = 0
        report("E4 zero-rich f1(|Z|=8)", cen, word_rand(p), f1z)


if __name__ == "__main__":
    main()
