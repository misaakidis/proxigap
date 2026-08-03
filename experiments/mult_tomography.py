#!/usr/bin/env python3
"""Multiplicative tomography of the sporadic sector.

Runs notes/odd_sector_structure.md section 3 at the validated small cells.

THE OBJECT.  At n = 2^v the odd row-indices are exactly the units (Z/n)*, so the odd
sector is a single orbit of the unit group acting on itself and carries its own
MULTIPLICATIVE Fourier theory: the 2^{v-1} characters of (Z/n)* = Z/2 x Z/2^{v-2}.  This
instrument takes each colliding pair's level-0 difference content on the odd rows and
projects it onto those characters, aggregating block against sporadic.

THE PIPELINE.
  1. pairs and classifier PORTED from experiments/r159_level_valuation_signature.py:
     fibres of the q-row syndrome over all t-subsets; delta = 1_M - 1_M'; a pair is BLOCK
     if delta has a proper period dividing n, else SPORADIC.  The port is validated against
     R159's published counts.
  2. odd-row content: c_r = sum_x delta_x z^{rx} in F_p, for r in (Z/n)*.
  3. projection onto the multiplicative characters, twice:
       (i)  EXACTLY IN F_p -- the character values are roots of unity that live in F_p
            (2^{v-2} divides p - 1 at both primes), so the transform is exact and needs no
            lift.  The canonical readout is the SUPPORT: which characters carry a nonzero
            component.
       (ii) over C via the centered lift of F_p -- gives magnitudes, hence a power spectrum,
            a participation ratio and a top-character mass fraction.  The lift is a choice
            and is flagged wherever its numbers are used.
  4. the dichotomy: concentrated (few characters, notably an order-2 one) or spread.

  python3 mult_tomography.py > mult_tomography_out.txt

Counting law active: this is a lens on family B, not a route claim.  No interpretation
beyond the dichotomy.
"""

import cmath
import math
import random
from collections import Counter, defaultdict
from itertools import combinations

# --------------------------------------------------------------- ported from R159


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def period(delta, n):
    """smallest period dividing n; n means aperiodic.  (R159, verbatim)"""
    for d in sorted(x for x in range(1, n + 1) if n % x == 0):
        if all(delta[(x + d) % n] == delta[x] for x in range(n)):
            return d
    return n


def colliding_pairs(n, t, q, p):
    """R159's protocol: group all t-subsets into fibres of the q-row syndrome, then take
    every pair inside a fibre.  Yields (kind, delta)."""
    z = pow(prim_root(p), (p - 1) // n, p)
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        fib[tuple(sum(pow(z, (j * x) % n, p) for x in M) % p for j in range(1, q + 1))].append(M)
    for mem in fib.values():
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                A, B = set(mem[i]), set(mem[j])
                delta = [(1 if x in A else 0) - (1 if x in B else 0) for x in range(n)]
                yield ("BLOCK" if period(delta, n) < n else "SPORADIC"), delta


def colliding_differences(n, smax, q, p):
    """The same collision condition read on the DIFFERENCE alone: disjoint (A, B) with
    |A| = |B| = s <= smax and matching q-row syndromes.  A collision of t-subsets is a
    disjoint difference plus a common part (R159 B2), and the level-0 difference content
    depends only on the difference -- so this enumerates the same deltas without paying for
    the common parts.  Used where the full pair enumeration is out of reach."""
    z = pow(prim_root(p), (p - 1) // n, p)
    for s in range(1, smax + 1):
        buckets = defaultdict(list)
        for A in combinations(range(n), s):
            buckets[tuple(sum(pow(z, (j * x) % n, p) for x in A) % p for j in range(1, q + 1))].append(A)
        for mem in buckets.values():
            for i in range(len(mem)):
                sa = set(mem[i])
                for j in range(i + 1, len(mem)):
                    sb = set(mem[j])
                    if sa & sb:
                        continue
                    delta = [(1 if x in sa else 0) - (1 if x in sb else 0) for x in range(n)]
                    yield ("BLOCK" if period(delta, n) < n else "SPORADIC"), delta


# ------------------------------------------------------- the unit group and its characters


def unit_structure(n):
    """(Z/n)* = <-1> x <5> for n = 2^v, v >= 3.  Returns (units, exponents, order5) where
    exponents[u] = (e, f) with u = (-1)^e * 5^f."""
    v = n.bit_length() - 1
    assert n == 1 << v and v >= 3
    order5 = 1 << (v - 2)
    powers5 = [pow(5, f, n) for f in range(order5)]
    assert len(set(powers5)) == order5, "5 must have order 2^{v-2}"
    assert (n - 1) not in powers5, "-1 must not lie in <5>"
    exponents = {}
    for f, u in enumerate(powers5):
        exponents[u] = (0, f)
        exponents[(n - u) % n] = (1, f)
    units = sorted(u for u in range(n) if u % 2 == 1)
    assert len(exponents) == len(units) == n // 2
    return units, exponents, order5


def characters_C(n):
    """The 2^{v-1} characters, complex-valued.  Index (a, b), a in {0,1}, b mod 2^{v-2}."""
    units, exps, order5 = unit_structure(n)
    chars = {}
    for a in (0, 1):
        for b in range(order5):
            chars[(a, b)] = {
                u: ((-1) ** (a * exps[u][0])) * cmath.exp(2j * cmath.pi * b * exps[u][1] / order5)
                for u in units
            }
    return units, chars


def characters_Fp(n, p):
    """The same characters valued in F_p.  Requires 2^{v-2} | p - 1 so the needed roots of
    unity exist in F_p; then the transform is exact and lift-free."""
    units, exps, order5 = unit_structure(n)
    assert (p - 1) % order5 == 0, f"F_{p} lacks the {order5}-th roots of unity"
    zeta = pow(prim_root(p), (p - 1) // order5, p)
    chars = {}
    for a in (0, 1):
        for b in range(order5):
            chars[(a, b)] = {
                u: (p - 1 if (a * exps[u][0]) % 2 else 1) * pow(zeta, (b * exps[u][1]) % order5, p) % p
                for u in units
            }
    return units, chars, zeta


def char_order(key, order5):
    """Order of the character (a, b) in the dual group."""
    a, b = key
    ob = order5 // math.gcd(b, order5) if b else 1
    return max(2 if a else 1, ob) if (a or b) else 1


# ------------------------------------------------------------------------ measurement


def odd_row_content(delta, n, p):
    z = pow(prim_root(p), (p - 1) // n, p)
    return {r: sum(delta[x] * pow(z, (r * x) % n, p) for x in range(n)) % p for r in range(1, n, 2)}


def centered(x, p):
    return x - p if x > p // 2 else x


def project_Fp(content, units, chars, p):
    """Exact character components in F_p: S(chi) = sum_u c_u * chi(u)^{-1}."""
    out = {}
    for key, ch in chars.items():
        s = 0
        for u in units:
            s += content[u] * pow(ch[u], p - 2, p)
        out[key] = s % p
    return out


def project_C(content, units, chars, p):
    """Power spectrum over C via the centered lift (lift-dependent, flagged)."""
    out = {}
    for key, ch in chars.items():
        s = sum(centered(content[u], p) * ch[u].conjugate() for u in units)
        out[key] = abs(s) ** 2
    return out


def concentration(power):
    tot = sum(power.values())
    if tot <= 0:
        return None, None, None
    frac = {k: v / tot for k, v in power.items()}
    pr = 1.0 / sum(f * f for f in frac.values())      # participation ratio
    top = max(frac.values())                          # top-character mass fraction
    return frac, pr, top


# ------------------------------------------------------------------------------ run

def banner(s, ch="="):
    print(ch * 78)
    print(s)
    print(ch * 78)


banner("0.  SANITY -- the character tables")
for n in (16, 32):
    units, chars = characters_C(n)
    v = n.bit_length() - 1
    worst = 0.0
    for k1, c1 in chars.items():
        for k2, c2 in chars.items():
            s = sum(c1[u] * c2[u].conjugate() for u in units)
            worst = max(worst, abs(s - (len(units) if k1 == k2 else 0)))
    print(
        f"  n={n:3d}: (Z/n)* = Z/2 x Z/2^{v - 2}, order {len(units)}, "
        f"{len(chars)} characters; generators verified (5 has order {1 << (v - 2)}, "
        f"-1 outside <5>); orthogonality residual {worst:.2e}"
    )
for n, p in ((16, 97), (32, 193)):
    units, chars, zeta = characters_Fp(n, p)
    order5 = 1 << (n.bit_length() - 3)
    bad = 0
    for k1, c1 in chars.items():
        for k2, c2 in chars.items():
            s = sum(c1[u] * pow(c2[u], p - 2, p) for u in units) % p
            bad += s != (len(units) % p if k1 == k2 else 0)
    print(
        f"  n={n:3d} over F_{p}: zeta = {zeta} of order {order5}; "
        f"exact orthogonality failures {bad}"
    )
    orders = Counter(char_order(k, order5) for k in chars)
    print(f"        character orders: {dict(sorted(orders.items()))}  "
          f"(order-2 characters: {sorted(k for k in chars if char_order(k, order5) == 2)})")
print()

banner("1.  A STRUCTURAL FACT ABOUT THE CONTROL, BEFORE ANY MEASUREMENT")
print("  A BLOCK pair has delta with a proper period d | n, d < n.  Then")
print("  sigma_r(delta) = (sum over one period) * (sum_{k<n/d} z^{r d k}), and the second")
print("  factor vanishes unless (n/d) | r.  Since n/d is an even power of two and r is odd,")
print("  it never divides r: EVERY BLOCK PAIR HAS IDENTICALLY ZERO ODD-ROW CONTENT.")
print("  So the block class is not a comparison class on the odd sector -- it is zero there")
print("  by a one-line argument, and the run below uses it as a PIPELINE CONTROL (any")
print("  nonzero block component would be a bug).  The dichotomy is therefore entirely a")
print("  statement about the shape of the SPORADIC spectra.")
print()

CELLS = [
    ("full pair enumeration (R159 protocol)", 16, 6, 2, 97, None),
    ("full pair enumeration (R159 protocol)", 16, 8, 2, 97, None),
    ("difference enumeration, support s <= 5", 32, 8, 2, 193, 5),
]

summary = []
null_summary = {}
for label, n, t, q, p, smax in CELLS:
    banner(f"2.  CELL n={n} t={t} q={q} p={p}  --  {label}")
    units, chars_c = characters_C(n)
    _, chars_p, _ = characters_Fp(n, p)
    order5 = 1 << (n.bit_length() - 3)
    keys = sorted(chars_c)

    stats = {k: {"pairs": 0, "zero_content": 0, "supports": Counter(),
                 "pr": [], "top": [], "power": defaultdict(float),
                 "nonzero_char": Counter(), "deltas": set(),
                 "row1_zero": 0, "inv_sym": 0, "sizes": Counter()}
             for k in ("BLOCK", "SPORADIC")}

    src = (colliding_pairs(n, t, q, p) if smax is None
           else colliding_differences(n, smax, q, p))
    for kind, delta in src:
        st = stats[kind]
        st["pairs"] += 1
        st["deltas"].add(tuple(delta))
        st["sizes"][sum(1 for x in delta if x > 0)] += 1
        content = odd_row_content(delta, n, p)
        st["row1_zero"] += content[1] == 0
        st["inv_sym"] += all(content[u] == content[pow(u, -1, n)] for u in units)
        if all(c == 0 for c in content.values()):
            st["zero_content"] += 1
            continue
        sp = project_Fp(content, units, chars_p, p)
        support = tuple(sorted(k for k in keys if sp[k]))
        st["supports"][len(support)] += 1
        for k in support:
            st["nonzero_char"][k] += 1
        pw = project_C(content, units, chars_c, p)
        frac, pr, top = concentration(pw)
        st["pr"].append(pr)
        st["top"].append(top)
        for k in keys:
            st["power"][k] += frac[k]

    for kind in ("BLOCK", "SPORADIC"):
        st = stats[kind]
        if not st["pairs"]:
            print(f"  {kind}: none at this cell")
            continue
        print(f"  {kind}: {st['pairs']} pairs, {len(st['deltas'])} distinct differences; "
              f"odd-row content identically zero for {st['zero_content']} of them")
        if st["zero_content"] == st["pairs"]:
            print("        -> nothing to project: the class is zero on the odd sector "
                  "(control behaves exactly as the argument above requires)")
            continue
        m = st["pairs"] - st["zero_content"]
        print(f"        exact structure: row 1 of the window vanishes in "
              f"{st['row1_zero']}/{st['pairs']} (it is a window row, so this is forced); "
              f"content invariant under u -> u^-1 in {st['inv_sym']}/{st['pairs']}")
        print(f"        exact F_p spectra of the {m} with nonzero content:")
        print(f"          support size (number of characters with S(chi) != 0): "
              f"{dict(sorted(st['supports'].items()))}   [out of {len(keys)} characters]")
        percent = {f"{k}": f"{100 * st['nonzero_char'][k] / m:.1f}%" for k in keys}
        print(f"          per-character nonzero rate: {percent}")
        pr = sum(st["pr"]) / m
        top = sum(st["top"]) / m
        print(f"        centered-lift power spectrum (LIFT-DEPENDENT):")
        print(f"          mean participation ratio {pr:.3f} of {len(keys)} "
              f"(={100 * pr / len(keys):.1f}% of the maximum: 1 = one character, "
              f"{len(keys)} = flat)")
        print(f"          mean top-character mass fraction {top:.4f} "
              f"(flat would be {1 / len(keys):.4f})")
        mean_power = {k: st["power"][k] / m for k in keys}
        print("          mean normalized power per character (a, b) [order]:")
        for k in keys:
            print(f"            {k} order {char_order(k, order5):2d}: {mean_power[k]:.4f}")
        # the conjugate symmetry the integrality of delta forces
        conj = {(a, (-b) % order5): k for k, (a, b) in ((k, k) for k in keys)}
        sym = max(abs(mean_power[k] - mean_power[(k[0], (-k[1]) % order5)]) for k in keys)
        print(f"          max asymmetry between chi and its conjugate: {sym:.2e} "
              f"(integrality of delta forces |S(chi)| = |S(chi-bar)| per pair)")
        summary.append((n, t, p, kind, m, dict(sorted(st["supports"].items())), pr, top,
                        len(keys)))

    # ---- MATCHED NULL: random disjoint differences with the same support-size profile and
    #      NO collision condition.  "Spread" only means something against this.
    sizes = stats["SPORADIC"]["sizes"]
    if sizes:
        rng = random.Random(0xA11CE ^ n ^ t ^ p)
        pool = [s_ for s_, c in sizes.items() for _ in range(c)]
        nsupp, npr, ntop, nchar_nz, ninv, nrow1 = Counter(), [], [], Counter(), 0, 0
        for _ in range(4000):
            s_ = rng.choice(pool)
            pts = rng.sample(range(n), 2 * s_)
            delta = [0] * n
            for x in pts[:s_]:
                delta[x] = 1
            for x in pts[s_:]:
                delta[x] = -1
            content = odd_row_content(delta, n, p)
            if all(c == 0 for c in content.values()):
                continue
            nrow1 += content[1] == 0
            ninv += all(content[u] == content[pow(u, -1, n)] for u in units)
            sp = project_Fp(content, units, chars_p, p)
            supp = [k for k in keys if sp[k]]
            nsupp[len(supp)] += 1
            for k in supp:
                nchar_nz[k] += 1
            _f, pr_, top_ = concentration(project_C(content, units, chars_c, p))
            npr.append(pr_)
            ntop.append(top_)
        mm = len(npr)
        print(f"  NULL CONTROL: {mm} random disjoint differences, same support-size profile,")
        print(f"        no collision condition imposed.")
        print(f"          support size: {dict(sorted(nsupp.items()))}")
        print(f"          row 1 vanishes in {nrow1}/{mm}; inversion-symmetric in {ninv}/{mm}")
        print(f"          mean participation ratio {sum(npr) / mm:.3f} of {len(keys)}; "
              f"mean top-character mass {sum(ntop) / mm:.4f}")
        print("          per-character nonzero rate: "
              + str({str(k): f"{100 * nchar_nz[k] / mm:.1f}%" for k in keys}))
        null_summary[(n, t, p)] = (sum(npr) / mm, sum(ntop) / mm, dict(sorted(nsupp.items())))
    print()

banner("3.  THE DICHOTOMY")
print("  Pre-registered question: does sporadic odd-row content CONCENTRATE on few")
print("  multiplicative characters (notably an order-2 one) or is it SPREAD?")
print()
for (n, t, p, kind, m, supports, pr, top, nchar) in summary:
    if kind != "SPORADIC":
        continue
    minimal = min(supports)
    full = supports.get(nchar, 0)
    print(f"  n={n} t={t} p={p}: {m} sporadic differences with nonzero odd content")
    print(f"      support sizes {supports}: smallest {minimal}, full-support share "
          f"{100 * full / m:.1f}%")
    npr, ntop, nsupp = null_summary[(n, t, p)]
    print(f"      participation ratio {pr:.3f}/{nchar} = {100 * pr / nchar:.1f}% of flat; "
          f"top-character mass {top:.4f} vs {1 / nchar:.4f} flat")
    print(f"      matched null (no collision condition): participation {npr:.3f}, "
          f"top mass {ntop:.4f}, support sizes {nsupp}")
print()
print("  Read the numbers above; the verdict is stated in notes/mult_tomography.md.")
print("  Counting law: lens on family B, no route claim, no interpretation beyond the")
print("  dichotomy.")
