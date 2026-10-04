# zero-set tests of the block-balanced faces: does the face polynomial vanish on (i) a merge in the top block, (ii) a merge in the bottom block,
# (iii) e_1(top block) = 0, (iv) e_3(top block) = 0, (v) e_1(bottom) = 0, (vi) e_3(bottom) = 0, (vii) a quarter-turn couple in the top block
import numpy as np, itertools
Gc = np.load('phi7_coeffs.npy'); supp = np.argwhere(Gc != 0); A = supp - 4; coef = Gc[tuple(supp.T)]
rng = np.random.default_rng(11)
def face(l):
    v = A @ np.asarray(l); mx = v.max(); idx = np.flatnonzero(v == mx); return A[idx], coef[idx], int(mx)
def ev(Al, cl, s): return abs(np.sum(cl * np.prod(s[None, :] ** Al, axis=1)))
def rnd(k): return np.exp(2j * np.pi * rng.random(k)) * np.exp(rng.normal(0, 0.25, k))
def tests(Al, cl, top, bot):
    out = {}
    s = rnd(7); out['generic'] = ev(Al, cl, s)
    s = rnd(7); s[top[1]] = -s[top[0]]; out['merge top'] = ev(Al, cl, s)
    s = rnd(7); s[bot[1]] = -s[bot[0]]; out['merge bot'] = ev(Al, cl, s)
    s = rnd(7); s[top[-1]] = -sum(s[i] for i in top[:-1]); out['e1 top=0'] = ev(Al, cl, s)
    s = rnd(7); s[bot[-1]] = -sum(s[i] for i in bot[:-1]); out['e1 bot=0'] = ev(Al, cl, s)
    # e3(top) = 0: solve for the last variable linearly: e3 = e3(rest) + x * e2(rest)
    s = rnd(7); r_ = [s[i] for i in top[:-1]]; e2 = sum(r_[i]*r_[j] for i in range(len(r_)) for j in range(i+1, len(r_))); e3 = sum(r_[i]*r_[j]*r_[k] for i in range(len(r_)) for j in range(i+1, len(r_)) for k in range(j+1, len(r_)))
    if abs(e2) > 1e-9: s[top[-1]] = -e3 / e2; out['e3 top=0'] = ev(Al, cl, s)
    s = rnd(7); r_ = [s[i] for i in bot[:-1]]; e2 = sum(r_[i]*r_[j] for i in range(len(r_)) for j in range(i+1, len(r_))); e3 = sum(r_[i]*r_[j]*r_[k] for i in range(len(r_)) for j in range(i+1, len(r_)) for k in range(j+1, len(r_)))
    if abs(e2) > 1e-9: s[bot[-1]] = -e3 / e2; out['e3 bot=0'] = ev(Al, cl, s)
    s = rnd(7); s[top[1]] = 1j * s[top[0]]; out['couple top'] = ev(Al, cl, s)
    s = rnd(7); s[bot[1]] = 1j * s[bot[0]]; out['couple bot'] = ev(Al, cl, s)
    return {k: f"{v:.1e}" for k, v in out.items()}
for a, b in ((1, 0), (2, 1), (1, 2), (1, -1), (-1, 1), (0, 1), (-1, -2), (-2, -1), (-1, 0), (0, -1)):
    l = (a,) * 4 + (b,) * 3; Al, cl, mx = face(l)
    print(f"(a,a,a,a,b,b,b) a={a:2d} b={b:2d}: max {mx:3d}, {len(Al):4d} monomials;", tests(Al, cl, [0, 1, 2, 3], [4, 5, 6]))
for a, b, c in ((2, 1, 3), (3, 1, 2), (2, 1, 0), (2, -1, 3), (2, -1, 1), (2, -1, -3), (-1, -2, 0), (1, -1, 0), (2, 1, -3), (-2, -3, -1)):
    l = (a,) * 3 + (b,) * 3 + (c,); Al, cl, mx = face(l)
    print(f"(a,a,a,b,b,b,c) a={a:2d} b={b:2d} c={c:2d}: max {mx:3d}, {len(Al):4d} monomials;", tests(Al, cl, [0, 1, 2], [3, 4, 5]))
