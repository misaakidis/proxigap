#!/usr/bin/env python3
r"""THE AFFINE SELECTOR: test the divided-difference collapse and the clique
decomposition of the bad-slope set.

DERIVED CLAIMS (registered before running).  Write t = n - a (the erasure
budget), k the code dimension, and for each bad slope gamma_i let c_i be the
witnessing codeword on the agreement set S_i.  Define the divided difference
d_ij = (c_i - c_j) / (gamma_i - gamma_j)  in C.

  C1 (SECANT IDENTITY, unconditional).  d_ij agrees with f2 on S_i cap S_j,
      and a_ij := c_i - gamma_i d_ij agrees with f1 there.
  C2 (TRANSITIVITY, unconditional).  d_ij = d_jl  ==>  d_il = d_ij.  Hence
      the pairs of bad slopes are partitioned into CLIQUES, each carrying one
      codeword pair (a, d) with c_gamma = a + gamma d on the clique.
  C3 (COLLAPSE).  If 3t <= n - k then ALL d_ij coincide: one clique.
  C4 (CLIQUE SIZE).  If 2t <= n - k then every clique has size <= t + 1.
  C5 (THE BOUND).  If 3t <= n - k then B <= t + 1.

FORKS.  C1/C2 are identities; if they fail the engine is wrong, not the
theory.  C3/C4/C5 carry explicit hypotheses, so the test must be run BOTH
inside the hypothesis (where a violation refutes the derivation) and outside
it (where a violation is required, else the hypothesis is not tight and the
result is weaker than it should be).  Both sides are run here.

NOTE on the hill-climb below: it starts from monomial pencils and finds no
bad slope at all inside the hypothesis, so it tests C5 vacuously.  The real
extremizers are the LOCALIZED pairs of affine_extremal_20260814.py, and the
sharp adversarial test is affine_falsify_20260814.py, which seeds the climb
at one of those.  The climb here is kept only as the null result it is.

Instance: q = 97, n = 32 (the order-32 subgroup), k = 2, so n - k = 30.
  a >= 22 (t <= 10) is inside C3/C5;  a >= 17 (t <= 15) is inside C4;
  a = 8 (t = 24) is far outside both -- the census regime where B = 58.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from bc_band_census_20260814 import domain

T0 = time.time()
Q, N, K = 97, 32, 2


def codewords(dom, q):
    # all q^k codewords of RS[k=2]: c(x) = c0 + c1 x, as a (q^2, n) array
    c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    return ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % q
            ).astype(np.int16)


CW = None
INV = None


def explains(f, S):
    # is there a codeword equal to f on S?  return its index or -1
    m = (CW[:, S] == f[S].astype(np.int16)[None, :]).all(axis=1)
    idx = np.nonzero(m)[0]
    return int(idx[0]) if idx.size else -1


def bad_witnesses(f1, f2, a):
    # for each gamma, decide badness and return a canonical witness
    # (codeword index, agreement set).  Canonical = largest agreement, then
    # smallest codeword index -- deterministic, so the clique structure is
    # a property of the line and not of the search order.
    out = {}
    for g in range(Q):
        val = ((f1 + g * f2) % Q).astype(np.int16)
        ag = (CW == val[None, :]).sum(axis=1)
        cand = np.nonzero(ag >= a)[0]
        if cand.size == 0:
            continue
        order = cand[np.argsort(-ag[cand], kind="stable")]
        for r in order:
            S = np.nonzero(CW[r] == val)[0]
            if explains(f1, S) >= 0 and explains(f2, S) >= 0:
                continue          # jointly explained on S: not a witness
            out[g] = (int(r), S)
            break
    return out


def cliques(bad, dom):
    # Colour every pair of bad slopes by its divided difference d_ij.  The
    # derivation says each colour class is a DISJOINT UNION OF CLIQUES, so
    # the edges of K_B are partitioned into cliques -- not the vertices.
    # Returns (list of cliques, colour map, whether every colour component
    # really is a clique).
    gs = sorted(bad)
    dmap = {}
    for i, j in combinations(gs, 2):
        ci = CW[bad[i][0]].astype(np.int64)
        cj = CW[bad[j][0]].astype(np.int64)
        d = ((ci - cj) * pow((i - j) % Q, Q - 2, Q)) % Q
        dmap[(i, j)] = tuple(int(x) for x in d)
    bycol = {}
    for (i, j), d in dmap.items():
        bycol.setdefault(d, []).append((i, j))
    cls, all_cliques = True, []
    for d, edges in bycol.items():
        adj = {}
        for i, j in edges:
            adj.setdefault(i, set()).add(j)
            adj.setdefault(j, set()).add(i)
        seen = set()
        for v in adj:
            if v in seen:
                continue
            comp, stack = set(), [v]
            while stack:
                w = stack.pop()
                if w in comp:
                    continue
                comp.add(w)
                stack.extend(adj[w] - comp)
            seen |= comp
            cc = sorted(comp)
            for x, y in combinations(cc, 2):
                if dmap[(min(x, y), max(x, y))] != d:
                    cls = False
            all_cliques.append((d, cc))
    return all_cliques, dmap, cls


def check_identities(f1, f2, bad, dmap, cl):
    # C1: d_ij agrees with f2, and a_ij with f1, on S_i cap S_j
    c1_ok = True
    for (i, j), d in dmap.items():
        I = sorted(set(bad[i][1].tolist()) & set(bad[j][1].tolist()))
        if not I:
            continue
        dd = np.array(d, dtype=np.int64)
        aa = (CW[bad[i][0]].astype(np.int64) - i * dd) % Q
        if not ((dd[I] == f2[I]).all() and (aa[I] == f1[I]).all()):
            c1_ok = False
            break
    # LOCALITY: within a clique, f1 - a and f2 - d vanish off a set of size
    # <= m*t/(m-1); this is the step that localizes the pair.
    loc_ok, loc_worst = True, 0.0
    for d, cc in cl:
        if len(cc) < 2:
            continue
        W = set()
        for x, y in combinations(cc, 2):
            W |= set(bad[x][1].tolist()) & set(bad[y][1].tolist())
        m = len(cc)
        tsum = sum(N - len(bad[x][1]) for x in cc)
        dd = np.array(d, dtype=np.int64)
        aa = (CW[bad[cc[0]][0]].astype(np.int64) - cc[0] * dd) % Q
        Wl = sorted(W)
        if not ((dd[Wl] == f2[Wl]).all() and (aa[Wl] == f1[Wl]).all()):
            loc_ok = False
        # the counting bound: |W^c| <= (sum_i |T_i|)/(m-1)
        loc_worst = max(loc_worst,
                        (N - len(W)) / max(1e-9, tsum / (m - 1)))
    return c1_ok, loc_ok, loc_worst


def score(f1, f2, a):
    # lexicographic (B, total near-codeword mass) -- the second component
    # gives the hill-climb a gradient where B is identically zero
    tot = 0
    for g in range(Q):
        val = ((f1 + g * f2) % Q).astype(np.int16)
        tot += int((CW == val[None, :]).sum(axis=1).max())
    return len(bad_witnesses(f1, f2, a)), tot


def report(tag, f1, f2, a):
    t = N - a
    bad = bad_witnesses(f1, f2, a)
    B = len(bad)
    if B == 0:
        return dict(tag=tag, a=a, t=t, B=0, ncl=0, mx=0, c1=True,
                    cliq=True, loc=True, lw=0.0, one=True, ad=0)
    cl, dmap, cls = cliques(bad, None)
    c1, loc, lw = check_identities(f1, f2, bad, dmap, cl)
    big = [c for c in cl if len(c[1]) >= 2]
    ad = len({(c[0], tuple(int(z) for z in
                           (CW[bad[c[1][0]][0]].astype(np.int64)
                            - c[1][0] * np.array(c[0], dtype=np.int64)) % Q))
              for c in big})
    return dict(tag=tag, a=a, t=t, B=B, ncl=len(big),
                mx=max((len(c[1]) for c in cl), default=0), c1=c1,
                cliq=cls, loc=loc, lw=lw,
                one=(len(set(dmap.values())) <= 1), ad=ad)


def climb(a, seed, iters):
    rng = np.random.default_rng(seed)
    dom = domain(Q, N)
    f1 = np.array([pow(int(x), 17, Q) for x in dom], dtype=np.int64)
    f2 = np.array([pow(int(x), 8, Q) for x in dom], dtype=np.int64)
    best = score(f1, f2, a)
    for _ in range(iters):
        tgt = f1 if rng.integers(0, 2) == 0 else f2
        pos = int(rng.integers(0, N))
        old = int(tgt[pos])
        tgt[pos] = int(rng.integers(0, Q))
        s = score(f1, f2, a)
        if s >= best:
            best = s
        else:
            tgt[pos] = old
    return f1, f2, best[0]


def main():
    global CW
    dom = domain(Q, N)
    CW = codewords(dom, Q)
    print(f"q={Q} n={N} k={K}   n-k = {N - K}")
    print(f"  C3/C5 hypothesis 3t <= n-k  <=>  t <= {(N - K) // 3}"
          f"  <=>  a >= {N - (N - K) // 3}")
    print(f"  C4    hypothesis 2t <= n-k  <=>  t <= {(N - K) // 2}"
          f"  <=>  a >= {N - (N - K) // 2}\n")

    rng = np.random.default_rng(7)
    rows = []

    # --- random and structured lines across the whole range of a ---
    print("  survey (random + monomial lines)")
    for a in (24, 22, 20, 17, 15, 12, 8):
        for s in range(6):
            f1 = rng.integers(0, Q, N)
            f2 = rng.integers(0, Q, N)
            rows.append(report(f"rand{s}", f1, f2, a))
        for (e1, e2) in ((17, 8), (3, 1), (9, 5)):
            f1 = np.array([pow(int(x), e1, Q) for x in dom], dtype=np.int64)
            f2 = np.array([pow(int(x), e2, Q) for x in dom], dtype=np.int64)
            rows.append(report(f"mono{e1},{e2}", f1, f2, a))
        sub = [r for r in rows if r["a"] == a]
        nz = [r for r in sub if r["B"] > 0]
        print(f"    a={a:2d} t={N - a:2d}  Bmax={max(r['B'] for r in sub):3d}"
              f"  (t+1={N - a + 1:3d})"
              f"  maxclique={max(r['mx'] for r in sub):3d}"
              f"  1-colour={sum(1 for r in nz if r['one'])}/{len(nz)}"
              f"  C1={all(r['c1'] for r in sub)}"
              f"  C2(cliques)={all(r['cliq'] for r in sub)}"
              f"  C-loc={all(r['loc'] for r in sub)}"
              f"  locratio<=1={max((r['lw'] for r in sub), default=0):.2f}"
              f"  inject={all(r['ad'] == r['ncl'] for r in sub)}")

    # --- adversarial: hill-climb for the largest B inside the hypothesis ---
    print("\n  adversarial hill-climb (the decisive test of C5)")
    for a in (24, 22, 20, 17):
        t = N - a
        bb = []
        for seed in (11, 12, 13):
            f1, f2, b = climb(a, seed, 250)
            bb.append(b)
            rows.append(report(f"climb{seed}", f1, f2, a))
        inside = 3 * t <= N - K
        vio = "VIOLATION" if (inside and max(bb) > t + 1) else "ok"
        print(f"    a={a:2d} t={t:2d}  best B={max(bb):3d}"
              f"  vs t+1={t + 1:3d}"
              f"  [3t<=n-k: {inside}]  -> {vio}   ({time.time() - T0:.0f}s)")

    # --- the far regime: the census witness, where B = 58 ---
    print("\n  far regime (outside every hypothesis)")
    W = "/home/user/proxigap/notes/data_bc_witness.txt"
    try:
        vals = {}
        for ln in open(W):
            if ln.startswith(("f1", "f2")):
                nm, v = ln.split("=")
                vals[nm.strip()] = np.array(
                    [int(z) for z in v.split(",")], dtype=np.int64)
        r = report("witness58", vals["f1"], vals["f2"], 8)
        print(f"    census witness a=8 t=24: B={r['B']}  cliques={r['ncl']}"
              f"  max clique={r['mx']}  (t+1 = 25)"
              f"  C1={r['c1']}  cliques-ok={r['cliq']}"
              f"  loc={r['loc']}  inject={r['ad'] == r['ncl']}")
        print(f"    sqrt-law check: (t+1)*sqrt(cliques) = "
              f"{(r['t'] + 1) * (r['ncl'] ** 0.5):.1f}   B = {r['B']}")
    except FileNotFoundError:
        print("    witness file absent -- skipped")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
