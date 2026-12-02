"""Positivity bounds the doubles, the fold conserves the challenge, and births are forced.

(A) Doubles are near-CA sets, and positivity bounds them.
[P] Setting of framework section 398: functionals on F[Y]_{<=m+1}, pair parts of size m, bases of size m - 1. If the
    pencil meets span{ev_P} trivially and a base P has two completions x, x', then the pencil lies in span{ev_U},
    U = P + {x, x'}. Every (m-1)-subset of U is then a double base, and each double base lies in exactly one such U.
[P] If no functional of the pencil has support <= m - 1, two such U share at most m - 2 points: they form a code in
    the Johnson scheme J(n', m+1) with Johnson distance >= 3.
[P] Delsarte's linear-programming bound for that code, solved exactly in rationals, is C(n', m-1)/28.0,
    /167.6, /844.6, /3188.8 at J(16,7), J(32,15), J(64,31), J(128,61). At the prize (n' = 128, m = 60) a double base
    belongs to a set of C(61,2) = 1830 bases, so the double share is at most 1830/3188.8 = 0.574, and the mean number of
    completions per base is at most 1.574 against the required 11.2/7.18 = 1.560.
[T] On mu_16 with m = 2, every pencil of cubics through two disjoint split cubics was checked: 64 families carry a
    third split member, and every one is fixed by an affine map x -> u x + c of exponents with u in {3, 7}.

(B) The fold conserves the challenge.
[P] By section 215(a) a bad set descends with the same challenge, so the challenges of a line at level N are the
    union over defects of the challenges of the twisted pencils one level down.
[T] On the pinhole law lines of PINHOLE_DIRECTION section 2a (N = 16, 32; M = 2; a = 3) every bad challenge is a law
    challenge, every one is realised by a support containing a full mu_M-coset, and none is born in the pair-free layer.

(C) Births are forced.
[T] Inside the law subspace of (N, M, a, q, rho) = (16, 2, 3, 2, 1), forcing pair-free incidences adds exactly the
    forced challenges while the family survives, or collapses the family. On eight attacked lines at p = 998244353:
    seven keep the 21 law challenges (five gain 1 forced, two gain 0), one collapses to a single challenge, and no other
    challenge appears. In scratch runs at p = 97 one or two accidental births appear; at p = 193 and 449 none.

Runtime about a minute.
The prize is not proved.
"""

import itertools
import math
import random
from fractions import Fraction

import numpy as np

C = math.comb


# ---------------------------------------------------------------- (A) exact Delsarte bound
def delsarte_exact(v, k, d):
    def eber(j, t):
        return sum((-1) ** s * C(t, s) * C(k - t, j - s) * C(v - k - t, j - s) for s in range(j + 1))

    val = [C(k, j) * C(v - k, j) for j in range(k + 1)]
    js = list(range(d, k + 1))
    nv, nc = len(js), k
    tab = []
    for b, t in enumerate(range(1, k + 1)):
        row = [-Fraction(eber(j, t), val[j]) for j in js]
        row += [Fraction(int(i == b)) for i in range(nc)] + [Fraction(1)]
        tab.append(row)
    obj = [Fraction(-1)] * nv + [Fraction(0)] * (nc + 1)
    basis = [nv + i for i in range(nc)]
    while True:
        enter = next((c for c in range(nv + nc) if obj[c] < 0), None)
        if enter is None:
            break
        cand = [(tab[r][-1] / tab[r][enter], basis[r], r) for r in range(nc) if tab[r][enter] > 0]
        if not cand:
            raise AssertionError("unbounded")
        _, _, lr = min(cand)
        pv = tab[lr][enter]
        tab[lr] = [x / pv for x in tab[lr]]
        for r in range(nc):
            if r != lr and tab[r][enter] != 0:
                f = tab[r][enter]
                tab[r] = [x - f * y for x, y in zip(tab[r], tab[lr])]
        f = obj[enter]
        obj = [x - f * y for x, y in zip(obj, tab[lr])]
        basis[lr] = enter
    return 1 + obj[-1]


def part_a():
    ratios = {}
    for v, k in ((16, 7), (32, 15), (64, 31), (128, 61)):
        bound = delsarte_exact(v, k, 3)
        ratios[(v, k)] = round(float(Fraction(C(v, k - 2)) / bound), 1)
    if ratios != {(16, 7): 28.0, (32, 15): 167.6, (64, 31): 844.6, (128, 61): 3188.8}:
        raise AssertionError(ratios)
    if delsarte_exact(16, 7, 3) != 156:
        raise AssertionError("J(16,7)")
    mean_bound = 1 + Fraction(C(61, 2)) / (Fraction(C(128, 59)) / delsarte_exact(128, 61, 3))
    if not (Fraction(1573, 1000) < mean_bound < Fraction(1574, 1000)):
        raise AssertionError(float(mean_bound))
    return ratios, float(mean_bound)


P = 33554273  # prime, 2^5 divides P - 1


def roots(n, p):
    g = next(pow(a, (p - 1) // n, p) for a in range(2, p) if pow(pow(a, (p - 1) // n, p), n // 2, p) == p - 1)
    return [pow(g, i, p) for i in range(n)]


def locator(points, p):
    f = [1]
    for r in points:
        f = [0] + f
        for i in range(len(f) - 1):
            f[i] = (f[i] - r * f[i + 1]) % p
    return f


def mulmod(A, vec, p):
    lo = vec & 0x1FFF
    hi = vec >> 13
    return ((A @ lo) % p + ((A @ hi) % p) * 8192) % p


def part_a_census():
    n, p = 16, P
    mu = roots(n, p)
    sets = list(itertools.combinations(range(n), 3))
    L = np.array([locator([mu[i] for i in U], p) for U in sets], dtype=np.int64)
    S = [set(U) for U in sets]
    families = set()
    for i in range(len(sets)):
        a = [int(x) for x in L[i]]
        for j in range(i + 1, len(sets)):
            if S[i] & S[j]:
                continue
            b = [int(x) for x in L[j]]

            def ann(q, r, s):
                f = [0, 0, 0, 0]
                f[q] = (a[r] * b[s] - a[s] * b[r]) % p
                f[r] = (a[s] * b[q] - a[q] * b[s]) % p
                f[s] = (a[q] * b[r] - a[r] * b[q]) % p
                return np.array(f, dtype=np.int64)

            z = (mulmod(L, ann(0, 1, 2), p) == 0) & (mulmod(L, ann(1, 2, 3), p) == 0) & (mulmod(L, ann(0, 1, 3), p) == 0)
            members = np.nonzero(z)[0]
            if len(members) > 2:
                families.add(frozenset(int(t) for t in members))
    stab = {}
    for fam in families:
        sets_f = [frozenset(sets[t]) for t in fam]
        found = None
        for u in range(1, n, 2):
            for c in range(n):
                if u == 1 and c == 0:
                    continue
                if {frozenset((u * x + c) % n for x in A) for A in sets_f} == set(sets_f):
                    found = u
                    break
            if found:
                break
        if found is None:
            raise AssertionError(sorted(sorted(A) for A in sets_f))
        stab[found] = stab.get(found, 0) + 1
    if len(families) != 64 or stab != {3: 32, 7: 32}:
        raise AssertionError((len(families), stab))
    return len(families), stab


# ---------------------------------------------------------------- (B), (C) law lines
class Line:
    def __init__(self, n, D, a, p):
        self.n, self.D, self.a, self.p = n, D, a, p
        self.e = D - a
        self.mu = roots(n, p)
        self.subs = list(itertools.combinations(range(n), self.e))
        self.L = np.array([locator([self.mu[i] for i in S], p) for S in self.subs], dtype=np.int64)

    def moments(self, s):
        out = np.zeros((len(self.subs), self.a), dtype=np.int64)
        for r in range(self.a):
            acc = np.zeros(len(self.subs), dtype=np.int64)
            for i in range(self.e + 1):
                acc = (acc + mulmod(self.L[:, i:i + 1], np.array([int(s[r + i])], dtype=np.int64), self.p)) % self.p
            out[:, r] = acc
        return out

    def bad(self, su, sv):
        A, B = self.moments(su), self.moments(sv)
        if (np.all(A == 0, axis=1) & np.all(B == 0, axis=1)).any():
            return None
        ok = np.ones(len(self.subs), dtype=bool)
        p = self.p
        for r1 in range(self.a):
            for r2 in range(r1 + 1, self.a):
                lhs = (A[:, r1] % p).astype(object) * (B[:, r2] % p).astype(object) - (A[:, r2] % p).astype(object) * (B[:, r1] % p).astype(object)
                ok &= np.array([int(t) % p == 0 for t in lhs])
        out = {}
        for k in np.nonzero(ok)[0]:
            rr = next((r for r in range(self.a) if B[k, r]), None)
            lam = "inf" if rr is None else (-int(A[k, rr]) * pow(int(B[k, rr]), p - 2, p)) % p
            out.setdefault(lam, []).append(int(k))
        return out


def depth(S, n):
    S = set(S)
    best, M = 1, 2
    while M <= n:
        step = n // M
        if any(all(((x + step * u) % n) in S for u in range(M)) for x in S):
            best = M
            M *= 2
        else:
            break
    return best


def law_basis(line, R, M, j0, rho):
    p, D = line.p, line.D
    Rc = locator([line.mu[i] for i in R], p)
    Lm = D - rho
    params = [("s", i) for i in range(rho)] + [("t", m) for m in range(Lm) if m % M == j0 % M]
    cols = []
    for kind, idx in params:
        t = [0] * Lm
        s = [0] * D
        if kind == "s":
            s[idx] = 1
        else:
            t[idx] = 1
        for m in range(Lm):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        cols.append(s)
    return [list(c) for c in zip(*cols)]


def nullspace(rows, nc, p):
    Mx = [list(map(int, r)) for r in rows]
    rk, piv = 0, []
    for c in range(nc):
        q = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
        if q is None:
            continue
        Mx[rk], Mx[q] = Mx[q], Mx[rk]
        inv = pow(Mx[rk][c], -1, p)
        Mx[rk] = [x * inv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][c] % p:
                f = Mx[i][c]
                Mx[i] = [(Mx[i][j] - f * Mx[rk][j]) % p for j in range(nc)]
        piv.append(c)
        rk += 1
    out = []
    for fc in [c for c in range(nc) if c not in piv]:
        vec = [0] * nc
        vec[fc] = 1
        for r, pc in zip(Mx[:rk], piv):
            vec[pc] = (-r[fc]) % p
        out.append(vec)
    return out


def is_pin(S, R, n, M):
    step = n // M
    rest = set(S) - set(R)
    return set(R) <= set(S) and all(all(((x + step * u) % n) in rest for u in range(M)) for x in rest)


def law_line_census(n, seed, forced):
    p, M, a, q, rho = 998244353, 2, 3, 2, 1
    e = M * q + rho
    D = e + a
    line = Line(n, D, a, p)
    rng = random.Random(seed)
    j0 = 1
    R = tuple(sorted(rng.sample(range(n), rho)))
    A = law_basis(line, R, M, j0, rho)
    dl = len(A[0])
    pairfree = [k for k, S in enumerate(line.subs) if not any(((x + n // 2) % n) in S for x in S)]
    targets = [(rng.choice(pairfree), rng.randrange(1, p)) for _ in range(forced)]
    rows = []
    for E, lam in targets:
        lc = locator([line.mu[i] for i in line.subs[E]], p)
        K = [[0] * D for _ in range(a)]
        for r in range(a):
            for i in range(e + 1):
                K[r][r + i] = lc[i]
        KA = [[sum(K[r][d] * A[d][j] for d in range(D)) % p for j in range(dl)] for r in range(a)]
        for r in range(a):
            rows.append(KA[r] + [(lam * x) % p for x in KA[r]])
    ns = nullspace(rows, 2 * dl, p) if rows else [[int(i == j) for j in range(2 * dl)] for i in range(2 * dl)]
    cf = [rng.randrange(p) for _ in ns]
    theta = [sum(c * vec[i] for c, vec in zip(cf, ns)) % p for i in range(2 * dl)]
    su = [sum(A[d][j] * theta[j] for j in range(dl)) % p for d in range(D)]
    sv = [sum(A[d][j] * theta[dl + j] for j in range(dl)) % p for d in range(D)]
    b = line.bad(su, sv)
    if b is None:
        return "CA"
    forced_lams = {lam for _, lam in targets}
    law = born_forced = other = 0
    min_law_depth = n
    for lam, ks in b.items():
        if any(is_pin(line.subs[k], R, n, M) for k in ks):
            law += 1
            min_law_depth = min(min_law_depth, max(depth(line.subs[k], n) for k in ks))
        elif lam in forced_lams:
            born_forced += 1
        else:
            other += 1
    return (len(b), law, born_forced, other, min_law_depth)


ATTACKED = [(22, 21, 1, 0, 2), (22, 21, 1, 0, 2), (22, 21, 1, 0, 2), (21, 21, 0, 0, 2), (1, 1, 0, 0, 4),
            (22, 21, 1, 0, 2), (22, 21, 1, 0, 2), (21, 21, 0, 0, 2)]


def parts_bc():
    pure16 = law_line_census(16, 1, 0)
    pure32 = law_line_census(32, 1, 0)
    if pure16 != (21, 21, 0, 0, 2) or pure32 != (105, 105, 0, 0, 2):
        raise AssertionError((pure16, pure32))
    attacked = [law_line_census(16, seed, 1) for seed in range(2, 10)]
    if attacked != ATTACKED:
        raise AssertionError(attacked)
    for res in attacked:
        if res == "CA":
            continue
        total, law, born, other, _ = res
        if law == 21 and other != 0:
            raise AssertionError(res)
        if total != law + born + other:
            raise AssertionError(res)
    return pure16, pure32, attacked


def main():
    ratios, mean_bound = part_a()
    fam, stab = part_a_census()
    pure16, pure32, attacked = parts_bc()
    print("delsarte", ratios, round(mean_bound, 4))
    print("m=2 census", fam, stab)
    print("law lines", pure16, pure32)
    print("attacked", attacked)


if __name__ == "__main__":
    main()
