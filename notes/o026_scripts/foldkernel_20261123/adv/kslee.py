"""Kurasov-Sarnak / Lee-Yang stability test for the incidence polynomial of a line (torus model, over C).

RS on mu_N, syndromes s_1..s_D, excess a = 2, e = D - 2.  For a line (s_u, s_v) and a support z = (z_1..z_e):
  c(z) = coefficients of prod (X - z_j);  A_r = sum_i c_i s_u[r+i],  B_r = sum_i c_i s_v[r+i]  (r = 0, 1)
  F(z) = A_0 B_1 - A_1 B_0       (support z is bad for the line iff F(z) = 0, away from CA)
F is symmetric of degree <= 2 in each z_j.  Lee-Yang (Kurasov-Sarnak) = no zeros in the open polydisc D^e and none
in the exterior (C minus closed disc)^e.  Test: sample z_2..z_e in D (resp. exterior), solve F = 0 for z_1 exactly
(quadratic), record whether a root lies in D (resp. exterior).  Also the fold substitution: supports of antipodal pairs
z = (w_1, -w_1, w_2, -w_2, ...), F as a polynomial in u_i = w_i^2.
Line classes: random complex; self-inversive ('real') lines fixed by s_j -> conj(s_{D+1-j}); forced lines through
fold-structured targets (unions of antipodal pairs) and through random targets (as in adv.py, over C).
usage: python3 kslee.py N D trials seed
"""
import sys, itertools
import numpy as np

N, D, TR, SEED = map(int, sys.argv[1:5])
a = 2; e = D - a
rng = np.random.default_rng(SEED)
dom = np.exp(2j * np.pi * np.arange(N) / N)


def coeffs(z):
    c = np.array([1.0 + 0j])
    for x in z:
        c = np.convolve(c, [-x, 1.0])
    return c                     # c[i] coefficient of X^i, length e+1


def F(su, sv, z):
    c = coeffs(z)
    A = [sum(c[i] * su[r + i] for i in range(e + 1)) for r in range(a)]
    B = [sum(c[i] * sv[r + i] for i in range(e + 1)) for r in range(a)]
    return A[0] * B[1] - A[1] * B[0]


def roots_z1(su, sv, rest):
    vals = [F(su, sv, [t] + list(rest)) for t in (0.0, 1.0, -1.0)]
    # quadratic q(t) = c0 + c1 t + c2 t^2 through the three values
    c0 = vals[0]; c2 = (vals[1] + vals[2]) / 2 - c0; c1 = (vals[1] - vals[2]) / 2
    if abs(c2) < 1e-12 * (abs(c0) + abs(c1) + 1):
        return [-c0 / c1] if abs(c1) > 1e-14 else []
    return list(np.roots([c2, c1, c0]))


def rand_disc(k, inside):
    r = np.sqrt(rng.random(k)) * 0.999 if inside else 1 / (np.sqrt(rng.random(k)) * 0.999 + 1e-3)
    return r * np.exp(2j * np.pi * rng.random(k))


def test(su, sv, fold=False, n=400):
    hits = {True: 0, False: 0}
    for inside in (True, False):
        for _ in range(n):
            if fold:
                w = rand_disc(e // 2, inside)
                # vary u_1 = w_1^2: F as polynomial in w_1 is even of degree <= 4 -> scan by roots in w_1
                def g(t):
                    z = [t, -t] + [x for ww in w[1:] for x in (ww, -ww)]
                    return F(su, sv, z)
                ts = np.array([0, 1, -1, 1j, -1j, 0.5, -0.5])
                V = np.array([g(t) for t in ts])
                M = np.vander(ts, 5, increasing=True)
                cf = np.linalg.lstsq(M, V, rcond=None)[0]
                scale = np.abs(su).sum() * np.abs(sv).sum()
                if np.abs(cf).max() < 1e-10 * scale:
                    hits['zero'] = hits.get('zero', 0) + 1; continue
                rts = np.roots(np.trim_zeros(cf[::-1], 'f'))
            else:
                rest = rand_disc(e - 1, inside)
                rts = roots_z1(su, sv, rest)
            if any((abs(t) < 1) == inside for t in rts):
                hits[inside] += 1
    z = hits.get('zero', 0)
    if z:
        return np.nan, np.nan, z / (2 * n)
    return hits[True] / n, hits[False] / n, 0.0


def selfinv(v):
    return (v + np.conj(v[::-1])) / 2


def force(targets, lams):
    rows = []
    for z, lam in zip(targets, lams):
        c = coeffs(z)
        for r in range(a):
            row = np.zeros(2 * D, dtype=complex)
            for i in range(e + 1):
                row[r + i] = c[i]; row[D + r + i] = c[i] * lam
            rows.append(row)
    M = np.array(rows)
    _, s, Vh = np.linalg.svd(M)
    v = Vh[-1].conj()
    return v[:D], v[D:]


def bad_supports(su, sv, tol=1e-9):
    cnt = 0
    for S in itertools.combinations(range(N), e):
        if abs(F(su, sv, dom[list(S)])) < tol * (np.abs(su).sum() * np.abs(sv).sum()):
            cnt += 1
    return cnt


K = (2 * D - 1) // a
pairs = [(i, i + N // 2) for i in range(N // 2)]
print(f"N={N} D={D} a=2 e={e}; forcible k={K}. Columns: P(root in D^e), P(root in exterior^e); Lee-Yang needs 0, 0",
      flush=True)
classes = {}
for t in range(TR):
    su = rng.normal(size=D) + 1j * rng.normal(size=D); sv = rng.normal(size=D) + 1j * rng.normal(size=D)
    classes.setdefault('random', []).append((su, sv))
    classes.setdefault('self-inversive', []).append((selfinv(su), selfinv(sv)))
    lams = list(rng.normal(size=K))
    tg = []
    while len(tg) < K:
        S = sorted(x for pq in rng.choice(len(pairs), e // 2, replace=False) for x in pairs[pq])
        if S not in tg:
            tg.append(S)
    classes.setdefault('forced-fold', []).append(force([dom[S] for S in tg], lams))
    tg = [sorted(rng.choice(N, e, replace=False)) for _ in range(K)]
    classes.setdefault('forced-random', []).append(force([dom[S] for S in tg], lams))
for name, lines in classes.items():
    res = np.array([test(su, sv) for su, sv in lines])
    resf = np.array([test(su, sv, fold=True, n=150) for su, sv in lines])
    nb = [bad_supports(su, sv) for su, sv in lines] if N <= 16 else []
    deg = resf[:, 2] > 0
    resf = resf[~deg] if (~deg).any() else np.full((1, 3), np.nan)
    print(f"  {name:15s} general: in={res[:,0].mean():.3f} ext={res[:,1].mean():.3f} (min {res[:,:2].min(0)}) | "
          f"fold-substituted (F not identically 0 there; {int(deg.sum())} lines with F=0 on all pair supports excluded): in={np.nanmean(resf[:,0]):.3f} ext={np.nanmean(resf[:,1]):.3f} min={np.nanmin(resf[:,:2],0) if not np.isnan(resf).all() else None} | bad supports {nb}",
          flush=True)
