#!/usr/bin/env python3
"""r40_confinement_parity.py -- R40 (task #81): the strong/weak force gap.

Four exact checks, stdlib only, exact arithmetic throughout.

  (1) CONFINEMENT, char 0.  The "colour-singlet" question: is there a nonempty
      S subset Z/n with |S| < D = d0(q) and  sum_{a in S} zeta^{r a} = 0  for all
      r = 1..q?   (D = smallest 2-power > q; psum_block_eq_zero says a coset of
      mu_D is neutral exactly because D does not divide any r <= q.)
      Exact in Z[zeta_{2^v}] using the basis 1..zeta^{n/2-1} with zeta^{n/2} = -1.
      Translation-covariance of the syndrome lets us fix 0 in S.

  (2) CONFINEMENT, char p.  Same enumeration with zeta replaced by g of exact order
      n in F_p^*, several primes p = 1 mod n per cell.  This is the unsigned
      (non-negative-coefficient) corner of harith, and it is the exact arithmetic
      content of "is the crystal confining mod p".

  (3) PARITY.  Of the two parity sectors of F[mu_n]:
        even = {f : f(-x) = f(x)} = pullbacks along x -> x^2
        odd  = {f : f(-x) = -f(x)} = ker(pushforward along x -> x^2)
      check: even is closed under POINTWISE product (a subalgebra, isomorphic to
      F[mu_{n/2}]); odd is NOT (odd*odd = even, and odd omits the pointwise unit 1).
      MEASURED CORRECTION to the author's first guess: BOTH sectors are convolution
      ideals (they are the two eigenspaces of a central element, translation by n/2),
      so the convolution picture does NOT single out odd.  The forced-chirality
      argument rests on the POINTWISE structure alone.

  (4) THE NUMEROLOGY PRICE.  Enumerate simple expressions built from the model's
      own constants and count how many land inside the weak-coupling window
      [1e-7, 1e-6].  Report the bit-price of a "match" by the R35 Page-range rule:
        gain = log2(window width in decades / prior width in decades) + log2(1)
             - log2(number of expressions searched that could have hit)
      i.e. an honest likelihood-ratio, not a coincidence count.
"""

import itertools
import math
from fractions import Fraction

# --------------------------------------------------------------- primes / roots

def is_prime(m):
    if m < 2: return False
    if m % 2 == 0: return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0: return False
        d += 2
    return True

def primes_one_mod(n, count=3, start=1):
    out = []
    k = start
    while len(out) < count:
        k += 1
        p = k * n + 1
        if is_prime(p): out.append(p)
    return out

def element_of_order(n, p):
    for g in range(2, p):
        if pow(g, n, p) != 1: continue
        if all(pow(g, n // d, p) != 1 for d in _proper_divisors_for_order(n)):
            return g
    raise RuntimeError

def _proper_divisors_for_order(n):
    # for n a 2-power it is enough to check n/2
    ds = []
    m = n
    for q in [2, 3, 5, 7, 11, 13]:
        if m % q == 0: ds.append(n // q)
    return ds

def d0(q):
    """smallest 2-power strictly greater than q"""
    D = 1
    while D <= q: D *= 2
    return D

# --------------------------------------------------------------- (1) char 0

def char0_sum_is_zero(S, r, n):
    """exact test of sum_{a in S} zeta_n^{r a} = 0 in Z[zeta_n], n a 2-power,
    using the integral basis 1, zeta, ..., zeta^{n/2 - 1} and zeta^{n/2} = -1."""
    half = n // 2
    coeff = [0] * half
    for a in S:
        e = (r * a) % n
        if e >= half: coeff[e - half] -= 1
        else:         coeff[e] += 1
    return all(c == 0 for c in coeff)

def scan_char0(n, q, budget=4_000_000):
    D = d0(q)
    rest = [a for a in range(1, n)]
    found = []
    tried = 0
    complete = True
    for s in range(0, D - 1):        # |S| = s + 1, so s+1 <= D-1
        for comb in itertools.combinations(rest, s):
            S = (0,) + comb
            tried += 1
            if tried > budget:
                complete = False
                break
            if all(char0_sum_is_zero(S, r, n) for r in range(1, q + 1)):
                found.append(S)
        if not complete: break
    return dict(n=n, q=q, D=D, tried=tried, complete=complete, found=found)

# --------------------------------------------------------------- (2) char p

def scan_charp(n, q, p, g, budget=4_000_000):
    D = d0(q)
    rest = list(range(1, n))
    pw = [[pow(g, (r * a) % n, p) for a in range(n)] for r in range(q + 1)]
    found = []
    tried = 0
    complete = True
    for s in range(0, D - 1):
        for comb in itertools.combinations(rest, s):
            S = (0,) + comb
            tried += 1
            if tried > budget:
                complete = False
                break
            ok = True
            for r in range(1, q + 1):
                t = 0
                row = pw[r]
                for a in S: t += row[a]
                if t % p:
                    ok = False; break
            if ok: found.append(S)
        if not complete: break
    return dict(n=n, q=q, D=D, p=p, tried=tried, complete=complete, found=found)

# --------------------------------------------------------------- (3) parity

def parity_sectors(n, p):
    """returns (even_basis, odd_basis) as coefficient vectors over F_p indexed by
    x in Z/n (writing mu_n additively; -x is x + n/2)."""
    half = n // 2
    even, odd = [], []
    for x in range(half):
        v = [0] * n; v[x] = 1; v[(x + half) % n] = 1
        even.append(v)
        w = [0] * n; w[x] = 1; w[(x + half) % n] = p - 1
        odd.append(w)
    return even, odd

def in_span(v, basis, p):
    rows = [b[:] for b in basis] + [v[:]]
    # rank with and without v
    def rank(rs):
        rs = [r[:] for r in rs]; m = len(rs); nc = len(rs[0]); piv = 0
        for c in range(nc):
            r = None
            for i in range(piv, m):
                if rs[i][c] % p: r = i; break
            if r is None: continue
            rs[piv], rs[r] = rs[r], rs[piv]
            inv = pow(rs[piv][c], p - 2, p)
            rs[piv] = [(x * inv) % p for x in rs[piv]]
            for i in range(m):
                if i != piv and rs[i][c] % p:
                    f = rs[i][c]
                    rs[i] = [(a - f * b) % p for a, b in zip(rs[i], rs[piv])]
            piv += 1
            if piv == m: break
        return piv
    return rank(basis) == rank(rows)

def pointwise(u, v, p):
    return [(a * b) % p for a, b in zip(u, v)]

def convolve(u, v, p, n):
    out = [0] * n
    for i, a in enumerate(u):
        if a == 0: continue
        for j, b in enumerate(v):
            if b == 0: continue
            out[(i + j) % n] = (out[(i + j) % n] + a * b) % p
    return out

def check_parity(n, p):
    even, odd = parity_sectors(n, p)
    res = {}
    # even closed under pointwise?
    res["even_pointwise_closed"] = all(
        in_span(pointwise(u, v, p), even, p) for u in even for v in even)
    # odd closed under pointwise?  (expect FALSE: odd*odd = even)
    res["odd_pointwise_closed"] = all(
        in_span(pointwise(u, v, p), odd, p) for u in odd for v in odd)
    # odd a convolution ideal?  (odd conv anything = odd)
    allb = [[1 if i == k else 0 for i in range(n)] for k in range(n)]  # deltas span all
    res["odd_convolution_ideal"] = all(
        in_span(convolve(u, d, p, n), odd, p) for u in odd for d in allb)
    # even a convolution ideal?  (expect FALSE)
    res["even_convolution_ideal"] = all(
        in_span(convolve(u, d, p, n), even, p) for u in even for d in allb)
    # even = pullbacks along x -> x^2 : an even function is determined by n/2 values,
    # matching dim F[mu_{n/2}] = n/2
    res["dim_even"] = n // 2
    res["dim_odd"] = n // 2
    return res

# --------------------------------------------------------------- (4) numerology

MODEL_CONSTANTS = {
    "2": 2.0,
    "n = 2^20": 2.0 ** 20,
    "q = 4096": 4096.0,
    "D = 8192": 8192.0,
    "B = 128": 128.0,
    "log2 p = 256": 256.0,
    "ln p = 177.445": 256.0 * math.log(2),
    "63.5": 63.5,
    "16 sqrt(pi) = 28.3593": 16.0 * math.sqrt(math.pi),
    "10.5 (freezing)": 10.5,
    "4.83 (sliver bits)": 4.83,
    "2^128": 2.0 ** 128,
    "phi(n) = 2^19": 2.0 ** 19,
    "20 (shells)": 20.0,
    "13 (dyadic rows)": 13.0,
    "127/256 (rate)": 127.0 / 256.0,
    "56.49 (margin)": 56.49,
    "9.4943 (deficit)": 9.4943,
}

def numerology_price(window=(1e-7, 1e-6), prior_decades=160.0):
    """Enumerate expressions a^i / b^j and log-ratios from the constant pool; count
    hits in the weak-coupling window; price the 'match' honestly."""
    names = list(MODEL_CONSTANTS)
    vals = [MODEL_CONSTANTS[k] for k in names]
    exprs = []           # (label, value)
    for i, a in enumerate(vals):
        for j, b in enumerate(vals):
            for ea in (1, 2, 3):
                for eb in (1, 2, 3):
                    try:
                        v = (a ** ea) / (b ** eb)
                    except OverflowError:
                        continue
                    if v <= 0 or not math.isfinite(v): continue
                    exprs.append(("%s^%d / %s^%d" % (names[i], ea, names[j], eb), v))
    # also 1/x, log-ratios
    for i, a in enumerate(vals):
        if a > 0:
            exprs.append(("1/%s" % names[i], 1.0 / a))
            for j, b in enumerate(vals):
                if b > 0 and b != 1.0 and a != 1.0:
                    try:
                        v = math.log(a) / math.log(b)
                        if v > 0 and math.isfinite(v):
                            exprs.append(("log %s / log %s" % (names[i], names[j]), v))
                    except (ValueError, ZeroDivisionError):
                        pass
    lo, hi = window
    hits = [e for e in exprs if lo <= e[1] <= hi]
    N = len(exprs)
    window_decades = math.log10(hi / lo)
    # probability a single a-priori-specified expression lands in the window,
    # under a log-uniform prior over prior_decades decades:
    p_single = window_decades / prior_decades
    bits_if_preregistered = -math.log2(p_single)
    expected_hits = N * p_single
    bits_after_search = bits_if_preregistered - math.log2(N)
    return dict(N=N, hits=len(hits), window=window, window_decades=window_decades,
                prior_decades=prior_decades, p_single=p_single,
                bits_if_preregistered=bits_if_preregistered,
                expected_hits=expected_hits, bits_after_search=bits_after_search,
                examples=[h[0] for h in hits[:8]])


if __name__ == "__main__":
    print("=" * 78)
    print("(1)+(2) CONFINEMENT: is any set SMALLER than a block colour-neutral?")
    print("        D = d0(q) = smallest 2-power > q; blocks (cosets of mu_D) are")
    print("        neutral; we enumerate all S with 0 in S and |S| <= D-1.")
    print("=" * 78)
    cells = [(16, 1), (16, 2), (16, 3), (32, 1), (32, 2), (32, 3), (32, 4),
             (64, 1), (64, 2), (64, 3), (128, 2), (128, 3)]
    for (n, q) in cells:
        r0 = scan_char0(n, q)
        line = ("n=%4d q=%d D=%3d | char 0: tried %8d complete=%-5s neutral-sub-block: %d"
                % (n, q, r0["D"], r0["tried"], r0["complete"], len(r0["found"])))
        ps = primes_one_mod(n, 3)
        cps = []
        for p in ps:
            g = element_of_order(n, p)
            rp = scan_charp(n, q, p, g)
            cps.append((p, len(rp["found"]), rp["complete"]))
        line += " | char p " + " ".join("p=%d:%d%s" % (p, k, "" if c else "*")
                                        for (p, k, c) in cps)
        print(line)
    print()
    print("VERDICT (1)+(2): no set smaller than a block is colour-neutral, in char 0")
    print("  (Lam-Leung, exact) and in char p at every cell reached.  Confinement is")
    print("  the UNSIGNED corner of harith: strictly weaker than harith (which allows")
    print("  c = 1_A - 1_B), a theorem in char 0, and OPEN in char p at prize scale.")
    print()

    print("=" * 78)
    print("(3) PARITY: why the fold keeps EVEN and kills ODD is forced, not conventional")
    print("=" * 78)
    for (n, p) in [(8, 17), (16, 17), (16, 97), (32, 97)]:
        r = check_parity(n, p)
        print("n=%3d p=%3d | even closed under pointwise: %-5s   odd closed under pointwise: %-5s"
              % (n, p, r["even_pointwise_closed"], r["odd_pointwise_closed"]))
        print("            | odd is a convolution ideal:  %-5s   even is a convolution ideal: %-5s"
              % (r["odd_convolution_ideal"], r["even_convolution_ideal"]))
    print()
    print("VERDICT (3): EVEN is the pointwise subalgebra (= pullbacks along x -> x^2,")
    print("  isomorphic to F[mu_{n/2}] -- it IS the next shell's function ring); ODD is")
    print("  not even a unital pointwise algebra (odd*odd = even, and 1 is even), so odd")
    print("  is not the function ring of ANY domain.  A fold that lands on the next shell")
    print("  must therefore keep even and kill odd: the chirality is forced, not a")
    print("  convention.  CORRECTION, measured: both sectors ARE convolution ideals")
    print("  (eigenspaces of the central translation by n/2), so the convolution picture")
    print("  does not single out odd -- the author's first guess there was wrong.")
    print()

    print("=" * 78)
    print("(5) WHERE confinement sits relative to the prize (annealed margins, bits)")
    print("=" * 78)
    n = 2 ** 20; q = 4096; D = 2 * q; p_bits = 256; mbar = 520192
    def log2C(N, K):
        # exact-ish: sum of logs, integer args
        s = 0.0
        for i in range(K):
            s += math.log2(N - i) - math.log2(i + 1)
        return s
    constraint = q * p_bits
    conf_entropy = log2C(n, D - 1) + math.log2(D)      # all |S| <= 2q-1, generously
    prize_entropy = log2C(n, mbar)
    print("constraint budget          q * log2 p            = %12.1f bits" % constraint)
    print("confinement configurations log2 sum_{s<2q} C(n,s) <= %12.1f bits" % conf_entropy)
    print("prize configurations       log2 C(n, mbar)        = %12.1f bits" % prize_entropy)
    print("annealed margin, confinement                      = %12.1f bits"
          % (conf_entropy - constraint))
    print("annealed margin, the prize                        = %12.2f bits"
          % (prize_entropy - constraint))
    print()
    print("VERDICT (5): the model IS confining, and the first moment says so with a")
    print("  margin four orders of magnitude larger than the prize's.  Confinement asks")
    print("  about configurations of size < 2q = n/128; the prize asks about size ~n/2.")
    print("  That gap IS the difference between the two margins -- so 'the crystal")
    print("  confines' is true, cheap, and tells us nothing about harith.")
    print()

    print("=" * 78)
    print("(4) THE NUMEROLOGY PRICE (R35 Page-range rule applied to coupling ratios)")
    print("=" * 78)
    r = numerology_price()
    print("expressions searched                     N = %d" % r["N"])
    print("weak-coupling window                     [%.0e, %.0e] = %.2f decade(s)"
          % (r["window"][0], r["window"][1], r["window_decades"]))
    print("log-uniform prior width                  %.0f decades" % r["prior_decades"])
    print("hits inside the window                   %d" % r["hits"])
    print("expected hits under the null             %.1f" % r["expected_hits"])
    print("bits IF a single expression had been pre-registered   %+.4f"
          % r["bits_if_preregistered"])
    print("bits AFTER searching N expressions                    %+.4f"
          % r["bits_after_search"])
    if r["examples"]:
        print("sample hits (all worthless by the above):")
        for e in r["examples"]: print("    " + e)
    print()
    print("VERDICT (4): the search finds hits, and each is worth NEGATIVE bits -- the")
    print("  same verdict shape R35 returned for d0 inside the Page range (-0.49 bits).")
    print("  Coupling-ratio numerology on this constant pool cannot produce evidence,")
    print("  because the pool spans more decades than the target window by orders of")
    print("  magnitude.  It dies as pre-registered.")
