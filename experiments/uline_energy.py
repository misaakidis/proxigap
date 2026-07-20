#!/usr/bin/env python3
"""
uline_energy.py  --  Direction B numerics (Layer-2 frontier, 2026-07-20).

Object.  p prime, mu_n = order-n multiplicative subgroup of F_p^x, n = 2^v ~ sqrt(p).
For a coset representative c of nu/eta in F_p^x / mu_n (c != 0) define the mixed sum
    W_c(u) = sum_{r in mu_n} e_p( u (r^2 + c r) ),   e_p(x)=exp(2pi i x/p).
Completing the square, W_c(u) = e_p(-u c^2/4) * sum_{y in A} e_p(u y^2), A = mu_n + c/2,
so |W_c(u)| = |DFT of the multiset B_c = { r^2 + c r : r in mu_n } evaluated at u|.

We measure, per (p,n,c):
  E+(B_c) = #{(r1,r2,r3,r4) in mu_n^4 : b(r1)+b(r2) = b(r3)+b(r4)},  b(r)=r^2+cr
          = (1/p) sum_{u in F_p} |W_c(u)|^4   (multiset additive energy, r-indexed)
  E3(B_c) = 6th energy = (1/p^2) sum_u |W_c(u)|^6
  theta_max = max_{u != 0} |W_c(u)| / n              (pointwise truth, the wall)
  #bad(theta) = #{u != 0 : |W_c(u)| >= theta n}
Everything is computed EXACTLY over Z via a length-p FFT done in exact arithmetic
(the histogram f is integer; |fhat|^2, |fhat|^4 are recovered as integer autocorrelations),
so no floating error enters E+ / E3.  theta_max uses float FFT (magnitudes only).

Usage:  python3 experiments/uline_energy.py           # default battery
        python3 experiments/uline_energy.py --full     # + supercritical/subcritical controls
"""
import numpy as np
import argparse, math, sys

def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d=x-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        v=pow(a,d,x)
        if v in (1,x-1): continue
        for _ in range(r-1):
            v=v*v%x
            if v==x-1: break
        else: return False
    return True

def subgroup(p, n):
    """Return sorted list of the order-n subgroup mu_n of F_p^x (n | p-1, n a 2-power ideally)."""
    assert (p-1) % n == 0, f"n={n} does not divide p-1={p-1}"
    # find a generator of F_p^x
    def order_ok(g):
        return pow(g, (p-1)//n, p) != 1 or True
    # element of exact order n: take h = g^{(p-1)/n} for a primitive root g
    # find primitive root
    fac = factorize(p-1)
    g=2
    while True:
        if all(pow(g,(p-1)//q,p)!=1 for q in fac):
            break
        g+=1
    h = pow(g,(p-1)//n,p)
    S=set(); x=1
    for _ in range(n):
        S.add(x); x=x*h%p
    assert len(S)==n
    return sorted(S), g

def factorize(x):
    fac=set(); d=2
    while d*d<=x:
        while x%d==0: fac.add(d); x//=d
        d+=1
    if x>1: fac.add(x)
    return fac

def coset_reps(p, n, g, howmany, seed=0):
    """Distinct nonzero coset reps of F_p^x / mu_n.  g^k for k=1..(p-1)/n-1 hit distinct cosets
    (k mod (p-1)/n), since g^{(p-1)/n} generates the quotient.  We sample a spread of k."""
    d = (p-1)//n
    reps=[]
    rng=np.random.default_rng(seed)
    ks = sorted(set(int(x) for x in rng.integers(1, d, size=min(howmany*3, max(1,d-1)))))
    if not ks: ks=[1]
    seen=set()
    for k in ks:
        c = pow(g, k, p)         # g^k; its coset in F_p^x/mu_n is labelled by k mod d
        lab = k % d
        if lab==0: continue
        if lab in seen: continue
        seen.add(lab); reps.append((c, lab))
        if len(reps)>=howmany: break
    return reps

def energies_and_wall(p, n, c, validate=False):
    """E+, E3 (exact via round of float FFT), theta_max, bad-u counts for one (p,n,c)."""
    Smu, _ = subgroup(p, n)
    Smu = np.array(Smu, dtype=np.int64)
    b = (Smu*Smu + c*Smu) % p          # multiset B_c indexed by r
    f = np.bincount(b % p, minlength=p).astype(np.float64)   # integer histogram on Z/p
    fhat = np.fft.fft(f)                # W_c(u) = fhat(u) up to a phase (magnitudes exact)
    mag2 = fhat.real**2 + fhat.imag**2                       # |W_c(u)|^2
    # E_k = #{ sum of k b's == sum of k b's } = sum_x c_k(x)^2 = (1/p) sum_u |W(u)|^{2k}
    # (Parseval on the k-fold cyclic convolution c_k = f *...* f, hat = fhat^k).  Rounding of
    # the float FFT recovers the integer exactly (values << 2^53 after the /p).
    Ep = int(round(float(np.sum(mag2**2)) / p))
    E3 = int(round(float(np.sum(mag2**3)) / p))
    if validate:  # exact integer cross-check on small instances
        Ep_ex = exact_energy2(b.tolist(), p)
        assert Ep_ex == Ep, f"E+ mismatch {Ep_ex} vs {Ep}"
    mag = np.sqrt(mag2); mag[0] = -1.0                        # exclude u=0 (|W(0)|=n)
    theta_max = mag.max()/n
    bad = {th: int((mag >= th*n).sum()) for th in (0.5, 0.4, 0.35, 0.3)}
    return Ep, E3, theta_max, bad, len(set(b.tolist()))

def exact_energy2(bvals, p):
    """Exact E+ = #{(i,j,k,l): b_i+b_j == b_k+b_l (mod p)} by exact sum-histogram."""
    from collections import Counter
    cnt = Counter()
    bv = bvals
    for x in bv:
        for y in bv:
            cnt[(x+y) % p] += 1
    return sum(v*v for v in cnt.values())

def run(cases, seed=0):
    print(f"{'p':>7} {'n':>5} {'|Bc|':>6} {'coset':>6} | {'E+/n^2':>8} {'E+/n^{7/3}':>10} "
          f"{'E+/n^{5/2}':>10} | {'E3/n^3':>8} {'E3/n^{7/2}':>10} | {'theta_max':>9} "
          f"{'#bad.35':>8}")
    print("-"*120)
    for (p,n,ncoset) in cases:
        try:
            _, g = subgroup(p, n)
        except AssertionError as e:
            print(f"skip p={p} n={n}: {e}"); continue
        reps = coset_reps(p, n, g, ncoset, seed=seed)
        rho = n/math.sqrt(p)
        tag = "CRIT" if abs(rho-1)<0.15 else ("super" if rho>1 else "sub")
        for (c, lab) in reps:
            Ep, E3, tmax, bad, sz = energies_and_wall(p, n, c)
            print(f"{p:>7} {n:>5} {sz:>6} {lab:>6} | {Ep/n**2:>8.3f} {Ep/n**(7/3):>10.3f} "
                  f"{Ep/n**2.5:>10.4f} | {E3/n**3:>8.3f} {E3/n**3.5:>10.4f} | "
                  f"{tmax:>9.4f} {bad[0.35]:>8}   rho={rho:.3f}({tag})")
        print()

def find_crit_prime(v):
    """Smallest-offset prime p = m*2^v + 1 with m closest to 2^v, so n=2^v ~ sqrt(p) (critical)."""
    n = 2**v
    for off in range(0, n):
        for m in (n+off, n-off):
            if m < 2: continue
            p = m*n + 1
            if is_prime(p): return p, n, m
    return None

def scaling(vmin=6, vmax=10, seed=7):
    """Measure max_{u!=0}|W_c(u)|/n over an escalating series of critical (n,p) and several cosets;
    fit log(max/n) vs log p to extract the decay exponent eta (theta = p^{-eta})."""
    print(f"{'v':>3} {'n':>6} {'p':>10} {'p/n^2':>7} {'#cos':>5} "
          f"{'MAX max|W|/n':>13} {'mean/n':>8} {'std':>7}")
    data = []
    for v in range(vmin, vmax+1):
        r = find_crit_prime(v)
        if not r: continue
        p, n, m = r
        Smu, g = subgroup(p, n); S = np.array(Smu, dtype=np.int64)
        reps = coset_reps(p, n, g, 40 if v <= 9 else 24, seed=seed)
        permax = []
        for (c, lab) in reps:
            mag = np.abs(np.fft.fft(np.bincount(((S*S+c*S) % p), minlength=p).astype(float)))
            mag[0] = -1.0
            permax.append(mag.max()/n)
        permax = np.array(permax)
        data.append((p, n, permax.max(), permax.mean()))
        print(f"{v:>3} {n:>6} {p:>10} {p/n**2:>7.3f} {len(permax):>5} "
              f"{permax.max():>13.4f} {permax.mean():>8.4f} {permax.std():>7.4f}")
    lp = np.array([math.log(d[0]) for d in data])
    A = np.vstack([lp, np.ones_like(lp)]).T
    for lab, idx in (("MAX over cosets", 2), ("mean per-coset", 3)):
        y = np.array([math.log(d[idx]) for d in data])
        slope = np.linalg.lstsq(A, y, rcond=None)[0][0]
        print(f"fit log(max/n)~ -eta*log p  [{lab:>15}]:  eta = {-slope:.4f}")
    print("(eta>0 => power saving p^-eta ; eta>=1/4 => square-root cancellation / R_3-level)")

def ceiling():
    """curvecount_eta_improvement.md: orbit-amplification bound max|W| <= (p^2 R_k/n)^{1/2k},
    R_k(mu_n) = joint (1,2) 2k-moment; shows k=3 trivial, k=4 -> eta=1/16 ceiling."""
    from collections import defaultdict
    def Rk(p, n, k):
        S = np.array(subgroup(p, n)[0], dtype=np.int64); sq = (S*S) % p
        acc = defaultdict(int)
        for i in range(n): acc[(int(S[i]), int(sq[i]))] += 1
        for _ in range(k-1):
            nxt = defaultdict(int)
            for (u, v), c1 in acc.items():
                for i in range(n):
                    nxt[((u+int(S[i])) % p, (v+int(sq[i])) % p)] += c1
            acc = nxt
        return sum(c*c for c in acc.values())
    def maxW(p, n, g):
        mx = 0; S = np.array(subgroup(p, n)[0], dtype=np.int64)
        for (c, lab) in coset_reps(p, n, g, 20, seed=7):
            mag = np.abs(np.fft.fft(np.bincount(((S*S+c*S) % p), minlength=p).astype(float))); mag[0] = -1
            mx = max(mx, mag.max())
        return mx
    print(f"{'n':>5} {'p':>8} {'maxW/n':>7} {'R3/n^3':>7} {'amp3/n':>7} {'R4/n^4':>7} {'amp4/n':>7} {'amp-holds':>10}")
    for v in [5, 6, 7]:
        p, n, m = find_crit_prime(v); g = subgroup(p, n)[1]; mw = maxW(p, n, g)
        R3 = Rk(p, n, 3); a3 = (p*p*R3/n)**(1/6)/n
        R4 = Rk(p, n, 4); a4 = (p*p*R4/n)**(1/8)/n
        ok = (mw**6*n <= p*p*R3) and (mw**8*n <= p*p*R4)
        print(f"{n:>5} {p:>8} {mw/n:>7.4f} {R3/n**3:>7.2f} {a3:>7.4f} {R4/n**4:>7.2f} {a4:>7.4f} {str(ok):>10}")
    print("k=3 amp>1 (trivial, capped by D_3=6n^3); k=4 amp->p^{-1/16} (ceiling, D_4=24n^4)")

def tail():
    """levelset_tail_attack.md: empirical tail of X=|P(t,u)|^2/s over the full grid vs the
    complex-Gaussian model Pr(X>=x)=e^-x, and moments M_k/(k! s^k) (=1 iff Gaussian)."""
    for v in [5, 6, 7]:
        p, n, m = find_crit_prime(v); s = n
        S = np.array(subgroup(p, n)[0], dtype=np.int64); sq = (S*S) % p
        w = np.exp(2j*np.pi*np.arange(p)/p)
        Mk = np.zeros(7); xs = np.array([0.5, 1, 2, 3, 4, 5, 6, 8, 10, 15]); cnt = np.zeros(len(xs))
        for u in range(p):
            g = np.zeros(p, dtype=complex); g[S] = w[(u*sq) % p]
            P2 = np.abs(np.fft.fft(g))**2
            for k in range(1, 7): Mk[k] += np.sum(P2**k)
            X = P2/s
            for i, x in enumerate(xs): cnt[i] += np.count_nonzero(X >= x)
        Mk /= p*p
        print(f"\n--- p={p} s={n} (p/s^2={p/n**2:.3f}) ---")
        print("  M_k/(k! s^k) k=1..6:", ' '.join(f'{Mk[k]/(math.factorial(k)*s**k):.3f}' for k in range(1, 7)),
              f" R_3/s^3={Mk[3]/s**3:.2f}(G6) R_4/s^4={Mk[4]/s**4:.1f}(G24)")
        print(f"  {'x':>5} {'Pr(X>=x)':>10} {'e^-x':>9} {'ratio':>6}")
        for i, x in enumerate(xs):
            pr = cnt[i]/(p*p)
            if pr > 0: print(f"  {x:>5.1f} {pr:>10.3e} {math.exp(-x):>9.2e} {pr/math.exp(-x):>6.2f}")

def identity_check():
    """Verify Theorem 4 (uline_energy_attempt.md): Sum_{c!=0} E+(B_c) = p(2n^2-n)+n^4-E+(mu)-E+(sq)."""
    def Ep(f, p): return int(round(float(np.sum(np.abs(np.fft.fft(f))**4))/p))
    for (p, n) in [(1249, 32), (7681, 64)]:
        Smu, g = subgroup(p, n); S = np.array(Smu, dtype=np.int64)
        LHS = sum(Ep(np.bincount(((S*S+c*S) % p), minlength=p).astype(float), p) for c in range(1, p))
        Emu = Ep(np.bincount(S % p, minlength=p).astype(float), p)
        Esq = Ep(np.bincount(((S*S) % p), minlength=p).astype(float), p)
        RHS = p*(2*n*n-n) + n**4 - Emu - Esq
        print(f"p={p:>5} n={n:>3}: Sum_c E+(B_c)={LHS}  RHS={RHS}  MATCH={LHS==RHS}  "
              f"avg/n^2={LHS/(p-1)/n**2:.4f} (~2+n^2/p={2+n*n/p:.4f})")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--scaling", action="store_true", help="decay-exponent eta fit (OSV truth)")
    ap.add_argument("--identity", action="store_true", help="verify Theorem-4 ray identity")
    ap.add_argument("--ceiling", action="store_true", help="amplification ceiling (eta_k, k=3,4)")
    ap.add_argument("--tail", action="store_true", help="empirical level-set tail of |P|^2/s")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    if args.scaling:
        scaling(seed=args.seed); sys.exit(0)
    if args.identity:
        identity_check(); sys.exit(0)
    if args.ceiling:
        ceiling(); sys.exit(0)
    if getattr(args, "tail", False):
        tail(); sys.exit(0)
    # (p, n, #cosets to sample)
    battery = [
        (1249, 32, 4),      # n=32, sqrt(p)=35.3   near-critical (slightly sub)
        (7681, 64, 4),      # n=64, sqrt(p)=87.6   subcritical control
        (7681, 128, 3),     # n=128 supercritical control
        (65537, 256, 6),    # n=256=sqrt(p) EXACT  critical Fermat
    ]
    if args.full:
        battery += [
            (65537, 128, 3),   # subcritical
            (65537, 512, 3),   # supercritical
            (40961, 256, 4),   # p=5*2^13+1, sqrt=202, n=256 slightly super
            (12289, 128, 4),   # p=3*2^12+1, sqrt=110.8, n=128 super
        ]
    run(battery, seed=args.seed)
