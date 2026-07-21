#!/usr/bin/env python3
"""Density-aware Stepanov probe for the collision conic.

Standard two-variable Stepanov (Makarychev–Vyugin §3 / HBK) builds
    Ψ(x,y) = Φ(x, x^t, y^t),   t = |μ_s| = s,
with coefficient box deg_x < A, deg_y < B, deg_z < C, and needs the
coprimality constraint n·A·B ≤ t (their Lemma 3) to guarantee P ∤ Ψ.
That constraint locks the Bézout optimisation at N ≤ C s^{2/3}.

Density-aware question: for the fixed disc-(−3) collision conic
    P = x² + x y + y² − u(x+y) + v,
can one take A·B > t (violating Lemma 3) and still find a nonzero Ψ in
the evaluation-kernel on μ_s² ∩ C with P ∤ Ψ, giving a Bézout bound
below s^{2/3} on small instances?

This script:
  (1) density ladder: max N vs s^{2/3} vs s²/p;
  (2) analytic ledger: O(1)-Bézout requires AB ≫ t, forbidden by Lemma 3;
  (3) linear-algebra probe: kernel of the eval map on subgroup points, for
      AB ≤ t (control) and AB > t (beyond Lemma 3); count coprime vanishers.
"""

from __future__ import annotations

import itertools
from collections import Counter


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    q = 3
    while q * q <= n:
        if n % q == 0:
            return False
        q += 2
    return True


def primroot(p: int) -> int:
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(f"no primitive root for {p}")


def mu(p: int, s: int) -> list[int]:
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = (x * h) % p
    return sorted(set(out))


def maxN_and_witness(p: int, s: int):
    a = mu(p, s)
    XY = [((r + rp) % p, (r * r + r * rp + rp * rp) % p) for r in a for rp in a]
    best_n, best_u, best_v = 0, 0, 0
    for u in range(p):
        # mode of (Y − uX); conic is Y − uX + v = 0 ⇒ v ≡ −mode
        cnt = Counter((Y - u * X) % p for X, Y in XY)
        mode, n = cnt.most_common(1)[0]
        v = (-mode) % p
        if n > best_n:
            best_n, best_u, best_v = n, u, v
    return best_n, best_u, best_v, a


def conic_points(p: int, a: list[int], u: int, v: int):
    return [
        (r, rp)
        for r in a
        for rp in a
        if (r * r + r * rp + rp * rp - u * (r + rp) + v) % p == 0
    ]


# ---- bivariate polynomials over F_p as dict (i,j) -> coeff ----

def poly_add(f, g, p):
    out = dict(f)
    for k, c in g.items():
        out[k] = (out.get(k, 0) + c) % p
        if out[k] == 0:
            del out[k]
    return out


def poly_scale(f, s, p):
    if s % p == 0:
        return {}
    return {k: (c * s) % p for k, c in f.items()}


def poly_mul(f, g, p):
    out = {}
    for (i, j), a in f.items():
        for (k, l), b in g.items():
            key = (i + k, j + l)
            out[key] = (out.get(key, 0) + a * b) % p
            if out[key] == 0:
                del out[key]
    return out


def poly_sub(f, g, p):
    return poly_add(f, poly_scale(g, p - 1, p), p)


def eval_poly(f, x, y, p):
    s = 0
    for (i, j), c in f.items():
        s = (s + c * pow(x, i, p) * pow(y, j, p)) % p
    return s


def deg_y(f):
    return max((j for (_, j) in f), default=-1)


def leading_y_coeffs(f, p):
    dy = deg_y(f)
    if dy < 0:
        return {}
    return {i: c for (i, j), c in f.items() if j == dy}


def poly_divmod_y(f, g, p):
    g = {k: v for k, v in g.items() if v % p}
    f = {k: v for k, v in f.items() if v % p}
    if not g:
        raise ZeroDivisionError
    dy_g = deg_y(g)
    lc_g = leading_y_coeffs(g, p)
    if list(lc_g.keys()) != [0]:
        raise ValueError("expected monic-in-y with F_p leading coeff")
    inv_lc = pow(lc_g[0], p - 2, p)
    q, r = {}, dict(f)
    while r and deg_y(r) >= dy_g:
        dy_r = deg_y(r)
        for ix, c in leading_y_coeffs(r, p).items():
            mult = (c * inv_lc) % p
            term = {(ix, dy_r - dy_g): mult}
            q = poly_add(q, term, p)
            r = poly_sub(r, poly_mul(term, g, p), p)
    return q, r


def poly_divides_conic(f, P, p):
    """True iff P divides f in F_p[x,y] (P monic deg_y=2): remainder = 0."""
    _, r = poly_divmod_y(f, P, p)
    return not r


def make_P(u, v, p):
    f = {(2, 0): 1, (1, 1): 1, (0, 2): 1,
         (1, 0): (-u) % p, (0, 1): (-u) % p, (0, 0): v % p}
    return {k: c % p for k, c in f.items() if c % p}


def specialize_Psi(lambdas, A, B, C, t, p):
    Psi = {}
    for a, b, c in itertools.product(range(A), range(B), range(C)):
        coeff = lambdas.get((a, b, c), 0) % p
        if coeff == 0:
            continue
        key = (a + b * t, c * t)
        Psi[key] = (Psi.get(key, 0) + coeff) % p
        if Psi[key] == 0:
            del Psi[key]
    return Psi


def fp_kernel_basis(M, p, max_free=8):
    """M: list of rows (evals). Return list of kernel vectors (as lists)."""
    rows, cols = len(M), len(M[0]) if M else 0
    mat = [list(row) for row in M]
    pivots = [-1] * cols
    row = 0
    for col in range(cols):
        pivot = None
        for r in range(row, rows):
            if int(mat[r][col]) % p != 0:
                pivot = r
                break
        if pivot is None:
            continue
        mat[row], mat[pivot] = mat[pivot], mat[row]
        inv = pow(int(mat[row][col]) % p, p - 2, p)
        mat[row] = [(int(v) * inv) % p for v in mat[row]]
        for r in range(rows):
            if r == row:
                continue
            factor = int(mat[r][col]) % p
            if factor:
                mat[r] = [(int(mat[r][c]) - factor * int(mat[row][c])) % p
                          for c in range(cols)]
        pivots[col] = row
        row += 1
        if row == rows:
            break
    rank = sum(1 for pv in pivots if pv >= 0)
    free = [c for c in range(cols) if pivots[c] < 0]
    basis = []
    for fcol in free[:max_free]:
        vec = [0] * cols
        vec[fcol] = 1
        for c in range(cols):
            if pivots[c] >= 0:
                vec[c] = (-int(mat[pivots[c]][fcol])) % p
        basis.append(vec)
    return rank, basis


def curve_jet_rows(x, y, keys, t, u, v, p, D):
    """Rows for jets of order 0..D-1 of monomials x^{a+bt} y^{ct} along C_{u,v}.

    Uses numerical Faà-di-Bruno / recurrence with y' = −P_x/P_y, and higher
    y^{(k)} from differentiating P(x,y(x))=0. Singular points (P_y=0) get
    only the order-0 row (safe skip of higher jets).
    """
    # P = x² + xy + y² − u(x+y) + v
    # P_x = 2x + y − u,  P_y = x + 2y − u
    Px = (2 * x + y - u) % p
    Py = (x + 2 * y - u) % p
    rows = []

    # Precompute powers
    def mono_val(a, b, c):
        return (pow(x, a + b * t, p) * pow(y, c * t, p)) % p

    # order 0
    rows.append([mono_val(a, b, c) for a, b, c in keys])

    if D <= 1 or Py % p == 0:
        # pad with zeros for missing jets so column count is consistent? 
        # Better: only return available rows; caller stacks variable jet depth.
        return rows

    inv_Py = pow(Py % p, p - 2, p)
    yp = (-Px * inv_Py) % p  # y'

    # For higher derivatives of y: differentiate P_x + P_y y' = 0 repeatedly.
    # P_xx=2, P_xy=1, P_yy=2 (constants). 
    # d/dx(P_x + P_y y') = P_xx + P_xy y' + (P_yx + P_yy y') y' + P_y y'' = 0
    # ⇒ 2 + yp + (1 + 2 yp) yp + Py y'' = 0
    # ⇒ y'' = −(2 + yp + yp + 2 yp²)/Py = −(2 + 2 yp + 2 yp²)/Py
    ypp = (-(2 + 2 * yp + 2 * yp * yp) % p) * inv_Py % p

    # Derivative of f = x^α y^β along the curve:
    # We compute jets of each monomial via (log-derivative) recurrence for
    # low D only (D ≤ 3 here).
    def jet_mono(alpha, beta, max_ord):
        """Return [f, f', f'', ...] at (x,y) along the curve, length max_ord."""
        if alpha < 0 or beta < 0:
            return [0] * max_ord
        # f0
        f0 = (pow(x, alpha, p) * pow(y, beta, p)) % p
        out = [f0]
        if max_ord == 1:
            return out
        # f' = α x^{α-1} y^β + β x^α y^{β-1} y'
        t1 = (alpha * pow(x, alpha - 1, p) * pow(y, beta, p)) % p if alpha >= 1 else 0
        t2 = (beta * pow(x, alpha, p) * pow(y, beta - 1, p) * yp) % p if beta >= 1 else 0
        f1 = (t1 + t2) % p
        out.append(f1)
        if max_ord == 2:
            return out
        # f'' from differentiating f' (product rule, using y'', yp)
        # f' = α x^{α-1} y^β + β x^α y^{β-1} yp
        # d/dx first term: α(α-1)x^{α-2}y^β + α x^{α-1} β y^{β-1} yp
        # d/dx second: β[α x^{α-1} y^{β-1} yp + x^α (β-1)y^{β-2} yp² + x^α y^{β-1} ypp]
        term = 0
        if alpha >= 2:
            term = (term + alpha * (alpha - 1) * pow(x, alpha - 2, p) * pow(y, beta, p)) % p
        if alpha >= 1 and beta >= 1:
            term = (term + alpha * beta * pow(x, alpha - 1, p) * pow(y, beta - 1, p) * yp) % p
        if beta >= 1 and alpha >= 1:
            term = (term + beta * alpha * pow(x, alpha - 1, p) * pow(y, beta - 1, p) * yp) % p
        if beta >= 2:
            term = (term + beta * (beta - 1) * pow(x, alpha, p) * pow(y, beta - 2, p)
                    * yp * yp) % p
        if beta >= 1:
            term = (term + beta * pow(x, alpha, p) * pow(y, beta - 1, p) * ypp) % p
        out.append(term % p)
        return out

    # Build jet rows 1..D-1
    jets = [jet_mono(a + b * t, c * t, D) for a, b, c in keys]
    for ord_k in range(1, D):
        rows.append([jets[j][ord_k] for j in range(len(keys))])
    return rows


def kernel_probe_jets(p, s, u, v, pts, A, B, C, D, label):
    """Eval + jet kernel of order D; Bézout prediction deg/D vs s^{2/3}."""
    Ppoly = make_P(u, v, p)
    t = s
    keys = list(itertools.product(range(A), range(B), range(C)))
    ncoeff = len(keys)
    M = []
    for x, y in pts:
        M.extend(curve_jet_rows(x, y, keys, t, u, v, p, D))
    rank, basis = fp_kernel_basis(M, p, max_free=12)
    coprime = 0
    best_bez = None
    deg_bound = A - 1 + (B - 1) * t + (C - 1) * t
    for vec in basis:
        lambdas = {keys[j]: vec[j] for j in range(ncoeff) if vec[j]}
        if not lambdas:
            continue
        Psi = specialize_Psi(lambdas, A, B, C, t, p)
        if not Psi:
            continue
        # verify order-0 vanishing (jets verified by matrix)
        if not all(eval_poly(Psi, x, y, p) == 0 for x, y in pts):
            continue
        if poly_divides_conic(Psi, Ppoly, p):
            continue
        coprime += 1
        # Bézout: N ≤ #sing + deg(Ψ) deg(P) / D
        bez = 4 + (deg_bound * 2) / max(D, 1)  # (m+n)^2=4 for m=n=1 soft
        if best_bez is None or bez < best_bez:
            best_bez = bez
    return {
        "label": label,
        "A": A, "B": B, "C": C, "D": D, "AB": A * B, "t": t,
        "ncoeff": ncoeff, "nrows": len(M),
        "rank": rank, "nullity": ncoeff - rank,
        "kern_coprime": coprime,
        "deg_bound": deg_bound,
        "best_bezout": best_bez,
        "s_2_3": s ** (2.0 / 3),
        "pred_bez_if_exists": 4 + (deg_bound * 2) / max(D, 1),
    }


def density_ladder():
    print("=== density ladder: maxN vs s^{2/3} vs s²/p ===")
    print(f"{'p':>6}{'s':>5}{'ρ':>6}{'maxN':>6}{'s^2/p':>8}{'s^{2/3}':>8}"
          f"{'N/s2p':>8}{'N/s23':>8}")
    trials = [
        (101, 10), (101, 20), (101, 50),
        (257, 16), (257, 32), (257, 64),
        (401, 20), (401, 40), (401, 80),
        (677, 26), (677, 52),
        (1601, 40), (2689, 64),
    ]
    for p, s in trials:
        if not is_prime(p) or (p - 1) % s:
            continue
        N, _, _, _ = maxN_and_witness(p, s)
        rho = s / (p ** 0.5)
        s2p = s * s / p
        s23 = s ** (2 / 3)
        print(f"{p:>6}{s:>5}{rho:>6.2f}{N:>6}{s2p:>8.2f}{s23:>8.2f}"
              f"{N / max(s2p, 1e-9):>8.2f}{N / s23:>8.3f}")


def ledger_obstruction():
    print("\n=== ledger obstruction (analytic) ===")
    print("Want Bézout N ≤ K·(s^2/p) at prize s~√p ⇒ N=O(1)")
    print("⇒ need D ≳ A+(B+C)t  (degree / D = O(1))")
    print("Existence (Lem 4): #λ = ABC ≳ Σ_k #cond(R_k) ≍ D·A + D²  (m=n=1)")
    print("Coprimality (Lem 3): AB ≤ t")
    print("Under AB ≤ t: max ABC = t·C. Set B=1, A≤t, C free.")
    print("  D ≳ A + (1+C)t ≤ (2+C)t")
    print("  need t·C ≳ D² ≳ (2+C)² t²  ⇒  C/t ≳ (2+C)²  impossible for t>1.")
    print("Hence NO Lemma-3-compliant parameters give Bézout O(1) at prize.")
    print("CZ writes max(C s^{2/3}, C' s^2/p); Stepanov supplies only the")
    print("first term; Lemma 3 blocks pushing parameters to the second.")


def lemma3_probe():
    print("\n=== Lemma-3 barrier probe (jets, AB>t, chase Bézout < s^{2/3}) ===")
    trials = [(101, 10), (101, 20), (257, 16), (401, 20)]
    for p, s in trials:
        if not is_prime(p) or (p - 1) % s:
            continue
        N, u, v, a = maxN_and_witness(p, s)
        pts = conic_points(p, a, u, v)
        if len(pts) != N:
            print(f"p={p} s={s}: pts {len(pts)} != maxN {N} (skip)")
            continue
        print(f"\np={p} s={s} maxN={N} (u,v)=({u},{v})  "
              f"s^{{2/3}}={s**(2/3):.2f}  s^2/p={s*s/p:.2f}")

        # Control near 2/3-optimum, D ~ s^{1/3}
        A_c = max(1, int(round(s ** (2 / 3))))
        B_c = max(1, int(round(s ** (1 / 3))))
        while A_c * B_c > s and A_c > 1:
            A_c -= 1
        D_c = max(1, B_c)

        # Beyond Lemma 3: pick D so pred_bez < s^{2/3}
        # deg ≈ A+(B+C-2)s; want 2 deg/D < s^{2/3} ⇒ D > 2 deg / s^{2/3}
        probes_spec = [
            (A_c, B_c, B_c, D_c, "control AB<=t"),
            (s + 1, 2, 2, 1, "beyond AB>t D=1"),
        ]
        # For beyond: try D large enough that predicted Bézout beats s^{2/3}
        A_b, B_b, C_b = s + 1, 3, 3
        deg_b = A_b - 1 + (B_b - 1) * s + (C_b - 1) * s
        D_need = max(2, int((2 * deg_b) / (s ** (2 / 3))) + 1)
        # Cap D at 3 (jet formula supports ≤3); record whether we'd need more
        D_try = min(3, D_need)
        probes_spec.append((A_b, B_b, C_b, D_try,
                            f"beyond AB>t D={D_try} (need D>={D_need} for <s^{{2/3}})"))

        for A, B, C, D, lab in probes_spec:
            r = kernel_probe_jets(p, s, u, v, pts, A, B, C, D, lab)
            bez = r["best_bezout"]
            bez_s = f"{bez:.1f}" if bez is not None else "none"
            pred = r["pred_bez_if_exists"]
            gain = ""
            if bez is not None and bez < r["s_2_3"]:
                gain = "  *** BELOW s^{2/3} ***"
            print(f"  [{r['label']}] A,B,C,D={r['A']},{r['B']},{r['C']},{r['D']} "
                  f"AB={r['AB']} nλ={r['ncoeff']} nrows={r['nrows']} "
                  f"rank={r['rank']} null={r['nullity']} coprime={r['kern_coprime']} "
                  f"pred_bez={pred:.1f} got_bez={bez_s} "
                  f"vs s^{{2/3}}={r['s_2_3']:.1f}{gain}")


def asymptotic_window():
    """Does AB>t ever clear the coefficient budget for Bézout < s^{2/3}?"""
    print("\n=== asymptotic window for AB>t gain (ledger only) ===")
    print(f"{'s':>8}{'k=B=C':>8}{'ABC':>12}{'D_need':>8}{'D*A':>12}{'D^2+DA':>12}{'OK?':>6}")
    for s in [10, 100, 1000, 10000, 1_000_000]:
        for k in (2, 3, 4):
            A = s + 1
            ABC = A * k * k
            deg = A - 1 + 2 * (k - 1) * s
            D_need = int(2 * deg / (s ** (2 / 3))) + 1
            dA = D_need * A
            budget = D_need ** 2 + dA
            ok = "yes" if ABC >= budget else "no"
            print(f"{s:>8}{k:>8}{ABC:>12}{D_need:>8}{dA:>12}{budget:>12}{ok:>6}")
    print("Never OK: D_need ~ s^{1/3} and A ~ s give D·A ~ s^{4/3} ≫ ABC ~ s.")
    print("Crossing Lemma 3 with A~s does NOT unlock a sub-2/3 Bézout;")
    print("the D·A term dominates. (O(1)=s^2/p is even further out of reach.)")

if __name__ == "__main__":
    density_ladder()
    ledger_obstruction()
    asymptotic_window()
    lemma3_probe()
    print("\nDone. See notes/targetE_conic_density_aware.md for the write-up.")
