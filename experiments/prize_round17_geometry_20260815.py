#!/usr/bin/env python3
"""PRIZE ROUND 17 -- the geometry of the tower, and the interpolation question.

A fast exact engine (vectorised over ALL agreement sets at once) + three probes.

ENGINE.  For a cell (q, n, k, sigma), t = n-k-sigma, agreement sets A have size
k+sigma.  The dual D_A = {h in F^A : sum_{x in A} h_x x^j = 0, j < k} has
dimension sigma and depends only on A, so it is precomputed once.  Then for a
pair (f1,f2):

    a_A := D_A f1|_A,  b_A := D_A f2|_A   in F^sigma,
    A witnesses the direction [alpha:beta]  <=>  rank[a_A ; b_A] = 1,
                                                 (alpha,beta) ~ (b_j, -a_j),
    rank 0 = joint explanation (excluded), rank 2 = nothing.

B = #distinct directions witnessed by some |A| = k+sigma.  (Restricting to
|A| = k+sigma exactly is a lower bound on B, which is what a search wants.)

THE MODEL under test (the tower/two-currency law of LITREVIEW_CODING_BOUNDS):

    MaxB(sigma) = max over m | gcd(n,k), m | sigma', sigma' >= sigma of
                    Count(m, sigma') = C(n/m, (n-k-sigma')/m) * q^{1 - sigma'/m}

m = 1 is the entropy floor; m = sigma' is the KKH/coset term (no q at all).
The maximum over sigma' >= sigma is forced by monotonicity of eps_mca in delta.

PROBES.
  P1  pullback: build a bad pair at level m (i.e. on mu_{n/m}) and lift it by
      x -> x^m; check B_lift >= B_base and compare with Count(m, sigma).
  P2  THE INTERPOLATION QUESTION: at each surplus, run an adversarial search
      (random + hill-climb + every pullback seed) and compare max B with the
      model.  The sharp case is a surplus with a SMALL 2-adic valuation, where
      the tower offers nothing at that surplus and the model's value comes from
      the next level up.
  P3  resonance control: q = 97 is a (3,32)-sporadic prime (the season's
      resonance laws), so every measurement is repeated over several primes and
      reported against the measured resonance depth of mu_n in F_q -- the least
      number of distinct n-th roots of unity summing to zero.

Run:  python3 experiments/prize_round17_geometry_20260815.py
"""

import functools
import itertools
from math import comb, gcd

import numpy as np

print = functools.partial(print, flush=True)


# ------------------------------------------------------------------ GF(p) helpers


def nullspace_mod(M, p):
    """Basis (rows) of {x : M x = 0} over GF(p).  M is a list of lists."""
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    piv, r = [], 0
    for c in range(cols):
        s = next((i for i in range(r, rows) if M[i][c] % p), None)
        if s is None:
            continue
        M[r], M[s] = M[s], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(cols)]
        piv.append(c)
        r += 1
    basis = []
    for f in (j for j in range(cols) if j not in piv):
        v = [0] * cols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][f]) % p
        basis.append(v)
    return basis


def mu(n, q):
    """The group mu_n inside F_q^*, as a list, generator first."""
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError("no mu_n")


def res_depth_or_none(dom, q, maxm=7):
    """Least r >= 3 with a SUBSUM-FREE vanishing sum of r distinct elements.

    (r = 2 is trivial whenever -1 is in the group, i.e. always for even n: the
    season's m-term resonance laws count sums with no proper vanishing subsum.)
    """
    n = len(dom)
    for r in range(3, min(maxm, n) + 1):
        for S in itertools.combinations(dom, r):
            if sum(S) % q:
                continue
            free = True
            for j in range(1, r):
                if any(sum(T) % q == 0 for T in itertools.combinations(S, j)):
                    free = False
                    break
            if free:
                return r
    return None


# ------------------------------------------------------------------ the engine


class Fast:
    def __init__(self, q, n, k, sigma):
        self.q, self.n, self.k, self.sigma = q, n, k, sigma
        self.t = n - k - sigma
        self.asize = k + sigma
        self.dom = mu(n, q)
        idx, bas = [], []
        for A in itertools.combinations(range(n), self.asize):
            V = [[pow(self.dom[i], j, q) for i in A] for j in range(k)]
            ns = nullspace_mod(V, q)
            assert len(ns) == sigma, (len(ns), sigma)
            idx.append(A)
            bas.append(ns)
        self.idx = np.array(idx, dtype=np.int64)            # (NA, asize)
        self.bas = np.array(bas, dtype=np.int64)            # (NA, sigma, asize)
        self.NA = len(idx)

    def _ab(self, f):
        F = np.asarray(f, dtype=np.int64)[self.idx]          # (NA, asize)
        return np.einsum("nsa,na->ns", self.bas, F) % self.q

    def bad(self, f1, f2):
        """Set of witnessed directions (projective (alpha,beta))."""
        q, s = self.q, self.sigma
        a, b = self._ab(f1), self._ab(f2)
        if s == 1:
            par = np.ones(self.NA, dtype=bool)
        else:
            par = np.ones(self.NA, dtype=bool)
            for i in range(s):
                for j in range(i + 1, s):
                    par &= (a[:, i] * b[:, j] - a[:, j] * b[:, i]) % q == 0
        nz = (a != 0).any(axis=1) | (b != 0).any(axis=1)
        sel = np.nonzero(par & nz)[0]
        out = set()
        for r in sel:
            ar, br = a[r], b[r]
            j = int(np.argmax((ar != 0) | (br != 0)))
            al, be = int(br[j]) % q, (-int(ar[j])) % q
            out.add((al * pow(be, q - 2, q) % q, 1) if be else (1, 0))
        return out

    def B(self, f1, f2):
        return len(self.bad(f1, f2))


def count_model(q, n, k, sigma_from):
    """max over levels m | gcd(n,k), m | sigma', sigma' >= sigma_from."""
    best, arg = 0.0, None
    g = gcd(n, k)
    for m in [d for d in range(1, g + 1) if g % d == 0 and n % d == 0]:
        for sp in range(sigma_from, n - k):
            if sp % m or (n - k - sp) % m:
                continue
            c = comb(n // m, (n - k - sp) // m) * q ** (1 - sp // m)
            if c > best:
                best, arg = c, (m, sp)
    return best, arg


# ------------------------------------------------------------------ probes


def pullback(dom_base, dom_lift, m, q, f):
    ix = {y: i for i, y in enumerate(dom_base)}
    return [f[ix[pow(x, m, q)]] for x in dom_lift]


def P1(q):
    print(f"P1  PULLBACK, q={q}: base (n=8,k=2) lifted by x->x^2 to (n=16,k=4)")
    base_sigmas = [1, 2, 3]
    rng = np.random.default_rng(17)
    for sb in base_sigmas:
        b = Fast(q, 8, 2, sb)
        l = Fast(q, 16, 4, 2 * sb)
        rows = []
        for _ in range(8):
            f1 = list(rng.integers(0, q, 8))
            f2 = list(rng.integers(0, q, 8))
            Bb = b.B(f1, f2)
            g1 = pullback(b.dom, l.dom, 2, q, f1)
            g2 = pullback(b.dom, l.dom, 2, q, f2)
            rows.append((Bb, l.B(g1, g2)))
        mdl, arg = count_model(q, 16, 4, 2 * sb)
        print(f"    base sigma={sb} (t={b.t}) -> lift sigma={2*sb} (t={l.t}): "
              f"(B_base,B_lift) = {rows}")
        print(f"       lift model max = {mdl:.4g} at (m,sigma')={arg};  "
              f"monotone: {'OK' if all(x <= y for x, y in rows) else 'VIOLATED'}")
    print()


def search(cell, seeds, rng, n_random=40, n_climb=250):
    """Adversarial max of B: random starts + coordinate hill-climb + seeds."""
    q, n = cell.q, cell.n
    best, arg = -1, None
    cands = list(seeds)
    for _ in range(n_random):
        cands.append((list(rng.integers(0, q, n)), list(rng.integers(0, q, n))))
    for f1, f2 in cands:
        f1, f2 = list(f1), list(f2)
        cur = cell.B(f1, f2)
        for _ in range(n_climb):
            which = int(rng.integers(0, 2))
            pos = int(rng.integers(0, n))
            f = f1 if which == 0 else f2
            old = f[pos]
            f[pos] = int(rng.integers(0, q))
            new = cell.B(f1, f2)
            if new >= cur:
                cur = new
            else:
                f[pos] = old
        if cur > best:
            best, arg = cur, (f1[:], f2[:])
    return best, arg


def class_exchange(cell, m, rng):
    """FIBRE mechanism: a DIFFERENT codeword on each coset of mu_m."""
    q, n, k, dom = cell.q, cell.n, cell.k, cell.dom
    cls = {}
    for i, x in enumerate(dom):
        cls.setdefault(pow(x, m, q), []).append(i)
    out = []
    for _ in range(2):
        f = [0] * n
        for _key, idxs in cls.items():
            c = [int(v) for v in rng.integers(0, q, k)]
            for i in idxs:
                f[i] = sum(c[j] * pow(dom[i], j, q) for j in range(k)) % q
        out.append(f)
    return out


def fibre_model(q, n, k, sigma_from):
    """max over m >= k+sigma-1 (m | n) of (n/m - 1) n, monotone in sigma."""
    best, arg = 0, None
    for sp in range(sigma_from, n - k):
        m = 1
        while m < k + sp - 1:
            m *= 2
        if m > n or n % m:
            continue
        v = (n // m - 1) * n
        if v > best:
            best, arg = v, (m, sp)
    return best, arg


def kkh_seeds(cell):
    """Every pullback/KKH seed available at this cell."""
    q, n, k, sigma = cell.q, cell.n, cell.k, cell.sigma
    out = []
    for m in range(1, k + 1):
        if n % m or k % m or m > sigma:
            continue
        r = k // m + 1
        if n - r * m != cell.t:
            continue
        G = {pow(x, m, q) for x in cell.dom}
        zeta = next(z for z in range(2, q) if z not in G)
        u0, u1 = [], []
        for x in cell.dom:
            inv = pow((pow(x, m, q) - zeta) % q, q - 2, q)
            u0.append(pow(x, r * m, q) * inv % q)
            u1.append(inv)
        out.append((u0, u1))
    # fibre seeds: a different codeword on each coset, every level
    rngc = np.random.default_rng(31337)
    for m in (2, 4, 8, 16, 32):
        if m > n or n % m:
            continue
        for _ in range(4):
            out.append(tuple(class_exchange(cell, m, rngc)))
    # generic pullback seeds: a random pair from level m, lifted
    rng = np.random.default_rng(99)
    for m in range(2, k + 1):
        if n % m or k % m or sigma % m:
            continue
        base = Fast(q, n // m, k // m, sigma // m)
        for _ in range(3):
            f1 = list(rng.integers(0, q, n // m))
            f2 = list(rng.integers(0, q, n // m))
            out.append((pullback(base.dom, cell.dom, m, q, f1),
                        pullback(base.dom, cell.dom, m, q, f2)))
    return out


def P2(q, n, k, sigmas):
    print(f"P2  INTERPOLATION, q={q}, n={n}, k={k} (rate {k}/{n}), "
          f"gcd(n,k)={gcd(n,k)}")
    print("{:>6} {:>4} {:>9} {:>12} {:>14} {:>9} {:>8}".format(
        "sigma", "t", "v2(sigma)", "floor(m=1)", "model max (m,s')",
        "measured", "meas/model"))
    rng = np.random.default_rng(20260815 + q)
    for sigma in sigmas:
        cell = Fast(q, n, k, sigma)
        floor = comb(n, cell.t) * q ** (1 - sigma)
        mdl, arg = count_model(q, n, k, sigma)
        fib, farg = fibre_model(q, n, k, sigma)
        if fib > mdl:
            mdl, arg = fib, ("fibre",) + farg
        best, _ = search(cell, kkh_seeds(cell), rng)
        v2 = (sigma & -sigma).bit_length() - 1
        verdict = f"{best/max(mdl,1e-9):.2f}x"
        print("{:>6} {:>4} {:>9} {:>12.4g} {:>8.4g} {!s:>6} {:>9} {:>8}".format(
            sigma, cell.t, v2, floor, mdl, arg, best, verdict))
    print()


def main():
    primes = [97, 113, 193, 241]
    print("PRIZE ROUND 17 -- tower geometry and the interpolation question")
    print()
    print("P3  RESONANCE CONTROL (q=97 is (3,32)-sporadic; least r with r "
          "distinct elements of mu_n summing to 0)")
    for q in primes:
        for n in (8, 16):
            d = res_depth_or_none(mu(n, q), q)
            print(f"    q={q:>5}  mu_{n:<3}: resonance depth {d}")
    print()

    for q in primes:
        P1(q)

    for q in primes:
        P2(q, 16, 4, [1, 2, 3, 4, 5, 6])
    for q in (97, 193):
        P2(q, 16, 8, [1, 2, 3, 4, 5, 6, 7])


if __name__ == "__main__":
    main()
