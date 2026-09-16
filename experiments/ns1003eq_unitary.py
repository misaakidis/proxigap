"""NS1003 SS35 -- THE SMOOTH (UNITARY) FRAMING, THE OCTAVE MAP, AND ITS ONE DEFECT.

Piercing is a linear recurrence on the locator's coefficient sequence.  For a line C supported in [1,m],
"T pierces C at rung a" says exactly

        sum_{l=1..m} C_l V[j-l] = 0     for j = t+1 .. t+a-1,        V = prod_{tau in T} (X - z_tau),

with the hard boundary data V[j] = 0 off [0,t], V[t] = 1, V[0] != 0.  So the locator's coefficients undergo
a free homogeneous linear evolution across a WINDOW of length a-1, and the certificate is the boundary term
just below the window.  The MODES of that evolution are the reciprocal roots of C.  Everything below is what
that reading buys, at rate 1/2, checked exhaustively at the smallest conductors.

  U1 [T] exhaustive over EVERY line at the self-dual rung a = t = n/4: (4,2,1) and (8,4,2) both have max
         census 4, attained on supports {t} (coordinate) and {t-s, t+s} with s = t/2 (two-term) and nothing
         else; 80 attaining lines at n = 8, matching the 80 that o026cz_ground_truth16.py finds at n = 16.
  U2 [P][T] the two solved families, derived below and confirmed by exhaustive T-enumeration at n = 8, 16
         and on the coset families at n = 32.
  U3 [T] THE EXTREMAL SECTOR IS ANTIPERIODIC.  X^{t+s} - w X^{t-s} has census 4 iff w^4 = -1, i.e. iff its
         modes y (y^{2s} = 1/w, 2s = t = n/4) satisfy y^n = -1: roots of X^n + 1, NOT of X^n - 1.  w in mu_4
         -- modes ON the polygon -- gives only 3.  The extremum lives in the antiperiodic half-octave, the
         ring Z[X]/(X^n+1) this campaign calls the fundamental object.  o026cz's four printed census-4 lines
         at n = 16 are exactly w in {2,8,9,15} = mu_8 \ mu_4, confirming this independently.
  U4 [P][T] THE OCTAVE MAP sigma T = {tau, tau+n} is the dilation z -> z^2 and satisfies V_{sigma T}(X) =
         V_T(X^2).  Supports double ({1} -> {2} -> {4}; {1,3} -> {2,6} -> {4,12}), mu_s-cosets pull back to
         mu_{2s}-cosets, w is FIXED, the certificate is FIXED.  Checked n = 4 .. 256 and at set level 8 -> 16.
  U5 [P] WHY IT IS BOUNDED: on the ray s = n/8, so the internal group mu_{n/s} = mu_8 has order 8 for every n.
         census(w) = (8 - #{b in mu_8 : b^2 = w})/2 = 4 or 3.  A group of FIXED order -- that is the content.
  U6 [D][T] THE NEWTON BRIDGE: for m = a the window is e_1 = ... = e_{a-1} = 0, equivalently (Newton)
         p_1 = ... = p_{a-1} = 0, a gap of a-1 consecutive frequencies in 1_T-hat; the certificate is +-e_a(T).
         So the coordinate-line census counts distinct e_a on the vanishing locus of the lower e_j -- the same
         family of quantities (K1) is about, but at |T| = t, NOT the fold-injective regime: a reading, not an
         application of (K1).
  U7 [T] the full (rung, coordinate line) table at n = 16 over p = 257.  Rung 2 / X^2 is exactly the 56 =
         C(8,3) Lam-Leung antipodal triples with census 40; rung 4 / X^4 is the 4 mu_4-cosets with census 4;
         rung 3 / X^4 is 48 sets with census 4 and no coset structure; rungs 5,6,7 are EMPTY.  The field must
         be large: at p = 17 the rung-2 count is 136 and at p = 97 it is 72, both inflated by accidental
         vanishings, settling to the true 56 only once p is big enough.  p = 17 is NOT a safe witness here.
  U8 [T] THE OCTAVE MAP IS A CENSUS ISOMORPHISM IN 8 OF 9 CASES.  Exhaustive over every (a,m) at n = 8
         against its image at n = 16: sigma is injective and lands inside the pierced family every time, and
         is onto -- with the census preserved exactly -- in 8 of the 9.  ONE DEFECT: (8,1,2) -> (16,2,4),
         where 56 sets become 392 and the census 20 becomes 32.
  U9 [T][D] WHAT THE DEFECT IS.  At (16,2,4) the condition is e_3(T) = 0 for |T| = 6 in mu_16.  Antipodally
         paired sets satisfy it for free, and they are exactly the 56 sigma-images; there are 336 FURTHER
         solutions carrying no coset symmetry at all.  "e_j(T) = 0 has solutions beyond the symmetric ones"
         is precisely (K1)'s content.  THE INDUCTION'S ONLY DEFECT IS (K1).
 U10 [D] WHERE THE PRIZE SITS: a* = 8193 = 3*2731 is odd and does not divide n = 2^20, so it is not in the
         image of a -> 2a and sigma cannot be iterated down to it; a*/t* = 1/63 against the ray's 1.  And the
         one defect sits at a LOW rung, which is the prize's regime.  Nothing here reaches a*.

Derivations verified below, not assumed:
  coordinate line X^t at a = t:  the conditions are V[1] = ... = V[t-1] = 0, so V = X^t + V[0] and T is a
      mu_t-coset; there are n/t = 4 of them; cert = -c_t V[0] = c_t y^t with y^t ranging over mu_{n/t} = mu_4.
  two-term X^{t+s} - w X^{t-s}, s = t/2, at a = t:  the conditions are V[j] = 0 for j in [1,s-1] u [s+1,t-1]
      and V[0] = w, so V = f(X^s) with f(Y) = Y^2 + V[s] Y + w; T is the union of two distinct mu_s-cosets
      with b_1 b_2 = w (b_j = y_j^s in mu_{n/s} = mu_8), and cert = w V[s] = -w (b_1 + b_2).

Stdlib only.  Runtime ~4 s.  The n = 16 exhaustive-over-ALL-lines row is o026cz_ground_truth16.py (re-run
2026-09-16, p = 17, rung 4: pierced lines 114 458 257, max census 4, 80 attaining, ternary among them 2,
supports {4} and {2,6}; 270 s).
Usage: python3 ns1003eq_unitary.py
"""
from itertools import combinations, product

# ---------------------------------------------------------------- field helpers
def rou(n, p):
    """the n-th roots of unity in F_p, as powers of one primitive n-th root."""
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return [pow(g, i, p) for i in range(n)]
    raise AssertionError((n, p))

def pmul(A, B, p):
    C = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                C[i + j] = (C[i + j] + x * y) % p
    return C

def locator(T, z, p):
    V = [1]
    for tau in T:
        V = pmul(V, [(-z[tau]) % p, 1], p)
    return V

def census_of_line(C, Vs, t, a, m, p):
    """distinct certificates of the line C = (C_1..C_m) over the pierced T; None if nothing pierces."""
    certs = set()
    for V in Vs:
        cf = lambda i: V[i] if 0 <= i <= t else 0
        if any(sum(C[l - 1] * cf(t + i - l) for l in range(1, m + 1)) % p for i in range(1, a)):
            continue
        certs.add((-sum(C[l - 1] * cf(t - l) for l in range(1, m + 1))) % p)
    return certs

# ---------------------------------------------------------------- U1 exhaustive over every line
print(__doc__.split("Derivations")[0])
P = 17
print("U1  EXHAUSTIVE OVER EVERY LINE, rate 1/2, self-dual rung a = t = n/4")
print("      (n,k,a)     t   m   pierced lines   MAX CENSUS   attaining   supports")
u1 = {}
for n, a in [(4, 1), (8, 2)]:
    k = n // 2; t = n - k - a; m = n - k - 1; z = rou(n, P)
    Vs = [locator(T, z, P) for T in combinations(range(n), t)]
    tab = {}
    for C in product(range(P), repeat=m):
        c = census_of_line(C, Vs, t, a, m, P)
        if c:
            tab[C] = len(c)
    mx = max(tab.values()); att = [C for C in tab if tab[C] == mx]
    supp = sorted({tuple(l + 1 for l in range(m) if C[l]) for C in att})
    print(f"      ({n},{k},{a})".ljust(17) + f"{t}   {m}   {len(tab):<15d} {mx:<12d} {len(att):<11d} {supp}")
    u1[n] = (mx, len(att), supp)
assert u1[4] == (4, 16, [(1,)]), u1[4]
assert u1[8] == (4, 80, [(1, 3), (2,)]), u1[8]
GT16 = (4, 80, [(2, 6), (4,)])          # o026cz_ground_truth16.py, p = 17, rung 4
print("      (16,8,4)".ljust(17) + f"4   7   --              {GT16[0]:<12d} {GT16[1]:<11d} {GT16[2]}   [o026cz]")
print("    max census 4 at n = 4, 8, 16; the attaining supports are {t} and {t-s, t+s}, s = t/2. [T]\n")

# ---------------------------------------------------------------- U2 the two solved families
print("U2  THE RECURRENCE DICTIONARY -- the derived pierced families, checked by exhaustive T-enumeration")
print("      n    coordinate line X^t          two-term line X^{t+s} - w X^{t-s}")
for n, p in [(8, 17), (16, 17), (32, 97)]:
    k = n // 2; a = n // 4; t = a; s = t // 2; m = n - k - 1; z = rou(n, p)
    sub = list(combinations(range(n), t))
    if len(sub) > 300000:
        sub = None
    # coordinate line C = X^t
    C = tuple(1 if l == t else 0 for l in range(1, m + 1))
    cos_t = [tuple(sorted(j for j in range(n) if (j - r) % (n // t) == 0)) for r in range(n // t)]
    if sub is not None:
        Vs = [locator(T, z, p) for T in sub]
        got = [T for T, V in zip(sub, Vs) if not census_of_line(C, [V], t, a, m, p) is None
               and census_of_line(C, [V], t, a, m, p)]
        assert sorted(got) == sorted(cos_t), (n, len(got), len(cos_t))
        cc = len(census_of_line(C, Vs, t, a, m, p))
    else:
        cc = len(census_of_line(C, [locator(T, z, p) for T in cos_t], t, a, m, p))
    assert cc == n // t == 4, (n, cc)
    # two-term lines, one per w in mu_8
    mu8 = sorted({pow(x, n // 8, p) for x in z})
    assert len(mu8) == 8, (n, mu8)
    rep = {}
    for w in mu8:
        C2 = tuple((-w) % p if l == t - s else (1 if l == t + s else 0) for l in range(1, m + 1))
        cos_s = [tuple(sorted(j for j in range(n) if (j - r) % (n // s) == 0)) for r in range(n // s)]
        cand = [tuple(sorted(A + B)) for A, B in combinations(cos_s, 2)]
        cV = [locator(T, z, p) for T in cand]
        cert = census_of_line(C2, cV, t, a, m, p)
        if sub is not None:                      # the derivation: nothing outside the coset-pairs pierces
            allp = [T for T in sub if census_of_line(C2, [locator(T, z, p)], t, a, m, p)]
            assert set(allp) <= set(cand), (n, w, len(allp))
        rep[w] = (len(cert), pow(w, 4, p) == p - 1)
    anti = sorted(len(set()) or c for w, (c, ap) in rep.items() if ap)
    peri = sorted(c for w, (c, ap) in rep.items() if not ap)
    print(f"      {n:<4d} pierced = the {n//t} mu_{t}-cosets,   pierced = unions of two mu_{s}-cosets with b1 b2 = w,")
    print(f"           census {cc}                    census {sorted(set(anti))} (w^4=-1)  {sorted(set(peri))} (w^4=+1)")
    assert sorted(set(anti)) == [4] and sorted(set(peri)) == [3], (n, anti, peri)
print("    both derivations confirmed exhaustively at n = 8, 16 and on the coset families at n = 32. [P][T]\n")
# ---------------------------------------------------------------- U3 the extremal sector is antiperiodic
print("U3  THE EXTREMAL SECTOR IS ANTIPERIODIC:  census 4  <=>  w^4 = -1  <=>  modes y satisfy y^n = -1")
print("      (modes of X^{t+s} - w X^{t-s} are y with y^{2s} = 1/w; 2s = t = n/4, so y^n = w^{-4}.)")
for n, p in [(8, 17), (16, 17), (32, 97), (64, 257), (128, 257), (256, 257)]:
    k = n // 2; a = n // 4; t = a; s = t // 2; m = n - k - 1; z = rou(n, p)
    mu8 = sorted({pow(x, n // 8, p) for x in z}); mu4 = {pow(x, n // 4, p) for x in z}
    cos_s = [tuple(sorted(j for j in range(n) if (j - r) % (n // s) == 0)) for r in range(n // s)]
    cand = [tuple(sorted(A + B)) for A, B in combinations(cos_s, 2)]
    cV = [locator(T, z, p) for T in cand]
    row = {}
    for w in mu8:
        C2 = tuple((-w) % p if l == t - s else (1 if l == t + s else 0) for l in range(1, m + 1))
        row[w] = len(census_of_line(C2, cV, t, a, m, p))
    anti = {w: c for w, c in row.items() if pow(w, 4, p) == p - 1}
    peri = {w: c for w, c in row.items() if pow(w, 4, p) == 1}
    assert set(anti) == set(mu8) - mu4 and set(peri) == mu4, n
    assert set(anti.values()) == {4} and set(peri.values()) == {3}, (n, row)
    print(f"      n={n:<4d} |mu_8 \\ mu_4| = {len(anti)} (y^n = -1, roots of X^n+1) -> census 4 ;"
          f"  |mu_4| = {len(peri)} (y^n = +1, on the polygon) -> census 3")
GT16W = sorted({(-c) % 17 for c in (15, 8, 9, 2)})    # w = -c_2/c_6 from o026cz's printed top lines
assert GT16W == sorted({2, 8, 9, 15}), GT16W
assert all(pow(w, 4, 17) == 16 for w in GT16W), GT16W
print(f"    the four census-4 two-term lines o026cz printed at n = 16 are exactly w in {GT16W} = mu_8 \\ mu_4. [T]")
print("    The extremum is NOT on the polygon.  It lives in the antiperiodic half-octave X^n + 1. [T]\n")

# ---------------------------------------------------------------- U4 the octave map
print("U4  THE OCTAVE MAP sigma: (n,k,a,s) -> (2n,2k,2a,2s), i.e. the dilation z -> z^2 (exponents j -> j, j+n)")
print("      n     t   s   coordinate supp   two-term supp   coord census   two-term census (w^4=-1 / +1)")
prev = None
for n, p in [(4, 17), (8, 17), (16, 17), (32, 97), (64, 257), (128, 257), (256, 257)]:
    k = n // 2; a = n // 4; t = a; s = t // 2; m = n - k - 1; z = rou(n, p)
    cos_t = [tuple(sorted(j for j in range(n) if (j - r) % (n // t) == 0)) for r in range(n // t)]
    C = tuple(1 if l == t else 0 for l in range(1, m + 1))
    cc = len(census_of_line(C, [locator(T, z, p) for T in cos_t], t, a, m, p))
    if s:
        mu8 = sorted({pow(x, n // 8, p) for x in z}); mu4 = {pow(x, n // 4, p) for x in z}
        cos_s = [tuple(sorted(j for j in range(n) if (j - r) % (n // s) == 0)) for r in range(n // s)]
        cV = [locator(tuple(sorted(A + B)), z, p) for A, B in combinations(cos_s, 2)]
        ca = {len(census_of_line(tuple((-w) % p if l == t - s else (1 if l == t + s else 0)
                                       for l in range(1, m + 1)), cV, t, a, m, p)) for w in mu8 if w not in mu4}
        cp = {len(census_of_line(tuple((-w) % p if l == t - s else (1 if l == t + s else 0)
                                       for l in range(1, m + 1)), cV, t, a, m, p)) for w in mu8 if w in mu4}
        tt = f"{sorted(ca)} / {sorted(cp)}"; ts = f"{{{t-s}, {t+s}}}"
    else:
        ca = cp = set(); tt = "-- (s = t/2 not integral)"; ts = "--"
    print(f"      {n:<5d} {t:<3d} {s:<3d} {{{t}}}".ljust(38) + f"{ts:<15s} {cc:<14d} {tt}")
    assert cc == 4, (n, cc)
    if prev:
        pn, pt, ps, pcc, pca, pcp = prev
        assert t == 2 * pt and (ps == 0 or s == 2 * ps), (n, t, s, prev)   # supports double (n=4 has no s)
        assert cc == pcc and ca == (pca or ca) and cp == (pcp or cp), (n, prev)
    prev = (n, t, s, cc, ca, cp)
print("    sigma doubles both supports, preserves the pierced families, and preserves the census. [T]")
# the set-level octave map, checked explicitly on 8 -> 16 with the SAME w and the SAME certificate
p = 17; z16 = rou(16, p); g8 = pow(z16[1], 2, p); z8 = [pow(g8, i, p) for i in range(8)]
assert z8[1] == pow(z16[1], 2, p) and len(set(z8)) == 8, "g_8 = g_16^2"
ok = 0
for w in (2, 8, 9, 15):
    C8 = tuple((-w) % p if l == 1 else (1 if l == 3 else 0) for l in range(1, 4))
    C16 = tuple((-w) % p if l == 2 else (1 if l == 6 else 0) for l in range(1, 8))
    for T in combinations(range(8), 2):
        if census_of_line(C8, [locator(T, z8, p)], 2, 2, 3, p):
            Tl = tuple(sorted(list(T) + [x + 8 for x in T]))
            c8 = census_of_line(C8, [locator(T, z8, p)], 2, 2, 3, p)
            c16 = census_of_line(C16, [locator(Tl, z16, p)], 4, 4, 7, p)
            assert c16 == c8, (w, T, c8, c16)
            ok += 1
print(f"    set level: all {ok} pierced (T, w) at n = 8 lift by j -> {{j, j+8}} to pierced sets at n = 16")
print("    with the SAME w and the SAME certificate -- sigma fixes w and fixes gamma. [T]\n")

# ---------------------------------------------------------------- U5 why it is bounded
print("U5  WHY THE CENSUS IS BOUNDED:  s = n/8 on the ray, so the internal group is mu_{n/s} = mu_8 for EVERY n.")
print("      census(w) = (|mu_8| - #{b in mu_8 : b^2 = w}) / 2 = (8 - 2*[w in mu_4]) / 2")
for n, p in [(8, 17), (16, 17), (32, 97), (64, 257), (128, 257), (256, 257)]:
    z = rou(n, p); s = n // 8
    assert len({pow(x, s, p) for x in z}) == 8, n
    mu8 = sorted({pow(x, s, p) for x in z}); mu4 = {pow(x, n // 4, p) for x in z}
    for w in mu8:
        pred = (8 - 2 * (w in mu4)) // 2
        got = len({(b + w * pow(b, p - 2, p)) % p for b in mu8 if pow(b, 2, p) != w})
        assert pred == got, (n, w, pred, got)
print("      closed form verified against the pair count at n = 8, 16, 32, 64, 128, 256:  4 (w^4=-1), 3 (w in mu_4). [P][T]")
print("    A group of FIXED order 8 -- that, and nothing else, is why the octave leaves the census alone. [P]\n")
# ---------------------------------------------------------------- U6 the Newton bridge
print("U6  THE NEWTON BRIDGE.  Coordinate-line piercing X^m at rung a is the vanishing of a WINDOW of a-1")
print("      consecutive locator coefficients; for m = a that window is e_1 = ... = e_{a-1} = 0, which by")
print("      Newton's identities is p_1 = ... = p_{a-1} = 0 -- a gap of a-1 consecutive frequencies in")
print("      1_T-hat -- and the certificate is +- e_a(T).")
def esym(T, z, p):
    V = locator(T, z, p); t = len(T)
    return [(pow(-1, j) * V[t - j]) % p for j in range(t + 1)]
for n, p in [(8, 17), (16, 17)]:
    k = n // 2; a = n // 4; t = a; z = rou(n, p); bad = 0; hits = []
    for T in combinations(range(n), t):
        e = esym(T, z, p); q = [sum(pow(z[tau], j, p) for tau in T) % p for j in range(t)]
        ze = all(e[j] == 0 for j in range(1, t)); zp = all(q[j] == 0 for j in range(1, t))
        bad += (ze != zp)
        if ze: hits.append((T, e[t]))
    assert bad == 0, (n, bad)
    cos = {tuple(sorted(j for j in range(n) if (j - r) % (n // t) == 0)) for r in range(n // t)}
    assert {T for T, _ in hits} == cos and len({v for _, v in hits}) == 4, (n, len(hits))
    print(f"      n={n:<4d} a=t={t}: e-window zero <=> p-window zero on all C({n},{t}) sets (0 disagreements);"
          f"  solutions = the {len(hits)} mu_{t}-cosets; #distinct e_{t} = 4")
print("    So the coordinate-line census counts distinct e_a on the vanishing locus of e_1..e_{a-1} -- the same")
print("    family of quantities (K1) is about, but at |T| = t, not in the fold-injective regime: a reading. [D][T]\n")

# ---------------------------------------------------------------- U7 the full rung x line table
P257 = 257
print(f"U7  THE FULL (rung, coordinate line) TABLE at n = 16 over p = {P257}.  p must be big enough: the")
print("      rung-2 solution count is 136 at p=17-sized fields but settles to 56 = C(8,3), the Lam-Leung")
print("      count of antipodal triples, once p is large.  Small p manufactures accidental vanishings.")
Z16 = rou(16, P257)
LOC16 = {t: {T: locator(T, Z16, P257) for T in combinations(range(16), t)} for t in range(1, 8)}
print("       a   t   m | #pierced T   census   pierced sets are unions of mu_d-cosets, d in")
def cosetdeg(T, n):
    S = set(T)
    for d in (8, 4, 2):
        if all((x + n // d) % n in S for x in T): return d
    return 1
tab16 = {}
for a in range(1, 8):
    t = 8 - a
    for m in range(1, 8):
        C = tuple(1 if l == m else 0 for l in range(1, 8))
        hit = [T for T, V in LOC16[t].items() if census_of_line(C, [V], t, a, 7, P257)]
        if not hit: continue
        cert = census_of_line(C, [LOC16[t][T] for T in hit], t, a, 7, P257)
        tab16[(a, m)] = (len(hit), len(cert), set(hit))
        print(f"      {a:2d} {t:3d} {m:3d} | {len(hit):9d} {len(cert):8d}   {sorted({cosetdeg(T,16) for T in hit})}"
              + ("   <-- the self-dual ray a = t = n/4" if a == t else ""))
assert {(a, m): v[:2] for (a, m), v in tab16.items()} == {
    (1,1):(11440,256),(1,2):(11440,257),(1,3):(11440,257),(1,4):(11440,257),(1,5):(11440,257),
    (1,6):(11440,256),(1,7):(11440,16),(2,2):(56,40),(2,3):(16,16),(2,4):(392,32),(2,5):(16,16),
    (2,6):(56,8),(3,4):(48,4),(4,4):(4,4)}, sorted(tab16)
assert all(cosetdeg(T, 16) == 2 for T in tab16[(2,2)][2]) and len(tab16[(2,2)][2]) == 56
print("    Rung 2 line X^2: exactly the 56 = C(8,3) antipodal triples, census 40 = #distinct b1+b2+b3, b_i in mu_8.")
print("    Rung 4 line X^4: the 4 mu_4-cosets, census 4.   Rung 3 line X^4: 48 sets, census 4, NO coset structure.")
print("    Rungs 5,6,7: EMPTY -- the window overruns the leading coefficient V[t] = 1 and nothing can pierce. [T]\n")

# ---------------------------------------------------------------- U8 the octave map as a census isomorphism
print("U8  THE OCTAVE MAP AS A CENSUS ISOMORPHISM.   sigma T = {tau, tau+n : tau in T}  satisfies")
print("      V_{sigma T}(X) = V_T(X^2)  exactly, so sigma carries the instance (n, n/2, a, X^m) to")
print("      (2n, n, 2a, X^{2m}).  Exhaustive over EVERY (a, m) at n = 8 against its image at n = 16:")
g8 = pow(Z16[1], 2, P257); Z8 = [pow(g8, i, P257) for i in range(8)]
LOC8 = {t: {T: locator(T, Z8, P257) for T in combinations(range(8), t)} for t in range(1, 4)}
print("        (8,a,m) -> (16,2a,2m) | #T_8 cens_8 | #T_16 cens_16 | sigma injective, image inside | onto | census")
iso = defect = 0
for a in (1, 2, 3):
    t = 4 - a
    for m in (1, 2, 3):
        C = tuple(1 if l == m else 0 for l in range(1, 4))
        h8 = [T for T, V in LOC8[t].items() if census_of_line(C, [V], t, a, 3, P257)]
        c8 = len(census_of_line(C, [LOC8[t][T] for T in h8], t, a, 3, P257)) if h8 else 0
        n16, c16, h16 = tab16.get((2 * a, 2 * m), (0, 0, set()))
        lift = {tuple(sorted(list(T) + [x + 8 for x in T])) for T in h8}
        assert len(lift) == len(h8) and lift <= h16, (a, m)
        onto = (lift == h16)
        iso += onto; defect += not onto
        assert onto == (c8 == c16), (a, m, c8, c16, onto)
        print(f"         (8,{a},{m}) -> (16,{2*a},{2*m})  | {len(h8):4d} {c8:6d}  | {n16:5d} {c16:7d}   |"
              f"          yes (always)          | {str(onto):5s}| {'EQUAL' if c8==c16 else f'{c8} -> {c16}  DEFECT'}")
assert (iso, defect) == (8, 1), (iso, defect)
print("    sigma is injective and lands inside the pierced family in ALL 9 cases; it is ONTO, and the census")
print("    is preserved exactly, in 8 of the 9.  ONE DEFECT: (8,1,2) -> (16,2,4), 56 -> 392 sets, 20 -> 32. [T]\n")

# ---------------------------------------------------------------- U9 the defect is (K1)
print("U9  WHAT THE SINGLE DEFECT IS.  At (16,2,4) the condition is the vanishing of ONE odd-index locator")
print("      coefficient, V[3] = 0, i.e. e_3(T) = 0 for |T| = 6 in mu_16.  Antipodally paired sets satisfy it")
print("      for free (V = f(X^2) kills every odd coefficient), and those are exactly the 56 sigma-images.")
extra = tab16[(2,4)][2] - {tuple(sorted(list(T) + [x + 8 for x in T])) for T in LOC8[3]}
assert len(extra) == 336, len(extra)
assert all(cosetdeg(T, 16) == 1 for T in extra), "the extra solutions carry no coset symmetry"
for T in list(sorted(extra))[:3]:
    e = esym(T, Z16, P257)
    assert e[3] == 0 and e[1] != 0
print(f"      but there are {len(extra)} FURTHER solutions with no antipodal symmetry at all (coset degree 1),")
print("      and they are what breaks the octave.  'e_j(T) = 0 has solutions beyond the symmetric ones' is")
print("      exactly (K1)'s content.  THE INDUCTION'S ONLY DEFECT IS (K1). [T][D]\n")

# ---------------------------------------------------------------- U10 where the prize sits
NP, AP = 1 << 20, 8193
TP = NP // 2 - AP
assert TP == 516095 and AP == 3 * 2731 and NP % AP != 0, (TP, AP)
print("U10 WHERE THE PRIZE SITS.")
print(f"      n = 2^20 = {NP},  k = n/2,  a* = {AP} = 3 * 2731,  t* = {TP}")
print(f"      a*/t* = 1/{TP/AP:.1f};  the self-dual ray has a/t = 1, and the census-4 rungs at n = 16 are a = 3, 4")
print(f"      out of 7.  a* is odd-ish and does not divide n ({NP} mod {AP} = {NP % AP}), so the prize is off")
print("      every octave ray: sigma cannot be iterated down to it.  a* is odd, so it is not even in the")
print("      image of a -> 2a.  And the one defect above sits at a = 2, a LOW rung -- the prize's regime,")
print("      not the ray's.  Nothing here reaches a*. [D]\n")

print("PASS  U1 U2 U3 U4 U5 U6 U7 U8 U9 U10")
print("Fence: combinatorial/archimedean only.  Every census here is a count over mu_n inside a finite field")
print("containing mu_n (p = 17, 97, 257); no 2-adic valuation and no ramified place is used, so a failure")
print("points at the counting, not at the arithmetic.  The n = 16 exhaustive-over-ALL-lines row (max census 4,")
print("80 attaining lines, supports {4} and {2,6}) is imported from o026cz_ground_truth16.py, not recomputed.")
print("THE PRIZE IS NOT PROVED.")
