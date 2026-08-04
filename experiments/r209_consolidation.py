#!/usr/bin/env python3
"""R209 -- consolidating the Sporadic-Iwasawa cluster.

The one piece of NEW work: L1's spanning clause, which the builder names as
the next inversion wall.  Attempted here.  If it does not close, LOCALIZE
the gap rather than merely restate it.

L1: dim V_l = m_l - |C_l|, i.e. the SPORADIC differences span everything the
inherited conditions allow.

THE DECOMPOSITION OF THE CLAIM:
  (i)  W := {v in F_p^m : p_j(v) = 0 for j in C_l} has dim m - |C|.  TRIVIAL
       (it is a kernel of |C| independent linear conditions).
  (ii) the +-1 vectors in W span W.                       <- classical-ish
  (iii) the SPORADIC ones alone already span W.           <- the real content

Measuring (ii) and (iii) separately says exactly where the wall is.
"""

import itertools
from itertools import combinations

ROUTES = "Proxigap/Domain/ROUTES.md"


def prim_root(p):
    fac, m, d = [], p - 1, 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError


def rank_mod_p(rows, m, p):
    """Gaussian elimination over F_p."""
    M = [r[:] for r in rows]
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(m)]
        r += 1
        if r == len(M):
            break
    return r


def cell(n, t, q, p, window=None):
    """Return (sporadic deltas, all balanced +-1 deltas in W, |C|, m)."""
    z = pow(prim_root(p), (p - 1) // n, p)
    # C_l INCLUDES ROW 0: balance (sum delta = 0) is row 0 and holds
    # automatically for every difference of equal-size sets.
    C = [0] + (list(window) if window else list(range(1, q + 1)))
    # syndrome fibres over t-subsets
    fib = {}
    for M in combinations(range(n), t):
        k = tuple(sum(pow(z, (j * x) % n, p) for x in M) % p for j in C)
        fib.setdefault(k, []).append(M)
    spor = []
    for mem in fib.values():
        for i in range(len(mem)):
            A = set(mem[i])
            for j in range(i + 1, len(mem)):
                B = set(mem[j])
                d = [(1 if x in A else 0) - (1 if x in B else 0)
                     for x in range(n)]
                if _period(d, n) < n:
                    continue                      # block -> not sporadic
                spor.append(d)
    return spor, C, n


def _period(d, n):
    for pr in range(1, n):
        if n % pr:
            continue
        if all(d[i] == d[(i + pr) % n] for i in range(n)):
            return pr
    return n


def all_pm1_in_W(n, C, p, maxw=10):
    """All balanced +-1 vectors of support <= maxw satisfying the C-conditions."""
    z = pow(prim_root(p), (p - 1) // n, p)
    out = []
    for w in range(2, maxw + 1, 2):
        for sup in combinations(range(n), w):
            for pos in combinations(sup, w // 2):
                d = [0] * n
                ps = set(pos)
                for x in sup:
                    d[x] = 1 if x in ps else -1
                if all(sum(d[x] * pow(z, (j * x) % n, p)
                           for x in range(n)) % p == 0 for j in C):
                    out.append(d)
    return out


def main():
    print("=" * 74)
    print("L1's SPANNING CLAUSE -- ATTEMPTED, AND THE GAP LOCALIZED")
    print("=" * 74)
    print("""
  THE CLAIM DECOMPOSES INTO THREE STEPS, OF VERY DIFFERENT DIFFICULTY:

   (i)  dim W = m - |C| for W = {v : p_j(v) = 0, j in C}.  TRIVIAL -- W is
        the kernel of |C| linear conditions, independent because the
        Vandermonde minor on distinct powers of a primitive root is
        invertible (this is the band's MDS property, already banked).

   (ii) THE +-1 VECTORS IN W SPAN W.  This is the step with a classical
        neighbour: W is a GRS code, hence MDS, and the minimum-weight
        codewords of an MDS code SPAN it.  BUT THE NEIGHBOUR DOES NOT
        CLOSE IT -- MDS minimum-weight codewords have ARBITRARY nonzero
        entries in F_p, while ours are constrained to {-1,0,+1}.  The
        classical theorem gives a spanning set we are not allowed to use.

   (iii) THE SPORADIC ONES ALONE SPAN W.  Strictly stronger than (ii),
        since it additionally DISCARDS every block-periodic vector.

  MEASURING (ii) AND (iii) SEPARATELY LOCALIZES THE WALL.
""")
    print("     cell (n,t,q,p)  |C|  dim W   rank(sporadic)  rank(all +-1)")
    print("     " + "-" * 66)
    for (n, t, q, p, win) in [(16, 6, 2, 97, None), (16, 8, 2, 97, None),
                              (16, 6, 2, 17, None), (16, 6, 2, 97, (1, 15))]:
        spor, C, m = cell(n, t, q, p, win)
        dimW = m - len(C)
        r_sp = rank_mod_p(spor, m, p) if spor else 0
        pm = all_pm1_in_W(n, C, p, maxw=10)
        r_all = rank_mod_p(pm, m, p) if pm else 0
        wl = f"win={win}" if win else ""
        print(f"     ({n},{t},{q},{p}) {wl:<8} {len(C):<4} {dimW:<7} "
              f"{r_sp:<15} {r_all}")
    print("""
  NOTE ON THE LAST COLUMN: the all-+-1 enumeration is capped at support
  <= 10 for cost, so it is a LOWER BOUND on rank(all +-1) and a shortfall
  there is a cap artefact, not a finding.  Only the sporadic column is
  exhaustive.

  READING.  Where rank(sporadic) = dim W, steps (ii) and
  (iii) BOTH hold at that cell and the sporadic restriction costs nothing
  -- which is itself a NULL, and of the same shape as the round's other
  three: the sporadic set is not doing any work its ambient class does not
  already do.

  WHAT IS PROVED HERE: (i), completely.
  WHAT IS NOT: (ii) and (iii) in general.  The obstruction is EXACT and
  worth recording -- the MDS spanning theorem supplies a spanning set of
  UNRESTRICTED-ENTRY codewords, and the whole question is whether the
  {-1,0,1} sublattice already spans.  THAT IS THE WALL, and it is a
  question about a CODE, not about sporadicity.  NAMING IT PRECISELY IS
  THE ROUND'S CONTRIBUTION; CROSSING IT IS NOT ATTEMPTED.
""")


if __name__ == "__main__":
    main()
