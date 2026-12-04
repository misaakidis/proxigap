"""Round note §377: the scroll conjecture fails as stated; colours come from flat restrictions (about 30 seconds).

Horizon n = 16, k = 8, p = 65521, rung a = 2 (t = 6); Hankel pencils and Kronecker data as in §376.  Restricting the
pencil to a linear space Phi of locators (columns H(gamma) B_Phi) gives its own Kronecker data (D_Phi, Pi_Phi).
Claims.
 (a) [T] Rigidity of the flat attack.  Asking the kernel bundle to contain a 3-dimensional part of the orbit pencil's
     common kernel V_0 plus its moving vector A + gamma B leaves a one-dimensional solution, the orbit pencil itself
     (indices {0:4, 1:1}, 502 colours).  With only 2 dimensions of V_0 the pencil is curved and has no colours: a split
     locator v_0 + xA + yB is a witness only if its V_0 part lies in the kernel too.
 (b) [T]+[X] Counterexample to the §376 conjecture as stated.  Lines through 7 prescribed antipodal-closed witnesses
     (random challenges) are curved, indices {0:3, 1:2}, Pi = everything (8008 split locators, r^-1 share 0.12), yet
     have 56 colours > a + 2W = 18: every union of five x^2-fibres is bad.  Restricted to the fold flat F[X^2] the
     pencil is flat ({0:2, 1:1}).  The same holds for the dihedral fold x -> c/x (56 reflection-closed supports, flat
     restriction to the span of their locators).  At label rung 1 (Nyquist, a <= 2M - 1) every restricted pencil is
     flat.
 (c) [T] Unstructured excess is local.  On 60 lines through 7 random witnesses, 21 of 26 new colours have a support one
     swap from a prescribed witness (all within 4), and a line gains at most 7 = n - k - 1 colours (§372(b)).
     Supports repeating a prescribed colour can be numerous on degenerate lines; they add no colour.
Conjecture [C] (restricted flatness, replacing §376's): apart from poly(n) local colours, every colour of a line is
witnessed by a split locator in a flat Phi on which the restricted pencil is flat (D_Phi <= 1); there all split
locators of Pi_Phi off V_0 are bad and the colour is a linear-fractional coordinate.
"""
import itertools, functools, os, random, sys
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026zzzzzzxs_three_block_horizon as H
import o026zzzzzy12_kronecker_flat as K

p, L, k = H.p, H.L, H.k; X = [int(x) for x in H.X]; W = L - k; a = 2; t = W - a
Ts, Wt, P = H.PREP[a]; idx = {T: i for i, T in enumerate(Ts)}


def kron_of(Hu, Hv, cols, dmax=3):
    c_ = len(cols[0]) if cols else t + 1
    Bm = lambda Hm: [[sum(r[l] * cols[l][j] for l in range(t + 1)) % p for j in range(c_)] for r in Hm]
    Hu, Hv = Bm(Hu), Bm(Hv); N = []
    for d in range(dmax + 1):
        B = [[0] * (c_ * (d + 1)) for _ in range(a * (d + 2))]
        for e in range(d + 1):
            for i in range(a):
                for l in range(c_):
                    B[a * e + i][c_ * e + l] = Hu[i][l]; B[a * (e + 1) + i][c_ * e + l] = Hv[i][l]
        N.append(c_ * (d + 1) - K.rankp(B, p))
    eps = {}
    for e in range(dmax + 1):
        cc = N[e] - 2 * (N[e - 1] if e else 0) + (N[e - 2] if e > 1 else 0)
        if cc: eps[e] = cc
    return eps


def prescribed(wits, rng):
    A = []
    for T, gm in wits:
        i = idx[T]
        for j in range(a):
            coef = (Wt[i] * P[j]) % p; A.append(list(map(int, coef)) + list(map(int, coef * gm % p)))
    vec = np.zeros(2 * L, dtype=np.int64)
    for b in H.nullspace(A, 2 * L): vec = (vec + rng.randrange(p) * np.array(b, dtype=np.int64)) % p
    return vec[:L], vec[L:]


def badsets(u, v):
    lu, lv = H.lam(a, u), H.lam(a, v); out = {}
    for r, T in enumerate(Ts):
        if not lv[r].any(): continue
        j = int(np.argmax(lv[r] != 0)); gm = (-int(lu[r, j]) * pow(int(lv[r, j]), p - 2, p)) % p
        if not ((lu[r] + gm * lv[r]) % p).any(): out[T] = gm
    return out


def rigidity(rng):
    outer = [x for x in X if x != 1]; cls = {}
    for U in itertools.combinations(outer, k + 2):
        cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    u0, v0 = H.pencil(1, max(cls.values(), key=len)[0], 12345, True)
    ln0 = K.Line(X, p, k, a, list(map(int, u0)), list(map(int, v0)))
    V0 = K.nullsp(ln0.Hu + ln0.Hv, t + 1, p)
    AB = next(b for b in K.nullsp(ln0.block(1), 2 * (t + 1), p) if K.rankp(V0 + [b[t + 1:]], p) > len(V0))
    A, B = AB[:t + 1], AB[t + 1:]
    def R(vec, off):  # functional on moments (m_u | m_v): (H vec)_i
        out = []
        for i in range(a):
            r = [0] * (2 * W)
            for l in range(t + 1): r[off + i + l] = vec[l]
            out.append(r)
        return out
    Mmat = [[pow(X[i], 1 + j, p) for i in range(L)] for j in range(W)]
    def word(m):
        ns = K.nullsp([Mmat[j][:W] + [(-m[j]) % p] for j in range(W)], W + 1, p)[0]
        return [x * pow(ns[W], p - 2, p) % p for x in ns[:W]] + [0] * (L - W)
    res = {}
    for keep in (3, 2):
        cs = [[rng.randrange(p) for _ in V0] for _ in range(keep)]
        Vs = [[sum(c * v[l] for c, v in zip(cc, V0)) % p for l in range(t + 1)] for cc in cs]
        rows = [r for v in Vs for r in R(v, 0) + R(v, W)]
        rows += R(A, 0) + [[(x + y) % p for x, y in zip(r1, r2)] for r1, r2 in zip(R(A, W), R(B, 0))] + R(B, W)
        sol = K.nullsp(rows, 2 * W, p); cc = [rng.randrange(p) for _ in sol]
        m = [sum(c * s[j] for c, s in zip(cc, sol)) % p for j in range(2 * W)]
        u, v = word(m[:W]), word(m[W:])
        res[keep] = (len(sol), K.Line(X, p, k, a, u, v).kronecker(), H.bad_count(np.array(u), np.array(v), a))
    return res


if __name__ == "__main__":
    rng = random.Random(377)
    res = rigidity(rng); print("(a) rigidity (keep dim V_0 -> solution dim, indices, colours):", res)
    assert res[3] == (1, {0: 4, 1: 1}, 502) and res[2][1] == {0: 3, 1: 2} and res[2][2] <= 1
    anti = [T for T in Ts if all((i + 8) % 16 in T for i in T)]
    refl = [T for T in Ts if all((3 - i) % 16 in T for i in T)]
    assert len(anti) == len(refl) == 56
    for name, pool in (("antipodal", anti), ("reflection", refl)):
        Phi = [K.locator([i for i in range(L) if i not in T], X, p) for T in pool]
        basis = K.nullsp(K.nullsp(Phi, t + 1, p), t + 1, p); cols = [[b[l] for b in basis] for l in range(t + 1)]
        for _ in range(2):
            u, v = prescribed([(T, rng.randrange(1, p)) for T in rng.sample(pool, 7)], rng)
            ln = K.Line(X, p, k, a, list(map(int, u)), list(map(int, v)))
            full, rest = ln.kronecker(), kron_of(ln.Hu, ln.Hv, cols)
            b = badsets(u, v); c = len(set(b.values()))
            print(f"(b) {name}: flat Phi dim {len(basis)}, full indices {full}, restricted {rest}, colours {c},"
                  f" bad supports in family {sum(T in b for T in pool)}/56")
            assert full == {0: 3, 1: 2} and sum(e * m for e, m in rest.items()) == 1 and 56 <= c <= 56 + 7
            assert all(T in b for T in pool)
    dist = Counter(); extra = Counter()
    for _ in range(60):
        wits = [(T, rng.randrange(1, p)) for T in rng.sample(Ts, 7)]
        u, v = prescribed(wits, rng)
        if not H.lam(a, v).any(): continue
        b = badsets(u, v); pres = {T for T, _ in wits}; gams = {g for _, g in wits}
        near = {}
        for T, g in b.items():
            if g not in gams: near[g] = min(near.get(g, 99), min(len(set(T) - set(S)) for S in pres))
        for d in near.values(): dist[d] += 1
        extra[len(set(b.values())) - 7] += 1
    print("(c) new colours by swap distance of their nearest support:", sorted(dist.items()),
          " extra colours per line:", sorted(extra.items()))
    assert max(extra) <= 7 and 2 * dist[1] > sum(dist.values()) and max(dist) <= 4
    print("ok")
