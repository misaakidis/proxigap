"""Sector pencils of mu_4 with quotient excess 1 have exactly N/4 bad challenges (scroll note, section 42).

w = 8, t = 4 (c = 4), p = 65537.  Syndromes a, b supported on one residue class of the index mod 4 (two indices), so the
quotient has w' = 2, t' = 1, c' = 1, and the invariant supports are the N/4 cosets of mu_4.
Claims asserted:
  [P] every invariant support pi^{-1}(T') is bad at the challenge z = -<Lambda_T', a'>/<Lambda_T', b'>; for t' = 1 this
      is a Moebius function of the coset, so the N/4 challenges are distinct.
  [T] N = 16, 32, 64, both classes, 5 random pencils each: no correlated agreement at t errors and exactly N/4 bad
      challenges, all singletons (30 of 30).
Runtime: about 20 seconds.
"""
import os
import importlib.util, itertools, sys, numpy as np
from collections import Counter
_sp = importlib.util.spec_from_file_location("zzf", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zzf_sector_pencils.py")); _mod = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_mod); G = vars(_mod)
def setp(N, k, t):
    for d in (G, G["g"], vars(G["g"]["_m"])): d.update(N=N, k=k, t=t, w=N - k, c=N - k - t)
    G["Ts"] = list(itertools.combinations(range(N), t)); G["g"]["Ts"] = G["Ts"]
p = 65537; rng = np.random.default_rng(11)
for N in (16, 32, 64):
    k, t = N - 8, 4; setp(N, k, t); g = G["g"]; w = 8
    gg = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(gg, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; At = g["build"](X, p, t)
    for cls in (0, 1):
        idx = [j for j in range(w) if (j + 1) % 4 == cls]; hist = Counter(); inv = Counter()
        for _ in range(5):
            a = np.zeros(w, dtype=np.int64); b = np.zeros(w, dtype=np.int64); a[idx] = rng.integers(1, p, len(idx)); b[idx] = rng.integers(1, p, len(idx))
            if (((At @ a) % p == 0).all(1) & ((At @ b) % p == 0).all(1)).any(): hist["CA"] += 1; continue
            M, sigma, r, slack, info = g["analyse"](X, At, G["Ts"], a, b, p); hist[(M, sigma, r)] += 1
        assert dict(hist) == {(N // 4, N // 4, 0): 5}, hist
        print(f"N={N} class {cls}: cosets of mu_4 = {N // 4};  (M, sigma, r) -> count {dict(hist)}", flush=True)
print("PASS")
