# Blind predictions, written before any symbolic-power run (2026-11-23)

Object: I = I_U, U = union of the C(N,2) secant lines of nu(x) = (x, x^2, ..., x^D), x in L, |L| = N, e = 2.
Measured: alpha(I^(m)) = least degree of a nonzero form vanishing to order m on U, and dim (I^(m))_d near it.

P0 (validation of the code, from cutout.py, smooth (N,D,e) = (8,4,2)):
    dim I_7, I_8, I_9 = 2, 16, 40;  dim I^(2)_14, _15, _16 = 3, 40, 100.

P1 (mechanism, refutable): for the smooth domain (8,4,2), alpha(I^(m))/m < 7 for some m in [3, 6],
    and alpha(I^(m))/m is non-increasing in m.

P2 (domain dependence): for every m tested, alpha(I^(m)) for a random 8-point domain is >= the smooth value,
    and strictly greater for at least one m.

P3 (refutation condition): if alpha(I^(m)) = 7m for every m <= 6 and dim (I^(m))_{7m} = m + 1 (= dim Sym^m of
    the two degree-7 forms), then at this horizon there are no unexpected symbolic forms and the mechanism has
    no support here (it may still hold for larger a; the horizon a = 2 is the weakest test).

No closed-form LP prediction: the block-sum system is binomial in Fourier coordinates, but I did not derive its
polytope LP before running; P1-P3 are qualitative.
