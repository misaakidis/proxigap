#!/usr/bin/env python3
r"""E3: THE DEPENDENCY SPECTRUM -- which fundamental owns the basin residue?

A line with incidences (gamma_i, A_i) satisfies C = sum(|A_i| - 2) linear
constraints on 2n unknowns; its existence forces dependencies
D = C - rank.  Two candidate sources:
  (a) COMBINATORIAL: overlapping supports (|A_i ^ A_j| >= 3 shares 3-point
      dual vectors) -- available on any domain, the support-overlap mechanism;
  (b) ARITHMETIC: subgroup/coset structure creating dependencies with NO
      support overlap -- the crystal's own channel.
FORK: if rich skeleton/hybrid lines' dependencies are (mostly) counted by
their overlap pairs, the basin residue is a MATROID/RIGIDITY problem
(elementary, classifiable); if the skeleton carries a large overlap-
unexplained dependency excess, the basin residue is ARITHMETIC and the
divisibility machinery owns it.  Measured at the window cell
(q=97, n=16, k=2, t=11) across five line families.
"""
import random

import numpy as np

Q, N, T = 97, 16, 11
L = N - T


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


W16 = pow(primitive_root(Q), (Q - 1) // 16, Q)
DOM = np.array([pow(W16, i, Q) for i in range(N)], dtype=np.int64)
c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * DOM[None, :]) % Q).astype(np.int16)


def mono(a):
    return np.array([pow(int(x), a, Q) for x in DOM], dtype=np.int64)


def rref_rank(A):
    A = A.copy() % Q
    m, nc = A.shape
    r = 0
    for c in range(nc):
        nzr = np.nonzero(A[r:, c])[0]
        if nzr.size == 0:
            continue
        i = r + int(nzr[0])
        A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), Q - 2, Q)) % Q
        for j in np.nonzero(A[:, c])[0]:
            if j != r:
                A[j] = (A[j] - A[j, c] * A[r]) % Q
        r += 1
        if r == m:
            break
    return r


def nullspace_dim2(M2):
    return M2.shape[1] - rref_rank(M2.T) if M2.size else 0


def dual_rows(S):
    M2 = np.array([[1] * len(S), [int(DOM[i]) for i in S]], dtype=np.int64)
    # nullspace of 2 x |S|
    A = M2.copy() % Q
    r = rref_rank(A)
    # build basis by brute: solve for each free col
    A2, piv = A, []
    # redo rref tracking pivots
    A = M2.copy() % Q
    m, nc = A.shape
    rr = 0
    piv = []
    for c in range(nc):
        nzr = np.nonzero(A[rr:, c])[0]
        if nzr.size == 0:
            continue
        i = rr + int(nzr[0])
        A[[rr, i]] = A[[i, rr]]
        A[rr] = (A[rr] * pow(int(A[rr, c]), Q - 2, Q)) % Q
        for j in np.nonzero(A[:, c])[0]:
            if j != rr:
                A[j] = (A[j] - A[j, c] * A[rr]) % Q
        piv.append(c)
        rr += 1
        if rr == m:
            break
    basis = []
    for cfree in range(nc):
        if cfree in piv:
            continue
        v = np.zeros(nc, dtype=np.int64)
        v[cfree] = 1
        for k, pc in enumerate(piv):
            v[pc] = (-int(A[k, cfree])) % Q
        basis.append(v)
    return basis


def incidences(f1, f2):
    g = np.arange(Q, dtype=np.int64)
    P = ((f1[None, :] + g[:, None] * f2[None, :]) % Q).astype(np.int16)
    agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)
    out = []
    for gam in np.nonzero(agree.max(axis=0) >= L)[0]:
        wbest = int(np.argmax(agree[:, gam]))
        A = tuple(np.nonzero(CW[wbest] == P[gam])[0].tolist())
        out.append((int(gam), A))
    return out


def pair_far(f1, f2):
    a1 = CW == f1.astype(np.int16)[None, :]
    a2 = CW == f2.astype(np.int16)[None, :]
    l1 = np.nonzero(a1.sum(1) >= L)[0]
    l2 = np.nonzero(a2.sum(1) >= L)[0]
    return not any(int((a1[u] & a2[v]).sum()) >= L for u in l1 for v in l2)


def spectrum(name, f1, f2):
    inc = incidences(f1, f2)
    if not inc:
        print(f"  {name:>22}: no incidences")
        return
    rows = []
    for gam, S in inc:
        for h in dual_rows(S):
            row = np.zeros(2 * N, dtype=np.int64)
            for pos, i in enumerate(S):
                row[i] = h[pos] % Q
                row[N + i] = (gam * h[pos]) % Q
            rows.append(row)
    Msys = np.array(rows, dtype=np.int64)
    Csys = Msys.shape[0]
    rank = rref_rank(Msys)
    dep = Csys - rank
    ov = sum(1 for i in range(len(inc)) for j in range(i)
             if len(set(inc[i][1]) & set(inc[j][1])) >= 3)
    R = len(inc)
    generic_dep = max(0, Csys - 28)          # rows live in (C-perp)^2, dim 28
    excess = dep - generic_dep
    pf = pair_far(f1, f2)
    print(f"  {name:>22}: R={R:>3}  constraints={Csys:>3}  rank={rank:>2}"
          f"  dep={dep:>3}  ambient-forced={generic_dep:>3}"
          f"  EXCESS={excess:>3}  overlap-pairs={ov:>4}  pair-far={pf}")
    return excess, ov


def main():
    rng = random.Random(9)
    nprng = np.random.default_rng(4)
    print("=" * 108)
    print("E3: DEPENDENCY SPECTRUM at (q=97, n=16, k=2, t=11) -- dep beyond"
          " the ambient (C-perp)^2 cap vs support overlaps")
    print("=" * 108)
    print("  EXCESS = dependencies beyond what 2n -> 28-dim ambient forces;"
          "  overlap-pairs = #incidence pairs sharing >= 3 points.")
    print("  fork: EXCESS tracked by overlaps => matroid fundamental;"
          "  skeleton EXCESS >> overlaps => arithmetic fundamental.\n")

    spectrum("skeleton (9,4)", mono(9), mono(4))
    spectrum("skeleton (8,5)", mono(8), mono(5))
    spectrum("skeleton (13,4)", mono(13), mono(4))

    # hybrid: perturb (9,4) by 2 coords, greedy improve on CA for 250 steps
    f1, f2 = mono(9).copy(), mono(4).copy()
    for _ in range(2):
        (f1 if rng.random() < 0.5 else f2)[rng.randrange(N)] = rng.randrange(Q)
    best = len(incidences(f1, f2))
    for _ in range(250):
        which, i = rng.randrange(2), rng.randrange(N)
        old = (f1 if which == 0 else f2)[i]
        (f1 if which == 0 else f2)[i] = rng.randrange(Q)
        v = len(incidences(f1, f2)) if pair_far(f1, f2) else 0
        if v >= best:
            best = v
        else:
            (f1 if which == 0 else f2)[i] = old
    spectrum("hybrid (greedy from 9,4)", f1, f2)

    # random lines with >= 2 incidences (the gas)
    found = 0
    while found < 3:
        f1 = nprng.integers(0, Q, N).astype(np.int64)
        f2 = nprng.integers(0, Q, N).astype(np.int64)
        if len(incidences(f1, f2)) >= 2:
            spectrum(f"random gas #{found + 1}", f1, f2)
            found += 1


if __name__ == "__main__":
    main()
