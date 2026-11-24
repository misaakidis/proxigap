"""Zero test: where do the zeros of the Duursma polynomial P_{C'} sit, by line class?

For each line, P(T) of C' = RS + <u, v> (duursma.py), zeros in units t = T sqrt(q).  The pole pair (zeros nearest T = 1/q and
T = 1, i.e. |t| = q^{-1/2} and q^{1/2}) is removed; the remaining zeros are reported as |t| (critical circle: |t| = 1).
Classes: law (pinhole family, M = 2), capture (law line plus an evaluation functional at a quotient point on the aliased
channel 0), nearCA (line inside Pi_F, |F| = e + 1), forced (spread, K targets), glass (random line; meaningful at small p).
usage: python3 zerotest.py N D a p lines seed classes
"""
import sys, math
import numpy as np
argv = sys.argv[:]
sys.argv = [argv[0]] + argv[1:5] + [argv[5], argv[6], 'random']
exec(open(__file__.replace('zerotest.py', 'duursma.py')).read().split('print(f"N={N} D={D}')[0])
CLASSES = argv[7].split(',')
e = D - A_EX


def capture_line():
    rho = e % 2; R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    rc = {i % (N // 2) for i in R}
    c0 = rng.choice([c for c in range(N // 2) if c not in rc]); g = pow(dom[c0], 2, p)
    out = []
    for which in range(2):
        t = [rng.randrange(p) if m % 2 == 1 else 0 for m in range(Ln)]
        if which == 1:
            cst = rng.randrange(1, p)
            for m in range(0, Ln, 2):
                t[m] = cst * pow(g, m // 2, p) % p
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def nearca_line():
    F = rng.sample(range(N), e + 1)
    mom = [[pow(dom[x], j, p) for j in range(1, D + 1)] for x in F]
    out = []
    for _ in range(2):
        c = [rng.randrange(1, p) for _ in F]
        out.append([sum(ci * m[j] for ci, m in zip(c, mom)) % p for j in range(D)])
    return out


def build(cls):
    if cls == 'law':
        return law_line()
    if cls == 'capture':
        return capture_line()
    if cls == 'nearCA':
        return nearca_line()
    if cls == 'forced':
        return forced_line()
    return [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]


sq = math.sqrt(p)
print(f"N={N} D={D} a={A_EX} e={e} p={p} (sqrt p = {sq:.1f}); pole pair at |t| = {1 / sq:.3g} and {sq:.3g}", flush=True)
for cls in CLASSES:
    rem_all = []; npts = []; nlines = 0; trivial = 0
    for t in range(LINES):
        su, sv = build(cls)
        ex, minfull, has_low = incidences(su, sv)
        z, mods, rel, dperp = zeta(ex, minfull, has_low)
        dp, r, coeffs = z
        nlines += 1
        if r == 0:
            trivial += 1; continue
        ms = list(mods)
        for target in (1 / sq, sq):
            if ms:
                i = min(range(len(ms)), key=lambda i: abs(math.log(ms[i] / target)))
                ms.pop(i)
        rem_all += ms
        npts.append(sum(c for w_, c in ex.items() if w_ <= D - 2))
    if rem_all:
        arr = np.array(rem_all)
        on = np.mean(np.abs(np.log(arr)) < math.log(2))
        print(f"  {cls:8s} lines {nlines} (P = 1: {trivial}); low-weight incidences per line {sorted(npts)}; "
              f"remaining |t|: {sorted(round(x, 3) for x in rem_all)}; fraction within a factor 2 of the circle {on:.2f}",
              flush=True)
    else:
        print(f"  {cls:8s} lines {nlines} (P = 1: {trivial}); no zeros beyond the pole pair", flush=True)
