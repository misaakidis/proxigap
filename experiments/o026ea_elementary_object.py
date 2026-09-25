#!/usr/bin/env python3
r"""O026ea -- THE ELEMENTARY OBJECT, FOR ANY LINE: the weighted wave f_gamma = (u + gamma w) . V_T on the polygon, and Def. 4.3
as the vanishing of its first a Fourier coefficients; its fold (fibre sum / twisted fibre difference, even / odd coefficients,
gaps halving); and the structured line as one evaluation atom plus the ends atom   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 67; core note THE_PHASE_MATRIX section 10.  Runtime ~2 min.

 (a) [P] For any words u, w on mu_n with syndromes s_l(u) = sum_x u(x) x^l:  (H_u v_T)_j = sum_x u(x) V_T(x) x^j, the j-th Fourier
     coefficient (over mu_n) of the pointwise product u . V_T.  Hence
         gamma is bad at rung a  <=>  some t-set T has  F_j[(u + gamma w) V_T] = 0 for j < a   (and not both words' parts zero):
     THE FIRST a HARMONICS OF THE WEIGHTED WAVE VANISH.  V_T(e^{i theta}) is the chord product with phase; the words weight it.
     Verified on 400 certificates of the structured line, 2000 of a generic carrier line, 2000 of a two-atom line.
 (b) [P] THE FOLD.  f^+(w) = f(sqrt w) + f(-sqrt w), f^x(w) = sqrt w (f(sqrt w) - f(-sqrt w)):  F_{2k}[f] = F_k[f^+], F_{2k+1}[f] = F_k[f^x].
     A gap of length a in f becomes gaps of length ceil(a/2), floor(a/2) in f^+, f^x on the horizon (chain note (I1): the fold
     halves position and length); the wave folds by V_T(z) V_T(-z) = +- V_{T^2}(z^2); each word folds to two horizon words.
 (c) [D] THE ATOM.  By partial fractions sum_l s_l(u) z^{-l-1} = sum_x u(x)/(z - x): every word is a superposition of evaluation
     atoms, one per polygon point, and its certificate functional is the u-weighted sum of the atoms' (V_T(x) x^j)_j.  The
     structured line is one evaluation atom at the folded point (poles at the M lifts, section 59.3) plus the ends atom (poles
     at 0 and infinity); its certificate is the remainder form of section 66.  The two-mechanism classification used the
     atom's single pole divisor; for a superposition of atoms it is open.
 (d) [D] THE LINK.  A line of words is a pencil of weightings of one wave on the circle; the polygon is the circle sampled at
     n points; the fold doubles the angle on the circle and splits the pencil into quadratures on the line of words; the two
     mechanisms are the circle's two symmetry types (rotation, reflection) acting on the wave, seen through the sampling.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import build, Q

if __name__ == "__main__":
    t0 = time.time(); n, N, a, M = 32, 16, 3, 2; D = n - N; h = n // 2
    g = ns.order_n_elt(n, Q); pts = [pow(g, i, Q) for i in range(n)]; ninv = pow(n, Q - 2, Q)
    word = lambda sig: [sum(sig[l] * pow(pts[i], (-l) % n, Q) for l in range(D)) % Q * ninv % Q for i in range(n)]
    def V(T, x):
        v = 1
        for s in T: v = v * (x - pts[s]) % Q
        return v
    lines = {}
    g1, mp, (su, sw), res1, C1 = build(n, N, a, M, [0], 1); lines["structured"] = ((su, sw), C1, 400)
    gen = ns.reduce_line(ns.exact_line(n, N, M, [0], ns.INT(n, (1, 3, -2, 5, 2, -1, 4, 1)), ns.INT(n, (2, -1, 4, 1, 3, 3, -2, 5))), g, Q)
    res, certs = ns.run(n, N, a, Q, [gen], dump=True, g=g); lines["generic carrier"] = (gen, [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]], 2000)
    two = ([pow(g, 3 * l, Q) for l in range(D)], [pow(g, 10 * l, Q) for l in range(D)])
    res, certs = ns.run(n, N, a, Q, [two], dump=True, g=g); lines["two atoms"] = (two, [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]], 2000)
    for name, ((s_u, s_w), C, k) in lines.items():
        u, w = word(s_u), word(s_w)
        assert all(sum(u[i] * pow(pts[i], l, Q) for i in range(n)) % Q == s_u[l] for l in range(D))
        ok = okf = 0
        for T, gm in random.Random(2).sample(C, min(k, len(C))):
            f = [((u[i] + gm * w[i]) % Q) * V(T, pts[i]) % Q for i in range(n)]
            F = [sum(f[i] * pow(pts[i], j, Q) for i in range(n)) % Q for j in range(n)]
            ok += all(F[j] == 0 for j in range(a)) and all(f[s] == 0 for s in T)
            fp = [(f[i] + f[i + h]) % Q for i in range(h)]; fx = [pts[i] * (f[i] - f[i + h]) % Q for i in range(h)]; wv = [pow(pts[i], 2, Q) for i in range(h)]
            okf += all(F[2 * q] == sum(fp[i] * pow(wv[i], q, Q) for i in range(h)) % Q and F[2 * q + 1] == sum(fx[i] * pow(wv[i], q, Q) for i in range(h)) % Q for q in range(h))
            # (b) gap halving: coefficients 0..a-1 of f zero => coefficients 0..ceil(a/2)-1 of f^+ and 0..floor(a/2)-1 of f^x zero
            assert all(F[2 * q] == 0 for q in range((a + 1) // 2)) and all(F[2 * q + 1] == 0 for q in range(a // 2))
        assert ok == okf == min(k, len(C)), (name, ok, okf)
        print(f"{name}: weighted-wave form and its fold on {ok}/{min(k, len(C))} certificates  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
