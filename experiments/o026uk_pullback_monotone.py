#!/usr/bin/env python3
"""o026uk -- pull-back monotonicity of the MCA bad set in the conductor: a bad gamma on mu_{n'} is a bad gamma on mu_n at
the same distance, for every n' | n, with the coset-union stratum in bijection.  The level transfer hypothesis of the
mixed-stratum draft (notes/lanes/drafts/DRAFT_mixed_stratum_20261004.md section 7 item 4, "tower invariance") is not needed.

Runtime: about 2.5 min on one core (153 s; the 32-gon censuses at two primes dominate), stdlib + the repository modules
ns1011_squeezed_window.py and o026gb_mixed_stratum.py (gcc for their exact bad-gamma engine).

THE LEMMA (general first) [P] <any>.
  F any field with mu_n subset F, n = P n', pi: mu_n -> mu_{n'}, x -> x^P.  C' = RS[F, mu_{n'}, k'] (degree < k'),
  C = RS[F, mu_n, P k'] (same rate).  A line (U, W) of words on mu_{n'}; its pull-back (u, w) = (U(X^P), W(X^P)) on mu_n.
  For S2 subset mu_{n'} with |S2| >= k' and S = pi^{-1}(S2):
    (a)  U + gamma W agrees with a codeword of C' on S2   <=>   u + gamma w agrees with a codeword of C on S;
    (b)  (U, W) jointly close on S2 (Delta_{S2}((U,W), C'^{==2}) = 0)   <=>   (u, w) jointly close on S.
  Proof.  => in both: pull the codeword(s) back, A(X^P) has degree < P k', and u + gamma w is constant on fibres.
  <= (confinement): a codeword A of C has polyphase rows A = sum_{i<P} X^i A_i(X^P) with deg A_i < k'.  If A agrees with a
  fibre-constant word f(X^P) on pi^{-1}(S2), then on the fibre over y in S2 the polynomial sum_i A_i(y) T^i - f(y), of degree
  < P in T, has P roots, so A_i(y) = 0 for i >= 1 and A_0(y) = f(y).  A_i vanishes on S2 and |S2| >= k' > deg A_i, so A_i = 0:
  A = A_0(X^P) with A_0 in C' agreeing with f on S2.  Apply to f = U + gamma W (a) and to f = U, f = W separately (b).
  Consequences.  (i) gamma bad for (U, W) at agreement k' + a' (Def. 4.3, witness S2, the correlated-agreement exclusion is
  on the SAME set S2 -- the definition is per set, paper l. 1122) => gamma bad for (u, w) at agreement P(k' + a'), i.e. rung
  P a', same delta = 1 - (k' + a')/n'.  (ii) The mu_P-invariant witnesses of (u, w) at rung P a' are exactly the pull-backs of
  the witnesses of (U, W) at rung a', with the same gamma: Bad_{n'}(a') subset Bad_n(P a'), coset-union stratum in bijection.
  (iii) with one-rung monotonicity (spine item 4) eps_mca(C, delta) >= eps_mca(C', delta) for every delta.
  Hypotheses actually used: pi^* C' subset C; the polyphase rows of C lie in C' (k = P k' exactly; k = P k' + c works when
  ceil(c/P) <= a'); |S2| >= k'.  Nothing about the field, the characteristic, or 2-powers.
  Note: T2 transport (THE_PROOF_CHAIN_20260920 T2, carrier c = 1) is the case a' = 1; framework section 392.1 (confinement) is the
  same proof read downward (witness at level n -> witness at level n/m); here it is read upward.

CLAIMS (each an assert):
 P1 [P] by exact computation at the horizon, q = 1179649 and q = 268435649 (both = 1 mod 32): the level-2 structured line of
     ns1011 T2 on the 16-gon (carrier X - 1, folded point x = zeta_16, twist j = m' e' = 3, rate 1/2), rung 3: BAD = 26 on 138
     certificates (o026gb G1).  Its pull-back along X -> X^2 to the 32-gon -- carrier X^2 - 1 (roots at indices 0, 16), folded
     point zeta_16 = zeta_32^2 (e' = 2), twist j = m' e' = 3 * 2 = 6, folded syndrome length D/M = 16/4 = 4 so m' = 3 --
     at rung 6 = 2 * 3: BAD = 26, the mu_2-invariant certificates are exactly 138 and carry exactly the same 26 gamma; rung 5:
     BAD = 26 (monotone, no invariant set of odd size); rung 4 = 2 * 2: BAD = 32 = BAD of the 16-gon line at rung 2.
     The construction trap, recorded so it cannot recur: passing the folded syndrome length 8 (= D/2) instead of D/M = 4 keeps
     x^0..x^3 but truncates the twist term at index m' = 7 away, and the untwisted line has the generic BAD = C_1 = 21 at rung 6.
 P2 [T] one more octave, 16-gon -> 64-gon along X -> X^4 at rung 12 = 4 * 3, restricted to the mu_4-invariant hole sets
     (pull-backs of all C(16, 5) = 4368 five-subsets of the 16-gon): exactly 138 are rank-one certificates, with exactly the
     26 gamma of the 16-gon line; a full census (C(64, 20) sets) is out of reach and not needed for the lemma.
 P3 [P] the rung arithmetic: agreement 131 = 128 + 3 on mu_256 (delta = 1/2 - 3/256) pulls back along P = 2^20/256 = 4096 to
     agreement 4096 * 131 = 2^19 + 12288 on mu_{2^20}: rung 12288 >= 8193, same delta; rung 2 on mu_256 would give 8192 < 8193.
 P4 [D] the consequence as a number: #Bad >= 2^127 distinct gamma on the 256-gon at rung 3 gives, over F_r (log2 r = 254.857),
     eps_mca(RS[F_r, mu_{2^20}, 2^19], 1/2 - 3/256) >= 2^(127 - 254.857) = 2^-127.857 > 2^-128, at every rung <= 12288.
The count on the 256-gon itself (the draft's 2^143.08, lane X's 68 000-sample check) stays [M]/[C]; only the transfer
hypothesis is removed.  The prize is not proved.
"""
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as W
import o026gb_mixed_stratum as G

Q1, Q2 = 1179649, 268435649          # both = 1 mod 32; the second is the survey's cross-check prime


def pullback_line(n, N, P, roots, e=1, Dp=None):
    """the level-2 structured line on the (n/P)-gon pulled back along X -> X^P to the n-gon: carrier X^P - 1 (roots = the
    indices of mu_P), folded point zeta_{2n'} = zeta_n^P (e' = P e), twist j = m' e' with m' = D/M - 1, M = 2P.
    Dp overrides the folded syndrome length (only to exhibit the construction trap)."""
    M = 2 * P; D = n - N
    if Dp is None: Dp = D // M
    mp = Dp - 1; j = mp * (M // 2) * e
    fU = W.EV(n, M, Dp, e)
    fW = [W.add(x, W.mulmono(n, y, j)) for x, y in zip(W.E(n, Dp, 0), W.E(n, Dp, mp))]
    return W.exact_line(n, N, M, roots, fU, fW)


def census(n, N, a, line, q):
    g = W.order_n_elt(n, q); res, certs = W.run(n, N, a, q, [W.reduce_line(line, g, q)], dump=True, g=g)
    return res[0][0], certs[0]


def invariant(mask, n, P):
    """hole set (as a bit mask on the n-gon) is a union of mu_P-cosets"""
    s = n // P
    return all(((mask >> k) & 1) == ((mask >> ((k + s) % n)) & 1) for k in range(n))


def P1(q):
    base = G.line_for(16, 8)                                   # ns1011 T2 at n = 16: carrier X - 1, x = zeta_16, j = 3
    bad2, c2 = census(16, 8, 3, base, q); B2 = {gm for _, gm in c2}
    assert (bad2, len(c2)) == (26, 138), (bad2, len(c2))
    bad2r2, _ = census(16, 8, 2, base, q)
    pb = pullback_line(32, 16, 2, [0, 16])
    out = {}
    for a in (6, 5, 4):
        bad, certs = census(32, 16, a, pb, q); B = {gm for _, gm in certs}
        inv = [(m, gm) for m, gm in certs if invariant(m, 32, 2)]
        assert B2 <= B, a
        out[a] = (bad, len(certs), len(inv), len({gm for _, gm in inv}))
    assert out[6][0] == 26 and out[6][2] == 138 and out[6][3] == 26, out[6]
    inv6 = {gm for m, gm in census(32, 16, 6, pb, q)[1] if invariant(m, 32, 2)}
    assert inv6 == B2
    assert out[5][0] == 26 and out[5][2] == 0, out[5]
    assert out[4][0] == 32 == bad2r2 and out[4][2] > 0, (out[4], bad2r2)
    # the construction trap: folded length 8 instead of 4 drops the twist -> generic C_1 = 21
    trap = pullback_line(32, 16, 2, [0, 16], Dp=8)
    badt, ct = census(32, 16, 6, trap, q)
    assert badt == 21 == math.comb(7, 2) and len(ct) == 21, (badt, len(ct))
    print("P1 PASS  q=%d: 16-gon rung 3 BAD 26/138; pull-back to the 32-gon: rung 6 BAD %d (%d certs, %d invariant with %d gamma = Bad_2),"
          " rung 5 BAD %d, rung 4 BAD %d = rung 2 downstairs %d; twist-truncated construction gives BAD %d = C_1"
          % (q, out[6][0], out[6][1], out[6][2], out[6][3], out[5][0], out[4][0], bad2r2, badt))
    return B2


def P2(q, B2):
    n, N, P, a = 64, 32, 4, 12; g = W.order_n_elt(n, q)
    su, sw = W.reduce_line(pullback_line(n, N, P, [0, 16, 32, 48]), g, q)
    pts = [pow(g, k, q) for k in range(n)]
    import itertools
    ncert = 0; gam = set()
    for Tp in itertools.combinations(range(16), 5):
        T = [k for k in range(n) if (k % 16) in Tp]; assert len(T) == n - N - a
        U = list(su); V = list(sw)
        for k in T:
            xv = pts[k]
            U = [(U[j + 1] - xv * U[j]) % q for j in range(len(U) - 1)]
            V = [(V[j + 1] - xv * V[j]) % q for j in range(len(V) - 1)]
        U = U[:a]; V = V[:a]; j0 = next((j for j in range(a) if V[j]), None)
        if j0 is None: continue
        if any((U[j] * V[j0] - U[j0] * V[j]) % q for j in range(a)): continue
        ncert += 1; gam.add((-U[j0]) * pow(V[j0], q - 2, q) % q)
    assert ncert == 138 and gam == B2, (ncert, len(gam))
    print("P2 PASS  q=%d: 64-gon pull-back (X -> X^4) at rung 12, all %d mu_4-invariant hole sets: %d certificates, gamma set = Bad_2 (26)"
          % (q, math.comb(16, 5), ncert))


def P3():
    n, k, a = 256, 128, 3; nn, P = 2 ** 20, 2 ** 20 // 256
    agree = k + a; delta = 1 - agree / n
    big = P * agree; rung = big - nn // 2
    assert (agree, P, big, rung) == (131, 4096, 2 ** 19 + 12288, 12288)
    assert abs(delta - (0.5 - 3 / 256)) < 1e-15 and abs((1 - big / nn) - delta) < 1e-15
    assert rung >= 8193 and P * (k + 2) - nn // 2 == 8192 < 8193
    print("P3 PASS  agreement 131 on mu_256 -> agreement 2^19 + %d on mu_2^20: rung %d >= 8193, delta = %.5f; rung 2 would give 8192" % (rung, rung, delta))


def P4():
    log2r = 254.857; lg = 127 - log2r
    assert abs(lg + 127.857) < 1e-9 and lg > -128
    print("P4 PASS  #Bad >= 2^127 at rung 3 on mu_256  =>  eps_mca(deployed code, 0.48828) >= 2^%.3f > 2^-128" % lg)


if __name__ == "__main__":
    t0 = time.time()
    B2 = P1(Q1); B2b = P1(Q2)
    P2(Q1, B2); P2(Q2, B2b)
    P3(); P4()
    print("ALL PASS (%.0f s); the level-transfer hypothesis is not needed; the prize is not proved" % (time.time() - t0))
