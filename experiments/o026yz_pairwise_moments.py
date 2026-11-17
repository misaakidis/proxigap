"""Exact first and second moments of the number of bad challenges of a uniformly random pencil (scroll note, section 19).

Claims asserted:
  [P] for z != z' the map (a, b) -> (a + z b, a + z' b) is a bijection of F^{2w}, so the events "a + z b is the
      syndrome of a word of weight <= t" are pairwise independent of probability beta = B/p^w, and the number M of
      bad finite challenges has  E M = p beta,  Var M = p beta (1 - beta),  on any domain.
  [T] N = 16, k = 8, t = 5, 6000 uniformly random pencils per row: Var M / E M within 0.03 of 1 - E M / p and
      E M <= lambda = C(16, 5)/p^2, at p = 97 and 193, smooth domain and 16 random points.
  [T] the dimension count of section 16 is not a statement about every pencil: at p = 97 on the smooth domain a
      uniformly random pencil (no planted challenge) reaches M = 6, the Schubert number, within 6000 samples.
Runtime: about 40 seconds.
"""
import importlib.util, math, os
import numpy as np
_s = importlib.util.spec_from_file_location("zp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zp_adversarial_pencils.py"))
m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
N, t, w, c = m.N, m.t, m.w, m.c
if __name__ == "__main__":
    top = {}
    for p in (97, 193):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
        for name in ("smooth", "random"):
            rr = np.random.default_rng(50 + p)
            X = [pow(om, i, p) for i in range(N)] if name == "smooth" else [int(x) for x in rr.choice(np.arange(1, p), N, replace=False)]
            A = m.build(X, p, t); rng = np.random.default_rng(5)
            Ms = np.array([m.count_bad(A, rng.integers(0, p, w), rng.integers(0, p, w), p) for _ in range(6000)])
            mu, var, lam = Ms.mean(), Ms.var(), math.comb(N, t) / p ** (c - 1); top[(p, name)] = int(Ms.max())
            print(f"p={p:<4} {name:<7}: E M = {mu:.4f} (lambda = {lam:.4f}), Var/E = {var / mu:.4f}, 1 - E/p = {1 - mu / p:.4f}, max M = {Ms.max()}")
            assert mu <= lam and abs(var / mu - (1 - mu / p)) < 0.03
    assert top[(97, "smooth")] == 6
    print("PASS")
