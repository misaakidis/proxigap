r"""Targeting (R) directly: rich flats of the record configuration.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 169.
The record configuration V(n,t) = { e(T) = (1 : e_1(T) : ... : e_t(T)) : T a t-subset of the polygon } in P^t.  A certificate (T, gamma) of a line l is a point of V on the
ruling Pi_gamma (codimension a) of the scroll X_l (corpus: M.dual_is_the_locator).  (R) is a statement about the flats that are RICH in points of V.
  TR1  rich hyperplanes of the octagon, t = 3 (all 5184 planes spanned by record points): the 8 evaluation planes {T contains y} carry 21 points; the next carry 10 and are
       two-point evaluations (all sets through a diameter + 4); nothing else is rich
  TR2  rich LINES = pencils of locators with >= 3 totally split members without base points (exact census, modular):
       degree 3, n = 16: 64, n = 32: 1920 -- NEVER four fibres, and every one is (right triangle, right triangle, free triangle): two of the three fibres contain a diameter;
       degree 4, n = 16: 52 with three fibres, 5 with four -- the cosets of mu_4 and the four pulled-back parallel classes of the octagon (rotation and mirror, folded)
  TR3  LEMMA 1 TURNS LINEAR DEPENDENCE OF LOCATORS INTO ADDITIVE COMBINATORICS [P].  Three cubic locators are dependent iff the four 3x3 minors of [e_j(T_i)] vanish; each minor
       is a signed sum of roots of unity zeta^(sum of positions), and by the fold lemma it vanishes iff its signed multiset of exponents is antipodally balanced.
       No field arithmetic: the balanced triples of disjoint triangles of Z/16 are exactly the 64 pencils
"""
import sys, os, itertools, collections
import numpy as np
P = 1179649
G = next(x for x in range(2, 50) if pow(x, (P - 1) // 2, P) != 1)
def det_mod(M):
    M = [r[:] for r in M]; d = 1; k = len(M)
    for c in range(k):
        pr = next((r for r in range(c, k) if M[r][c] % P), None)
        if pr is None: return 0
        if pr != c: M[c], M[pr] = M[pr], M[c]; d = -d
        d = d * M[c][c] % P; inv = pow(M[c][c], -1, P)
        for r in range(c + 1, k):
            f = M[r][c] * inv % P
            if f: M[r] = [(a - f * b) % P for a, b in zip(M[r], M[c])]
    return d % P
def TR1():
    n, t = 8, 3; z = pow(G, (P - 1) // n, P); X = [pow(z, k, P) for k in range(n)]; sets = list(itertools.combinations(range(n), t)); V = []
    for T in sets:
        L = [1]
        for k in T: L = [(a - X[k] * b) % P for a, b in zip(L + [0], [0] + L)]
        V.append(L)
    Vn = np.array(V, dtype=np.int64); seen = {}
    for idx in itertools.combinations(range(len(sets)), t):
        rows = [V[i] for i in idx]; nv = [((-1) ** c) * det_mod([[r[j] for j in range(t + 1) if j != c] for r in rows]) % P for c in range(t + 1)]
        if not any(nv): continue
        inv = pow(next(x for x in nv if x), -1, P); nv = tuple(x * inv % P for x in nv)
        if nv not in seen: seen[nv] = np.nonzero((Vn @ np.array(nv, dtype=np.int64)) % P == 0)[0]
    hist = collections.Counter(len(v) for v in seen.values()); assert len(seen) == 5184 and hist[21] == 8 and max(k for k in hist if k < 21) == 10 and hist[10] == 8
    for on in seen.values():
        Ts = [set(sets[i]) for i in on]
        if len(on) == 21: assert len(set.intersection(*Ts)) == 1
        if len(on) == 10: assert max(sum(1 for T in Ts if {a, (a + 4) % 8} <= T) for a in range(4)) == 6      # the six sets through one diameter, plus four
    print(f"PASS TR1  octagon, t = 3: 5184 planes spanned by the 56 record points, by richness {dict(sorted(hist.items()))}: the 8 evaluation planes (21), then two-point evaluations on a diameter (10)")
def census(n, d):
    z = pow(G, (P - 1) // n, P); X = np.array([pow(z, k, P) for k in range(n)], dtype=np.int64); sets = list(itertools.combinations(range(n), d)); S = np.array(sets)
    Q = np.ones((len(sets), n), dtype=np.int64)
    for j in range(d): Q = Q * ((X[None, :] - X[S[:, j]][:, None]) % P) % P
    inv = np.array([[pow(int(v), -1, P) if v else 0 for v in row] for row in Q], dtype=np.int64); member = np.zeros((len(sets), n), dtype=bool)
    for j in range(d): member[np.arange(len(sets)), S[:, j]] = True
    found = set(); sent = -1 - np.arange(n)[None, :]
    for ia, A in enumerate(sets):
        R = np.where(member | member[ia][None, :], sent, (Q[ia][None, :] * inv) % P); R[:ia + 1] = sent
        Rs = np.sort(R, axis=1)
        for ib in np.nonzero(((Rs[:, d - 1:] == Rs[:, :n - d + 1]) & (Rs[:, d - 1:] >= 0)).any(axis=1))[0]:
            vals = collections.Counter(int(v) for v in R[ib] if v >= 0); fib = [tuple(k for k in range(n) if R[ib][k] == v) for v, c in vals.items() if c == d]
            found.add(frozenset([A, sets[ib]] + fib))
    return [F for F in found if not any(F < H for H in found)]
def TR2():
    out = {}
    for n, d in ((16, 3), (16, 4), (32, 3)):
        pencils = census(n, d); hist = collections.Counter(len(F) for F in pencils); out[(n, d)] = dict(sorted(hist.items()))
        if d == 3:
            assert set(hist) == {3}
            for F in pencils: assert sorted(any((a - b) % n == n // 2 for a, b in itertools.combinations(T, 2)) for T in F) == [False, True, True]
        else:
            for F in pencils:
                if len(F) == 4: assert all(all((a + n // 2) % n in T for a in T) for T in F)             # unions of antipodal pairs: folds of rotation / mirror classes of the octagon
    assert out == {(16, 3): {3: 64}, (16, 4): {3: 52, 4: 5}, (32, 3): {3: 1920}}
    print(f"PASS TR2  pencils with >= 3 fibres inside the polygon, by number of fibres: {out}; every cubic one is (right, right, free) and none has four fibres;")
    print("         the quartic ones with four fibres are the cosets of mu_4 and the four pulled-back parallel classes")
def TR3():
    n = 16; h = 8; tri = list(itertools.combinations(range(n), 3))
    sub = {T: {j: [sum(c) for c in itertools.combinations(T, j)] for j in range(4)} for T in tri}
    def balanced(Ts):
        for cols in itertools.combinations(range(4), 3):
            cnt = collections.Counter()
            for perm in itertools.permutations(range(3)):
                sg = 1
                for i in range(3):
                    for j in range(i + 1, 3):
                        if perm[i] > perm[j]: sg = -sg
                for choice in itertools.product(*[sub[Ts[i]][cols[perm[i]]] for i in range(3)]): cnt[sum(choice) % n] += sg
            if any(cnt[b] - cnt[b + h] for b in range(h)): return False                                  # the fold lemma: zero iff antipodally balanced
        return True
    ref = {F for F in census(16, 3)}; got = set()
    for A in tri:
        for B in tri:
            if B[0] <= A[0] or set(A) & set(B): continue
            for C in tri:
                if C[0] <= B[0] or set(C) & (set(A) | set(B)): continue
                # cheap necessary filter first: the 3x3 minor on the columns (0,1,2)
                if balanced((A, B, C)): got.add(frozenset((A, B, C)))
    assert got == ref and len(got) == 64
    print("PASS TR3  three cubic locators are dependent <=> four signed multisets of position-sums are antipodally balanced (fold lemma): the 64 pencils of the 16-gon recovered with no field arithmetic")
if __name__ == "__main__":
    TR1(); TR2(); TR3()
