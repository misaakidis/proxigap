"""Normal bundle test: infinitesimal rigidity of the law sub-Grassmannian Gr(2, W).

Line l0 = (s_u, s_v) with s_u, s_v in W(R, M, j0) (built from the challenge law).  For a family configuration P (bad at
lam_P) let A_P be the a x D matrix of its Hankel conditions (A_P s = H(s) c_P).  Deform l0 by eps (du, dv) and let the
challenge move: P stays bad to first order iff A_P (du + lam_P dv) lies in span{A_P s_v}: a - 1 linear conditions on
(du, dv) in F^{2D}.  Stack them for the first k configurations (random order) and report the nullity of the stacked system
as k grows, and at the end whether the surviving deformation space equals W x W (dimension 2 dim W).
Control: a forced line through K random targets: nullity 2D - (a-1)K expected.
usage: python3 normal.py N M a q rho p seed
"""
import sys
from math import comb
N, Mg, a, q, rho, p, SEED = map(int, sys.argv[1:8])
e = Mg * q + rho; D = e + a
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(__file__.replace('normal.py', 'adv.py')).read().split("print(f\"N={N}")[0])
step = N // Mg
uniq = [j for j in range(a) if [x % Mg for x in range(a)].count(j % Mg) == 1]
J0 = uniq[-1]
R = tuple(sorted(rng.sample(range(N), rho))); Rc = locator(R); Ln = D - rho


def build():
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % Mg == J0 % Mg else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def A_of(S):
    c = locator(S)
    A = [[0] * D for _ in range(a)]
    for r in range(a):
        for i in range(e + 1):
            A[r][r + i] = c[i]
    return A


def matvec(A, x):
    return [sum(A[r][j] * x[j] for j in range(D)) % p for r in range(a)]


def rref_rank(rows, ncol):
    M_ = [list(r) for r in rows]; rk = 0; piv = []
    for c in range(ncol):
        s_ = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if s_ is None:
            continue
        M_[rk], M_[s_] = M_[s_], M_[rk]
        iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        piv.append(c); rk += 1
    return rk, M_[:rk], piv


def conditions(S, lam, su, sv):
    """a-1 rows on (du, dv): functionals phi with phi(A s_v) = 0 applied to A(du + lam dv)."""
    A = A_of(S)
    inf = lam == 'inf'
    wv = matvec(A, su if inf else sv)
    rows = []
    piv = next((r for r in range(a) if wv[r]), None)
    for r in range(a):
        if r == piv:
            continue
        # phi = e_r - (wv[r]/wv[piv]) e_piv  (kills wv); if wv == 0 use all a rows
        coef = {r: 1}
        if piv is not None:
            coef[piv] = (-wv[r] * pow(wv[piv], p - 2, p)) % p
        row = [0] * (2 * D)
        for rr, cf in coef.items():
            for j in range(D):
                if inf:                      # A(dv) in span{A s_u}
                    row[D + j] = (row[D + j] + cf * A[rr][j]) % p
                else:                        # A(du + lam dv) in span{A s_v}
                    row[j] = (row[j] + cf * A[rr][j]) % p
                    row[D + j] = (row[D + j] + cf * A[rr][j] * lam) % p
        rows.append(row)
    return rows


# W x W dimension
wrows = []
for m in range(Ln):
    if m % Mg != J0 % Mg:
        row = [0] * D
        for l in range(rho + 1):
            row[m + l] = Rc[l]
        wrows.append(row)
dimW = D - (rref_rank(wrows, D)[0] if wrows else 0)
su, sv = build()
b = bad(su, sv)
fam = [(subs[k], lam) for lam, ks in b.items() for k in ks]
rng.shuffle(fam)
n = step - len({i % step for i in R})
print(f"N={N} M={Mg} a={a} q={q} rho={rho} e={e} D={D} j0={J0}: family size {len(fam)} (C({n},{q}) = {comb(n, q)}), "
      f"dim W = {dimW}, dim W x W = {2 * dimW}, ambient 2D = {2 * D}", flush=True)
rows = []; trace = []
for k, (S, lam) in enumerate(fam, 1):
    rows += conditions(S, lam, su, sv)
    rk = rref_rank(rows, 2 * D)[0]
    trace.append((k, 2 * D - rk))
    if 2 * D - rk <= 2 * dimW and len(trace) > 1 and trace[-2][1] == 2 * D - rk and k > 2 * D:
        break
show = [t for t in trace if t[0] <= 12 or t[0] == trace[-1][0] or t[1] != trace[min(len(trace) - 1, t[0])][1]]
print(f"  nullity after k configurations: {trace[:12]}{' ... ' + str(trace[-1]) if len(trace) > 12 else ''}", flush=True)
k0 = next((k for k, nl in trace if nl == trace[-1][1]), None)
# is the surviving space W x W?  check that every W x W vector satisfies all rows
wbasis = []
rkw, Mw, pivw = rref_rank(wrows, D) if wrows else (0, [], [])
free = [c for c in range(D) if c not in pivw]
for fc in free:
    v = [0] * D; v[fc] = 1
    for i, pc in enumerate(pivw):
        v[pc] = (-Mw[i][fc]) % p
    wbasis.append(v)
ww = [v + [0] * D for v in wbasis] + [[0] * D + v for v in wbasis]
ok = all(sum(r[j] * w[j] for j in range(2 * D)) % p == 0 for r in rows for w in ww)
print(f"  final nullity {trace[-1][1]} reached at k0 = {k0}; W x W inside the surviving space: {ok}; "
      f"surviving = W x W: {ok and trace[-1][1] == 2 * dimW}", flush=True)
# control: forced line through K random targets
tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]; ls = rand_lams(K)
f = force(tg, ls)
if f:
    cr = []
    for S, lam in zip(tg, ls):
        cr += conditions(S, lam, f[0], f[1])
    print(f"  control (forced line, K = {K} targets): nullity {2 * D - rref_rank(cr, 2 * D)[0]}, "
          f"generic prediction 2D - (a-1)K = {2 * D - (a - 1) * K}", flush=True)
