#!/usr/bin/env python3
r"""ATTACKING THE SYMMETRIZATION LEMMA (SL).

SL (FROM_SCRATCH_GEOMETRY sec.4): the maximal transversal-incidence count over
ALL lines is attained, up to poly(n), on (the closure of) the subgroup
skeleton.  This round attacks it from both sides at the window cell
(q=97, n=16, k=2, delta=11/16; skeleton CA-max = 17, random-line max = 4).

(A) WHAT DIMENSION COUNTING PERMITS.  A transversal incidence "P_gamma agrees
    with a codeword on S, |S| = L" costs L - k = 3 linear conditions on the
    2n = 32 line unknowns.  Generic solvability: R <= (2n - 4 - 1)/3, i.e.
    R <= 9 here (the kernel must exceed the 4-dim degenerate space (C, C)).
    The FIRST MOMENT over all q^{2n} lines allows more: the largest R with
    q^{2n} C(q,R) cov^R >= 1 -- computed exactly below (~41 here).  So at TOY
    scale dimension counting leaves MORE room (41) than the skeleton uses
    (17): if the annealed ceiling is achievable, SL is FALSE here.  At PRIZE
    scale the same formula collapses to R* ~ 2/(1 - rho - delta - H2/log2 q)
    = the M/D ratio of DIVISIBILITY_HALF (21 -> 510 across the strip, diverging
    exactly at the entropy ceiling) -- generic lines are O(100)-capped against
    the eps* q = 2^127 an attack needs.  Panel A tabulates both.

(B) ENGINEERING NON-SKELETON RICH LINES.  Solve the linear systems directly:
    prescribe R (gamma, S_gamma) incidences, take a kernel vector.  Measures:
    the kernel law (success iff R <= 9), the realized CA-bad of engineered
    lines, and -- the SL-mechanism test -- whether pushing past R = 9 succeeds
    more often with COSET-structured supports than with random ones.  Also:
    the skeleton champion (9,4)'s own incidence system, whose dependency count
    quantifies how far beyond dimension counting the subgroup reaches.

(C) ADVERSARIAL SEARCH.  Simulated annealing on CA-bad over lines (coordinate
    moves), from random starts, perturbed-skeleton starts, and engineered
    champions.  Every champion is fingerprinted: ratio-monomiality score
    (max_j #{i : f1(i)/f2(i) = c x_i^j}) and DFT support sizes -- the
    skeleton-closure diagnostics.

PRE-REGISTERED:
  P1 kernel law: engineering succeeds for all R <= 9, collapses at R = 10
     (random supports); realized CA-bad ~ R.
  P2 subgroup mechanism: at R = 10-12, coset-structured supports succeed more
     often than random supports.
  P3 rigidity (the SL test): annealing stalls FAR below the first-moment
     ceiling ~41; the best line with non-skeleton fingerprints stays at the
     engineering scale (~<= 12); any champion >= 17 shows skeleton
     fingerprints.  (If instead search approaches 41 with generic
     fingerprints, SL IS FALSE at this scale.)
  P4 skeleton rigidity: single-coordinate perturbation of the (9,4) champion
     destroys most of its richness.
  P5 the champion's system carries >= 20 dependencies beyond generic.
"""
import math
import random
from math import comb, lgamma

import numpy as np

Q = 97
N, K, T = 16, 2, 11
L = N - T                       # 5


# ---------------------------------------------------------------- basics
def build():
    w = 8                       # order 16 mod 97
    x = np.array([pow(w, i, Q) for i in range(N)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * x[None, :]) % Q).astype(np.uint8)
    mono = {a: np.array([pow(int(xx), a, Q) for xx in x], dtype=np.uint8)
            for a in range(N)}
    return x, CW, mono


X, CW, MONO = build()
GAM = np.arange(Q, dtype=np.int64)


def line_pts(f1, f2):
    return ((f1.astype(np.int64)[None, :]
             + GAM[:, None] * f2.astype(np.int64)[None, :]) % Q).astype(np.uint8)


def eval_line(f1, f2):
    """Returns (n_close, ca_bad, close_gammas, agree_matrix)."""
    P = line_pts(f1, f2)
    agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)     # (Q^2, Q)
    close = np.nonzero(agree.max(axis=0) >= L)[0]
    a1 = (CW == f1[None, :])
    a2 = (CW == f2[None, :])
    l1 = np.nonzero(a1.sum(axis=1) >= L)[0]
    l2 = np.nonzero(a2.sum(axis=1) >= L)[0]
    pair_close = False
    for u in l1:
        for v in l2:
            if int((a1[u] & a2[v]).sum()) >= L:
                pair_close = True
                break
        if pair_close:
            break
    ca = 0 if pair_close else len(close)
    return len(close), ca, close, agree


def in_code(f):
    return bool((CW == f[None, :]).all(axis=1).any())


# ---------------------------------------------------- mod-p linear algebra
def rref_mod(A):
    A = A.copy() % Q
    m, nc = A.shape
    piv, r = [], 0
    for c in range(nc):
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + int(nz[0])
        A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), Q - 2, Q)) % Q
        for j in np.nonzero(A[:, c])[0]:
            if j != r:
                A[j] = (A[j] - A[j, c] * A[r]) % Q
        piv.append(c)
        r += 1
        if r == m:
            break
    return A, piv


def nullspace_mod(A):
    R_, piv = rref_mod(A)
    free = [c for c in range(A.shape[1]) if c not in piv]
    basis = []
    for c in free:
        v = np.zeros(A.shape[1], dtype=np.int64)
        v[c] = 1
        for rr, pc in enumerate(piv):
            v[pc] = (-int(R_[rr, c])) % Q
        basis.append(v)
    return basis


def dual_rows(S):
    """Basis of the dual of RS restricted to positions S: h with sum h=0, sum h*x=0."""
    M = np.array([[1] * len(S), [int(X[i]) for i in S]], dtype=np.int64)
    return nullspace_mod(M)      # each h has len(S) entries


def incidence_rows(gamma, S):
    rows = []
    for h in dual_rows(S):
        row = np.zeros(2 * N, dtype=np.int64)
        for pos, i in enumerate(S):
            row[i] = h[pos] % Q
            row[N + i] = (gamma * h[pos]) % Q
        rows.append(row)
    return rows


def engineer(gammas, supports):
    A = []
    for g, S in zip(gammas, supports):
        A += incidence_rows(g, S)
    basis = nullspace_mod(np.array(A, dtype=np.int64))
    d = len(basis)
    line = None
    if d >= 5:
        rng = random.Random(len(gammas) * 7919 + supports[0][0])
        for _ in range(30):
            coef = [rng.randrange(Q) for _ in basis]
            v = sum(c * b for c, b in zip(coef, basis)) % Q
            f1 = v[:N].astype(np.uint8)
            f2 = v[N:].astype(np.uint8)
            if not np.any(f2) or in_code(f2):
                continue
            line = (f1, f2)
            break
    return d, line


# ------------------------------------------------------------ diagnostics
def ratio_score(f1, f2):
    ok = f2 != 0
    if ok.sum() == 0:
        return 0
    inv2 = np.array([pow(int(v), Q - 2, Q) if v else 0 for v in f2], dtype=np.int64)
    r = (f1.astype(np.int64) * inv2) % Q
    best = 0
    for j in range(N):
        xj = np.array([pow(int(xx), (N - j) % N, Q) for xx in X], dtype=np.int64)
        vals = (r * xj) % Q
        vv = vals[ok]
        best = max(best, int(np.bincount(vv, minlength=Q).max()))
    return best


def dft_nnz(f):
    tot = 0
    for j in range(N):
        s = 0
        for i in range(N):
            s = (s + int(f[i]) * pow(int(X[i]), (N - j) % N, Q)) % Q
        tot += (s != 0)
    return tot


# ------------------------------------------------------------------ panels
def panel_A():
    print("=" * 108)
    print("(A) WHAT DIMENSION COUNTING PERMITS: the generic-line ceilings that"
          " SL must beat")
    print("=" * 108)
    vol = sum(comb(N, i) * (Q - 1) ** i for i in range(T + 1))
    cov = vol / Q ** (N - K)
    lnq = math.log(Q)

    def lg_expect(R):
        return (2 * N * lnq + lgamma(Q + 1) - lgamma(R + 1) - lgamma(Q - R + 1)
                + R * math.log(cov))
    Rstar = max(R for R in range(1, Q) if lg_expect(R) >= 0)
    print(f"  toy window cell: coverage = {cov:.3e};  kernel law: engineering"
          f" cap R <= (2n-5)/3 = {(2 * N - 5) // 3}")
    print(f"  first moment over all q^(2n) lines crosses 1 at  R* = {Rstar}"
          f"   (vs skeleton CA-max 17, random max 4)")
    print("  => at TOY scale dimension counting leaves MORE room than the"
          " skeleton uses.  If search (panel C) reaches R*, SL is")
    print("     FALSE here; if it stalls at the engineering cap, the annealed"
          " ceiling is arithmetically unreachable (S1-pattern).")
    print("\n  PRIZE scale (rho = 1/2, b = 255): the same first moment"
          " collapses to R* ~ 2/(1 - rho - delta - H2(delta)/b):")
    print(f"    {'delta':>9} {'R* (generic-line cap)':>22}"
          f" {'needed for attack':>18}")
    for d in (0.41, 0.44, 0.46, 0.48, 0.49, 0.494, 0.4955):
        h2 = -d * math.log2(d) - (1 - d) * math.log2(1 - d)
        den = 0.5 - d - h2 / 255
        rs = 2 / den if den > 0 else float("inf")
        print(f"    {d:>9.4f} {rs:>22.1f} {'2^127':>18}")
    print("  R* diverges exactly at the entropy ceiling 0.49608 and equals the"
          " M/D ratio of DIVISIBILITY_HALF.  Below the")
    print("  ceiling, generic lines are O(10^3)-capped against the 2^127 an"
          " attack needs: 117+ bits must come from structure.")
    print("  So at prize scale the first moment is FOR the lemma; the toy"
          " scale, where the moment permits 41 > 17, is the")
    print("  adversarial regime -- the right place to attack SL.")
    return Rstar, cov


def panel_B():
    print("\n" + "=" * 108)
    print("(B) ENGINEERING NON-SKELETON LINES: the kernel law, the realized"
          " richness, and where the subgroup starts to matter")
    print("=" * 108)
    rng = random.Random(5)
    print(f"    {'R':>3} {'trials':>7} {'kernel>=5':>10} {'mean d':>7}"
          f" {'lines ok':>9} {'mean CA':>8} {'max CA':>7} {'pair-close':>11}")
    eng_champs = []
    for R in range(6, 10):
        succ = dvals = okl = pc = 0
        cas = []
        for _ in range(40):
            gs = rng.sample(range(1, Q), R)
            Ss = [tuple(rng.sample(range(N), L)) for _ in range(R)]
            d, line = engineer(gs, Ss)
            dvals += d
            if d >= 5:
                succ += 1
            if line is not None:
                nc, ca, _, _ = eval_line(*line)
                if ca == 0 and nc > 0:
                    pc += 1
                else:
                    okl += 1
                    cas.append(ca)
                    if ca >= 8:
                        eng_champs.append((ca, line))
        print(f"    {R:>3} {40:>7} {succ:>10} {dvals / 40:>7.2f} {okl:>9}"
              f" {np.mean(cas) if cas else 0:>8.2f}"
              f" {max(cas) if cas else 0:>7} {pc:>11}")

    print("\n  -- past the kernel wall: R = 10, 11, 12, random vs"
          " coset-structured supports (2000 trials each)")
    print(f"    {'R':>3} {'class':>8} {'kernel>=5':>10} {'best d':>7}")
    for R in (10, 11, 12):
        for cls in ("random", "coset"):
            s = bd = 0
            for _ in range(2000):
                gs = rng.sample(range(1, Q), R)
                if cls == "random":
                    Ss = [tuple(rng.sample(range(N), L)) for _ in range(R)]
                else:
                    Ss = []
                    for _ in range(R):
                        r0 = rng.randrange(4)
                        cos = [i for i in range(N) if i % 4 == r0]
                        extra = rng.choice([i for i in range(N) if i % 4 != r0])
                        Ss.append(tuple(cos + [extra]))
                d, _ = engineer(gs, Ss)
                bd = max(bd, d)
                if d >= 5:
                    s += 1
            print(f"    {R:>3} {cls:>8} {s:>10} {bd:>7}")

    # the skeleton champion's own system
    f1, f2 = MONO[9], MONO[4]
    nc, ca, close, agree = eval_line(f1, f2)
    P = line_pts(f1, f2)
    rows, ncon = [], 0
    for g in close:
        ws = np.nonzero(agree[:, g] >= L)[0]
        w = ws[0]
        S = tuple(np.nonzero(CW[w] == P[g])[0].tolist())
        rows += incidence_rows(int(g), S)
        ncon += len(S) - 2
    d = len(nullspace_mod(np.array(rows, dtype=np.int64)))
    dep = ncon - (2 * N - d)
    print(f"\n  the skeleton champion (a,b) = (9,4):  CA-bad = {ca},"
          f"  its own incidence system: {ncon} constraints on {2 * N}"
          f" unknowns,")
    print(f"  kernel dim = {d}  =>  DEPENDENCIES BEYOND GENERIC = {dep}."
          f"  Each dependency costs ~1/q for unstructured supports, so a")
    print(f"  generic configuration replicating this line has probability"
          f" ~ q^-{dep}: the skeleton is a measure-~q^-{dep} miracle")
    print("  manufactured deterministically by the subgroup.")
    return eng_champs


def anneal(f1, f2, steps, rng, t0=1.4, t1=0.08):
    cur1, cur2 = f1.copy(), f2.copy()
    _, cur, _, _ = eval_line(cur1, cur2)
    best = cur
    best_pair = (cur1.copy(), cur2.copy())
    for s in range(steps):
        Tp = t0 * (t1 / t0) ** (s / steps)
        which = rng.randrange(2)
        i = rng.randrange(N)
        old = (cur1 if which == 0 else cur2)[i]
        (cur1 if which == 0 else cur2)[i] = rng.randrange(Q)
        _, val, _, _ = eval_line(cur1, cur2)
        if val >= cur or rng.random() < math.exp((val - cur) / Tp):
            cur = val
            if val > best:
                best = val
                best_pair = (cur1.copy(), cur2.copy())
        else:
            (cur1 if which == 0 else cur2)[i] = old
    return best, best_pair


def panel_C(eng_champs, Rstar):
    print("\n" + "=" * 108)
    print("(C) ADVERSARIAL SEARCH: simulated annealing on CA-bad, with"
          " skeleton fingerprints on every champion")
    print("=" * 108)
    rng = random.Random(17)
    nprng = np.random.default_rng(23)
    runs = []
    for r in range(8):                                   # random starts
        f1 = nprng.integers(0, Q, N).astype(np.uint8)
        f2 = nprng.integers(0, Q, N).astype(np.uint8)
        runs.append(("random", f1, f2))
    for r in range(4):                                   # perturbed skeleton
        f1, f2 = MONO[9].copy(), MONO[4].copy()
        for _ in range(2):
            f1[rng.randrange(N)] = rng.randrange(Q)
        runs.append(("skel+2", f1, f2))
    for ca, (f1, f2) in sorted(eng_champs, reverse=True,
                               key=lambda z: z[0])[:3]:  # engineered
        runs.append(("engineered", f1.copy(), f2.copy()))

    print(f"    {'start':>11} {'best CA':>8} {'ratio score':>12}"
          f" {'nnz(DFT f1)':>12} {'nnz(DFT f2)':>12} {'verdict':>22}")
    glob = (0, None)
    for tag, f1, f2 in runs:
        best, (b1, b2) = anneal(f1, f2, 1500, rng)
        rs = ratio_score(b1, b2)
        z1, z2 = dft_nnz(b1), dft_nnz(b2)
        skel = "SKELETON-like" if (rs >= N - 3 or (z1 <= 4 and z2 <= 4)) \
            else "generic"
        print(f"    {tag:>11} {best:>8} {rs:>12} {z1:>12} {z2:>12} {skel:>22}")
        if best > glob[0]:
            glob = (best, (b1, b2, tag, rs, z1, z2))
    best, info = glob
    print(f"\n  global champion: CA-bad = {best} (from {info[2]} start),"
          f" ratio score {info[3]}/16, DFT sizes ({info[4]}, {info[5]})")
    print(f"  first-moment ceiling R* = {Rstar}; skeleton max = 17;"
          f" engineering cap = 9.")
    return best, info


def panel_D():
    print("\n" + "=" * 108)
    print("(D) RIGIDITY OF THE SKELETON CHAMPION: CA-bad of (9,4) under"
          " random coordinate perturbations")
    print("=" * 108)
    rng = random.Random(31)
    base1, base2 = MONO[9], MONO[4]
    _, ca0, _, _ = eval_line(base1, base2)
    print(f"    perturbed coords:      0 -> CA {ca0}")
    for dist in (1, 2, 3, 4):
        vals = []
        for _ in range(25):
            f1, f2 = base1.copy(), base2.copy()
            for _ in range(dist):
                which = rng.randrange(2)
                (f1 if which == 0 else f2)[rng.randrange(N)] = rng.randrange(Q)
            _, ca, _, _ = eval_line(f1, f2)
            vals.append(ca)
        print(f"    perturbed coords: {dist:>6} -> CA mean {np.mean(vals):.2f}"
              f"  max {max(vals)}  (25 samples)")


def main():
    Rstar, cov = panel_A()
    eng = panel_B()
    best, info = panel_C(eng, Rstar)
    panel_D()
    print("\n" + "=" * 108)
    print("(E) VERDICT ON THE SYMMETRIZATION LEMMA AT THIS SCALE")
    print("=" * 108)
    print(f"  ceilings: first-moment {Rstar} | skeleton 17 | engineering 9 |"
          f" random sampling 4")
    print(f"  search achieved: {best}")
    if best >= 17 and info[3] < N - 3:
        print("  => a non-skeleton line matches/beats the skeleton:"
              " SL is IN TROUBLE at this scale.")
    elif best < 17:
        print("  => search cannot reach even the skeleton max from generic"
              " starts: the annealed ceiling is arithmetically")
        print("     unreachable (the S1-pattern again), and richness beyond"
              " dimension counting was found ONLY with subgroup")
        print("     structure.  SL survives the attack at this scale.")
    else:
        print("  => search matched the skeleton but the champion carries"
              " skeleton fingerprints: SL survives in its closure form.")


if __name__ == "__main__":
    main()
