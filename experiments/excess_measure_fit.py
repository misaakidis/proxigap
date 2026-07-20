#!/usr/bin/env python3
"""
Excess-measure coefficients and the falsifiable rationality / dominant-pole-1/8 test.

Conjecture (rung_as_norm_divisibility.md): Ebar(T) = Sum_v E[excess(mu_{2^v};p)]_p T^v is RATIONAL
with DOMINANT POLE 1/8 -- i.e. Ebar_v := E_p[excess_v] ~ c*8^v (like D_3, E_C which are exactly
rational with poles {1/8,1/4,1/2}).  Equivalently Ebar_v * 8^{-v} -> const (geometric corrections).
mu_excess>0 signature: super-rational (doubly-exponential) growth.

excess(mu_n; p) = R_3(mu_n;p) - D_3,  D_3 = 6n^3 - 9n^2 + 4n  (permutation diagonal, no axis term:
mu_n omits 0, so R_3 has no zero-coordinate axis contribution).  R_3 via exact integer key-counting.
"""
import sys, math, time
import numpy as np


def isp(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if m % q == 0: return m == q
    d = 53
    while d*d <= m:
        if m % d == 0: return False
        d += 2
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = {1}; x = 1
        for _ in range(n-1):
            x = x*z % p; S.add(x)
        if len(S) == n:
            return np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
    raise RuntimeError


def R3_excess(n, p):
    mu = subgroup(n, p)
    mu2 = (mu*mu) % p
    s2 = (mu[:, None] + mu[None, :]) % p          # (n,n) pair sums
    q2 = (mu2[:, None] + mu2[None, :]) % p
    keys = np.empty(n*n*n, dtype=np.int64)
    step = n*n
    for i in range(n):
        s3 = (s2[i][:, None] + mu[None, :]) % p    # (n,n)
        q3 = (q2[i][:, None] + mu2[None, :]) % p
        keys[i*step:(i+1)*step] = (s3*p + q3).ravel()
    keys.sort()
    # run-length counts of equal keys
    counts = np.diff(np.flatnonzero(np.concatenate(([1], np.diff(keys) != 0, [1]))))
    R3 = int((counts.astype(np.int64)**2).sum())
    D3 = 6*n**3 - 9*n**2 + 4*n
    return R3 - D3


def primes_in(n, budget, lo_mult=1, hi_mult=4):
    v = n.bit_length() - 1
    mod = 1 << v
    lo, hi = lo_mult*n*n, hi_mult*n*n
    out = []
    # sample evenly across the range
    p = lo - (lo % mod) + 1
    while p <= hi and len(out) < budget:
        if p >= lo and isp(p):
            out.append(p)
        p += mod
    return out


def stats(vals):
    a = np.array(vals, dtype=float)
    n = len(a)
    mean = a.mean()
    med = float(np.median(a))
    hit = float((a > 0).mean())
    mean_hit = float(a[a > 0].mean()) if (a > 0).any() else 0.0
    # bootstrap CI on the mean
    rng = np.random.default_rng(0)
    boot = np.array([a[rng.integers(0, n, n)].mean() for _ in range(2000)])
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return dict(n=n, mean=mean, median=med, hit=hit, mean_hit=mean_hit, ci=(lo, hi),
                mx=float(a.max()))


def fit_geometric(vs, Es):
    """least-squares Ebar_v = c3*8^v + c2*4^v + c1*2^v ; and pure c*r^v."""
    vs = np.array(vs); Es = np.array(Es, dtype=float)
    M = np.vstack([8.0**vs, 4.0**vs, 2.0**vs]).T
    coef, res, *_ = np.linalg.lstsq(M, Es, rcond=None)
    pred = M @ coef
    # pure geometric via log-linear on positive Es
    pos = Es > 0
    if pos.sum() >= 2:
        A = np.vstack([vs[pos], np.ones(pos.sum())]).T
        sl, ic = np.linalg.lstsq(A, np.log(Es[pos]), rcond=None)[0]
        r = math.exp(sl)
    else:
        r = float('nan')
    return coef, pred, r


def fit_recurrence(Es, order):
    """fit constant-coeff linear recurrence Ebar_v = sum_i a_i Ebar_{v-i}; return roots, residual."""
    Es = np.array(Es, dtype=float)
    N = len(Es)
    if N < order + 1:
        return None
    rows = []
    rhs = []
    for k in range(order, N):
        rows.append([Es[k-i] for i in range(1, order+1)])
        rhs.append(Es[k])
    A = np.array(rows); b = np.array(rhs)
    a, res, *_ = np.linalg.lstsq(A, b, rcond=None)
    # characteristic poly x^order - a1 x^{order-1} - ... - a_order
    charpoly = np.concatenate([[1.0], -a])
    roots = np.roots(charpoly)
    pred = A @ a
    relerr = float(np.abs(pred - b).max() / (np.abs(b).max() + 1e-9))
    return dict(a=a, roots=roots, relerr=relerr)


def main():
    print("="*100)
    print("EXCESS MEASURE COEFFICIENTS  Ebar_v = E_p[excess(mu_{2^v};p)],  p=1 mod 2^v, p in [n^2,4n^2]")
    print("="*100)
    budgets = {4: 60, 5: 60, 6: 50, 7: 40, 8: 20, 9: 6}
    vs = []; Ebar = []; med = []; hit = []
    print(f"  {'v':>2} {'n':>4} {'#p':>4} {'mean(Ebar)':>12} {'95% CI':>22} {'median':>7} "
          f"{'hit-rate':>8} {'mean|hit':>10} {'max':>10} {'Ebar/4^v':>9} {'Ebar/8^v':>9}")
    for v in range(4, 10):
        n = 1 << v
        ps = primes_in(n, budgets[v])
        t0 = time.time()
        vals = [R3_excess(n, p) for p in ps]
        st = stats(vals)
        vs.append(v); Ebar.append(st['mean']); med.append(st['median']); hit.append(st['hit'])
        print(f"  {v:>2} {n:>4} {len(ps):>4} {st['mean']:>12.1f} "
              f"[{st['ci'][0]:>8.1f},{st['ci'][1]:>9.1f}] {st['median']:>7.0f} "
              f"{st['hit']:>8.3f} {st['mean_hit']:>10.1f} {st['mx']:>10.0f} "
              f"{st['mean']/4**v:>9.4f} {st['mean']/8**v:>9.5f}  ({time.time()-t0:.0f}s)")
        sys.stdout.flush()

    print()
    print("RATIONALITY / POLE FIT")
    coef, pred, r = fit_geometric(vs, Ebar)
    print(f"  Ebar_v ~ c3*8^v + c2*4^v + c1*2^v :  c3={coef[0]:+.5f}  c2={coef[1]:+.4f}  c1={coef[2]:+.2f}")
    print(f"     (fitted vs data): " + " ".join(f"{p:.0f}/{e:.0f}" for p, e in zip(pred, Ebar)))
    print(f"  pure geometric fit Ebar_v ~ c*r^v :  r = {r:.3f}  (dominant pole 1/r = 1/{r:.2f};  1/8=>r=8, 1/4=>r=4)")
    print(f"  => Ebar_v/8^v trend: " + " ".join(f"{e/8**v:.2e}" for v, e in zip(vs, Ebar))
          + ("  (-> 0: pole < 1/8)" if Ebar[-1]/8**vs[-1] < Ebar[0]/8**vs[0] else "  (~const: pole 1/8)"))
    print(f"  => Ebar_v/4^v trend: " + " ".join(f"{e/4**v:.3f}" for v, e in zip(vs, Ebar)))
    for order in (1, 2, 3):
        fr = fit_recurrence(Ebar, order)
        if fr:
            rts = ", ".join(f"{x.real:.3f}" + (f"{x.imag:+.2f}i" if abs(x.imag) > 1e-6 else "") for x in fr['roots'])
            print(f"  recurrence order {order}: char-roots = [{rts}]  (poles=1/root; want in {{8,4,2}})  "
                  f"relerr={fr['relerr']:.2e}")
    # super-rational test: is log(Ebar) linear in v (rational) or super-linear (mu>0)?
    lE = np.log(np.array(Ebar))
    d1 = np.diff(lE)
    print(f"  log-Ebar successive slopes (const => geometric/rational; growing => mu>0): "
          + " ".join(f"{d:.3f}" for d in d1))


if __name__ == "__main__":
    main()


# ---------------- Job 3: Type-A/B split (char-0 even layer vs mod-p) ----------------
import itertools
from collections import defaultdict


def _char0_sig(ftuple, n):
    h = n//2; qq = n//4
    c = [0]*h
    for f in ftuple:
        c[f % h] += 1
    return tuple(c[t]-c[t+qq] for t in range(qq))


def type_split(n, p):
    """(exc_A, exc_B): A = F2=0 in char 0 (char-0 even layer), B = mod-p even layer."""
    mu = subgroup(n, p)
    buckets = defaultdict(lambda: defaultdict(int)); sigof = {}
    for f in itertools.product(range(n), repeat=3):
        s = (int(mu[f[0]])+int(mu[f[1]])+int(mu[f[2]])) % p
        q = (int(mu[f[0]])**2+int(mu[f[1]])**2+int(mu[f[2]])**2) % p
        ms = tuple(sorted(f)); buckets[(s, q)][ms] += 1
        if ms not in sigof:
            sigof[ms] = _char0_sig(f, n)
    exA = exB = 0
    for _, classes in buckets.items():
        if len(classes) < 2:
            continue
        tot = sum(classes.values()); ssq = sum(c*c for c in classes.values())
        cross = tot*tot - ssq
        by_sig = defaultdict(list)
        for ms, cnt in classes.items():
            by_sig[sigof[ms]].append(cnt)
        crossA = sum(sum(cs)**2 - sum(c*c for c in cs) for cs in by_sig.values())
        exA += crossA; exB += cross - crossA
    return exA, exB


def main_typeAB():
    print("Type A/B split (A=char-0 even layer, B=mod-p):  v  n  #p  E[exA]  E[exB]  exA/4^v exB/4^v")
    for v in range(4, 7):
        n = 1 << v; ps = primes_in(n, 20)
        A = []; B = []
        for p in ps:
            a, b = type_split(n, p); A.append(a); B.append(b)
        mA = np.mean(A); mB = np.mean(B)
        print(f"  {v} {n} {len(ps)} {mA:.1f} {mB:.1f} {mA/4**v:.4f} {mB/4**v:.4f}")


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "typeAB":
    main_typeAB()
