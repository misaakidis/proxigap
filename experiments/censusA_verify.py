#!/usr/bin/env python3
"""
censusA_verify.py  -- adversarial verification of brainstorm-A ("bad-frequency
census") for the conditioned-R_k lemma.

Notation (matches notes):
  p prime, n=2^v with n | p-1, mu_n < F_p^*, h=n/2, mu_h=mu_{n/2}.
  r(c) a square-root rep of c in mu_h (r ranges over half of mu_n).
  W(eta,nu) = sum_{r in mu_n} e_p(eta r^2 + nu r)          (the w=2 core object)
  G_hat(eta)= sum_{c in mu_h} e_p(eta c) = (1/2) W(eta,0)   (pure additive sum on mu_h)

Object under test (FJLS energy of the 2*kappa atoms rho=(r(c),r(c'))):
  R_k(rho) = (4^k/p) sum_xi C_xi(rho)^{2k},  C_xi=sum_{i=1}^{2kappa} cos(2 pi xi rho_i/p).
  E[R_k | Sol] over (c,c') in mu_h^kappa x mu_h^kappa with sum c = sum c'.

Full character expansion (re-derived from scratch in the note; verified here):
  E[R_k|Sol] = (4^k/(p^2 |Sol|)) sum_{eta} sum_{xi} T(eta,xi),
  T(eta,xi)  = sum_{j=0}^{2k} C(2k,j) Phi_j(eta,xi) Phi_{2k-j}(-eta,xi),
  Phi_j(eta,xi) = sum_{ a: sum a_i = j } mult(j;a) prod_i L(eta,xi,a_i),   (kappa slots)
  L(eta,xi,m) = 2^{-(m+1)} sum_l C(m,l) W(eta,(m-2l)xi).
  L(eta,xi,0) = G_hat(eta)  (a slot NOT used by the xi-character => pure Gauss factor).

CLAIMS TESTED
 (A) chain identity: E[R_k|Sol] via (eta,xi) formula == brute force.       [expansion correct]
 (B) frequency structure: every W-arg is a multiple j*xi, |j|<=2k, on one eta-row. [structural]
 (C) forced-Gauss bound:  |T(eta,xi)| <= (2kappa)^{2k} h^{2k} |G_hat(eta)|^{2(kappa-k)}
        -- EVERY term carries >= 2(kappa-k) pure-Gauss factors G_hat(eta).   [the real lever]
 (D) census sub-claim "<=O(1) bad MIXED factors per term" -- shown FALSE (up to 2k).
 (E) theta0' = max_{eta!=0}|G_hat(eta)|/h  scaling (BGK power saving vs constant).
 (F) census facts: sum_nu|W(eta,nu)|^4 = p*T2^eta; E+(mu_n)/n^2; global 4th moment.
 (G) direct delta_N: E[R_k|Sol] vs E[R_k|free], and the census |.| upper bound vs signed.
"""
import cmath, math, itertools, sys
import numpy as np


def isp(m):
    if m < 2: return False
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = [pow(z, i, p) for i in range(n)]
        if len(set(S)) == n:
            return S
    raise RuntimeError("no gen")


def build_W(mu_n, p):
    """Wtab[eta,nu] = sum_{r in mu_n} e_p(eta r^2 + nu r)."""
    r = np.array(mu_n) % p
    r2 = (r*r) % p
    eta = np.arange(p)
    nu = np.arange(p)
    # A[eta,i]=e_p(eta*r2_i), B[i,nu]=e_p(nu*r_i)
    A = np.exp(2j*np.pi*(np.outer(eta, r2) % p)/p)
    B = np.exp(2j*np.pi*(np.outer(r, nu) % p)/p)
    return A @ B  # p x p


def poly_pow(coeffs, kappa, deg):
    """coeffs: list length deg+1 of length-p arrays (coeff of z^m). Return
    coeff arrays of (sum_m coeffs[m] z^m)^kappa truncated at z^deg."""
    res = [None]*(deg+1)
    res[0] = np.ones_like(coeffs[0])
    for m in range(1, deg+1):
        res[m] = np.zeros_like(coeffs[0])
    for _ in range(kappa):
        new = [np.zeros_like(coeffs[0]) for _ in range(deg+1)]
        for a in range(deg+1):
            if res[a] is None:
                continue
            for b in range(deg+1-a):
                new[a+b] = new[a+b] + res[a]*coeffs[b]
        res = new
    return res


def phi_arrays(Wrow, p, kappa, k):
    """Return list phi[j] (j=0..2k), each a length-p array of Phi_j(eta,xi) over xi,
    for the eta whose W-row is Wrow."""
    deg = 2*k
    xi = np.arange(p)
    # L[m] over xi
    Lm = []
    for m in range(deg+1):
        acc = np.zeros(p, dtype=complex)
        for l in range(m+1):
            idx = ((m-2*l)*xi) % p
            acc = acc + math.comb(m, l)*Wrow[idx]
        Lm.append(acc * (2.0**(-(m+1))))
    # M-poly coeff[m] = Lm[m]/m!
    coeffs = [Lm[m]/math.factorial(m) for m in range(deg+1)]
    Mpow = poly_pow(coeffs, kappa, deg)
    phi = [Mpow[j]*math.factorial(j) for j in range(deg+1)]
    return phi


def run_full(p, n, kappa, k, verbose=True):
    h = n//2
    mu_n = subgroup(n, p)
    Wtab = build_W(mu_n, p)
    Ghat = 0.5*Wtab[:, 0]
    # |Sol|
    Sol = (np.abs(Ghat)**(2*kappa)).sum().real / p
    M0 = (4.0**k)*(2*kappa)**(2*k)/p
    # loop eta
    S_all = 0j; Sabs_all = 0.0; S_eta0 = 0j; Sabs_eta0 = 0.0
    max_ratio = 0.0
    coef = (2*kappa)**(2*k) * (h**(2*k))
    for eta in range(p):
        phi_p = phi_arrays(Wtab[eta], p, kappa, k)
        phi_m = phi_arrays(Wtab[(-eta) % p], p, kappa, k)
        Txi = np.zeros(p, dtype=complex)
        for j in range(2*k+1):
            Txi += math.comb(2*k, j)*phi_p[j]*phi_m[2*k-j]
        s = Txi.sum(); sa = np.abs(Txi).sum()
        S_all += s; Sabs_all += sa
        if eta == 0:
            S_eta0 = s; Sabs_eta0 = sa
        # bound check (C)
        rhs = coef * (abs(Ghat[eta])**(2*(kappa-k)))
        mx = np.abs(Txi).max()
        if rhs > 1e-9:
            max_ratio = max(max_ratio, mx/rhs)
        elif mx > 1e-6:
            max_ratio = max(max_ratio, np.inf)
    ER_Sol = (4.0**k/(p*p*Sol))*S_all.real
    ER_free = (4.0**k/(p*(h**(2*kappa))))*S_eta0.real
    corr_signed = (4.0**k/(p*p*Sol))*(S_all-S_eta0*(p*Sol)/(h**(2*kappa))).real
    # census-style absolute upper bound on the eta!=0 correction:
    census_abs = (4.0**k/(p*p*Sol))*(Sabs_all - Sabs_eta0)
    out = dict(p=p, n=n, kappa=kappa, k=k, Sol=Sol, M0=M0,
               ER_Sol=ER_Sol, ER_free=ER_free,
               deltaN=ER_Sol/ER_free-1.0,
               boundC_max_ratio=max_ratio,
               census_abs=census_abs,
               census_over_free=census_abs/ER_free,
               theta0p=(np.abs(Ghat[1:]).max())/h)
    if verbose:
        print(f"  p={p} n={n} kappa={kappa} k={k}: "
              f"E[R_k|Sol]={ER_Sol:.5f} E[R_k|free]={ER_free:.5f} "
              f"deltaN={out['deltaN']:+.4f}")
        print(f"     (C) max_over(eta,xi) |T|/[(2k')^2k h^2k |Ghat|^2(k'-k)] = "
              f"{max_ratio:.4f}  {'OK (<=1)' if max_ratio<=1.0000001 else 'VIOLATED'}")
        print(f"     census |.|-bound on correction / E[R_k|free] = "
              f"{out['census_over_free']:.3e}   (signed correction/free = "
              f"{corr_signed/ER_free:+.3e})")
        print(f"     theta0'=max_{{eta!=0}}|Ghat|/h = {out['theta0p']:.4f}")
    return out


def brute_check(p, n, kappa, k):
    """Exact E[R_k|Sol] by enumerating Sol; compare to formula."""
    h = n//2
    mu_n = subgroup(n, p)
    reps = mu_n[:h]
    cs = [mu_n[(2*j) % n] for j in range(h)]
    rep_of = {cs[j]: reps[j] for j in range(h)}

    def Rk(rho):
        # (4^k/p) sum_xi (sum_i cos(2 pi xi rho_i/p))^{2k}
        tot = 0.0
        for xi in range(p):
            C = sum(math.cos(2*math.pi*((xi*x) % p)/p) for x in rho)
            tot += C**(2*k)
        return (4.0**k/p)*tot
    num = 0.0; cnt = 0
    for c in itertools.product(cs, repeat=kappa):
        sc = sum(c) % p
        for c2 in itertools.product(cs, repeat=kappa):
            if sum(c2) % p != sc:
                continue
            rho = [rep_of[x] for x in c]+[rep_of[x] for x in c2]
            num += Rk(rho); cnt += 1
    return num/cnt, cnt


def _Wrows(mu_n, p, etas):
    """W(eta,nu) for eta in a batch `etas` (array), all nu -> (len(etas) x p)."""
    r = (np.array(mu_n)) % p
    r2 = (r*r) % p
    A = np.exp(2j*np.pi*(np.outer(np.asarray(etas), r2) % p)/p)   # batch x n
    B = np.exp(2j*np.pi*(np.outer(r, np.arange(p)) % p)/p)        # n x p
    return A @ B


def census_facts(p, n, full_ok=True, sample_eta=2000):
    """Memory-safe: never materialize the full p x p table when p is large."""
    mu_n = subgroup(n, p)
    r = np.array(mu_n)
    r2 = (r*r) % p
    # T2^eta = sum_s |Q_eta(s)|^2, Q_eta(s)=sum_{r1+r2=s} e_p(eta(r1^2+r2^2))
    pairs_sum = (r[:, None]+r[None, :]) % p            # n x n
    pairs_q = (r2[:, None]+r2[None, :]) % p

    def T2(eta):
        ph = np.exp(2j*np.pi*(eta*pairs_q % p)/p)
        Q = np.zeros(p, dtype=complex)
        np.add.at(Q, pairs_sum.ravel(), ph.ravel())
        return (np.abs(Q)**2).sum().real
    Eplus = T2(0)
    # census identity  sum_nu|W(eta,nu)|^4 = p*T2^eta  on a few rows
    Wsmall = _Wrows(mu_n, p, [0, 1, 2, 3, 5])
    ident_err = 0.0
    for i, eta in enumerate([0, 1, 2, 3, 5]):
        m4 = (np.abs(Wsmall[i])**4).sum().real
        ident_err = max(ident_err, abs(m4 - p*T2(eta)))
    # Ghat(eta) for ALL eta (cheap): pure additive sum on mu_h
    cs = np.array([mu_n[(2*j) % n] for j in range(n//2)])
    Ghat = np.exp(2j*np.pi*(np.outer(np.arange(p), cs) % p)/p).sum(axis=1)
    theta0p = np.abs(Ghat[1:]).max()/(n//2)
    # global 4th moment + maxmix + bad counts (full table if cheap, else batched)
    full = full_ok and (p <= 5200)
    maxmix = 0.0; glob = 0.0; Bavg035 = 0.0; Bavg050 = 0.0
    if full:
        Wtab = _Wrows(mu_n, p, np.arange(p))
        absW = np.abs(Wtab)
        glob = (absW**4).sum().real
        maxmix = absW[1:, :].max()/n
        Bavg035 = (absW[1:, :] >= 0.35*n).sum()/(p-1)
        Bavg050 = (absW[1:, :] >= 0.50*n).sum()/(p-1)
        glob_ratio = glob/(p*p*(2*n*n))
    else:
        # sample eta rows in batches to estimate maxmix / bad counts
        rng = np.random.default_rng(0)
        etas = np.concatenate([[1, 2, 3], rng.choice(np.arange(1, p),
                              size=min(sample_eta, p-1), replace=False)])
        b035 = 0; b050 = 0; cnt = 0
        for s in range(0, len(etas), 400):
            W = np.abs(_Wrows(mu_n, p, etas[s:s+400]))
            maxmix = max(maxmix, W.max()/n)
            b035 += int((W >= 0.35*n).sum()); b050 += int((W >= 0.50*n).sum())
            cnt += W.shape[0]
        Bavg035 = b035/cnt; Bavg050 = b050/cnt
        glob_ratio = float('nan')
    return dict(p=p, n=n, Eplus=Eplus, Eplus_over_n2=Eplus/n**2,
                ident_err=ident_err, glob_over_p2_2n2=glob_ratio,
                maxmix=maxmix, theta0p=theta0p,
                Bavg_035=Bavg035, Bavg_050=Bavg050, sampled=not full)


def demo_D(p, n, k):
    """Show the census sub-claim '<=O(1) bad mixed factors per term' is false:
    if xi in B_eta (a bad frequency), a monomial can have up to 2k bad mixed
    factors (all j_i=+-1)."""
    mu_n = subgroup(n, p)
    Wtab = build_W(mu_n, p)
    absW = np.abs(Wtab)
    n_ = n
    # find eta!=0, and its worst nu
    eta = 1+int(np.argmax(absW[1, :]))  # placeholder; recompute properly
    row = absW[1]
    nu_star = int(np.argmax(row))
    theta = 0.5
    Beta = np.where(row >= theta*n_)[0]
    print(f"  [D] p={p} n={n}: eta=1 row max |W|/n={row.max()/n_:.3f} at nu={nu_star};"
          f"  |B_eta(theta=0.5)|={len(Beta)}")
    if len(Beta):
        xi_bad = int(Beta[0])
        # for xi=xi_bad, the monomial with all 2k picks at j=+1 uses factor W(eta,xi_bad)
        print(f"      a bad xi={xi_bad} (in B_eta): the all-|j|=1 monomial has "
              f"ALL 2k mixed factors = W(1,{xi_bad}) bad => up to 2k bad factors,"
              f" NOT O(1).")


def main():
    print("="*96)
    print("PART A/B  chain identity + expansion (small exact cases)")
    print("="*96)
    for (p, n, kappa, k) in [(41, 8, 2, 1), (73, 8, 3, 1)]:
        formula = run_full(p, n, kappa, k, verbose=False)
        brute, cnt = brute_check(p, n, kappa, k)
        err = abs(formula['ER_Sol']-brute)
        print(f"  p={p} n={n} kappa={kappa} k={k}: formula E[R_k|Sol]="
              f"{formula['ER_Sol']:.6f}  brute={brute:.6f}  |Sol|={cnt}  "
              f"err={err:.2e}  {'OK' if err<1e-6 else 'MISMATCH'}")

    print()
    print("="*96)
    print("PART C/G  forced-Gauss bound + delta_N + census-abs vs signed  (n=32,64)")
    print("="*96)
    res = []
    for (p, n, kappa, k) in [(1153, 32, 4, 1), (1153, 32, 4, 2), (1153, 32, 6, 2),
                             (4289, 64, 4, 1), (4289, 64, 6, 2)]:
        res.append(run_full(p, n, kappa, k))

    print()
    print("="*96)
    print("PART D  census sub-claim ('O(1) bad mixed factors per term') is FALSE")
    print("="*96)
    demo_D(1153, 32, 2)

    print()
    print("="*96)
    print("PART E/F  theta0' scaling, census identity, E+(mu_n), global 4th moment")
    print("="*96)
    print(f"  {'n':>4} {'p':>7} {'E+/n^2':>8} {'ident_err':>11} "
          f"{'glob/(p^2 2n^2)':>16} {'maxmix':>8} {'theta0=maxGhat/h':>16} "
          f"{'Bavg(.35)':>10} {'Bavg(.5)':>9}")
    for (n, p) in [(8, 73), (16, 257), (32, 1153), (64, 4289),
                   (128, 17921), (256, 65537)]:
        cf = census_facts(p, n)
        print(f"  {n:>4} {p:>7} {cf['Eplus_over_n2']:>8.3f} "
              f"{cf['ident_err']:>11.2e} {cf['glob_over_p2_2n2']:>16.4f} "
              f"{cf['maxmix']:>8.3f} {cf['theta0p']:>16.4f} "
              f"{cf['Bavg_035']:>10.2f} {cf['Bavg_050']:>9.2f}")
    print()
    print("  NOTE: MRSS unconditional upper bound is E+(mu_n) << n^{49/20}=n^2.45,")
    print("  i.e. only E+/n^2 <= C*n^{0.45}. The measured O(n^2) (col E+/n^2 ~ const)")
    print("  is the CONJECTURE the census's 'O(1) bad per row' silently needs.")


if __name__ == "__main__":
    main()
