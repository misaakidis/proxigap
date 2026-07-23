#!/usr/bin/env python3
"""descent_e2_validation.py -- numeric backbone for notes/descent_e2_dial_attempt.md
(2026-07-23, Track-A). Tests whether the FRI fold sector can be moved into the
degree-stratified [THM] sector via the e2-dial degree/proximity descent.

The degree-stratified cluster [THM] (cluster_count_covered_cells_degree_stratified.md
Sec 2.3) is unconditional for a generator line {f1 + gamma*f2} only when
deg f2 = d2 < t (LOW-DEGREE sector). The deployed FRI fold line has
f1 = r_e, f2 = r_o = the EVEN/ODD decimation of the committed parent word r.

Claims tested (all exact over F_p, stdlib only):

  C1  deg(r_o) is LOW (< k/2) only when the parent r is itself a codeword;
      for any parent carrying an error (the FRI adversary's freedom is a
      delta*-far error = a CONSTANT FRACTION >= delta*n, NOT sparse),
      deg(r_o) ~ n/2 >> t.  => the fold generator is HIGH-DEGREE structurally.
      Mechanism: ANY nonzero non-antipodal error has a FULL-DEGREE interpolant,
      at ANY weight (this is weight-independent -- not a low-weight phenomenon).
      Low-degree and low-weight are the TWO dual [THM] escape sectors (m/w
      duality); the worst-case fold error is high in BOTH (see C3 + note Sec 2.5).

  C2  The fold-peel identity:  Fold_g(c+e) = Fold_g(c) + (e_e + g*e_o),
      with Fold_g(c) a CHILD codeword and (e_e + g*e_o) the folded error,
      wt(folded error) <= wt(e).  Hence the residual fold line has generator
      e_o = odd part of the error, and deg(e_o) ~ n/2.

  C3  r_o = c_o + e_o is a NEAR-CODEWORD of the child code (agrees with c_o in
      C_{i+1} off supp(e_o)), so the near-codeword [THM] carve-out APPLIES -- but
      the odd-error weight wt(e_o)/n ~ 2*delta* is a CONSTANT FRACTION (measured
      0.44-0.50), so the carve-out is VACUOUS: its cost-0 radius delta*+wt(e_o)/n
      ~ 3*delta* exceeds the RS covering radius 1-rho, no word satisfies it (note
      Sec 2.5).  r_o is thus high in BOTH coordinates: near-codeword (weight) AND
      full-degree.  [Recursing on the "close" branch instead = the fold-tower
      list descent, closed NEGATIVELY in fold_descent_contraction.md, loses
      log n per rung.]

  C4  Self-averaging fingerprint (small covered cell): the bad-gamma fraction
      (fold of a FAR parent landing delta*-close to the child code) is
      O(n)/|F| IN-PHASE vs alive at p=97 -- measured-small but only because the
      augmented-RS bound is VACUOUS (d2 = deg(r_o) >= t); i.e. self-averaging,
      not the [THM] sector.

Run: python3 experiments/descent_e2_validation.py
"""

import random
from math import comb

random.seed(20260723)


# ----------------------------- F_p toolkit --------------------------------
def mu_generator(p, n):
    """Return g of exact multiplicative order n in F_p (n | p-1)."""
    assert (p - 1) % n == 0
    cof = (p - 1) // n
    for a in range(2, p):
        g = pow(a, cof, p)
        # order divides n; check exact
        if all(pow(g, n // q, p) != 1 for q in prime_factors(n)):
            return g
    raise RuntimeError("no generator")


def prime_factors(n):
    fs, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d)
            n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return fs


def inv(x, p):
    return pow(x % p, -1, p)


def domain(g, N, p):
    """[g^0, g^1, ..., g^{N-1}]."""
    out, cur = [], 1
    for _ in range(N):
        out.append(cur)
        cur = (cur * g) % p
    return out


def poly_eval_on_domain(coeffs, dom, p):
    return [sum((c * pow(x, j, p)) for j, c in enumerate(coeffs)) % p for x in dom]


def interp_degree(vals, g, N, p):
    """Degree of the interpolant of `vals` on mu_N=<g>, via inverse DFT:
       a_j = N^{-1} * sum_i vals_i * g^{-i j}.  Returns max j with a_j != 0."""
    Ninv = inv(N, p)
    ginv = inv(g, p)
    deg = -1
    for j in range(N):
        # a_j = Ninv * sum_i vals[i] * (ginv^j)^i
        wj = pow(ginv, j, p)
        s, wpow = 0, 1
        for i in range(N):
            s = (s + vals[i] * wpow) % p
            wpow = (wpow * wj) % p
        aj = (Ninv * s) % p
        if aj != 0:
            deg = j
    return deg


def fold_decompose(fvals, g, n, p):
    """Given f on mu_n (indexed by s: f(g^s)), return (f_e, f_o) value-lists on
       mu_{n/2}=<g^2>, indexed by child index s'=0..n/2-1 with X=g^{2 s'}.
       f_e(X) = (f(y)+f(-y))/2 ; f_o(X) = (f(y)-f(-y))/(2 y), y=g^{s'}, -y=g^{s'+n/2}."""
    N2 = n // 2
    inv2 = inv(2, p)
    fe, fo = [], []
    for sp in range(N2):
        y = pow(g, sp, p)
        yneg_idx = (sp + N2) % n
        fy = fvals[sp]
        fyn = fvals[yneg_idx]
        fe.append(((fy + fyn) * inv2) % p)
        fo.append(((fy - fyn) * inv2 % p) * inv(y, p) % p)
    return fe, fo


def fold_gamma(fvals, g, n, p, gamma):
    """Fold_gamma(f)(X) = f_e(X) + gamma*f_o(X) on mu_{n/2}."""
    fe, fo = fold_decompose(fvals, g, n, p)
    return [(fe[i] + gamma * fo[i]) % p for i in range(n // 2)]


def hamming(a, b, p):
    return sum(1 for x, y in zip(a, b) if (x - y) % p != 0)


def dist_to_RS(vals, g2, N2, k2, p, tries=400):
    """Approximate min distance of `vals` on mu_{N2} to RS[.,k2] by random
       k2-subset interpolation (upper bound on distance; exact for small)."""
    dom = domain(g2, N2, p)
    best = N2
    idxs = list(range(N2))
    # deterministic-ish: also include the trivial all-agreement guess via
    # low-degree LS is overkill; random k2-subsets give a good UB.
    for _ in range(tries):
        S = random.sample(idxs, k2)
        # Lagrange interpolate through {(dom[i], vals[i]) : i in S}, eval on all
        coeffs_ok = True
        # eval interpolant at all points via Lagrange in O(N2*k2)
        agree = 0
        for t in range(N2):
            xt = dom[t]
            # Lagrange value
            num_val = 0
            for a in S:
                xa = dom[a]
                term = vals[a]
                den = 1
                for b in S:
                    if b == a:
                        continue
                    xb = dom[b]
                    term = (term * (xt - xb)) % p
                    den = (den * (xa - xb)) % p
                num_val = (num_val + term * inv(den, p)) % p
            if (num_val - vals[t]) % p == 0:
                agree += 1
        d = N2 - agree
        if d < best:
            best = d
        if best == 0:
            break
    return best


# ----------------------------- experiments --------------------------------
def C1_C2_C3(p, n, k, delta_star):
    g = mu_generator(p, n)
    g2 = pow(g, 2, p)
    N2 = n // 2
    k2 = max(1, k // 2)
    dom_n = domain(g, n, p)
    t = None  # excess; report vs n
    # (a) pure codeword parent
    ccoef = [random.randrange(p) for _ in range(k)]
    c = poly_eval_on_domain(ccoef, dom_n, p)
    ce, co = fold_decompose(c, g, n, p)
    deg_co = interp_degree(co, g2, N2, p)
    # (b) codeword + delta*-far error (constant fraction, NOT sparse)
    w_err = max(1, int(round(delta_star * n)))
    err_pos = random.sample(range(n), w_err)
    e = [0] * n
    for pos in err_pos:
        e[pos] = random.randrange(1, p)
    r = [(c[i] + e[i]) % p for i in range(n)]
    re_, ro = fold_decompose(r, g, n, p)
    ee, eo = fold_decompose(e, g, n, p)
    deg_ro = interp_degree(ro, g2, N2, p)
    deg_eo = interp_degree(eo, g2, N2, p)
    # (c) generic far word
    far = [random.randrange(p) for _ in range(n)]
    fe_, fo = fold_decompose(far, g, n, p)
    deg_fo = interp_degree(fo, g2, N2, p)
    # C2: peel identity Fold_g(r) = Fold_g(c) + (ee + g*eo)  at a random gamma
    gam = random.randrange(p)
    lhs = fold_gamma(r, g, n, p, gam)
    fc = fold_gamma(c, g, n, p, gam)             # child codeword
    folded_err = [(ee[i] + gam * eo[i]) % p for i in range(N2)]
    rhs = [(fc[i] + folded_err[i]) % p for i in range(N2)]
    peel_ok = (lhs == rhs)
    deg_fc = interp_degree(fc, g2, N2, p)         # should be < k2 (child codeword)
    wt_folded = sum(1 for v in folded_err if v != 0)
    # C3: r_o distance to child code -- EXACT certified bound via the witness c_o.
    # r_o = c_o + e_o with c_o in RS[.,k2] (child codeword), so
    # dist(r_o, child) <= hamming(r_o, c_o) = wt(e_o) <= w_err = delta*·n = 2 delta*·N2.
    wt_eo = sum(1 for v in eo if v != 0)
    dist_ro_certified = hamming(ro, co, p)        # = wt(e_o), exact witness c_o
    rel_child = dist_ro_certified / N2            # <= 2 delta* asymptotically
    return dict(n=n, k=k, k2=k2, p=p, w_err=w_err,
                deg_co=deg_co, deg_ro=deg_ro, deg_eo=deg_eo, deg_fo=deg_fo,
                deg_fc=deg_fc, N2=N2, peel_ok=peel_ok, wt_folded=wt_folded,
                wt_e=w_err, wt_eo=wt_eo, dist_ro=dist_ro_certified,
                rel_child=rel_child)


def C4_self_averaging(n, k, delta_star, p_inphase, p_ctrl):
    """Bad-gamma fraction: over all gamma in F_p, is Fold_gamma(far) delta*-close
       to child RS[.,k2]?  in-phase (large covered p) vs control p=97."""
    out = {}
    for tag, p in (("in-phase", p_inphase), ("control", p_ctrl)):
        g = mu_generator(p, n)
        g2 = pow(g, 2, p)
        N2 = n // 2
        k2 = max(1, k // 2)
        dom_n = domain(g, n, p)
        # a FAR parent: codeword + heavy error (so its fold generator is high-deg)
        ccoef = [random.randrange(p) for _ in range(k)]
        c = poly_eval_on_domain(ccoef, dom_n, p)
        w_err = max(2, int(round((delta_star + 0.15) * n)))  # genuinely far
        e = [0] * n
        for pos in random.sample(range(n), w_err):
            e[pos] = random.randrange(1, p)
        r = [(c[i] + e[i]) % p for i in range(n)]
        _, ro = fold_decompose(r, g, n, p)
        d2 = interp_degree(ro, g2, N2, p)
        thr = int((delta_star) * N2)          # child radius (points)
        close_target = N2 - thr               # need agreement >= this
        bad = 0
        sample_gammas = range(p) if p < 400 else random.sample(range(p), 400)
        ng = 0
        for gam in sample_gammas:
            ng += 1
            fg = fold_gamma(r, g, n, p, gam)
            dmin = dist_to_RS(fg, g2, N2, k2, p, tries=60)
            if dmin <= thr:
                bad += 1
        t_child = (N2 - k2)                    # for reference
        out[tag] = dict(p=p, d2=d2, t_deg_thr=k2, bad=bad, ntested=ng,
                        frac=bad / ng, N2=N2, k2=k2, thr=thr,
                        vacuous=(d2 >= (N2 - k2)))  # d2 >= t => 2.3 vacuous
    return out


def main():
    print("=" * 82)
    print("C1/C2/C3  fold generator degree, peel identity, near-codeword proximity")
    print("  t (deg threshold for the low-degree [THM] sector) ~ child dim k2 = k/2;")
    print("  claim: deg(r_o) LOW only for a pure codeword parent; HIGH once ANY")
    print("  error is present (full-degree interpolant, weight-independent).")
    print("=" * 82)
    for (p, n, k) in [(193, 16, 4), (193, 32, 8), (193, 64, 16), (769, 64, 16)]:
        delta_star = 0.30
        r = C1_C2_C3(p, n, k, delta_star)
        print(f"\n n={n} k={k} (k2={r['k2']}) p={p}  err weight={r['w_err']} "
              f"(delta*={delta_star})  child N2={r['N2']}")
        print(f"   deg(c_o)  [codeword parent]      = {r['deg_co']:>3}   "
              f"(< k2={r['k2']} ? {'YES' if r['deg_co'] < r['k2'] else 'NO'})")
        print(f"   deg(r_o)  [codeword+error parent]= {r['deg_ro']:>3}   "
              f"(>= k2 -> HIGH-deg sector ? {'YES' if r['deg_ro'] >= r['k2'] else 'no'})")
        print(f"   deg(e_o)  [odd part of error]    = {r['deg_eo']:>3}   "
              f"(~ N2-1={r['N2']-1}: any non-antipodal error -> full degree)")
        print(f"   deg(far_o)[generic far parent]   = {r['deg_fo']:>3}")
        print(f"   deg(Fold_g(c)) [child codeword]  = {r['deg_fc']:>3}   "
              f"(< k2 ? {'YES' if r['deg_fc'] < r['k2'] else 'NO'})")
        print(f"   C2 peel identity Fold(c+e)=Fold(c)+(e_e+g e_o): "
              f"{'HOLDS' if r['peel_ok'] else 'FAILS'};  "
              f"wt(folded err)={r['wt_folded']} <= wt(e)={r['wt_e']} ? "
              f"{'YES' if r['wt_folded'] <= r['wt_e'] else 'NO'}")
        print(f"   C3 dist(r_o, child) = hamming(r_o, c_o) = {r['dist_ro']} "
              f"(= wt(e_o)={r['wt_eo']}); rel = {r['rel_child']:.3f} ~ 2*delta*="
              f"{2*delta_star:.2f} ? {'YES' if r['rel_child'] <= 2*delta_star + 1e-9 else 'NO'}"
              f"  (near-codeword sector APPLIES but VACUOUS: 3*delta* > 1-rho; note 2.5)")
    print()
    print("=" * 82)
    print("C4  self-averaging fingerprint (bad-gamma fraction), n=16 covered cell")
    print("  FAR parent; fold landing delta*-close to child code, over gamma.")
    print("  in-phase should be small (O(n)/|F|) but only because deg(r_o) >= t")
    print("  makes the augmented-RS [THM] bound VACUOUS (self-averaging, not THM).")
    print("=" * 82)
    res = C4_self_averaging(16, 4, 0.30, p_inphase=10337, p_ctrl=97)
    for tag, d in res.items():
        print(f"  {tag:<9} p={d['p']:<6} deg(r_o)={d['d2']:>2} "
              f"(deg-thr k2={d['t_deg_thr']}, child t={d['N2']-d['k2']}): "
              f"bad/{d['ntested']}={d['bad']} frac={d['frac']:.4f}  "
              f"aug-RS [THM] bound {'VACUOUS' if d['vacuous'] else 'applies'}")
    print()
    print("  Reading: the load-bearing fact is deg(r_o) >= child t at EVERY cell,")
    print("  so the low-degree [THM] (Sec 2.3) is VACUOUS for the fold line. At n=16")
    print("  the bad-fraction is 0 for both p (cell too small to separate in-phase")
    print("  from control); the self-averaging in-phase/control CONTRAST itself was")
    print("  measured at deployment-relevant cells in cluster_count...md Sec 5")
    print("  (MCAbad=16 in-phase vs 17 control) -- reproduced there, not re-fought here.")

    print()
    print("=" * 82)
    print("C5  robustness: the adversary cannot escape by LOWERING deg(e_o)")
    print("  an ANTIPODALLY-SYMMETRIC error (e(y)=e(-y)) has e_o == 0 identically")
    print("  -> the fold line is SCALAR/degenerate = an unconditional carve-out [THM].")
    print("  So high deg(e_o) is the genuine dividing line, not an artefact.")
    print("=" * 82)
    p, n, k = 193, 32, 8
    g = mu_generator(p, n)
    g2 = pow(g, 2, p)
    N2 = n // 2
    # antipodally symmetric error: set e(g^s) = e(g^{s+N2})
    e_sym = [0] * n
    for s in range(N2):
        val = random.randrange(1, p) if random.random() < 0.4 else 0
        e_sym[s] = val
        e_sym[s + N2] = val
    _, eo_sym = fold_decompose(e_sym, g, n, p)
    deg_eo_sym = interp_degree(eo_sym, g2, N2, p)
    allzero = all(v == 0 for v in eo_sym)
    # generic (non-symmetric) error for contrast
    e_gen = [0] * n
    for pos in random.sample(range(n), 10):
        e_gen[pos] = random.randrange(1, p)
    _, eo_gen = fold_decompose(e_gen, g, n, p)
    deg_eo_gen = interp_degree(eo_gen, g2, N2, p)
    print(f"  antipodally-symmetric error: e_o == 0 ? {'YES' if allzero else 'NO'}"
          f"  (deg(e_o)={deg_eo_sym}) -> SCALAR carve-out sector")
    print(f"  generic (non-antipodal) error: deg(e_o)={deg_eo_gen} (~N2-1={N2-1}) "
          f"-> HIGH-deg (weight then decides: high wt = obstruction, note 2.5)")
    print("  => the fold adversary faces a DICHOTOMY: e_o high-degree (self-averaging")
    print("     obstruction) OR e_o ~ 0 (scalar carve-out, already [THM]). No escape")
    print("     into the low-degree [THM] sector with a genuine (non-degenerate) error.")


if __name__ == "__main__":
    main()
