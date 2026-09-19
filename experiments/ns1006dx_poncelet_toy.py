r"""Is (R) an elliptic-curve / lattice problem?  The toy game (8,4,2) as Poncelet's porism.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 161.
(n, N, a, t) = (8, 4, 2, 2): certificates are chords {Y1, Y2} of the octagon.  The kernel of the 2 x 3 Hankel pencil is L(Y; g) = c0(g) + c1(g) Y + c2(g) Y^2 with c_j QUADRATIC
in gamma: the spectral curve {L = 0} in P^1 x P^1 has bidegree (2,2), genus 1 when the quartic Delta(g) = c1^2 - 4 c0 c2 has distinct roots.  The chords are the tangents of a
conic K_l (the dual of the conic (e1(g), e2(g))): circle + inscribed conic = Poncelet.  (Poncelet/Blaschke pictures already appear in PRIZE_PROOF_NS1001 section 20.)
  EL1  [X] "many bad gammas => the spectral curve degenerates" is FALSE: all lines of P^3(F_17): the 24 lines with 7 bad gammas and 240 of the 256 with 6 have a smooth genus-1 curve
  EL2  large prime: the 280 maximisers W_S n W_S' (disjoint triangles, 6 bad gammas) ALL have a smooth genus-1 curve; triangles sharing a vertex give a singular one (3 or 4), sharing an edge 2
  EL3  PONCELET, FOR EVERY LINE.  The cubic locators killing both u and w form a PENCIL (4 - 2 = 2 dimensions): every line is a g^1_3 on the circle, i.e. a Poncelet porism
       of triangles -- from EVERY point of the circle (root of unity or not) the chain of tangent chords closes after 3 steps, for lines in a simplex and for generic lines alike.
       So the translation of the curve is ALWAYS 3-torsion: the group law of E is not a variable of the problem.  A bad gamma is a side with both ends on the octagon; a member
       of the porism with all three vertices on it is a simplex W_S containing the line (3 bad gammas at once); the maximisers are the porisms with two such members.
       What is asked of E is the torsion of the ambient torus G_m^2 on it (Lang / Laurent / Beukers-Smyth), not Mordell-Weil
  EL4  THE FOLD IS A TORSION COSET OF THE DETERMINANTAL VARIETY.  (16,8), a = M = 2, line (e_0, e_2): every x = (+-y_1, +-y_2, +-y_3) with y_j ANY non-zero field elements
       satisfies rank[V_x | u | w] <= t + 1 -- a coset of the subtorus {x_(2j) = -x_(2j-1)} of G_m^6 (lattice <e_(2j) - e_(2j-1)>, character -1) lies inside the variety;
       a random x does not.  Over Q-bar (R) is: which lattices of characters give such cosets -- only the fold's; at p, (K) is a shortest-vector statement in an ideal lattice
"""
import sys, os, itertools, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006a_section_free_frame import nullspace
class F:
    def __init__(s, p, g): s.p = p; s.mu = [pow(g, k, p) for k in range(8)]; assert len(set(s.mu)) == 8
    def pmul(s, a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): out[i + j] = (out[i + j] + x * y) % s.p
        return out
    def psub(s, a, b):
        n = max(len(a), len(b)); a = a + [0] * (n - len(a)); b = b + [0] * (n - len(b)); return [(x - y) % s.p for x, y in zip(a, b)]
    def kernel(s, u, w):
        q = [[u[i], w[i]] for i in range(4)]
        return (s.psub(s.pmul(q[1], q[3]), s.pmul(q[2], q[2])), s.psub(s.pmul(q[2], q[1]), s.pmul(q[0], q[3])), s.psub(s.pmul(q[0], q[2]), s.pmul(q[1], q[1])))
    def typ(s, u, w):
        p = s.p; c0, c1, c2 = s.kernel(u, w); D = s.psub(s.pmul(c1, c1), [4 * x % p for x in s.pmul(c0, c2)]); D = D + [0] * (5 - len(D)); e, d, c, b, a = D
        if not any(D): return 'Delta=0'
        I = (12 * a * e - 3 * b * d + c * c) % p; J = (72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3) % p
        return 'smooth' if (4 * I ** 3 - J * J) % p else 'singular'
    def nbad(s, u, w):
        p = s.p; bad = set()
        for x, y in itertools.combinations(s.mu, 2):
            e1, e2 = (x + y) % p, x * y % p
            A = [[(e2 * v[i] - e1 * v[i + 1] + v[i + 2]) % p for i in (0, 1)] for v in (u, w)]
            if (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p or (A[0] == [0, 0] and A[1] == [0, 0]): continue
            if A[1] == [0, 0]: bad.add('inf')
            else:
                i = 0 if A[1][0] else 1; bad.add((-A[0][i] * pow(A[1][i], -1, p)) % p)
        return len(bad)
def all_lines(p):
    for c0 in range(4):
        for c1 in range(c0 + 1, 4):
            f0 = [j for j in range(c0 + 1, 4) if j != c1]; f1 = list(range(c1 + 1, 4))
            for v0 in itertools.product(range(p), repeat=len(f0)):
                for v1 in itertools.product(range(p), repeat=len(f1)):
                    u = [0] * 4; w = [0] * 4; u[c0] = 1; w[c1] = 1
                    for j, x in zip(f0, v0): u[j] = x
                    for j, x in zip(f1, v1): w[j] = x
                    yield u, w
def EL1():
    K = F(17, 2); tab = collections.Counter()
    for u, w in all_lines(17): tab[(K.nbad(u, w), K.typ(u, w))] += 1
    assert sum(tab.values()) == 89030 and tab[(7, 'smooth')] == 24 and tab[(7, 'singular')] == 0 and tab[(6, 'smooth')] == 240 and tab[(6, 'singular')] == 16
    print("PASS EL1  [X] all 89030 lines of P^3(F_17): the 24 lines with 7 bad gammas and 240 of the 256 with 6 have a SMOOTH genus-1 spectral curve; many bad gammas does not degenerate it")
def simplex_line(K, S, S2):
    rows = []
    for T in (S, S2):
        L = [1]
        for k in T: L = K.pmul(L, [(-K.mu[k]) % K.p, 1])
        rows.append(L)
    ns = nullspace(rows, K.p); return None if len(ns) != 2 else ([int(x) for x in ns[0]], [int(x) for x in ns[1]])
def big():
    p = 1179649; g = next(x for x in range(2, 50) if pow(x, (p - 1) // 2, p) != 1); return F(p, pow(g, (p - 1) // 8, p))
def EL2():
    K = big(); tab = collections.Counter()
    for S, S2 in itertools.combinations(list(itertools.combinations(range(8), 3)), 2):
        ln = simplex_line(K, S, S2)
        if ln: tab[(len(set(S) & set(S2)), K.nbad(*ln), K.typ(*ln))] += 1
    assert dict(tab) == {(0, 6, 'smooth'): 280, (1, 3, 'singular'): 600, (1, 4, 'singular'): 240, (2, 2, 'singular'): 420}, tab
    print("PASS EL2  large prime: the 280 maximisers (two disjoint triangles, 6 bad gammas) all have a smooth genus-1 curve; a shared vertex gives a singular curve (3 or 4 bad), a shared edge 2")
def neighbours(K, c, Y):
    """the other ends of the chords of the family through Y: gammas with L(Y; g) = 0, then Y' = e2/Y"""
    from sympy import sqrt_mod
    p = K.p; q = [(c[0][i] + c[1][i] * Y + c[2][i] * Y * Y) % p for i in range(3)]                 # quadratic in gamma: q0 + q1 g + q2 g^2
    if q[2] == 0: return None
    disc = (q[1] * q[1] - 4 * q[0] * q[2]) % p; r = sqrt_mod(disc, p)
    if r is None: return None
    out = []
    for sg in (r, -r):
        gam = (-q[1] + sg) * pow(2 * q[2], -1, p) % p; ev = lambda cc: (cc[0] + cc[1] * gam + cc[2] * gam * gam) % p
        if ev(c[2]) == 0: return None
        out.append(ev(c[0]) * pow(ev(c[2]) * Y, -1, p) % p)
    return out
def joined(K, c, Y1, Y2):
    p = K.p; e1, e2 = (Y1 + Y2) % p, Y1 * Y2 % p                                                # a common gamma with c0 = e2 c2, c1 = -e1 c2
    A = K.psub(c[0], [e2 * x % p for x in c[2]]); B = [(x + e1 * y) % p for x, y in zip(c[1], c[2])]
    a0, a1, a2 = A; b0, b1, b2 = B                                                               # resultant of two quadratics in gamma
    res = ((a2 * b0 - a0 * b2) ** 2 - (a2 * b1 - a1 * b2) * (a1 * b0 - a0 * b1)) % p
    return res == 0
def EL3():
    K = big(); rng = random.Random(3); p = K.p; closed = tot = 0
    for _ in range(12):
        S = rng.sample(range(8), 3)
        L = [1]
        for k in S: L = K.pmul(L, [(-K.mu[k]) % p, 1])
        ns = nullspace([L], p); assert len(ns) == 3                                              # W_S
        cu, cw = [rng.randrange(p) for _ in ns], [rng.randrange(p) for _ in ns]                  # coefficients fixed per basis vector
        u = [sum(a * int(v[i]) for a, v in zip(cu, ns)) % p for i in range(4)]; w = [sum(a * int(v[i]) for a, v in zip(cw, ns)) % p for i in range(4)]
        c = [x + [0] * (3 - len(x)) for x in K.kernel(u, w)]; assert K.typ(u, w) == 'smooth' and K.nbad(u, w) == 3
        for _ in range(40):
            Y = rng.randrange(2, p); nb = neighbours(K, c, Y)
            if nb is None or nb[0] == nb[1]: continue
            tot += 1; closed += joined(K, c, nb[0], nb[1])
    assert closed == tot and tot > 100
    gen = gtot = 0
    for _ in range(12):
        u = [rng.randrange(p) for _ in range(4)]; w = [rng.randrange(p) for _ in range(4)]; c = [x + [0] * (3 - len(x)) for x in K.kernel(u, w)]
        for _ in range(40):
            Y = rng.randrange(2, p); nb = neighbours(K, c, Y)
            if nb is None or nb[0] == nb[1]: continue
            gtot += 1; gen += joined(K, c, nb[0], nb[1])
    assert gen == gtot and gtot > 100
    print(f"PASS EL3  Poncelet: the chain of tangent chords closes after 3 steps from EVERY point of the circle, for lines in a simplex ({closed}/{tot} random starts) and for generic lines ({gen}/{gtot}): every line is a porism of triangles")
def EL4():
    p = 1179649; N = 8; rng = random.Random(4)
    def det(M):
        M = [r[:] for r in M]; d = 1
        for c in range(len(M)):
            pr = next((r for r in range(c, len(M)) if M[r][c] % p), None)
            if pr is None: return 0
            if pr != c: M[c], M[pr] = M[pr], M[c]; d = -d
            d = d * M[c][c] % p; inv = pow(M[c][c], -1, p)
            for r in range(c + 1, len(M)):
                f = M[r][c] * inv % p
                if f: M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
        return d % p
    u = [1] + [0] * 7; w = [0, 0, 1] + [0] * 5; on = off = 0
    for _ in range(60):
        ys = [rng.randrange(2, p) for _ in range(3)]; x = [s * y % p for y in ys for s in (1, p - 1)]
        on += det([[pow(xi, s, p) for xi in x] + [u[s], w[s]] for s in range(N)]) == 0
        x = [rng.randrange(2, p) for _ in range(6)]; off += det([[pow(xi, s, p) for xi in x] + [u[s], w[s]] for s in range(N)]) == 0
    assert on == 60 and off == 0
    print("PASS EL4  (16,8), a = M = 2, line (e_0, e_2): all 60 points x = (+-y_j) with RANDOM non-torsion y_j lie on the determinantal variety rank[V_x | u | w] <= t+1, no random x does: the fold is a coset of a subtorus inside it")
if __name__ == "__main__":
    EL1(); EL2(); EL3(); EL4()
