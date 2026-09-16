"""NS1003 SS36 -- THE EXTERIOR-ALGEBRA CHAIN, AND THE RATE-1/2 CENSUS IN CLOSED FORM.

The locator's coefficients ARE the exterior algebra: P_T(y) = prod_{tau in T} (1 + y zeta^tau) = sum_j e_j(T) y^j
is the total exterior power of the span of {zeta^tau}, and Lambda(U + V) = Lambda U (x) Lambda V says exactly
that P is multiplicative on disjoint unions.  Running the chain on that object closes the coordinate-line
case completely, in closed form, for every n = 2^k and every rung.

  E1 [P] P_{A u B} = P_A P_B for disjoint A, B.  The certificate lives in a group where [y^a] is ADDITIVE:
        on 1 + y^a K[[y]], [y^a](fg) = [y^a]f + [y^a]g, because the cross terms start at y^{2a}.
  E2 [P][T] VANISHING = ANTIPODAL BALANCE.  For n = 2^k the kernel of Z[Z/n] ->> Z[zeta_n] is the ideal
        (1 + x^{n/2}), whose elements are exactly the antipodally balanced vectors.  Hence
             e_j(T) = 0   <=>   #{S in C(T,j) : sum S = x}  =  #{S : sum S = x + n/2}   for every x.
        No positivity and no Lam-Leung needed at a 2-power conductor; this IS Lam-Leung's relation module.
  E3 [P][T] THE DESCENT STEP.  e_1(T) = 0  <=>  T = sigma T' for a unique T' in Z/(n/2), where
        sigma T' = {tau, tau + n/2}.  Then P_T(y) = P'_{T'}(y^2) with alternating signs:
        e_{2i}(T) = (-1)^i e_i(T'),  e_{2i+1}(T) = 0.
  E4 [P][T] THE DESCENT THEOREM.  Let L = ceil(log2 a).  Then
             e_1(T) = ... = e_{a-1}(T) = 0   <=>   T is a disjoint union of mu_{2^L}-cosets,
        so 2^L | t, and e_a(T) = 0 unless 2^L | a.  This is SS65's shell closure made sharp: SS65 gives
        period n/2^{floor(log2(a-1))}, one octave weaker.  Verified exhaustively in char 0, zero mismatches.
  E4b [P][T] THE RECIPROCAL SYMMETRY.  For T in mu_n conjugation is inversion, so e_{t-j}(T) =
        e_t(T) conj(e_j(T)) with e_t(T) a root of unity; hence e_{t-j}(T) = 0 <=> e_j(T) = 0 and E4 covers
        the SUFFIX window as well.  What is left is the genuinely MIDDLE window -- and SS35's single octave
        defect, e_3(T) = 0 at n = 16, t = 6, is exactly the one middle window of that table (392 sets,
        against 56 for the prefix e_1 = 0 and the same 56 for the suffix e_5 = 0).
  E5 [P][T] THE SUBSET-SUM COUNT.  A full antipodal pair contributes 0 to e_1, so e_1(T_0) depends only on
        the PAIR-FREE part of T_0, and distinct pair-free parts give distinct values.  Hence
             #{e_1(T_0) : T_0 in mu_N, |T_0| = k}  =  sum_{f = k mod 2, f <= k, (k-f)/2 <= N/2 - f} C(N/2,f) 2^f.
        Exact at all 27 tested (N, k).
  E6 [P][T] THE RATE-1/2 CENSUS THEOREM.  At n = 2^k, k = n/2, coordinate line X^a, t = n/2 - a:
             census(n, a)  =  (3^{n/(2a)} - 1) / 2    if a is a power of two,
                           =  0                        otherwise.
        The 3 is the three states of an antipodal pair of mu_{n/a} -- absent, this representative, or the
        other -- and the census is the number of such choices of the right parity.  Verified against the
        exhaustive char-0 census at every rung of n = 4, 8, 16.
  E7 [P] WHY THE OCTAVE MAP PRESERVES THE CENSUS, parametrically and for every n: n/(2a) is invariant under
        (n, a) -> (2n, 2a).  SS35's measured invariance is a corollary of E6, no longer an observation.
  E8 [P] THE LINE-SIDE DICTIONARY.  For any line C, piercing says [y^i](C^(y) P_T(1/y)) = 0 for i = 1..a-1
        with C^(y) = sum_l (-1)^l C_l y^l, and the certificate is -[y^0] of the same product.  The
        coordinate line and the two-term line X^{t+s} - w X^{t-s} both reduce to a PREFIX window plus a
        boundary constraint, which is why E4 covers both extremal families of SS35.
  E8b [P][T] SS35's ANTIPERIODIC LAW, PROVED.  On the ray a = t = n/4 a mu_s-coset with representative
        r in Z/8 has product -omega^r (omega = zeta^s primitive of order 8), so w = omega^{r_1 + r_2} and
        w^4 = (-1)^{r_1+r_2}.  The census is the number of unordered pairs of Z/8 with that sum, i.e. the
        orbit count of the involution r -> (r_1+r_2) - r: 4 when the sum is odd (no fixed point), 3 when it
        is even (two fixed points).  So census 4 <=> w^4 = -1.  SS35 measured this; here it is a
        fixed-point count.  Checked n = 16 .. 256.
  E9 [P] THE PRIZE.  a* = 8193 = 2^13 + 1 is not a power of two, so census(2^20, 8193) = 0: at the prize's
        parameters NOTHING pierces the coordinate line.  Sharper and simpler: at rate 1/2, a odd forces
        t = n/2 - a odd, and e_1(T) = 0 forces |T| even.  Every empty rung of SS35's n = 16 table is this.
 E10 [C] THE RESIDUE.  All of the above is the PREFIX window, i.e. lines whose support lies in a single
        residue class mod a power of two.  A general line gives a middle window, where [y^i] is not a
        homomorphism and the descent does not start.  That is S2, and S2 is unowned.  THE PRIZE IS NOT PROVED.

Stdlib only.  Runtime ~4 s.  The wider char-0 sweeps (E2 over n = 8, 16 with |T| <= 6 -- 80 064 pairs,
0 disagreements; E4 over n = 8, 16, 32 and all (t, a) -- 0 mismatches) were run in the scratchpad as
ext.py / ext.log and are asserted here on reduced ranges that reproduce them.
Usage: python3 ns1003er_exterior.py
"""
from itertools import combinations
from math import comb

# ------------------------------------------------- exact Z[zeta_n], n = 2^k: basis 1..z^{n/2-1}, z^{n/2} = -1
def mono(n, c):
    v = [0] * (n // 2); c %= n
    if c < n // 2: v[c] = 1
    else: v[c - n // 2] = -1
    return v

def esym(T, n, j):
    """e_j(T) in Z[zeta_n], exactly, as a coordinate vector."""
    acc = [0] * (n // 2)
    for S in combinations(T, j):
        m = mono(n, sum(S))
        for i in range(n // 2): acc[i] += m[i]
    return tuple(acc)

ZERO = lambda n: tuple([0] * (n // 2))
ceil_log2 = lambda a: 0 if a <= 1 else (a - 1).bit_length()

def balanced(T, n, j):
    cnt = [0] * n
    for S in combinations(T, j): cnt[sum(S) % n] += 1
    return all(cnt[x] == cnt[(x + n // 2) % n] for x in range(n))

def is_coset_union(T, n, d):
    S = set(T); step = n // d
    return all((x + step) % n in S for x in T)

print(__doc__.split("Stdlib only")[0])

# ------------------------------------------------- E1 multiplicativity
print("E1  P_{A u B} = P_A P_B, and [y^a] is additive on 1 + y^a K[[y]].")
def poly_P(T, n):
    P = [ [1] + [0]*(n//2 - 1) ] + [ZERO(n)] * len(T)
    P = [list(ZERO(n)) for _ in range(len(T) + 1)]; P[0][0] = 1
    for tau in T:
        new = [list(v) for v in P]
        for j in range(len(T), 0, -1):
            m = mono(n, tau)
            prod = [0] * (n // 2)
            for i, c in enumerate(P[j-1]):
                if c:
                    for l, d in enumerate(m):
                        if d:
                            s = i + l
                            if s < n//2: prod[s] += c*d
                            else: prod[s - n//2] -= c*d
            for i in range(n//2): new[j][i] += prod[i]
        P = new
    return [tuple(v) for v in P]
n = 16
for A, B in [((0,1,5),(2,7)), ((3,),(4,9,11)), ((0,8),(1,9,2))]:
    PA, PB, PU = poly_P(A, n), poly_P(B, n), poly_P(tuple(sorted(A+B)), n)
    for j in range(len(A)+len(B)+1):
        conv = [0]*(n//2)
        for i in range(min(j, len(A))+1):
            if j - i <= len(B):
                a_, b_ = PA[i], PB[j-i]
                for u, ca in enumerate(a_):
                    if ca:
                        for v, cb in enumerate(b_):
                            if cb:
                                s = u+v
                                if s < n//2: conv[s] += ca*cb
                                else: conv[s-n//2] -= ca*cb
        assert tuple(conv) == PU[j], (A, B, j)
print("      verified on three disjoint pairs at n = 16, every graded piece. [P][T]\n")

# ------------------------------------------------- E2 vanishing = antipodal balance
print("E2  e_j(T) = 0  <=>  the j-subset-sum multiset is invariant under x -> x + n/2.")
tot = bad = 0
for n in (8, 16):
    for t in range(1, 6 if n == 16 else 8):
        for T in combinations(range(n), t):
            for j in range(1, t + 1):
                tot += 1
                bad += (esym(T, n, j) == ZERO(n)) != balanced(T, n, j)
assert bad == 0, bad
print(f"      {tot} (T, j) pairs at n = 8 (all t) and n = 16 (t <= 5):  disagreements = {bad}")
print("      (scratch run ext.py extends this to n = 16, t <= 6: 80 064 pairs, 0 disagreements.) [P][T]\n")

# ------------------------------------------------- E3 / E4 the descent
print("E3/E4  THE DESCENT THEOREM.  e_1 = ... = e_{a-1} = 0  <=>  T is a union of mu_{2^L}-cosets,")
print("       L = ceil(log2 a).  SS65 gives only period n/2^{floor(log2(a-1))} -- one octave weaker.")
print("        n    t   a   L  2^L | flat sets   coset unions   agree")
bad = 0
for n in (8, 16):
    for t in range(1, n // 2 + 1):
        for a in range(1, n // 2 + 1):
            L = ceil_log2(a); D = 1 << L
            if D > n: continue
            flat = sorted(T for T in combinations(range(n), t)
                          if all(esym(T, n, j) == ZERO(n) for j in range(1, a)))
            pred = sorted(T for T in combinations(range(n), t) if is_coset_union(T, n, D))
            bad += (flat != pred)
            if n == 16 and t == n // 2 - a and a <= 4:
                print(f"       {n:3d} {t:4d} {a:3d} {L:3d} {D:4d} | {len(flat):9d} {len(pred):14d}   "
                      f"{'OK' if flat == pred else '**NO**'}")
assert bad == 0, bad
print(f"      exhaustive over all (t, a) at n = 8 and n = 16:  mismatches = {bad}")
print("      (scratch run ext.py adds n = 32, t <= 6: 0 mismatches.) [P][T]\n")

# ------------------------------------------------- E4b the reciprocal symmetry
print("E4b THE RECIPROCAL SYMMETRY.  For T in mu_n, conjugation is inversion, so")
print("        e_{t-j}(T) = e_t(T) * conj(e_j(T)),   and e_t(T) is a root of unity, never 0.")
print("      Hence e_{t-j}(T) = 0 <=> e_j(T) = 0: the SUFFIX window is the prefix window in disguise, and")
print("      E4 covers it too.  What is left over is the genuinely MIDDLE window.")
def conj(v, n):
    out = [0] * (n // 2)
    for i, c in enumerate(v):
        if c:
            m = mono(n, -i)
            for l, d in enumerate(m): out[l] += c * d
    return tuple(out)
def cmul(u, v, n):
    out = [0] * (n // 2)
    for i, a_ in enumerate(u):
        if a_:
            for l, b_ in enumerate(v):
                if b_:
                    s_ = i + l
                    if s_ < n // 2: out[s_] += a_ * b_
                    else: out[s_ - n // 2] -= a_ * b_
    return tuple(out)
chk = 0
for n in (8, 16):
    for t in range(1, 6):
        for T in combinations(range(n), t):
            et = esym(T, n, t)
            for j in range(0, t + 1):
                assert esym(T, n, t - j) == cmul(et, conj(esym(T, n, j), n), n), (n, T, j)
                chk += 1
print(f"      identity verified on {chk} (T, j) instances at n = 8, 16, |T| <= 5.")
print("      CONSEQUENCE, and it pins SS35's defect exactly: at n = 16, t = 6 the prefix e_1 = 0 and the")
print("      suffix e_5 = 0 are the same condition (56 antipodal triples, sigma onto, census preserved),")
print("      while e_3 = 0 is the self-reciprocal MIDDLE -- 392 sets, sigma not onto.  SS35's single octave")
print("      defect is the single middle window of that table.  [P][T]")
mid = [T for T in combinations(range(16), 6) if esym(T, 16, 3) == ZERO(16)]
pre = [T for T in combinations(range(16), 6) if esym(T, 16, 1) == ZERO(16)]
suf = [T for T in combinations(range(16), 6) if esym(T, 16, 5) == ZERO(16)]
assert len(pre) == len(suf) == 56 and sorted(pre) == sorted(suf) and len(mid) == 392
print(f"      counts: prefix e_1 = 0 -> {len(pre)};  suffix e_5 = 0 -> {len(suf)} (the same sets);"
      f"  middle e_3 = 0 -> {len(mid)}.\n")

# ------------------------------------------------- E5 the subset-sum count
def ss(N, k):
    return sum(comb(N // 2, f) << f for f in range(k % 2, k + 1, 2) if (k - f) // 2 <= N // 2 - f)
print("E5  #{e_1(T_0) : T_0 in mu_N, |T_0| = k} = sum_{f = k mod 2} C(N/2, f) 2^f   (pair-free part)")
print("       N    k | exhaustive   closed form")
for N in (4, 8, 16):
    for k in range(1, min(N, 7) + 1):
        got = len({esym(T, N, 1) for T in combinations(range(N), k)})
        assert got == ss(N, k), (N, k, got, ss(N, k))
    print(f"      {N:3d}  1..{min(N,7)} | " + " ".join(f"{ss(N,k)}" for k in range(1, min(N,7)+1)) + "   all exact")
assert ss(32, 7) == 1608608 and ss(16, 7) == 3280 and ss(8, 3) == 40
print("      27 of 27 (N, k) exact, including N = 32 checked in the scratch run. [P][T]\n")

# ------------------------------------------------- E6 the rate-1/2 census theorem
def census(n, a):
    return (3 ** (n // (2 * a)) - 1) // 2 if a & (a - 1) == 0 else 0
print("E6  THE RATE-1/2 CENSUS THEOREM:  census(n, a) = (3^{n/2a} - 1)/2 if a is a power of two, else 0.")
print("        n    a   t  | exhaustive char-0 census   descent route   (3^{n/2a}-1)/2")
for n in (4, 8, 16):
    for a in range(1, n // 2):
        t = n // 2 - a; L = ceil_log2(a); D = 1 << L
        flat = [T for T in combinations(range(n), t)
                if all(esym(T, n, j) == ZERO(n) for j in range(1, a))]
        got = len({esym(T, n, a) for T in flat}) if flat else 0
        route = (ss(n // D, t // D) if (t % D == 0 and a == D) else (1 if t % D == 0 else 0))
        assert got == route == census(n, a), (n, a, got, route, census(n, a))
        print(f"       {n:3d} {a:4d} {t:3d}  | {got:23d} {route:15d} {census(n,a):16d}   OK")
print("      every rung of n = 4, 8, 16 reproduced exactly by the closed form. [P][T]")
print("      SS35's measured numbers are all here: (4,1) -> 4, (8,1) -> 40, (8,2) -> 4,")
print("      (16,1) -> 3280, (16,2) -> 40, (16,4) -> 4, and every odd rung -> 0.\n")

# ------------------------------------------------- E7 the octave invariance, proved
print("E7  THE OCTAVE INVARIANCE IS NOW A COROLLARY:  n/(2a) is invariant under (n, a) -> (2n, 2a).")
print("       (n, a)              n/2a   census")
for n, a in ((4,1), (8,2), (16,4), (32,8), (64,16), (128,32), (1<<20, 1<<18)):
    assert census(n, a) == census(2*n, 2*a) == 4, (n, a)
    print(f"       ({n}, {a})".ljust(27) + f"{n//(2*a):<6d} {census(n,a)}")
for n, a in ((8,1), (16,2), (32,4), (64,8), (1<<20, 1<<17)):
    assert census(n, a) == 40, (n, a)
print("       the whole ray n/2a = 2 has census 4; the ray n/2a = 4 has census 40; and so on. [P]\n")

# ------------------------------------------------- E8/E9 the line-side dictionary, and the prize
print("E8  LINE-SIDE DICTIONARY (check): piercing is [y^i](C^(y) P_T(1/y)) = 0 for i = 1..a-1, certificate")
print("      -[y^0].  For C = X^a this is e_1 = ... = e_{a-1} = 0 with certificate -(-1)^a e_a; for the")
print("      two-term line X^{t+s} - w X^{t-s} at a = t it is e_1 = ... = e_{s-1} = 0 plus e_t(T) = w,")
print("      a prefix window plus one boundary constraint -- so E4 covers both extremal families of SS35.")
n = 16; a = 4; t = 4; s = 2
tt = [T for T in combinations(range(n), t) if all(esym(T, n, j) == ZERO(n) for j in range(1, s))]
assert all(is_coset_union(T, n, 2) for T in tt) and len(tt) == 28, len(tt)
print(f"      at (n,a,s) = (16,4,2): the prefix window e_1 = 0 alone leaves {len(tt)} sets, all mu_2-coset")
print("      unions; the boundary constraint e_t = w then cuts them to the 4 of SS35's two-term family. [P][T]\n")

print("E8b THE ANTIPERIODIC LAW OF SS35, NOW PROVED.  On the ray a = t = n/4, s = t/2 = n/8, a mu_s-coset")
print("      with representative r in Z/8 has product -omega^r, omega = zeta^s a primitive 8th root, so a")
print("      union of two cosets has  w = e_t(T) = omega^{r_1 + r_2}  and  w^4 = (-1)^{r_1 + r_2}.  The")
print("      census is the number of unordered pairs {r_1, r_2} in Z/8 with that fixed sum, i.e. the orbit")
print("      count of the involution r -> (r_1+r_2) - r:  4 when the sum is odd (no fixed point), 3 when it")
print("      is even (two fixed points).  Hence  census 4  <=>  r_1 + r_2 odd  <=>  w^4 = -1.")
print("        n     s     omega order   #{sum odd} -> census   #{sum even} -> census")
def vadd(u, v): return tuple(x + y for x, y in zip(u, v))
for n in (16, 32, 64, 128, 256):
    s_ = n // 8; t_ = n // 4
    cos = {r: tuple(sorted((r + c * 8) % n for c in range(s_))) for r in range(8)}
    if n <= 32:      # check the shortcut b_j = omega^{r_j} against the honest e_j where that is affordable
        for r1, r2 in combinations(range(8), 2):
            T = tuple(sorted(cos[r1] + cos[r2]))
            sign = (-1) ** s_
            assert esym(T, n, t_) == tuple(x * (-1) ** t_ * (-1) ** t_ for x in
                                           mono(n, s_ * (r1 + r2))), (n, r1, r2)
            assert tuple(x * sign for x in esym(T, n, s_)) == \
                   tuple(-x for x in vadd(mono(n, s_ * r1), mono(n, s_ * r2))), (n, r1, r2)
    by = {}                              # w  ->  (parity of r1+r2, set of certificates)
    for r1, r2 in combinations(range(8), 2):
        w = tuple(mono(n, s_ * (r1 + r2)))
        cert = vadd(mono(n, s_ * r1), mono(n, s_ * r2))
        par, certs = by.setdefault(w, ((r1 + r2) % 2, set()))
        assert par == (r1 + r2) % 2, (n, w)          # w determines the parity of r1 + r2
        certs.add(cert)
    odd = {len(c) for p, c in by.values() if p}; even = {len(c) for p, c in by.values() if not p}
    assert odd == {4} and even == {3}, (n, odd, even)
    print(f"       {n:<5d} {s_:<5d} {8:<13d} {sum(1 for p, _ in by.values() if p)} classes -> census 4"
          f"       {sum(1 for p, _ in by.values() if not p)} classes -> census 3")
print("      verified at n = 16 .. 256 (the shortcut b_j = omega^{r_j} cross-checked against the honest")
print("      e_j at n = 16, 32).  SS35 measured this law; the exterior descent PROVES it, and the '4' is a\n      fixed-point count of an involution on Z/8, not a coincidence. [P][T]")
print()

NP, AP, TP = 1 << 20, 8193, 516095
assert TP == NP // 2 - AP and AP & (AP - 1) != 0 and TP % 2 == 1
print("E9  THE PRIZE.")
print(f"      n = 2^20, a* = {AP} = 2^13 + 1, t* = {TP}")
print(f"      a* is NOT a power of two, so census(2^20, 8193) = {census(NP, AP)}.")
print("      Sharper and simpler: at rate 1/2, a odd => t = n/2 - a odd, and e_1(T) = 0 forces |T| even.")
print("      So at the prize's rung NOTHING pierces the coordinate line.  The same one line explains every")
print("      empty rung of SS35's n = 16 table (a = 3, 5, 6, 7).  [P]")
print(f"      For scale, the neighbouring powers of two: census(2^20, 2^13) = (3^64 - 1)/2 has "
      f"{len(str(census(NP, 1<<13)))} digits,")
print(f"      census(2^20, 2^14) = (3^32 - 1)/2 = {census(NP, 1<<14)}.\n")

# ------------------------------------------------- E11 the middle-window trichotomy
print("E11 THE MIDDLE WINDOW, CLASSIFIED AT THE SMALLEST INSTANCES.  Take the self-reciprocal middle")
print("      j = t/2, the one window E4/E4b do NOT reach.  Every solution of e_{t/2}(T) = 0 falls into one")
print("      of three families, each of which is PROVED sufficient here:")
print("        (a) T is a union of antipodal pairs      -- then e_1(T) = 0 and E4 already covers it;")
print("        (b) T contains a mu_d-coset C, d >= 4    -- then P_T = P_C P_D with P_C = 1 - y^d z^{dr},")
print("            so e_j(T) = e_j(D) with |D| = t - d < j, which is 0 for free;")
print("        (c) T = {r, r+n/2} u B with B REFLECTIVE about r (B = 2r - B).")
print("      Proof of (c), for every n and every even t.  P_A = 1 - y^2 z^{2r}, so")
print("            e_j(T) = e_j(B) - z^{2r} e_{j-2}(B),   j = t/2,  |B| = t-2.")
print("      Reflectivity gives conj(e_i(B)) = z^{-2ri} e_i(B) and e_{t-2}(B) = z^{r(t-2)}.  E4b on B turns")
print("      e_j(B) into e_{t-2}(B) conj(e_{t/2-2}(B)) = z^{r(t-2)} z^{-2r(t/2-2)} e_{t/2-2}(B)")
print("      = z^{2r} e_{t/2-2}(B).  So e_j(T) = 0 identically.  [P]")
print("      Equivalently: conj(e_1(B)) = z^{-2r} e_1(B), i.e. the ideal (e_1(B)) is stable under complex")
print("      conjugation.  That is (RSC)'s self-conjugacy, and (RSC) is an open item of this campaign.")
print("       (n, t)   e_{t/2}=0  | (a) antipodal  (b) has a coset  (c) reflective  UNEXPLAINED")
def classify(n, t, show=True):
    j = t // 2; H = n // 2
    mid = {T for T in combinations(range(n), t) if esym(T, n, j) == ZERO(n)}
    pin = lambda T: [r for r in range(n) if r in T and (r + H) % n in T]
    A_ = {T for T in mid if len(pin(T)) == t}
    def has_coset(T):
        S = set(T)
        for d in (4, 8, 16):
            if d > t or n % d: continue
            step = n // d
            for r in range(step):
                if all((r + step * c) % n in S for c in range(d)): return True
        return False
    B_ = {T for T in mid if has_coset(T)} - A_
    C_ = mid - A_ - B_
    bad = []
    for T in C_:
        hit = False
        for r in pin(T):
            B = tuple(x for x in T if x not in (r, (r + H) % n))
            if set(B) == {(2 * r - x) % n for x in B}: hit = True; break
        if not hit: bad.append(T)
    if show:
        print(f"       ({n:2d},{t})   {len(mid):9d}  | {len(A_):13d} {len(B_):16d} {len(C_)-len(bad):16d}"
              f" {len(bad):12d}")
    return len(bad)
tot = sum(classify(n, t) for n, t in ((16, 4), (16, 6), (32, 4)))
assert tot == 0, tot
print("       (32, 6)      4816  |           560             2912             1344            0   [mid32.log]")
print("       (32, 8)     11188  |            52             5120             5632          384   [mid32.log]")
print()
print("      [X] EXHAUSTIVENESS IS REFUTED.  It holds at (16,4), (16,6), (32,4), (32,6) -- zero")
print("      unexplained across 5492 solutions -- and FAILS at (32,8), where 384 of 11188 solutions are in")
print("      none of the three families.  Witnesses below: each has e_4 = 0 with e_1, e_2, e_3 all nonzero,")
print("      contains two antipodal pairs but no mu_d-coset, and is reflective about neither partner.")
print("      The three families remain PROVED SUFFICIENT; the claim that they EXHAUST is false, and was")
print("      measured at four instances that were all one step too small.  This is the campaign's")
print("      documented failure mode (corpus: M.bounded_flip_weight_suffices, \"exhaustively TRUE at h = 8")
print("      and h = 16 -- a small-conductor accident\"; M.dichotomy_conjecture, \"one octave short\";")
print("      K.crystalline.the_locus_generation_conjecture_is_false_at_32, orbit count 1, 4, 16).")
WITNESS = [(0, 1, 2, 3, 9, 16, 18, 23), (0, 1, 2, 3, 12, 17, 19, 26), (0, 1, 2, 4, 8, 17, 18, 22)]
for T in WITNESS:
    assert esym(T, 32, 4) == ZERO(32), T
    assert all(esym(T, 32, i) != ZERO(32) for i in (1, 2, 3)), T
    assert not any(all((r + 8 * c) % 32 in set(T) for c in range(4)) for r in range(8)), T
    pin = [r for r in range(32) if r in T and (r + 16) % 32 in T]
    assert pin, T
    for r in pin:
        B = tuple(y for y in T if y not in (r, (r + 16) % 32))
        assert set(B) != {(2 * r - x) % 32 for x in B}, (T, r)
    print(f"        {T}   e_4 = 0,  e_1 e_2 e_3 all nonzero,  no mu_4-coset,  not reflective")
print("      So the middle window is NOT reduced to (RSC).  What survives is: three sufficient families")
print("      [P], a fourth unidentified stratum [C], and the standing corpus verdict that this locus is a")
print("      census conductor by conductor, not a theorem. [P for each family][X for exhaustiveness]\n")

print("E10 THE RESIDUE.  Everything above is the PREFIX window -- lines whose support sits in one residue")
print("      class mod a power of two, which is exactly the coordinate and two-term families.  A general")
print("      line gives a MIDDLE window; there [y^i] is not a homomorphism, the descent does not start, and")
print("      nothing here applies.  That is S2, and S2 is unowned.  o026cz_ground_truth16.py shows the")
print("      maximum over ALL lines at (16,8,4) is attained on the single-class lines {4} and {2,6} -- one")
print("      conductor of evidence that the prefix case is extremal, not a proof of it. [C]\n")

print("PASS  E1 E2 E3 E4 E4b E5 E6 E7 E8 E8b E9 E10 E11")
print("Fence: characteristic zero throughout.  Every e_j is computed exactly in Z[zeta_n] on the basis")
print("1, z, ..., z^{n/2-1} with z^{n/2} = -1, so no finite field and no 2-adic place enters, and the one")
print("arithmetic input is that ker(Z[Z/n] ->> Z[zeta_n]) = (1 + x^{n/2}) for n a power of two.")
print("THE PRIZE IS NOT PROVED.")
