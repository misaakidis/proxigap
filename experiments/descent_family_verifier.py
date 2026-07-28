#!/usr/bin/env python3
"""Verifier harness for coset-type codeword families of RS codes on smooth
multiplicative subgroups (mirrors `Proxigap/Domain/Tower.lean`, section
"Coset", roughly lines 1192-1470, and the general `headCodeword` machinery of
section 3, lines 245-330).

CONSTRUCTION MIRRORED (single divisor c | n, m = 1 in Tower's notation):
  block(c, j)     = g^j * mu_c = { g^{j + B*i} : i < c },  B = n/c
  cosetTail(c)    = block(c, 0) minus the point 1            (c-1 points)
  cosetSet(c, T)  = cosetTail(c) UNION union_{j in T} block(c, j)
  locator(cosetSet(c,T)) = locator(cosetTail(c)) * prod_{j in T} (X^c - (g^j)^c)
                                                    [Tower.locator_cosetSet]
  f (head)        = locator(cosetTail(c)) * X^{t*c}          (t = |T|)
  codeword_T       = f - locator(cosetSet(c,T))
  agreement(codeword_T, f) = |cosetSet(c,T)| = (c-1) + t*c    [headWord_eq_iff]
  deg(codeword_T) <= t*c - 1 < k                     [natDegree_coset_head_sub]
  family size = C(blockCount(c) - 1, t)                     [card_cosetFamily]

This script gives:
  (1) exact-arithmetic parameter search: smallest prime q with n | q-1, and a
      generator g of the order-n subgroup of F_q^*, for a requested 2-adic
      depth v (n = 2^v);
  (2) a JSON-able FAMILY SPEC contract (see `build_member` docstring) that an
      external (reasoner-generated) candidate can be checked against;
  (3) per-member checks by direct evaluation over all of mu_n: codeword-ness
      (exact symbolic degree via sparse polynomial dicts, cross-checked by the
      power-sum syndrome test sum_{x in mu_n} w(x) x^r = 0, r = 1..n-k, on a
      subsample), agreement count, and pairwise distinctness;
  (4) a DEGREE-LEDGER mode: reports the exact degree consumption of a spec's
      member polynomial from sparse polynomial algebra alone (no evaluation
      over the n-point domain) -- the fast path for screening candidates.

Exact integer/rational arithmetic throughout (everything is done mod the
prime q found in step (1)); no floats. Run: python3 experiments/descent_family_verifier.py
"""

import random
from math import comb

# --- 1. Parameter search: prime q with n | q-1, generator g of mu_n -------

_SMALL_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin, correct for all n < 3.3 * 10^24 with this
    witness set (Jaeschke/Sinclair bases); plenty for the sizes here."""
    if n < 2:
        return False
    for p in _SMALL_WITNESSES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _SMALL_WITNESSES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def smallest_prime_one_mod_n(n: int) -> int:
    """Smallest prime q = k*n + 1."""
    k = 1
    while True:
        q = k * n + 1
        if is_prime(q):
            return q
        k += 1


def order_n_generator(q: int, n: int) -> int:
    """A generator g of the (unique, cyclic) order-n subgroup mu_n <= F_q^*.
    n is a power of 2 here, so g has order exactly n iff g != 1 and
    g^(n/2) != 1 (the only proper divisor chain of a 2-power)."""
    e = (q - 1) // n
    for h in range(2, q):
        g = pow(h, e, q)
        if g != 1 and (n == 1 or pow(g, n // 2, q) != 1):
            return g
    raise RuntimeError(f"no order-{n} generator found mod {q}")


def block_elems(g: int, q: int, n: int, c: int, j: int):
    """block(c, j) = g^j * mu_c, as the list of c field elements
    { g^{j + B*i} mod q : i < c }, B = n // c."""
    B = n // c
    return [pow(g, (j + B * i) % n, q) for i in range(c)]


# --- 2. Sparse polynomial arithmetic mod q (dict: exponent -> coeff) ------

def p_trim(p: dict, q: int) -> dict:
    return {e: c % q for e, c in p.items() if c % q != 0}


def p_sub(a: dict, b: dict, q: int) -> dict:
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) - c
    return p_trim(r, q)


def p_mul(a: dict, b: dict, q: int) -> dict:
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            r[e] = r.get(e, 0) + c1 * c2
    return p_trim(r, q)


def p_deg(p: dict) -> int:
    return max(p.keys()) if p else -1


def p_scale_X(p: dict, c: int) -> dict:
    """Compose with X^c: substitute X -> X^c (exponents rescaled by c)."""
    return {e * c: coef for e, coef in p.items()}


def p_shift(p: dict, s: int) -> dict:
    """Multiply by X^s (exponents shifted by s)."""
    return {e + s: coef for e, coef in p.items()}


def locator_poly(elems, q: int) -> dict:
    """prod_{a in elems} (X - a), monic, degree len(elems)."""
    poly = {0: 1}
    for a in elems:
        poly = p_mul(poly, {1: 1, 0: (-a) % q}, q)
    return poly


def poly_from_spec(spec_f, q: int):
    if spec_f is None:
        return None
    if "monomial" in spec_f:
        return p_trim({int(spec_f["monomial"]): 1}, q)
    if "coeffs" in spec_f:
        return p_trim({int(e): int(c) for e, c in spec_f["coeffs"].items()}, q)
    raise ValueError(f"unrecognized polynomial-spec: {spec_f}")


# --- 3. FAMILY SPEC contract and the "kkh_coset" member formula ----------
#
# FAMILY SPEC (JSON-able dict; this is the interface contract with the
# reasoner):
#
#   {
#     "n": int,                       # domain size, points = mu_n, |mu_n| = n
#     "k": int,                       # RS dimension (degree < k)
#     "f": <polynomial-spec> | null,  # received word; null => auto-derive and
#                                     # report back (see below); if given, is
#                                     # cross-checked against the derivation
#     "member_formula": "kkh_coset",  # name of the construction (extensible)
#     "layers": [
#        {"divisor": c,               # c | n
#         "blocks": [j, ...],         # T: chosen nonzero block indices, |T|=t
#         "tail": {"block": j0, "delete": idx} | null }
#        ...
#     ]
#   }
#
#   <polynomial-spec> := {"monomial": e}        # X^e
#                       | {"coeffs": {e: coeff}} # sum coeff * X^e
#
# "kkh_coset" (the known Tower.lean family) requires exactly one layer.  It
# reconstructs, from (c, T, tail):
#   S            = cosetSet(c, T) = tail_elems U union_{j in T} block(c,j)
#   locator(S)   = locator(tail_elems) * (locator({(g^j)^c : j in T})).comp(X^c)
#   f_derived    = locator(tail_elems) * X^{t*c}
#   codeword     = f_derived - locator(S)
# exactly as in Tower.locator_cosetSet / natDegree_coset_head_sub.  A spec's
# explicit "f" (if given) must equal f_derived; this is checked, not assumed.
#
# Other member_formula names are not implemented -- a candidate that needs a
# different construction should introduce a new name and this harness will
# raise NotImplementedError with that name so the deviation is explicit.


def build_member(q: int, n: int, g: int, spec: dict):
    """Build one member (a fully instantiated choice of blocks) from a FAMILY
    SPEC dict. Returns a dict of derived data (polynomials, the explicit
    agreement set S, claimed agreement, etc.)."""
    formula = spec.get("member_formula", "kkh_coset")
    if formula != "kkh_coset":
        raise NotImplementedError(
            f"member_formula {formula!r} is not supported by this harness; "
            "only 'kkh_coset' (Tower.lean's coset family) is implemented.")
    layers = spec["layers"]
    if len(layers) != 1:
        raise NotImplementedError(
            "'kkh_coset' is Tower.lean's single-divisor coset family: "
            f"got {len(layers)} layers, expected exactly 1. A multi-layer "
            "('tower') generalization would need its own member_formula name "
            "and is out of scope for this harness (see report).")
    layer = layers[0]
    c = layer["divisor"]
    T = list(layer["blocks"])
    tail = layer.get("tail")
    assert n % c == 0, f"divisor {c} must divide n={n}"
    t = len(T)

    if tail is not None:
        j0, didx = tail["block"], tail["delete"]
        assert j0 not in T, "tail block must be disjoint from the chosen blocks"
        full = block_elems(g, q, n, c, j0)
        assert 0 <= didx < len(full)
        tail_elems = full[:didx] + full[didx + 1:]
    else:
        tail_elems = []
    tail_size = len(tail_elems)
    tail_poly = locator_poly(tail_elems, q)

    alphas = [pow(pow(g, j, q), c, q) for j in T]
    locT_y = locator_poly(alphas, q)          # degree t, dense in Y
    locT_Xc = p_scale_X(locT_y, c)            # degree t*c, sparse in X (t+1 terms)
    locator_S = p_mul(tail_poly, locT_Xc, q)  # degree tail_size + t*c
    f_derived = p_shift(tail_poly, t * c)     # degree tail_size + t*c

    f_given = poly_from_spec(spec.get("f"), q)
    if f_given is not None:
        assert p_sub(f_given, f_derived, q) == {}, (
            "spec's explicit 'f' does not match the derived head "
            "locator(tail)*X^{t*c}")

    codeword_poly = p_sub(f_derived, locator_S, q)

    S = set(tail_elems)
    for j in T:
        S.update(block_elems(g, q, n, c, j))

    return {
        "c": c, "t": t, "T": T, "tail_elems": tail_elems, "tail_size": tail_size,
        "alphas": alphas, "tail_poly": tail_poly, "f_derived": f_derived,
        "locator_S": locator_S, "codeword_poly": codeword_poly, "S": S,
        "claimed_agreement": tail_size + t * c,
    }


def fast_eval_all(pts, m: dict, q: int):
    """Evaluate f_derived and the codeword at every point of `pts` using the
    O(c+t)-per-point structural shortcut (locator(block) = X^c - alpha, so we
    never expand the dense degree-(t*c) polynomial pointwise). Returns
    parallel lists (f_vals, w_vals)."""
    c, alphas, tail_elems = m["c"], m["alphas"], m["tail_elems"]
    tc = m["t"] * c
    f_vals, w_vals = [], []
    for x in pts:
        tail_val = 1
        for a in tail_elems:
            tail_val = tail_val * (x - a) % q
        prodT = 1
        xc = pow(x, c, q)
        for alpha in alphas:
            prodT = prodT * (xc - alpha) % q
        f_val = tail_val * pow(x, tc, q) % q
        locS_val = tail_val * prodT % q
        f_vals.append(f_val)
        w_vals.append((f_val - locS_val) % q)
    return f_vals, w_vals


# --- 4. Degree ledger (fast path: sparse polynomial algebra only) --------

def degree_ledger(m: dict, k: int) -> dict:
    """Exact degree consumption of a built member, without evaluating over
    the n-point domain -- pure sparse-polynomial bookkeeping."""
    c, t, tail_size = m["c"], m["t"], m["tail_size"]
    claimed_bound = t * c - 1  # Tower.natDegree_coset_head_sub
    actual = p_deg(m["codeword_poly"])
    return {
        "c": c, "t": t, "tail_size": tail_size,
        "deg_f_derived": p_deg(m["f_derived"]),
        "deg_locator_S": p_deg(m["locator_S"]),
        "claimed_bound_tc_minus_1": claimed_bound,
        "actual_degree": actual,
        "k": k,
        "is_codeword": actual < k,
        "bound_matches_theorem": actual <= claimed_bound,
    }


def print_degree_ledger(m: dict, k: int):
    d = degree_ledger(m, k)
    print(f"  degree ledger: c={d['c']} t={d['t']} tail_size={d['tail_size']}  "
          f"deg(f)={d['deg_f_derived']} deg(locator S)={d['deg_locator_S']}  "
          f"claimed<=tc-1={d['claimed_bound_tc_minus_1']}  "
          f"actual={d['actual_degree']}  k={k}  "
          f"codeword={'OK' if d['is_codeword'] else 'FAIL'}  "
          f"matches Tower bound={'OK' if d['bound_matches_theorem'] else 'FAIL'}")


# --- 5. Checks -------------------------------------------------------------

def check_is_codeword(m: dict, k: int) -> bool:
    return p_deg(m["codeword_poly"]) < k


def check_agreement(pts, m: dict, q: int):
    f_vals, w_vals = fast_eval_all(pts, m, q)
    agree = sum(1 for x, fv, wv in zip(pts, f_vals, w_vals) if fv == wv)
    return agree, w_vals


def check_syndromes(pts, w_vals, n: int, k: int, q: int) -> bool:
    """sum_{x in mu_n} w(x) x^r = 0 mod q for r = 1..n-k (exact for any
    evaluation-domain codeword of degree < k, independent of the polynomial
    dict machinery above)."""
    for r in range(1, n - k + 1):
        s = 0
        for x, wv in zip(pts, w_vals):
            s = (s + wv * pow(x, r, q)) % q
        if s != 0:
            return False
    return True


# --- 6. Calibration: the known coset family, scaled down (v=10) ----------

def main():
    random.seed(20260728)
    v = 10
    n = 1 << v                 # 1024
    k = n // 2                 # 512
    c = 8                      # divisor: u = n/c = 128 blocks
    u = n // c                 # 128
    t = k // c                 # 64

    q = smallest_prime_one_mod_n(n)
    g = order_n_generator(q, n)
    pts = [pow(g, i, q) for i in range(n)]

    print(__doc__.split("Run:")[0].rstrip())
    print()
    print("=" * 78)
    print(f"CALIBRATION: v={v}  n=2^{v}={n}  k=n/2={k}  c={c}  u=n/c={u}  t=k/c={t}")
    print(f"  q (smallest prime with n | q-1) = {q}   ((q-1)/n = {(q - 1) // n})")
    print(f"  g (order-{n} generator mod q)    = {g}")
    claimed_agreement = (c - 1) + t * c
    family_size = comb(u - 1, t)
    print(f"  claimed agreement = (c-1)+t*c = {c - 1}+{t * c} = {claimed_agreement}")
    print(f"  family size C(u-1,t) = C({u - 1},{t}) ~ 2^{family_size.bit_length() - 1} "
          f"(exact: {family_size})")
    print()

    def spec_for(T):
        return {
            "n": n, "k": k, "f": None, "member_formula": "kkh_coset",
            "layers": [{"divisor": c, "blocks": sorted(T),
                        "tail": {"block": 0, "delete": 0}}],
        }

    nonzero_blocks = list(range(1, u))
    sample_Ts = []
    seen = set()
    # 2 lexicographic extremes among size-t subsets of {1,...,u-1}
    lex_lo = tuple(range(1, t + 1))
    lex_hi = tuple(range(u - t, u))
    for T in (lex_lo, lex_hi):
        sample_Ts.append(T)
        seen.add(T)
    while len(sample_Ts) < 202:
        T = tuple(sorted(random.sample(nonzero_blocks, t)))
        if T not in seen:
            seen.add(T)
            sample_Ts.append(T)

    print(f"Sampling {len(sample_Ts)} members (2 lexicographic extremes + "
          f"{len(sample_Ts) - 2} random) out of C({u - 1},{t}).\n")

    results = []
    eval_hashes = {}
    all_codeword_ok = True
    all_agreement_ok = True
    all_distinct = True
    degrees = []
    agreements = []

    for idx, T in enumerate(sample_Ts):
        spec = spec_for(T)
        m = build_member(q, n, g, spec)
        codeword_ok = check_is_codeword(m, k)
        agree, w_vals = check_agreement(pts, m, q)
        deg = p_deg(m["codeword_poly"])
        degrees.append(deg)
        agreements.append(agree)
        if not codeword_ok:
            all_codeword_ok = False
        if agree != m["claimed_agreement"]:
            all_agreement_ok = False
        h = hash(tuple(w_vals))
        if h in eval_hashes:
            all_distinct = False
        eval_hashes[h] = T
        results.append((T, m, codeword_ok, agree, deg))
        if idx < 2:  # print the ledger for the two lexicographic extremes
            tag = "lex_lo" if idx == 0 else "lex_hi"
            print(f"[{tag}] T[:5]={T[:5]}...")
            print_degree_ledger(m, k)

    # spot-check power-sum syndromes on the 2 extremes + 3 random samples
    syndrome_indices = [0, 1] + random.sample(range(2, len(results)), 3)
    syndrome_ok = True
    for i in syndrome_indices:
        T, m, _, _, _ = results[i]
        _, w_vals = check_agreement(pts, m, q)
        if not check_syndromes(pts, w_vals, n, k, q):
            syndrome_ok = False
    print(f"\nPower-sum syndrome cross-check (r=1..{n - k}) on "
          f"{len(syndrome_indices)} samples: {'PASS' if syndrome_ok else 'FAIL'}")

    # near-collision injectivity: swap exactly one block, spec must map to a
    # different member, and S must differ by exactly 2c points.
    base_T = set(sample_Ts[2])
    out_j = next(iter(base_T))
    in_j = next(j for j in nonzero_blocks if j not in base_T)
    T_swapped = tuple(sorted((base_T - {out_j}) | {in_j}))
    m0 = build_member(q, n, g, spec_for(sample_Ts[2]))
    m1 = build_member(q, n, g, spec_for(T_swapped))
    _, w0 = check_agreement(pts, m0, q)
    _, w1 = check_agreement(pts, m1, q)
    sym_diff = m0["S"] ^ m1["S"]
    injective_ok = (w0 != w1) and (len(sym_diff) == 2 * c)
    print(f"Near-collision injectivity (swap one block, |S0 XOR S1| == 2c): "
          f"{'PASS' if injective_ok else 'FAIL'}  "
          f"(|S0 XOR S1| = {len(sym_diff)}, expected {2 * c})")

    print()
    print("-" * 78)
    print(f"{'check':<45}{'result':>15}")
    print("-" * 78)
    print(f"{'is-codeword (deg < k), all samples':<45}{'PASS' if all_codeword_ok else 'FAIL':>15}")
    print(f"{'agreement == (c-1)+t*c, all samples':<45}{'PASS' if all_agreement_ok else 'FAIL':>15}")
    print(f"{'pairwise distinct evaluation vectors':<45}{'PASS' if all_distinct else 'FAIL':>15}")
    print(f"{'syndrome cross-check (subsample)':<45}{'PASS' if syndrome_ok else 'FAIL':>15}")
    print(f"{'near-collision spec injectivity':<45}{'PASS' if injective_ok else 'FAIL':>15}")
    print("-" * 78)
    print(f"agreement over {len(sample_Ts)} samples: min={min(agreements)} "
          f"max={max(agreements)}  (claimed {claimed_agreement})")
    print(f"degree over {len(sample_Ts)} samples: min={min(degrees)} "
          f"max={max(degrees)}  (Tower bound t*c-1={t * c - 1}, k={k})")

    overall = (all_codeword_ok and all_agreement_ok and all_distinct
               and syndrome_ok and injective_ok)
    print()
    print(f"OVERALL: {'PASS' if overall else 'FAIL'}")


if __name__ == "__main__":
    main()
