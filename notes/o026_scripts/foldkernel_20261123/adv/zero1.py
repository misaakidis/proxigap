"""One-forced-target zero test.

Base lines: clean (no constraint) or law (s_u, s_v in the law subspace W(R, 2, j0 = 1), the 21-member family at N = 16, D = 8).
Add k forced targets (spread supports E_j at random challenges lam_j: H_E(s_u + lam s_v) = 0, linear).  The line is a random
point of the solution space.  For each line: bad profile, deg P of C' = RS + <u, v>, inner zeros of P (pole pair removed), and
the number of inner zeros off the critical circle (|t| outside [1/2, 2]).
usage: python3 zero1.py N D a p lines seed
"""
import sys, math
argv = sys.argv[:]
sys.argv = [argv[0]] + argv[1:5] + [argv[5], argv[6], 'random']
exec(open(__file__.replace('zero1.py', 'duursma.py')).read().split('print(f"N={N} D={D}')[0])
e = D - A_EX
sq = math.sqrt(p)


def nullvec(rows, nvar):
    M_ = [r[:] for r in rows]; piv = []; rk = 0
    for c in range(nvar):
        s_ = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if s_ is None:
            continue
        M_[rk], M_[s_] = M_[s_], M_[rk]; iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(nvar) if c not in piv]
    if not free:
        return None
    v = [0] * nvar
    for fc in free:
        t = rng.randrange(1, p); v[fc] = (v[fc] + t) % p
        for i, pc in enumerate(piv):
            v[pc] = (v[pc] - M_[i][fc] * t) % p
    return v


def law_rows(R):
    Rc = locator(R); rho = len(R); rows = []
    for m in range(D - rho):
        if m % 2 == 0:                       # channel 0 (aliased at a = 3, M = 2) must vanish
            for off in (0, D):
                row = [0] * (2 * D)
                for l in range(rho + 1):
                    row[off + m + l] = Rc[l]
                rows.append(row)
    return rows


def target_rows(E, lam):
    c = locator(E); rows = []
    for r in range(A_EX):
        row = [0] * (2 * D)
        for i in range(e + 1):
            row[r + i] = c[i]; row[D + r + i] = c[i] * lam % p
        rows.append(row)
    return rows


def spread_support(R):
    while True:
        E = tuple(sorted(rng.sample(range(N), e)))
        half = N // 2
        if sum(1 for x in E if (x + half) % N not in E) >= A_EX:      # rotation-charged: not a pinhole configuration
            return E


def analyse(su, sv):
    ex, minfull, has_low = incidences(su, sv)
    z, mods, rel, dperp = zeta(ex, minfull, has_low)
    dp, r, coeffs = z
    ms = list(mods)
    for target in (1 / sq, sq):
        if ms:
            i = min(range(len(ms)), key=lambda i: abs(math.log(ms[i] / target)))
            ms.pop(i)
    off = sum(1 for m in ms if m < 0.5 or m > 2)
    low = {w_: c for w_, c in sorted(ex.items()) if c and w_ <= D - 2}
    return low, r, sorted(round(m, 3) for m in ms), off


print(f"N={N} D={D} a={A_EX} e={e} p={p}", flush=True)
for base in ('clean', 'law'):
    kmax = 5 if base == 'clean' else 2
    for kf in range(0, kmax + 1):
        for t in range(LINES):
            R = tuple(sorted(rng.sample(range(N), e % 2)))
            rows = law_rows(R) if base == 'law' else []
            for _ in range(kf):
                rows += target_rows(spread_support(R), rng.randrange(1, p))
            v = nullvec(rows, 2 * D) if rows else [rng.randrange(p) for _ in range(2 * D)]
            if v is None:
                print(f"  {base} k={kf} line {t}: no line"); continue
            low, r, ms, off = analyse(v[:D], v[D:])
            print(f"  {base:5s} + {kf} forced, line {t}: bad profile {low}; deg P {r}; inner |t| {ms}; off-circle {off}",
                  flush=True)
