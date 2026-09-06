"""O026 §129 — Kummer pins the window, the first pencil census is a theorem, and the complete census of silence at conductor 32.

Exact arithmetic throughout: an element of Z[zeta_N] (N a power of two) is an integer vector over the basis zeta^0..zeta^{N/2-1},
zeta^{N/2} = -1.  Runtime ~1 min.  The N = 32 figures quoted in (D) come from the C scratch programs enumall.c (all 2^31 subsets
containing 0, every record), enumwin.c (all C(32,13), C(32,11) sets with a given window), termcensus.c, pencil_census.c (F_p rank test
over all C(32,13) sets) and twoterm_w2.c (all coordinate and two-term lines x^{k+m1} + w x^{k+m2}, w in mu_32), run 2026-09-06.

(A) [P] KUMMER PINS THE WINDOW.  e_i(T) ≡ C(|T|, i) (mod (1-zeta)), so a silent record needs C(t,i) even, i.e. i is NOT a binary submask
    of t (Lucas).  Hence at rung a the window [m-a+1, m-1] of the coordinate line x^{k+m} avoids the submasks of t = n-k-a.  At rate 1/2 and
    rung a = 2^s+1 (t = n/2 - 2^s - 1: bit s clear, bits below it set) every window of length 2^s lies in [2^{s+1}l + 2^s, 2^{s+1}(l+1) - 1]:
    ONLY the coordinate lines with m ≡ 0 (mod 2^{s+1}) are pierced by anything.  Checked exhaustively: n=16 (t=5: only m=4; t=4: only m=4),
    n=32 (t=13: silent positions {2,3,6,7,10,11}; t=11: {4,5,6,7}; t=9: {2,...,7}) — exactly the non-submasks.
(B) [P] THE FIRST PENCIL CENSUS IS A THEOREM.  At rung 3 with t odd, the pencil {(1+X)(1+gamma X^2)} = <V_{n/2}, X^2 V_{n/2}> (the free-row pencil
    of §123(b) with M=2, D={0}: both words are the augmentation of the coordinate pencil {1+gamma X^2} by the point n/2) is pierced by T iff
    e_1(T ⊎ {n/2}) = e_3(T ⊎ {n/2}) = 0 (rank-1 of the 2x3 window matrix forces u_t = u_{t-2} = 0), iff (Lam–Leung) T ⊎ {n/2} is mu_2-periodic,
    iff T = P ⊎ {0} with P mu_2-periodic avoiding {0, n/2}; then gamma = -1/e_2(T ⊎ {n/2}) = ∓1/e_1(Y), Y the base.  So the pierced sets are
    EXACTLY the class (size C(n/2-1, (t-1)/2)) and the census is #{e_1(Y) : Y ⊆ Z/(n/2), 0 ∈ Y, |Y| = (t+1)/2}: 21 sets / 19 values at
    (16,8,3) — verified over F_97 on all C(16,5) sets by the rank test (over F_17: 29 = 21 + 8 modular accidents, dense regime);
    5005 sets / 2059 values at (32,16,3), verified over F_65537 on all C(32,13) sets (scratch).  Compare the x^k lines at (32,16,3):
    coordinate censuses 40 / 100 / 8 (m = 4, 8, 12); every two-term line x^{k+m1} + w x^{k+m2} (w in mu_32) scanned: max 449 at the
    reciprocal line x^{k+2} + w x^{k+14} (rung 5: max 4 = the coordinate line's).  Hierarchy: coordinate 100 < two-term 449 < pencil ~5000.
(B') [P] THE GENERAL FORM.  M = 2^s, a in [M+1, 2M-1], t ≡ 2M-a (mod M); D' a subset of size a-M of one mu_M-coset K, D = K \ D'.  The pencil
    {V_{D'}(X)(1 + gamma X^M)} is pierced by T iff the multiset T ⊎ D' is mu_M-periodic, i.e. iff T = P ⊎ D with P mu_M-periodic disjoint from K:
    the top coefficient of V_{T⊎D'} sits inside the window with M-1 zero columns above it, so rank 1 forces u_{top-1} = ... = u_{top-M+1} = 0,
    i.e. e_1 = ... = e_{M-1} = 0 on T ⊎ D', and the shell theorem (§116(b); its proof never uses that T is a set) makes T ⊎ D' periodic.
    Census = #{e_1(Y') != 0}, Y' = Y ∪ {kappa} the base of T ⊎ D' (kappa the base point of K).  Verified here at (16,4,a) for M=2 (a=3) and M=4 (a=5,6,7) over F_97, and quoted at (32,16,5/6/7)
    over F_65537: 21 pierced = the class C(7,2), census 19 = #e_1(Y ∪ {0}), each — the first family of pencils whose census is a theorem at every M.
(B'') [T]+[P] THE GENERAL FREE-ROW PENCIL AT RUNG 3.  The nullspace of §123(b) at M=2, D={0} is exactly {(1+X) G(X^2)} (C(X)(X-1) has zero odd
    coefficients iff c_{2j} = c_{2j+1}), so the general pencil is <(1+X)G_1(X^2), (1+X)G_2(X^2)>.  With U = T ⊎ {n/2}, V_U = A(X^2) + X B(X^2), the
    rows are ([Y^m](B G_j), [Y^{m+1}](A G_j), [Y^{m+1}](B G_j)) (m = (t-1)/2), rank 1 iff proportional.  U = P' ⊎ D'' (pairs + pair-free part):
    D'' = ∅ (the class, always pierced); |D''| = 2 gives A = (Y - c)W', B = c' W' up to units, so T pierces iff the 2x2 determinant of the top
    two coefficients of W'G_1, W'G_2 vanishes — ONE quadratic condition on the base; |D''| >= 3 is two conditions.  At (32,16,3), all C(32,13)
    sets over F_65537 and F_40961 (scratch pencil_census2.c): pencil G_1 = [-1,-2,1,-2,2,2,2,2], G_2 = [-1,-2,2,-2,2,2,-2,2]: pierced 5738/5740,
    class 5005, 733 integral extras common to both primes (540 with |D''|=2 from D = {0,x,y}, 193 with D = {x}), carrying only 10 distinct
    certificates (three of them 200 sets each) — the extras belong to special members of the pencil, e.g. G_1 - G_2 = Y^2(4Y^4 - 1);
    census 4793/4698, fibre ≈ 1.05.  Pencil G_1 = [-2,-2,-2,1,-1,1,1,-1], G_2 = [-2,-1,2,2,1,2,1,-2]: pierced 5005 = the class over F_40961,
    census 4715 (fibre 1.06); over F_65537 19 extra sets — a Fermat-prime artefact (2 has order 32 there, so zeta = 2 and the records are
    small integers): use F_65537 with care.  So the C(N,r)-census pencils are pierced by their class plus special-member families of ONE
    certificate each: exactness of the class fails for special G, the census does not.  Checked here at (16,8,3) over F_97 and F_193.
    THE EXTRAS' CERTIFICATES ARE THE BASE PENCIL'S: T ∉ class pierces with certificate gamma iff, for the base W' of its pair part (after
    absorbing n/2), the top two coefficients of W'G_1 and W'G_2 are proportional with ratio -gamma — i.e. iff the base-level word
    G_1 + gamma G_2 has a 2-gap at the top of W'(G_1 + gamma G_2).  So #(out-of-class certificates) = #(det-zero bases at conductor n/2):
    10 = 10 at (32,16,3) for the first pencil (the 733 extras split 3 x 200 + 7 x 19 over those bases), 1 = 1 and 0 = 0 at (16,8,3).
(C) [T] THE COMPLETE CENSUS OF SILENCE AT CONDUCTOR 16 (recomputed here) AND 32 (quoted).  Every subset, every record.
(D) [T] quoted N = 32 figures, with the mechanism classification of every silent window of length >= 2.
"""
import itertools, math, sys
import numpy as np

# ---------- exact arithmetic in Z[zeta_N] ----------
def mul_zeta(v, x, N):
    h = N // 2; x %= N; s = 1
    if x >= h: x -= h; s = -1
    out = np.empty_like(v)
    if x == 0: out[...] = v
    else:
        out[..., x:] = v[..., :h - x]; out[..., :x] = -v[..., h - x:]
    return s * out
def records(Y, N, upto=None):
    t = len(Y) if upto is None else upto
    E = np.zeros((t + 1, N // 2), dtype=np.int64); E[0, 0] = 1
    for x in Y:
        for i in range(min(t, len(Y)), 0, -1): E[i] += mul_zeta(E[i - 1], x, N)
    return E
def is_zero(v): return not v.any()

# ---------- (A) Kummer pins the window ----------
def submasks(t): return {i for i in range(t + 1) if (i & t) == i}
for N, k, a in ((16, 8, 3), (16, 8, 4)):
    t = N - k - a; hi = N - k; pierced_m = set()
    for T in itertools.combinations(range(N), t):
        E = records(T, N)
        for m in range(a, t + 1):
            if all(is_zero(E[i]) for i in range(m - a + 1, m)): pierced_m.add(m)
    allowed = {m for m in range(a, t + 1) if not (set(range(m - a + 1, m)) & submasks(t))}
    assert pierced_m <= allowed and pierced_m == {4}, (N, k, a, pierced_m, allowed)
    print(f"(A) n={N} k={k} a={a} t={t}: coordinate lines pierced only for m in {sorted(pierced_m)} (Lucas allows {sorted(allowed)})")
# n = 32, rate 1/2: t = 13 -> the three windows [2,3],[6,7],[10,11] i.e. m in {4, 8, 12}; t = 11 (rung 5) -> [4,7], m = 8 (scratch, all sets)
for t, sil in ((13, {2, 3, 6, 7, 10, 11}), (11, {4, 5, 6, 7}), (9, {2, 3, 4, 5, 6, 7})):
    assert sil == set(range(1, t)) - submasks(t)
print("(A) n=32 rate 1/2: t=13, 11, 9 silent positions are exactly the non-submasks of t (scratch enumall.c, every subset of Z/32) [P]+[T]")

# ---------- (B) the pencil theorem at (16, 8, 3) ----------
def pencil_census(N, k, a, p, C1, C2, cls):
    t = N - k - a; hi = N - k
    g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1)
    z = [pow(g, i, p) for i in range(N)]
    pierced = 0; incls = 0; gammas = set()
    for T in itertools.combinations(range(N), t):
        V = [1]
        for x in T: V = [((V[i - 1] if i > 0 else 0) - z[x] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
        def win(C): return [sum(V[u] * C[t + i - u] for u in range(t + 1) if 0 <= t + i - u < hi) % p for i in range(a)]
        w1, w2 = win(C1), win(C2)
        if not any(w1) and not any(w2): continue
        if any((w1[i] * w2[j] - w1[j] * w2[i]) % p for i in range(a) for j in range(i + 1, a)): continue
        pierced += 1; incls += cls(T)
        if any(w2): i = next(i for i in range(a) if w2[i]); gammas.add((-w1[i] * pow(w2[i], p - 2, p)) % p)   # gamma = inf (C2 alone in W_T) is not an affine bad point
    return pierced, incls, len(gammas)
N, k, a = 16, 8, 3; hi = N - k
C1 = [1, 1] + [0] * (hi - 2); C2 = [0, 0, 1, 1] + [0] * (hi - 4)            # (1+X), X^2 (1+X)
def in_class(T):
    S = set(T); return 0 in S and 8 not in S and all(((x + 8) % 16) in S for x in T if x != 0)
p97 = pencil_census(N, k, a, 97, C1, C2, in_class); p17 = pencil_census(N, k, a, 17, C1, C2, in_class)
assert p97 == (21, 21, 19) and p17[1] == 21 and p17[0] == 29
vals = {records((0,) + rest, 8, upto=1)[1].tobytes() for rest in itertools.combinations(range(1, 8), 2)}
assert len(vals) == 19 and math.comb(7, 2) == 21
print(f"(B) pencil <(1+X), X^2(1+X)> at (16,8,3): over F_97 pierced {p97[0]} = the class {p97[1]} exactly, census {p97[2]} = #distinct e_1(Y) = {len(vals)}; over F_17 {p17[0]} = 21 + 8 modular [P]+[T]")
vals32 = {records((0,) + rest, 16, upto=1)[1].tobytes() for rest in itertools.combinations(range(1, 16), 6)}
assert len(vals32) == 2059 and math.comb(15, 6) == 5005
print(f"(B) at (32,16,3): class C(15,6) = 5005, predicted census #e_1(Y) = {len(vals32)} (scratch pencil_census.c over F_65537: see (D))")

# ---------- (B') the general pencil <V_{D'}, X^M V_{D'}> at (16, 4, a) ----------
def pencil_vd(N, k, a, p, M, Dp):
    t = N - k - a; hi = N - k
    g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1); z = [pow(g, i, p) for i in range(N)]
    V = [1]
    for x in Dp: V = [((V[i - 1] if i > 0 else 0) - z[x] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
    C1 = V + [0] * (hi - len(V)); C2 = [0] * M + V + [0] * (hi - M - len(V))
    K = sorted((Dp[0] + (N // M) * q) % N for q in range(M)); D = [x for x in K if x not in Dp]
    def cls(T):
        S = set(T)
        if not set(D) <= S or set(Dp) & S: return 0
        R = S - set(D); return int(all(((x + N // M) % N) in R for x in R))
    return pencil_census(N, k, a, p, C1, C2, cls), K, D
for M, alist in ((2, (3,)), (4, (5, 6, 7))):
    for a in alist:
        N, k, p = 16, 4, 97; t = N - k - a; d = 2 * M - a; Dp = [(N // M) * q for q in range(1, a - M + 1)]   # D' = {N/M, 2N/M, ...} in the coset of 0
        assert (t - d) % M == 0
        (pc, inc, cen), K, D = pencil_vd(N, k, a, p, M, Dp)
        r = (t - d) // M; NM = N // M
        # base of T ⊎ D' is Y ∪ {0} (K's base point); census = #{e_1(Y ∪ {0}) != 0}
        vals = {records((0,) + Y, NM, upto=1)[1].tobytes() for Y in itertools.combinations(range(1, NM), r) if not is_zero(records((0,) + Y, NM, upto=1)[1])}
        assert pc == inc == math.comb(NM - 1, r) and cen == len(vals), (M, a, pc, inc, cen, len(vals))
        print(f"(B') (16,4,{a}) M={M} D'={Dp} D={D}: pierced {pc} = class C({NM-1},{r}) = {inc}, census {cen} = #e_1(Y ∪ {{0}}) [P]+[T]")
print("(B') (32,16,a) M=4, a=5,6,7 over F_65537 (scratch pencil_census.c, all C(32,t) sets): pierced 21 = class C(7,2), census 19 = #e_1(Y), each [T]")

# ---------- (B'') general free-row pencils at (16, 8, 3): integral G, two primes, extras and their certificates ----------
def pencil_general(N, k, a, p, G1, G2):
    t = N - k - a; hi = N - k
    C1 = [G1[u // 2] % p for u in range(hi)]; C2 = [G2[u // 2] % p for u in range(hi)]   # (1+X) G(X^2)
    g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1); z = [pow(g, i, p) for i in range(N)]
    out = {}
    for T in itertools.combinations(range(N), t):
        V = [1]
        for x in T: V = [((V[i - 1] if i > 0 else 0) - z[x] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
        def win(C): return [sum(V[u] * C[t + i - u] for u in range(t + 1) if 0 <= t + i - u < hi) % p for i in range(a)]
        w1, w2 = win(C1), win(C2)
        if (not any(w1) and not any(w2)) or any((w1[i] * w2[j] - w1[j] * w2[i]) % p for i in range(a) for j in range(i + 1, a)): continue
        if not any(w2): continue
        i = next(i for i in range(a) if w2[i]); out[T] = (-w1[i] * pow(w2[i], p - 2, p)) % p
    return out
N, k, a = 16, 8, 3
cls16 = {T for T in itertools.combinations(range(N), 5) if in_class(T)}; res = []
for G1, G2 in (([-1, -2, 1, -2], [-1, -2, 2, -2]), ([1, 2, -1, 1], [2, -1, 1, 1]), ([1, 1, 1, 1], [1, -1, 1, -1])):
    r97, r193 = pencil_general(N, k, a, 97, G1, G2), pencil_general(N, k, a, 193, G1, G2)
    ex = (set(r97) - cls16) & (set(r193) - cls16)
    gam = {r193[T] for T in ex}; incl = len(cls16 & set(r97) & set(r193))
    res.append((len(r97), len(r193), incl, len(ex), len(gam), len(set(r97.values())), len(set(r193.values()))))
    print(f"(B'') (16,8,3) G1={G1} G2={G2}: pierced {len(r97)}/{len(r193)} over F_97/F_193, class members pierced {incl} of {len(cls16)}, integral extras {len(ex)} with {len(gam)} certificate(s); census {len(set(r97.values()))}/{len(set(r193.values()))}")
assert res == [(93, 93, 21, 72, 1, 16, 16), (21, 21, 21, 0, 0, 21, 21), (1287, 1287, 15, 1272, 1, 1, 1)], res
# the third pencil has G1 ± G2 both divisible by 1 + Y^2: a common factor V_K (K a coset of mu_8) — the hidden-codeword case of §121(b), census 1

def detzero_bases(N2, r, G1, G2, p):
    """bases W' = prod (Y - eta^y), Y ⊆ Z/N2 of size r, with [Y^r](W'G_1)[Y^{r+1}](W'G_2) = [Y^{r+1}](W'G_1)[Y^r](W'G_2): returns the set of -ratios."""
    g = next(x for x in range(2, p) if pow(x, N2, p) == 1 and pow(x, N2 // 2, p) != 1)
    def pm(A, B):
        C = [0] * (len(A) + len(B) - 1)
        for i, a_ in enumerate(A):
            for j, b_ in enumerate(B): C[i + j] = (C[i + j] + a_ * b_) % p
        return C
    out = set()
    for Yb in itertools.combinations(range(N2), r):
        W = [1]
        for y in Yb: W = [((W[i - 1] if i > 0 else 0) - pow(g, y, p) * (W[i] if i < len(W) else 0)) % p for i in range(len(W) + 1)]
        P1, P2 = pm(W, [x % p for x in G1]), pm(W, [x % p for x in G2]); a1, b1, a2, b2 = P1[r], P1[r + 1], P2[r], P2[r + 1]
        if (a1 * b2 - a2 * b1) % p == 0 and (a2 or b2): out.add((-(a1 * pow(a2, p - 2, p) if a2 else b1 * pow(b2, p - 2, p))) % p)
    return out
for (G1, G2), want in zip((([-1, -2, 1, -2], [-1, -2, 2, -2]), ([1, 2, -1, 1], [2, -1, 1, 1]), ([1, 1, 1, 1], [1, -1, 1, -1])), (1, 0, 1)):
    dz = detzero_bases(8, 2, G1, G2, 193)          # base pencil at conductor 8, bases of size 2 (t = 5: 𝒰 = 6 points = 2 pairs + 2 defects)
    assert len(dz) == want, (G1, G2, dz)
print("(B'') the out-of-class certificates are the det-zero bases of the base pencil at conductor n/2: 1, 0, 1 at (16,8,3) = the certificate counts above; 10 = 10 at (32,16,3) (scratch) [P]+[T]")
print("(B'') (32,16,3) scratch: G1=[-1,-2,1,-2,2,2,2,2], G2=[-1,-2,2,-2,2,2,-2,2]: 5738/5740 pierced over F_65537/F_40961, class 5005, 733 integral extras with 10 certificates, census 4793/4698; G1=[-2,-2,-2,1,-1,1,1,-1], G2=[-2,-1,2,2,1,2,1,-2]: exactly the class over F_40961, census 4715 [T]")

# ---------- (C) the complete census of silence at N = 16 ----------
N = 16; h = 8
from collections import Counter
silent_sets = 0; wins = Counter(); term_sets = Counter(); term_cert = {}
for mask in range(1, 1 << N):
    if not (mask & 1): continue                       # translation: every silent set is a translate of one containing 0
    Y = [i for i in range(N) if (mask >> i) & 1]; r = len(Y)
    if r < 2: continue
    E = records(Y, N); sil = [i for i in range(1, r) if is_zero(E[i])]
    if not sil: continue
    silent_sets += 1
    for j in sil:
        term_sets[(r, j)] += 1
        S = term_cert.setdefault((r, j), set())
        for s in range(N): S.add(mul_zeta(E[j + 1], (j + 1) * s, N).tobytes())     # census over all translates
    i = 0
    while i < len(sil):
        j = i
        while j + 1 < len(sil) and sil[j + 1] == sil[j] + 1: j += 1
        wins[(r, sil[j] - sil[i] + 1)] += 1; i = j + 1
assert silent_sets == 1252
assert term_sets[(4, 2)] == 13 and len(term_cert[(4, 2)]) == 49            # 52 sets, 49 certificates (§119(c))
assert term_sets[(8, 4)] == 133 and len(term_cert[(8, 4)]) == 225          # 266 sets, census 225 > 3^{N/4} = 81
assert term_sets[(6, 3)] == 147 and len(term_cert[(6, 3)]) == 36
assert wins[(8, 7)] == 1 and wins[(16, 15)] == 1 and wins[(5, 2)] == 15 and wins[(12, 3)] == 111
print(f"(C) N=16: {silent_sets} sets containing 0 have a silent record; middle record r=8: {term_sets[(8,4)]*2} sets, census {len(term_cert[(8,4)])} (2^(N/2) = 256, 3^(N/4) = 81); r=4: 52 sets, census 49 [T, exact]")

# ---------- (D) quoted N = 32 figures (scratch C runs, 2026-09-06) ----------
Q = dict(
    silent_sets_containing_0=1_099_351,                 # of 2^31 - 1 subsets containing 0 (enumall.c)
    middle_r16=(196_234, 163_425),                      # |Y|=16, e_8=0: sets, distinct e_9 (termcensus.c); 2^{N/2} = 65536
    middle_r8=(11_188, 9_697),                          # |Y|=8, e_4=0 (§119(d) count), distinct e_5
    rate_half_rung3=dict(m4=(1120, 40), m8=(173_088, 100), m12=(1120, 8)),    # (32,16,3): pierced sets, census (twoterm_w2.c, enumwin.c)
    two_term_max_rung3=449, two_term_max_rung5=4,                                # max over all two-term lines x^{k+m1} + w x^{k+m2}, w in mu_32
    rate_half_rung5=dict(m8=(8096, 4)),                                        # (32,16,5)
    windows_ge2=(279_679, 276_999),                      # maximal silent windows of length >= 2: total, explained by block structure
    pencil_32_16_3=(5005, 5005, 2059),                   # (pierced, in class, census) over F_65537, pencil <(1+X), X^2(1+X)>
    pencil_32_16_5=(10, 10, 10),                         # pencil M=4, D={0,1,2}, i0=2 over F_65537: exactly the class C(5,2)
)
assert Q["middle_r16"][1] > 2 ** 16 and Q["middle_r16"][0] > 2 ** 16      # the full-like terminal family exceeds 2^{N/2}
assert Q["rate_half_rung3"]["m8"][1] == 100 > 3 ** 4                         # the staircase 3^{n/2M_c} = 81 is exceeded at an odd rung
assert Q["pencil_32_16_3"][2] == len(vals32)                                   # theorem (B) predicts the census exactly
assert Q["pencil_32_16_3"][0] == Q["pencil_32_16_3"][1] == math.comb(15, 6)   # the pierced sets are exactly the class
print("(D) N=32 quoted: %d silent sets; middle record |Y|=16: %d sets, census %d; (32,16,3): x^{k+8} census 100 > 81; pencil census 2059 = theorem; 99.0%% of windows >= 2 are block-structured" % (Q["silent_sets_containing_0"], *Q["middle_r16"]))
print("OK")
