"""Duursma zeta polynomial of the extended code C' = RS[F_p, mu_N, N - D] + <u, v> for a line (u, v).

A word c + alpha u + beta v of weight w <= D corresponds to a projective challenge lam and a support E of size w with
s(lam) in Pi_E and all coefficients nonzero (unique representation, |E| <= D).  So A_w(C') = (p - 1) * #exact incidences.
Duursma: W_{C'} = sum_i p_i M_{n, d'+i}, P(T) = sum p_i T^i, P(1) = 1, deg P = n - d' - d'perp + 2.  With the generic dual
distance d'perp = k + 3, deg P = D - d' - 1.  Solve the triangular system from A_{d'}, ..., A_{d'+r-1} and P(1) = 1; validate at
weight D - 1; report the zeros of P in units of p^{-1/2} (Duursma's Riemann hypothesis: all on the unit circle).
usage: python3 duursma.py N D a p lines seed kinds          (kinds: random, forced, law; law uses M = 2, a = 3 only)
"""
import sys, itertools, random
from fractions import Fraction
from math import comb
import numpy as np

N, D, A_EX, p, LINES, SEED = map(int, sys.argv[1:7]); KINDS = sys.argv[7].split(',')
rng = random.Random(SEED)
n = N; k = N - D
g0 = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g0, (p - 1) // N, p); dom = [pow(w, i, p) for i in range(N)]


def locator(S):
    c = [1]
    for i in S:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p; nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    return c


LOC = {}
for wt in range(1, D + 1):
    subs = list(itertools.combinations(range(N), wt))
    LOC[wt] = (subs, np.array([locator(S) for S in subs], dtype=np.int64)) if wt < D else (subs, None)


def solve_rep(E, s):
    """coefficients c on E with sum_x c_x m(x) = s (m(x)_j = x^j, j = 1..D), or None if s not in Pi_E (exact mod p)."""
    wdt = len(E)
    rows = [[pow(dom[x], j, p) for x in E] + [s[j - 1] % p] for j in range(1, D + 1)]
    M_ = [r[:] for r in rows]; rk = 0; piv = []
    for c in range(wdt):
        s_ = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if s_ is None:
            return None
        M_[rk], M_[s_] = M_[s_], M_[rk]; iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        piv.append(c); rk += 1
    if any(M_[i][wdt] % p for i in range(rk, len(M_))):
        return None
    return [M_[i][wdt] for i in range(wdt)]


def incidences(su, sv):
    """exact counts by weight w <= D (number of (projective lam, E) with the unique rep of s(lam) on E all nonzero),
    and flags: smallest size of a support whose plane contains the whole line."""
    single = {}; full = {}; minfull = None
    for wt in range(1, D + 1):
        subs, L = LOC[wt]; aw = D - wt
        if wt < D:
            A = np.zeros((len(subs), aw), dtype=np.int64); B = np.zeros_like(A)
            for r in range(aw):
                accA = np.zeros(len(subs), dtype=np.int64); accB = np.zeros(len(subs), dtype=np.int64)
                for i in range(wt + 1):
                    accA = (accA + L[:, i] * int(su[r + i])) % p; accB = (accB + L[:, i] * int(sv[r + i])) % p
                A[:, r] = accA; B[:, r] = accB
            fullmask = np.all(A == 0, axis=1) & np.all(B == 0, axis=1)
            ok = np.ones(len(subs), dtype=bool)
            for r1 in range(aw):
                for r2 in range(r1 + 1, aw):
                    ok &= (A[:, r1] * B[:, r2] - A[:, r2] * B[:, r1]) % p == 0
            for idx in np.nonzero(ok & ~fullmask)[0]:
                rr = next((r for r in range(aw) if B[idx, r]), None)
                lam = 'inf' if rr is None else int((-A[idx, rr] * pow(int(B[idx, rr]), p - 2, p)) % p)
                single.setdefault(wt, set()).add((lam, subs[idx]))
            fulls = [subs[i] for i in np.nonzero(fullmask)[0]]
        else:
            fulls = subs
        for E in fulls:
            cu, cv = solve_rep(E, su), solve_rep(E, sv)
            if any(a == 0 and b == 0 for a, b in zip(cu, cv)):
                continue                                      # line inside a smaller plane: never exact on E
            zeros = set()
            for a_, b_ in zip(cu, cv):                        # coefficient a_ + lam b_ vanishes at one lam
                zeros.add('inf' if b_ == 0 else (-a_) * pow(b_, p - 2, p) % p) if (a_ or b_) else None
            full.setdefault(wt, 0); full[wt] += (p + 1) - len(zeros)
            if wt < D and (minfull is None or wt < minfull):
                minfull = wt
    exact = {}
    for wt in range(1, D + 1):
        S = single.get(wt, set()); lower = single.get(wt - 1, set())
        exact[wt] = sum(1 for lam, E in S if not any((lam, tuple(x for x in E if x != y)) in lower for y in E)) + full.get(wt, 0)
    has_low = any(single.get(wt) for wt in range(1, D - 1))
    return exact, minfull, has_low


def mds_A(nn, d, wt):
    if wt < d:
        return 0
    return comb(nn, wt) * sum((-1) ** j * comb(wt, j) * (p ** (wt - d + 1 - j) - 1) for j in range(wt - d + 1))


def zeta(exact, minfull, has_low):
    A = {wt: (p - 1) * c for wt, c in exact.items() if c}
    dp = min(A)
    if minfull is not None and minfull <= D - 1:
        dperp = k + 1 + (D - 1 - minfull)          # line inside Pi_E, |E| = D - 1  ->  k + 1
        dperp = k + 1 if minfull == D - 1 else k + 1
    elif has_low:
        dperp = k + 2
    else:
        dperp = k + 3
    r = n - dp - dperp + 2
    if r <= 0:
        return (dp, 0, [1.0]), [], 0.0, dperp
    P = []
    for i in range(r):
        wt = dp + i
        rhs = Fraction(A.get(wt, 0)) - sum(P[j] * mds_A(n, dp + j, wt) for j in range(i))
        P.append(rhs / mds_A(n, dp + i, wt))
    P.append(1 - sum(P))
    vw = dp + r
    pred = sum(P[j] * mds_A(n, dp + j, vw) for j in range(r + 1)) if vw <= D else None
    rel = float(abs(pred - A.get(vw, 0)) / max(1, A.get(vw, 0))) if pred is not None else float('nan')
    coeffs = [float(c) for c in P]
    sq = p ** 0.5
    roots = np.roots([coeffs[i] / sq ** i for i in reversed(range(r + 1))])   # zeros of P(t / sqrt p)
    return (dp, r, coeffs), sorted(abs(x) for x in roots), rel, dperp


def law_line():
    # M = 2, j0 = 1, residual of size rho = e mod 2
    e = D - A_EX; rho = e % 2; R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % 2 == 1 else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def forced_line():
    e = D - A_EX; Kf = (2 * D - 1) // A_EX
    rows = []
    for _ in range(Kf):
        S = tuple(sorted(rng.sample(range(N), e))); c = locator(S); lam = rng.randrange(1, p)
        for r in range(A_EX):
            row = [0] * (2 * D)
            for i in range(e + 1):
                row[r + i] = c[i]; row[D + r + i] = c[i] * lam % p
            rows.append(row)
    # nullspace
    M_ = [r[:] for r in rows]; piv = []; rk = 0
    for c in range(2 * D):
        s_ = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if s_ is None:
            continue
        M_[rk], M_[s_] = M_[s_], M_[rk]; iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(2 * D) if c not in piv]
    v = [0] * (2 * D)
    for fc in free:
        t = rng.randrange(1, p); v[fc] = (v[fc] + t) % p
        for i, pc in enumerate(piv):
            v[pc] = (v[pc] - M_[i][fc] * t) % p
    return v[:D], v[D:]


print(f"N={N} D={D} k={k} a={A_EX} e={D - A_EX} p={p}; sqrt(p) = 2^{np.log2(p) / 2:.2f}", flush=True)
for kind in KINDS:
    for t in range(LINES):
        su, sv = (law_line() if kind == 'law' else forced_line() if kind == 'forced'
                  else ([rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]))
        ex, minfull, has_low = incidences(su, sv)
        low = {wt: c for wt, c in sorted(ex.items()) if c and wt <= D - 2}
        z, mods, rel, dperp = zeta(ex, minfull, has_low)
        dp, r, coeffs = z
        print(f"  {kind:6s} {t}: exact low-weight incidences {low}; smallest plane containing the line: {minfull}; "
              f"d' = {dp}, d'perp = {dperp}, deg P = {r}; P coeffs {[f'{c:.3e}' for c in coeffs]}; "
              f"|zeros| of P(t/sqrt p): {[f'{m:.3g}' for m in mods]}; validation at weight d'+r: rel. error {rel:.1e}", flush=True)
