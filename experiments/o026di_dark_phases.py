#!/usr/bin/env python3
r"""O026di -- THE ROWS OF THE STRUCTURED LINE ARE POLYPHASE COMPONENTS OF THE HOLE-COMPLETED LOCATOR; STRATA ARE
DARK PHASES; THE RUNG-3 PIN DOES NOT LIFT TO RUNG 5  [P] + [T] + [X].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 49.  ns1011's exact engine; runtime ~60 s.

Setting.  Rung a = M + 1, D = n - N, t = N - a = D - M - 1, carrier c(x) = prod_{r in R}(x - zeta^r) padded to length M,
folded syndromes s^u_i = zeta^{e' i} (e' = (M/2) e), s^w = e_0 + zeta^{m'} e_{m'}, m' = D/M - 1.  For a t-set T put
P := c . V_T, the locator of the hole-completed set T u R (deg P = t + |R|).  Then, exactly:

 (a) [P]  W_j = P_{M-1-j} + zeta^{m'} P_{D-1-j}        (j = 0..M;  P_l := 0 outside [0, deg P])
          U_j = sum_i zeta^{e' i} P_{M i + M-1-j}       -- the (M-1-j)-th POLYPHASE component of P at the folded point.
     Rows 0 and M carry the same phase M-1 (U_M = zeta^{e'} U_0).  At M = 2 this is section 48.2 verbatim
     (W_1 = P_0 + zeta^{m'} P_{D-2}, P_{D-2} = 1 for a one-root carrier).  Verified on every certificate of five lines.
 (b) [D]  A phase p is DARK for T when P_{p + M i} = 0 for all i; then its row(s) are hidden automatically.  Section 48's
          trichotomy at M = 2 is: B = phase 1 dark (P even = antipodal), A = no dark phase, C = row of phase 0 hidden
          WITHOUT darkness (phase 0 holds the leading coefficient) -- two linear conditions, one of them the pin.
 (c) [T]  (32,16,5), M = 4, full carrier R = {0,1,2}: 613 certificates, 46 gammas.  EVERY certificate has phase 3 dark
          (P_3 = P_7 = P_11 = 0): 588 certificates on 46 gammas with phases {0,1,2} live, 25 on 16 gammas with phases {1,3}
          dark (= P even = T u R antipodally closed; 15 antipodal-only gammas + 1 clique gamma).  No certificate has all
          five rows live; no stratum hides the phase-0 row; the constant term takes 32 distinct values.
 (d) [X]  Hence section 48.5's (Pin) -- "the twist stratum hides the odd-class rows and pins the constant term" -- is
          FALSE at rung 5 as stated: the hidden phase is the TOP phase (M-1), not phase 0, and hiding it darkens three
          coefficients instead of pinning one.  What lifts is (a)-(b): strata are dark-phase patterns of the
          hole-completed locator.  The M = 2 pin is the special case in which the hidden phase carries the leading
          coefficient and so cannot be dark.
 (e) [T]  The padded one-root carrier at M = 4 (the literal M-lift of the rung-3 line) carries ONLY the 21 clique
          certificates (phases 1,2,3 dark), for e = 1, 3 and for both twist positions of s^w: no twist stratum at all.
          The corpus's (32,16,5) line with 26 = 16 + 10 (section 8.5, 18746 certificates) is not this line and its
          construction is not in ns1011; it is not reproduced here.

Nothing here bounds the prize census.  The prize is not proved.
"""
import sys, os
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns

Q = 1179649

def build(n, N, a, M, roots, e, twist_at=None):
    D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, Q)
    tw = mp if twist_at is None else twist_at
    fW = [ns.add(x, ns.mulmono(n, y, mp)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, tw))]
    line = ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW)
    red = ns.reduce_line(line, g, Q)
    res, certs = ns.run(n, N, a, Q, [red], dump=True, g=g)
    return g, mp, red, res[0], [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]

def poly_from_roots(idx, g):
    v = [1]
    for i in idx:
        x = pow(g, i, Q); v = [((v[k - 1] if k else 0) - x * (v[k] if k < len(v) else 0)) % Q for k in range(len(v) + 1)]
    return v

def analyse(n, N, a, M, roots, e, twist_at=None):
    g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e, twist_at)
    D = n - N; t = N - a; ep = (M // 2) * e; h = n // 2
    strata = Counter(); strata_g = defaultdict(set); v0s = set(); live_all = 0
    for T, gm in C:
        v = poly_from_roots(sorted(T), g); v0s.add(v[0])
        U = [sum(v[k] * su[j + k] for k in range(t + 1)) % Q for j in range(a)]
        W = [sum(v[k] * sw[j + k] for k in range(t + 1)) % Q for j in range(a)]
        assert all((U[j] + gm * W[j]) % Q == 0 for j in range(a))
        P = poly_from_roots(sorted(T) + list(roots), g) if not (set(roots) & T) else None
        if P is None:   # a hole inside T: P = c V_T has a double root; build it as a product
            c = poly_from_roots(list(roots), g); P = [0] * (len(c) + len(v) - 1)
            for i, ci in enumerate(c):
                for k, vk in enumerate(v): P[i + k] = (P[i + k] + ci * vk) % Q
        Pc = lambda l: P[l] if 0 <= l < len(P) else 0
        if twist_at is None:
            for j in range(a):   # (a) the row formula
                assert W[j] == (Pc(M - 1 - j) + pow(g, mp, Q) * Pc(D - 1 - j)) % Q, ("W", j)
                assert U[j] == sum(pow(g, ep * i, Q) * Pc(M * i + M - 1 - j) for i in range(D // M)) % Q, ("U", j)
        dark = tuple(p for p in range(M) if all(Pc(p + M * i) == 0 for i in range(len(P) // M + 1)))
        strata[dark] += 1; strata_g[dark].add(gm)
        live_all += all(U[j] or W[j] for j in range(a))
    per = lambda S, m: all(((x + n // m) % n) in S for x in S)
    byg = defaultdict(list)
    for T, gm in C: byg[gm].append(T)
    cl4 = {gm for gm, Ts in byg.items() if any(per(T | set(roots), M) for T in Ts)}
    cl2 = {gm for gm, Ts in byg.items() if any(per(T | set(roots), 2) for T in Ts)}
    return dict(nbad=nbad, ncert=ncert, strata={k: (c, len(strata_g[k])) for k, c in strata.items()}, v0=len(v0s),
                live_all=live_all, cliques=len(cl4), antipodal_only=len(cl2 - cl4), other=len(byg) - len(cl2 | cl4))

if __name__ == "__main__":
    # (a),(b) at M = 2: the row formula and section 48's trichotomy as dark phases
    R = analyse(16, 8, 3, 2, [0], 1)
    assert (R['nbad'], R['ncert']) == (26, 138) and R['strata'] == {(1,): (21, 16), (): (117, 16)}, R['strata']
    R = analyse(32, 16, 3, 2, [0], 1)
    assert (R['nbad'], R['ncert']) == (6271, 55310) and R['strata'][(1,)][0] == 5005 and R['strata'][()][0] == 50305, R['strata']
    R = analyse(32, 16, 3, 2, [1], 1); assert R['strata'][(1,)][0] == 5005
    print("(a,b) M=2: row formula W_j = P_{1-j} + z^{m'}P_{D-1-j}, U_j = polyphase(1-j) verified on 138 + 55310 + 55310 certificates;"
          " dark phase 1 = antipodal family (21, 5005); the twist stratum has NO dark phase")
    # (c),(d) rung 5, full carrier
    R = analyse(32, 16, 5, 4, [0, 1, 2], 1)
    assert (R['nbad'], R['ncert']) == (46, 613), (R['nbad'], R['ncert'])
    assert R['strata'] == {(3,): (588, 46), (1, 3): (25, 16)}, R['strata']
    assert R['live_all'] == 0 and R['v0'] == 32 and (R['cliques'], R['antipodal_only'], R['other']) == (1, 15, 30), R
    print("(c) (32,16,5) carrier {0,1,2}: 613 certs / 46 gammas; phase 3 dark on ALL; {3} dark: 588 on 46; {1,3} dark: 25 on 16;"
          " no certificate with five live rows; constant term takes 32 values -> (d) [X] (Pin) does not lift")
    # (e) the padded one-root carrier at M = 4: cliques only, for e = 1, 3 and both twist positions
    for e in (1, 3):
        for tw in (None, 1):
            R = analyse(32, 16, 5, 4, [0], e, tw)
            assert (R['nbad'], R['ncert']) == (21, 21) and R['strata'] == {(1, 2, 3): (21, 21)}, (e, tw, R)
    print("(e) padded one-root carrier at M=4: exactly the 21 clique certificates (phases 1,2,3 dark), no twist stratum")
    print("OK -- the prize is not proved")
