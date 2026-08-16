#!/usr/bin/env python3
"""ROUND 148 -- RUN FRI, and read the protocol as geometry.

FRI at prize shape (mu_{2^k} domain, rho = 1/2, fold x -> x^2 with random
challenge beta:  w'(y) = w_e(y) + beta * w_o(y)).  Exact distances at every
level by full subset-interpolation (max agreement over all C(n,k) subsets).

Analytic predictions to verify:
  P1 (bad challenges lie ON the arc): if c agrees with w at +v but not -v,
     the folded pair agrees iff beta = v.  So a generic word's distance is
     preserved for ALL beta outside a set contained in +-mu_n (plus a
     negligible extra), of density ~ n/p.
  P2 (the attack is RG-covariant): the C.5 word x^r - lam x^{r-1} folds to
     y^{r/2-ish}... concretely x^10 - lam x^9  ->  y^5 - (lam*beta) y^4:
     the SAME word family one level down with pinned value lam*beta.  Its
     relative distance is invariant for every beta (except degenerate).
  P3 (MCA = line incidence): {w_e + beta w_o : beta} is a LINE in the
     downstairs space; eps_mca-type failure = many points of the line in the
     radius-delta tube of the code.  Measure line profiles for generic vs
     attack words.
"""
import sys
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round121_listsearch_20260816 import build


def machinery(n, k, p, alpha):
    dom = [pow(int(alpha), i, p) for i in range(n)]
    subs, L = build(dom, k, p)
    return dom, subs, L


def max_agree(w, subs, L, p):
    vals = np.einsum('sjv,sj->sv', L, w[subs]) % p
    return int(((vals == w[None, :]).sum(axis=1)).max())


def fold(w, dom, beta, p):
    n = len(dom)
    h = n // 2
    inv2 = pow(2, p - 2, p)
    out = np.zeros(h, dtype=np.int64)
    for j in range(h):
        x = dom[j]
        fe = (int(w[j]) + int(w[j + h])) * inv2 % p
        fo = (int(w[j]) - int(w[j + h])) * inv2 % p * pow(int(x), p - 2, p) % p
        out[j] = (fe + beta * fo) % p
    return out


def main():
    p = 97
    n1, k1 = 16, 8
    alpha, _ = setup(n1, p)
    dom16, subs16, L16 = machinery(16, 8, p, alpha)
    a8 = pow(int(alpha), 2, p)
    dom8, subs8, L8 = machinery(8, 4, p, a8)
    a4 = pow(int(alpha), 4, p)
    dom4, subs4, L4 = machinery(4, 2, p, a4)
    rng = np.random.default_rng(20260816)
    mu16 = set(dom16)

    print("=" * 100)
    print(f"148. FRI RUN, p = {p}, tower mu_16 -> mu_8 -> mu_4  (rho = 1/2 throughout)")
    print("=" * 100)

    def dist16(w): return 16 - max_agree(w, subs16, L16, p)
    def dist8(w): return 8 - max_agree(w, subs8, L8, p)
    def dist4(w): return 4 - max_agree(w, subs4, L4, p)

    # ---------------- E0: honest codeword sanity --------------------------
    cw = np.array([sum(rng.integers(0, p) * pow(x, dgr, p) for dgr in range(8)) % p
                   for x in dom16], dtype=np.int64)
    # (rebuild properly: fixed coefficients)
    coeff = rng.integers(0, p, 8)
    cw = np.array([sum(int(coeff[dgr]) * pow(x, dgr, p) for dgr in range(8)) % p
                   for x in dom16], dtype=np.int64)
    ds = [dist8(fold(cw, dom16, b, p)) for b in rng.integers(0, p, 10)]
    print(f"\nE0 honest codeword: dist16 = {dist16(cw)}; folded distances over 10 betas: {ds}")

    # ---------------- E1: generic error word, full beta sweep -------------
    print("\nE1 GENERIC WORD (codeword + weight-6 error), FULL beta sweep:")
    w = cw.copy()
    hitpos = rng.choice(16, 6, replace=False)
    w[hitpos] = rng.integers(0, p, 6)
    d0 = dist16(w)
    prof = {}
    badset = []
    for b in range(p):
        d = dist8(fold(w, dom16, b, p))
        prof[d] = prof.get(d, 0) + 1
        if d < (d0 + 1) // 2:                  # relative distance dropped
            badset.append(b)
    print(f"    dist16(w) = {d0} (rel {d0/16:.3f});  downstairs distance histogram over all {p} beta: {prof}")
    onarc = [b for b in badset if b in mu16 or (p - b) % p in mu16]
    print(f"    'bad' beta (rel. distance drops): {badset}")
    print(f"    of these, on the arc +-mu_16: {onarc}   [P1: bad challenges lie on the arc]")

    # ---------------- E2: the C.5 attack word, full beta sweep ------------
    print("\nE2 C.5 ATTACK WORD  w = x^10 - lam x^9, full beta sweep:")
    for lam in (3, 7):
        w = np.array([(pow(x, 10, p) - lam * pow(x, 9, p)) % p for x in dom16],
                     dtype=np.int64)
        d0 = dist16(w)
        prof = {}
        exc = []
        for b in range(p):
            d = dist8(fold(w, dom16, b, p))
            prof[d] = prof.get(d, 0) + 1
            if d != 3:
                exc.append((b, d))
        print(f"    lam = {lam}: dist16 = {d0} (rel {d0/16:.3f});"
              f" histogram downstairs: {prof};  exceptional beta: {exc[:6]}")
        # covariance check: fold should equal y^5 - lam*beta*y^4 exactly
        b = int(rng.integers(1, p))
        pred = np.array([(pow(y, 5, p) - lam * b * pow(y, 4, p)) % p for y in dom8],
                        dtype=np.int64)
        got = fold(w, dom16, b, p)
        print(f"    RG-covariance at beta={b}: fold == y^5 - (lam*beta) y^4 : "
              f"{np.array_equal(pred, got)}   [P2]")

    # ---------------- E3: single half-pair, bad beta = the arc point ------
    print("\nE3 HALF-PAIR LAW: w = codeword + error at ONE point v (agree at -v only broken... )")
    v_idx = 3
    w = cw.copy()
    w[v_idx] = (w[v_idx] + 5) % p              # break agreement at +v only
    v = dom16[v_idx]
    jumps = []
    base = None
    for b in range(p):
        d = dist8(fold(w, dom16, b, p))
        if base is None:
            base = d
        if d != 0 and b not in jumps:
            pass
    # the folded word agrees with fold(cw) everywhere except pair j=v_idx mod 8;
    # at that pair it agrees iff beta = v'.  find betas where fold is a codeword:
    good_b = [b for b in range(p) if dist8(fold(w, dom16, b, p)) == 0]
    pred_b = dom16[v_idx + 8] % p              # w agrees with cw at -v? we BROKE +v:
    print(f"    broke agreement at +v = alpha^{v_idx} = {v}. Downstairs distance-0 betas: {good_b}")
    print(f"    prediction: the folded pair agrees iff beta = the SURVIVING point -v = {dom16[v_idx+8]}")
    print(f"    match: {good_b == [dom16[v_idx+8]]}   [P1 exact form]")

    # ---------------- E4: full FRI trajectories ---------------------------
    print("\nE4 FULL FRI TRAJECTORIES (relative distance at each level):")
    words = {
        "honest codeword": cw,
        "generic dist-6": None,
        "C.5 lam=3": np.array([(pow(x, 10, p) - 3 * pow(x, 9, p)) % p for x in dom16],
                              dtype=np.int64),
    }
    wg = cw.copy()
    hp = rng.choice(16, 6, replace=False)
    wg[hp] = rng.integers(0, p, 6)
    words["generic dist-6"] = wg
    for name, w0 in words.items():
        rels = [dist16(w0) / 16]
        wl = w0
        doms = [dom16, dom8]
        dists = [dist8, dist4]
        for lev in range(2):
            b = int(rng.integers(1, p))
            wl = fold(wl, doms[lev], b, p)
            rels.append(dists[lev](wl) / (8 if lev == 0 else 4))
        print(f"    {name:18s}: relative distance by level: "
              + " -> ".join(f"{r:.3f}" for r in rels))


if __name__ == "__main__":
    main()
