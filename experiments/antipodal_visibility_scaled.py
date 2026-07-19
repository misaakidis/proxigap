#!/usr/bin/env python3
"""M3 visibility probe, iteration 2: n = 32/64, structured seeds, pencil floor.

Follow-up to antipodal_visibility.py (n=16: beyond-floor regime unpopulated).
Two changes: (1) scale to mu_32/F_97 (t=7) and mu_64/F_193 (t=11), both above
Johnson (sqrt(nk) = 8, 11.3); (2) populate the beyond-partition regime with the
GENERIC-INCIDENCE construction the first iteration missed: a PENCIL of L lines
through one domain point (x0, f(x0)), each spending t-1 further agreements on
disjoint positions — L_pencil = floor((n-1)/(t-1)) > floor(n/t). Pencils are
structure-free (any field, any domain), so the visibility bar must sit ABOVE
L_pencil; the arithmetic question is whether mu_n enables lists beyond generic
incidence, and whether THOSE are fold-persistent.

Statistics per word: L_t (exact, pair interpolation); D_fold = mean_gamma
relative distance of the folded word to the folded code (constants), fold
mu_n -> mu_{n/2}; max antipodal-paired / subgroup fraction of the error vs
listed codewords.

PREDICTIONS (registered before first run):
  W1: pencils realize L_t = L_pencil (5 at n=32, 6 at n=64) with generic
      geometry and D_fold >= 0.7 — the trivial floor is L_pencil, not n/t.
  W2: coset-aligned splits (f = line_r on each mu_{n/4}-coset) achieve
      partition-floor L with markedly lower D_fold (<= 0.6) than generic
      splits — the condensate first appears as PERSISTENT realizations of
      trivial counts, not larger ones.
  W3 (M3 core at scale): hill-climbs (seeded with pencils + subgroup words,
      ~12k evals per n) find NO word with L_t > L_pencil and D_fold >= 0.7;
      anything beyond L_pencil (if found) is fold-persistent (D_fold <= 0.6)
      or subgroup-aligned.
  W4: boundary-weight subgroup errors sit at the s/m fold fixed point
      (D_fold ~ 0.5) at both n.
"""

import itertools
import random

import numpy as np

rng = random.Random(29)


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


class Probe:
    def __init__(self, p, n, t):
        self.p, self.n, self.t = p, n, t
        g = primitive_root(p)
        z = pow(g, (p - 1) // n, p)
        assert pow(z, n // 2, p) == p - 1
        self.X = [pow(z, i, p) for i in range(n)]
        self.MU2 = {i for i in range(n) if i % 2 == 0}      # squares = mu_{n/2}
        self.INV2 = pow(2, -1, p)
        self.INVX = [pow(x, -1, p) for x in self.X]
        prs = list(itertools.combinations(range(n), 2))
        self.IDX = np.array(prs)
        E = np.zeros((len(prs), n, 2), dtype=np.int64)
        for s, (i, j) in enumerate(prs):
            inv = pow((self.X[i] - self.X[j]) % p, -1, p)
            for m in range(n):
                E[s, m, 0] = (self.X[m] - self.X[j]) * inv % p
                E[s, m, 1] = -(self.X[m] - self.X[i]) * inv % p
        self.E = E
        self.GAMMAS = [rng.randrange(p) for _ in range(12)]

    def list_words(self, f):
        fv = np.asarray(f, dtype=np.int64)
        evals = np.einsum("smk,sk->sm", self.E, fv[self.IDX]) % self.p
        agr = (evals == fv).sum(axis=1)
        out = {}
        for s in np.nonzero(agr >= self.t)[0]:
            out[(evals[s, 0], evals[s, 1])] = evals[s]
        return list(out.values())

    def d_fold(self, f):
        p, h = self.p, self.n // 2
        fe = [(f[j] + f[j + h]) * self.INV2 % p for j in range(h)]
        fo = [(f[j] - f[j + h]) * self.INV2 * self.INVX[j] % p for j in range(h)]
        tot = 0
        for g in self.GAMMAS:
            vals = [(fe[j] + g * fo[j]) % p for j in range(h)]
            tot += h - max(vals.count(v) for v in set(vals))
        return tot / (len(self.GAMMAS) * h)

    def stats(self, f):
        lst = self.list_words(f)
        L, n = len(lst), self.n
        pf = sf = float("nan")
        if lst:
            pfs, sfs = [], []
            for c in lst:
                Epos = [i for i in range(n) if f[i] != c[i]]
                if not Epos:
                    pfs.append(1.0), sfs.append(1.0)
                    continue
                es = set(Epos)
                pfs.append(sum(1 for i in Epos if (i + n // 2) % n in es) / len(Epos))
                sfs.append(sum(1 for i in Epos if i in self.MU2) / len(Epos))
            pf, sf = max(pfs), max(sfs)
        return L, self.d_fold(f), pf, sf

    # ---- constructions ----
    def rand_line(self):
        a, b = rng.randrange(self.p), rng.randrange(self.p)
        return [(a + b * x) % self.p for x in self.X]

    def with_error(self, c, support):
        f = list(c)
        for i in support:
            f[i] = (f[i] + rng.randrange(1, self.p)) % self.p
        return f

    def gen_gas(self, w):
        return self.with_error(self.rand_line(), rng.sample(range(self.n), w))

    def gen_sub(self):
        return self.with_error(self.rand_line(), sorted(self.MU2))

    def gen_split(self, coset):
        n, t = self.n, self.t
        cs = [self.rand_line() for _ in range(4 if coset else n // t)]
        f = [0] * n
        if coset:                      # mu_{n/4}-cosets: residue classes mod 4
            for i in range(n):
                f[i] = cs[i % 4][i]
        else:
            perm = rng.sample(range(n), n)
            L = n // t
            for r, i in enumerate(perm):
                f[i] = cs[min(r // t, L - 1)][i]
        return f

    def gen_pencil(self):
        n, t, p = self.n, self.t, self.p
        L = (n - 1) // (t - 1)
        x0 = rng.randrange(n)
        y0 = rng.randrange(p)
        slopes = rng.sample(range(1, p), L)
        lines = []
        for b in slopes:
            a = (y0 - b * self.X[x0]) % p
            lines.append([(a + b * x) % p for x in self.X])
        rest = [i for i in range(n) if i != x0]
        rng.shuffle(rest)
        f = [rng.randrange(p) for _ in range(n)]
        f[x0] = y0
        for li, ln in enumerate(lines):
            for i in rest[li * (t - 1):(li + 1) * (t - 1)]:
                f[i] = ln[i]
        return f

    def climb(self, seeds, steps, joint):
        best = None
        for f in seeds:
            s = self.stats(f)
            key = (s[0], s[1]) if joint else (s[0],)
            if best is None or key > best[0]:
                best = (key, list(f), s)
        for _ in range(steps):
            f = list(best[1])
            for _ in range(rng.choice([1, 1, 2])):
                f[rng.randrange(self.n)] = rng.randrange(self.p)
            s = self.stats(f)
            key = (s[0], s[1]) if joint else (s[0],)
            if key >= best[0]:
                best = (key, f, s)
        return best


def family(pr, name, gen, n):
    rows = [pr.stats(gen()) for _ in range(n)]
    Ls = [r[0] for r in rows]
    hi = [r for r in rows if r[0] >= 3]
    msg = (f"{name:22s} n={n:4d}  L: max={max(Ls)} mean={np.mean(Ls):.2f} | "
           f"D_fold mean={np.mean([r[1] for r in rows]):.3f}")
    if hi:
        msg += (f" | L>=3: D_fold={np.mean([r[1] for r in hi]):.3f} "
                f"paired={np.nanmean([r[2] for r in hi]):.2f} "
                f"sub={np.nanmean([r[3] for r in hi]):.2f}")
    print(msg)
    return rows


def run(p, n, t, budget):
    pr = Probe(p, n, t)
    L_part, L_pen = n // t, (n - 1) // (t - 1)
    print(f"\n=== RS[F_{p}, mu_{n}, k=2], t={t} (Johnson agr={np.sqrt(2*n):.1f}; "
          f"partition floor={L_part}, pencil floor={L_pen}) ===")
    allrows = []
    allrows += family(pr, "random", lambda: [rng.randrange(p) for _ in range(n)], 400)
    allrows += family(pr, f"gas wt {2*n//3}", lambda: pr.gen_gas(2 * n // 3), 400)
    allrows += family(pr, f"subgroup mu{n//2}", pr.gen_sub, 400)
    allrows += family(pr, "split generic", lambda: pr.gen_split(False), 400)
    allrows += family(pr, "split coset-aligned", lambda: pr.gen_split(True), 400)
    allrows += family(pr, "pencil", pr.gen_pencil, 400)

    seeds = [pr.gen_pencil() for _ in range(40)] + \
            [pr.gen_sub() for _ in range(20)] + \
            [pr.gen_split(True) for _ in range(20)]
    bl = pr.climb(seeds, budget, joint=False)
    print(f"climb max-L:         L={bl[2][0]} D_fold={bl[2][1]:.3f} "
          f"paired={bl[2][2]:.2f} sub={bl[2][3]:.2f}")
    bj = pr.climb(seeds, budget, joint=True)
    print(f"climb max-(L,Dfold): L={bj[2][0]} D_fold={bj[2][1]:.3f} "
          f"paired={bj[2][2]:.2f} sub={bj[2][3]:.2f}")
    allrows += [bl[2], bj[2]]

    print(f"Pareto (max D_fold per L >= {L_part}):")
    for Lv in sorted({r[0] for r in allrows if r[0] >= L_part}):
        sel = [r for r in allrows if r[0] == Lv]
        top = max(sel, key=lambda r: r[1])
        mark = "  <-- BEYOND pencil floor" if Lv > L_pen else ""
        print(f"  L={Lv}: n={len(sel):4d}  max D_fold={top[1]:.3f} "
              f"(paired={top[2]:.2f}, sub={top[3]:.2f}){mark}")


if __name__ == "__main__":
    run(97, 32, 7, budget=12000)
    run(193, 64, 11, budget=6000)
