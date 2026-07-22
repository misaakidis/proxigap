#!/usr/bin/env python3
"""field_search_artifacts.py -- systematic FIELD SEARCH for the two artifacts
(Diamantane compressor, Crystalline STARK) of the "Information Crystals" paper.

Answers the user question "can we find a better field? potentially different for
Diamantane and Crystalline?" under the adopted resolution:

  * one BASE field chosen at the Diamantane optimum -- the minimal prime just
    above the melting curve (norm rigidity theorem, audit_norm_per_rung_PROMOTED.md):
        log2 p  >  (1/(2*gamma)) * (1 + log2 K)          [full / uniform form]
    with the low-weight (m-lens) refinement (positivity_fourth_class_and_m_lens.md,
    deployed_field_design_and_ledger.md sec 2):
        gamma*(m) = (2 + log2 min(m, n-m)) / (2 * log2 p)   [ = (1 + log2 K)/(2 log2 p), K=2w ]
  * plus the cheapest EXTENSION F_{p^k} giving Crystalline its soundness target
    (base-vs-extension lever: base governs Lambda_max / gamma*, extension governs
    the union-bound term n/|F_e| and the log2|K| commit cap).

Canon terms (paper_terminology_policy.md Amendments 5-6): decimation step, layer,
round, melting curve, condensate index. NO "rung".

Deps: sympy (isprime, factorint), math. Run: python3 experiments/field_search_artifacts.py
Sections mirror the 5 task items; each prints a labelled block the note transcribes.
"""

from math import log2, comb, ceil, gcd
from sympy import isprime, factorint

# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------

def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v

def H(mu):
    if mu <= 0 or mu >= 1:
        return 0.0
    return -mu * log2(mu) - (1 - mu) * log2(1 - mu)

GAMMA_J_HALF = 0.5 ** 0.5 - 0.5   # Johnson gap-to-capacity at rho = 1/2 = 0.2071...

# Known-field anchors (deployed_field_design_and_ledger.md sec 1.2)
BABYBEAR  = 15 * 2**27 + 1          # 2^31 - 2^27 + 1
KOALABEAR = 127 * 2**24 + 1        # 2^31 - 2^24 + 1
GOLDILOCKS = 2**64 - 2**32 + 1     # Solinas
M31 = 2**31 - 1                    # Mersenne (v2(p-1)=1, no mult domain)

# ----------------------------------------------------------------------------
# 1. reduction cost / datapath classifier
# ----------------------------------------------------------------------------

def sbox_exponent(p):
    """smallest d>=3 with gcd(d, p-1)=1 (x->x^d a permutation)."""
    d = 3
    while gcd(d, p - 1) != 1:
        d += 2
    return d

def as_solinas(p):
    """Return (a, b, sign) if p = 2^a +/- 2^b + 1 with a>b>=0, else None.
    Solinas/Goldilocks-like: reduction is a handful of shifts+adds, no Montgomery.
    We test the two-term signed-binary forms that cover Goldilocks (2^64-2^32+1)
    and BabyBear/KoalaBear (2^31-2^27+1, 2^31-2^24+1)."""
    for a in range(1, 130):
        for b in range(0, a):
            if p == 2**a - 2**b + 1:
                return (a, b, -1)
            if p == 2**a + 2**b + 1:
                return (a, b, +1)
    return None

def proth_form(p):
    """Return (k, m) with p = k*2^m + 1, k odd, m maximal (= v2(p-1))."""
    m = v2(p - 1)
    k = (p - 1) >> m
    return (k, m)

def reduction_cost_class(p):
    """Classify modular-reduction cost. Returns (class, shifts_adds_estimate, montgomery_friendly).
    - 'Solinas': 2^a +/- 2^b + 1 -> reduce a double-width product by folding the top
      limb with 1-2 shifts and 1-2 add/subs (Goldilocks: ~3 shift+add+sub).
    - 'Proth-Montgomery': k*2^m+1 with k not tiny -> generic Montgomery/Barrett
      (~2 mul + 1 shift + 1 add per reduction word). Montgomery-friendly (odd p).
    - 'Proth-special': k*2^m+1 with k VERY small (k<=3) and reduction can exploit the
      shape a bit, still essentially Montgomery-class on multi-word.
    All odd primes are Montgomery-friendly; Solinas ones don't NEED Montgomery."""
    sol = as_solinas(p)
    if sol is not None:
        a, b, sign = sol
        # shift+add ops: split product into hi/lo at bit a, fold hi via 2^a == 2^b -/+ ... + carries
        # empirically Goldilocks needs ~3 add/sub + 2 shifts; a single-term extra costs +1 each.
        ops = 3 if b > 0 else 2
        return ("Solinas", ops, True)
    k, m = proth_form(p)
    if k <= 3:
        return ("Proth-special", None, True)
    return ("Proth-Montgomery", None, True)

def datapath_fit(logp):
    """Datapath classification.
    - 32-bit lane w/ lazy-reduction headroom: needs width <= 31 (leaves >=1 bit so
      two unreduced adds don't overflow a 32-bit lane; the Plonky3 '31-bit not 32-bit'
      rule) -- BEST for AVX2/AVX-512/NEON widening-multiply lanes.
    - fits 32-bit lane (no headroom): width in (31, 32].
    - fits 64-bit single word: width <= 64.
    - multi-word (2 machine words): width > 64."""
    if logp <= 31.0:
        return "32-bit lane + lazy headroom"
    if logp <= 32.0:
        return "32-bit lane (no lazy headroom)"
    if logp <= 63.0:
        return "64-bit word + lazy headroom"
    if logp <= 64.0:
        return "64-bit word (no lazy headroom)"
    return "multi-word (>=2 words)"

# ----------------------------------------------------------------------------
# 1. ENUMERATE NTT-friendly primes
# ----------------------------------------------------------------------------

def enumerate_primes(min_bits=15, max_bits=128, min_two_adic=27,
                     k_max=255, verbose=False):
    """Enumerate primes of shape k*2^m+1 (k small odd) and 2^a - 2^b + 1,
    with two-adicity v2(p-1) >= min_two_adic and min_bits <= log2 p <= max_bits."""
    found = {}   # p -> record

    # Proth k*2^m + 1
    for m in range(min_two_adic, max_bits + 2):
        for k in range(1, k_max + 1, 2):
            p = k * 2**m + 1
            lb = log2(p)
            if lb < min_bits or lb > max_bits:
                continue
            if not isprime(p):
                continue
            if v2(p - 1) < min_two_adic:
                continue
            found[p] = record_for(p)

    # 2^a - 2^b + 1 (and + form) Solinas/Goldilocks-like
    for a in range(min_bits, max_bits + 1):
        for b in range(1, a):
            for sign in (-1, +1):
                p = 2**a + sign * 2**b + 1
                if p < 2:
                    continue
                lb = log2(p)
                if lb < min_bits or lb > max_bits:
                    continue
                if not isprime(p):
                    continue
                if v2(p - 1) < min_two_adic:
                    continue
                found[p] = record_for(p)

    return dict(sorted(found.items()))

def record_for(p):
    k, m = proth_form(p)
    cls, ops, monty = reduction_cost_class(p)
    logp = log2(p)
    return {
        "p": p,
        "log2p": logp,
        "bits": ceil(logp),
        "v2": v2(p - 1),
        "proth_k": k,
        "proth_m": m,
        "sbox_d": sbox_exponent(p),
        "red_class": cls,
        "red_ops": ops,
        "datapath": datapath_fit(logp),
        "montgomery": monty,
        "solinas": as_solinas(p),
    }

# ----------------------------------------------------------------------------
# 2. DIAMANTANE OPTIMUM
# ----------------------------------------------------------------------------

def melting_min_full(n, w):
    """Full/uniform melting-curve minimum log2 p for a weight-w config, LITERAL task
    form: gamma = w/n, K = min(2w, n) (difference of two weight-w sets), absorbed
    threshold log2 p > (1/(2 gamma))(1 + log2 K).  This is the fully-uniform reading;
    for a fixed-weight (sparse) source it is dominated by the m-lens value below."""
    gamma = w / n
    K = min(2 * w, n)
    return (1.0 / (2 * gamma)) * (1 + log2(K)), gamma, K

def melting_min_mlens(n, w, gamma_target=GAMMA_J_HALF):
    """m-lens (low-weight-resolved) melting-curve minimum: the minimal log2 p whose
    covered past-Johnson strip (gamma*(m), gamma_J) is NON-EMPTY at weight w, i.e.
        gamma*(m) = (2 + log2 min(w, n-w)) / (2 log2 p) < gamma_target.
    Equivalent to (1/(2 gamma_target))(1 + log2 K) with K = 2w. This is the operative
    Diamantane melting curve for a fixed-weight source (audit sec: even BabyBear covers
    its low-weight sector)."""
    mw = min(w, n - w)
    return (2 + log2(mw)) / (2 * gamma_target)

def condensate_index_bits(n, w):
    """log2 of the condensate index Lambda_0 = C(B, w/d0), d0 = least 2-power > w,
    B = n/d0 (audit_norm_per_rung_PROMOTED.md; = the char-0 coset-exchange class count).
    Uses C(B, w/d0) when d0 | w else the char-0 max C(B, floor(B/2)) upper bound."""
    d0 = 1
    while d0 <= w:
        d0 *= 2
    B = n // d0
    if w % d0 == 0 and (w // d0) <= B:
        lam0 = comb(B, w // d0)
    else:
        lam0 = comb(B, B // 2)
    return (log2(lam0) if lam0 > 1 else 0.0), d0, B

def diamantane_report(points, primes):
    """For each (n,w): melting minima, 2-3 smallest admissible enumerated primes,
    Diamantane cost and overhead ratios."""
    out = []
    for (n, w) in points:
        logn = log2(n)
        full_min, gamma_full, Kfull = melting_min_full(n, w)
        mlens_min = melting_min_mlens(n, w)
        lam0_bits, d0, B = condensate_index_bits(n, w)
        # source optima
        src_sparse = w * (0)  # filled per prime (depends on log2 p)
        pos_only = log2(comb(n, w))
        # admissible enumerated primes: v2 >= logn AND log2 p >= mlens_min
        adm = [r for r in primes.values()
               if r["v2"] >= logn and r["log2p"] >= mlens_min]
        adm.sort(key=lambda r: r["log2p"])
        picks = adm[:3]
        rec = {
            "n": n, "w": w, "logn": logn, "gamma_wn": w / n,
            "full_min": full_min, "K_full": Kfull,
            "mlens_min": mlens_min, "lam0_bits": lam0_bits, "d0": d0, "B": B,
            "pos_only": pos_only, "picks": [], "w3_54": w**3 / 54.0,
        }
        for r in picks:
            lp = r["log2p"]
            D = w * lp + lam0_bits                     # Diamantane output length (bits)
            src_sparse = w * (lp + log2(n / w))        # sparse F_p-vector entropy
            rec["picks"].append({
                "p": r["p"], "log2p": lp, "v2": r["v2"], "bits": r["bits"],
                "red_class": r["red_class"], "datapath": r["datapath"],
                "sbox_d": r["sbox_d"],
                "D_bits": D,
                "overhead_vs_sparse": D / src_sparse,
                "overhead_vs_posonly": D / pos_only,
            })
        # also evaluate the two DEFAULTS at this point (if admissible-or-not)
        for name, p in [("BabyBear", BABYBEAR), ("Goldilocks", GOLDILOCKS)]:
            lp = log2(p)
            adm_ok = (v2(p - 1) >= logn) and (lp >= mlens_min)
            D = w * lp + lam0_bits
            src_sparse = w * (lp + log2(n / w))
            rec.setdefault("defaults", []).append({
                "name": name, "log2p": lp, "v2": v2(p - 1),
                "admissible": adm_ok,
                "D_bits": D,
                "overhead_vs_sparse": D / src_sparse,
                "overhead_vs_posonly": D / pos_only,
            })
        out.append(rec)
    return out

# ----------------------------------------------------------------------------
# 3. CRYSTALLINE EXTENSION
# ----------------------------------------------------------------------------

def is_qth_power(c, p, q):
    return pow(c, (p - 1) // q, p) == 1

def binomial_irreducible_exists(p, k, c_max=64):
    """Does x^k - c irreducible over F_p exist for some small c? (Lidl-Niederreiter
    Thm 3.75): x^k - c irreducible over F_q iff (i) every prime r | k has c NOT an
    r-th power, and (ii) if 4 | k then q == 1 (mod 4). Return smallest such c or None."""
    prime_factors = list(factorint(k).keys())
    if 4 % 4 == 0 and (k % 4 == 0) and (p % 4 != 1):
        return None
    for c in range(2, c_max):
        if c % p == 0:
            continue
        ok = all(not is_qth_power(c, p, r) for r in prime_factors)
        if ok:
            return c
    return None

def karatsuba_mults(k):
    """Base-field multiply count for one degree-k extension multiply, best small-k
    bilinear ranks (Montgomery/Karatsuba/Toom-Cook), then reduction is ~linear (free
    at this granularity). Estimates; power-of-two use exact Karatsuba 3^log2 k."""
    table = {1: 1, 2: 3, 3: 6, 4: 9, 5: 13, 6: 17, 7: 22, 8: 27,
             9: 34, 10: 40, 11: 48, 12: 54, 13: 63, 14: 70, 15: 79, 16: 81}
    if k in table:
        return table[k]
    # fallback ~ k^log2(3)
    return round(k ** 1.585)

def crystalline_report(base_primes, targets=(100, 128)):
    out = []
    for name, p in base_primes:
        lp = log2(p)
        rec = {"name": name, "p": p, "log2p": lp, "targets": {}}
        for T in targets:
            # tol: a field within ~1 bit of 2^T meets the T-bit soundness target in
            # deployment (Goldilocks p^2 = 2^127.99 IS the deployed ~2^128 extension).
            k = max(2, ceil(T / lp - 1e-2))
            c = binomial_irreducible_exists(p, k)
            rec["targets"][T] = {
                "k": k, "pk_bits": k * lp,
                "binomial_c": c,
                "binomial_ok": c is not None,
                "mults_karatsuba": karatsuba_mults(k),
                "mults_school": k * k,
            }
        out.append(rec)
    return out

# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

def main():
    print("=" * 78)
    print("FIELD SEARCH FOR THE TWO ARTIFACTS  (Diamantane base + Crystalline extension)")
    print("=" * 78)

    # --- 1. enumeration -----------------------------------------------------
    print("\n[1] NTT-FRIENDLY PRIME ENUMERATION  (shapes k*2^m+1, 2^a-2^b+1; v2>=27; 15..128 bits)")
    primes = enumerate_primes(15, 128, 27, k_max=255)
    print(f"    total primes found: {len(primes)}")
    print(f"    {'log2p':>7} {'bits':>4} {'v2':>3} {'k(Proth)':>9} {'sbox':>4} "
          f"{'red_class':>17} {'datapath':>30}")
    # show a representative slice: all <=34 bits, all Solinas, all v2>=60, plus anchors
    show = []
    for p, r in primes.items():
        if (r["log2p"] <= 34 or r["red_class"] == "Solinas" or r["v2"] >= 60
                or abs(r["log2p"] - 128) < 1.0):
            show.append(r)
    for r in show:
        sol = f" ={r['solinas']}" if r["solinas"] else ""
        print(f"    {r['log2p']:7.2f} {r['bits']:4d} {r['v2']:3d} {r['proth_k']:9d} "
              f"{r['sbox_d']:4d} {r['red_class']:>17} {r['datapath']:>30}{sol}")

    print("\n    anchors (for reference):")
    for name, p in [("BabyBear", BABYBEAR), ("KoalaBear", KOALABEAR),
                    ("Goldilocks", GOLDILOCKS), ("M31", M31)]:
        r = record_for(p)
        print(f"      {name:11s} log2p={r['log2p']:.3f} v2={r['v2']:3d} "
              f"sbox=x^{r['sbox_d']} red={r['red_class']} dp='{r['datapath']}'")

    # --- 2. Diamantane optimum ---------------------------------------------
    print("\n[2] DIAMANTANE OPTIMUM  (melting-curve minimum log2 p; smallest admissible primes)")
    print(f"    (Johnson gap gamma_J @ rho=1/2 = {GAMMA_J_HALF:.4f})")
    points = [(2**16, 2**6), (2**20, 2**8), (2**20, 2**10), (2**24, 2**12)]
    dia = diamantane_report(points, primes)
    for rec in dia:
        print(f"\n    (n=2^{int(rec['logn'])}, w={rec['w']}):  gamma=w/n={rec['gamma_wn']:.3g}, "
              f"K<=w^3/54={rec['w3_54']:.0f}, d0={rec['d0']}, B={rec['B']}, "
              f"log2 Lambda0={rec['lam0_bits']:.2f}")
        print(f"      melting-min log2 p  full/uniform (gamma=w/n): {rec['full_min']:.1f} bits "
              f"[dominated -- fixed-weight source uses m-lens]")
        print(f"      melting-min log2 p  m-LENS (operative): {rec['mlens_min']:.2f} bits   "
              f"pos-only optimum log2 C(n,w)={rec['pos_only']:.1f} bits")
        print(f"      smallest admissible enumerated primes (v2>=log2 n, log2 p>=m-lens min):")
        for pk in rec["picks"]:
            print(f"        p={pk['p']:>20d}  log2p={pk['log2p']:6.2f} v2={pk['v2']:3d} "
                  f"x^{pk['sbox_d']} {pk['red_class']:>17}  D={pk['D_bits']:.0f}b  "
                  f"ovh/sparse={pk['overhead_vs_sparse']:.3f} ovh/pos={pk['overhead_vs_posonly']:.3f}")
        for dv in rec["defaults"]:
            print(f"        [{dv['name']:10s}] log2p={dv['log2p']:.2f} v2={dv['v2']} "
                  f"admissible={dv['admissible']}  D={dv['D_bits']:.0f}b "
                  f"ovh/sparse={dv['overhead_vs_sparse']:.3f} ovh/pos={dv['overhead_vs_posonly']:.3f}")

    # --- 3. Crystalline extension ------------------------------------------
    print("\n[3] CRYSTALLINE EXTENSION  (minimal k for p^k >= 2^100, 2^128; binomial; Karatsuba cost)")
    # base candidates: the defaults + the Diamantane winners at the largest point + a 2^128 native
    base_candidates = [
        ("BabyBear", BABYBEAR),
        ("KoalaBear", KOALABEAR),
        ("Goldilocks", GOLDILOCKS),
    ]
    # add the smallest admissible Diamantane winner from the 2^24 point, and a couple enum primes
    p24 = dia[-1]["picks"][0]["p"] if dia[-1]["picks"] else None
    if p24 and all(p24 != bp for _, bp in base_candidates):
        base_candidates.append((f"Dia-winner(2^24)", p24))
    # a native ~2^128 candidate from the ledger
    if isprime(21 * 2**124 + 1):
        base_candidates.append(("21*2^124+1 (native 2^128)", 21 * 2**124 + 1))
    cry = crystalline_report(base_candidates)
    for rec in cry:
        print(f"\n    base {rec['name']} (log2p={rec['log2p']:.2f}):")
        for T, t in rec["targets"].items():
            c = t["binomial_c"]
            print(f"      soundness 2^{T}: k={t['k']}  p^k=2^{t['pk_bits']:.0f}  "
                  f"binomial x^{t['k']}-{c} irreducible={t['binomial_ok']}  "
                  f"cost/mul = {t['mults_karatsuba']} base-mults (Karatsuba) "
                  f"[{t['mults_school']} schoolbook]")

    # --- 4. verdict table ---------------------------------------------------
    print("\n[4] VERDICT")
    print("    (a) Does any prime beat BabyBear for 32-bit datapaths under the desiderata?")
    bb = record_for(BABYBEAR)
    contenders_32 = [r for r in primes.values()
                     if r["log2p"] <= 31.0 and r["v2"] >= 27]
    contenders_32.sort(key=lambda r: (-r["v2"], r["sbox_d"], -r["log2p"]))
    print(f"        BabyBear: log2p={bb['log2p']:.3f} v2={bb['v2']} x^{bb['sbox_d']} "
          f"'{bb['datapath']}'")
    print(f"        32-bit-lane primes (log2p<=31, v2>=27), sorted by (v2 desc, sbox, size):")
    for r in contenders_32[:8]:
        sol = f" ={r['solinas']}" if r["solinas"] else ""
        print(f"          log2p={r['log2p']:.3f} v2={r['v2']:2d} x^{r['sbox_d']} "
              f"k={r['proth_k']} {r['red_class']}{sol}")

    print("    (b) Does any prime beat Goldilocks for 64-bit datapaths?")
    contenders_64 = [r for r in primes.values()
                     if 32.0 < r["log2p"] <= 64.0 and r["v2"] >= 32]
    contenders_64.sort(key=lambda r: (-r["v2"], -r["log2p"]))
    gl = record_for(GOLDILOCKS)
    print(f"        Goldilocks: log2p={gl['log2p']:.3f} v2={gl['v2']} x^{gl['sbox_d']} "
          f"red={gl['red_class']} '{gl['datapath']}'")
    print(f"        best 64-bit contenders by (v2 desc, size desc):")
    for r in contenders_64[:8]:
        sol = f" ={r['solinas']}" if r["solinas"] else ""
        print(f"          log2p={r['log2p']:.3f} v2={r['v2']:2d} x^{r['sbox_d']} "
              f"k={r['proth_k']} {r['red_class']}{sol}")

    # flat-k proved-past-Johnson coverage gamma* = (1+log2 n)/(2 log2 p) at n=2^24, rho=1/2.
    # This is the coverage the BASE (not the extension) governs -- the number the split
    # design cannot buy back with an extension.
    print("    flat-k proved past-Johnson strip (gamma*,gamma_J) at n=2^24, rho=1/2 "
          f"(gamma_J={GAMMA_J_HALF:.3f}) -- BASE-governed:")
    for name, p in [("BabyBear", BABYBEAR), ("Goldilocks", GOLDILOCKS),
                    ("21*2^124+1", 21 * 2**124 + 1)]:
        lp = log2(p)
        gstar = (1 + 24) / (2 * lp)
        strip = f"({gstar:.3f},{GAMMA_J_HALF:.3f})" if gstar < GAMMA_J_HALF else "EMPTY"
        print(f"          {name:12s} log2p={lp:6.2f}  gamma*={gstar:.3f}  strip={strip}")

    print("    (c) split base+extension vs single-field for the combined system:")
    # single field must satisfy BOTH: base big enough for widest Diamantane coverage AND
    # give 2^128 soundness natively -> ~2^128 native field, ~4x slower mul.
    # split: small base (Diamantane m-lens optimum) + cheap extension for soundness.
    print("        single-field(=native 2^128, 21*2^124+1): base mul ~4x Goldilocks, "
          "~16x BabyBear; every trace element is 2 words.")
    print("        split: base at Diamantane m-lens optimum (31-64 bit) + degree-k "
          "extension ONLY for the FRI/DEEP challenges (a small fraction of ops).")
    print("        => split keeps the datapath at base width for arithmetization while "
          "buying the same 2^128 commit cap in the extension.")

if __name__ == "__main__":
    main()
