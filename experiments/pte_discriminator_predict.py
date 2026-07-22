#!/usr/bin/env python3
"""
pte_discriminator_predict.py -- turning the verified PTE resultant discriminator
(notes/pte_bridge_and_pure_products.md) into PREDICTIVE tests on the n=32, w=4, m=8
block-free strip.  (2026-07-22, prediction agent.)

Three predictive tests, all reusing the census m=8 block-free memmap built by
experiments/blockfree_census_B4.py (SCRATCH/bf_combos_n32_m8.npy) and the char-0
resultant machinery Res(Phi_32, f_D) (sympy), independent of the census power-sum path.

TEST 1  (subcommand `fresh`)  -- the fresh-band prediction / confusion matrix.
  Extend the census to the FULL band p = 1 mod 32, 97 <= p <= 20000 (fresh = the
  100 primes in (6000, 20000], the LARGE-p side -- tests the FAMILY'S PERSISTENCE, not
  the gas bulk).  For every prime, INDEPENDENTLY compute
    (a) the census observable: block-free w4 colliding pairs, dilation orbit-events,
        max fibre, symmetric-difference k-histogram, ratio r = pairs / E_U;
    (b) the discriminator: for every distinct orbit-event difference f_D, factor
        N = Res(Phi_32, f_D) and classify -- monoprime-saturated (N = +-2^a * p^2,
        p the SOLE odd prime factor, v_p = 2 = ceil(w/2)); char-0 (N = 0, Phi_32 | f_D);
        or composite/shared (odd part has an extra split prime).
  TEST LOGIC (stated before running, to avoid circularity): (a) and (b) are computed
  from the SAME collisions but test logically independent properties -- (a) is pure
  COUNTING (how many collisions, of what combinatorial shape), (b) is the ARITHMETIC of
  the char-0 resultant.  Since E_U -> 0 for large p, ANY collision at a fresh prime is
  already super-null, so the census observable is effectively binary (has collisions =
  candidate conspiracy vs inert).  The prediction from the verified postdiction on
  {1217,1249,2113,2273}: EVERY fresh prime that collides is monoprime-saturated (the
  large-p accidents are all family type), and no fresh prime shows a persistent
  ORDINARY-EXCESS collision (composite odd part / char-0).  The confusion matrix crosses
  {census: collides / inert} with {discriminator: monoprime / composite / char0}.  Any
  off-diagonal fresh prime (collides but NOT monoprime, or an ordinary-excess that
  recurs at large p) is a FIRST-CLASS FINDING.

TEST 2  (subcommand `padding`)  -- the padding law at p=1249 and one other family prime.
  Claim (blockfree_census_B4.md addendum, [DERIV, plausible]): the m=10 colliding pairs
  are exactly the m=8 solutions padded with 2 COMMON elements (added to both M and M',
  leaving f_D and hence the collision unchanged).  We compute the padding set exactly:
  for each m=8 colliding pair, add every pair of elements OUTSIDE the union that keeps
  both subsets block-free; canonicalise the resulting m=10 pair; dedupe.  Compare the
  distinct padded set to the DIRECTLY measured m=10 colliding pairs (regenerated from the
  m=10 memmap).  Exactness confirms the law; a residual is NEW m=10 solutions (k=9,10).

TEST 3  (subcommand `invariants`)  -- solution-count law + cheap-invariant scan over the
  full band 97..20000.  Tabulate #PTE-degree-4 orbit-events per prime and test whether
  any CHEAPER arithmetic invariant co-varies with monoprime family membership (the
  resultant discriminator is the verified one; the question is whether something cheaper
  matches): ord_2(p), ord_3(p), (p-1)/32 smoothness, p mod small q, v2(p-1) (recorded
  NOT it), 1 mod 64/128.  Bounded effort; negative results recorded.

Units: subset pairs; divide bulk pair counts by 32 for orbit events (dedup dilation x32).
All measured rows [MEASURED]; the family/arithmetic conjecture it tests is [DERIV].

Usage:
  python3 experiments/pte_discriminator_predict.py fresh
  python3 experiments/pte_discriminator_predict.py padding
  python3 experiments/pte_discriminator_predict.py invariants
Output JSON: SCRATCH/pte_predict_<tag>.json
"""
import sys, os, json, time, math, itertools
from collections import Counter, defaultdict

import numpy as np
from sympy import isprime, primitive_root, symbols, Poly, resultant, ZZ, factorint, n_order

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)
N, B, D0 = 32, 4, 8
X = symbols('x')
_PHI32 = Poly(X**16 + 1, X, domain=ZZ)

# ---------------------------------------------------------------- primes / roots

def band_primes(lo, hi):
    return [p for p in range(lo, hi + 1) if p % N == 1 and isprime(p)]

def h_of(p):
    g = primitive_root(p)
    h = pow(g, (p - 1) // N, p)
    assert pow(h, N // 2, p) != 1, p
    return h

# ---------------------------------------------------------------- memmaps

def nbf_of(m):
    total = math.comb(N, m)
    bad = 0
    for j in range(1, B + 1):
        if j * D0 > m:
            break
        bad += (-1) ** (j + 1) * math.comb(B, j) * math.comb(N - j * D0, m - j * D0)
    return total - bad

def load_bf(m):
    path = os.path.join(SCRATCH, f"bf_combos_n32_m{m}.npy")
    nbf = nbf_of(m)
    assert os.path.getsize(path) == nbf * m, (path, os.path.getsize(path), nbf * m)
    return np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, m)), nbf

# ---------------------------------------------------------------- resultant

def fD_of(M, Mp):
    f = defaultdict(int)
    for e in M: f[e] += 1
    for e in Mp: f[e] -= 1
    return {e: a for e, a in f.items() if a}

def norm_via_resultant(fD):
    fpoly = Poly(sum(a * X**e for e, a in fD.items()), X, domain=ZZ)
    return int(resultant(_PHI32, fpoly))

def classify_resultant(N_val, p):
    """Return (class, v_p, odd_part_factorization dict)."""
    if N_val == 0:
        return "char0", None, {}
    a = abs(N_val)
    v2 = 0
    while a % 2 == 0:
        a //= 2; v2 += 1
    odd = a
    fac = factorint(odd)
    if odd == 1:
        return "pure2power", 0, {}
    vp = fac.get(p, 0)
    other = {q: e for q, e in fac.items() if q != p}
    if vp >= 1 and not other:
        # monoprime: p the sole odd factor
        return ("monoprime" if vp == 2 else "monoprime_offvp"), vp, dict(fac)
    return "composite_shared", vp, dict(fac)

# ---------------------------------------------------------------- syndrome / grouping

CHUNK = 4_000_000

def w4_keys_chunked(bf, nbf, p, h):
    """Memory-light sorted-argument w4 keys: never materialize the full int64 index
    array (that is 5.2 GB for m=10).  Process in CHUNK-row blocks."""
    Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        X0 = Hs[bf[a:b].astype(np.intp)]      # (chunk, m)
        k = X0.sum(axis=1) % p
        Y = X0.copy()
        for _ in range(3):
            Y = (Y * X0) % p
            k = k * p + (Y.sum(axis=1) % p)
        key[a:b] = k
    return key

def w4_key_sorted_with_perm(bf, nbf, idx, p, h):
    """Return keys and the argsort permutation (for recovering members).
    idx may be a precomputed int index array (m=8 fast path) or None (chunked)."""
    if idx is not None:
        Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
        X0 = Hs[idx]
        k = X0.sum(axis=1) % p
        Y = X0.copy()
        for _ in range(3):
            Y = (Y * X0) % p
            k = k * p + (Y.sum(axis=1) % p)
    else:
        k = w4_keys_chunked(bf, nbf, p, h)
    order = np.argsort(k, kind="stable")
    return k, order

def groups_from_keys(k, order):
    ks = k[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    return np.split(order, bnd)

# ---------------------------------------------------------------- pair analysis

def canon_pair_dilation(A, Bs):
    best = None
    for c in range(N):
        rA = tuple(sorted((e + c) % N for e in A))
        rB = tuple(sorted((e + c) % N for e in Bs))
        key = tuple(sorted((rA, rB)))
        if best is None or key < best:
            best = key
    return best

def block_free_set(S):
    return not any(all((r + t * B) in S for t in range(D0)) for r in range(B))

def analyze_prime(p, bf, nbf, idx, m=8, full_res=True, res_cap=None, pairs_cap=None):
    t0 = time.time()
    h = h_of(p)
    k, order = w4_key_sorted_with_perm(bf, nbf, idx, p, h)
    groups = groups_from_keys(k, order)
    # pairs + fibre max
    pairs = []
    maxfib = 1
    for g in groups:
        if len(g) < 2:
            continue
        maxfib = max(maxfib, len(g))
        gl = sorted(int(x) for x in g)
        for i, j in itertools.combinations(gl, 2):
            pairs.append((i, j))
    npairs = len(pairs)
    EU = (nbf * (nbf - 1) // 2) / p ** 4
    r = npairs / EU if EU > 0 else None
    out = dict(p=p, n_pairs=npairs, max_fibre=int(maxfib),
               E_U_pairs=EU, ratio_r=(round(r, 4) if r is not None else None),
               secs=None)
    if npairs == 0:
        out["secs"] = round(time.time() - t0, 2)
        return out, {}
    if pairs_cap is not None and npairs > pairs_cap:
        # gas-bulk giant (r ~ O(1)); skip per-pair loop, record counts only
        out["dilation_orbit_events"] = None
        out["discriminator"] = "not_computed(gas_bulk_too_many_pairs)"
        out["note"] = "npairs > pairs_cap; live-gas prime, not family (see ratio_r)"
        out["secs"] = round(time.time() - t0, 2)
        return out, {}
    # orbit events + k-hist + resultant classification of each distinct event
    events = {}              # canon-rep -> representative (A,Bs)
    khist = Counter()
    for (i, j) in pairs:
        A = tuple(int(x) for x in bf[i]); Bs = tuple(int(x) for x in bf[j])
        khist[len(set(A) ^ set(Bs)) // 2] += 1
        cr = canon_pair_dilation(A, Bs)
        if cr not in events:
            events[cr] = (A, Bs)
    n_events = len(events)
    out["dilation_orbit_events"] = n_events
    out["pairs_per_event"] = round(npairs / n_events, 3)
    out["symdiff_k_hist"] = {int(kk): int(c) for kk, c in sorted(khist.items())}
    # resultants
    ev_classes = Counter()
    ev_detail = {}
    do_res = full_res and (res_cap is None or n_events <= res_cap)
    if do_res:
        for cr, (A, Bs) in events.items():
            fD = fD_of(A, Bs)
            Nv = norm_via_resultant(fD)
            cls, vp, fac = classify_resultant(Nv, p)
            ev_classes[cls] += 1
            # store a couple examples per class
            if ev_classes[cls] <= 2:
                ev_detail.setdefault(cls, []).append(
                    dict(N=Nv, v_p=vp, factor={int(q): int(e) for q, e in fac.items()},
                         k=len(fD) // 2))
        out["event_resultant_classes"] = dict(ev_classes)
        out["event_resultant_examples"] = ev_detail
        # prime-level discriminator verdict
        mono = ev_classes.get("monoprime", 0) + ev_classes.get("monoprime_offvp", 0)
        comp = ev_classes.get("composite_shared", 0)
        char0 = ev_classes.get("char0", 0)
        if mono > 0 and comp == 0:
            out["discriminator"] = "monoprime_saturated"
        elif comp > 0 and mono == 0:
            out["discriminator"] = "composite_shared"
        elif mono > 0 and comp > 0:
            out["discriminator"] = "mixed"
        elif char0 > 0:
            out["discriminator"] = "char0_only"
        else:
            out["discriminator"] = "other"
    else:
        out["discriminator"] = "not_computed(too_many_events)"
    out["secs"] = round(time.time() - t0, 2)
    return out, events

# ---------------------------------------------------------------- cheap invariants

def cheap_invariants(p):
    inv = {}
    inv["v2_pm1"] = int(((p - 1) & -(p - 1)).bit_length() - 1)
    inv["ord_2"] = int(n_order(2, p))
    inv["ord_3"] = int(n_order(3, p)) if p != 3 else None
    inv["p_mod_64"] = p % 64
    inv["p_mod_128"] = p % 128
    inv["p_mod_3"] = p % 3
    inv["p_mod_5"] = p % 5
    inv["p_mod_7"] = p % 7
    q = (p - 1) // 32
    inv["cofactor_qs"] = q
    inv["cofactor_factor"] = {int(a): int(e) for a, e in factorint(q).items()}
    inv["cofactor_is_prime"] = bool(isprime(q))
    inv["ord2_div_by"] = {int(a): int(e) for a, e in factorint(inv["ord_2"]).items()}
    return inv

# ================================================================ TEST 1 / 3

def run_band(lo, hi, tag):
    m = 8
    bf, nbf = load_bf(m)
    idx = bf[:].astype(np.intp)                 # precompute once (672 MB)
    primes = band_primes(lo, hi)
    print(f"[band] {len(primes)} primes = 1 mod 32 in [{lo},{hi}]; N_bf={nbf}")
    results = {}
    t0 = time.time()
    for p in primes:
        res, _ = analyze_prime(p, bf, nbf, idx, m=m, full_res=True, res_cap=40000,
                               pairs_cap=2000)
        res["invariants"] = cheap_invariants(p)
        results[str(p)] = res
        disc = res.get("discriminator", "-")
        print(f"  p={p}: pairs={res['n_pairs']} events={res.get('dilation_orbit_events','-')}"
              f" maxfib={res['max_fibre']} r={res['ratio_r']} disc={disc}"
              f" kh={res.get('symdiff_k_hist','-')} [{res['secs']}s]", flush=True)
        with open(os.path.join(SCRATCH, f"pte_predict_{tag}.json"), "w") as f:
            json.dump(dict(band=[lo, hi], n_primes=len(primes), N_bf=nbf,
                           results=results), f, indent=1)
    print(f"[band] done in {round(time.time()-t0)}s")
    return results

def confusion_and_scan(results, fresh_lo=6000):
    print("\n" + "=" * 70)
    print("CONFUSION MATRIX (fresh band p in (%d, 20000])" % fresh_lo)
    print("=" * 70)
    cm = Counter()
    fresh_rows = []
    for ps, r in results.items():
        p = int(ps)
        if p <= fresh_lo:
            continue
        collides = r["n_pairs"] > 0
        disc = r.get("discriminator", "inert") if collides else "inert"
        census = "collides" if collides else "inert"
        cm[(census, disc)] += 1
        if collides:
            fresh_rows.append((p, r["n_pairs"], r.get("dilation_orbit_events"),
                               r.get("ratio_r"), disc, r.get("symdiff_k_hist")))
    print("cells (census, discriminator) -> count:")
    for kk, v in sorted(cm.items()):
        print(f"   {kk}: {v}")
    print("\nfresh primes that COLLIDE:")
    for row in sorted(fresh_rows):
        print("   p=%d pairs=%d events=%s r=%s disc=%s k=%s" % row)
    if not fresh_rows:
        print("   (none -- the family does NOT persist above p=6000 at m=8)")
    return cm, fresh_rows

# ================================================================ TEST 2 padding

def measured_m10_pairs(p):
    """Directly regenerate the m=10 block-free w4 colliding pairs at p as a set of
    (frozenset A, frozenset B)."""
    bf, nbf = load_bf(10)
    h = h_of(p)
    k, order = w4_key_sorted_with_perm(bf, nbf, None, p, h)   # chunked, memory-light
    groups = groups_from_keys(k, order)
    pairset = set()
    npairs = 0
    for g in groups:
        if len(g) < 2:
            continue
        gl = sorted(int(x) for x in g)
        for i, j in itertools.combinations(gl, 2):
            A = frozenset(int(x) for x in bf[i]); Bs = frozenset(int(x) for x in bf[j])
            pairset.add(frozenset((A, Bs)))
            npairs += 1
    return pairset, npairs

def padding_law(p):
    print("=" * 70)
    print(f"TEST 2: padding law at p={p}")
    print("=" * 70)
    # m=8 colliding pairs
    bf8, nbf8 = load_bf(8)
    h = h_of(p)
    k, order = w4_key_sorted_with_perm(bf8, nbf8, None, p, h)   # chunked
    groups = groups_from_keys(k, order)
    m8pairs = []
    for g in groups:
        if len(g) < 2:
            continue
        gl = sorted(int(x) for x in g)
        for i, j in itertools.combinations(gl, 2):
            m8pairs.append((frozenset(int(x) for x in bf8[i]),
                            frozenset(int(x) for x in bf8[j])))
    n_m8 = len(m8pairs)
    # combinatorial prediction ignoring block-free / overcount
    khist8 = Counter()
    naive = 0
    for A, Bs in m8pairs:
        union = A | Bs
        s = len(union)
        khist8[len(A ^ Bs) // 2] += 1
        naive += math.comb(N - s, 2)
    # exact padded set (block-free enforced), deduped
    padded = set()
    for A, Bs in m8pairs:
        union = A | Bs
        free = [e for e in range(N) if e not in union]
        for c1, c2 in itertools.combinations(free, 2):
            A2 = A | {c1, c2}; B2 = Bs | {c1, c2}
            if block_free_set(A2) and block_free_set(B2):
                padded.add(frozenset((frozenset(A2), frozenset(B2))))
    # measured m=10 pairs
    measured, n_meas = measured_m10_pairs(p)
    inter = padded & measured
    new_only = measured - padded
    pad_not_meas = padded - measured
    print(f"  m=8 colliding pairs: {n_m8}  (k-hist {dict(sorted(khist8.items()))})")
    print(f"  naive padding count sum C(32-|union|,2) (no bf, w/ overcount): {naive}")
    print(f"  distinct block-free padded m=10 pairs: {len(padded)}")
    print(f"  MEASURED m=10 colliding pairs:          {n_meas}  (distinct {len(measured)})")
    print(f"  intersection (padded == measured):      {len(inter)}")
    print(f"  measured NOT from padding (NEW m=10 sols): {len(new_only)}"
          f"  = {len(new_only)/32:.3f} orbit-events")
    print(f"  padded NOT measured (should be 0):      {len(pad_not_meas)}")
    verdict = ("EXACT" if not new_only and not pad_not_meas
               else f"padding+{len(new_only)} new sols" if not pad_not_meas
               else "MISMATCH")
    print(f"  VERDICT: {verdict}")
    res = dict(p=p, m8_pairs=n_m8, m8_khist=dict(sorted(khist8.items())),
               naive_padding=naive, distinct_padded=len(padded),
               measured_m10=n_meas, intersection=len(inter),
               new_m10_solutions=len(new_only),
               new_m10_orbit_events=len(new_only) / 32.0,
               padded_not_measured=len(pad_not_meas), verdict=verdict)
    with open(os.path.join(SCRATCH, f"pte_predict_padding_{p}.json"), "w") as f:
        json.dump(res, f, indent=1)
    return res

# ---------------------------------------------------------------- main

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "fresh"
    if cmd == "fresh":
        results = run_band(97, 20000, "fullband")
        confusion_and_scan(results, fresh_lo=6000)
    elif cmd == "padding":
        targets = [int(x) for x in sys.argv[2:]] or [1249, 2273]
        allres = {}
        for p in targets:
            allres[p] = padding_law(p)
        with open(os.path.join(SCRATCH, "pte_predict_padding.json"), "w") as f:
            json.dump(allres, f, indent=1)
    elif cmd == "invariants":
        # assumes fresh already ran; loads full-band json and scans
        path = os.path.join(SCRATCH, "pte_predict_fullband.json")
        results = json.load(open(path))["results"]
        confusion_and_scan(results, fresh_lo=6000)
    else:
        raise SystemExit(f"unknown subcommand {cmd}")
