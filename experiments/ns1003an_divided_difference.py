#!/usr/bin/env python3
"""
NS1003 section 70 -- a w-point record is a divided difference of one-point records; for two points, a Taylor
series in pi = zeta^{-d'} - 1 whose terms are Hasse derivatives of the one-point record polynomial.

Let S be a full section of Z/h in Z/2h (E_S(X) E_S(-X) = 1 - X^{2h}), T = S minus the roots gamma_1..gamma_w,
gamma = zeta^{s_w}.  Partial fractions of 1/prod(1 + gamma_w X) give
   (PF)  e_j(T) = sum_w c_w e_j(S \\ gamma_w),   c_w = gamma_w^{w-1} / prod_{w' != w} (gamma_w - gamma_{w'}),
and e_j(S \\ gamma) = p_j(gamma) := sum_{i<=j} e_i(S) (-gamma)^{j-i} is a POLYNOMIAL in gamma, so e_j(T) is the
(w-1)-st divided difference of q(gamma) = gamma^{w-1} p_j(gamma) at the removed roots.  For w = 2, beta = alpha.omega,
omega = zeta^{-d'}, pi = omega - 1 (v(pi) = 2^{v_2 d}):
   (TS)  e_j(T) = (q(alpha) - q(beta)) / (alpha - beta) = sum_{k>=1} (D^k q)(alpha) (alpha pi)^{k-1},
D^k the Hasse derivatives, and D^k p_j(alpha) = (-1)^k [X^{j-k}] E_{S\\alpha}(X)/(1 + alpha X)^k -- the record of S with
the root alpha removed k+1 times.  One-point records are units (v = 0), so
   v(e_j(T)) = v(q(alpha) - q(beta)) - 2^{v_2 d}:  the two-point depth is the extra cancellation between two unit
one-point records at 2-adically close roots.  Checks (PF) for w = 2, 3 and (TS), exactly in Z[zeta_{2h}], on random
sections and removed sets at h = 8, 16, 32; and v(p_j(alpha)) = 0 throughout.  Validation only.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, mono, mul, add

def v2(x): return (x & -x).bit_length() - 1

def scal(c, a): return [c * x for x in a]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def zero(L): return [0] * L
def binom(n, k):
    from math import comb
    return comb(n, k) if 0 <= k <= n else 0

def check(h, trials, rng):
    L = h
    for _ in range(trials):
        s = set(rng.sample(range(h), rng.randrange(0, h + 1)))
        S = [x + h if x in s else x for x in range(h)]          # a full section
        ES = erec(S, L)
        j = rng.randrange(1, h - 1)
        # one-point records are units
        for gamma_idx in rng.sample(range(h), 3):
            g = S[gamma_idx]
            E1 = erec([x for x in S if x != g], L)
            assert val(E1[min(j, h - 2)], L) == 0
        # (PF) for w = 2 and w = 3 via Z[zeta]-linear algebra: e_j(T) * prod_{w'!=w}(gamma_w - gamma_w') summed
        for w in (2, 3):
            idx = rng.sample(range(h), w); gam = [S[i] for i in idx]
            T = [x for x in S if x not in gam]
            ET = erec(T, L); jj = min(j, len(T) - 1)
            # multiply e_j(T) by V = prod_{w<w'} (gamma_w - gamma_w') and compare with the partial-fraction numerator
            # sum_w gamma_w^{w-1} e_j(S\\gamma_w) * sign * prod over other pairs ... simpler: verify (PF) as
            # e_j(T) = sum_w c_w e_j(S\\gamma_w) after clearing denominators D = prod_{w<w'}(gamma_w - gamma_w'):
            #   D * e_j(T) = sum_w gamma_w^{w-1} e_j(S\\gamma_w) * D / prod_{w'!=w}(gamma_w - gamma_w')
            # and D / prod_{w' != w}(gamma_w - gamma_w') = (+-) prod over pairs not involving w.
            def diff(a, b): return sub(mono(a, L), mono(b, L))
            D = [1] + [0] * (L - 1)
            for p in range(w):
                for q in range(p + 1, w): D = mul(D, diff(gam[p], gam[q]), L)
            lhs = mul(D, ET[jj], L)
            rhs = zero(L)
            for p in range(w):
                # D / prod_{q != p}(gamma_p - gamma_q) with signs: pairs (a,b), a<b: factor (g_a - g_b);
                # prod_{q!=p} (g_p - g_q) = prod_{q<p} (g_p - g_q) * prod_{q>p} (g_p - g_q)
                #                        = (-1)^{#q<p} prod_{q<p}(g_q - g_p) * prod_{q>p}(g_p - g_q)
                rest = [1] + [0] * (L - 1)
                for a in range(w):
                    for b in range(a + 1, w):
                        if p not in (a, b): rest = mul(rest, diff(gam[a], gam[b]), L)
                sign = (-1) ** p
                term = mul(mul(mono(gam[p] * (w - 1), L), erec([x for x in S if x != gam[p]], L)[jj], L), rest, L)
                rhs = add(rhs, scal(sign, term))
            assert lhs == rhs, ("PF", h, w)
        # (TS) for w = 2: e_j(T) = sum_k D^k q(alpha) (alpha pi)^{k-1}, q(g) = g p_j(g), p_j(g) = sum_i e_i(S)(-g)^{j-i}
        a_idx, b_idx = rng.sample(range(h), 2); al, be = S[a_idx], S[b_idx]
        T = [x for x in S if x not in (al, be)]; ET = erec(T, L); jj = min(j, len(T) - 1)
        # q as a polynomial in gamma: coefficients q_m (in Z[zeta]) of gamma^m, m = j-i+1
        qc = {}
        for i in range(jj + 1):
            m = jj - i + 1
            qc[m] = scal((-1) ** (jj - i), ES[i])
        # pi = zeta^{be - al} - 1 (as element), alpha = zeta^{al}
        pi = sub(mono(be - al, L), mono(0, L))
        api = mul(mono(al, L), pi, L)
        total = zero(L); power = mono(0, L)      # (alpha pi)^{k-1}
        kmax = max(qc)
        for k in range(1, kmax + 1):
            Dk = zero(L)
            for m, c in qc.items():
                if m >= k: Dk = add(Dk, mul(scal(binom(m, k), c), mono(al * (m - k), L), L))
            total = add(total, mul(Dk, power, L))
            power = mul(power, api, L)
        assert total == ET[jj], ("TS", h)
        # valuation identity  v(e_j(T)) = v(q(alpha) - q(beta)) - 2^{v_2 d}
        qa = zero(L); qb = zero(L)
        for m, c in qc.items():
            qa = add(qa, mul(c, mono(al * m, L), L)); qb = add(qb, mul(c, mono(be * m, L), L))
        d = (al - be) % (2 * h); vd = 2 ** v2(d)
        vT = val(ET[jj], L); vq = val(sub(qa, qb), L)
        if vT is not None and vq is not None and vT < 10 ** 5:
            assert vq - vd == vT, (h, vT, vq, vd)
    print(f"h = {h}: (PF) for w = 2, 3, (TS), the unit law for one-point records and v(e_j(T)) = v(q(a)-q(b)) - 2^e "
          f"hold on {trials} random sections", flush=True)

if __name__ == "__main__":
    rng = random.Random(2)
    check(8, 60, rng); check(16, 40, rng); check(32, 12, rng)
    print("PASS: w-point records are divided differences of one-point records; the two-point Taylor form is exact")
