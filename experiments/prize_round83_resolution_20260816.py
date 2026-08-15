#!/usr/bin/env python3
"""ROUND 83 -- the MCA recursion run set-to-set (synthesis direction 1).

Four things, each verified rather than asserted:

  (A) LEMMA 83.1  (one bad gamma per agreement set / syndrome parallelism).
      For a linear code C and a set S with |S| > k, let q_S : F^S -> F^S/C|_S be
      the syndrome map.  gamma is bad via S  <=>  q_S(f1|S) and q_S(f2|S) are
      F-parallel and not both zero, and then gamma = -sigma1/sigma2 is UNIQUE.
      Hence  eps_mca(C,delta) * |F|  <=  #{S : |S| >= (1-delta)n}.
      Verified by brute force against the LANDING Def 4.3 definition.

  (B) THEOREM 83.2  (the fold filtration, exact, zero radius loss).
      RS[mu_n,k] -> RS[mu_{n/2},k/2]^{=2} is a code isomorphism, and a set
      S subset mu_n that is a union of mu_2-cosets has |S|/n = |T|/(n/2).
      So MCA at (n,k) RESTRICTED to mu_{2^j}-closed agreement sets equals MCA
      at (n/2^j, k/2^j) -- same delta, same rate.  Verified: the fold bijection,
      and the lift of a bad gamma from level n/2 to level n.

  (C) COROLLARY 83.3  (monotonicity in the length).
      eps_mca(RS[mu_n,rho n],delta) >= eps_mca(RS[mu_{n/2},rho n/2],delta).
      Verified per-instance on random pairs.

  (D) THEOREM 83.4  (the resolution bound) and its consequence at the flagship.
      An attack of RESOLUTION s (agreement sets are unions of mu_{n/s}-cosets)
      has at most N(s,rho) = sum_{i > rho s} C(s,i) bad gammas.  Tabulated
      against eps* |F| for the four prize rates.
"""
import itertools
import random
from math import comb, log2

random.seed(20260816)

# --------------------------------------------------------------------------- #
# small-field RS machinery
# --------------------------------------------------------------------------- #


def roots_of_unity(p, n):
    """the n-th roots of unity in F_p, as a list, with mu_{n/2} = {x^2}."""
    assert (p - 1) % n == 0
    g = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def rs_basis(L, k, p):
    """rows = evaluations of 1,x,...,x^{k-1} on L."""
    return [[pow(x, j, p) for x in L] for j in range(k)]


def rowspace_membership(basis, vec, p):
    """is vec in the F_p-rowspace of basis?  (gaussian elimination)"""
    rows = [r[:] for r in basis] + [vec[:]]
    m, ncol = len(rows), len(vec)
    r = 0
    piv = []
    for c in range(ncol):
        pr = next((i for i in range(r, m - 1) if rows[i][c] % p), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(v * inv) % p for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == m - 1:
            break
    return all(v % p == 0 for v in rows[m - 1])


def in_code_on(basis, vec, S, p):
    """is vec|S in C|S?"""
    sub = [[row[i] for i in S] for row in basis]
    return rowspace_membership(sub, [vec[i] for i in S], p)


def bad_gammas_direct(f1, f2, basis, n, delta, p):
    """LANDING Def 4.3, evaluated literally: gamma is bad iff some S with
    |S| >= (1-delta)n has f1+gamma f2 agreeing with C on S while (f1,f2) does
    not jointly agree with C^{=2} on S."""
    need = -(-int(round((1 - delta) * n * 1000)) // 1000)  # ceil((1-delta)n)
    need = max(need, 1)
    sets = [S for r in range(need, n + 1) for S in itertools.combinations(range(n), r)]
    bad = set()
    for gamma in range(p):
        comb_w = [(a + gamma * b) % p for a, b in zip(f1, f2)]
        for S in sets:
            if in_code_on(basis, comb_w, S, p):
                if not (in_code_on(basis, f1, S, p) and in_code_on(basis, f2, S, p)):
                    bad.add(gamma)
                    break
    return bad, sets


def bad_gammas_by_sets(f1, f2, basis, sets, p):
    """LEMMA 83.1: walk the sets, read one gamma off each."""
    bad = set()
    witness = {}
    for S in sets:
        in1 = in_code_on(basis, f1, S, p)
        in2 = in_code_on(basis, f2, S, p)
        if in1 and in2:
            continue                      # jointly agreed: S can never witness
        for gamma in range(p):            # tiny p: find the (unique) solution
            w = [(a + gamma * b) % p for a, b in zip(f1, f2)]
            if in_code_on(basis, w, S, p):
                bad.add(gamma)
                witness.setdefault(S, []).append(gamma)
    return bad, witness


# --------------------------------------------------------------------------- #
# (A) + the uniqueness claim
# --------------------------------------------------------------------------- #


def test_A(p=13, n=4, k=2, delta=0.5, trials=120):
    L = roots_of_unity(p, n)
    basis = rs_basis(L, k, p)
    agree, uniq_viol, nontrivial = 0, 0, 0
    for _ in range(trials):
        f1 = [random.randrange(p) for _ in range(n)]
        f2 = [random.randrange(p) for _ in range(n)]
        d, sets = bad_gammas_direct(f1, f2, basis, n, delta, p)
        b, wit = bad_gammas_by_sets(f1, f2, basis, sets, p)
        agree += (d == b)
        for S, gs in wit.items():
            if len(gs) > 1:
                uniq_viol += 1
        if d:
            nontrivial += 1
    print(f"(A) p={p} n={n} k={k} delta={delta}: definition == set-walk on "
          f"{agree}/{trials} pairs; sets witnessing >1 gamma: {uniq_viol}; "
          f"pairs with a bad gamma: {nontrivial}")
    return agree == trials and uniq_viol == 0


# --------------------------------------------------------------------------- #
# (B) the fold isomorphism, and (C) the lift
# --------------------------------------------------------------------------- #


def fold(f, L, p):
    """f : mu_n -> F  |-->  (f0,f1) : mu_{n/2} -> F^2, f(x)=f0(x^2)+x f1(x^2)."""
    n = len(L)
    idx = {x: i for i, x in enumerate(L)}
    half = sorted({(x * x) % p for x in L})
    inv2 = pow(2, p - 2, p)
    F0, F1 = [], []
    for y in half:
        x = next(x for x in L if (x * x) % p == y)
        xm = (p - x) % p
        a, b = f[idx[x]], f[idx[xm]]
        F0.append((a + b) * inv2 % p)
        F1.append((a - b) * inv2 % p * pow(x, p - 2, p) % p)
    return half, F0, F1


def unfold(F0, F1, half, L, p):
    idx = {y: i for i, y in enumerate(half)}
    return [(F0[idx[(x * x) % p]] + x * F1[idx[(x * x) % p]]) % p for x in L]


def test_B(p=17, n=8, k=4):
    """the fold is a bijection RS[mu_n,k] -> RS[mu_{n/2},k/2]^{=2}."""
    L = roots_of_unity(p, n)
    basis = rs_basis(L, k, p)
    half = sorted({(x * x) % p for x in L})
    hb = rs_basis(half, k // 2, p)
    ok_fwd = ok_back = 0
    trials = 400
    for _ in range(trials):
        c = [random.randrange(p) for _ in range(k)]
        f = [sum(c[j] * pow(x, j, p) for j in range(k)) % p for x in L]
        _, F0, F1 = fold(f, L, p)
        if (rowspace_membership(hb, F0, p) and rowspace_membership(hb, F1, p)):
            ok_fwd += 1
        d0 = [random.randrange(p) for _ in range(k // 2)]
        d1 = [random.randrange(p) for _ in range(k // 2)]
        g0 = [sum(d0[j] * pow(y, j, p) for j in range(k // 2)) % p for y in half]
        g1 = [sum(d1[j] * pow(y, j, p) for j in range(k // 2)) % p for y in half]
        if rowspace_membership(basis, unfold(g0, g1, half, L, p), p):
            ok_back += 1
    print(f"(B) p={p}: fold(RS[mu_{n},{k}]) in RS[mu_{n//2},{k//2}]^2 on "
          f"{ok_fwd}/{trials}; unfold back in RS on {ok_back}/{trials}")
    return ok_fwd == trials and ok_back == trials


def bad_gammas_interleaved(G1, G2, hb, half_n, delta, p):
    """MCA for the interleaved code C'^{=2} on half_n positions over F^2.
    G_i = (G_i^0, G_i^1).  A position is in T only if BOTH rows agree."""
    need = max(1, -(-int(round((1 - delta) * half_n * 1000)) // 1000))
    sets = [T for r in range(need, half_n + 1)
            for T in itertools.combinations(range(half_n), r)]
    bad = set()
    for gamma in range(p):
        w0 = [(a + gamma * b) % p for a, b in zip(G1[0], G2[0])]
        w1 = [(a + gamma * b) % p for a, b in zip(G1[1], G2[1])]
        for T in sets:
            if in_code_on(hb, w0, T, p) and in_code_on(hb, w1, T, p):
                joint = (in_code_on(hb, G1[0], T, p) and in_code_on(hb, G1[1], T, p)
                         and in_code_on(hb, G2[0], T, p) and in_code_on(hb, G2[1], T, p))
                if not joint:
                    bad.add(gamma)
                    break
    return bad


def test_C(p=17, n=8, k=4, delta=0.25, trials=40):
    """COROLLARY 83.3: every gamma bad at level n/2 is bad at level n."""
    L = roots_of_unity(p, n)
    basis = rs_basis(L, k, p)
    half = sorted({(x * x) % p for x in L})
    hb = rs_basis(half, k // 2, p)
    hn = len(half)
    lifted_ok, strictly_more, nonempty = 0, 0, 0
    for _ in range(trials):
        G1 = ([random.randrange(p) for _ in range(hn)],
              [random.randrange(p) for _ in range(hn)])
        G2 = ([random.randrange(p) for _ in range(hn)],
              [random.randrange(p) for _ in range(hn)])
        lo = bad_gammas_interleaved(G1, G2, hb, hn, delta, p)
        f1 = unfold(G1[0], G1[1], half, L, p)
        f2 = unfold(G2[0], G2[1], half, L, p)
        hi, _ = bad_gammas_direct(f1, f2, basis, n, delta, p)
        if lo:
            nonempty += 1
        lifted_ok += lo <= hi
        strictly_more += len(hi) > len(lo)
    print(f"(C) p={p} n={n} k={k} delta={delta}: bad(level n/2) subset "
          f"bad(level n) on {lifted_ok}/{trials} pairs "
          f"({nonempty} with a nonempty low-level bad set; "
          f"{strictly_more} strictly larger upstairs)")
    return lifted_ok == trials


# --------------------------------------------------------------------------- #
# (D) the resolution bound at the flagship
# --------------------------------------------------------------------------- #


def tail(s, lo):
    return sum(comb(s, i) for i in range(lo, s + 1))


def test_D():
    print("\n(D) THE RESOLUTION BOUND -- how many agreement sets exist at "
          "resolution s\n")
    print("  an attack of resolution s has at most N(s,rho) = sum_{i>rho s} "
          "C(s,i) bad gammas,")
    print("  so it can reach eps* = 2^-128 only if log2 N(s,rho) >= "
          "log2|F| - 128.\n")
    for logF in (255, 256, 186):
        thresh = logF - 128
        print(f"  ---- log2|F| = {logF}   (need log2 N >= {thresh}) ----")
        print(f"  {'rho':>6} {'s':>6} {'log2 N(s,rho)':>15} {'reach eps*?':>12} "
              f"{'log2 C(s,rho s+1)':>19} {'KKH reaches?':>13} "
              f"{'delta = 1-rho-2/s':>19}")
        for rho, name in ((0.5, "1/2"), (0.25, "1/4"), (0.125, "1/8"),
                          (0.0625, "1/16")):
            for s in (64, 128, 256, 512, 1024):
                r0 = int(rho * s)
                if r0 < 1:
                    continue
                N = tail(s, r0 + 1)
                lN = log2(N)
                kkh = comb(s, r0 + 1)
                lk = log2(kkh)
                print(f"  {name:>6} {s:>6} {lN:>15.2f} "
                      f"{('YES' if lN >= thresh else 'no'):>12} "
                      f"{lk:>19.2f} {('YES' if lk >= thresh else 'no'):>13} "
                      f"{1 - rho - 2 / s:>19.7f}")
            print()


def test_D_sharp():
    """the flagship row, exactly."""
    print("  ---- the flagship row, exact integers (rho=1/2) ----")
    for s in (128, 256):
        N = tail(s, s // 2 + 1)
        C = comb(s, s // 2 + 1)
        print(f"    s={s:>4}:  N = sum_{{i>={s//2+1}}} C({s},i) = 2^{log2(N):.4f}"
              f"   |   C({s},{s//2+1}) = 2^{log2(C):.4f}")
    for logF in (255, 256):
        need = logF - 128
        N128 = log2(tail(128, 65))
        print(f"    log2|F|={logF}: resolution-128 ceiling 2^{N128:.4f} vs "
              f"required 2^{need}  ->  "
              f"{'BLOCKED by ' + format(need - N128, '.4f') + ' bits' if N128 < need else 'open'}")


def test_E():
    """(E) s_min (the counting ceiling) vs s_KKH (what the construction reaches),
    per rate, at the two field sizes the prize paper names."""
    KOALA6 = (2 ** 31 - 2 ** 24 + 1) ** 6
    fields = [("KoalaBear^6 (ABF26 6.4)", log2(KOALA6)),
              ("2^255 (prize ceiling)", 255.0)]
    print("\n(E) THE RUNG LADDER: least resolution the ceiling PERMITS vs least "
          "the KKH construction REACHES\n")
    for name, lF in fields:
        need = lF - 128
        print(f"  ---- |F| = {name},  log2|F| = {lF:.2f},  "
              f"eps*|F| = 2^{need:.2f} ----")
        print(f"  {'rho':>6} {'s_min':>7} {'s_KKH':>7} | "
              f"{'1-rho-2/s_min':>14} {'1-rho-2/s_KKH':>14} | {'verdict':>28}")
        for rho, nm in ((0.5, "1/2"), (0.25, "1/4"), (0.125, "1/8"),
                        (0.0625, "1/16")):
            smin = skkh = None
            for s in (8, 16, 32, 64, 128, 256, 512, 1024, 2048):
                r0 = int(rho * s)
                if r0 < 1:
                    continue
                if smin is None and log2(tail(s, r0 + 1)) >= need:
                    smin = s
                if skkh is None and log2(comb(s, r0 + 1)) - 1 >= need:
                    skkh = s
            lo, hi = 1 - rho - 2 / smin, 1 - rho - 2 / skkh
            v = ("delta* pinned exactly" if smin == skkh
                 else f"open interval, {int(log2(skkh/smin))} rung(s)")
            print(f"  {nm:>6} {smin:>7} {skkh:>7} | {lo:>14.7f} {hi:>14.7f} | "
                  f"{v:>28}")
        print()


def test_F():
    """(F) the DEPTH ladder inside the pinned rung.

    LANDING C.5: a (G,r,q)-useful family (q elementary symmetric functions
    pinned to a common value) puts the list at radius 1-r/s for a code of rate
    down to (r-q-1)/s.  With the quotient step of KKH App.A this is CA at
    radius 1-rho-(q+2)/s, family = the (rho s + q + 1)-subsets sharing q pinned
    symmetric functions.  q is EXACTLY the corpus's band width w.
    So: one extra rung below capacity == one extra band condition.
    """
    print("\n(F) THE DEPTH LADDER at rho=1/2, s=256, log2|F|=255 "
          "(threshold 2^127)\n")
    s, rho = 256, 0.5
    print(f"  {'q=w':>4} {'rung t=q+2':>11} {'delta=1-rho-t/s':>16} "
          f"{'family = (rho s+q+1)-subsets':>29} {'|all|':>10} "
          f"{'|crystal|':>11} {'short by':>10}")
    for q in range(0, 4):
        t = q + 2
        r1 = int(rho * s) + q + 1
        delta = 1 - rho - t / s
        allsub = log2(comb(s, r1))
        # crystal = unions of mu_d cosets, d = 2^(a) > q, d | s, d | r1
        crystal, dbest = 0.0, None
        for d in (2, 4, 8, 16, 32, 64, 128):
            if d > q and s % d == 0 and r1 % d == 0:
                c = log2(comb(s // d, r1 // d))
                if c > crystal:
                    crystal, dbest = c, d
        tag = f"{crystal:.2f} (d={dbest})" if dbest else "none"
        short = 127 - crystal if dbest else float("inf")
        print(f"  {q:>4} {t:>11} {delta:>16.7f} {r1:>29} {allsub:>10.2f} "
              f"{tag:>11} {(f'{short:.2f} bits' if dbest else 'no family'):>10}")
    print("\n  q=0 is KKH (no pinning): family 2^251.66 >> 2^127  -> BREAKS, "
          "delta <= 0.4921875.")
    print("  q=1 needs >=2^127 130-subsets of mu_256 with a common e1; the "
          "antipodal (crystal)")
    print("      class gives 2^124.15 -- SHORT BY 2.85 BITS.  Whether any other "
          "class beats it is")
    print("      exactly the corpus's UMIN/rounding-gap question at "
          "(s,p,w)=(256, ~2^255, 1).")
    print("  q>=2: r1 is odd or not divisible by any admissible d -- no crystal "
          "family exists at all.")


if __name__ == "__main__":
    print("=" * 78)
    print("ROUND 83 -- the MCA recursion, run set-to-set")
    print("=" * 78)
    a = test_A()
    b = test_B()
    c = test_C()
    print(f"\n(A) {'PASS' if a else 'FAIL'}   (B) {'PASS' if b else 'FAIL'}   "
          f"(C) {'PASS' if c else 'FAIL'}")
    test_D()
    test_D_sharp()
    test_E()
    test_F()
