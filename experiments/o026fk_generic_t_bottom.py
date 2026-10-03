#!/usr/bin/env python3
r"""O026fk -- THE REFLECTION CASE AT LEVEL 4 WITH THE ROOT OF UNITY AS A FREE VARIABLE: the certificate equation is one Laurent
polynomial Delta(t) in Z[t, 1/t], odd in t, and a configuration is a certificate on the n-gon iff t^n + 1 divides Delta; its
values at the bottom of the tower (t = i, the 4-gon; t = omega, the 8-gon) are forced, so the bottom is blind   [P] + [T].

Draft notes/lanes/drafts/DRAFT_refl4_20261002.md, sections 3, 8, 12.  Runtime ~5 s.  Exact integer arithmetic throughout.

Setting (real frame, polygon z^n = -1, t = zeta_{2n}, points t^{odd}).  A reflection-symmetric error set is n_2 full Klein orbits
{+-z, +-1/z}, z = t^{l_j}, with c_j = t^{2 l_j} + t^{-2 l_j}, and n_1 = 2m + 1 unpaired reflection pairs {sigma, 1/sigma},
sigma_i = eps_i t^{k_i}, k_i = 1 mod 4, with y_i = sigma_i + 1/sigma_i;  2 n_2 + n_1 = n/4 - 1.  With e_k = e_k(y),
a = sum_j 2^{m-j} e_{2j}, b = -sum_j 2^{m-j} e_{2j+1}, Q_1 = e_1 a + b, Q_2 = e_3 a + e_2 b, CC_F = sum_j c_j:
    Delta(t) := (CC_F - (n_1 - 1)) Q_1 - Q_2,     certificate  <=>  Delta(zeta_{2n}) = 0  <=>  (t^n + 1) | Delta(t).

 (a) [P] Delta is odd in t (y_i odd, c_j even), so Delta(t) = t D(t^2) and the condition is D(zeta_n) = 0: the deck
     transformation t -> -t acts by -1, and the norm and trace of Delta to Q(zeta_n) carry no information.
 (b) [P] At t = i every y_i -> 0 with velocity 2 i eps_i k_i: Q_1 and Q_2 vanish to order exactly 3 (when s_21(eps k) != 0),
     Q_2/Q_1 -> -2, so CC* := n_1 - 1 + Q_2/Q_1 -> n_1 - 3;  CC_F(i) = -2 n_2;  hence Delta/Q_1 -> 3 - n_1 - 2 n_2 = 4 - n/4 != 0.
 (c) [P] At t = omega = zeta_8 every unpaired point goes to a deep hole: y_i -> eta_i sqrt2, eta_i = eps_i (-1)^{(k_i-1)/4};
     with p, q the numbers of + and -, d = p - q (odd):  CC* -> (|d| - 3)(|d| + 1)/3 for |d| >= 3 and CC* -> 0 for |d| = 1;
     CC_F(omega) = 0.  So Delta/Q_1 -> -L(d), zero iff |d| <= 3.  ord_omega Q_1 = min(p, q) for |d| >= 3 and min(p, q) + 1 for |d| = 1.
 (d) [P] Blindness.  The Frobenius congruence F(t)^2 = F(t^2) mod 2 gives, from a certificate at n, Delta = 0 mod 2 at every lower
     level; at the bottom the forced factors (t^2 + 1)^3 (t^4 + 1)^{min(p,q)} absorb it, so no contradiction can be read at the
     horizon by congruences.  (Stated; the asserts below encode (a)-(c), which is what (d) rests on.)

Checked here on 60 random admissible configurations with n in {32, 64, 128}, n_1 in {5, 7, 9, 11}: exact divisibility orders and
the exact quotient identities Delta~(i) = (4 - n/4) Q_1~(i) in Z[i] and 3 Delta~(omega) = -3 L(d) Q_1~(omega) in Z[omega].

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import random, sys, time
from collections import defaultdict

# ---- Laurent polynomials over Z as {exponent: coefficient} ----------------------------------------------------------------
def L_add(f, g, s=1):
    h = defaultdict(int, f)
    for e, c in g.items():
        h[e] += s * c
    return {e: c for e, c in h.items() if c}

def L_mul(f, g):
    h = defaultdict(int)
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            h[e1 + e2] += c1 * c2
    return {e: c for e, c in h.items() if c}

def L_scale(f, s):
    return {e: s * c for e, c in f.items()} if s else {}

def L_const(c):
    return {0: c} if c else {}

def esym(ys):
    """e_0..e_n of a list of Laurent polynomials."""
    e = [L_const(1)]
    for y in ys:
        e = [e[0]] + [L_add(e[k], L_mul(e[k - 1], y)) for k in range(1, len(e))] + [L_mul(e[-1], y)]
    return e

def L_divide(f, g):
    """Exact division of Laurent polynomials; returns (quotient, exact?)."""
    if not f:
        return {}, True
    lo = min(f); f = {e - lo: c for e, c in f.items()}
    glo = min(g); g = {e - glo: c for e, c in g.items()}
    df, dg = max(f), max(g)
    if df < dg:
        return None, False
    num = [f.get(e, 0) for e in range(df + 1)]
    den = [g.get(e, 0) for e in range(dg + 1)]
    assert abs(den[-1]) == 1
    quo = [0] * (df - dg + 1)
    for e in range(df - dg, -1, -1):
        c = num[e + dg] // den[-1]
        quo[e] = c
        for j, dc in enumerate(den):
            num[e + j] -= c * dc
    if any(num):
        return None, False
    return {e + lo - glo: c for e, c in enumerate(quo) if c}, True

def order_at(f, g):
    """Largest r with g^r | f (f != 0)."""
    r = 0
    while True:
        q, ok = L_divide(f, g)
        if not ok:
            return r, f
        f, r = q, r + 1

def ev_mod(f, order, sign_half):
    """Evaluate at a primitive root of unity of the given order: t^(order/2) = -1.  Returns coefficient vector of length order/2."""
    h = order // 2
    v = [0] * h
    for e, c in f.items():
        e %= order
        if e < h:
            v[e] += c
        else:
            v[e - h] -= c
    return v

# ---- the configuration -------------------------------------------------------------------------------------------------
def delta_of(ks, eps, ls):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [L_scale({k: 1, -k: 1}, s) for k, s in zip(ks, eps)]
    e = esym(ys)
    a = {}; b = {}
    for j in range(m + 1):
        a = L_add(a, L_scale(e[2 * j], 2 ** (m - j)))
        b = L_add(b, L_scale(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = L_add(L_mul(e[1], a), b)
    Q2 = L_add(L_mul(e[3], a), L_mul(e[2], b))
    CCF = {}
    for l in ls:
        CCF = L_add(CCF, {2 * l: 1, -2 * l: 1})
    Delta = L_add(L_mul(L_add(CCF, L_const(-(n1 - 1))), Q1), Q2, -1)
    return Delta, Q1, Q2, CCF

def s21_int(ws):
    e1 = sum(ws); e2 = sum(ws[i] * ws[j] for i in range(len(ws)) for j in range(i + 1, len(ws)))
    e3 = sum(ws[i] * ws[j] * ws[k] for i in range(len(ws)) for j in range(i + 1, len(ws)) for k in range(j + 1, len(ws)))
    return e1 * e2 - e3

def main():
    t0 = time.time()
    rng = random.Random(20261003)
    T2 = {0: 1, 2: 1}; T4 = {0: 1, 4: 1}
    done = 0
    while done < 60:
        n = rng.choice((32, 64, 128))
        n1 = rng.choice((5, 7, 9, 11))
        if 2 * 0 + n1 > n // 4 - 1:
            continue
        n2 = (n // 4 - 1 - n1) // 2
        orbits = rng.sample([1 + 4 * j for j in range(n // 4)], n1 + n2)        # Klein orbit labels mod n, rep = 1 mod 4
        ks = []
        for lab in orbits[:n1]:
            ks.append(lab if rng.random() < 0.5 else lab + n)                     # the two reflection pairs of the orbit
        eps = [rng.choice((1, -1)) for _ in ks]
        ls = orbits[n1:]
        if s21_int([s * k for s, k in zip(eps, ks)]) == 0:
            continue
        Delta, Q1, Q2, CCF = delta_of(ks, eps, ls)
        # (a) oddness
        assert all(e % 2 == 1 for e in Delta), "Delta not odd"
        assert all(e % 2 == 0 for e in CCF)
        # (b) t = i
        r1, Q1t = order_at(Q1, T2); rD, Dt = order_at(Delta, T2)
        assert r1 == 3 and rD == 3, (r1, rD)
        lhs = ev_mod(Dt, 4, True); rhs = ev_mod(L_scale(Q1t, 4 - n // 4), 4, True)
        assert lhs == rhs, ("bottom value at i", lhs, rhs)
        assert ev_mod(CCF, 4, True) == ev_mod(L_const(-2 * n2), 4, True)
        # (c) t = omega
        eta = [s * (1 if k % 8 == 1 else -1) for s, k in zip(eps, ks)]
        p = eta.count(1); q = eta.count(-1); d = p - q
        r1w, Q1w = order_at(Q1, T4); rDw, Dw = order_at(Delta, T4)
        assert r1w == (min(p, q) if abs(d) >= 3 else min(p, q) + 1), (p, q, r1w)
        assert rDw >= r1w
        L3 = (abs(d) - 3) * (abs(d) + 1) if abs(d) >= 3 else 0                    # 3 L(d)
        Dw_r = Dw
        for _ in range(rDw - r1w):
            Dw_r = L_mul(Dw_r, T4)                                                 # back to the same power as Q_1
        lhs = ev_mod(L_scale(Dw_r, 3), 8, True); rhs = ev_mod(L_scale(Q1w, -L3), 8, True)
        assert lhs == rhs, ("bottom value at omega", d, lhs, rhs)
        assert ev_mod(CCF, 8, True) == [0] * 4
        done += 1
        print(f"n={n:3d} n1={n1:2d} n2={n2:2d} d={d:+d}: ord_i(Q1,Delta)=({r1},{rD}) Delta~/Q1~(i)={4 - n//4:+d}  "
              f"ord_omega(Q1,Delta)=({r1w},{rDw}) 3L(d)={L3}")
    print(f"all {done} configurations agree with (a)-(c); {time.time() - t0:.1f} s")
    print("Nothing here bounds anything at the prize parameters.  The prize is not proved.")

if __name__ == "__main__":
    main()
