#!/usr/bin/env python3
"""ca_transfer_probe.py -- test the list->MCA (correlated-agreement) transfer in a
COVERED (in-phase) cell, exhaustively, in the style of the F97 certified instances.

Question (ledger-propagation dependency): the security-bit deltas of
notes/deployed_field_design_and_ledger.md rest on the transfer
    (norm-per-rung THM: list = Lambda0, pure condensate)  ==>  MCA at delta*.
The corpus bridge (lines_above_johnson.md Thm B3) reduces MCA to TWO inputs:
  (a) the list challenge at radius delta (+t/n)   -- the norm-per-rung THM gives this,
  (b) the CLUSTER COUNT N_t of the moving line    -- a LINE object, NOT a fixed-word list.
680 poses list and MCA as INDEPENDENT (sec 6.5). This probe measures, at a
past-Johnson in-phase cell, whether the classified (condensate) list forces a small
MCA bad-fraction -- i.e. whether covering the fixed-word list also covers the line.

Cell: C = RS[F_p, mu_16, k=5], m=8 (agreement threshold), delta=1/2, w=m-k=3.
  rho=5/16=0.3125, Johnson delta_J=1-sqrt(rho)=0.441 -> delta=0.5 is PAST JOHNSON.
  d0=4, B=4, condensate Lambda0=C(4,2)=6. Norm-per-rung threshold ~2^13.3 -> p>=10337.
  IN-PHASE prime  p=10337 (theorem applies: list must be pure condensate).
  CONTROL  prime  p=97    (below threshold: gas alive, theorem does NOT apply).

Method (exact, no sampling): every codeword close to some line point g_gamma=f1+gamma*f2
has agreement >= m > k, so it is interpolate(g_gamma | T) for some k-subset T. As gamma
varies, interpolate(g_gamma|T) = a_T + gamma*b_T is a LINE INSIDE THE CODE. Enumerate all
C(16,k) such candidate code-lines; each is close only at a sparse set of gamma (the
"extra-match" challenges) unless it is persistent (close at all gamma). Aggregate per
gamma, dedupe codewords, and for each close codeword's agreement set S test whether the
LINE is (S,delta)-close (f2|_S degree<k). gamma is MCA-bad iff some close codeword's S
fails that. Reports p(L), max list size, MCA bad-fraction, cluster count N_t.
"""

from itertools import combinations
from math import comb, log2
import random

random.seed(20260722)


def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def inv(a, p):
    return egcd(a % p, p)[1] % p


def mu_n(n, p):
    """order-n multiplicative subgroup of F_p^*, as a list of n elements."""
    assert (p - 1) % n == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if pow(h, n, p) == 1 and all(pow(h, n // q, p) != 1 for q in _primefactors(n)):
            return [pow(h, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def _primefactors(n):
    fs, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d); n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return fs


def lagrange_all(dom, T_idx, vals_on_T, p):
    """Given a k-subset (indices into dom) and the target values on it, return the
    degree-<k codeword's values at ALL points of dom (length n tuple)."""
    xs = [dom[i] for i in T_idx]
    ys = [vals_on_T[i] for i in T_idx]
    out = []
    for y in dom:
        acc = 0
        for j, xj in enumerate(xs):
            num = ys[j]
            den = 1
            for l, xl in enumerate(xs):
                if l == j:
                    continue
                num = (num * (y - xl)) % p
                den = (den * (xj - xl)) % p
            acc = (acc + num * inv(den, p)) % p
        out.append(acc % p)
    return tuple(out)


def is_deg_lt_k_on_S(dom, S_idx, f, k, p):
    """Does f restricted to S (indices) lie on a degree-<k polynomial?"""
    S = list(S_idx)
    if len(S) <= k:
        return True
    base = S[:k]
    c = lagrange_all(dom, base, f, p)
    return all(c[i] == f[i] for i in S)


def probe_line(dom, k, m, p, f1, f2):
    n = len(dom)
    w = m - k
    # enumerate candidate code-lines a_T + gamma b_T from each k-subset T
    from collections import defaultdict
    # per-gamma: dict gamma -> set of codeword value-tuples (close), with their agreement S
    close_at = defaultdict(dict)   # gamma -> {codeword_tuple: agreement_set frozenset}
    persistent_codewords = []      # (a_vals, b_vals): close at all gamma
    cluster_words = set()          # distinct codewords appearing sporadically (N_t support)

    def agreement_set(cvals, gamma):
        return frozenset(x for x in range(n)
                         if cvals[x] == (f1[x] + gamma * f2[x]) % p)

    for T in combinations(range(n), k):
        a = lagrange_all(dom, T, f1, p)         # codeword interpolating f1 on T
        b = lagrange_all(dom, T, f2, p)         # codeword interpolating f2 on T
        # for x not in T: A_x = a[x]-f1[x], B_x = b[x]-f2[x]; match at gamma=-A/B (B!=0),
        # all gamma (B==0,A==0), never (B==0,A!=0).
        persistent = k
        gxs = []
        for x in range(n):
            if x in T:
                continue
            Ax = (a[x] - f1[x]) % p
            Bx = (b[x] - f2[x]) % p
            if Bx == 0:
                if Ax == 0:
                    persistent += 1
            else:
                gxs.append(((-Ax) * inv(Bx, p)) % p)
        if persistent >= m:
            persistent_codewords.append((a, b))
            continue
        need = m - persistent
        if need <= 0:
            need = 1
        # count multiplicity of each candidate gamma among gxs
        from collections import Counter
        cnt = Counter(gxs)
        for gamma, c_ in cnt.items():
            if c_ >= need:
                cvals = tuple((a[x] + gamma * b[x]) % p for x in range(n))
                S = agreement_set(cvals, gamma)
                if len(S) >= m:
                    close_at[gamma][cvals] = S
                    cluster_words.add(cvals)

    # persistent code-lines are close at ALL gamma; they are collinear witnesses.
    # A persistent (a,b) has agreement set on which f1=a and f2=b (codewords) ->
    # the LINE is (S,delta)-close there -> MCA-GOOD by construction (verify).
    persistent_good = True
    for (a, b) in persistent_codewords:
        S = frozenset(x for x in range(n)
                      if a[x] == f1[x] and b[x] == f2[x])
        if len(S) >= m:
            if not (is_deg_lt_k_on_S(dom, S, f2, k, p)):
                persistent_good = False

    # MCA scan over gamma with sporadic close codewords
    bad = 0
    good_nonempty = 0
    listsizes = []
    gammas_with_close = set(close_at.keys())
    # persistent codewords make EVERY gamma have a nonempty list; account for that
    n_persistent = len(persistent_codewords)
    for gamma in range(p):
        words = dict(close_at.get(gamma, {}))
        # add persistent codewords' membership at this gamma
        for (a, b) in persistent_codewords:
            cvals = tuple((a[x] + gamma * b[x]) % p for x in range(n))
            S = frozenset(x for x in range(n)
                          if cvals[x] == (f1[x] + gamma * f2[x]) % p)
            if len(S) >= m:
                words[cvals] = S
        if not words:
            continue
        good_nonempty += 1
        listsizes.append(len(words))
        # gamma is MCA-bad iff some close codeword's agreement set S is NOT line-shared
        gamma_bad = False
        for cvals, S in words.items():
            if not is_deg_lt_k_on_S(dom, S, f2, k, p):
                gamma_bad = True
                break
        if gamma_bad:
            bad += 1

    return {
        "p_L": good_nonempty / p,
        "max_list": max(listsizes) if listsizes else 0,
        "mca_bad": bad,
        "mca_bad_frac": bad / p,
        "cluster_N": len(cluster_words),
        "n_persistent": n_persistent,
        "persistent_good": persistent_good,
    }


def make_lines(dom, k, m, p):
    """A battery of line types (f1, f2)."""
    n = len(dom)
    lines = {}
    # random f1, random f2 (both far from code, generic)
    lines["random"] = ([random.randrange(p) for _ in range(n)],
                       [random.randrange(p) for _ in range(n)])
    # scalar line f2 = s*f1 (degenerate; Lemma B2 says eps<=1/q)
    f1 = [random.randrange(p) for _ in range(n)]
    s = random.randrange(1, p)
    lines["scalar"] = (f1[:], [(s * v) % p for v in f1])
    # condensate/antipodal line: f2 supported on an antipodal-symmetric error over a
    # mu_{d0}-coset structure (the folding fibre / condensate the THM classifies)
    d0 = 1
    while d0 <= (m - k):
        d0 *= 2
    f1c = [random.randrange(p) for _ in range(n)]
    f2c = [0] * n
    # plant a coset-structured (antipodal) generator: value depends only on x^{n/2}=+-1 class
    half = n // 2
    for x in range(n):
        f2c[x] = 1 if x < half else (p - 1)     # antipodal-odd pattern
    lines["condensate"] = (f1c, f2c)
    # FRI-style fold line: f1 = even part, f2 = odd part of a committed word with an
    # antipodal-symmetric planted error (the persistent/condensate sector of Thm 2)
    r = [random.randrange(p) for _ in range(n)]
    fe = [(r[x] + r[(x + half) % n]) % p for x in range(n)]
    fo = [(r[x] - r[(x + half) % n]) % p for x in range(n)]
    lines["fri_fold"] = (fe, fo)

    # --- near-code stress lines: f1,f2 = codeword + weight-w error, so p(L)>0 and
    #     the close-list at each gamma is nontrivial (this is where MCA can fail) ---
    def rand_codeword():
        T = list(range(k))
        vals = [random.randrange(p) for _ in range(n)]
        return lagrange_all(dom, T, vals, p)

    def plant_error(cw, supp):
        v = list(cw)
        for x in supp:
            v[x] = (v[x] + random.randrange(1, p)) % p
        return v

    wgt = m - k + 1  # error weight just past unique-decoding coordination
    u1, u2 = rand_codeword(), rand_codeword()
    supp1 = random.sample(range(n), (n - m))
    supp2 = random.sample(range(n), (n - m))
    lines["nearcode_rand"] = (plant_error(u1, supp1), plant_error(u2, supp2))

    # adversarial condensate line: errors planted on mu_{d0}-coset structure (antipodal),
    # the SAME structure the norm-per-rung THM classifies -> the worst case if any
    cos = [x for x in range(n) if (x % d0) in (0, 1)]  # coset-aligned support
    esupp = cos[:(n - m)] if len(cos) >= (n - m) else cos + random.sample(
        [x for x in range(n) if x not in cos], (n - m) - len(cos))
    lines["nearcode_coset"] = (plant_error(u1, esupp), plant_error(u2, esupp))

    # the 680 MCA lower-bound template (lines 1440-1460 of 680.txt): f2 supported on a
    # set D, f1 chosen to make many gamma agree with 0 on complementary sets
    D = random.sample(range(n), m)
    f1t = [0] * n
    f2t = [0] * n
    for x in D:
        f2t[x] = 1
        f1t[x] = (- (dom[x]) ) % p  # so that at gamma=dom[x], f1+gamma f2 vanishes at x-ish
    lines["adv_680"] = (f1t, f2t)
    return lines


def run_cell(p, tag, k=5, m=8, n=16):
    print("=" * 74)
    from math import log2
    rho = k / n
    dJ = 1 - rho ** 0.5
    delta = (n - m) / n
    w = m - k
    d0 = 1
    while d0 <= w:
        d0 *= 2
    B = n // d0
    lam0 = comb(B, B // 2)
    thresh = (1 / (2 * (w / n))) * (1 + log2(min(2 * m, n)))
    inphase = log2(p) > thresh
    print(f"CELL {tag}: n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} "
          f"Johnson dJ={dJ:.3f} -> {'PAST JOHNSON' if delta>dJ else 'below/at Johnson'}")
    print(f"  p={p} (log2 p={log2(p):.2f}); norm-per-rung threshold={thresh:.1f} bits "
          f"-> {'IN-PHASE (THM applies: list=Lambda0)' if inphase else 'OUT (gas alive)'}"
          f"; condensate Lambda0=C({B},{B//2})={lam0}")
    dom = mu_n(n, p)
    lines = make_lines(dom, k, m, p)
    print(f"  {'line':<12}{'p(L)':>7}{'maxList':>9}{'MCAbad':>8}{'bad/p':>10}"
          f"{'clusterN':>10}{'#persist':>9}{'persOK':>8}")
    for name, (f1, f2) in lines.items():
        r = probe_line(dom, k, m, p, f1, f2)
        print(f"  {name:<12}{r['p_L']:>7.3f}{r['max_list']:>9}{r['mca_bad']:>8}"
              f"{r['mca_bad_frac']:>10.5f}{r['cluster_N']:>10}{r['n_persistent']:>9}"
              f"{str(r['persistent_good']):>8}")
    print()


if __name__ == "__main__":
    # IN-PHASE: theorem applies, list must be pure condensate (Lambda0=6)
    run_cell(10337, "IN-PHASE")
    # CONTROL: below threshold, gas alive, theorem does not apply
    run_cell(97, "CONTROL(gas alive)")
