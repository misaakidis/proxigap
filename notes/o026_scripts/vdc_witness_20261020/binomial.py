#!/usr/bin/env python3
"""Lane G scratch: binomial (two-term syndrome) lines s_u = e_c1 + alpha e_c3, s_w = e_c2 + beta e_c4 on the band [0, D), D = t + a.
Quotient rows: r in [0,D) minus {c1,c2}, with row c3 -> x^c3 - alpha x^c1 and row c4 -> x^c4 - beta x^c2.  T bad (incl. CA) iff rank < t.
Compare exhaustive bad-set existence (complex floats, all t-subsets of mu_16) with
  P_mono : no balanced t-subset of [0,D) minus {c1,c2} (the monomial criterion of the leading terms),
  P_vdc  : the van der Corput set S_t is deficient for the binomial rows,
  P_safe : [0,D) minus {c1,c2,c3,c4} has a balanced t-subset (=> no bad set, by row containment + ACM).  ~2 min."""
import sys, itertools, random
import numpy as np
sys.path.insert(0, '/tmp/claude-1000/-home-marios-source-proxigap/f1c64680-d7d6-4288-96eb-8f34a12eac49/scratchpad/lanes/G/acm')
from construct import feasible
N = 16; K = 4; z = np.exp(2j * np.pi / N)
def bitrev(i): return int(format(i, '04b')[::-1], 2)
SETS = {t: np.array(list(itertools.combinations(range(N), t))) for t in range(1, N)}
def rows_matrix(D, c1, c2, c3, al, c4, be, X):          # X: (..., t) array of points
    rows = []
    for r in range(D):
        if r in (c1, c2): continue
        if r == c3: rows.append(X ** c3 - al * X ** c1)
        elif r == c4: rows.append(X ** c4 - be * X ** c2)
        else: rows.append(X ** r)
    return np.stack(rows, axis=-2)                         # (..., D-2, t)
def deficient(M):
    sv = np.linalg.svd(M, compute_uv=False); return sv[..., -1] < 1e-8 * sv[..., 0]
random.seed(3); stats = {}
for a in (3, 4):
    tab = {"lines": 0, "bad": 0, "bad_but_mono_balanced": 0, "mono_unbal_but_nobad": 0, "vdc_detects": 0, "bad_not_vdc": 0, "safe_violated": 0, "safe": 0}
    for _ in range(260):
        t = random.randrange(3, N - a); D = t + a
        c1, c2, c3, c4 = random.sample(range(D), 4)
        kind = random.choice(["root", "root", "generic"])
        al = z ** random.randrange(N) if kind == "root" else complex(random.gauss(0, 1), random.gauss(0, 1))
        be = z ** random.randrange(N) if kind == "root" else complex(random.gauss(0, 1), random.gauss(0, 1))
        X = z ** SETS[t]
        bad = bool(deficient(rows_matrix(D, c1, c2, c3, al, c4, be, X)).any())
        Rm = [r for r in range(D) if r not in (c1, c2)]
        mono_unbal = not feasible(Rm, t, N)
        vdc = bool(deficient(rows_matrix(D, c1, c2, c3, al, c4, be, z ** np.array([bitrev(i) for i in range(t)]))))
        Rs = [r for r in range(D) if r not in (c1, c2, c3, c4)]
        safe = len(Rs) >= t and feasible(Rs, t, N)
        tab["lines"] += 1; tab["bad"] += bad; tab["bad_but_mono_balanced"] += bad and not mono_unbal
        tab["mono_unbal_but_nobad"] += mono_unbal and not bad; tab["vdc_detects"] += vdc; tab["bad_not_vdc"] += bad and not vdc
        tab["safe"] += safe; tab["safe_violated"] += safe and bad
        assert not (vdc and not bad)
    stats[a] = tab; print("N=16 a=%d binomial lines:" % a, tab, flush=True)
print("done; the prize is not proved")
