r"""The general statement: rich pencils are torsion cosets -- fold, mirror, rotation, and the DOOR cosets.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 172.
  GA  [P] any pencil with TWO fibres on the circle is invariant under P -> P* (P*(X) = X^d conj P(1/conj X)); hence it is <A, A*> with A = X a(X), and along it
      e_j(lambda) = s_j + lambda conj(s_(d-j)),  s_j = e_j(foci), the d-1 roots of a = the companions of the infinity x = 0.      (census pencils, d = 3, 4)
  GB  [P] DOORS.  A fibre contains the diameter {x, -x} iff F(x) = A(x)A*(-x) - A(-x)A*(x) = 0, and F = x G(x^2) with deg G <= d-1: either the pencil is a pullback by the
      fold (F = 0 identically), or AT MOST d - 1 DIAMETERS occur in its fibres (the tangents from the centre to the envelope, of class d - 1)
  GC  [P] THE QUARTIC DOOR COSET.  For any m_1, m_2, m_3 and any c:  Q_i = (X^2 - m_j m_k)(X^2 - 2 c m_i X + m_i^2)  are linearly dependent: the diameter along the bisector of
      two directions with the chord of half-angle phi (c = cos phi) centred at the third.  Q_m = (X^2 - P/m)(X^2 - 2cmX + m^2) runs on a NODAL CUBIC in a plane and three
      members are collinear iff m_1 m_2 m_3 = P: the group law of G_m -- which is why such a pencil has exactly three fibres.      (random points over C and over F_p)
  GD  [exhaustive] CLASSIFICATION of the base-point-free pencils with >= 3 fibres on the 2^m-gon:
        d = 3: n = 16: 64, n = 32: 1920  -- all on the cubic door coset of section 171 (the inconic centred halfway to a vertex)
        d = 4: n = 16: 57, n = 32: 3569  -- quartic door coset (48 / 3360), folds of Theorem-O triple points, mirror classes (e_4 constant), the cosets of mu_4 (rotation)
      NO ISOLATED PENCIL at any of these sizes; outside fold / mirror / rotation every rich pencil has exactly three fibres and uses ALL its d - 1 doors
"""
import sys, os, itertools, collections, cmath, math, random, time
import numpy as np
P = 1179649; G = next(x for x in range(2, 50) if pow(x, (P - 1) // 2, P) != 1)
def census0(n, d):
    """pencils with >= 3 fibres inside the polygon, found from the fibres through the position 0 and closed under rotation"""
    z = pow(G, (P - 1) // n, P); X = np.array([pow(z, k, P) for k in range(n)], dtype=np.int64); sets = list(itertools.combinations(range(n), d)); S = np.array(sets)
    Q = np.ones((len(sets), n), dtype=np.int64)
    for j in range(d): Q = Q * ((X[None, :] - X[S[:, j]][:, None]) % P) % P
    inv = np.ones_like(Q); b = Q.copy(); e = P - 2
    while e:
        if e & 1: inv = inv * b % P
        b = b * b % P; e >>= 1
    member = np.zeros((len(sets), n), dtype=bool)
    for j in range(d): member[np.arange(len(sets)), S[:, j]] = True
    found = set(); sent = -1 - np.arange(n)[None, :]
    for ia, A in enumerate(sets):
        if A[0] != 0: break
        R = np.where(member | member[ia][None, :], sent, (Q[ia][None, :] * inv) % P); Rs = np.sort(R, axis=1)
        for ib in np.nonzero(((Rs[:, d - 1:] == Rs[:, :n - d + 1]) & (Rs[:, d - 1:] >= 0)).any(axis=1))[0]:
            if ib == ia: continue
            vals = collections.Counter(int(v) for v in R[ib] if v >= 0); fib = [tuple(k for k in range(n) if R[ib][k] == v) for v, c in vals.items() if c == d]
            if fib: found.add(frozenset([A, sets[ib]] + fib))
    full = {frozenset(tuple(sorted((a + c) % n for a in T)) for T in F) for F in found for c in range(n)}; sub = set()
    for H in full:
        if len(H) > 3:
            for k in range(3, len(H)):
                for c in itertools.combinations(sorted(H), k): sub.add(frozenset(c))
    return {F for F in full if F not in sub}
def cubic_coset(n):
    h = n // 2; out = set()
    for T in itertools.combinations(range(n), 3):
        for p3 in T:
            p1, p2 = [q for q in T if q != p3]
            if (p1 + p3) % 2 or (p2 + p3) % 2: continue
            R1 = tuple(sorted({((p1 + p3 + h) // 2) % n, ((p1 + p3 + h) // 2 + h) % n, (p3 + p2 - p1 + h) % n})); R2 = tuple(sorted({((p2 + p3 + h) // 2) % n, ((p2 + p3 + h) // 2 + h) % n, (p3 + p1 - p2 + h) % n}))
            if len(R1) == 3 and len(R2) == 3 and len(set(T) | set(R1) | set(R2)) == 9: out.add(frozenset((T, R1, R2)))
    return out
def quartic_coset(n):
    h = n // 2; out = set()
    for f in range(0, 2 * n, 2):
        for c0 in (0, 2):
            for tr in itertools.combinations([mu for mu in range(2 * n) if mu % 4 == c0], 3):
                fibres = []
                for i in range(3):
                    j, k = [x for x in range(3) if x != i]; dp = ((tr[j] + tr[k]) // 4) % h; fibres.append(tuple(sorted({dp, dp + h, ((tr[i] + f) // 2) % n, ((tr[i] - f) // 2) % n})))
                if all(len(F) == 4 for F in fibres) and len(set().union(*map(set, fibres))) == 12: out.add(frozenset(fibres))
    return out
def GC():
    rng = random.Random(1); cnt = 0
    for _ in range(200):
        m = [cmath.exp(2j * math.pi * rng.random()) for _ in range(3)]; c = rng.uniform(-1, 1); Pm = m[0] * m[1] * m[2]
        rows = [[1, -2 * c * mi, mi * mi - Pm / mi, 2 * c * Pm, -Pm * mi] for mi in m]; assert np.linalg.matrix_rank(np.array(rows), tol=1e-9) == 2
        m[2] *= cmath.exp(0.3j); rows = [[1, -2 * c * mi, mi * mi - Pm / mi, 2 * c * Pm, -Pm * mi] for mi in m]; assert np.linalg.matrix_rank(np.array(rows), tol=1e-9) == 3   # m1 m2 m3 != P: independent
        cnt += 1
    for _ in range(200):                                                                   # the same identity over F_p
        m = [rng.randrange(1, P) for _ in range(3)]; c = rng.randrange(P); Pm = m[0] * m[1] * m[2] % P
        rows = [[1, -2 * c * mi % P, (mi * mi - Pm * pow(mi, -1, P)) % P, 2 * c * Pm % P, -Pm * mi % P] for mi in m]
        al = [(m[1] - m[2]) % P, (m[2] - m[0]) % P, (m[0] - m[1]) % P]; assert all(sum(a * r[j] for a, r in zip(al, rows)) % P == 0 for j in range(5)); cnt += 1
    print(f"PASS GC  quartic door coset: (X^2 - m_j m_k)(X^2 - 2c m_i X + m_i^2), i = 1, 2, 3, are dependent for any m_i, c; on the nodal cubic m -> Q_m three members are collinear iff m_1 m_2 m_3 = P ({cnt} random cases over C and F_p)")
def GA_GB_GD():
    res = {}
    for n, d in ((16, 3), (32, 3), (16, 4), (32, 4)):
        t0 = time.time(); h = n // 2; pencils = census0(n, d); coset = cubic_coset(n) if d == 3 else quartic_coset(n); z = [cmath.exp(2j * math.pi * k / n) for k in range(n)]; kinds = collections.Counter()
        assert coset <= pencils
        for F in pencils:
            Ts = sorted(F); doors = sum(1 for T in Ts for a in T if a < h and (a + h) % n in T); fold = all(all((a + h) % n in T for a in T) for T in Ts); mirror = len({sum(T) % n for T in Ts}) == 1
            if F in coset: kind = 'door coset'; assert len(Ts) == 3 and (doors == d - 1 or fold)
            elif mirror: kind = 'mirror (e_d constant)'
            elif fold: kind = 'fold of a rich pencil of lower degree'
            else: kind = 'ISOLATED'
            kinds[kind] += 1
            if not fold and not mirror: assert doors <= d - 1                                                                # GB: at most d - 1 doors
            if n == 16 and not mirror:                                                                                        # GA: e_j = s_j + lambda conj(s_(d-j))
                E = []
                for T in Ts:
                    e = [1] + [0] * d
                    for a in T:
                        for j in range(d, 0, -1): e[j] += z[a] * e[j - 1]
                    E.append(e)
                lam = [e[d] for e in E]
                for j in range(1, d):
                    cj = (E[0][j] - E[1][j]) / (lam[0] - lam[1]); sj = E[0][j] - lam[0] * cj
                    ck = (E[0][d - j] - E[1][d - j]) / (lam[0] - lam[1]); sk = E[0][d - j] - lam[0] * ck
                    assert abs(cj - sk.conjugate()) < 1e-8 and all(abs(E[i][j] - (sj + lam[i] * cj)) < 1e-8 for i in range(len(Ts)))
        assert kinds['ISOLATED'] == 0; res[(d, n)] = (len(pencils), dict(kinds)); print(f"         d = {d}, n = {n}: {len(pencils)} rich pencils {dict(kinds)}   [{time.time()-t0:.0f} s]"); sys.stdout.flush()
    assert [res[k][0] for k in ((3, 16), (3, 32), (4, 16), (4, 32))] == [64, 1920, 57, 3569]
    print("PASS GA  real structure e_j = s_j + lambda conj(s_(d-j)) on every non-mirror pencil (n = 16)")
    print("PASS GB  at most d - 1 doors in every pencil that is neither a fold nor a mirror class; the door cosets use all of them")
    print("PASS GD  classification: every rich pencil is a door coset, a fold of a lower-degree rich pencil, a mirror class or a rotation class -- NO isolated pencil (d = 3, 4; n = 16, 32)")
if __name__ == "__main__":
    GC(); GA_GB_GD()
