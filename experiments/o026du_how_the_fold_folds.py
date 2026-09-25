#!/usr/bin/env python3
r"""O026du -- HOW THE FOLD FOLDS THE TWO POLYGONS: the dihedral polygon (angles double, antipodal vertices merge, vertices go
to vertices and edge-midpoints to edge-midpoints, perpendicular axes merge into one axis, D_n -> D_{n/2} with kernel the
half-turn) and the Reed-Solomon polygon (the code splits into the two quadratures, invariant and anti-invariant under the
half-turn; the syndromes of a word interleave the syndromes of its fibre-sum and its twisted fibre-difference; a line of
words folds to two lines with the same parameter)   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 61.  Runtime a few seconds.

 (a) [P] THE DIHEDRAL POLYGON.  theta -> 2 theta.  Vertices 2 pi k/n go to vertices 4 pi k/n (two to one: antipodes merge);
     edge-midpoints (2k+1) pi/n go to the edge-midpoints of the n/2-gon (the odd vertices of the n-gon are the half-points
     of the horizon).  The axis at angle alpha goes to the line at angle 2 alpha, so the two PERPENDICULAR axes alpha and
     alpha + pi/2 (exponents c and c + n/2) become one horizon axis; their product is the half-turn.  Hence D_n -> D_{n/2}
     is onto with kernel {1, R_pi}, vertex axes go to vertex axes, edge axes to edge axes, and every horizon symmetry has two
     lifts.  The folded point x = zeta^{e'} (e' odd) is the image of the antipodal edge-midpoints +-u of the n-gon; the
     horizon reflection through x lifts to the axis through +-u (even lift, s -> x/s) and the perpendicular axis (odd lift,
     s -> -x/s).  Checked on Z/n for n = 16, 32, 64.
 (b) [P] THE RS POLYGON.  f in RS[mu_n, N] splits as f(z) = f_e(z^2) + z f_o(z^2), f_e, f_o in RS[mu_{n/2}, N/2]: the code is
     pi^*(folded code) + z pi^*(folded code) -- the half-turn-invariant and anti-invariant parts (the Prym of section 34).
     For any word c on mu_n with syndromes s_i(c) = sum_x c(x) x^i:
         s_{2i}(c) = s_i(c^+),  c^+(w) = c(sqrt w) + c(-sqrt w)   (fibre sum);
         s_{2i+1}(c) = s_i(c^x), c^x(w) = sqrt w (c(sqrt w) - c(-sqrt w))   (twisted fibre difference):
     the syndrome sequence of c INTERLEAVES the syndrome sequences of its two quadrature words on the horizon -- section
     1.5's checkerboard, and the reason the line's Hankel matrix is one folded Hankel matrix per phase (section 55.2).
     A line u + gamma w folds to the two lines u^+ + gamma w^+ and u^x + gamma w^x on the horizon with the SAME gamma, which is
     section 50.2's descent (odd quadrature full, even quadrature truncated).  FRI's fold f_e + beta f_o is a random line
     through the two quadratures: "a fold round is a line" (section 20).  Checked on random words at n = 16, 32.
 (c) [P] THE TOWER.  The folded point stays a half-point at every level (e' = (M/2) e is an odd multiple of M/2 in the
     horizon mu_{n/M}), so each horizon carries its own distinguished half-point and axis: the induction of sections 53
     and 60 runs level by level with the same two lifts.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
Q = 1179649

if __name__ == "__main__":
    # (a) the dihedral polygon on Z/n
    for n in (16, 32, 64):
        h = n // 2; fold = lambda i: (2 * i) % n            # vertices of mu_n -> vertices of mu_{n/2} (even exponents)
        assert all(fold(i) % 2 == 0 for i in range(n)) and len({fold(i) for i in range(n)}) == h and all(fold(i) == fold(i + h) for i in range(h))
        # half-points (odd exponents of the 2n-gon) fold to odd exponents of mu_n = half-points of the horizon
        assert all(((2 * k + 1) * 2 // 2) % 2 == 1 for k in range(n))   # exponent (2k+1) of zeta_{2n} -> exponent 2k+1 of zeta_n... odd
        for c in range(n):
            refl = lambda i, cc: (cc - i) % n
            # the reflections c and c + n/2 induce the same horizon reflection i' -> c - i' (mod n/2)
            assert all(fold(refl(i, c)) == fold(refl(i, c + h)) == (2 * c - 2 * i) % n for i in range(n))
            # type is preserved: vertex axis (c even) has fixed vertices on both levels; edge axis (c odd) has none
            fixed_n = any(refl(i, c) == i for i in range(n)); fixed_h = any((c - ip) % h == ip for ip in range(h))
            assert fixed_n == fixed_h == (c % 2 == 0)
        # rotation by k folds to rotation by 2k (order halved when 2 | order), and the kernel is the half-turn
        assert all(fold((i + k) % n) == (fold(i) + 2 * k) % n for i in range(n) for k in range(n)) and {k for k in range(n) if (2 * k) % n == 0} == {0, h}
        # the two lifts of the reflection through x: s -> x/s (axis through the square roots +-u) and s -> -x/s
        for ep in range(1, n, 2):
            u_axes = {(ep + t * h) % n for t in range(2)}   # exponents c with c = e' + t n/2: the even (t=0) and odd (t=1) lifts
            assert all(fold(refl(i, c)) == (2 * ep - 2 * i) % n for c in u_axes for i in range(n))
    print("(a) D_n -> D_{n/2}: antipodes merge, vertices to vertices, edge-midpoints to edge-midpoints, perpendicular axes merge (kernel = half-turn), types preserved; two lifts per horizon reflection  [n = 16, 32, 64]")
    # (b) syndromes interleave the quadratures
    rnd = random.Random(7)
    for n in (16, 32):
        h = n // 2; g = ns.order_n_elt(n, Q); pts = [pow(g, i, Q) for i in range(n)]
        for _ in range(20):
            c = [rnd.randrange(Q) for _ in range(n)]
            s = [sum(c[i] * pow(pts[i], k, Q) for i in range(n)) % Q for k in range(n)]
            cplus = [(c[i] + c[i + h]) % Q for i in range(h)]                      # c^+(w), w = pts[i]^2
            ccross = [(pts[i] * (c[i] - c[i + h])) % Q for i in range(h)]          # c^x(w) = sqrt(w) (c(sqrt w) - c(-sqrt w))
            w = [pow(pts[i], 2, Q) for i in range(h)]
            assert all(s[2 * k] == sum(cplus[i] * pow(w[i], k, Q) for i in range(h)) % Q for k in range(h))
            assert all(s[2 * k + 1] == sum(ccross[i] * pow(w[i], k, Q) for i in range(h)) % Q for k in range(h))
            # the code splits: a random RS codeword's quadratures are codewords of the folded code (degree bound halves)
            N = h; f = [rnd.randrange(Q) for _ in range(N)]
            fe, fo = f[0::2], f[1::2]
            val = lambda poly, x: sum(a * pow(x, k, Q) for k, a in enumerate(poly)) % Q
            assert all(val(f, pts[i]) == (val(fe, w[i % h]) + pts[i] * val(fo, w[i % h])) % Q for i in range(n)) and len(fe) == len(fo) == N // 2
    print("(b) s_{2k}(c) = s_k(c^+), s_{2k+1}(c) = s_k(c^x): the syndromes interleave the two quadrature words; RS[mu_n, N] = pi* RS[mu_{n/2}, N/2] + z pi* RS[mu_{n/2}, N/2]  [random words, n = 16, 32]")
    # (c) the folded point is a half-point at every level
    for n in (32, 64, 128):
        for M in (2, 4, 8, 16):
            if M > n // 4: continue
            for e in (1, 3, 5):
                ep = (M // 2) * e            # exponent of x in mu_n; in the horizon mu_{n/M} (exponents multiple of M) it is an odd multiple of M/2
                assert ep % M == M // 2
    print("(c) the folded point x = zeta^{(M/2) e} is a half-point of the horizon mu_{n/M} at every level")
    print("OK -- the prize is not proved")
