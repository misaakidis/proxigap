#!/usr/bin/env python3
r"""O026dl -- THE IDENTITY BEHIND THE NON-PERIODIC CERTIFICATES OF THE STRUCTURED LINE: antipodal block times a mirror
residual about the ANTIPODE OF THE FOLDED POINT, with an odd number of mirror pairs and the pinned horizon -- an exact
set equality on eight lines   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 52.  Runtime ~2 min.

Setting (sections 48-51): rung 3, M = 2, one hole r, folded point x = zeta^{e'} (e' = e odd), twist zeta^{m'}, m' = n/4 - 1.
S := T u {r} (multiset when r in T), P = locator of S = E(z^2) F(z) with E the antipodal block (pairs {s, s+n/2}, with
multiplicity) and F the residual, deg F = 2p.

 (a) [P] THE MIRROR IDENTITY.  If the residual is a union of p pairs {s, zeta^c/s} (i.e. i + j = c mod n), then each pair
     factor q(z) = z^2 - (s + zeta^c/s) z + zeta^c satisfies z^2 q(zeta^c/z) = zeta^c q(z), hence
         F_{2p-k} = zeta^{c(k-p)} F_k        (k = 0..2p).
 (b) [P] THE THREE ROW CONDITIONS FOLLOW, for c = e' + n/2 (the antipode of the folded point) and p odd:
     - hidden phase 0:  F_e(x) = sum_i F_{2i} x^i pairs i with p-i into F_{2i} x^i (1 + zeta^{(c-e')(2i-p)}) = F_{2i} x^i (1 + (-1)^p)
       = 0 iff p odd;  E(x) != 0 since x is not a square in mu_n, so A(x) = E(x) F_e(x) = 0;
     - the pin P_0 = -zeta^{m'}:  F_0 = zeta^{cp}, so E_0 = zeta^{m' + n/2 - cp}, i.e. omega(S) = m' + n/2  (section 48.2);
     - end-proportionality of the top phase B = E F_o:  B_{m'-1} = F_{2p-1} = zeta^{c(1-p)} F_1 and B_0 = E_0 F_1, and
       zeta^{c(1-p)} = zeta^{e'-m'} zeta^{m'+n/2-cp}  <=>  c - e' = n/2: automatic.
     The block is transparent (a common factor of both phases, E(x) != 0) except through E_0, i.e. through the horizon.
     gamma = -B(x)/B_0 = -zeta^{cp - m' - n/2} E(x) F_o(x) / F_1.
 (c) [T] SET EQUALITY.  On every line tested, {S : S contains r, S = A u R canonical (A the maximal antipodal block), R
     mirror-symmetric about c = e' + n/2 with |R|/2 odd, omega(S) = m' + n/2}  ==  {S of non-periodic certificates (|R| >= 6)},
     as sets (hole not in T):
         (32,16,3): hole 0, e = 1,3,5,7 -> 5992, 3048, 3292, 3048 ; hole 1, e = 1 -> 5992 ;   (16,8,3): hole 0, e = 1 -> 12, e = 3 -> 0 ; hole 5, e = 5 -> 0.
     With multiplicity (hole inside T) the identity F_{2p-k} = zeta^{c(k-p)} F_k holds on all 6520 non-periodic certificates
     of the (32,16,3) main line, and gamma equals the formula of (b) on every one.
 (d) [T] Inventory of the main line by (antipodal pairs, p): twist gammas (0,7) 421, (2,5) 2212, (4,3) 2617 (+412 with the
     hole inside T); the mirror family of section 40.3 (p = 7, and p = 5 with a mirror-symmetric block) is the part of this
     family whose block happens to be mirror-symmetric; the 1322 "non-mirror" certificates of 48.3 are p = 3 with a
     non-symmetric block of four antipodal pairs.  The residual's centre of gravity (F_1 = 0, W = 0) never vanishes here.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul, polydiv, ev

def canon(S, n):
    h = n // 2; A = frozenset(s for s in S if (s + h) % n in S); return A, frozenset(S) - A

def family(n, N, a, r, c, pin):
    h = n // 2; npairs = (N - a + 1) // 2
    pairs_c = list({frozenset({i, (c - i) % n}) for i in range(n)}); anti = [frozenset({b, b + h}) for b in range(h)]
    fam = set()
    for p in range(3, npairs + 1, 2):
        for ch in itertools.combinations(pairs_c, p):
            R = frozenset().union(*ch)
            if any((s + h) % n in R for s in R): continue
            for blk in itertools.combinations([A for A in anti if not (A & R)], npairs - p):
                S = R.union(*blk)
                if r in S and sum(S) % n == pin: fam.add(S)
    return fam

if __name__ == "__main__":
    t0 = time.time()
    want = {(32, 0, 1): 5992, (32, 0, 3): 3048, (32, 0, 5): 3292, (32, 0, 7): 3048, (32, 1, 1): 5992, (16, 0, 1): 12, (16, 0, 3): 0, (16, 5, 5): 0}
    for (n, r, e), w in want.items():
        N, a, M = n // 2, 3, 2; h = n // 2; c = (h + e) % n
        g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, [r], e); pin = (mp + h) % n
        allS = {frozenset(T | {r}) for T, gm in C if r not in T}
        nonper = {S for S in allS if len(canon(S, n)[1]) >= 6}
        fam = family(n, N, a, r, c, pin)
        assert fam == nonper and len(fam) == w, (n, r, e, len(fam), len(nonper), w)
        print(f"(c) ({n},{N},3) hole {r} e={e}: mirror centre c = e' + n/2 = {c}; family == non-periodic certificates, {w} sets  [{time.time()-t0:.0f}s]")
    # multiset identity and the gamma formula on every non-periodic certificate of the main line
    n, N, a, M, r, e = 32, 16, 3, 2, 0, 1; h = 16; c = 17
    g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, [r], e); x = pow(g, e, Q); zeta = lambda k: pow(g, k % n, Q)
    per = lambda S, m: all(((y + n // m) % n) in S for y in S)
    byg = defaultdict(list)
    for T, gm in C: byg[gm].append(T)
    twg = {gm for gm, Ts in byg.items() if not any(per(T | {r}, 2) for T in Ts)}
    inv = Counter(); checked = 0
    for T, gm in C:
        S = sorted(T) + [r]; cnt = Counter(S); E = [1]; used = Counter()
        for b in range(h):
            for _ in range(min(cnt[b], cnt[b + h])):
                E = polymul(E, [(-zeta(2 * b)) % Q, 0, 1]); used[b] += 1; used[b + h] += 1
        resid = [s for s, k in cnt.items() for _ in range(k - used[s])]
        if len(resid) <= 2: continue
        P = poly_from_roots(S, g); F = polydiv(P, E); p = len(resid) // 2
        assert p % 2 == 1 and all(F[2 * p - k] == (zeta(c * (k - p)) * F[k]) % Q for k in range(2 * p + 1)), "(c) multiset identity"
        Ey = [E[2 * i] for i in range(len(E) // 2 + 1)]; Fo = [F[2 * i + 1] for i in range(p)]
        gam = (-zeta(c * p - mp - h) * ev(Ey, x) * ev(Fo, x) * pow(F[1], Q - 2, Q)) % Q
        assert gam == gm and F[1], "(b) gamma formula"
        checked += 1
        if gm in twg and r not in T: inv[(len(E) // 2, p)] += 1
    assert checked == 6520 and inv == {(0, 7): 421, (2, 5): 2212, (4, 3): 2617}, (checked, inv)
    print(f"(b,c) main line: identity F_(2p-k) = zeta^(c(k-p)) F_k and the gamma formula hold on all {checked} non-periodic certificates; twist inventory by (antipodal pairs, p): {dict(inv)}")
    print(f"OK -- the prize is not proved  [{time.time()-t0:.0f}s]")
