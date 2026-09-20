r"""O026dg -- GROUND TRUTH AT TWO CONDUCTORS, THE LEADING-EXPONENT CROSSING, AND TWO RETRACTIONS  [P + T + X].

Lane G, rounds 19-21 (G31-G33).  Everything here is regenerated from ns1011's exact engine or from closed
forms; nothing depends on G28's lost family code.  Runtime ~30 s (two engine runs at n=16 and n=32).

 (G31) [X] "e_3(T) != 0 survives T_m = empty for m > 1" is FALSE, refuted at the smallest conductor:
       n=8, m=2, T={0,1,4,5}.  Mechanism, two proved one-liners, for a full mu_d-coset C = {xi : xi^d = c}:
           prod_{x in C}(1 + zeta^x t) = 1 - (-1)^d c t^d
       so for d >= 4 there is no t^1,t^2,t^3 term and e_3(C u B) = e_3(B) exactly (cosets are STRIPPABLE);
       for d = 2 it is 1 - c t^2, even in t, so a union of antipodal pairs kills EVERY odd e_k.
       T_1 = empty => T_2 = empty, so relaxing m admits the antipodally closed sets -- precisely what the
       theorem exists to exclude.  Z-safety(3)'s hypothesis is not the m=1 case of a tower; it IS the condition.
       The exact criterion is the campaign's own vanishing-sum principle: e_3(T) = 0 iff the multiset of
       triple-sums of T is antipodally balanced mod n.  At n=16 only 1.41% of sets vanish while the hypothesis
       class is 9.8%, so the conclusion is far more general than the hypothesis -- but not via a tower.

 (G32) GROUND TRUTH, regenerated here from ns1011's engine, and what it retracts:
       (16,8,3)  -> #Bad = 26   = 16 layer one + 10 twists   (138 certificates)   [n'=8,  m'=3]
       (32,16,3) -> #Bad = 6271 = 2030 layer one + 4241 twists (55310 certs)      [n'=16, m'=7]
       classified by the G30 criterion: layer one <=> T_2 = T u {hole} antipodally closed.  So G30 item 3's
       characterisation is VALIDATED at two conductors, independent of any family reconstruction.
       [X] G30 item 4's census N = [t^{m'}](1+2t)^h is WITHDRAWN: N(8,3) = 32 exceeds both K(8,3) = 16 and the
           ground truth 10, and non-clique twists are a subset of twists so N <= K is forced.  The (1+2t)^h
           specialisation dropped the 1/4 prefactor and the parity corrections K carries.  G30 items 1-3 and
           the item-5 verdict survive (a smaller N only makes the non-clique side more negligible).
       [X] G28 item 5's closed form K over-counts against ground truth and its GROWTH RATE is wrong:
           twists/C_1 grows x1.78 per octave, K/C_1 grows x4.19.  K(8,3)=16 vs 10; K(16,7)=15968 vs 4241.
           Item 3's "reproduces Lane C's exact counts to the unit" is false FOR THE CLOSED FORM (16 is the
           layer-one count, which K coincidentally equals).  Item 3's ground-truth numbers are correct.
       [X] G28 item 8's refutation of a* = 8193 is therefore not supported: extrapolating ground truth at its
           own rate gives ~4.8 C_1 at n'=128, UNDER the 13.28 C_1 budget and beside the chain note's banked
           pi-pencil 3.97 C_1.  TWO-POINT FIT, arithmetic not evidence -- G28 item 0's own lesson applies.
           The G29 rate table's "OVER at rho=1/2" is withdrawn with it.

 (G33) THE LEADING-EXPONENT CROSSING (the answer point without any census of families).
       log2 C_1(n') = n' H(p_eff) - Theta(log n'), p_eff = (k'-2)/(n'-1) -- NOT H(rho); the '-2' is a large
       relative shift at small rho.  The exponent DOUBLES per octave (measured x2.28, 2.13, 2.07, 2.04, 2.02)
       while the budget A = log2(eps*|F|) = 126.86 is CONSTANT.  A doubling sequence crosses a constant ONCE:
           n'* = largest power of 2 with log2 C_1(n') <= A;   a* = n/n'* + 1.
       rho=1/2 : n'*=128, margin 3.73 bits (= the notes' 13.28 C_1), a*=8193
       rho=1/4 : n'*=128, margin 30.28 bits, a*=8193
       rho=1/8 : n'*=128, margin 66.43 bits, a*=8193
       rho=1/16: n'*=256, margin 51.81 bits, a*=4097   [C] NEW, absent from PRIZE_GRAPH; open on the
                 leading-term input at that rate, not on arithmetic (n'=512 gives 160.95 > A, checked here).
       ROBUSTNESS: a correction with F(2n') = c F(n') contributes log2 F = Theta(log n') bits (~2.26 for
       c=1.78 over three octaves); moving the crossing needs a factor 2 in the LEADING exponent, ~123 bits at
       n'=128.  So no family with a uniformly bounded per-octave factor can move a*.  Hypotheses (H-unif)
       uniform factor and (H-few) boundedly many families are load-bearing and must be stated.
       G28's (5/4)^h = 2^{0.16 n'} was a LEADING-TERM type error, which is why it appeared to move a* an octave.
       ONLY rho = 1/2 IS TIGHT.  The other three rows have 30-66 bits of slack at the crossing octave.

 (G33b) [X] THE PROFILE DP IS A DEAD END -- recorded so it is not rebuilt.  The octave profile count is exact,
       a product over octaves (verified against brute force, n=8: 18 profiles/256 sets; n=16: 87/65536; zero
       mismatches):
           N(n; q_0..q_{s-1}) = prod_s binom( n/2^{s+1} - t_{s+1}, q_s ) 2^{q_s},  t_{s+1} = sum_{r>s} 2^{r-s-1} q_r
       and the overfull condition is exactly linear in the partial sums Delta_s = sum_{r<s} 2^r q_r:
           overfull at octave s  <=>  Delta_{s+1} - 2 Delta_s + d >= D      (= section 10.4's defect mass ~> D)
       But it cannot give (INT): the never-overfull branch is ALREADY a theorem (10.4: T = Delta u P periodic),
       and overfull-by-profile is necessary-not-sufficient, of order binom(n,t) >> C_1.  What makes overfull
       rare is the algebraic WINDOW realisation, invisible to any profile count.  Also recorded: set-census
       enumeration dies at n = 32 (2^32); everything above n = 16 must be formula or engine.

 (G33c) [D] THE CHAIN SIMPLIFIES: (INT) and (L2b-hi) are ONE statement.  (L2b-hi) "no line exceeds ~C_1 times a
       bounded factor" is the safety half O026 §123 states as open and §124 names (S1).  (INT) "interference is
       subleading" is section 10.4's "interference needs an overfull octave".  Both say: A LONG GAP FORCES
       PERIODICITY UP TO FEW DEFECTS -- which is (O2Z) verbatim (§117: an (a-1)-gap in E_T E_D forces T u D
       periodic of order >= 2^{ceil(log2 a)-1} up to a census-free defect).  Given (O2Z), every pierced set lies
       in the periodic-plus-defect class whose census is C_1 (§116, closed), so (L2b-hi) follows; and the defect
       being census-free makes the interference subleading, so (INT) follows.  ONE open node, and it is (O2Z).
       PROPOSED ROUTE, mechanism not census: section 11.3 already holds both halves of an uncertainty principle
       -- "flat spectrum = periodicity" (a clique is an orthogonal basis of the M-window, so t' cliques give
       G = M t' I, a plateau) and "defects are the eigenvalues off the plateau, at most |Delta| of them".  A
       vanishing a-window makes the form singular, so the plateau must be cancelled by off-plateau eigenvalues,
       each O(M).  That is Donoho-Stark/Tao shaped: one cannot make a flat spectrum singular with few defects.
       This replaces two census statements by one spectral one and is the direction this lane now takes.

Run: python3 experiments/o026dg_ground_truth_and_crossing.py   (~30 s; needs gcc for the ns1011 engine)"""
import sys, os
from math import comb, log2
from itertools import combinations
from collections import defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))

# ---------------- (G31) the refutation and its mechanism ----------------

def e3(T, n):
    d = n // 2; e = [[0]*d for _ in range(4)]; e[0][0] = 1
    for x in T:
        q, r = divmod(x, d); s = -1 if q & 1 else 1
        for k in (3, 2, 1):
            for i, c in enumerate(e[k-1]):
                if not c: continue
                j = i + r; sg = s
                if j >= d: j -= d; sg = -sg
                e[k][j] += sg * c
    return e[3]

def fold(S, n):
    h = n // 2
    return frozenset(x % h for x in S if (x + h) % n in S), h

def Tm_empty(S, n, m):
    for _ in range(m):
        S, n = fold(S, n)
        if not S: return True
    return not S

def G31():
    assert not any(e3((0,1,4,5), 8)) and Tm_empty(frozenset((0,1,4,5)), 8, 2), \
        "(G31) T={0,1,4,5} at n=8 has T_2 empty and e_3 = 0"
    # every counterexample at n=8,16 for m>=2, and the vanishing locus vs the hypothesis class
    for n, want_van, want_hyp in ((8, 27, 48), (16, 919, 6432)):
        van = hyp = tot = 0
        for size in range(3, n+1):
            for T in combinations(range(n), size):
                tot += 1
                if not any(e3(T, n)): van += 1
                if Tm_empty(frozenset(T), n, 1): hyp += 1
        assert van == want_van and hyp == want_hyp, (n, van, hyp)
        print(f"  (G31) n={n:2d}: e_3=0 for {van:4d}/{tot} ({100*van/tot:.2f}%); hypothesis class T_1=empty "
              f"{hyp:4d} ({100*hyp/tot:.1f}%)")
    # the coset mechanism, symbolically: prod over a full mu_d-coset has only 1 and t^d
    for n, d in ((16, 4), (16, 8), (32, 4)):
        step = n // d
        C = tuple(range(0, n, step))
        co = e3(C, n)
        assert not any(co), f"(G31) e_3 of a full mu_{d}-coset vanishes (no t^3 term)"
    print("  (G31) coset mechanism: e_3 of a full mu_d-coset is 0 for d >= 4 -- cosets are strippable")

# ---------------- (G32) ground truth from ns1011 ----------------

def ground_truth(n, N, a, M, q=1179649):
    import ns1011_squeezed_window as ns
    mp = n//M - N//M - 1; g = ns.order_n_elt(n, q); Dp = mp + 1
    fW = [ns.add(x, ns.mulmono(n, y, mp)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    line = ns.exact_line(n, N, M, [0], ns.EV(n, M, Dp, 1), fW)
    res, certs = ns.run(n, N, a, q, [ns.reduce_line(line, g, q)], dump=True, g=g)
    closed = lambda S: all((x + n//2) % n in S for x in S)
    gl = defaultdict(list)
    for mask, gm in certs[0]:
        gl[gm].append(frozenset(i for i in range(n) if mask >> i & 1))
    l1 = sum(1 for Ts in gl.values() if any(closed(T | {0}) for T in Ts))
    return res[0][0], res[0][1], l1, len(gl) - l1

def G32():
    for (n, N, a, M), want in (((16, 8, 3, 2), (26, 138, 16, 10)), ((32, 16, 3, 2), (6271, 55310, 2030, 4241))):
        got = ground_truth(n, N, a, M)
        assert got == want, (n, N, a, got, want)
        print(f"  (G32) ({n},{N},{a}): #Bad={got[0]} = {got[2]} layer one + {got[3]} twists, {got[1]} certs -- OK")
    # the withdrawal: N(8,3) = 32 exceeds K(8,3) = 16 and ground truth 10
    from o026de_symmetry_induction import K
    N83 = comb(4, 3) * 2**3
    assert N83 == 32 > float(K(8, 3)) == 16 > 10, "(G32) [X] G30 item 4: N > K > ground truth"
    assert abs(float(K(16, 7)) - 15968) < 1, "(G32) [X] K(16,7) = 15968 against ground truth 4241"
    r8, r16 = 10/comb(7, 2), 4241/comb(15, 6)
    k8, k16 = 16/comb(7, 2), 15968/comb(15, 6)
    print(f"  (G32) [X] growth of twists/C_1 = x{r16/r8:.2f}/octave vs K/C_1 = x{k16/k8:.2f}/octave "
          f"-- the formula's RATE is wrong")

# ---------------- (G33) the crossing, and the profile count ----------------

def H(p): return 0.0 if p in (0, 1) else -p*log2(p) - (1-p)*log2(1-p)

def G33(A=126.86, n=2**20):
    prev = None
    for j in range(5, 10):
        L = log2(comb(2**j - 1, 2**(j-1) - 2))
        if prev: assert 2.0 < L/prev < 2.3, "(G33) the census exponent doubles per octave"
        prev = L
    want = {0.5: (128, 8193), 0.25: (128, 8193), 0.125: (128, 8193), 0.0625: (256, 4097)}
    for rho, (wn, wa) in want.items():
        best = None
        for j in range(3, 12):
            np_ = 2**j; kp = int(rho*np_)
            if kp < 2 or np_ - kp - 1 < 1: continue
            L = log2(comb(np_ - 1, kp - 2))
            if L <= A: best = (np_, L)
        np_, L = best
        assert (np_, n//np_ + 1) == (wn, wa), (rho, np_, wn)
        print(f"  (G33) rho={rho:<7} n'*={np_:4d}  log2C_1={L:7.2f}  margin={A-L:6.2f} bits  a*={n//np_+1}")
    assert log2(comb(511, 30)) > A, "(G33) n'=512 at rho=1/16 overshoots: 160.95 > A"

def profile(S, n):
    q = []
    while S:
        if n == 1: q.append(len(S)); break
        h = n // 2
        P = {x % h for x in S if (x + h) % n in S}
        q.append(len([x for x in S if (x + h) % n not in S])); S = frozenset(P); n = h
    while q and q[-1] == 0: q.pop()
    return tuple(q)

def N_profile(n, q):
    tot = 1
    for s in range(len(q)):
        m = n // 2**(s+1)
        t_next = sum(q[r] * 2**(r-s-1) for r in range(s+1, len(q)))
        avail = (m - t_next) if m > 0 else (1 - t_next)
        if avail < q[s] or avail < 0: return 0
        tot *= comb(avail, q[s]) * (2**q[s] if m > 0 else 1)
    return tot

def G33b():
    from collections import Counter
    for n in (8, 16):
        brute = Counter()
        for size in range(n+1):
            for S in combinations(range(n), size): brute[profile(frozenset(S), n)] += 1
        assert all(N_profile(n, p) == brute[p] for p in brute) and sum(brute.values()) == 2**n
        print(f"  (G33b) n={n:2d}: {len(brute):3d} profiles, 2^{n} sets, profile formula exact -- "
              f"but necessary-not-sufficient, so NOT a route to (INT)")

if __name__ == "__main__":
    G31(); G32(); G33(); G33b()
    print("\n  One open node, and it is (O2Z): a long gap forces periodicity up to few defects.")
    print("  Proposed route is spectral (11.3: flat spectrum = periodicity; defects = off-plateau eigenvalues),")
    print("  not a census of families.  THE PRIZE IS NOT PROVED.")
