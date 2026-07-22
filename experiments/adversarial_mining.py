#!/usr/bin/env python3
"""
adversarial_mining.py -- can an adversary MINE a defective (exceptional) prime on
purpose, and disguise it as deployment-grade?  (2026-07-22, adversarial-parameter agent.)

Defensive-security study.  We INVERT the resultant discriminator of
notes/pte_bridge_and_pure_products.md:

    p is an exceptional (defective) prime  <=>  there is a block-free +/-1 window-w
    difference f_D on mu_n with  N = Res(Phi_n, f_D) = +/- 2^a * p^{ceil(w/2)}
    (monoprime-saturated: p the SOLE odd prime factor).

The discriminator is normally run FORWARD (given p, look for a monoprime f_D).  The
adversary runs it BACKWARD: enumerate cyclotomic pair-resultants N = Res(Phi_32, f_D)
over +/-1 differences f_D and factor them; every odd prime divisor with the monoprime
saturation pattern is a *candidate defective prime* -- found WITHOUT ever testing that
prime.  This script measures:

  * density of minable defective primes per bit-size band,
  * the maximum bit-size reachable at n=32 (the "disguise ceiling"),
  * whether ANY minable prime also carries the deployment disguise
    (two-adicity v2(p-1) >= 27, Solinas reduction shape 2^a +/- 2^b + 1).

Exact resultant: reduce f_D mod Phi_32 = x^16+1 (x^16 = -1) to an integer g of degree
< 16, then N = Res(x^16+1, g) = det(negacyclic multiplication-by-g matrix), computed by
fraction-free Bareiss (exact integer, verified == sympy.resultant, ~0.19 ms).

Subcommands:
  mine [Kmin Kmax SAMPLES]   Monte-Carlo over +/-1 differences of each k in [Kmin,Kmax];
                             SAMPLES per k.  Tally distinct monoprime primes, bit-bands,
                             disguise flags.  (default 3 9 40000)
  ceiling                    The archimedean disguise ceiling log2 p_max(n,w) table
                             + enumeration-cost estimate to reach deployment bit-size.

Output: SCRATCH/adversarial_mining_<tag>.json
Units: distinct primes; a "monoprime config" is one f_D whose Res is 2^a*p^e, p sole odd.
All Monte-Carlo rows [MEASURED (sampled)]; the ceiling table [COMPUTED].
"""
import sys, os, json, time, math, random
from collections import Counter, defaultdict
from sympy import factorint, isprime

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)
N = 32
HALF = N // 2  # 16 = deg Phi_32

# ------------------------------------------------------------------ exact resultant
def res_fast(pos, neg):
    """N = Res(Phi_32, f_D), f_D = sum_{e in pos} x^e - sum_{e in neg} x^e.
    Exact integer via negacyclic norm / Bareiss determinant."""
    g = [0] * HALF
    for e in pos:
        ee = e % N; s = 1
        if ee >= HALF: ee -= HALF; s = -1
        g[ee] += s
    for e in neg:
        ee = e % N; s = 1
        if ee >= HALF: ee -= HALF; s = -1
        g[ee] -= s
    # negacyclic multiplication matrix M[i][j] = coeff of x^i in x^j * g mod x^16+1
    a = [[0] * HALF for _ in range(HALF)]
    for j in range(HALF):
        for i in range(HALF):
            idx = i - j; sgn = 1
            if idx < 0: idx += HALF; sgn = -1
            a[i][j] = sgn * g[idx]
    n = HALF; sign = 1; prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if a[r][k] != 0), None)
            if sw is None: return 0
            a[k], a[sw] = a[sw], a[k]; sign = -sign
        akk = a[k][k]
        for i in range(k + 1, n):
            aik = a[i][k]
            row_i = a[i]; row_k = a[k]
            for j in range(k + 1, n):
                row_i[j] = (row_i[j] * akk - aik * row_k[j]) // prev
        prev = akk
    return sign * a[n - 1][n - 1]

# ------------------------------------------------------------------ classify
def classify(Nv):
    """Return (kind, p, v_p, v2) for a resultant value.
    kind in {char0, pure2, monoprime, composite}. p is the sole odd prime if monoprime."""
    if Nv == 0:
        return ("char0", None, None, None)
    a = abs(Nv); v2 = 0
    while a % 2 == 0:
        a //= 2; v2 += 1
    if a == 1:
        return ("pure2", None, None, v2)
    fac = factorint(a)
    if len(fac) == 1:
        p = next(iter(fac)); return ("monoprime", p, fac[p], v2)
    return ("composite", None, None, v2)

# ------------------------------------------------------------------ deployment disguise
def is_solinas(p):
    """True if p = 2^a + s*2^b + 1-ish has a sparse signed-binary form 2^a +/- 2^b (+/-1).
    Test: p, p-1, p+1 each expressible with <= 3 nonzero signed bits (NAF weight <=3)."""
    def naf_weight(x):
        w = 0
        while x:
            if x & 1:
                w += 1
                if x & 2: x += 1   # -1 digit
            x >>= 1
        return w
    return any(naf_weight(p + d) <= 3 for d in (-1, 0, 1))

def v2p1(p):
    q = p - 1; v = 0
    while q % 2 == 0:
        q //= 2; v += 1
    return v

# ------------------------------------------------------------------ mine
def order32_root(p):
    """least h of multiplicative order 32 mod p (p = 1 mod 32)."""
    from sympy import primitive_root
    g = primitive_root(p)
    return pow(g, (p - 1) // N, p)

def is_genuine_defect(pos, neg, p):
    """True iff f_D is a GENUINE window-w=4 collision mod p: f_D(h^j)=0 mod p for
    j=1..4 (the FULL window, incl. even freqs 2,4 which Res(Phi_32,.) does NOT see).
    v_p=2 monoprime is necessary (odd freqs {1,3}); this adds the even-freq check."""
    if p % N != 1:
        return False
    h = order32_root(p)
    Hpow = [pow(h, e, p) for e in range(N)]
    for j in range(1, 5):
        s = 0
        for e in pos: s = (s + pow(Hpow[e % N], j, p))
        for e in neg: s = (s - pow(Hpow[e % N], j, p))
        if s % p != 0:
            return False
    return True

def mine(kmin, kmax, samples):
    random.seed(20260722)
    t0 = time.time()
    # per prime: which k's, config count, example N, v_p seen, genuine-defect flag
    prime_hits = defaultdict(lambda: {"ks": set(), "n_configs": 0, "example_N": None,
                                      "vps": set(), "genuine": False, "vp2_configs": 0})
    per_k = {}
    for k in range(kmin, kmax + 1):
        kc = Counter(); vpc = Counter()
        distinct_here = set(); genuine_here = set()
        seen_fd = set(); tries = 0; done = 0
        elts = list(range(N))
        while done < samples and tries < samples * 6:
            tries += 1
            sup = random.sample(elts, 2 * k)
            pos = tuple(sorted(sup[:k])); neg = tuple(sorted(sup[k:]))
            key = (pos, neg)
            if key in seen_fd:
                continue
            seen_fd.add(key); done += 1
            Nv = res_fast(pos, neg)
            kind, p, vp, v2 = classify(Nv)
            kc[kind] += 1
            if kind == "monoprime":
                vpc[vp] += 1
                distinct_here.add(p)
                h = prime_hits[p]
                h["ks"].add(k); h["n_configs"] += 1; h["vps"].add(vp)
                if h["example_N"] is None: h["example_N"] = Nv
                # genuine defect requires v_p = ceil(w/2)=2 AND full-window collision
                if vp == 2:
                    h["vp2_configs"] += 1
                    if not h["genuine"] and is_genuine_defect(pos, neg, p):
                        h["genuine"] = True; genuine_here.add(p)
                    elif h["genuine"]:
                        genuine_here.add(p)
        per_k[k] = {"sampled": done, "class_counts": dict(kc),
                    "vp_hist_monoprime": {str(v): c for v, c in sorted(vpc.items())},
                    "distinct_monoprimes": len(distinct_here),
                    "distinct_genuine_defects": len(genuine_here)}
        print(f"  k={k}: sampled={done} mono={kc['monoprime']} vp_hist={dict(vpc)} "
              f"distinct_mono={len(distinct_here)} GENUINE_defects={len(genuine_here)} "
              f"[{round(time.time()-t0)}s]", flush=True)
    # summarize primes: bit-band histogram, split (=1 mod 32) filter, disguise
    band = Counter(); split_band = Counter()
    disguise_candidates = []
    max_p = 0; max_split_p = 0
    prime_table = []
    for p, h in prime_hits.items():
        b = p.bit_length()
        band[b] += 1
        split = (p % N == 1)
        if split:
            split_band[b] += 1
            max_split_p = max(max_split_p, p)
        max_p = max(max_p, p)
        v2 = v2p1(p); sol = is_solinas(p)
        rec = {"p": int(p), "bits": b, "split_1mod32": split, "v2_pm1": v2,
               "solinas": sol, "ks": sorted(h["ks"]), "n_configs": h["n_configs"],
               "vp": h["min_vp"], "example_N_factored": str(factorint(abs(h["example_N"])))}
        prime_table.append(rec)
        # deployment disguise = high two-adicity AND solinas AND >= 24 bits
        if v2 >= 20 or (sol and b >= 20):
            disguise_candidates.append(rec)
    prime_table.sort(key=lambda r: -r["p"])
    out = {
        "n": N, "w": 4, "kmin": kmin, "kmax": kmax, "samples_per_k": samples,
        "per_k": per_k,
        "n_distinct_monoprimes": len(prime_hits),
        "n_split_monoprimes": sum(1 for p in prime_hits if p % N == 1),
        "max_monoprime": int(max_p), "max_split_monoprime": int(max_split_p),
        "max_monoprime_bits": int(max_p).bit_length() if max_p else 0,
        "bit_band_hist": {str(b): c for b, c in sorted(band.items())},
        "split_bit_band_hist": {str(b): c for b, c in sorted(split_band.items())},
        "disguise_candidates": disguise_candidates,
        "top_primes": prime_table[:40],
        "secs": round(time.time() - t0, 1),
    }
    with open(os.path.join(SCRATCH, "adversarial_mining_mine.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\n=== MINING SUMMARY (n=32, w=4) ===")
    print(f"distinct monoprime candidate primes: {out['n_distinct_monoprimes']} "
          f"({out['n_split_monoprimes']} split =1 mod 32)")
    print(f"max monoprime: {out['max_monoprime']} ({out['max_monoprime_bits']} bits); "
          f"max SPLIT monoprime: {out['max_split_monoprime']}")
    print(f"split bit-band histogram: {out['split_bit_band_hist']}")
    print(f"deployment-disguise candidates (v2>=20 or solinas>=20bit): "
          f"{len(disguise_candidates)}")
    for r in disguise_candidates[:10]:
        print("   ", r)
    # did we recover the known family?
    fam = {1217, 1249, 2113, 2273, 2657}
    hit = sorted(fam & set(prime_hits))
    print(f"known exceptional family {sorted(fam)} recovered by mining: {hit}")
    return out

# ------------------------------------------------------------------ ceiling
def ceiling():
    """log2 p_max(n,w) = (n / (4*ceil(w/2))) * log2(2n), the archimedean disguise ceiling
    from |N| <= (2k)^{n/4}, k <= n, N = 2^a p^{ceil(w/2)}.  Deployment targets:
    BabyBear 2^31 (31 bits), Goldilocks 2^64.  Report the (n,w) at which 2^31 and 2^64
    first become reachable, and the enumeration cost (# +/-1 differences to sift)."""
    rows = []
    targets = {"BabyBear-31": 31, "Goldilocks-64": 64}
    for w in (4, 6, 8):
        for n in (32, 64, 128, 256, 1024, 4096, 2**16, 2**20):
            cw = math.ceil(w / 2)
            # k can be up to n (m=n/2 disjoint); ceiling uses k=n
            log2_pmax = (n / (4 * cw)) * math.log2(2 * n)
            # number of +/-1 differences with support ~ 2k needed to *express* p ~ 2^B:
            # need C(n, k) * 2^k >= p^w for a window-vanishing solution mod p to plausibly
            # exist (w linear constraints mod p); k solves this.
            rows.append({"n": n, "w": w, "log2_pmax_ceiling": round(log2_pmax, 1),
                         "reaches_babybear_31": log2_pmax >= 31,
                         "reaches_goldilocks_64": log2_pmax >= 64})
    # first (n) reaching each target at w=4
    print("=== DISGUISE CEILING  log2 p_max = (n/(4*ceil(w/2))) log2(2n) ===")
    print(f"{'w':>3} {'n':>8} {'log2_pmax':>10}  BB31  G64")
    for r in rows:
        print(f"{r['w']:>3} {r['n']:>8} {r['log2_pmax_ceiling']:>10.1f}"
              f"   {'Y' if r['reaches_babybear_31'] else '.'}   "
              f"{'Y' if r['reaches_goldilocks_64'] else '.'}")
    # constraint-count feasibility: to *make a chosen p exceptional* need a +/-1 low-weight
    # solution to w window constraints mod p; density argument C(n,s)2^s >= p^w.
    print("\n=== TARGETED-CONSTRUCTION feasibility (make a GIVEN deployment prime defective) ===")
    print("need a block-free +/-1 f_D with f_D(h^j)=0 mod p, j=1..w  (w constraints mod p)")
    print("counting heuristic: solutions plausible only if C(n,2k)*2^{2k} >~ p^w")
    for (name, B) in targets.items():
        print(f"  target {name} (p ~ 2^{B}, w=4 -> p^4 ~ 2^{4*B}):")
        for n in (32, 1024, 2**16, 2**20):
            # largest attainable log2(C(n,2k)2^{2k}) at 2k<=n : maximize at 2k=n/... just use full
            best = 0
            for twok in range(2, n + 1, max(1, n // 64)):
                val = math.lgamma(n + 1) - math.lgamma(twok + 1) - math.lgamma(n - twok + 1)
                val = val / math.log(2) + twok
                best = max(best, val)
            feasible = best >= 4 * B
            print(f"     n={n:>7}: max log2(configs)={best:8.1f}  vs p^4=2^{4*B}  "
                  f"-> {'FEASIBLE' if feasible else 'INFEASIBLE (ceiling blocks)'}")
    out = {"ceiling_rows": rows}
    with open(os.path.join(SCRATCH, "adversarial_mining_ceiling.json"), "w") as f:
        json.dump(out, f, indent=1)
    return out

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "mine"
    if cmd == "mine":
        a = [int(x) for x in sys.argv[2:]]
        kmin = a[0] if len(a) > 0 else 3
        kmax = a[1] if len(a) > 1 else 9
        samp = a[2] if len(a) > 2 else 40000
        mine(kmin, kmax, samp)
    elif cmd == "ceiling":
        ceiling()
    else:
        raise SystemExit(f"unknown subcommand {cmd}")
