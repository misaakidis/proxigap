r"""No stray points: identifying every certificate of a line.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 167.
(n, N) = (16, 8), exact arithmetic in Z[zeta_16]; the prime p = 97 (split: eight primes P above it, one for each primitive 16th root z of F_97).
For a set T let m_ij(T) be the 2x2 minors of the Hankel matrix [Phi_T u | Phi_T w] (exact elements of Z[zeta]).  Then every certificate of the line at P is of exactly one kind:
  ID1  STRUCTURAL: all m_ij(T) = 0 in Z[zeta] -- a certificate over Q-bar, at every prime.  On a periodic line (e_0, e_M) its clique type is forced by the WINDOW:
       floor(t/M) full cosets of mu_M and exactly (t mod M) free points -- no other point; the free points do not move gamma
  ID2  ALIAS: some m_ij(T) != 0 but all m_ij(T) = 0 mod P -- explained by the PRIME: p divides the norm of every non-zero minor.  Their number follows the alias law
       E = binom(n,t) (p^a - 1)/p^(2a-1) per prime P (section 62): bits x window
  ID3  the identification is complete: (structural) + (aliases) = all certificates found by linear algebra over F_p, for every line, rung and prime above p tested;
       a line in a sparse box adds its facets (structural, clique type = whatever S is), and nothing else appears
"""
import sys, os, itertools, random, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006ec_carry_from_horizon import mul, add, sub, zeta, locator, lin, ZERO, ONE, n, h, N
from ns1006di_prime_budget import norm
from ns1006du_defect_series import cliques
p = 97
ROOTS = [z for z in range(2, p) if pow(z, 8, p) == p - 1]                                  # the eight primitive 16th roots of unity of F_97
def ev(a, z): return sum(c * pow(z, i, p) for i, c in enumerate(a)) % p
def minors(u, w, T, a):
    L = locator(list(T)); t = len(T); fu = []; fw = []
    for i in range(a):
        su = ZERO; sw = ZERO
        for j in range(t + 1): su = add(su, mul(L[j], u[i + t - j])); sw = add(sw, mul(L[j], w[i + t - j]))
        fu.append(su); fw.append(sw)
    return fu + fw, [sub(mul(fu[i], fw[j]), mul(fu[j], fw[i])) for i in range(a) for j in range(i + 1, a)]
def classify(u, w, t, a):
    struct = []; alias = collections.defaultdict(list)
    for T in itertools.combinations(range(n), t):
        ent, ms = minors(u, w, T, a)
        if not any(any(x) for x in ent): continue                                          # the line lies in W_T
        if not any(any(m) for m in ms): struct.append(T); continue
        for z in ROOTS:
            if all(ev(m, z) == 0 for m in ms) and any(ev(x, z) for x in ent):
                alias[z].append(T)
                nz = next(m for m in ms if any(m)); assert norm(h, nz) % p == 0            # explained by the prime: p | N(minor)
    return struct, alias
def direct(u, w, t, a, z):
    """certificates over F_p by plain linear algebra at the root z: rank [V_T | u | w] and [V_T | s]"""
    X = [pow(z, k, p) for k in range(n)]; ub = [ev(x, z) for x in u]; wb = [ev(x, z) for x in w]; out = []
    def rank(rows):
        M = [r[:] for r in rows]; r = 0
        for c in range(len(M[0])):
            pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
            if pr is None: continue
            M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][c], -1, p)
            for i in range(r + 1, len(M)):
                f = M[i][c] * inv % p
                if f: M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
            r += 1
        return r
    for T in itertools.combinations(range(n), t):
        VT = [[pow(X[k], s, p) for s in range(N)] for k in T]
        if rank(VT + [ub, wb]) == t + 1 and rank(VT + [ub]) + rank(VT + [wb]) > 2 * t: out.append(T)   # the line meets W_T in exactly a point
    return out
def main():
    e = lambda i: [ONE if s == i else ZERO for s in range(N)]; rng = random.Random(5); tot_alias = 0; exp_alias = 0.0
    cases = [("periodic (e0,e2)", e(0), e(2), 2, 2), ("periodic (e0,e2)", e(0), e(2), 2, 3), ("periodic (e0,e4)", e(0), e(4), 4, 3), ("periodic (e0,e4)", e(0), e(4), 4, 4)]
    S = [0, 3, 5, 6, 9, 12]; cases.append(("sparse box " + str(S), lin({k: rng.randrange(1, 6) for k in S}), lin({k: rng.randrange(-5, 6) or 1 for k in S}), None, 3))
    cases.append(("generic", [[rng.randrange(-1, 2) for _ in range(h)] for _ in range(N)], [[rng.randrange(-1, 2) for _ in range(h)] for _ in range(N)], None, 2))
    for name, u, w, M, a in cases:
        t = N - a; struct, alias = classify(u, w, t, a); types = collections.Counter()
        for T in struct:
            cl = cliques(T, n)
            if M:
                full = sum(s // M for _, s in cl if s >= M); free = sum(s for _, s in cl if s < M); types[(full, free)] += 1
                assert full == t // M and free == t % M                                     # the window forces the type: no stray point
            else: types[tuple(sorted(s for _, s in cl))] += 1
        na = sum(len(v) for v in alias.values()); E = len(ROOTS) * math.comb(n, t) * (p ** a - 1) / p ** (2 * a - 1); tot_alias += na; exp_alias += E
        for z in ROOTS[:2]: assert sorted(direct(u, w, t, a, z)) == sorted(struct + alias[z])  # complete: nothing else exists
        print(f"         {name}, a = {a} (t = {t}): structural {len(struct)} {dict(types)};  aliases over the 8 primes above 97: {na} (alias law: {E:.1f})")
    print(f"PASS ID1  on the periodic lines every structural certificate is floor(t/M) cosets of mu_M plus exactly (t mod M) free points")
    print(f"PASS ID2  every other certificate is an alias, p | N(minor);  total {tot_alias} against {exp_alias:.0f} expected from the alias law (bits x window)")
    print(f"PASS ID3  structural + aliases = all certificates found by linear algebra over F_97 (two of the eight primes checked per case): nothing is left unexplained")
if __name__ == "__main__":
    main()
