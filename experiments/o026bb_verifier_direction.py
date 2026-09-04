"""O026 §62 -- THE VERIFIER'S DIRECTION: the fold AIR, the degenerate plain fold, and the kill
map as a mod-2 sextic one octave up.

Objects.  U = {zeta^t : t in T} at conductor 2h (T = S + h b the elementary form, b the sign word),
the antipodal fold U^2 = {zeta_h^t} at conductor h, and the square-root lift U' = {zeta_{4h}^t} at
conductor 4h (U'^2 = U).  Locator P(X) = prod (1 - uX); P(X) P(-X) = Q(X^2) with Q the locator of
U^2 gives the FOLD AIR
      e_k(U^2) = e_k(U)^2 + 2 (-1)^k sum_{i<k} (-1)^i e_i(U) e_{2k-i}(U)          (exact over Z).

WHAT THIS HARNESS ASSERTS
 (1) the fold AIR for k = 1, 2, 3 on random words of the census (h = 16, 32) [P].
 (2) the fold's kill target: e3(U^2)/2 = e2 e4 + e1 e5 + e6 of the SUPPORT S in R_h (mod 2, as a
     square) -- sign-independent, a digit-1 quantity at conductor h read as digit 0 at 2h [P].
 (3) THE OCTAVE-UP IDENTITY [P]: applying (2) to U' -> U,
      F_Z(b) := e3(U_b)/2  =  y^{h/2} F_2(b) + (e2 e4 + e1 e5 + e6)(T_b)   (mod 2, in R_{2h}, y = x^2),
     with F_2(b) = t' + L(1_b) the mod-2 wrap map (e3^{(2h)}(T_b) = (1 + x^h) F_2(b)).  So the kill
     (digit 1 at conductor 2h) is a mod-2 computation on the elementary form in the carry-free
     ring R_{2h}; mod w^6 the born bound reads  [e3(T_b)]_{h..h+5} + [(e2e4+e1e5+e6)(T_b)]_{0..5} != 0.
 (4) the plain fold is degenerate [M]: at h = 16 every phase word's fold U^2 is an exact zero
     (antipodal law: the fold is antipodally symmetric); at h = 32 the same for every member with
     v(e1) >= 4, while every v(e1) = 2 (shallow) member has kd(U^2) = 2.  The verifier without a
     twist sees nothing below the top rung except on the shallow stratum.
Run: python3 experiments/o026bb_verifier_direction.py       (~5 minutes)
"""
import os, sys, itertools, random
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, e3_words, val
from o026ai_kernel_census import pmul, dig

def negmul(p, q, H):
    r = np.zeros(H, dtype=np.int64)
    for i in np.nonzero(p)[0]:
        for j in np.nonzero(q)[0]:
            k = i + j
            if k >= H: r[k - H] -= p[i] * q[j]
            else: r[k] += p[i] * q[j]
    return r
def mono(t, H):
    v = np.zeros(H, dtype=np.int64); q, r = divmod(t % (2 * H), H); v[r] = (-1) ** q; return v
def esym(pts, k, H):
    """e_k of the points x^t (t in pts, exponents mod 2H, x^H = -1), exact, by expanding the locator"""
    P = [np.zeros(H, dtype=np.int64) for _ in range(k + 1)]; P[0][0] = 1
    for t in pts:
        m = mono(t, H)
        for j in range(k, 0, -1): P[j] = P[j] - negmul(P[j - 1], m, H)
    return [((-1) ** j) * P[j] for j in range(k + 1)]     # e_j = (-1)^j [X^j] prod(1 - uX)
def ek2(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    if not u: return 99
    D = dig(u, n); return next(i for i in range(n) if D[i])
rng = random.Random(62)

# (1)+(2)+(3)
ok1 = ok2 = ok3 = tot = 0
for h in (16, 32):
    H = 2 * h
    for S in phase_shadows(h):
        S = list(S); m = len(S)
        if m < 6 or m > 16: continue
        eS = {k: ek2(S, k, h) for k in (1, 2, 4, 5, 6)}
        sextS = pmul(eS[2], eS[4], h) ^ pmul(eS[1], eS[5], h) ^ eS[6]
        for _ in range(3):
            b = [rng.randint(0, 1) for _ in S]; T = [s + h * x for s, x in zip(S, b)]; tot += 1
            e = esym(T, 6, h)                                    # e_k(U) over Z[zeta_{2h}] = Z[x]/(x^h+1)
            f = esym(T, 3, h // 2)                               # e_k(U^2) over Z[zeta_h]
            def emb(p):                                          # Z[zeta_h] -> Z[zeta_{2h}], y = x^2
                r = np.zeros(h, dtype=np.int64)
                for kk, c in enumerate(p):
                    if c: r += c * mono(2 * kk, h)
                return r
            mul = lambda a, c: negmul(a, c, h)
            pred1 = mul(e[1], e[1]) - 2 * e[2]
            pred2 = mul(e[2], e[2]) + 2 * (e[4] - mul(e[1], e[3]))
            pred3 = mul(e[3], e[3]) - 2 * (e[6] - mul(e[1], e[5]) + mul(e[2], e[4]))
            ok1 += np.array_equal(emb(f[1]), pred1) and np.array_equal(emb(f[2]), pred2) and np.array_equal(emb(f[3]), pred3)
            # (2): e3(U^2)/2 mod 2 (in R_{h/2}, embedded y = x^2 into R_h) == sextic of S in R_h
            assert not (f[3] % 2).any()
            tt = sum((((int(c) // 2) & 1) << (2 * i)) for i, c in enumerate(f[3]))
            ok2 += (tt == sextS)
            # (3): e3(U)/2 mod 2 (R_h, y -> x^2 in R_2h) == y^{h/2} F2(b) + sextic(T_b) in R_2h
            E3 = e3_words(S, h, np.array([b], dtype=np.int64))[0]; assert not (E3 % 2).any()
            tZ = sum((((int(c) // 2) & 1) << (2 * i)) for i, c in enumerate(E3))
            E2 = ek2(T, 3, H); F2 = E2 >> h; assert (E2 & ((1 << h) - 1)) == F2
            eT = {k: ek2(T, k, H) for k in (1, 2, 4, 5, 6)}
            sextT = pmul(eT[2], eT[4], H) ^ pmul(eT[1], eT[5], H) ^ eT[6]
            rot = 0
            for i in range(h):
                if F2 >> i & 1: rot ^= 1 << ((2 * i + h) % H)
            ok3 += (tZ == (rot ^ sextT))
assert ok1 == ok2 == ok3 == tot
print(f"(1) fold AIR e_k(U^2) for k = 1,2,3: {ok1}/{tot};  (2) fold kill target = sextic of S: {ok2}/{tot};  (3) octave-up identity: {ok3}/{tot}")

# (4) degeneracy of the plain fold
def kd(pts, H): return val(esym(pts, 3, H)[3], H) - H
for h, nw in ((16, 8), (32, 8)):
    st = Counter()
    for S in phase_shadows(h):
        S = list(S)
        if not (any(s % 2 for s in S) and any(s % 2 == 0 for s in S)): continue
        v = vw(ek2(S, 1, h), h)
        for _ in range(nw):
            b = [rng.randint(0, 1) for _ in S]; T = [s + h * x for s, x in zip(S, b)]
            k1 = kd(T, h // 2)
            st[(v, 'fold exact zero' if k1 > 10 ** 8 else f'kd(U^2) = {k1}')] += 1
    if h == 16: assert all(k[1] == 'fold exact zero' for k in st)
    else: assert all((k[0] == 2) == (k[1] != 'fold exact zero') for k in st) and all(k[1] in ('fold exact zero', 'kd(U^2) = 2') for k in st)
    print(f"(4) h = {h}: fold of mixed phase words by v(e1): {dict(sorted(st.items()))}")
print("Safety(3) is not proved; the prize is not proved.")
