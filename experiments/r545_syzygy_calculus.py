#!/usr/bin/env python3
"""R545 — the syzygy calculus for the horizon corner's middle cells.

Object: e_j(U) = 0 for pair-free U (|U| = m, addresses mod n = 2h) forces a perfect
matching M on the j-subsets, matched pairs' sums differing by h (R544's criterion).
Matched pairs sharing all but one element are instant kills (forced antipode), so M
is a perfect matching of the graph G_{m,j}: vertices = j-subsets, edges = pairs with
|A cap B| <= j-2.

Each matching yields equations  <chi_A - chi_B, x> == h (mod 2h),  rows v_i in Z^m.
KILLS (valid for every 2-power n simultaneously):
  K1: an integer syzygy  sum c_i v_i = 0  with  sum c_i odd   ==> 0 == h, absurd.
  K3: sum c_i v_i = e_b - e_c                                  ==> x_b - x_c in {0, h}, absurd.
  K2: sum c_i v_i = 2(e_b - e_c) with sum c_i even             ==> x_b == x_c mod h, absurd.
If EVERY perfect matching of G_{m,j} is killed, then e_j(U) != 0 for every pair-free
U in every mu_{2^k} — a finite certificate for the cell, no counting anywhere.

Validates (4,2) [K2] and (5,2) [K1, six Petersen 1-factors], then sweeps (6,3).
"""
import sys
from itertools import combinations


# ---------- exact integer Smith normal form (small matrices) ----------

def snf(A):
    """Return (D, U, W) with U*A*W = D, U,W unimodular, D in Smith-ish diagonal form.
    A is a list of lists (r x c)."""
    r, c = len(A), len(A[0])
    D = [row[:] for row in A]
    U = [[int(i == j) for j in range(r)] for i in range(r)]
    W = [[int(i == j) for j in range(c)] for i in range(c)]

    def swap_rows(i, j):
        D[i], D[j] = D[j], D[i]
        U[i], U[j] = U[j], U[i]

    def swap_cols(i, j):
        for row in D:
            row[i], row[j] = row[j], row[i]
        for row in W:
            row[i], row[j] = row[j], row[i]

    def addmul_row(i, j, k):   # row_i += k*row_j
        D[i] = [a + k * b for a, b in zip(D[i], D[j])]
        U[i] = [a + k * b for a, b in zip(U[i], U[j])]

    def addmul_col(i, j, k):   # col_i += k*col_j
        for row in D:
            row[i] += k * row[j]
        for row in W:
            row[i] += k * row[j]

    t = 0
    while t < min(r, c):
        # find pivot: smallest nonzero |entry| in D[t:][t:]
        piv = None
        for i in range(t, r):
            for j in range(t, c):
                if D[i][j] != 0 and (piv is None or abs(D[i][j]) < abs(D[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        swap_rows(t, piv[0]); swap_cols(t, piv[1])
        done = False
        while not done:
            done = True
            for i in range(t + 1, r):
                if D[i][t] % D[t][t] != 0:
                    addmul_row(i, t, -(D[i][t] // D[t][t]))
                    swap_rows(t, i); done = False; break
                elif D[i][t] != 0:
                    addmul_row(i, t, -(D[i][t] // D[t][t]))
            if not done:
                continue
            for j in range(t + 1, c):
                if D[t][j] % D[t][t] != 0:
                    addmul_col(j, t, -(D[t][j] // D[t][t]))
                    swap_cols(t, j); done = False; break
                elif D[t][j] != 0:
                    addmul_col(j, t, -(D[t][j] // D[t][t]))
        t += 1
    return D, U, W


def mat_vec(M, v):
    return [sum(a * b for a, b in zip(row, v)) for row in M]


class MatchingTester:
    """Given matched pairs [(A_i, B_i)], decide K1/K2/K3."""

    def __init__(self, pairs, m):
        self.m = m
        self.rows = []
        for A, B in pairs:
            v = [0] * m
            for x in A:
                v[x] += 1
            for x in B:
                v[x] -= 1
            self.rows.append(v)
        self.k = len(self.rows)
        # A_mat = transpose(rows): m x k;  A_mat @ c = sum c_i v_i
        self.A = [[self.rows[i][j] for i in range(self.k)] for j in range(m)]
        self.D, self.U, self.W = snf(self.A)
        self.rank = sum(1 for i in range(min(m, self.k)) if self.D[i][i] != 0)
        # kernel basis: columns of W beyond rank
        self.kernel = [[self.W[i][j] for i in range(self.k)]
                       for j in range(self.rank, self.k)]

    def k1(self):
        return any(sum(v) % 2 for v in self.kernel)

    def solve(self, t):
        """Return one integer solution c of A c = t, or None."""
        Ut = mat_vec(self.U, t)
        y = [0] * self.k
        for i in range(self.m):
            d = self.D[i][i] if i < min(self.m, self.k) else 0
            if i < self.rank:
                if Ut[i] % d != 0:
                    return None
                y[i] = Ut[i] // d
            else:
                if Ut[i] != 0:
                    return None
        return mat_vec(self.W, y) if self.k else None

    def pin(self, b, c):
        """If e_b - e_c is in the Q-rowspan, return (a, sigma) where the minimal
        d with d(e_b - e_c) in L has d = 2^a * odd, and sigma = weight parity of
        the witness combination.  Then 2^a (x_b - x_c) == sigma*h (mod 2h).
        Returns None if not rationally pinned."""
        import math
        t = [0] * self.m
        t[b], t[c] = 1, -1
        Ut = mat_vec(self.U, t)
        for i in range(self.rank, self.m):
            if Ut[i] != 0:
                return None
        d = 1
        for i in range(self.rank):
            di = self.D[i][i]
            g = math.gcd(di, Ut[i]) if Ut[i] else di
            d = d * (di // g) // math.gcd(d, di // g)   # lcm(d, di/g)
        d = abs(d)
        y = [0] * self.k
        for i in range(self.rank):
            y[i] = d * Ut[i] // self.D[i][i]
        sol = mat_vec(self.W, y)
        a = (d & -d).bit_length() - 1                    # v_2(d)
        return a, sum(sol) % 2

    def kill_pin(self):
        """K3': pinned with a = 0 (x_b - x_c in {0, h});
        K2': pinned with a = 1, sigma even (x_b == x_c mod h)."""
        for b in range(self.m):
            for c in range(b + 1, self.m):
                p = self.pin(b, c)
                if p is None:
                    continue
                a, sigma = p
                if a == 0:
                    return ("K3", (b, c, sigma))
                if a == 1 and sigma % 2 == 0:
                    return ("K2", (b, c, sigma))
        return None

    def verdict(self):
        if self.k1():
            return "K1"
        kp = self.kill_pin()
        if kp:
            return kp[0]
        return None


def perfect_matchings(verts, allowed):
    """DFS enumeration of perfect matchings; yields lists of (A, B)."""
    verts = list(verts)
    n = len(verts)
    idx = {v: i for i, v in enumerate(verts)}
    adj = [[idx[u] for u in allowed(v)] for v in verts]

    used = [False] * n
    match = []

    def dfs():
        i = 0
        while i < n and used[i]:
            i += 1
        if i == n:
            yield list(match)
            return
        used[i] = True
        for j in adj[i]:
            if j > i and not used[j]:
                used[j] = True
                match.append((verts[i], verts[j]))
                yield from dfs()
                match.pop()
                used[j] = False
        used[i] = False

    yield from dfs()


def sweep(m, j, verbose=True):
    verts = [frozenset(s) for s in combinations(range(m), j)]

    def allowed(v):
        return [u for u in verts if u != v and len(u & v) <= j - 2]

    counts = {"K1": 0, "K3": 0, "K2": 0, None: 0}
    survivors = []
    total = 0
    for M in perfect_matchings(verts, allowed):
        total += 1
        v = MatchingTester(M, m).verdict()
        counts[v] += 1
        if v is None:
            survivors.append(M)
    print(f"({m},{j}): {total} perfect matchings of G_{{{m},{j}}}; "
          f"kills K1={counts['K1']} K3={counts['K3']} K2={counts['K2']}; "
          f"SURVIVORS={counts[None]}")
    if survivors and verbose:
        for M in survivors[:5]:
            print("  survivor:", sorted((tuple(sorted(A)), tuple(sorted(B))) for A, B in M))
    return survivors


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    if which == "small":
        sweep(4, 2)   # expect: 1 matching (complement), K2-killed
        sweep(5, 2)   # expect: 6 Petersen 1-factors, K1-killed
    elif which == "63":
        sweep(6, 3, verbose=True)
    elif which == "82":
        sweep(8, 2, verbose=False)
