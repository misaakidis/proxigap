#!/usr/bin/env python3
"""M3 visibility probe, iteration 3: fiber-driven words at the boundary shape.

Locator correspondence: an m-subset M of mu_n with (p_1,p_2)(M) = z has
sigma_M = x^m - e_1 x^{m-1} + e_2 x^{m-2} + (lower), e_1 = z_1,
e_2 = (z_1^2 - z_2)/2. With f(a) := -S_z(a), S_z the fixed top part, every
fiber element M gives tau_M = sigma_M - S_z in RS[F_p, mu_n, k=m-2] agreeing
with f on exactly M. So L_t(f) >= X_z at t = m — fiber mass becomes list mass.

Configs (boundary shape s/sqrt(p) ~ 1): (p,n,m) = (257,16,8), (577,24,8);
k = 6, t = 8; Johnson agr = sqrt(nk); generalized-pencil floor = (n-5)/3.

PREDICTIONS X1-X5 (n=16, registered before its first run):
  X1: argmax_z X_z at z=(0,0), fiber = coset-structural + O(annealed) gas.
  X2: fiber word f=-a^8 has L_8 >= X_0 > pencil floor 3.
  X3: f is EVEN (f_o == 0): gamma-variance of folded distance EXACTLY 0,
      D_fold <= 0.5 — maximal antipodal visibility.
  X4: no adversarial word with L >= 4, D_fold >= 0.65, nonzero fold variance.
  X5: contamination kills the list faster than it hides the signature.
RESULTS n=16 (first run): X1 PASS (X_0 = 6 = all coset pairs, gas 0; the
  mu_8-cosets ARE coset pairs); X2 PASS (L = 6 = X_0 > 3); X3 PASS EXACTLY
  (D_fold = 0.500, var = 0.0000, even); X5 PASS (c=1: L 6->3.0 while D_fold
  stays 0.499, var 0.004); X4 PASS as registered, with an honest caveat:
  pencils reach L=5 (empirical incidence floor is 5, not 3) and the climb's
  L=5 word has D_fold 0.625 but var = 0.0000 (it is EVEN — still visible).
  Arithmetic excess over incidence at n=16 is only +1 -> scale up.

PREDICTIONS Y1-Y5 (n=24/F_577, registered after the census pre-check
[X_(0,0)=15 = all 15 mu_4-coset pairs, argmax fiber 22 at z=(294,0)-orbit]
but BEFORE any list/fold measurement):
  Y1: the argmax fiber (294,0) decomposes fully into QUARTER-PAIR structure
      (4 disjoint pairs {a, z^6 a}, i = z^6, i^2 = -1, killing p_2 pairwise),
      gas <= 2.
  Y2: fiber words: f_0 (z=0): L >= 15, even, var 0, D_fold <= 0.5;
      f_q (z=(294,0)): L >= 22 — beyond the incidence reach by ~x3.
  Y3: f_q is NOT even: depth-1 gamma-variance > 0; but D_fold(f_q) sits
      below the generic baseline, and there is a RESONANT challenge
      gamma* = e_2/e_1 where the folded word collapses to the pure power
      word one level down: min_gamma dist notably below the mean
      (predict D_min <= 0.75 * D_mean; generic words have D_min ~ D_mean).
  Y4: pencils/climbs stay at L <= ~8 with D_fold >= 0.55 and flat gamma
      dispersion; nothing generic approaches L = 15/22.
  Y5: the corpus conjecture 'Lambda_max = X_(0,0)' needs refinement at
      v_2(p-1) >= 2 shapes: the true argmax is the LARGEST structured
      sector (here quarter-pairs at z != 0), still condensate, still
      fold-tower-visible. (Recorded as a finding for condensate_rigidity.)
"""

import itertools
import random
from collections import Counter

import numpy as np

rng = random.Random(43)


def primitive_root(p):
    fac, mm, q = [], p - 1, 2
    while q * q <= mm:
        if mm % q == 0:
            fac.append(q)
            while mm % q == 0:
                mm //= q
        q += 1
    if mm > 1:
        fac.append(mm)
    for gg in range(2, p):
        if all(pow(gg, (p - 1) // f, p) != 1 for f in fac):
            return gg


def lagrange_tensor(points, positions, p):
    """T[s,m,j]: subset s of `positions` (k-tuples), eval at points[m] of the
    j-th Lagrange basis poly of that subset."""
    subs = list(positions)
    T = np.zeros((len(subs), len(points), len(subs[0])), dtype=np.int64)
    for s_i, Ts in enumerate(subs):
        for j, tj in enumerate(Ts):
            den = 1
            for l in Ts:
                if l != tj:
                    den = den * (points[tj] - points[l]) % p
            den = pow(den, -1, p)
            for m_ in range(len(points)):
                num = 1
                for l in Ts:
                    if l != tj:
                        num = num * (points[m_] - points[l]) % p
                T[s_i, m_, j] = num * den % p
    return T, np.array(subs)


class Cfg:
    def __init__(self, p, n, m):
        self.p, self.n, self.m = p, n, m
        self.k, self.t = m - 2, m
        z = pow(primitive_root(p), (p - 1) // n, p)
        assert pow(z, n // 2, p) == p - 1
        self.zeta = z
        self.X = [pow(z, i, p) for i in range(n)]
        self.INV2 = pow(2, -1, p)
        self.INVX = [pow(x, -1, p) for x in self.X]
        self.GAMMAS = [rng.randrange(p) for _ in range(12)]
        print(f"  building interpolation tensors (C({n},{self.k})="
              f"{len(list(itertools.combinations(range(n), self.k)))}) ...")
        self.E, self.IDX = lagrange_tensor(
            self.X, itertools.combinations(range(n), self.k), p)
        h = n // 2
        self.XF = [pow(z, 2 * i, p) for i in range(h)]
        kf = (self.k + 1) // 2
        self.EF, self.IDXF = lagrange_tensor(
            self.XF, itertools.combinations(range(h), kf), p)

    def list_size(self, f):
        fv = np.asarray(f, dtype=np.int64)
        evals = np.einsum("smk,sk->sm", self.E, fv[self.IDX]) % self.p
        agr = (evals == fv).sum(axis=1)
        keys = {tuple(evals[s, :self.k]) for s in np.nonzero(agr >= self.t)[0]}
        return len(keys)

    def dist_folded(self, vals):
        fv = np.asarray(vals, dtype=np.int64)
        evals = np.einsum("smk,sk->sm", self.EF, fv[self.IDXF]) % self.p
        return len(vals) - (evals == fv).sum(axis=1).max()

    def fold_stats(self, f, extra_gammas=()):
        p, h = self.p, self.n // 2
        fe = [(f[j] + f[j + h]) * self.INV2 % p for j in range(h)]
        fo = [(f[j] - f[j + h]) * self.INV2 * self.INVX[j] % p
              for j in range(h)]
        ds = [self.dist_folded([(fe[j] + gm * fo[j]) % p for j in range(h)])
              / h for gm in self.GAMMAS]
        ex = {gm: self.dist_folded([(fe[j] + gm * fo[j]) % p
                                    for j in range(h)]) / h
              for gm in extra_gammas}
        return np.mean(ds), np.std(ds), np.min(ds), ex

    def stats(self, f):
        dm, dv, dmin, _ = self.fold_stats(f)
        return self.list_size(f), dm, dv, dmin

    # constructions
    def fiber_word(self, z1=0, z2=0):
        p, m = self.p, self.m
        e1 = z1 % p
        e2 = (z1 * z1 - z2) * self.INV2 % p
        return [(-(pow(a, m, p) - e1 * pow(a, m - 1, p)
                   + e2 * pow(a, m - 2, p))) % p for a in self.X]

    def rand_word(self):
        return [rng.randrange(self.p) for _ in range(self.n)]

    def pencil_word(self):
        p, n, k, t = self.p, self.n, self.k, self.t
        common = rng.sample(range(n), k - 1)
        rest = [i for i in range(n) if i not in common]
        rng.shuffle(rest)
        f = [rng.randrange(p) for _ in range(n)]
        priv = t - (k - 1)
        for li in range((n - (k - 1)) // priv):
            block = rest[li * priv:(li + 1) * priv]
            pts = {i: f[i] for i in common}
            pts[block[0]] = rng.randrange(p)
            Ts = sorted(pts)
            cw = [0] * n
            for tj in Ts:
                den = 1
                for l in Ts:
                    if l != tj:
                        den = den * (self.X[tj] - self.X[l]) % p
                coef = pts[tj] * pow(den, -1, p) % p
                for m_ in range(n):
                    num = 1
                    for l in Ts:
                        if l != tj:
                            num = num * (self.X[m_] - self.X[l]) % p
                    cw[m_] = (cw[m_] + coef * num) % p
            for i in block:
                f[i] = cw[i]
        return f

    def contaminate(self, f, c):
        f2 = list(f)
        for i in rng.sample(range(self.n), c):
            f2[i] = (f2[i] + rng.randrange(1, self.p)) % self.p
        return f2

    def climb(self, seeds, steps):
        best = None
        for f in seeds:
            s = self.stats(f)
            if best is None or (s[0], s[1]) > best[0]:
                best = ((s[0], s[1]), list(f), s)
        for _ in range(steps):
            f = list(best[1])
            for _ in range(rng.choice([1, 1, 2])):
                f[rng.randrange(self.n)] = rng.randrange(self.p)
            s = self.stats(f)
            if (s[0], s[1]) >= best[0]:
                best = ((s[0], s[1]), f, s)
        return best[2]


def census(cfg):
    X, p, n, m = cfg.X, cfg.p, cfg.n, cfg.m
    X2 = [x * x % p for x in X]
    fib = Counter()
    for Ms in itertools.combinations(range(n), m):
        fib[(sum(X[i] for i in Ms) % p, sum(X2[i] for i in Ms) % p)] += 1
    zmax, Xmax = max(fib.items(), key=lambda kv: kv[1])
    print(f"  census: X_(0,0)={fib[(0,0)]}, max={Xmax} at z={zmax}, "
          f"A={fib.total()/p**2 if hasattr(fib,'total') else 0:.2f}")
    # quarter-pair decomposition of the argmax fiber
    q = n // 4
    members = [Ms for Ms in itertools.combinations(range(n), m)
               if (sum(X[i] for i in Ms) % p,
                   sum(X2[i] for i in Ms) % p) == zmax]
    def is_quarter_union(Ms):
        s_ = set(Ms)
        used = set()
        for i in Ms:
            if i in used:
                continue
            j = (i + q) % n
            jj = (i - q) % n
            if j in s_ and j not in used:
                used |= {i, j}
            elif jj in s_ and jj not in used:
                used |= {i, jj}
            else:
                return False
        return True
    nq = sum(1 for Ms in members if is_quarter_union(Ms))
    print(f"  argmax fiber: {nq}/{Xmax} are quarter-pair unions "
          f"({{a, zeta^{q} a}}, kills p_2 pairwise)")
    return fib, zmax, Xmax


def run(p, n, m, budget):
    print(f"\n=== RS[F_{p}, mu_{n}, k={m-2}], t={m}, "
          f"s/sqrt(p)={n/np.sqrt(p):.2f}, pencil floor={(n-5)//3} ===")
    cfg = Cfg(p, n, m)
    fib, zmax, Xmax = census(cfg)

    f0 = cfg.fiber_word()
    even = all((f0[j] - f0[j + n // 2]) % p == 0 for j in range(n // 2))
    L, dm, dv, dmin = cfg.stats(f0)
    print(f"  fiber word z=(0,0):  L={L} (X_0={fib[(0,0)]})  D_fold={dm:.3f} "
          f"var={dv:.4f} min={dmin:.3f} even={even}")
    fq = None
    if zmax != (0, 0):
        fq = cfg.fiber_word(*zmax)
        e1 = zmax[0] % p
        e2 = (zmax[0] ** 2 - zmax[1]) * cfg.INV2 % p
        gstar = e2 * pow(e1, -1, p) % p if e1 else None
        L, dm, dv, dmin = cfg.stats(fq)
        _, _, _, ex = cfg.fold_stats(fq, extra_gammas=(gstar,) if gstar else ())
        print(f"  fiber word z={zmax}: L={L} (X_z={Xmax})  D_fold={dm:.3f} "
              f"var={dv:.4f} min={dmin:.3f}"
              + (f"  dist@gamma*={ex[gstar]:.3f}" if gstar else ""))

    for name, gen, cnt in [("random", cfg.rand_word, 60),
                           ("pencil", cfg.pencil_word, 60)]:
        rows = [cfg.stats(gen()) for _ in range(cnt)]
        print(f"  {name:7s} L: max={max(r[0] for r in rows)} "
              f"mean={np.mean([r[0] for r in rows]):.2f} | "
              f"D_fold={np.mean([r[1] for r in rows]):.3f} "
              f"var={np.mean([r[2] for r in rows]):.4f} "
              f"min={np.mean([r[3] for r in rows]):.3f}")

    base = fq if fq is not None else f0
    print("  contamination of top fiber word:")
    for c in (1, 2, 3):
        rows = [cfg.stats(cfg.contaminate(base, c)) for _ in range(60)]
        print(f"    c={c}: L mean={np.mean([r[0] for r in rows]):.2f} "
              f"max={max(r[0] for r in rows)} D_fold="
              f"{np.mean([r[1] for r in rows]):.3f} "
              f"var={np.mean([r[2] for r in rows]):.4f}")

    seeds = ([cfg.pencil_word() for _ in range(20)] +
             [cfg.rand_word() for _ in range(10)] +
             [cfg.contaminate(base, c) for c in (1, 2) for _ in range(10)])
    s = cfg.climb(seeds, budget)
    print(f"  climb max-(L,D_fold): L={s[0]} D_fold={s[1]:.3f} "
          f"var={s[2]:.4f} min={s[3]:.3f}")


if __name__ == "__main__":
    run(257, 16, 8, budget=2000)
    run(577, 24, 8, budget=600)
