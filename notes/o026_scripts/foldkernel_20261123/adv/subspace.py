"""The law subspace W(R, M, j0) and its sub-families.

W(R, M, j0) = { s in F^D : t_m(s) = 0 for m != j0 (mod M) },  t_m = sum_l R_l s_{m+l}.
Claim 1: W = Pi_R + span{psi_c}, psi_c = sum_{u in mu_M} u^{-(j0+1)} R-twisted moment vectors of coset c (one per coset),
         dim W = rho + q + 1; W/Pi_R is the syndrome space of the quotient code (rational normal curve of mu_{N/M}).
Claim 2: a line inside W meets every quotient hyperplane: all C(n, q) configurations bad (n = cosets avoiding R).
Claim 3: s_u in W, s_v = w + delta with delta's t-pattern on one extra residue r geometric, t_{r+Mk} = c g^k:
         g a quotient point y_{c0} -> exactly the configurations through c0 survive, C(n-1, q-1);
         g not a quotient point -> none survive; delta random on residue r -> none.
usage: python3 subspace.py N M a q rho p seed
"""
import sys, itertools
from math import comb
N, Mg, a, q, rho, p, SEED = map(int, sys.argv[1:8])
e = Mg * q + rho; D = e + a
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(__file__.replace('subspace.py', 'adv.py')).read().split("print(f\"N={N}")[0])
step = N // Mg
uniq = [j for j in range(a) if [x % Mg for x in range(a)].count(j % Mg) == 1]
J0 = uniq[-1]
R = tuple(sorted(rng.sample(range(N), rho)))
Rc = locator(R)
rcos = {i % step for i in R}
avail = [c for c in range(step) if c not in rcos]; n = len(avail)
Ln = D - rho


def rank(rows):
    M_ = [list(r) for r in rows]; rk = 0; ncol = len(M_[0]) if M_ else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if piv is None:
            continue
        M_[rk], M_[piv] = M_[piv], M_[rk]
        iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        rk += 1
    return rk


def tvec(s):
    return [sum(Rc[l] * s[m + l] for l in range(rho + 1)) % p for m in range(Ln)]


def in_W(s):
    t = tvec(s)
    return all(t[m] == 0 for m in range(Ln) if m % Mg != J0 % Mg)


def mom(x):
    return [pow(x, j, p) for j in range(1, D + 1)]


# Claim 1: spans
basis_R = [mom(dom[i]) for i in R]
psi = []
for c in range(step):
    v = [0] * D
    for u in range(Mg):
        idx = c + step * u
        wgt = pow(pow(dom[step], u, p), (p - 2) * (J0 + 1) % (p - 1), p)    # u^{-(j0+1)}, u = w^{step*u}
        m = mom(dom[idx])
        v = [(x + wgt * y) % p for x, y in zip(v, m)]
    psi.append(v)
# psi_c are W-vectors only when R is empty; with R, use the R-twist: divide weights by R(x) is not needed -- test membership
okpsi = sum(in_W(v) for v in psi)
# W by nullspace dimension
rows = []
for m in range(Ln):
    if m % Mg != J0 % Mg:
        row = [0] * D
        for l in range(rho + 1):
            row[m + l] = Rc[l]
        rows.append(row)
dimW = D - rank(rows) if rows else D
print(f"N={N} M={Mg} a={a} q={q} rho={rho} e={e} D={D} j0={J0} n={n}: dim W = {dimW} (predicted rho+q+1 = {rho + q + 1}); "
      f"twisted coset vectors in W: {okpsi}/{step}" + (" (expected all when rho = 0)" if rho == 0 else ""), flush=True)
if rho == 0:
    print(f"  rank of twisted coset vectors = {rank(psi)} (predicted q+1 = {q + 1}, i.e. they span W)", flush=True)


def build(extra=None):
    out = []
    for which in range(2):
        t = [0] * Ln
        for m in range(Ln):
            if m % Mg == J0 % Mg:
                t[m] = rng.randrange(p)
        if which == 1 and extra is not None:
            r, kind, g = extra
            ks = [m for m in range(Ln) if m % Mg == r]
            for k, m in enumerate(ks):
                t[m] = (rng.randrange(1, p) if kind == 'random' else pow(g, k, p)) if True else 0
            if kind != 'random':
                cst = rng.randrange(1, p)
                for m in ks:
                    t[m] = t[m] * cst % p
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def fam_count(b):
    sup = [subs[k] for ks in b.values() for k in ks]
    def fam(S):
        rest = set(S) - set(R)
        return set(R) <= set(S) and all(all(((x + step * u) % N) in rest for u in range(Mg)) for x in rest)
    return sum(1 for S in sup if fam(S)), len(sup)


su, sv = build()
b = bad(su, sv)
f, tot = fam_count(b)
print(f"  Claim 2: line in W: {len(b)} bad challenges, family supports {f}/{tot}; predicted C(n,q) = {comb(n, q)}", flush=True)
other = [r for r in range(Mg) if r != J0 % Mg and any(m % Mg == r for m in range(Ln))]
r = other[0]
c0 = rng.choice(avail); g0 = pow(dom[c0], Mg, p)
for label, extra, pred in (("geometric at a quotient point y_c0", (r, 'geo', g0), comb(n - 1, q - 1)),
                           ("geometric at a non-quotient point", (r, 'geo', rng.randrange(2, p)), 0),
                           ("random pattern on residue r", (r, 'random', None), 0)):
    su, sv = build(extra)
    b = bad(su, sv)
    if b is None:
        print(f"  Claim 3, {label}: CA"); continue
    sup = [subs[k] for ks in b.values() for k in ks]
    thru = sum(1 for S in sup if all(((c0 + step * u) % N) in S for u in range(Mg)))
    f, tot = fam_count(b)
    print(f"  Claim 3, {label} (residue {r}): bad challenges {len(b)}, family supports {f}, of which through c0 {thru}; "
          f"predicted {pred}", flush=True)
