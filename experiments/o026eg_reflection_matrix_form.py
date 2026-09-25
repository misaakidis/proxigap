#!/usr/bin/env python3
r"""O026eg -- THE REFLECTION LIFTS IN MATRIX FORM: each lift acts on the phase matrix as a row permutation (the anti-diagonal
q -> M-2-q, top row to the shifted pair) composed with the reversal of every row through the horizon reflection y -> x^2/y and a
diagonal scaling by a character of the deck group; it is a symmetry of the certificate equation iff zeta^{2j} = x^{2m'} (same gamma
iff zeta^j = x^{m'}); a symmetric set has its M+1 points collinear IN PAIRS, so the certificate closes for free iff there is one pair,
i.e. M = 2   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 75.  Runtime ~1 min, no engine runs (polynomial identities on random
sets at n = 32, M = 2, 4, 8, every lift, three twist phases).

Setting (sections 1-2, 69): n = 2^m, level M, x = zeta^{e'} with e' = (M/2) e, e odd; D = M(m'+1); |S| = D - 2; phases Q_q(y) = sum_i P_{q+Mi} y^i;
rho_q = Q_q(x), eps_q = Q_{q,0} + zeta^j Q_{q,m'}, rho' = x Q_{M-1}(x), eps' = zeta^j Q_{M-1,m'-1}; certificate = the M+1 points
(rho_q, eps_q), (rho', eps') collinear through the origin.  Lifts sigma_t(s) = zeta^{kappa_t}/s, kappa_t = e + t n/M, t < M; zeta^{kappa_t M} = x^2.

 (a) [P] TRANSFORMATION LAW.  P_{sigma S}(z) = ((-1)^|S| / omega) z^|S| P_S(zeta^kappa / z), omega = prod S.  On phases, with |S| - q = q' + M beta:
         Q^sigma_q(y) = c zeta^{kappa q'} y^beta Q_{q'}(x^2 / y),   c = (-1)^|S|/omega,
     i.e. coefficient alpha of Q^sigma_q is c zeta^{kappa q'} x^{2(beta - alpha)} Q_{q', beta - alpha}: row q of sigma S is row q' of S reversed
     through y -> x^2/y and scaled; the M lifts differ only in the row scalings zeta^{kappa_t q'} = zeta^{e q'} (zeta^{n/M})^{t q'}, the
     characters of mu_M.  For |S| = D - 2: q' = M-2-q, beta = m' for q <= M-2; the top row q = M-1 maps to itself with beta = m'-1.
 (b) [P] COVARIANCE.  rho_q(sigma S) = c zeta^{kappa q'} x^{m'} rho_{q'}(S) always (x is fixed by the horizon reflection);
     eps_q(sigma S) = c zeta^{kappa q'} (x^{2m'} Q_{q',m'} + zeta^j Q_{q',0}), which is a multiple of eps_{q'}(S) iff zeta^{2j} = x^{2m'}, and then
     equals c zeta^{kappa q'} zeta^j eps_{q'}(S).  The top row of sigma S is the extra row of S and vice versa, with the same rule.  Hence
     the (M+1)-point configuration of sigma S is that of S with the points permuted (q <-> M-2-q, top <-> extra) and each point scaled,
     the slope multiplied by x^{m'}/zeta^j: a symmetry of the certificate SET iff zeta^{2j} = x^{2m'}, with gamma -> gamma iff zeta^j = x^{m'}
     and gamma -> -gamma iff zeta^j = -x^{m'}; for other j the ends are not covariant and there is no symmetry.  (The carrier constraint
     S contains R is not sigma-invariant; this is the symmetry of the equation on hole-completed sets.)
 (c) [P] PAIRS.  If sigma S = S (as multisets) and zeta^j = x^{m'}, then the point of row q and the point of row M-2-q are proportional (the
     permutation maps the configuration to itself point by point up to scalars): the M+1 points are collinear in M/2 pairs
     {(q, M-2-q)}, q < M/2 - 1, plus the self-paired row M/2 - 1 and the pair (top, extra).  Collinearity of ALL points needs the pairs to
     agree with each other: M/2 - 1 further conditions, and the self-paired row must be hidden or agree.  Zero further conditions iff
     M = 2.  So a reflection-symmetric set is a certificate for free exactly at M = 2 (the dihedral stratum, with the hidden self-paired
     row 0 forced by the odd lift and the parity, section 52) and never for free at M >= 4: the remaining agreements are E4 restricted to
     reflection-symmetric sets, which the census of section 63 resolves as "only periodic sets".
 (d) [T] Checked on random sets: (a) coefficientwise on 300 sets per (M, t); (b) the point-configuration permutation with the slope
     factor at j = e'm' (same gamma), j = e'm' + n/2 (gamma -> -gamma) and j = e'm' + 1 (no covariance: the ends fail on every set);
     (c) on sigma-symmetric sets (unions of sigma-orbits): every row pair rank 1 on all sets; full configuration rank 1 at M = 2 for the
     odd lift (m' = 7 odd) on EVERY set, and for the even lift exactly on the sets that are pinned rotation sets (three Klein blocks
     {s, -s, x/s, -x/s} and one orbit {k, x/k}: the pin x prod A = x^7 = zeta^j holds automatically), never otherwise; at M = 4, 8 every
     symmetric set with a collinear configuration lies in a rotation stratum Rot_{M'} (classified by o026ec's rule) and none is a
     'reflection-only' certificate.  At M = 8 = n/4 (the singularity, m' = 1) the twist condition zeta^j = x^{m'} = x is the degenerate
     line u = w of section 62 (j = e'), where every 14-set is 'pinned' with an empty base (G = 1, pin 1 = zeta^{j-e'} automatic): the
     harness sees 300/300 pinned for every lift there, which is that degeneracy and not a reflection stratum.  Numbers printed.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ec_emergent_symmetry import poly_from_roots, classify
from collections import Counter

def phases(P, M, mp):
    P = P + [0] * (M * (mp + 1) - len(P)); return [[P[q + M * i] for i in range(mp + 1)] for q in range(M)]

def config(P, M, mp, x, zj, q):
    Q = phases(P, M, mp); ev = lambda c: sum(v * pow(x, i, q) for i, v in enumerate(c)) % q
    pts = [(ev(Q[r]), (Q[r][0] + zj * Q[r][mp]) % q) for r in range(M)]
    pts.append((x * ev(Q[M - 1]) % q, zj * Q[M - 1][mp - 1] % q))
    return pts

def rank(pts, q):
    nz = [p for p in pts if p != (0, 0)]
    if not nz: return 0
    a, b = nz[0]; return 1 if all((a * d - b * c) % q == 0 for c, d in nz) else 2

if __name__ == "__main__":
    t0 = time.time(); n, q = 32, 1179649; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); rng = random.Random(75); inv = lambda v: pow(v, q - 2, q)
    for M in (2, 4, 8):
        e, ep = 1, M // 2; x = z(ep); D = 16; mp = D // M - 1; size = D - 2; h = n // 2
        for t in range(M):
            kap = (e + t * n // M) % n; zk = z(kap); assert pow(zk, M, q) == x * x % q
            for jj, label in ((ep * mp, 'same'), (ep * mp + h, 'flip'), (ep * mp + 1, 'none')):
                zj = z(jj); ok_a = ok_b = fail_b = 0
                for _ in range(100 if label == 'same' else 40):
                    S = rng.sample(range(n), size); sS = [(kap - s) % n for s in S]
                    P, Ps = poly_from_roots(S, g, q), poly_from_roots(sS, g, q); om = 1
                    for s in S: om = om * z(s) % q
                    c = pow(q - 1, size, q) * inv(om) % q
                    # (a) coefficientwise: P_sigma,i = c zeta^{kappa(|S|-i)} P_{|S|-i}
                    assert all(Ps[i] == c * pow(zk, size - i, q) % q * P[size - i] % q for i in range(size + 1)), "(a) polynomial"
                    Q, Qs = phases(P, M, mp), phases(Ps, M, mp)
                    for qq in range(M):
                        qp, beta = (size - qq) % M, (size - qq) // M
                        assert all(Qs[qq][al] == (c * pow(zk, qp, q) * pow(x, 2 * (beta - al), q) * Q[qp][beta - al] % q if 0 <= beta - al <= mp else 0) for al in range(mp + 1)), "(a) phases"
                    ok_a += 1
                    # (b) configuration permutation
                    C, Cs = config(P, M, mp, x, zj, q), config(Ps, M, mp, x, zj, q)
                    perm = {qq: M - 2 - qq for qq in range(M - 1)}; perm[M - 1] = M; perm[M] = M - 1     # top <-> extra
                    good = True
                    for qq in range(M + 1):
                        (r1, e1), (r2, e2) = Cs[qq], C[perm[qq]]
                        good &= (r1 * e2 - r2 * e1 * pow(x, mp, q) * inv(zj)) % q == 0      # slope(sigma S) = slope(S) * x^m'/zeta^j
                    ok_b += good; fail_b += not good
                if label == 'none': assert fail_b > 0 and ok_b == 0, (M, t, label, ok_b, fail_b)
                else: assert fail_b == 0, (M, t, label, fail_b)
            print(f"M={M} t={t} (kappa={kap}): (a) law on {ok_a} sets; (b) configuration permuted with slope factor x^m'/zeta^j at j = e'm' and e'm'+n/2, no covariance at j = e'm'+1  [{time.time()-t0:.0f}s]")
        # (c) symmetric sets: unions of sigma-orbits, zeta^j = x^m'
        zj = z(ep * mp)
        for t in range(M):
            kap = (e + t * n // M) % n; orbits = list({frozenset({s, (kap - s) % n}) for s in range(n)})
            pairs = [o for o in orbits if len(o) == 2]; pair_ok = full1 = tried = 0; types = Counter()
            for _ in range(300):
                ch = rng.sample(pairs, size // 2); S = sorted(set().union(*ch)); tried += 1
                C = config(poly_from_roots(S, g, q), M, mp, x, zj, q)
                pair_ok += all(rank([C[qq], C[M - 2 - qq]], q) <= 1 for qq in range(M - 1)) and rank([C[M - 1], C[M]], q) <= 1
                if rank(C, q) <= 1: full1 += 1; types[classify(Counter(S), n, M, ep, ep * mp, mp, g, q)] += 1
            assert pair_ok == tried, (M, t, pair_ok, tried)
            if M == 2 and t == 1: assert full1 == tried and mp % 2 == 1, (t, full1, tried)            # the odd lift: every symmetric set certifies
            else: assert full1 == sum(v for k, v in types.items() if k.startswith(('free', 'pinned', 'sub'))), (M, t, dict(types))   # else only through rotation
            print(f"M={M} lift t={t}: sigma-symmetric sets: row pairs collinear on {pair_ok}/{tried}; full configuration collinear on {full1}/{tried}, types {dict(types)}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
