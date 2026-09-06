"""O026 §148 — Kummer pins the window, the first pencil census is a theorem, and the complete census of silence at conductor 32.

Exact arithmetic throughout: an element of Z[zeta_N] (N a power of two) is an integer vector over the basis zeta^0..zeta^{N/2-1},
zeta^{N/2} = -1.  Runtime ~5 min.  The N = 32 figures quoted in (D) come from the C scratch programs enumall.c (all 2^31 subsets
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
(E) [P]+[T] BEYOND THE BRACKET EDGE: SUB-FAMILIES, AND THE MIRROR-RECIPROCAL PENCILS.  Fix a periodic class (M, no defect) and a
    sub-family F of bases with locator span L.  By the rank-one lemma (§124) a pencil pierced by all of F with a non-constant certificate
    has rows f_i(W)·v with a common direction v; the rows in one residue class mod M are consecutive coefficients of one decimated
    product P_rho(Y)W(Y), so per class the direction v_rho ∈ P^{|J_rho|-1} determines a LINEAR space F_rho(v_rho) ⊆ L* of realisable f,
    and a varying-certificate pencil exists iff some choice of directions has dim ∩_rho F_rho >= 2 (between-class scalars are absorbed
    into the independent decimations).  This is a complete decision procedure per family; implemented below with structural directions
    (entries in {0} ∪ ±mu_N) — the full projective enumeration at (32,15,5)/F_97 and (64,31,9)/F_193 gave the same answers.
    Results at (32, k, a) with M = 2, t = 12, bases 6-subsets of Z/16 (F_97):
      a = 5 = 2M+1: the full class — none (§124(d), the constant certificate beyond the edge); mirror families with a fixed twist (bases
      symmetric about one axis with a fixed number of axis points: 35 or 21 bases) — a varying certificate EXISTS, direction (1, 0, -1)
      in the three-row class (the middle row is the silent middle record of the mirror theorem, the outer rows are the duality collapse
      of §117(a) made linear by the symmetry): 35 bases, 26 certificates; the words are reciprocal-antisymmetric, C1 = 1 + X - X^16,
      C2 = (1+X) X^2 (1 - X^12) (over F_40961; the full census over all C(32,12) sets: 79 pierced, 27 certificates = the family's 26 + 1);
      'Y ⊇ A' families (dim L = 4, 3) — none, and provably: three consecutive coefficient functionals proportional on W_A·{deg <= b}
      force f to be an evaluation functional, so the two words are proportional.
      a = 6 = 2M+2: mirror families — a varying certificate exists (both classes three-row, direction (1,0,-1) each).
      a = 7 = 2M+3 and a = 8, 9: mirror families, silent-record families e_J(Y) = 0 (J = 1, 2, 3), the class — none.
      (64, 31, 9), M = 4, a = 2M+1, F_193: all four fixed-twist mirror families carry a varying certificate; (64,27,9) with the twists
      mixed by parity does not (the span of two twists is the whole space).
(E'') [T] THE DECISION PROCEDURE OVER THE LAM-LEUNG AND AFFINE FAMILIES; BASE RUNG 5.  At base conductor 16 and 32 the varying-certificate
    word space is 2-dimensional (P_eps only) on real1 = {sum Y = 0, p_1 real} and on imag1, 4-dimensional (G_0..G_3) on real12, the full
    reciprocal space on the mirror family, and zero on the affine involution families y -> (nb/2 +- 1) y + b and on the anti-periodic level.
    Base rung 5 (the M = 2048 class at the menu): the reciprocal pair (i,j) is rank 1 on the sub-family alpha_i beta_j = alpha_j beta_i with
    alpha_i = u_i + u_{i-2}, beta_i = u_{i-1}, U = (1-Z^2)V_Y; every odd pair is rank 1 on the two-periodic bases (the 2M-class), and over a
    45-bit prime the census is that of the 2M-class times 1.0-1.6 ((64,16): 1733 vs 1319; (64,20): 4240 vs <= 3003; (64,24): 7867 vs <= 5005;
    (64,30): 6380 vs <= 6435; (128,12): 4896 vs <= 4495);
    at r = 2 mod 4 (no two-periodic bases) the best pair has 79 certificates on 6435 bases, 72 of them on 96 unstructured bases.
    Characteristic 0 on real12 at conductor 32: 6152/6187 certificates on 6517 bases.
    THE RECIPROCAL WORDS ARE FORCED [P]: if the locator span of a family is cut out by the dualities v_{r-m} = s v_m, m <= M0 (one sign s)
    and nothing else, the words with direction (1,0,-1) on the family are exactly span{Z^i - s Z^{r+2-i} : i <= M0} (dimension M0+1; plus
    G_{r/2} when M0 = r/2-1), the direction (1,0,+1) carries only 1 + s Z^{r+2} for M0 <= r/2-2 (alternating signs swap the two directions) — pure linear
    algebra, verified for r = 14, 30 and every M0.  The
    Lam-Leung families are of this kind: codimensions 2 (real1), 4 (real12), r/2 (mirror) at conductors 16/32/64, and the word spaces at
    conductor 64 ((128,63,5), sampled spans) are 2 / 2 (imag1) / 4 / 16 (mirror; the real3 sample at r = 30 is the mirror family), zero on
    y -> 33y, y -> 31y + b and the anti-periodic level.  The codimensions 2 / 4 / r/2 / 1 (real1 / real12 / mirror / anti-periodic) persist at
    conductors 128 and 256 (sampled spans): at the menu's base conductor the proposition applies verbatim.
    The mirror codimension r/2 is a theorem: V_Y = Z^{r/2} prod (w - c_a), w = Z + 1/Z, and products of distinct linear factors with roots in a
    set of size > r/2 span all polynomials of degree <= r/2, so the locators span exactly the self-reciprocal polynomials [P].  real1's
    codimension 2 follows the same way (n_b >= 32): the members with three flipped orbits contribute (1 - s1 Z^2 + s2 Z^4 + Z^6) S_{r-6} whose
    span with S_r has dimension exactly r-1 [P].
(E') [P]+[T] THE CLOSED FORM, THE EXACT FAMILIES, THE REACH, AND THE LINEAR FAMILIES OF THE ANSWER POINT.  With T ⊎ D' periodic of base Y'
    (|D'| = delta ∈ {0,1}, |Y'| = r', conductor nb = N/M) and C = V_{D'} Phi_M G(X^M), the window at rung a reads [Z^{floor(q/M)}](G V_{Y'}):
    base indices [r', r'+2] for delta = 0 and 2M+1 <= a <= 3M, [r'-1, r'+1] for delta = 1 and a = 2M+1 only — a rung-3 pencil on the base.
    Reciprocal words G_i = Z^i - eps Z^{w+2-i} have rows alpha_i (1, 0, -1) on every base with v_{w+2-j} = eps v_j (the mirror bases), so
    every pair <G_i, G_j> is pierced by the whole mirror family.  Aligned closed form P_eps = <Phi_M (1 - X^{t+2M}), Phi_M X^M (1 - eps X^t)>
    (mod X^hi): rows ((-1)^r e_r, 0, -1) and ((-1)^{r-1} e_{r-1}, (-1)^r e_r - eps, eps e_1), so P_eps is pierced by EXACTLY the in-class family
    F_eps = {e_r(Y) = sigma, e_1(Y) = sigma e_1(-Y)}, sigma = eps (-1)^r, certificate eps/e_1(Y) (1/e_1 with the monic locator used
    here, which reads the blocks as e_{r-j}), at every rung 2M+1..3M, and by nothing at
    3M+1: 39 = 39 bases, 26 certificates at (32,15,5), (32,14,6), (64,31,9), (64,28,12); 0 at (32,13,7), (64,27,13) (F_40961, both eps).
    F_eps is a Lam–Leung family (the part c_u - sigma c_{-u} of the pattern is nb/2-periodic: no F_p accident at 40961) and e_1 is linear in
    the pattern: census <= 3^(nb/4).  The next pencil <G_0,G_2> on the one-point-defect class needs p_1, p_2 real (real12, the antisymmetric
    part nb/4-periodic) and has the CUBIC certificate -e_1/(e_3 - e_1): 6517 bases all pierced, 5739 certificates at (64,30,5) = (128,60,9);
    on real1 (18337 bases) only the real12 part pierces it; rung 2M+2 at the defect class is dead (base rung 4).  Characteristic 0 at base
    conductor 32, r = 14 (6435 mirror bases): <G_0,G_j> censuses 2187 = 3^7, 2640, 6029, 2675 — ternary for e_1, nearly injective for e_3.
    Exact sizes at the menu (DP over orbits; 0 ∈ Y', |Y'| = 126, sum in {0,128}): mirror C(127,62) = 2^123.13, real12 2^124.14,
    real1 2^154.25 (census <= 3^64 = 2^101.4).  The answer point 8193 stands with 3.9 bits, level with the mu_8192 class 2^124.1.
    So the reach of the mirror-reciprocal pencils is exactly 2M+2, and their census is the size of ONE axis-and-twist family,
    C(n/2M - 1, floor(r/2)) — at the menu (M = 4096, base conductor 256, r = 125): C(127, 62) = 2^123.1 at rungs 8193 and 8194, below the
    mu_8192 class (2^124.1) and the budget: the answer point 8193 stands; at every M the mirror family of the M-class is about half the
    2M-class, so it never leads.  What (S1) must now say: beyond the bracket edge a class carries a varying certificate on its
    fixed-twist mirror sub-families (two rungs), on nothing else found; the decision procedure above settles any named family.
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

# ---------- (E) sub-family search beyond the bracket edge ----------
def subfamily_search(N, k, a, p, M, fam):
    """Complete search (structural directions) for a varying-certificate pencil on a sub-family of the M-class (no defect); returns
    (number of bases, dim L, best intersection dim, words or None)."""
    t = N - k - a; hi = N - k; NM = N // M; assert t % M == 0; r = t // M
    g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1); zN = [pow(g, i, p) for i in range(N)]
    eta = pow(g, M, p); zB = [pow(eta, i, p) for i in range(NM)]
    def locB(Y):
        V = [1]
        for y in Y: V = [((V[i - 1] if i > 0 else 0) - zB[y] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
        return V
    allY = list(itertools.combinations(range(NM), r))
    if fam == "class": F = allY
    elif fam.startswith("mirror"):
        c, na = map(int, fam[6:].split("_")); F = [Y for Y in allY if all(((2 * c - y) % NM) in Y for y in Y) and len({y for y in Y if (2 * y) % NM == (2 * c) % NM}) == na]
    elif fam.startswith("silent"): J = int(fam[6:]); F = [Y for Y in allY if locB(Y)[r - J] == 0]
    elif fam.startswith("contains"): A = list(map(int, fam[8:].split(","))); F = [Y for Y in allY if set(A) <= set(Y)]
    elif fam.startswith("fix"):                        # fixed sets of the affine involution y -> c y + b
        c, b = map(int, fam[3:].split("_")); F = [Y for Y in allY if all(((c * y + b) % NM) in Y for y in Y)]
    elif fam.startswith("real") or fam.startswith("imag"):   # Lam-Leung families: e_u := c_u -/+ c_{-u} periodic with period NM/2^j, j <= m; sum Y = 0
        m = int(fam[4:]); tau = 1 if fam.startswith("real") else -1; F = []
        for Y in allY:
            if sum(Y) % NM: continue
            cc = [1 if y in Y else 0 for y in range(NM)]; e = [cc[y] - tau * cc[(-y) % NM] for y in range(NM)]
            if all(all(e[y] == e[(y + NM // 2 ** j) % NM] for y in range(NM)) for j in range(1, m + 1)): F.append(Y)
    W = [locB(Y) for Y in F]
    def rowreduce(rows, n):
        A_ = [x[:] for x in rows]; piv = []; rnk = 0
        for col in range(n):
            pr = next((i for i in range(rnk, len(A_)) if A_[i][col] % p), None)
            if pr is None: continue
            A_[rnk], A_[pr] = A_[pr], A_[rnk]; inv = pow(A_[rnk][col], p - 2, p); A_[rnk] = [(v * inv) % p for v in A_[rnk]]
            for i in range(len(A_)):
                if i != rnk and A_[i][col]: f = A_[i][col]; A_[i] = [(A_[i][j] - f * A_[rnk][j]) % p for j in range(n)]
            piv.append(col); rnk += 1
        return A_[:rnk], piv
    def nullspace(rows, n):
        A_, piv = rowreduce(rows, n); B = []
        for f in [c for c in range(n) if c not in piv]:
            v = [0] * n; v[f] = 1
            for i, c in enumerate(piv): v[c] = (-A_[i][f]) % p
            B.append(v)
        return B
    Lb, _ = rowreduce(W, r + 1); ell = len(Lb)
    classes = {}
    for q in range(t, t + a): classes.setdefault(q % M, []).append(q // M)
    rhos = sorted(classes)
    def gvec(rho, j):
        n_rho = len(range(rho, hi, M)); return [[(Lb[m][j - i] if 0 <= j - i <= r else 0) for i in range(n_rho)] for m in range(ell)], n_rho
    def F_rho(rho, v):
        J = classes[rho]; Gs = [gvec(rho, j)[0] for j in J]; n = gvec(rho, J[0])[1]; js = next(i for i in range(len(J)) if v[i])
        rows = [[(Gs[idx][m][i] - v[idx] * Gs[js][m][i]) % p for i in range(n)] for idx in range(len(J)) if idx != js for m in range(ell)]
        sols = nullspace(rows, n) if rows else [[1 if i == q else 0 for i in range(n)] for q in range(n)]
        fs = [[sum(Gs[js][m][i] * C[i] for i in range(n)) % p for m in range(ell)] for C in sols]
        return rowreduce(fs, ell)[0] if fs else []
    vals = [0] + sorted(set(zN) | set((-x) % p for x in zN))
    def dirs(s_):
        for first in range(s_):
            for rest in itertools.product(vals, repeat=s_ - 1 - first): yield tuple([0] * first + [1] + list(rest))
    def inter(spaces):
        if any(len(S) == 0 for S in spaces): return []
        ann = [v for S in spaces for v in nullspace(S, ell)]
        return nullspace(ann, ell) if ann else [[1 if i == q else 0 for i in range(ell)] for q in range(ell)]
    good = {rho: [(v, F_rho(rho, v)) for v in dirs(len(classes[rho])) if len(F_rho(rho, v)) >= 2] for rho in rhos}
    best = (0, None)
    for combo in itertools.product(*[good[rho] for rho in rhos]):
        I = inter([S for _, S in combo])
        if len(I) > best[0]: best = (len(I), tuple(v for v, _ in combo))
    return len(F), ell, best[0], best[1]
res_E = {}
for (N, k, a, fam, want) in ((32, 15, 5, "class", 0), (32, 15, 5, "mirror0_0", 4), (32, 15, 5, "mirror0_2", 3), (32, 15, 5, "contains1,2,3", 0),
                             (32, 14, 6, "mirror0_0", 4), (32, 13, 7, "mirror0_0", 0), (32, 13, 7, "silent3", 0), (32, 11, 9, "mirror0_0", 0)):
    nF, ell, dim, v = subfamily_search(N, k, a, 97, 2, fam); res_E[(N, k, a, fam)] = (nF, ell, dim, v)
    assert (dim >= 2) == (want >= 2), (N, k, a, fam, nF, ell, dim, v)
    print(f"(E) ({N},{k},{a}) M=2 {fam}: {nF} bases, span dim {ell}, best intersection dim {dim} {v if dim>=2 else ''} -> {'VARYING certificate' if dim>=2 else 'none'}")
# the explicit mirror pencil at (32,15,5) over F_40961: rank 1 on all 35 bases of mirror0_0, 26 certificates; full census 79 sets / 27 (scratch pencil_census.c)
N, k, a, p, M = 32, 15, 5, 40961, 2; t = N - k - a; hi = N - k
g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1); z = [pow(g, i, p) for i in range(N)]
C1 = [1, 1] + [0] * 14 + [p - 1]; C2 = [0, 0, 1, 1] + [0] * 10 + [p - 1, p - 1, 0]
fam = [Y for Y in itertools.combinations(range(16), 6) if all(((-y) % 16) in Y for y in Y) and 0 not in Y and 8 not in Y]
gam = set(); ok = 0
for Y in fam:
    T = sorted(set(Y) | set((y + 16) % 32 for y in Y)); V = [1]
    for x in T: V = [((V[i - 1] if i > 0 else 0) - z[x] * (V[i] if i < len(V) else 0)) % p for i in range(len(V) + 1)]
    w = lambda C: [sum(V[u] * C[q - u] for u in range(len(V)) if 0 <= q - u < hi) % p for q in range(t, t + a)]
    w1, w2 = w(C1), w(C2)
    if any((w1[i] * w2[j] - w1[j] * w2[i]) % p for i in range(a) for j in range(i + 1, a)) or not any(w2): continue
    ok += 1; i = next(i for i in range(a) if w2[i]); gam.add((-w1[i] * pow(w2[i], p - 2, p)) % p)
assert (len(fam), ok, len(gam)) == (35, 32, 26)      # 3 bases have the second word alone in W_T (gamma = inf)
print(f"(E) the mirror pencil <1+X-X^16, (1+X)X^2(1-X^12)> at (32,15,5) over F_40961: rank 1 on all 35 mirror bases ({ok} with a finite certificate), {len(gam)} certificates; full census over all C(32,12) sets: 79 pierced, 27 certificates (scratch) [T]")
print("(E) at the menu: the mirror family of the mu_4096 class (one missing point) at rung 8193 is C(127,62) = 2^%.1f per axis, below the mu_8192 class 2^%.1f and the budget 2^128; the general closed form, reach and the larger linear families follow in (E')" % (math.log2(math.comb(127, 62)), math.log2(math.comb(128, 62))))
# ---------- (E') the closed form: reciprocal pencils, exact in-class families, reach, Lam-Leung families and their censuses ----------
# Base picture (block structure, §120(c)): for T = P ⊎ D with T ⊎ D' periodic of base Y' (|Y'| = r', conductor nb = N/M), the window of
# C = V_{D'}·Φ_M·G(X^M) on T at rung a reads the coefficients of G·V_{Y'} at base indices [r'-1, r'+1] (|D'| = 1) or [r', r'+2] (|D'| = 0):
# a rung-3 pencil on the base.  Reciprocal words G_i = Z^i ∓ Z^{w+2-i} (w the first base index) have window ∝ (1, 0, -1) on every base with
# v_{w+2-j} = ±v_j, and the whole picture is the mirror theorem + duality made linear.
def _zroots(N, p):
    g = next(x for x in range(2, p) if pow(x, N, p) == 1 and pow(x, N // 2, p) != 1); return [pow(g, i, p) for i in range(N)]
def _mul(A, B, p):
    C = [0] * (len(A) + len(B) - 1)
    for u, x in enumerate(A):
        if x:
            for v, y in enumerate(B): C[u + v] = (C[u + v] + x * y) % p
    return C
def _loc(T, z, p):
    V = [1]
    for x in T: V = [((V[u - 1] if u > 0 else 0) - z[x] * (V[u] if u < len(V) else 0)) % p for u in range(len(V) + 1)]
    return V
def _window(C, V, t, a, hi, p): return [sum(V[u] * C[q - u] for u in range(len(V)) if 0 <= q - u < hi) % p for q in range(t, t + a)]
def _rank1(w1, w2, a, p): return not any((w1[u] * w2[v] - w1[v] * w2[u]) % p for u in range(a) for v in range(u + 1, a))
def _esym(pts, p):
    E = [1]
    for x in pts: E = [((E[u - 1] if u > 0 else 0) * x + (E[u] if u < len(E) else 0)) % p for u in range(len(E) + 1)]
    return E
def closed_form_aligned(N, k, a, p, M, eps):
    """P_eps = <Φ_M(1 - X^{t+2M}), Φ_M X^M (1 - eps X^t)> (mod X^hi) on the M-class (M | t).  Returns (pierced in class, |F_eps|, agree, certs,
    cert = 1/e_1 ok, char-0 pattern violations).  F_eps = {Y : e_r(Y) = sigma, e_1(Y) = sigma e_1(-Y)}, sigma = eps (-1)^r."""
    t = N - k - a; hi = N - k; assert t % M == 0; r = t // M; nb = N // M; sigma = eps * (-1) ** r
    z = _zroots(N, p); eta = [z[(M * y) % N] for y in range(nb)]
    C1 = (_mul([1] * M, [1] + [0] * (t + 2 * M - 1) + [p - 1], p) + [0] * hi)[:hi]
    C2 = (_mul([1] * M, [0] * M + [1] + [0] * (t - 1) + [(-eps) % p], p) + [0] * hi)[:hi]
    pierced = fam = agree = bad = viol = 0; certs = set()
    for Y in itertools.combinations(range(nb), r):
        T = sorted((y + nb * u) % N for y in Y for u in range(M)); V = _loc(T, z, p)
        w1, w2 = _window(C1, V, t, a, hi, p), _window(C2, V, t, a, hi, p); rk = _rank1(w1, w2, a, p)
        E = _esym([eta[y] for y in Y], p); e1neg = sum(pow(eta[y], p - 2, p) for y in Y) % p
        inf = (E[r] == sigma % p) and (E[1] == (sigma * e1neg) % p)
        pierced += rk; fam += inf; agree += (rk == inf)
        if rk and inf:
            if E[1]:
                u = next(u for u in range(a) if w2[u]); gam = (-w1[u] * pow(w2[u], p - 2, p)) % p; certs.add(gam); bad += (gam != pow(E[1], p - 2, p))     # monic locator here: blocks read e_{r-j}, certificate 1/e_1 for both eps (eps/e_1 with V_T = prod(1 - zeta^x X))
            c = [1 if y in Y else 0 for y in range(nb)]; h = nb // 2       # Lam-Leung pattern of F_eps in characteristic 0
            viol += not all((c[y] - sigma * c[(-y) % nb]) == (c[(y + h) % nb] - sigma * c[(-y - h) % nb]) for y in range(nb))
    return pierced, fam, agree == math.comb(nb, r), len(certs), bad == 0, viol
for (N, k, a, M), want in (((32, 15, 5, 2), 39), ((32, 14, 6, 2), 39), ((32, 13, 7, 2), 0), ((64, 31, 9, 4), 39), ((64, 28, 12, 4), 39), ((64, 27, 13, 4), 0)):
    for eps in (1, -1):
        res = closed_form_aligned(N, k, a, 40961, M, eps)
        if want: assert res == (39, 39, True, 26, True, 0), (N, k, a, M, eps, res)      # exact: pierced in class = F_eps, 26 certificates eps/e_1, no F_p accident
        else: assert res[0] == 0 and res[1] == 39, (N, k, a, M, eps, res)              # reach exactly 3M: dead at 3M+1
        print(f"(E') P_{eps:+d} at ({N},{k},{a}) M={M} (a-2M={a-2*M}, 3M={3*M}): pierced in class {res[0]}, |F_eps| {res[1]}, exact {res[2]}, certificates {res[3]} (= 1/e_1 in the monic convention: {res[4]}), char-0 pattern violations {res[5]}; ternary bound 3^(nb/4) = {3 ** (N // M // 4)}")
print("(E') the pencils P_eps are pierced by exactly F_eps = {e_r(Y) = sigma, e_1(Y) = sigma e_1(-Y)} at every rung 2M+1..3M and by nothing in the class at 3M+1 [P]; over F_40961 F_eps is the characteristic-0 Lam-Leung family (antisymmetric part of the pattern nb/2-periodic): no accident")

def _orbits(nb, period):
    seen = set(); out = []
    for u in range(nb):
        if u in seen: continue
        orb = set(); st = [u]
        while st:
            x = st.pop()
            if x in orb: continue
            orb.add(x); st += [(-x) % nb, (x + period) % nb]
        seen |= orb; out.append(sorted(orb))
    return out
def _linear_family(nb, r, period, sums):
    """{Y' ∋ 0, |Y'| = r, ΣY' ∈ sums (mod nb), antisymmetric part c_u - c_{-u} periodic with the given period}: real1 (period nb/2), real12 (nb/4)."""
    choices = []
    for orb in _orbits(nb, period):
        opts = []
        for bits in itertools.product((0, 1), repeat=len(orb)):
            c = dict(zip(orb, bits))
            if 0 in c and c[0] != 1: continue
            e = {u: c[u] - c[(-u) % nb] for u in orb}
            if all(e[u] == e[(u + period) % nb] for u in orb): opts.append([u for u in orb if c[u]])
        choices.append(opts)
    for combo in itertools.product(*choices):
        Y = sorted(u for part in combo for u in part)
        if len(Y) == r and (sum(Y) % nb) in sums: yield tuple(Y)
def closed_form_defect(N, k, a, p, M, i, j, period_div):
    """Defect class D = K∖{0}: T ⊎ {0} periodic with base Y' ∋ 0.  Words C = (1 - X)·Φ_M·G_i(X^M), G_i = Z^i + eps Z^{r'-i}, eps = -(-1)^{r'} e_{r'}(Y').
    Returns per family (all / mirror subset): size, rank-1 count, certificates."""
    t = N - k - a; hi = N - k; tp = t + 1; assert tp % M == 0; rp = tp // M; nb = N // M
    z = _zroots(N, p); eta = [z[(M * y) % N] for y in range(nb)]
    def lift(G):
        C = [0] * (M * (len(G) - 1) + 1)
        for u, x in enumerate(G): C[M * u] = x
        return (_mul(_mul(C, [1] * M, p), [1, p - 1], p) + [0] * hi)[:hi]
    def Gi(i_, eps): G = [0] * (rp + 1); G[i_] = (G[i_] + 1) % p; G[rp - i_] = (G[rp - i_] + eps) % p; return G
    st = {"all": [0, 0, set()], "mirror": [0, 0, set()]}
    for Yp in _linear_family(nb, rp, nb // period_div, (0, nb // 2)):
        E = _esym([eta[y] for y in Yp], p); sigma = 1 if E[rp] == 1 else -1; assert E[rp] in (1, p - 1)
        eps = (-((-1) ** rp) * sigma) % p; C1, C2 = lift(Gi(i, eps)), lift(Gi(j, eps))
        T = sorted(set((y + nb * u) % N for y in Yp for u in range(M)) - {0}); V = _loc(T, z, p)
        w1, w2 = _window(C1, V, t, a, hi, p), _window(C2, V, t, a, hi, p); rk = _rank1(w1, w2, a, p)
        for key in (["all", "mirror"] if all(((-y) % nb) in Yp for y in Yp) else ["all"]):
            S = st[key]; S[0] += 1; S[1] += rk
            if rk and any(w2): u = next(u for u in range(a) if w2[u]); S[2].add((-w1[u] * pow(w2[u], p - 2, p)) % p)
    return {key: (S[0], S[1], len(S[2])) for key, S in st.items()}
res_def = {}
for (N, k, a, M, i, j, pd) in ((64, 30, 5, 2, 0, 2, 4), (64, 30, 5, 2, 0, 1, 4), (64, 30, 5, 2, 0, 2, 2), (64, 29, 6, 2, 0, 2, 4), (128, 60, 9, 4, 0, 2, 4)):
    res_def[(N, k, a, M, i, j, pd)] = R = closed_form_defect(N, k, a, 40961, M, i, j, pd)
    print(f"(E') defect class, ({N},{k},{a}) M={M} nb={N//M} r'={(N-k-a+1)//M}, pencil <G_{i},G_{j}> on {'real12' if pd == 4 else 'real1'}: all {R['all']}, mirror subset {R['mirror']}  (size, rank 1, certificates)")
assert res_def[(64, 30, 5, 2, 0, 2, 4)] == {"all": (6517, 6517, 5739), "mirror": (6435, 6435, 5737)}       # the cubic-certificate pencil on the whole of real12
assert res_def[(128, 60, 9, 4, 0, 2, 4)] == res_def[(64, 30, 5, 2, 0, 2, 4)]                                # the lift is the base problem: M = 4 reads the same numbers
assert res_def[(64, 29, 6, 2, 0, 2, 4)]["all"][1] < 10                                                        # rung 2M+2 at the one-point-defect class is base rung 4: dead
assert res_def[(64, 30, 5, 2, 0, 2, 2)]["all"][1] == 6517                                                     # on real1 (18337 bases) only the real12 part pierces <G_0,G_2>
def linear_family_count(nb, r, period, sums, mirror=False):
    """Exact size of the linear family by DP over the orbits of <u -> -u, u -> u + period> (0 in Y', |Y'| = r, ΣY' in sums)."""
    from collections import defaultdict
    dp = defaultdict(int); dp[(0, 0)] = 1
    for orb in _orbits(nb, period):
        pats = defaultdict(int)
        for bits in itertools.product((0, 1), repeat=len(orb)):
            c = dict(zip(orb, bits))
            if 0 in c and c[0] != 1: continue
            e = {u: c[u] - c[(-u) % nb] for u in orb}
            if mirror and any(e.values()): continue
            if not all(e[u] == e[(u + period) % nb] for u in orb): continue
            pats[(sum(bits), sum(u * b for u, b in zip(orb, bits)) % nb)] += 1
        new = defaultdict(int)
        for (s, m), v in dp.items():
            for (ds, dm), w in pats.items():
                if s + ds <= r: new[(s + ds, (m + dm) % nb)] += v * w
        dp = new
    return sum(v for (s, m), v in dp.items() if s == r and m in sums)
assert linear_family_count(32, 15, 8, (0, 16)) == 6517 and linear_family_count(32, 15, 16, (0, 16)) == 18337 and linear_family_count(32, 15, 16, (0, 16), mirror=True) == 6435
menu = {name: linear_family_count(256, 126, per, (0, 128), mirror=mir) for name, per, mir in (("mirror", 128, True), ("real12", 64, False), ("real1", 128, False))}
assert menu["mirror"] == math.comb(127, 62) and menu["real12"] == 23482431796715216679588824586767459703
print("(E') at the menu (mu_4096 class with one missing point at rung 8193, base conductor 256, r' = 126): mirror family 2^%.2f = C(127,62), real12 2^%.2f, real1 2^%.2f; the mu_8192 class C(128,62) = 2^%.2f; budget 2^128" % tuple(math.log2(x) for x in (menu["mirror"], menu["real12"], menu["real1"], math.comb(128, 62))))
# characteristic 0: the e_1 pencil is ternary (3^(nb/4-1) on the axis-free mirror family), the cubic pencil <G_0,G_3> is nearly injective
import cmath
def char0_census(nb, r):
    eta = [cmath.exp(2j * math.pi * y / nb) for y in range(nb)]; vals = [set() for _ in range(4)]; fam = 0
    for P in itertools.combinations(range(1, nb // 2), r // 2):
        Y = [y for y in P] + [nb - y for y in P]; fam += 1
        V = [1]
        for y in Y: V = [((V[u - 1] if u > 0 else 0) - eta[y] * (V[u] if u < len(V) else 0)) for u in range(len(V) + 1)]
        V += [0, 0, 0]
        for j in range(1, 5): vals[j - 1].add(complex(round((V[r - j] - V[r + 2 - j]).real, 6), round((V[r - j] - V[r + 2 - j]).imag, 6)))
    return fam, [len(s) for s in vals]
fam0, cens0 = char0_census(32, 14)
assert (fam0, cens0[0], cens0[2]) == (6435, 2187, 6029) and cens0[0] == 3 ** 7
print(f"(E') characteristic 0, axis-free mirror family at base conductor 32, r = 14 ({fam0} bases): census of <G_0,G_j>, j = 1..4: {cens0} — the e_1 pencil saturates the ternary bound 3^(nb/4-1) = 2187, the cubic pencil <G_0,G_3> is nearly injective (6029/6435); at the menu the mirror/real12 censuses are bounded by the family sizes 2^123.1/2^124.1, the e_1 pencil by 3^64 = 2^101.4 on its 2^154.3-member exact family")
print("(E') reading: beyond the bracket edge the answer point 8193 stands with 3.9 bits (real12 2^124.14 vs 2^128), the same margin as the mu_8192 class; the varying certificates on sub-families are cut by LINEAR (Lam-Leung) conditions on the base pattern, and the census is the family size when the certificate is a non-linear record function")


# ---------- (E'') the decision procedure over the Lam-Leung and affine families; base rung 5 and the 2M-class ----------
res_E2 = {}
for fam, want in (("real1", 2), ("imag1", 2), ("real2", 4), ("fix9_0", 0), ("fix7_0", 0), ("fix7_2", 0)):
    nF, ell, dim, v = subfamily_search(32, 15, 5, 97, 2, fam); res_E2[fam] = (nF, ell, dim)
    assert dim == want, (fam, nF, ell, dim, v)
    print(f"(E'') (32,15,5) M=2 {fam}: {nF} bases, span dim {ell}, varying-certificate word space dim {dim} -> {'only P_eps' if dim == 2 else ('the reciprocal words' if dim > 2 else 'none')}")
print("(E'') at base conductor 32 ((64,31,5), scratch, F_40961): real1 15907 bases -> dim 2 (P_eps only), imag1 15137 -> 2, {p_1 real, p_2 imaginary} 8843 -> 2, real12 6485 -> 4 (G_0..G_3), mirror 6435 -> 8 (all reciprocal words), the anti-periodic level (111085 bases) -> none, the affine involutions y -> 17y (1625472 bases), y -> 15y + b (11440) -> none [T]")
# base rung 5 on the axis-free mirror family over a 45-bit prime (sparse regime): rows of G_i = Z^i - Z^{r+4-i} are (alpha_i, beta_i, 0, -beta_i, -alpha_i),
# alpha_i = u_i + u_{i-2}, beta_i = u_{i-1}, U = (1 - Z^2) V_Y; the pair (i,j) is rank 1 iff alpha_i beta_j = alpha_j beta_i, certificate -beta_i/beta_j.
# For a 2-periodic base (v_odd = 0) every odd pair is rank 1 (alpha_odd = 0): the rung-3 census of the 2M-class sits inside.
def rung5_mirror(nb, r, p):
    g = next(pow(h, (p - 1) // nb, p) for h in range(2, 100) if pow(pow(h, (p - 1) // nb, p), nb // 2, p) != 1); eta = [pow(g, i, p) for i in range(nb)]
    imax = r // 2 + 3; pairs = [(i, j) for i in range(imax) for j in range(i + 1, imax)]
    st = {pr: [0, set(), 0, set()] for pr in pairs}; fam = 0
    for Pp in itertools.combinations(range(1, nb // 2), r // 2):
        Y = [y for y in Pp] + [nb - y for y in Pp]; fam += 1; per2 = all(((y + nb // 2) % nb) in Y for y in Y)
        V = [1]
        for y in Y: V = [((V[u - 1] if u > 0 else 0) * (p - eta[y]) + (V[u] if u < len(V) else 0)) % p for u in range(len(V) + 1)]
        v = lambda m: V[m] if 0 <= m <= r else 0
        ab = {i: ((v(i) - v(i - 4)) % p, (v(i - 1) - v(i - 3)) % p) for i in range(imax)}
        for (i, j) in pairs:
            (a1, b1), (a2, b2) = ab[i], ab[j]
            if (a1 * b2 - a2 * b1) % p == 0 and (a2 or b2):
                gam = (-(a1 * pow(a2, p - 2, p) if a2 else b1 * pow(b2, p - 2, p))) % p; S = st[(i, j)]; S[0] += 1; S[1].add(gam)
                if per2: S[2] += 1; S[3].add(gam)
    best = sorted(((len(S[1]), S[0], S[2], len(S[3]), pr) for pr, S in st.items()), reverse=True)
    return fam, best
P45 = 35184372088961                                  # prime, 1 mod 128
fam12, best12 = rung5_mirror(32, 12, P45); fam14, best14 = rung5_mirror(32, 14, P45)
assert (fam12, best12[0]) == (5005, (48, 245, 35, 33, (5, 7))) and (fam14, best14[0]) == (6435, (79, 272, 4, 1, (5, 6))), (best12[0], best14[0])
assert all(S2 == 35 for (_, _, S2, _, pr) in best12 if pr[0] % 2 and pr[1] % 2)      # every odd pair is rank 1 on all 35 two-periodic bases
print(f"(E'') base rung 5, mirror family, 45-bit prime: nb=32 r=12 ({fam12} bases): best pair {best12[0][4]} {best12[0][0]} certificates on {best12[0][1]} pierced, of which the 35 two-periodic bases give {best12[0][3]}; r=14 ({fam14} bases, 4 two-periodic): best pair {best14[0][4]} {best14[0][0]} certificates on {best14[0][1]} pierced (144 with G_5 silent, one certificate; 96 unstructured bases with 72 certificates, scratch)")
Q2 = {(64, 16): (7888725, 1733, 12112, 1319, 1365), (64, 20): (44352165, 4240, 33176, None, 3003), (64, 24): (141120525, 7867, 65065, None, 5005), (64, 30): (300540195, 6380, 6426, None, 6435), (128, 12): (67945521, 4896, 31465, None, 4495)}
for (nb, r), (fam, cert, pier, cert2, sub) in Q2.items():
    assert fam == math.comb(nb // 2 - 1, r // 2) and sub == math.comb(nb // 4 - 1, r // 4)
print("(E'') quoted (scratch rung5_big.c, 45-bit prime): (nb, r) = (64,16): best pair 1733 certificates on 12112 pierced of 7888725 bases, the 1365 two-periodic bases giving 1319; (64,20): 4240 of 44352165 (two-periodic sub-family 3003); (64,24): 7867 of 141120525 (sub-family 5005); (64,30): 6380 on 6426 pierced of 300540195 (sub-family 6435; even pairs are rank 1 on two-periodic bases too); (128,12): 4896 of 67945521 (sub-family 4495): the rung-5 census is the 2M-class's rung-3 census times 1.0-1.6 [T]")
# characteristic 0: the real12 pencils at base conductor 32, r' = 15 (kappa' = 0), misaligned window: exact censuses
def real12_char0(nb, rp):
    import cmath
    eta = [cmath.exp(2j * math.pi * y / nb) for y in range(nb)]; c02 = set(); c01 = set(); n = 0
    key = lambda z: (round(z.real, 7), round(z.imag, 7))
    for Yp in _linear_family(nb, rp, nb // 4, (0, nb // 2)):
        n += 1; V = [1]
        for y in Yp: V = [((V[i - 1] if i > 0 else 0) * (-eta[y]) + (V[i] if i < len(V) else 0)) for i in range(len(V) + 1)]
        v = lambda m: V[m] if 0 <= m <= rp else 0
        sigma = 1 if abs(V[rp] * (-1) ** rp - 1) < 1e-9 else -1; eps = -((-1) ** rp) * sigma
        al = lambda i: v(rp - 1 - i) + eps * v(i - 1)
        if abs(al(2)) > 1e-9: c02.add(key(-al(0) / al(2)))
        if abs(al(1)) > 1e-9: c01.add(key(-al(0) / al(1)))
    return n, len(c02), len(c01)
r0 = real12_char0(32, 15); assert r0 == (6517, 6152, 6187), r0
print(f"(E'') characteristic 0, real12 at base conductor 32, r' = 15: {r0[0]} bases, <G_0,G_2> {r0[1]} certificates, <G_0,G_1> {r0[2]} (F_40961 undercounts: 5739/5787, accidents at 2^15)")

# the reciprocal words are forced: pure linear algebra on the annihilator {phi_m = v_{r-m} - s v_m : m <= M0}
def forced_words(r, M0, s, d, p=40961):
    def rowreduce(rows, n):
        A = [x[:] for x in rows]; piv = []; rk = 0
        for col in range(n):
            pr = next((i for i in range(rk, len(A)) if A[i][col] % p), None)
            if pr is None: continue
            A[rk], A[pr] = A[pr], A[rk]; inv = pow(A[rk][col], p - 2, p); A[rk] = [(v * inv) % p for v in A[rk]]
            for i in range(len(A)):
                if i != rk and A[i][col]: f = A[i][col]; A[i] = [(A[i][j] - f * A[rk][j]) % p for j in range(n)]
            piv.append(col); rk += 1
        return A[:rk], piv
    def nullspace(rows, n):
        A, piv = rowreduce(rows, n); B = []
        for f in [c for c in range(n) if c not in piv]:
            v = [0] * n; v[f] = 1
            for i, c in enumerate(piv): v[c] = (-A[i][f]) % p
            B.append(v)
        return B
    rels = []
    for m in range(M0 + 1):
        row = [0] * (r + 1); row[r - m] = (row[r - m] + 1) % p; row[m] = (row[m] - s) % p; rels.append(row)
    Lb = nullspace(rels, r + 1); nG = r + 3; rows = []
    V = lambda v, m: v[m] if 0 <= m <= r else 0
    for v in Lb:
        rows.append([V(v, r + 1 - i) for i in range(nG)]); rows.append([(V(v, r - i) + d * V(v, r + 2 - i)) % p for i in range(nG)])
    W = nullspace(rows, nG)
    exp = []; extra = 1 if ((M0 >= r // 2 - 1 and s == 1) or M0 >= r // 2) else 0      # G_{r/2}: its relation phi_{r/2} is vacuous for s = +1, says v_{r/2} = 0 for s = -1
    for i in range(min(M0, r // 2 - 1) + 1 + extra):
        g = [0] * nG; g[i] = (g[i] + 1) % p; g[r + 2 - i] = (g[r + 2 - i] - s) % p; exp.append(g)
    return len(W), len(rowreduce(exp, nG)[0]), len(rowreduce(W + exp, nG)[0])
for r in (14, 30):
    for M0 in range(r // 2 + 1):
        for s in (1, -1):
            if s == -1 and M0 >= r // 2 - 1: continue                            # fully constrained s = -1 families carry extra words (all-odd type); not the Lam-Leung case
            dW, dE, dU = forced_words(r, M0, s, 1); assert dW == dE == dU == min(M0, r // 2 - 1) + 1 + (1 if M0 >= r // 2 - 1 else 0), (r, M0, s, dW, dE, dU)
            if M0 <= r // 2 - 2: assert forced_words(r, M0, s, -1)[0] == 1, (r, M0, s)   # the direction (1,0,+1) carries only 1 + s Z^{r+2} (for s = -1 the fully constrained M0 >= r/2-1 adds the all-odd word)
print("(E'') the reciprocal words are forced: for r = 14, 30, every M0 <= r/2 (M0 <= r/2-2 when s = -1) and both signs s, the (1,0,-1)-words on a family cut out by the dualities v_{r-m} = s v_m (m <= M0, one sign) are exactly span{Z^i - s Z^{r+2-i} : i <= M0} (+ G_{r/2} at M0 = r/2-1), and (1,0,+1) carries only 1 + s Z^{r+2} for M0 <= r/2-2; with alternating signs s_m = s_0 (-1)^m the same holds for the direction (1,0,+1) (scratch forced.py) [P]")
print("(E'') at base conductor 64 ((128,63,5), M=2, r=30, sampled spans; scratch): codimensions of the locator span real1 2, imag1 2, real12 4, mirror 15 = r/2 (the real3 sample at r = 30 is the mirror family), anti-periodic 1, y->33y 0, y->31y 0; varying-certificate word spaces 2 / 2 / 4 / 16 / 0 / 0 / 0 [T]")

# codimension of the locator span of the Lam-Leung families at base conductors 64, 128 and 256 (the menu's base conductor), sampled members
import random
def _sample_family(nb, r, fam, S, seed=11):
    rnd = random.Random(seed)
    if fam == "real1":                       # constructive: e = 0 orbits {±u, ±u+h} (sizes 0/2/2/4), k flipped orbits {u, u+h} or {-u, -u-h}, the last one fixing the sum
        h = nb // 2; out = set(); tries = 0
        while len(out) < S and tries < 200000:
            tries += 1; k = rnd.randrange(0, 12); us = rnd.sample(range(1, nb // 4), k) if k else []
            Y = []; R = 0
            for idx, u in enumerate(us):
                if idx == k - 1:                                          # choose (u, sign) to cancel the residual: 2u + h ≡ -R (mod nb), u in (0, h), u = nb/4 excluded
                    need = (-(R + h)) % nb
                    if need % 2: break
                    uu = (need // 2) % h
                    if uu == 0 or uu == nb // 4: break
                    u, sgn = (uu, 1) if uu < nb // 4 else (h - uu, -1)          # {u, u+h} with u in (nb/4, h) is the sign -1 pattern of h - u
                    if u in us[:-1]: break
                    us[-1] = u
                else: sgn = rnd.choice((1, -1))
                pts = [u, u + h] if sgn == 1 else [(-u) % nb, (-u - h) % nb]; Y += pts; R = (R + sum(pts)) % nb
            else:
                used = set(abs(u) for u in us) | set((-u) % nb for u in us)
                for u in range(1, nb // 4):
                    if u in us or u in used: continue
                    for pair in ((u, (-u) % nb), (u + h, (-u - h) % nb)):
                        if rnd.random() < 0.5: Y += list(pair)
                if rnd.random() < 0.5: Y += [nb // 4, 3 * nb // 4]
                Y += [x for x in (0, h) if rnd.random() < 0.5]
                if len(Y) == r == len(set(Y)) and sum(Y) % nb == 0: out.add(tuple(sorted(Y)))
        return sorted(out)
    if fam == "mirror":
        gen = lambda: (lambda P: sorted(P + [nb - y for y in P]))(rnd.sample(range(1, nb // 2), r // 2)); cond = lambda Y: True
    else:
        m = int(fam[4:]); sgn = -1 if fam.startswith("anti") else 1
        choices = []
        for orb in _orbits(nb, nb // 2 ** m):
            opts = []
            for bits in itertools.product((0, 1), repeat=len(orb)):
                c = dict(zip(orb, bits)); e = {u: c[u] - c[(-u) % nb] for u in orb}
                if all(all(e[u] == (sgn if j == 1 else 1) * e[(u + nb // 2 ** j) % nb] for u in orb) for j in range(1, m + 1)): opts.append([u for u in orb if c[u]])
            choices.append(opts)
        gen = lambda: sorted(u for opts in choices for u in rnd.choice(opts)); cond = lambda Y: len(Y) == r and sum(Y) % nb == 0
    out = set(); tries = 0
    while len(out) < S and tries < 300000:
        tries += 1; Y = tuple(gen())
        if cond(Y): out.add(Y)
    return sorted(out)
def _rank(rows, n, p):
    A = [x[:] for x in rows]; rk = 0
    for col in range(n):
        pr = next((i for i in range(rk, len(A)) if A[i][col] % p), None)
        if pr is None: continue
        A[rk], A[pr] = A[pr], A[rk]; inv = pow(A[rk][col], p - 2, p); A[rk] = [(v * inv) % p for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][col]: f = A[i][col]; A[i] = [(A[i][j] - f * A[rk][j]) % p for j in range(n)]
        rk += 1
    return rk
codims = {}
for nb, r in ((64, 30), (128, 62), (256, 126)):
    p_ = 40961; g_ = next(pow(h, (p_ - 1) // nb, p_) for h in range(2, 100) if pow(pow(h, (p_ - 1) // nb, p_), nb // 2, p_) != 1); eta_ = [pow(g_, i, p_) for i in range(nb)]
    for fam in ("real1", "real2", "mirror", "anti1"):
        W = []
        for Y in _sample_family(nb, r, fam, 300 if fam == 'mirror' else 900):
            V = [1]
            for y in Y: V = [((V[u - 1] if u > 0 else 0) * (p_ - eta_[y]) + (V[u] if u < len(V) else 0)) % p_ for u in range(len(V) + 1)]
            W.append(V)
        codims[(nb, fam)] = r + 1 - _rank(W, r + 1, p_)
    assert (codims[(nb, "real1")], codims[(nb, "real2")], codims[(nb, "mirror")], codims[(nb, "anti1")]) == (2, 4, r // 2, 1), (nb, codims)
    print(f"(E'') base conductor {nb}, r = {r}: locator-span codimensions real1 {codims[(nb, 'real1')]}, real12 {codims[(nb, 'real2')]}, mirror {codims[(nb, 'mirror')]} = r/2, anti-periodic {codims[(nb, 'anti1')]} (300-900 sampled members each) -> by the forced-word proposition the varying-certificate words are P_eps alone / G_0..G_3 / all reciprocal words / none [T]")

# real1's codimension 2, proved: the three-flipped-orbit sub-span S_r + (1+Z^6) S_{r-6} + Z^2 S_{r-6} + Z^4 S_{r-6} has dimension exactly r-1 (exact over Q)
from fractions import Fraction
def _selfrec(deg, r):
    B = []
    for j in range(deg // 2 + 1):
        v = [0] * (r + 1); v[j] += 1
        if deg - j != j: v[deg - j] += 1
        B.append(v)
    return B
def _rankQ(rows):
    A = [list(map(Fraction, v)) for v in rows]; rk = 0; n = len(A[0])
    for col in range(n):
        pr = next((i for i in range(rk, len(A)) if A[i][col] != 0), None)
        if pr is None: continue
        A[rk], A[pr] = A[pr], A[rk]; piv = A[rk][col]; A[rk] = [x / piv for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][col] != 0: f = A[i][col]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk
for r in (14, 30, 62):
    s6 = _selfrec(r - 6, r); sh = lambda B, k: [[0] * k + v[:len(v) - k] for v in B]
    sub = _selfrec(r, r) + [[a + b for a, b in zip(u, v)] for u, v in zip(s6, sh(s6, 6))] + sh(s6, 2) + sh(s6, 4)
    assert _rankQ(sub) == r - 1, (r, _rankQ(sub))
    s12 = _selfrec(r - 12, r); sub12 = _selfrec(r, r) + [[a + b for a, b in zip(u, v)] for u, v in zip(s12, sh(s12, 12))] + sh(s12, 4) + sh(s12, 8)
    assert _rankQ(sub12) == r - 4, (r, _rankQ(sub12))
print("(E'') real1's codimension 2 is a theorem (n_b >= 32): S_r + (1+Z^6)S_{r-6} + Z^2 S_{r-6} + Z^4 S_{r-6} has dimension exactly r-1 for r = 14, 30, 62 (exact over Q), the |B| = 3 flipped-orbit members supply it; the real12 analogue reaches r-4, one short of its verified codimension 4 [P]/[T]")
print("(E'') quoted (scratch pencil_census.c): the defect-class pencil <G_0,G_2> at (32,14,5) over all C(32,13) sets: 780 pierced, 30 certificates (100 with G_2 alone silent) vs the family's 35 bases / 29 certificates; base rung 5 at r = 2 mod 4 over the 45-bit prime: (64,18) 1342 certificates (two-periodic sub-family 1365), (64,22) 2953 (3003), (64,26) 4959 (5005) [T]")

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
