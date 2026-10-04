import numpy as np, itertools
Gc = np.load('phi7_coeffs.npy')
supp = np.argwhere(Gc != 0); A = supp - 4; coef = Gc[tuple(supp.T)]
rng = np.random.default_rng(5)
def face(l):
    l = np.asarray(l); v = A @ l; mx = v.max(); idx = np.flatnonzero(v == mx); return A[idx], coef[idx], mx
def evalp(Al, cl, sig): return np.sum(cl * np.prod(sig[None, :] ** Al, axis=1))
def rnd(k): return np.exp(2j * np.pi * rng.random(k)) * np.exp(rng.normal(0, 0.25, k))
# (a) top pair (1,2) positive, third (3) negative, bottom pair (6,7): both signs
for l in ((6, 6, -5, 3, 2, 1, 1), (6, 6, -5, 3, 2, -1, -1), (6, 6, -5, 4, 3, -1, -1), (6, 6, -5, 3, 2, -2, -2)):
    Al, cl, mx = face(l)
    base = Al[np.lexsort(Al.T[::-1])][0]
    rel = Al - base
    print("(a) l =", l, " max", mx, " face size", len(Al), " monomials rel. to base", base.tolist(), ":", [(r.tolist(), int(c.imag)) for r, c in zip(rel, cl)])
# (b) killed tie at (2,3) equal signs, plus another tied pair
for l in ((6, 4, 4, 2, 1, -1, -3), (6, 4, 4, 2, 2, -1, -3), (6, 4, 4, 2, 1, -3, -3), (6, 4, 4, -1, -1, -2, -3)):
    Al, cl, mx = face(l)
    print("(b) l =", l, " max", mx, " face size", len(Al))
    if len(Al) <= 40:
        base = Al[np.lexsort(Al.T[::-1])][0]; print("     rel monomials:", [((r - base).tolist(), int(c.imag)) for r, c in zip(Al, cl)])
    # restrict to couples sigma_3 = eps i sigma_2 (and, for the second tied pair, the analogous): test vanishing for each sign
    res = []
    for e1 in (1, -1):
        s = rnd(7); s[2] = e1 * 1j * s[1]
        res.append(f"{abs(evalp(Al, cl, s)):.2e}")
    print("     face value with sigma_3 = +-i sigma_2:", res)
# (c) the near-certificate torus: variables (1,17,33,49,5,37,9) = indices 0..6
#     sigma_1 free, sigma_17 = zeta_8^{odd} sigma_1, sigma_33 = +-i sigma_1, sigma_49 = +-i sigma_17, sigma_5 free, sigma_37 = +-i sigma_5, sigma_9 free
z8 = np.exp(1j * np.pi / 4)
print("(c) Phi_7 on the 32 cosets of the near-certificate torus (min |Phi| over 3 random points each):")
worst = []
for j, e33, e49, e37 in itertools.product((1, 3, 5, 7), (1, -1), (1, -1), (1, -1)):
    vals = []
    for _ in range(3):
        f = rnd(3); s = np.zeros(7, dtype=complex)
        s[0] = f[0]; s[1] = z8 ** j * f[0]; s[2] = e33 * 1j * f[0]; s[3] = e49 * 1j * s[1]; s[4] = f[1]; s[5] = e37 * 1j * f[1]; s[6] = f[2]
        vals.append(abs(evalp(A, coef, s)))
    worst.append((min(vals), (j, e33, e49, e37)))
worst.sort(); print("    smallest |Phi| over the 32 cosets:", [(f"{v:.3e}", p) for v, p in worst[:4]], " largest:", f"{worst[-1][0]:.3e}")
# faces exposed by the family's orthogonal directions (a,a,a,a,b,b,c): sizes and vanishing on the cosets
for l in ((1, 1, 1, 1, 0, 0, -1), (1, 1, 1, 1, -1, -1, 0), (0, 0, 0, 0, 1, 1, -1), (2, 2, 2, 2, 1, 1, 0), (-1, -1, -1, -1, 1, 1, 0), (1, 1, 1, 1, 2, 2, 0), (3, 3, 3, 3, 1, 1, -2)):
    Al, cl, mx = face(l)
    mins = []
    for j, e33, e49, e37 in itertools.product((1, 3, 5, 7), (1, -1), (1, -1), (1, -1)):
        f = rnd(3); s = np.zeros(7, dtype=complex)
        s[0] = f[0]; s[1] = z8 ** j * f[0]; s[2] = e33 * 1j * f[0]; s[3] = e49 * 1j * s[1]; s[4] = f[1]; s[5] = e37 * 1j * f[1]; s[6] = f[2]
        mins.append(abs(evalp(Al, cl, s)))
    print(f"    face l={l}: max {mx}, size {len(Al)}, min over 32 cosets of |Phi_face| = {min(mins):.3e}, #cosets with |.| < 1e-9: {sum(1 for m in mins if m < 1e-9)}")
