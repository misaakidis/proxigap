#!/usr/bin/env python3
r"""O026dt -- THE DIHEDRAL INDUCTION FROM THE HORIZON, IN TRIGONOMETRIC FORM: rotations give the periodic strata and
reflections the non-periodic ones; the fold maps D_n onto D_{n/2} with kernel the deck involution, so every horizon symmetry
lifts in M ways at level M (a character of the deck group chooses the sheet); the reflection identity pairs phase q with
phase 2p - q, self-paired phases are hidden by the parity factor and swapped phases agree iff the twist phase is the m'-th
power of the folded point (zeta^j = x^{m'}); hence the reflection stratum exists at M = 4 exactly on the line j = m' e'
(mod n) -- verified: 75 + 75 + 67 mirror certificates there, 0 on every other twist phase   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 60.  Runtime ~4 min (eight engine runs at (32,16,5)).

 (a) [P] THE FOLD OF THE DIHEDRAL GROUP.  theta -> 2 theta sends the rotation by 2 pi k/n to the rotation by 4 pi k/n and the
     reflection theta -> c - theta to theta' -> 2c - theta': D_n -> D_{n/2}, onto, kernel {1, R_pi}.  A mu_M-periodic set folds
     to a mu_{M/2}-periodic one (after log2 M folds, to a set of single points: the clique base G); the horizon reflection
     through the folded point x lifts to the M reflections kappa = e + t n/M (t in Z/M), one per character of the deck group.
 (b) [P] THE REFLECTION IDENTITY ACROSS PHASES.  F mirror about kappa with p pairs: F_{2p-k} = zeta^{kappa (k-p)} F_k.  Phase q
     of F is paired with phase 2p - q (mod M); when zeta^{kappa M} = x^2 (the lifts of the horizon reflection through x)
         Q_{2p-q}(x) = zeta^{kappa (q-p)} x^I Q_q(x),   I = (2p - 2q)/M,
     and the ends of Q_{2p-q} are the reversed ends of Q_q.  A self-paired phase (2q = 2p mod M) has its evaluation multiplied
     by 1 + zeta^{(q-p)(kappa - e')}... = 1 + (-1)^{(q-p) t 2/M}-type factor, hidden iff that factor vanishes (at M = 2: t odd and p
     odd -- section 52.2); two swapped phases have the SAME base point iff  zeta^j = x^{m'}  (or a pin on one of them).
     At M = 2 the standard line has j = m' = m' e' (e' = 1): everything is automatic -- the dihedral stratum.  At M >= 4 e' is
     even, so x^{m'} is an even power and the standard line (j = m') can never satisfy zeta^j = x^{m'}: no reflection stratum
     on the corpus's rung-5 line, as the survey found.
 (c) [T] THE PREDICTION, TESTED.  (32,16,5), carrier {0,1,2}, m' = 3.  e = 1 (x = zeta^2, j* = 6) and e = 3 (x = zeta^6, j* = 18):
     among the 715 sets of 7 mirror pairs about kappa containing the three hole-pairs, the certificates number
         kappa = e + n/4, e + 3n/4 (odd lifts): 75, 75;   kappa = e + n/2: 67;   kappa = e: no candidate (a hole pairs with a hole);
     on the lines j = j*, and 0 for j in {j* + 16, j* + 4, 3} (e = 1) and {2, 22, 3} (e = 3).  The reflection stratum at M = 4
     is real and lives exactly on the line whose twist phase is the m'-th power of the folded point.  (75/715 = one further
     root-of-unity condition: the agreement of a swapped pair with the live self-paired phase.)
 (d) [T] The paired-phase identity Q_{2p-q}(x) = zeta^{kappa(q-p)} x^I Q_q(x) holds on every mirror certificate found in (c), and on
     the 4340 mirror certificates of (32,16,3) (M = 2, q = p - ... self-paired form).

The picture: periodic = rotation (deck group) strata, non-periodic = reflection strata, combined = block times residual, and
the induction from the horizon adds one character of the deck group per octave.  Nothing here bounds anything at the prize
parameters.  The prize is not proved.
"""
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import poly_from_roots, Q
from o026dj_octave_induction import polymul, ev

n, N, a, M, roots = 32, 16, 5, 4, [0, 1, 2]; D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, Q)

def certs(e, j):
    fW = [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    red = ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, Q)
    res, cc = ns.run(n, N, a, Q, [red], dump=True, g=g)
    return res[0], {frozenset(i for i in range(n) if m >> i & 1): gm for m, gm in cc[0]}

def mirror_candidates(kappa):
    pairs = list({frozenset({i, (kappa - i) % n}) for i in range(n)}); forced = [p for p in pairs if p & set(roots)]
    if len(forced) != 3: return []
    others = [p for p in pairs if p not in forced]
    return [frozenset().union(*forced, *ch) for ch in itertools.combinations(others, 4)]

if __name__ == "__main__":
    t0 = time.time(); want = {1: {6: (75, 75, 67), 22: (0, 0, 0), 10: (0, 0, 0), 3: (0, 0, 0)}, 3: {18: (75, 75, 67), 2: (0, 0, 0), 22: (0, 0, 0), 3: (0, 0, 0)}}
    for e, js in want.items():
        ep = (M // 2) * e; jstar = (mp * ep) % n; x = pow(g, ep, Q)
        assert jstar in js
        for j, w in js.items():
            (nbad, ncert), C = certs(e, j)
            Sset = {T | set(roots) for T in C if not (set(roots) & T)}
            hits = []
            for kappa in ((e + n // 4) % n, (e + 3 * n // 4) % n, (e + n // 2) % n):
                cand = mirror_candidates(kappa); hit = [S for S in cand if S in Sset]; hits.append(len(hit))
                # (d) the paired-phase identity on the mirror certificates: phases 0 <-> 2 (p = 7), I = (2p - 0 - 2)/4 ... general: Q_{2p-q}(x) = zeta^{kappa(q-p)} x^I Q_q(x)
                for S in hit:
                    P = poly_from_roots(sorted(S), g); p = len(S) // 2
                    Qs = [[P[q + M * i] for i in range((len(P) - q + M - 1) // M)] for q in range(M)]
                    for q in range(M):
                        q2 = (2 * p - q) % M; I = (2 * p - q - q2) // M
                        assert ev(Qs[q2], x) == (pow(g, (kappa * (q - p)) % n, Q) * pow(x, I, Q) * ev(Qs[q], x)) % Q, ("(d)", e, j, kappa, q)
            assert tuple(hits) == w, (e, j, hits, w)
            print(f"e={e} (x=zeta^{ep}, m'={mp}, j*={jstar}) j={j}{'=j*' if j == jstar else '   '}: mirror certificates about kappa = e+n/4, e+3n/4, e+n/2: {hits} of 715 each   [#Bad {nbad}, certs {ncert}]  [{time.time()-t0:.0f}s]")
    print("(a),(b) the reflection stratum at M = 4 exists exactly on the line zeta^j = x^(m'); the standard line (j = m') cannot satisfy it for M >= 4")
    print("OK -- the prize is not proved")
