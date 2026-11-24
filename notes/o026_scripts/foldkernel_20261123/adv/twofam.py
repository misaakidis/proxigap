"""Lemma 2 test: can one line carry two pinhole families?
Family i: scale M_i, residual R_i (deg rho_i), q_i cosets, e = M_i q_i + rho_i, j0_i a residue occurring once mod M_i among
0..a-1.  Constraints on a syndrome s: t^{(i)}_m = sum_l R_i,l s_{m+l} = 0 for m != j0_i (mod M_i), m <= D-1-rho_i.
Stack both families' constraints, take the nullspace V (dim reported), draw s_u, s_v in V, count bad challenges and how
many belong to family 1 / family 2 / neither.
usage: python3 twofam.py N a p lines seed  M1 q1 rho1  M2 q2 rho2 [same_R]
"""
import sys, itertools
from math import comb
N, a, p, LINES, SEED, M1, q1, r1, M2, q2, r2 = map(int, sys.argv[1:12])
SAME = len(sys.argv) > 12
e = M1 * q1 + r1
assert e == M2 * q2 + r2, "e must agree"
D = e + a
sys.argv = [sys.argv[0], str(N), str(D), str(a), str(p), '1', str(SEED)]
exec(open(__file__.replace('twofam.py', 'adv.py')).read().split("print(f\"N={N}")[0])


def j0_of(M):
    u = [j for j in range(a) if [x % M for x in range(a)].count(j % M) == 1]
    return u[-1] if u else None


def rows_for(R, M):
    Rc = locator(R); rho = len(R); j0 = j0_of(M)
    out = []
    for m in range(D - rho):
        if m % M != j0 % M:
            row = [0] * D
            for l in range(rho + 1):
                row[m + l] = Rc[l]
            out.append(row)
    return out


def nullspace_D(rows):
    Mx = [r[:] for r in rows]; piv = []; rk = 0
    for c in range(D):
        s_ = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
        if s_ is None:
            continue
        Mx[rk], Mx[s_] = Mx[s_], Mx[rk]
        iv = pow(Mx[rk][c], p - 2, p); Mx[rk] = [x * iv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][c] % p:
                f_ = Mx[i][c]; Mx[i] = [(x - f_ * y) % p for x, y in zip(Mx[i], Mx[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(D) if c not in piv]
    B = []
    for fc in free:
        v = [0] * D; v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-Mx[i][fc]) % p
        B.append(v)
    return B


def in_family(S, R, M):
    step = N // M; rest = set(S) - set(R)
    return set(R) <= set(S) and all(all(((x + step * u) % N) in rest for u in range(M)) for x in rest)


print(f"N={N} a={a} e={e} D={D}: family1 M={M1} q={q1} rho={r1} (j0={j0_of(M1)}), family2 M={M2} q={q2} rho={r2} "
      f"(j0={j0_of(M2)}){' same R' if SAME else ''}", flush=True)
for t in range(LINES):
    R1 = tuple(sorted(rng.sample(range(N), r1)))
    R2 = R1 if SAME and r1 == r2 else tuple(sorted(rng.sample(range(N), r2)))
    for label, rows in (('family1 only', rows_for(R1, M1)), ('family2 only', rows_for(R2, M2)),
                        ('both', rows_for(R1, M1) + rows_for(R2, M2))):
        B = nullspace_D(rows)
        if not B:
            print(f"  line {t} {label}: nullspace 0"); continue
        def draw():
            v = [0] * D
            for b in B:
                c = rng.randrange(p); v = [(x + c * y) % p for x, y in zip(v, b)]
            return v
        su, sv = draw(), draw()
        b = bad(su, sv)
        if b is None:
            print(f"  line {t} {label}: nullspace {len(B)}, CA"); continue
        sup = [subs[k] for ks in b.values() for k in ks]
        f1 = sum(in_family(S, R1, M1) for S in sup); f2 = sum(in_family(S, R2, M2) for S in sup)
        print(f"  line {t} {label}: nullspace {len(B)}, bad {len(b)}, supports in fam1 {f1}, fam2 {f2}, "
              f"other {len(sup) - sum(1 for S in sup if in_family(S, R1, M1) or in_family(S, R2, M2))}", flush=True)
