"""Sector pencils with quotient excess 1 have as many bad challenges as invariant supports (scroll note, section 39).

Palindromic pencils (both syndromes fixed by the twisted reflection x -> 1/x), w = 8, t = 5, p = 4001.  The palindromic
syndromes have dimension 4; an invariant error of weight 5 is two pairs {x, 1/x} and the fixed point, so the quotient
has t' = 3, c' = 1, and there are C(N/2 - 1, 2) invariant supports.
Claims asserted:
  [T] N = 16 (k = 8): prediction 21; every analysed pencil has between 14 and 26 bad challenges.
  [T] N = 32 (k = 24): prediction 105; every analysed pencil has between 85 and 110 bad challenges.
  [T] with t = 3 (quotient excess 2) no pencil with three or more points and lines is found at either size.
Runtime: about 3 minutes.
"""
import os
import itertools, math, sys, numpy as np
from collections import Counter
import importlib.util
_sp = importlib.util.spec_from_file_location("zzf", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zzf_sector_pencils.py")); _mod = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_mod); G = vars(_mod)
def setp(N, k, t):
    for d in (G, G["g"], vars(G["g"]["_m"])): d.update(N=N, k=k, t=t, w=N - k, c=N - k - t)
    G["Ts"] = list(itertools.combinations(range(N), t)); G["g"]["Ts"] = G["Ts"]
res = {}
for N, k, t, trials in ((16, 8, 5, 40), (16, 8, 3, 40), (32, 24, 5, 12), (32, 24, 3, 12)):
    setp(N, k, t); out = {}
    pairs = (N - 2) // 2; tq = (t - 1) // 2 + 1; cq = 4 - tq
    pred = math.comb(pairs, (t - 1) // 2)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): G["run"](4001, [("refl (+1,+1)", G["fam_ref"](1, 1), 2 if t == 5 else 1)], trials, out)
    line = buf.getvalue(); hist = eval(line[line.index("{"):]) if "{" in line else {}
    Ms = Counter(); [Ms.update({M: v}) for (M, s_, r_, sl), v in hist.items()]
    res[(N, t)] = Ms
    print(f"N={N} k={k} t={t}: quotient t'={tq}, c'={cq}; invariant supports (pairs + fixed point) = {pred};  M histogram {dict(sorted(Ms.items()))}", flush=True)
assert res[(16, 5)] and all(14 <= M <= 26 for M in res[(16, 5)]) and res[(32, 5)] and all(85 <= M <= 110 for M in res[(32, 5)])
assert not res[(16, 3)] and not res[(32, 3)]
print("PASS")
