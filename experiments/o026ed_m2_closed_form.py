#!/usr/bin/env python3
r"""O026ed -- CLAUSE (ii) AT M = 2 IN CLOSED FORM: the extra row of the certificate is a signed vanishing sum of roots of unity,
so 281-A applies to it directly and splits S into an antipodal block and a residual symmetric under the reflection phi_c, c = x omega(S) zeta^{-j};
the block is transparent, and the remaining condition is the TANH-ADDITIVITY of the residual's orbit invariants,
    tanh(sum_i sigma_i) = sum_i tanh(sigma_i),   tanh sigma_i = s_i = w_i u / (x + c),  w_i = r_i + c/r_i,  u^2 = x,
which excludes two orbits outright and, at the pole c = -x, is the parity p' odd of the reflection stratum   [P] + [T] + [C].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 70; core note THE_PHASE_MATRIX section 13.  Runtime ~1 min.

Setting: rung 3, M = 2, one hole, |S| = 2m', P = A(z^2) + z B(z^2), folded point x = zeta^{e'} (e' odd), twist zeta^j; u^2 = x is a deep hole.
The certificate (section 66) is the two conditions
    (1)  A(x) P_1 = B(x) (P_0 + zeta^j)                       [rank one of the remainder against the ends]
    (2)  x P_1 = zeta^j P_{2m'-1}                             [the extra row, gamma cancelled].

 (a) [P] (2) IS 281-A.  P_1 = -omega sum_s s^{-1}, P_{2m'-1} = -sum_s s (omega = prod S), so (2) reads  sum_s (zeta^j s - x omega s^{-1}) = 0,
     a signed vanishing sum of 2|S| roots of unity of 2-power order.  By the Z-basis of the half-polygon its coefficient function is
     antipodal: with c := x omega zeta^{-j} and phi_c(s) = c/s,  1_S - 1_{phi_c S}  is invariant under s -> -s.  Hence
         S = A u R',   A antipodal (A = (S n phi_c S n -S) u (S \ phi_c S)),   R' = the pair-free part of S, and R' is phi_c-SYMMETRIC.
     (Every certificate at (32,16,3) and (16,8,3): (2) holds, the decomposition holds, inventory printed by (|N|/2, |D|/2, p', c = -x).)
     The pin of every stratum is (2): p' = 1 gives c = k_1 k_2 and x prod A = zeta^j;  p' odd >= 3 with c = -x gives omega = -zeta^j.
 (b) [P] THE BLOCK IS TRANSPARENT AND (1) IS TANH-ADDITIVE.  With P = E(z^2) F(z), F = P_{R'} = prod_i (z^2 - w_i z + c), w_i = r_i + c/r_i,
     F_0 = c^{p'}, F_1 = -F_0 (sum w)/c, and zeta^j = x omega / c, (1) becomes  -F^e(x) sum_i w_i = F^o(x) (c + x): E_0 and F_0 cancel.  With
     alpha = x + c and F(+-u) = prod (alpha -+ w_i u) this is   sum_i w_i . u (F(u) + F(-u)) + alpha (F(u) - F(-u)) = 0, i.e.
         prod_i (alpha - w_i u)/(alpha + w_i u)  =  (alpha - (sum w) u)/(alpha + (sum w) u),
     and with s_i = w_i u / alpha:   prod (1 - s_i)/(1 + s_i) = (1 - sum s_i)/(1 + sum s_i)   <=>   tanh(sum artanh s_i) = sum s_i
         <=>   sum_{k odd, k <= p'+1} ( e_k(s) - e_1(s) e_{k-1}(s) ) = 0        (e_{p'+1} := 0).
     The s_i are REAL on the circle: with c = x tau, tau = e^{i psi}, r_i/u = e^{i theta_i} (theta_i an odd multiple of pi/n),
         s_i = cos(theta_i - psi/2) / cos(psi/2),
     one real number per phi_c-orbit, the pole psi = pi being c = -x (the odd lift, section 60).
 (c) [P] p' = 2 IS IMPOSSIBLE:  the condition is x e_1 e_2 = 0;  e_2 = 0 needs r^2 = -c, i.e. r and c/r antipodal;  e_1 = 0 is a vanishing
     sum of the multiset R' (281-A: R' antipodal) -- both contradict pair-freeness.  Checked: 0 of 2000 sampled two-orbit sets.
 (d) [P] AT THE POLE c = -x the condition is  (-1)^{p'} = -1 (every factor (1-s)/(1+s) -> -1): p' odd, the reflection stratum, with
     nothing else -- sufficiency of Ref_2 rederived.  For p' odd every term carries a power of alpha, for p' even the top term
     x^{p'/2} e_1 e_{p'} survives and is nonzero.
 (e) [C] WHAT IS OPEN in (ii) at M = 2, now one real statement:  for p' >= 3 the tanh-additivity of s_i = cos(theta_i - psi/2)/cos(psi/2)
     over a pair-free phi_c-symmetric set has no solution with cos(psi/2) != 0.   [T] at n = 16, 32: every certificate with p' >= 3 has
     c = -x (the odd lift), none has another axis.
 (f) [T] (16,8,3) exhaustively: of the 4368 multisets S = T u {hole}, (1) holds on 138, (2) on 170, both on 138 = the certificates.
     So (1) and (2) together are Def. 4.3, and at n = 16 the extra row (2) is a CONSEQUENCE of the rank condition (1) -- 281-A
     enters through (1) alone there.  Whether (1) => (2) in general is [C]; it is not formal ((1) is one minor, (2) another).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, itertools, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ec_emergent_symmetry import build_q, rows, poly_from_roots

def esym(vals, q):
    e = [1] + [0] * len(vals)
    for v in vals:
        for k in range(len(vals), 0, -1): e[k] = (e[k] + e[k - 1] * v) % q
    return e

if __name__ == "__main__":
    t0 = time.time(); q = 1179649; inv = lambda v: pow(v, q - 2, q)
    for (n, N, e, j, want_struct) in ((32, 16, 1, 7, None), (16, 8, 1, 3, None)):
        a, M, h, ep = 3, 2, n // 2, e; g, mp, (su, sw), (nbad, ncert), C = build_q(n, N, a, M, [0], e, j, q); certs = dict(C)
        z = lambda k: pow(g, k % n, q); x = z(ep); zj = z(j); dlog = {z(k): k for k in range(n)}
        # a square root u of x in F_q (x = zeta^{e'}, e' odd: u is a primitive 2n-th root of unity)
        g2 = [w for w in range(2, q) if pow(w, (q - 1) // (2 * n), q) != 1 and pow(pow(w, (q - 1) // (2 * n), q), n, q) == q - 1][0]
        u = pow(g2, (q - 1) // (2 * n), q)
        while u * u % q != x: u = u * pow(g2, (q - 1) // (2 * n) * 2, q) % q      # step through the 2n-th roots until u^2 = x
        struct = Counter(); axis = Counter()
        for T, gm in C:
            S = sorted(T) + [0]; P = poly_from_roots(S, g, q)
            assert (x * P[1] - zj * P[2 * mp - 1]) % q == 0, "(a) condition (2)"
            om = 1
            for s in S: om = om * z(s) % q
            c = x * om * inv(zj) % q; ce = dlog[c]
            mS = Counter(S); phiS = Counter((ce - s) % n for s in S)
            assert all(mS[s] - phiS[s] == mS[(s + h) % n] - phiS[(s + h) % n] for s in range(n)), "(a) 281-A on (2)"
            Sp = Counter({s: min(mS[s], phiS[s]) for s in range(n)}); Nn = mS - Sp
            D = Counter({s: min(Sp[s], Sp[(s + h) % n]) for s in range(n)}); Rp = Sp - D
            assert all(Nn[(s + h) % n] == k for s, k in Nn.items()) and all(Rp[(ce - s) % n] == k for s, k in Rp.items()) and all(Rp[(s + h) % n] == 0 for s in Rp)
            p = sum(Rp.values()) // 2; struct[(sum(Nn.values()) // 2, sum(D.values()) // 2, p, c == (q - x) % q)] += 1
            # (b) the tanh identity on the orbit invariants of R'
            orbits = {frozenset({s, (ce - s) % n}) for s in Rp}; assert len(orbits) == p
            w = [(z(min(o)) + c * inv(z(min(o)))) % q for o in orbits]; alpha = (x + c) % q
            if alpha == 0:
                assert p % 2 == 1, "(d) pole: p' odd"; axis['pole'] += 1
            else:
                s_ = [wi * u % q * inv(alpha) % q for wi in w]; E = esym(s_, q) + [0]
                assert sum(E[k] - E[1] * E[k - 1] for k in range(1, p + 2, 2)) % q == 0, "(b) tanh-additivity"
                assert p <= 1, "(e) an off-pole certificate with p' >= 2"; axis['off-pole, p<=1'] += 1
            # (2) is the pin: p' = 1 -> x prod A = zeta^j
            if p == 1:
                pa = 1
                for s, k in (Nn + D).items(): pa = pa * pow(z(s), k, q) % q
                assert (x * pa - zj) % q == 0, "(a) the pin from (2)"
        print(f"(a,b,d,e) ({n},{N},3): (2) + 281-A + decomposition + tanh identity on all {ncert} certificates; {dict(axis)}; (|N|/2,|D|/2,p',c=-x) inventory {sorted(struct.items())}  [{time.time()-t0:.0f}s]")
        if n == 32:
            # (c) two orbits never certify
            rng = random.Random(1); hits = tries = 0
            while tries < 2000:
                pairs = rng.sample(range(h), mp - 2)
                if 0 not in pairs: continue
                A = pairs + [b + h for b in pairs]; pa = 1
                for s in A: pa = pa * z(s) % q
                c = zj * inv(x * pa) % q; ce = dlog[c]
                orb = list({frozenset({r, (ce - r) % n}) for r in range(n) if r not in A and (ce - r) % n not in A and (ce - r) % n not in (r, (r + h) % n)})
                if len(orb) < 2: continue
                o1, o2 = rng.sample(orb, 2)
                if o1 & o2 or any((r + h) % n in (o1 | o2) for r in (o1 | o2)): continue
                T = sorted((set(A) | o1 | o2) - {0}); tries += 1
                U, W = rows(poly_from_roots(T, g, q), su, sw, a, q)
                hits += all((U[i] * W[k] - U[k] * W[i]) % q == 0 for i in range(a) for k in range(a))
            assert hits == 0; print(f"(c) p' = 2: {hits} of {tries} sampled two-orbit sets (with (2) built in) satisfy (1)  [{time.time()-t0:.0f}s]")
        if n == 16:
            # (f) exhaustive: (1), (2), both, on every 6-set containing the hole
            n1 = n2 = n12 = 0
            allT = list(itertools.combinations(range(n), 2 * mp - 1))      # the hole may lie in T (then S is a multiset)
            for T in allT:
                P = poly_from_roots(sorted(T) + [0], g, q)
                Ax = sum(P[2 * i] * pow(x, i, q) for i in range(mp + 1)) % q; Bx = sum(P[2 * i + 1] * pow(x, i, q) for i in range(mp)) % q
                c1 = bool((Ax * P[1] - Bx * (P[0] + zj)) % q == 0 and (Ax or Bx) and (P[1] or (P[0] + zj) % q))
                c2 = bool((x * P[1] - zj * P[2 * mp - 1]) % q == 0)
                n1 += c1; n2 += c2; n12 += c1 and c2
                assert (frozenset(T) in certs) == (c1 and c2)
            assert n12 == ncert, (n1, n2, n12)
            assert (n1, n2) == (138, 170), (n1, n2)
            print(f"(f) (16,8,3): of {len(allT)} sets, (1) holds on {n1}, (2) on {n2}, both on {n12} = the {ncert} certificates  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
