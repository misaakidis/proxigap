# Exact 2-adic data for Psi = F^+ - Lambda_sigma on the n-gon (t = zeta_2n), reflection class, level 4.
# Ring Z[t]/(t^n + 1): lists of n ints.  Valuation in pi = t - 1 units (v(2) = n), exact via the canonical pi-expansion.
import sys, random, itertools
from math import comb

def ring(n):
    def mul(f, g):
        h = [0] * n
        for i, a in enumerate(f):
            if a:
                for j, b in enumerate(g):
                    if b:
                        k = i + j
                        if k < n: h[k] += a * b
                        else: h[k - n] -= a * b
        return h
    def add(f, g, s=1): return [a + s * b for a, b in zip(f, g)]
    def mono(k):
        k %= 2 * n; f = [0] * n
        if k < n: f[k] = 1
        else: f[k - n] = -1
        return f
    def scal(f, c): return [c * a for a in f]
    def tau(f):            # t -> t^(1+n/2)
        h = [0] * n
        for k, a in enumerate(f):
            if a:
                m = (k * (1 + n // 2)) % (2 * n)
                if m < n: h[m] += a
                else: h[m - n] -= a
        return h
    def val(f):
        if not any(f): return None
        best = None
        for j in range(n):
            c = sum(a * comb(k, j) for k, a in enumerate(f) if a and k >= j)
            if c:
                v2 = (c & -c).bit_length() - 1
                w = j + n * v2
                if best is None or w < best: best = w
        return best
    return mul, add, mono, scal, tau, val

def esym(xs, mul, add, n):
    e = [[1] + [0] * (n - 1)]
    for x in xs:
        e = [e[0]] + [add(e[k], mul(e[k - 1], x)) for k in range(1, len(e))] + [mul(e[-1], x)]
    return e

def analyse(n, ks):
    mul, add, mono, scal, tau, val = ring(n)
    n1 = len(ks); m = (n1 - 1) // 2
    sig = [mono(k) for k in ks]; isig = [mono(-k) for k in ks]
    ys = [add(s, i) for s, i in zip(sig, isig)]
    e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b)
    s21 = add(mul(e[1], e[2]), e[3], -1)
    x = mul(mul(s21, a), tau(Q1)); x2 = mul(tau(mul(s21, a)), Q1)   # tau has order 4 on odd elements: use tau(s21 a) Q1, not tau(x)
    # Lambda_sigma, Lambda_s
    S1 = [0] * n; iS1 = [0] * n; s2 = [0] * n; is2 = [0] * n
    for k in ks:
        S1 = add(S1, mono(k)); iS1 = add(iS1, mono(-k)); s2 = add(s2, mono(2 * k)); is2 = add(is2, mono(-2 * k))
    one = [1] + [0] * (n - 1)
    Lsig = add(mul(S1, iS1), one, -1); Ls = add(mul(s2, is2), one, -1)
    Q1tQ1 = mul(Q1, tau(Q1))
    H = add(add(x, x2), scal(mul(Lsig, Q1tQ1), 2), -1)       # = 2 Q1 tauQ1 * Psi
    vH = val(H); vQ1 = val(Q1)
    vPsi = None if vH is None else vH - n - 2 * vQ1
    # Lambda_y = (e1 e_{n1-1} - e_{n1}) / e_{n1}
    Nl = add(mul(e[1], e[n1 - 1]), e[n1], -1); vE = val(e[n1])
    vLy = val(Nl) - vE
    # Lambda_y^+ - Lambda_sigma = (Nl tauE + tauNl E - 2 Lsig E tauE) / (2 E tauE)
    E = e[n1]; num = add(add(mul(Nl, tau(E)), mul(tau(Nl), E)), scal(mul(Lsig, mul(E, tau(E))), 2), -1)
    vdef = None if val(num) is None else val(num) - n - 2 * vE
    corr = add(mul(add(x, x2), mul(E, tau(E))), mul(Q1tQ1, add(mul(Nl, tau(E)), mul(tau(Nl), E))), -1)
    vcorr = None if val(corr) is None else val(corr) - n - 2 * vQ1 - 2 * vE
    vVd = sum(2 ** (((ks[i] - ks[l]) & -(ks[i] - ks[l])).bit_length() - 1) for i in range(n1) for l in range(i + 1, n1))
    tree = sorted((((ks[i] - ks[l]) & -(ks[i] - ks[l])).bit_length() - 1) for i in range(n1) for l in range(i + 1, n1))
    p = sum(1 for k in ks if k % 8 == 1); d = p - (n1 - p)
    return dict(vPsi=vPsi, vH=vH, vQ1=vQ1, vLy=vLy, vLsig=val(Lsig), vLs=val(Ls), vdef=vdef, vcorr=vcorr, vVd=vVd, d=d, tree=tree, vE=vE)

if __name__ == "__main__":
    n = int(sys.argv[1]); n1 = int(sys.argv[2]); samples = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    labels = [1 + 4 * j for j in range(n // 4)]
    rng = random.Random(1)
    configs = []
    if samples == 0:
        for labs in itertools.combinations(labels, n1):
            for bits in itertools.product((0, 1), repeat=n1 - 1):
                configs.append([labs[0]] + [l + n * bt for l, bt in zip(labs[1:], bits)])
    else:
        for _ in range(samples):
            labs = rng.sample(labels, n1)
            configs.append([l + n * rng.randint(0, 1) for l in labs])
    for ks in configs:
        r = analyse(n, ks)
        print(f"ks={ks} d={r['d']:+d} tree={r['tree']} vVd={r['vVd']} | vPsi={r['vPsi']} vQ1={r['vQ1']} vLy={r['vLy']} vLsig={r['vLsig']} vLs={r['vLs']} vdef={r['vdef']} vcorr={r['vcorr']}")
