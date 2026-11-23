"""Symbolic powers of the secant-line arrangement on the smooth domain mu_8 drop below 7m at m = 7.

RS[F_p, mu_8, 4], D = 4, e = 2: U = union of the 28 secant lines of h_x = (x, x^2, x^3, x^4), x in mu_8.
I^(m) = forms vanishing to order m along U. Logged runs (notes/o026_scripts/foldkernel_20261123/symb, the scratch
driver symb.py / symb2.py, exact mod p via a random projection of all order-(m-1) derivative conditions):
  alpha(I^(m)) = 7m for m = 1..6 (each d = 7m - 1 empty), dimensions at d = 7m: 2, 3, 6, 28, 86 (m = 1..5);
  m = 7: dim (I^(7))_48 = 2, both forms in weight 0 (mu_8-invariant), at p = 2 097 097 and p = 2 097 041.
Products of lower symbolic powers have degree >= 7m = 49, so these are genuinely new: alpha(I^(7))/7 <= 48/7 < 7.
In characteristic 0 the smooth domain's richest line has 6 bad challenges (round note §249), so alpha-hat in [6, 48/7].

This harness loads the two stored forms (p = 2 097 097) and verifies directly that every derivative of order 6 vanishes
at 43 points (more than the degree 42 of the restriction) of each of the 28 secant lines, hence (Euler, p > 48) that
the forms vanish to order 7 on U; and that they are nonzero, of degree 48, and of weight 0 mod 8.
Runtime: about a minute.
"""
import itertools
import numpy as np

data = np.load('data/o026zzzd_symbolic_forms_N8_m7_d48.npz')
F, MONS, p = data['forms'] % int(data['p']), data['mons'], int(data['p'])
N, D, m, d = 8, 4, 7, 48

g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
cols = np.array([[pow(x, j, p) for j in range(1, D + 1)] for x in dom], dtype=np.int64)

assert F.shape[0] == 2 and np.all(MONS.sum(1) == d)
assert all(np.any(F[i] % p) for i in range(2))
assert np.all((MONS * np.arange(1, D + 1)).sum(1) % N == 0), "weight 0 mod 8"

pts = []
for a, b in itertools.combinations(range(N), 2):
    for t in range(d - (m - 1) + 1):          # 43 points per line
        pts.append((cols[a] + t * cols[b]) % p)
pts = np.array(pts, dtype=np.int64)
pw = np.ones((D, d + 1, len(pts)), dtype=np.int64)
for v in range(D):
    for e_ in range(1, d + 1):
        pw[v, e_] = pw[v, e_ - 1] * pts[:, v] % p


def gammas(order):
    out = []
    def rec(i, left, cur):
        if i == D - 1:
            out.append(cur + [left]); return
        for k in range(left, -1, -1):
            rec(i + 1, left - k, cur + [k])
    rec(0, order, [])
    return out


checked = 0
for gm in gammas(m - 1):
    gm = np.array(gm)
    ok = np.all(MONS >= gm, axis=1)
    E = np.where(ok[:, None], MONS - gm, 0)
    coef = np.ones(len(MONS), dtype=np.int64)
    for v in range(D):
        for s in range(gm[v]):
            coef = coef * np.maximum(MONS[:, v] - s, 0) % p
    coef = np.where(ok, coef, 0)
    A = np.ones((len(pts), len(MONS)), dtype=np.int64)
    for v in range(D):
        A = A * pw[v][E[:, v]].T % p
    A = A * coef[None, :] % p
    vals = (A @ F.T.astype(np.int64)) % p      # entries < 2^42, sums of 2607 terms < 2^54
    assert not np.any(vals), ("derivative does not vanish", gm.tolist())
    checked += 1

print(f"both degree-48 forms vanish to order 7 on all 28 secant lines ({checked} derivatives x {len(pts)} points)")
print("alpha(I^(7)) <= 48 < 49 = 7*7 on mu_8 (D = 4, e = 2)")
