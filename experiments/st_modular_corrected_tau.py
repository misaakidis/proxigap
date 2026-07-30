#!/usr/bin/env python3
"""CORRECTED-tau S/T MODULAR RE-RUN (task #128, item 1).

DEEP.md's quantum-gravity section declared the S/T modular relations its one
falsifiable output.  The original harness (experiments/st_modular_relations.py)
tested the quadratic generator

    T_quad = diag(zeta_n^{j^2})          <-- the SQUARE of the Weil phase

which the Metaplectic audit identified as a tau^2 error: the finite Weil (Segal-
Shale-Weil) representation's twist generator is

    T_Weil = diag(zeta_{2n}^{j^2})       <-- half the phase, a 2n-th root

and (T_Weil)^2 = T_quad.  The corrected re-run was queued and buried.  This is
it, run in the RIGHT ring.

WHAT IS TESTED, exactly and with no floating point in the decision path:

    S_{jk}  = zeta_{2n}^{2jk} = zeta_n^{jk}      (the DFT, unnormalised)
    T_{jj}  = zeta_{2n}^{j^2}                    (the corrected Weil twist)

    (1) S^2 = n * J          J = reversal        -- R45's F^2 = n*PARITY
    (2) (S T)^3 =? c * S^2   for a scalar c      -- the modular relation
    (3) c =? n^{3/2} * zeta_8                    -- R45.4(c)'s anomaly scalar
    (4) T^{2n} = id, and the order of T          -- the metaplectic doubling

ARITHMETIC.  n is a power of two, so zeta_{2n} has minimal polynomial
X^n + 1 over Q and Z[zeta_{2n}] = Z[X]/(X^n + 1) EXACTLY: every element is an
integer vector of length n, multiplication is negacyclic convolution
(X^n = -1).  All comparisons happen in that ring -- sound AND complete, no
group-ring over-reporting.  A complex128 evaluation is printed only as an
independent cross-check and never decides anything.

Run:  python3 experiments/st_modular_corrected_tau.py
"""

import cmath
import json
import sys
import time

# ---------------------------------------------------------------- ring Z[X]/(X^n+1)


def zero(n):
    return [0] * n


def zeta_pow(n, k):
    """zeta_{2n}^k as an element of Z[X]/(X^n+1):  X^k with X^n = -1."""
    k %= 2 * n
    v = zero(n)
    if k < n:
        v[k] = 1
    else:
        v[k - n] = -1
    return v


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def mul(n, a, b):
    """negacyclic convolution: X^n = -1."""
    out = [0] * n
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if not bj:
                continue
            k = i + j
            if k < n:
                out[k] += ai * bj
            else:
                out[k - n] -= ai * bj
    return out


def is_zero(a):
    return all(x == 0 for x in a)


def eq(a, b):
    return all(x == y for x, y in zip(a, b))


def scal(c, a):
    return [c * x for x in a]


def numeric(n, a):
    """complex128 evaluation at zeta_{2n} = exp(i pi / n) -- CROSS-CHECK ONLY."""
    z = cmath.exp(1j * cmath.pi / n)
    return sum(c * z ** k for k, c in enumerate(a))


# ---------------------------------------------------------------- matrices


def mat_zero(n):
    return [[zero(n) for _ in range(n)] for _ in range(n)]


def mat_mul(n, A, B):
    C = mat_zero(n)
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            a = Ai[k]
            if is_zero(a):
                continue
            Bk = B[k]
            for j in range(n):
                b = Bk[j]
                if is_zero(b):
                    continue
                Ci[j] = add(Ci[j], mul(n, a, b))
    return C


def build_S(n):
    S = mat_zero(n)
    for j in range(n):
        for k in range(n):
            S[j][k] = zeta_pow(n, 2 * j * k)
    return S


def build_T_weil(n):
    """the CORRECTED twist: zeta_{2n}^{j^2}, half the phase of the old harness."""
    T = mat_zero(n)
    for j in range(n):
        T[j][j] = zeta_pow(n, (j * j) % (2 * n))
    return T


def build_T_quad_old(n):
    """the harness's erroneous generator, zeta_n^{j^2} = (T_Weil)^2."""
    T = mat_zero(n)
    for j in range(n):
        T[j][j] = zeta_pow(n, (2 * j * j) % (2 * n))
    return T


def s_squared_is_nJ(n, S2):
    """S^2 = n * J with J_{j,l} = [l = -j mod n]?"""
    for j in range(n):
        for l in range(n):
            want = zero(n)
            if (j + l) % n == 0:
                want[0] = n
            if not eq(S2[j][l], want):
                return False
    return True


def find_scalar(n, A, S2):
    """the unique c in Z[zeta_{2n}] with A = c * S^2, or None.

    S^2 = n*J has entries 0 or the integer n, so c is read off any support
    entry (as an exact division by n) and then verified everywhere."""
    c = None
    for j in range(n):
        l = (-j) % n
        entry = A[j][l]
        if any(x % n for x in entry):
            return None
        cand = [x // n for x in entry]
        if c is None:
            c = cand
        elif not eq(c, cand):
            return None
    if c is None:
        return None
    for j in range(n):
        for l in range(n):
            want = scal(n, c) if (j + l) % n == 0 else zero(n)
            if not eq(A[j][l], want):
                return None
    return c


def order_of_diag(n, T, cap=None):
    """multiplicative order of the diagonal matrix T (as a ring element list)."""
    cap = cap or 8 * n
    cur = [T[j][j][:] for j in range(n)]
    one = zeta_pow(n, 0)
    for k in range(1, cap + 1):
        if all(eq(cur[j], one) for j in range(n)):
            return k
        cur = [mul(n, cur[j], T[j][j]) for j in range(n)]
    return None


def anomaly_target(n):
    """n^{3/2} * zeta_8 as an exact element of Z[zeta_{2n}], when it is one.

    n^{3/2}*zeta_8 = n*sqrt(n/2)*(1+i).  With n = 2^v: sqrt(n/2) = 2^{(v-1)/2},
    an integer for v odd; for v even it is 2^{v/2-1}*sqrt 2 and sqrt 2 =
    zeta_8 + zeta_8^{-1} lives in Z[zeta_{2n}] as long as 8 | 2n.  i = zeta_4."""
    v = n.bit_length() - 1
    assert 2 ** v == n and 2 * n % 8 == 0
    # i = zeta_{2n}^{n/2}, sqrt2 = zeta_{2n}^{n/4} + zeta_{2n}^{-n/4}
    one = zeta_pow(n, 0)
    i_el = zeta_pow(n, n // 2)
    one_plus_i = add(one, i_el)
    if (v - 1) % 2 == 0:
        pref = n * 2 ** ((v - 1) // 2)
        return scal(pref, one_plus_i)
    root2 = add(zeta_pow(n, n // 4), zeta_pow(n, -(n // 4)))
    pref = n * 2 ** (v // 2 - 1)
    return scal(pref, mul(n, root2, one_plus_i))


def gauss_target(n):
    """sqrt(n)*zeta_8, exactly, as an element of Z[zeta_{2n}].

    sqrt(n) = 2^{v/2} for v even; = 2^{(v-1)/2}*sqrt 2 for v odd, and
    sqrt 2 = zeta_8 + zeta_8^{-1}.  zeta_8 = zeta_{2n}^{n/4}."""
    v = n.bit_length() - 1
    z8 = zeta_pow(n, n // 4)
    if v % 2 == 0:
        return scal(2 ** (v // 2), z8)
    root2 = add(zeta_pow(n, n // 4), zeta_pow(n, -(n // 4)))
    return scal(2 ** ((v - 1) // 2), mul(n, root2, z8))


def antidiag_support(n, A):
    """(off-antidiagonal nonzero entries, antidiagonal nonzero entries)."""
    off = on = 0
    for j in range(n):
        for l in range(n):
            if not is_zero(A[j][l]):
                if (j + l) % n == 0:
                    on += 1
                else:
                    off += 1
    return off, on


def variant_sweep(n):
    """Which (S, T) convention, if any, satisfies (ST)^3 = c*S^2?

    T variants:  A = zeta_{2n}^{j^2}      the corrected Weil twist
                 B = zeta_{2n}^{j^2 + j}  the shifted/even-n Weil twist
                 C = zeta_n^{j^2}         the old tau^2 harness
    S variants:  + = zeta_n^{jk}          - = zeta_n^{-jk}
    """
    out = {}
    Ss = {"+": build_S(n),
          "-": [[zeta_pow(n, -2 * j * k) for k in range(n)] for j in range(n)]}
    Ts = {"A": build_T_weil(n),
          "B": [[zeta_pow(n, (j * j + j) % (2 * n)) if j == k else zero(n)
                 for k in range(n)] for j in range(n)],
          "C": build_T_quad_old(n)}
    for sname, S in Ss.items():
        S2 = mat_mul(n, S, S)
        for tname, T in Ts.items():
            ST = mat_mul(n, S, T)
            ST3 = mat_mul(n, mat_mul(n, ST, ST), ST)
            off, on = antidiag_support(n, ST3)
            c = find_scalar(n, ST3, S2)
            key = f"S{sname}T{tname}"
            rec = {"offdiag_nonzero": off, "antidiag_nonzero": on,
                   "scalar": c is not None}
            if c is not None:
                cn = numeric(n, c)
                rec["c_numeric"] = [cn.real, cn.imag]
                rec["c_eq_target"] = eq(c, anomaly_target(n))
                rec["c_eq_gauss"] = eq(c, gauss_target(n))
            out[key] = rec
            flag = ("SCALAR c, |c|=%.4f" % abs(numeric(n, c))) if c is not None \
                else f"no scalar ({off} off-antidiagonal of {n * n})"
            tgt = ""
            if c is not None:
                tgt = ("  = n^(3/2)zeta_8: " + str(rec["c_eq_target"])
                       + " | = sqrt(n)zeta_8: " + str(rec["c_eq_gauss"]))
            print(f"      S{sname} T{tname}: {flag}{tgt}")
    return out


def run(n):
    print(f"\n=== n = {n}   (ring Z[zeta_{2 * n}] = Z[X]/(X^{n}+1), exact) ===")
    res = {"n": n}
    t0 = time.time()
    S = build_S(n)
    T = build_T_weil(n)
    S2 = mat_mul(n, S, S)
    res["S2_eq_nJ"] = s_squared_is_nJ(n, S2)
    print(f"  (1) S^2 = n*J (R45's F^2 = n*PARITY)      : "
          f"{'CONFIRMED' if res['S2_eq_nJ'] else 'FAILS'}")

    ST = mat_mul(n, S, T)
    ST3 = mat_mul(n, mat_mul(n, ST, ST), ST)
    c = find_scalar(n, ST3, S2)
    res["ST3_eq_scalar_S2"] = c is not None
    if c is None:
        print("  (2) (S T_Weil)^3 = c*S^2                  : FAILS (no scalar)")
    else:
        cn = numeric(n, c)
        res["c"] = c
        res["c_numeric"] = [cn.real, cn.imag]
        print(f"  (2) (S T_Weil)^3 = c*S^2                  : EXACT HIT")
        print(f"      c (in Z[zeta_{2 * n}], numerically)      = "
              f"{cn.real:.6f} {cn.imag:+.6f}i   |c| = {abs(cn):.6f}")
        tgt = anomaly_target(n)
        tn = numeric(n, tgt)
        res["c_eq_anomaly_target"] = eq(c, tgt)
        print(f"      n^(3/2)*zeta_8 target                 = "
              f"{tn.real:.6f} {tn.imag:+.6f}i   |.| = {abs(tn):.6f}")
        print(f"  (3) c = n^(3/2)*zeta_8 (R45.4(c))         : "
              f"{'CONFIRMED, exactly' if res['c_eq_anomaly_target'] else 'DIFFERS'}")
        if not res["c_eq_anomaly_target"] and abs(tn) > 0:
            ratio = cn / tn
            res["c_over_target_numeric"] = [ratio.real, ratio.imag]
            print(f"      ratio c / (n^(3/2) zeta_8)            = "
                  f"{ratio.real:.6f} {ratio.imag:+.6f}i   |ratio| = {abs(ratio):.6f}")

    print("      variant sweep (which convention, if any, closes the relation):")
    res["variants"] = variant_sweep(n)

    ordT = order_of_diag(n, T)
    res["order_T_weil"] = ordT
    ordTq = order_of_diag(n, build_T_quad_old(n))
    res["order_T_quad_old"] = ordTq
    print(f"  (4) order(T_Weil) = {ordT}   vs   order(T_quad, the tau^2 harness) = {ordTq}"
          f"   {'(metaplectic doubling present)' if ordT == 2 * ordTq else ''}")
    res["seconds"] = round(time.time() - t0, 2)
    print(f"      [{res['seconds']}s]")
    return res


def main():
    ns = [int(a) for a in sys.argv[1:]] or [4, 8, 16, 32]
    out = [run(n) for n in ns]
    path = "experiments/results_st_modular_corrected_tau.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {path}")
    print("\nSUMMARY")
    for r in out:
        print(f"  n={r['n']:3d}  S^2=nJ:{r['S2_eq_nJ']}  (ST)^3=cS^2:{r['ST3_eq_scalar_S2']}"
              f"  c=n^(3/2)zeta_8:{r.get('c_eq_anomaly_target')}"
              f"  ord(T)={r['order_T_weil']} (old {r['order_T_quad_old']})")


if __name__ == "__main__":
    main()
