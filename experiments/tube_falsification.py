#!/usr/bin/env python3
r"""FALSIFICATION EXPERIMENT for the Fiber-Rigidity Lemma
(notes/DERIVATION_the_best_bound_20260812.md §5.2, protocol §5.4).

THE CLAIM UNDER TEST.  For C = RS[F_q, L, k] with L a smooth (2-power) multiplicative
subgroup, and a line l = {f1 + g*f2}, define the TUBE

    T(l, delta) = #{ w in C : exists gamma, Delta(f1 + gamma*f2, w) <= delta }.

Fiber-Rigidity says: a LARGE tube at delta below the Elias radius r_E forces the
DIRECTION f2 to be "fiber-structured" -- i.e. after subtracting a codeword, f2 is
constant on the fibers of some x -> x^m (m | n, m >= 2).  A large tube at delta < r_E
with a NON-fiber direction REFUTES the lemma (and is a new attack).

THE STRUCTURAL TEST IS EXACT AND CHEAP.  On the subgroup L, F^L = F[x]/(x^n - 1) and
C = span{x^i : i < k}.  Functions constant on fibers of x -> x^m are spanned by
{x^{jm}}.  So f2 is fiber-structured mod C iff every monomial coefficient c_i of f2
with i >= k has m | i, i.e. iff

    g := gcd( {i >= k : c_i != 0} U {n} )  satisfies  g >= 2.

A random f2 has g = 1.  KKH's direction f2 = x^{(r-1)m} has g = m.

THE TUBE ALGORITHM is exact and O(C(n,k) * n), independent of q:  a tube codeword
agrees with some f1+gamma*f2 on >= t = (1-delta)n points, hence on some k-subset B of
them, hence equals Interp_B(f1|_B) + gamma * Interp_B(f2|_B) =: A_B + gamma*C_B --
AFFINE IN gamma.  With alpha = A_B - f1 and beta = C_B - f2, a point x agrees iff
alpha(x) + gamma*beta(x) = 0, which pins ONE gamma when beta(x) != 0 and holds for ALL
gamma when alpha(x) = beta(x) = 0.  So per subset: one histogram over gamma.
"""
import itertools
import sys
from math import comb, gcd, log2, log, sqrt
import numpy as np


# ---------------------------------------------------------------- field / domain
def primitive_root(q):
    m, fac = q - 1, []
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // p, q) != 1 for p in fac):
            return g
    raise RuntimeError("no primitive root")


def smooth_subgroup(q, n):
    """L = the multiplicative subgroup of F_q^* of order n (n a power of 2)."""
    assert (q - 1) % n == 0, f"need n | q-1 ({n}, {q-1})"
    w = pow(primitive_root(q), (q - 1) // n, q)
    L = [1]
    for _ in range(n - 1):
        L.append(L[-1] * w % q)
    assert len(set(L)) == n and pow(w, n, q) == 1
    return np.array(L, dtype=np.int64)


# ---------------------------------------------------------------- radii
def Hq(d, q):
    if d <= 0:
        return 0.0
    if d >= 1:
        return 1.0
    lq = log(q)
    return (d * log(q - 1) - d * log(d) - (1 - d) * log(1 - d)) / lq


def elias_radius(rho, q):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2
        if Hq(mid, q) < 1 - rho:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def expected_tube(n, q, k, t):
    """E|Lambda(D, delta, f1)| for a RANDOM linear code D of dimension k+1."""
    tot = sum(comb(n, j) * (q - 1) ** (n - j) for j in range(t, n + 1))
    return tot * q ** (k + 1) / q ** n


# ---------------------------------------------------------------- the cell
class Cell:
    def __init__(self, n, q, k, chunk=None, cache=True):
        self.n, self.q, self.k = n, q, k
        self.rho = k / n
        self.L = smooth_subgroup(q, n)
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = pow(a, q - 2, q)
        self.subsets = np.array(
            list(itertools.combinations(range(n), k)), dtype=np.int64)
        self.nsub = len(self.subsets)
        if chunk is None:
            chunk = max(1, min(4000, int(4e7 / max(1, n * n))))
        self.chunk = chunk
        self.cache = cache
        self._basis = {}
        # monomial evaluation matrix MON[i, x] = L[x]^i   (for building words)
        self.MON = np.ones((n, n), dtype=np.int64)
        for i in range(1, n):
            self.MON[i] = self.MON[i - 1] * self.L % q
        # inverse DFT: coefficient extraction c_i = (1/n) sum_x f(x) x^{-i}
        ninv = pow(n % q, q - 2, q)
        self.IDFT = np.zeros((n, n), dtype=np.int64)
        for i in range(n):
            for xi, x in enumerate(self.L):
                self.IDFT[i, xi] = ninv * pow(int(x), (q - 1 - i) % (q - 1), q) % q

    # ---- Lagrange extension bases, per chunk
    def basis(self, lo, hi):
        key = (lo, hi)
        if key in self._basis:
            return self._basis[key]
        q, n, k, L = self.q, self.n, self.k, self.L
        S = self.subsets[lo:hi]
        M = len(S)
        XB = L[S]                                        # (M,k)
        D = (L[None, None, :] - XB[:, :, None]) % q       # (M,k,n)
        num = np.ones((M, k, n), dtype=np.int64)
        for j in range(k):
            f = np.repeat(D[:, j, :][:, None, :], k, axis=1)
            f[:, j, :] = 1
            num = num * f % q
        den = np.ones((M, k), dtype=np.int64)
        E = (XB[:, :, None] - XB[:, None, :]) % q         # (M,k,k)
        for j in range(k):
            col = E[:, :, j].copy()
            col[:, j] = 1
            den = den * col % q
        B = num * self.INV[den][:, :, None] % q
        if self.cache:
            self._basis[key] = B
        return B

    # ---- the exact tube
    def tube(self, f1, f2, t, collect=True):
        """Returns dict with tube size, #close gammas, whether the line is jointly
        close, and (optionally) the codeword set."""
        q, n, k = self.q, self.n, self.k
        f1 = np.asarray(f1, dtype=np.int64) % q
        f2 = np.asarray(f2, dtype=np.int64) % q
        words, gammas = set(), set()
        jointly_close = False
        for lo in range(0, self.nsub, self.chunk):
            hi = min(lo + self.chunk, self.nsub)
            S = self.subsets[lo:hi]
            B = self.basis(lo, hi)
            A = np.einsum('mk,mkn->mn', f1[S], B) % q
            C = np.einsum('mk,mkn->mn', f2[S], B) % q
            alpha = (A - f1[None, :]) % q
            beta = (C - f2[None, :]) % q
            Z = ((alpha == 0) & (beta == 0)).sum(axis=1)
            if (Z >= t).any():
                jointly_close = True
            G = np.where(beta != 0,
                         (q - alpha) % q * self.INV[beta] % q, q)
            cnt = (G[:, :, None] == G[:, None, :]).sum(axis=2)
            ok = (G != q) & (Z[:, None] + cnt >= t)
            mi = np.argwhere(ok)
            for m, i in mi:
                g = int(G[m, i])
                gammas.add(g)
                if collect:
                    words.add(tuple(int(v) for v in (A[m] + g * C[m]) % q))
        return {"tube": len(words) if collect else None,
                "n_close_gamma": len(gammas),
                "jointly_close": jointly_close,
                "words": words if collect else None}

    # ---- structure of a direction
    def fiber_gcd(self, f2):
        """g = gcd({i >= k : c_i != 0} U {n}); g >= 2  <=>  fiber-structured mod C.

        RAW invariant, in the given monomial frame only.  Use fiber_gcd_mod_aut for
        the correct (automorphism-invariant) test -- see reversal() below.
        """
        q, n, k = self.q, self.n, self.k
        c = self.IDFT @ (np.asarray(f2, dtype=np.int64) % q) % q
        hi = [i for i in range(k, n) if c[i] != 0]
        g = n
        for i in hi:
            g = gcd(g, i)
        return g, hi

    def reversal(self, f):
        """T(f)(x) := x^{k-1} f(1/x).

        T maps C to C (it reverses the coefficient list of a degree-<k polynomial) and
        is Hamming-isometric (it permutes L by x -> 1/x and rescales each coordinate by
        the nonzero x^{k-1}).  Hence T is an AUTOMORPHISM of (C, L): it maps lines to
        lines and PRESERVES TUBE SIZES.  On monomials it acts by  x^j -> x^{k-1-j}.
        On the subgroup L[i] = w^i, so 1/L[i] = L[(n-i) mod n] and T is index reversal
        times the monomial x^{k-1}.
        """
        q, n, k = self.q, self.n, self.k
        f = np.asarray(f, dtype=np.int64) % q
        idx = (n - np.arange(n)) % n
        return f[idx] * self.MON[k - 1] % q

    def fiber_gcd_mod_aut(self, f2):
        """The CORRECT fiber invariant: the raw gcd maximised over the automorphism
        frames.  A direction counts as fiber-structured if it is so in ANY frame.

        Necessary because the tube is Aut-invariant while the raw monomial support is
        not: e.g. at n=16, k=8, the direction x^11 + 7x^15 has raw gcd 1 but maps under
        T to x^12 + 7x^8, raw gcd 4 -- and both have tube 132.
        """
        return max(self.fiber_gcd(f2)[0], self.fiber_gcd(self.reversal(f2))[0])

    def monomial(self, e):
        return self.MON[e % self.n].copy()


# ---------------------------------------------------------------- experiment parts
def kkh_line(cell, s):
    """KKH fiber line at quotient level s (m = n/s): f1 = x^{rm}, f2 = x^{(r-1)m},
    with r the largest index whose code degree (r-2)m fits under k-1."""
    n, k = cell.n, cell.k
    m = n // s
    r = (k - 1) // m + 2
    if r > s or r < 2:
        return None
    return dict(s=s, m=m, r=r, t=r * m,
                f1=cell.monomial(r * m), f2=cell.monomial((r - 1) * m))


def run_cell(n, q, k, n_random=200, hill_restarts=0, hill_steps=0, seed=0,
             collect=True, verbose=True):
    rng = np.random.default_rng(seed)
    cell = Cell(n, q, k, cache=(n <= 32))
    rho = k / n
    rE = elias_radius(rho, q)
    joh = 1 - sqrt(rho)
    tE = int(np.floor((1 - rE) * n))          # smallest t at/above the Elias radius
    tJ = int(np.ceil((1 - joh) * n))
    print(f"\n{'='*78}\nCELL  n={n}  q={q}  k={k}  rho={rho}   |subsets|={cell.nsub}")
    print(f"  Johnson  delta={joh:.4f} (t>={tJ})   Elias r_E={rE:.4f} (t<={tE})"
          f"   capacity={1-rho+1/n:.4f}")
    ts = sorted({t for t in range(max(k + 1, tE), tJ + 1)} |
                {tE, tE + 1, tE + 2} & set(range(k + 1, n + 1)))
    ts = [t for t in ts if k + 1 <= t <= n]
    print(f"  testing agreement thresholds t = {ts}"
          f"  (delta = {[round(1-t/n,4) for t in ts]})")
    print(f"  E[tube] for a RANDOM dim-{k+1} code: "
          f"{ {t: f'{expected_tube(n,q,k,t):.3g}' for t in ts} }")

    results = {}
    for t in ts:
        delta = 1 - t / n
        inwin = joh <= delta <= rE
        print(f"\n--- t={t}  delta={delta:.4f}  "
              f"{'IN WINDOW (Johnson,r_E)' if inwin else ('ABOVE r_E' if delta > rE else 'below Johnson')}")

        # (A) fiber lines
        fib = []
        s = 2
        while s <= n:
            spec = kkh_line(cell, s)
            if spec and spec["t"] == t:
                r = cell.tube(spec["f1"], spec["f2"], t, collect=collect)
                g, _ = cell.fiber_gcd(spec["f2"])
                fib.append((spec["s"], spec["m"], spec["r"], r["tube"],
                            r["n_close_gamma"], r["jointly_close"], g))
            s *= 2
        for (s_, m_, r_, tb, ng, jc, g) in fib:
            print(f"    FIBER s={s_:>3} m={m_:>2} r={r_:>2}: tube={tb:<7} "
                  f"#close_gamma={ng:<5} jointly_close={jc}  fiber_gcd={g}"
                  f"   [predicted C(s,r)={comb(s_, r_)}]")
        if not fib:
            print("    FIBER: no construction lands on this t")

        # (B) random lines
        best_rand, best_pair = -1, None
        tot = 0
        for _ in range(n_random):
            f1 = rng.integers(0, q, size=n)
            f2 = rng.integers(0, q, size=n)
            r = cell.tube(f1, f2, t, collect=collect)
            tot += r["tube"]
            if r["tube"] > best_rand:
                best_rand, best_pair = r["tube"], (f1.copy(), f2.copy(), r)
        print(f"    RANDOM lines ({n_random}): mean tube={tot/n_random:.3f}  "
              f"max tube={best_rand}")
        if best_pair:
            g, _ = cell.fiber_gcd(best_pair[1])
            print(f"      best random: fiber_gcd={g}  "
                  f"#close_gamma={best_pair[2]['n_close_gamma']}  "
                  f"jointly_close={best_pair[2]['jointly_close']}")

        # (C) adversarial hill-climb -- THE FALSIFICATION ATTEMPT
        champ = None
        for restart in range(hill_restarts):
            f1 = rng.integers(0, q, size=n)
            f2 = rng.integers(0, q, size=n)
            cur = cell.tube(f1, f2, t, collect=True)["tube"]
            for _ in range(hill_steps):
                which = rng.integers(0, 2)
                pos = rng.integers(0, n)
                val = rng.integers(0, q)
                g1, g2 = f1.copy(), f2.copy()
                (g1 if which == 0 else g2)[pos] = val
                new = cell.tube(g1, g2, t, collect=True)["tube"]
                if new >= cur:
                    f1, f2, cur = g1, g2, new
            g, hi = cell.fiber_gcd(f2)
            r = cell.tube(f1, f2, t, collect=True)
            if champ is None or cur > champ[0]:
                champ = (cur, g, r["jointly_close"], r["n_close_gamma"], f2.copy())
            print(f"    HILL restart {restart}: tube={cur:<6} fiber_gcd={g}  "
                  f"jointly_close={r['jointly_close']}")
        if champ:
            cur, g, jc, ng, f2c = champ
            fibmax = max([f[3] for f in fib], default=0)
            verdict = ("CONSISTENT (fiber-structured)" if g >= 2 else
                       ("REFUTATION CANDIDATE" if cur > max(fibmax, best_rand) and not jc
                        else "consistent (non-fiber but tube not large)"))
            print(f"    HILL BEST: tube={cur}  fiber_gcd={g}  jointly_close={jc}"
                  f"  vs fiber-max={fibmax} random-max={best_rand}  ==> {verdict}")

        results[t] = dict(delta=delta, in_window=inwin, fiber=fib,
                          rand_max=best_rand, hill=champ)
    return cell, results


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "n16"
    if which == "n16":
        run_cell(16, 1153, 8, n_random=300, hill_restarts=3, hill_steps=120, seed=1)
        run_cell(16, 1153, 4, n_random=300, hill_restarts=3, hill_steps=120, seed=2)
    elif which == "n32":
        run_cell(32, 193, 4, n_random=150, hill_restarts=2, hill_steps=60, seed=3)
    elif which == "n32b":
        run_cell(32, 577, 8, n_random=12, hill_restarts=0, hill_steps=0, seed=4)
    elif which == "n64":
        # C(64,4) = 635376 subsets per tube evaluation (~16 s), so the budget is
        # spent on the fiber lines + an annealed check + the quantization check.
        run_cell(64, 193, 4, n_random=8, hill_restarts=0, hill_steps=0, seed=5)
