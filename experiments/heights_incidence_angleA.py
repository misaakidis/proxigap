#!/usr/bin/env python3
r"""
heights_incidence_angleA.py -- Angle A (heights-incidence sieve) first step, with the
MANDATORY avg_over_p_gcd reconciliation.  (2026-07-23, Angle-A agent.)

Charge (c1_directions_review_and_brainstorm.md sec 4, ranking item 2):
  Reconcile the heights-incidence sieve

        Sum_p  Gamma(p)  <=  Sum_S omega(R(S))  <=  T(n,w)  (finite)

  with the ADJUDICATED CIRCULARITY of avg_over_p_gcd_attempt.md: on the neighbouring
  two-form (w=2) object the norm/Galois-embedding relaxation lost EXACTLY phi(n)
  (measured ratio 8 = phi(16)), and Sum log gcd was small-prime dominated (~1.6 n^6,
  off the needed n^4 by n^2).  Does the RESULTANT version evade the phi(n) relaxation,
  or die the same death?

THE OBJECT (matching the census discriminator convention, pte_bridge_and_pure_products.md
sec 1-3 and pte_discriminator_predict.py):
  A block-free collision (M,M'), |M|=|M'|=m, with equal window power sums E_w on mu_n
  is a generalized-PTE solution.  Its difference word is  f_D = 1_M - 1_{M'}  (a
  {-1,0,1}-coeff polynomial on Z/n).  The heights functional is the integer resultant

        R(S) := Res(Phi_n, f_D) = prod_{c odd, 1<=c<n} f_D(zeta_n^c)  in  Z

  (= Norm_{Q(zeta_n)/Q}(f_D(zeta_n))).  We compute it EXACTLY as the determinant of the
  negacyclic multiplication-by-f_D(zeta) matrix in Z[x]/(x^{n/2}+1)  (Phi_n = x^{n/2}+1
  for n=2^k), validated below against sympy.resultant.  Split-prime floor
  (pte_bridge sec 3): a window collision at a split prime p (mu_n subset F_p^x) forces
  v_p(R) >= ceil(w/2).  So  "v_p(R(S)) >= ceil(w/2)"  is the norm-relaxed collision
  criterion; the census fixed-embedding collision (E_w(M) = E_w(M') mod p under the
  standard g of order n) is the exact criterion.

n=32, w=4, ceil(w/2)=2 is the flagship cell; family = {1217,1249,2113,2273,2657}.
n=16, w=4 is the fully-enumerable control (census kill-test: ZERO block-free collisions).

All numeric rows [MEASURED] / [EXACT].  Evidence discipline: small n licenses nothing
asymptotic; the deliverable is density-0 EXISTENCE only (restated in the writeup).

Usage:  python3 experiments/heights_incidence_angleA.py runall
Output banked to experiments/heights_incidence_angleA_out.txt
"""
import sys, os, io, time, math, itertools, random
from collections import Counter, defaultdict
import numpy as np
from sympy import primitive_root, factorint, isprime, symbols, Poly, resultant, ZZ

# ------------------------------------------------------------------ tee output
class Tee:
    def __init__(self, path):
        self.f = open(path, "w"); self.stdout = sys.stdout
    def write(self, s): self.stdout.write(s); self.f.write(s)
    def flush(self): self.stdout.flush(); self.f.flush()

# ------------------------------------------------------------------ exact resultant
def bareiss_det(M):
    """Exact integer determinant, fraction-free Bareiss."""
    n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]; sign = -sign
        akk = M[k][k]
        for i in range(k + 1, n):
            Mi = M[i]; aik = Mi[k]; Mk = M[k]
            for j in range(k + 1, n):
                Mi[j] = (Mi[j] * akk - aik * Mk[j]) // prev
        prev = akk
    return sign * M[n - 1][n - 1]

def resultant_exact(fD, n):
    """R(S) = Res(Phi_n, f_D) = Norm(f_D(zeta_n)), Phi_n = x^{n/2}+1.  fD: {exp:coeff}."""
    d = n // 2
    a = [0] * d
    for e, c in fD.items():
        r = e % d
        a[r] += c if (e // d) % 2 == 0 else -c   # x^d = -1
    # negacyclic mult matrix: M[i][j] = a[i-j] if i>=j else -a[i-j+d]
    M = [[a[i - j] if i >= j else -a[i - j + d] for j in range(d)] for i in range(d)]
    return bareiss_det(M)

def resultant_sympy(fD, n):
    x = symbols('x')
    phi = Poly(x ** (n // 2) + 1, x, domain=ZZ)
    f = Poly(sum(c * x ** e for e, c in fD.items()), x, domain=ZZ)
    return int(resultant(phi, f))

def fD_of(A, B):
    f = defaultdict(int)
    for e in A: f[e] += 1
    for e in B: f[e] -= 1
    return {e: c for e, c in f.items() if c}

# ------------------------------------------------------------------ arithmetic helpers
def g_of_order_n(p, n):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    assert pow(h, n // 2, p) != 1, (p, n)
    return h

def units_mod(n):
    return [t for t in range(1, n) if math.gcd(t, n) == 1]

def dilation_canon(A, B, n):
    """Canonical rep of an (unordered) pair under the size-n shift (dilation) group."""
    best = None
    for c in range(n):
        rA = tuple(sorted((e + c) % n for e in A))
        rB = tuple(sorted((e + c) % n for e in B))
        key = tuple(sorted((rA, rB)))
        if best is None or key < best:
            best = key
    return best

def classify_R(Nv, p, w):
    """Return (class, v_p, factorization-dict) matching the census convention."""
    if Nv == 0:
        return "char0", None, {}
    a = abs(Nv); v2 = 0
    while a % 2 == 0:
        a //= 2; v2 += 1
    if a == 1:
        return "pure2power", 0, {2: v2}
    fac = factorint(a)
    vp = fac.get(p, 0)
    other = {q: e for q, e in fac.items() if q != p}
    full = dict(fac); full[2] = v2
    floor = math.ceil(w / 2)
    if vp >= 1 and not other:
        tag = "monoprime_saturated" if vp == floor else f"monoprime(v_p={vp})"
        return tag, vp, full
    return "composite_shared", vp, full

# ------------------------------------------------------------------ collision finder (n=32)
def enum_rsubsets(n, r):
    return np.array(list(itertools.combinations(range(n), r)), dtype=np.int8)

def window_key(combs, p, h, w, n):
    """w-tuple power-sum key of each r-subset under embedding h (order n)."""
    Hs = np.array([pow(int(h), e, p) for e in range(n)], dtype=np.int64)
    V = Hs[combs.astype(np.intp)]
    k = V.sum(1) % p
    Y = V.copy()
    for _ in range(w - 1):
        Y = (Y * V) % p
        k = k * p + (Y.sum(1) % p)
    return k

def disjoint_collisions(combs, key, require_disjoint=True, cap=None):
    """Return (pairs, truncated).  Colliding (i,j) index pairs, optionally disjoint."""
    order = np.argsort(key, kind="stable"); ks = key[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    groups = np.split(order, bnd)
    out = []
    for g in groups:
        if len(g) < 2:
            continue
        gl = [int(x) for x in g]
        for i in range(len(gl)):
            Ai = set(int(x) for x in combs[gl[i]])
            for j in range(i + 1, len(gl)):
                Bj = set(int(x) for x in combs[gl[j]])
                if require_disjoint and (Ai & Bj):
                    continue
                out.append((gl[i], gl[j]))
                if cap is not None and len(out) >= cap:
                    return out, True
    return out, False

# ================================================================ PART 1: validate
def part1_validate():
    print("=" * 78)
    print("PART 1.  Exact resultant machinery validated against sympy")
    print("=" * 78)
    random.seed(7); nbad = 0
    for n in (16, 32):
        for _ in range(60):
            exps = list(range(n)); random.shuffle(exps)
            m = random.randint(2, n // 4)
            fD = fD_of(exps[:m], exps[m:2 * m])
            if resultant_exact(dict(fD), n) != resultant_sympy(fD, n):
                nbad += 1
    print(f"  120 random configs (n=16,32): resultant_exact == sympy.resultant : "
          f"{'PASS' if nbad == 0 else f'FAIL x{nbad}'}")
    print("  R(S) = Res(Phi_n, f_D) computed as exact negacyclic det (int Bareiss).")
    print()

# ================================================================ PART 2: n=32 family
FAMILY = [1217, 1249, 2113, 2273]        # 2657 is r=9 (m=10-only); deferred, see writeup
CONTROLS = [193, 353]                    # ordinary / bulk primes for contrast
CENSUS = {  # pte_bridge_and_pure_products.md sec 2 (independent power-sum path)
    1249: "2^5 * 1249^2  (k=7)", 1217: "2^13 * 1217^2",
    2113: "2^6 * 2113^2",       2273: "2^5 * 2273^2",
}

_COMBS = {}
def get_combs(n, r):
    if (n, r) not in _COMBS:
        _COMBS[(n, r)] = enum_rsubsets(n, r)
    return _COMBS[(n, r)]

def find_events(p, r, n=32, w=4, cap=6000, event_cap=40):
    """All disjoint r-subset PTE collisions at std window, deduped by dilation -> events."""
    combs = get_combs(n, r)
    h = g_of_order_n(p, n)
    key = window_key(combs, p, h, w, n)
    pairs, trunc = disjoint_collisions(combs, key, require_disjoint=True, cap=cap)
    events = {}
    for (i, j) in pairs:
        A = tuple(int(x) for x in combs[i]); B = tuple(int(x) for x in combs[j])
        cr = dilation_canon(A, B, n)
        if cr not in events:
            events[cr] = (A, B)
            if len(events) >= event_cap:
                trunc = True
                break
    return events, len(pairs), trunc

def part2_family():
    print("=" * 78)
    print("PART 2.  n=32, w=4 family reproduced; R(S) monoprime signature verified EXACTLY")
    print("=" * 78)
    print("  disjoint r-subset PTE cores (each padded to the census's m=8 by any of the")
    print("  n - 2r free positions -> census 'events').  R(S) via our exact det, independent")
    print("  of both the census power-sum path AND sympy.")
    print()
    fam_configs = {}   # p -> list of (fD, R, class, vp, r)
    for tag, plist, rvals in (("FAMILY", FAMILY, (7, 8)), ("CONTROL", CONTROLS, (7, 8))):
        print(f"  --- {tag} primes ---")
        for p in plist:
            rowfound = False
            for r in rvals:
                events, npair, trunc = find_events(p, r)
                if not events:
                    continue
                rowfound = True
                clshist = Counter(); example = {}
                for cr, (A, B) in events.items():
                    fD = fD_of(A, B)
                    Nv = resultant_exact(dict(fD), 32)
                    cls, vp, fac = classify_R(Nv, p, 4)
                    fam_configs.setdefault(p, []).append((fD, Nv, cls, vp, r))
                    key = cls.split("(")[0]
                    clshist[key] += 1
                    if key not in example:
                        example[key] = " * ".join(f"{q}^{e}" for q, e in sorted(fac.items()))
                cen = CENSUS.get(p, "")
                ktag = len(fD_of(*next(iter(events.values())))) // 2
                trunctag = " (truncated)" if trunc else ""
                print(f"    p={p:5d} r={r} k~{ktag} events={len(events)} pairs={npair}"
                      f"{trunctag}  classes={dict(clshist)}")
                for cls, ex in example.items():
                    print(f"            [{cls}] e.g. R = {ex}"
                          + (f"     (census: {cen})" if cen and cls.startswith('mono') else ""))
            if not rowfound:
                print(f"    p={p:5d}: no disjoint r-subset PTE collision at r in {rvals}")
        print()
    return fam_configs

# ================================================================ PART 3: phi(n) circularity
def part3_circularity(fam_configs):
    print("=" * 78)
    print("PART 3.  THE DECISIVE DELIVERABLE -- the phi(n) relaxation, measured")
    print("=" * 78)
    n, w = 32, 4
    floor = math.ceil(w / 2)
    units = units_mod(n)                      # (Z/32)^x, |.| = phi(32) = 16
    print(f"  phi({n}) = {len(units)}.  avg_over_p_gcd measured ratio = 8 = phi(16) on the")
    print(f"  w=2 two-form object (CIRCULAR there).  Here: config = difference WORD f_D.")
    print()
    print("  (3a) Galois-invariance of the resultant: R(sigma_t . f_D) = R(f_D) for all t?")
    # pick 1249's r=7 core
    p0 = 1249
    fD0 = fam_configs[p0][0][0]
    R0 = resultant_exact(dict(fD0), n)
    allsame = True
    for t in units:
        fDt = {(e * t) % n: c for e, c in fD0.items()}
        if resultant_exact(dict(fDt), n) != R0:
            allsame = False
    print(f"       p={p0}: R = {R0} = {dict(factorint(abs(R0)))};  "
          f"R(sigma_t f_D)==R for all {len(units)} units: {allsame}")
    print("       => every Galois twist is a DISTINCT word with the IDENTICAL integer R,")
    print("          hence satisfies the norm floor v_p(R) >= ceil(w/2) at the SAME p.")
    print()
    print("  (3b) fixed-embedding count W(p) vs norm-relaxed count B(p), via the Galois orbit")
    print("       W(p) = #{dilation-events colliding at the STANDARD window {1..w} mod p}")
    print("       B(p) = #{dilation-events with v_p(R) >= ceil(w/2)}  (norm-relaxed)")
    print("       measured as |Galois-closure(W)| : every twist has v_p(R)=floor, and we")
    print("       check how many twists still collide at the standard window.")
    print()
    for p in FAMILY:
        if p not in fam_configs:
            continue
        h = g_of_order_n(p, n)
        # W = events at standard window (from part 2, all r that produced events)
        W_events = set()
        base_words = []
        for (fD, Nv, cls, vp, r) in fam_configs[p]:
            key = dilation_canon(tuple(e for e, c in fD.items() if c > 0),
                                 tuple(e for e, c in fD.items() if c < 0), n)
            W_events.add(key)
            base_words.append(fD)
        # Galois closure of the words, count distinct dilation-events, and per-twist:
        #   collide_std = does sigma_t . f_D vanish on the standard window g^1..g^w?
        Hs = [pow(int(h), e, p) for e in range(n)]
        def collides_std(fD):
            # f_D(g^j) = sum_e c_e g^{e j} = sum_e c_e Hs[(e*j) mod n], j=1..w
            for j in range(1, w + 1):
                val = sum(c * Hs[(e * j) % n] for e, c in fD.items()) % p
                if val != 0:
                    return False
            return True
        closure_events = set(); n_std = 0; n_floor = 0
        vp_seen = set()
        for fD in base_words:
            for t in units:
                fDt = {(e * t) % n: c for e, c in fD.items()}
                A = tuple(sorted(e for e, c in fDt.items() if c > 0))
                B = tuple(sorted(e for e, c in fDt.items() if c < 0))
                ce = dilation_canon(A, B, n)
                if ce in closure_events:
                    continue
                closure_events.add(ce)
                Rt = resultant_exact(dict(fDt), n)
                _, vpt, _ = classify_R(Rt, p, w)
                vp_seen.add(vpt)
                if vpt is not None and vpt >= floor:
                    n_floor += 1
                if collides_std(fDt):
                    n_std += 1
        Wn = len(W_events)
        ratio = n_floor / max(1, n_std)
        print(f"    p={p:5d}: W (std-window events) = {Wn} ;  Galois-closure events = "
              f"{len(closure_events)} ;  of those v_p(R)>=floor: {n_floor} ; "
              f"still collide std-window: {n_std}")
        print(f"            ==> B(p)/W(p) ratio (norm-relaxed / fixed-embedding) = "
              f"{n_floor}/{n_std} = {ratio:.2f}   (phi(n)={len(units)})")
    print()
    print("  INTERPRETATION (see writeup at end): the phi(n) blow-up DOES appear (config")
    print("  space is Galois-stable, exactly as mu_n^6 was), BUT it is NOT circular here")
    print("  because Sum_S omega(R(S)) has an INDEPENDENT finite ceiling |R(S)|<=(2k)^{n/4}.")
    print()

# ================================================================ PART 4a: n=16 full lab
def part4_n16_full():
    print("=" * 78)
    print("PART 4a.  n=16, w=4 FULLY-ENUMERABLE lab: incidence table + height mass")
    print("=" * 78)
    n, w = 16, 4
    floor = math.ceil(w / 2)
    # block-free at n=16, d0=8, B=2: blocks = mu_8 cosets = {evens},{odds}
    def block_free(S):
        Sset = set(S)
        for r in range(2):
            if all(((r + 2 * t) % n) in Sset for t in range(8)):
                return False
        return True
    # config space: unordered disjoint pairs (A,B), |A|=|B|=m, both block-free, m=2,3,4
    T = 0.0                     # Sum_S log|R(S)|
    mass_by_prime = Counter()   # prime -> Sum over S of v_p(R)*log p
    nconfigs = 0
    incid = Counter()           # prime p -> #{S : v_p(R) >= floor}
    split_primes_seen = Counter()
    zero_R = 0
    logR_list = []
    maxprime_hist = Counter()
    for m in (2, 3, 4):
        combs = list(itertools.combinations(range(n), m))
        cset = [c for c in combs if block_free(c)]
        for ia in range(len(cset)):
            A = cset[ia]; Aset = set(A)
            for ib in range(ia + 1, len(cset)):
                B = cset[ib]
                if Aset & set(B):
                    continue
                fD = fD_of(A, B)
                Nv = resultant_exact(dict(fD), n)
                nconfigs += 1
                if Nv == 0:
                    zero_R += 1
                    continue
                aN = abs(Nv)
                logR_list.append(math.log(aN))
                T += math.log(aN)
                fac = factorint(aN)
                mp = max(fac) if fac else 1
                maxprime_hist[mp] += 1
                for q, e in fac.items():
                    mass_by_prime[q] += e * math.log(q)
                    if q > 2 and e >= floor and (q % n == 1):
                        incid[q] += 1
                        split_primes_seen[q] += 1
    print(f"  config space = disjoint block-free pairs, |A|=|B| in {{2,3,4}}: "
          f"{nconfigs} configs")
    print(f"  R(S)=0 (char-0 / Phi_16 | f_D) configs: {zero_R}")
    print(f"  T(16,4) = Sum_S log|R(S)| = {T:.1f}   (mean log|R| = {T/max(1,len(logR_list)):.3f})")
    # small-prime domination
    total_mass = sum(mass_by_prime.values())
    small = sum(v for q, v in mass_by_prime.items() if q < 100)
    acc_lo = n * n // 2
    tail = sum(v for q, v in mass_by_prime.items() if q >= acc_lo)
    print(f"  height mass Sum v_p log p by band:  p<100: {small:.1f} ({100*small/total_mass:.1f}%)"
          f"   p>=n^2/2={acc_lo}: {tail:.1f} ({100*tail/total_mass:.2f}%)")
    print(f"  largest primes dividing any R(S): "
          f"{sorted(maxprime_hist)[-6:]}")
    # split-prime incidence table (the mod-p collision criterion)
    print(f"  INCIDENCE (split p=1 mod 16 with v_p(R)>=ceil(w/2)={floor}):")
    if incid:
        for q in sorted(incid):
            print(f"      p={q}: #configs with v_p(R)>={floor} = {incid[q]}")
    else:
        print(f"      NONE.  No block-free config has v_p(R)>={floor} at any split p=1 mod 16.")
        print(f"      == consistent with census kill-test: ZERO block-free w=4 collisions at n=16.")
    print()
    return dict(T=T, small_frac=small / total_mass, tail_frac=tail / total_mass,
                nconfigs=nconfigs)

# ================================================================ PART 4b: n=32 sampled tail
def part4_n32_sample(K=12000):
    print("=" * 78)
    print("PART 4b.  n=32, w=4 SAMPLED height/tail (config space ~2^n, cannot enumerate)")
    print("=" * 78)
    n, w = 32, 4
    floor = math.ceil(w / 2)
    def block_free8(S):
        Sset = set(S)
        for r in range(4):
            if all(((r + 4 * t) % n) in Sset for t in range(8)):
                return False
        return True
    rng = random.Random(11)
    logR = []; omegas = []; mass_by_band = Counter(); maxprimes = []
    acc_lo, acc_hi = n * n // 2, 2 * n * n
    n_accident = 0
    nbf_total = math.comb(32, 8) - 4          # block-free m=8 subset count (census N_bf)
    # config space size for the config = unordered pair of block-free m=8 subsets
    Nconfig = nbf_total * (nbf_total - 1) // 2
    t0 = time.time()
    done = 0
    while done < K:
        exps = list(range(n)); rng.shuffle(exps)
        A = tuple(sorted(exps[:8])); B = tuple(sorted(exps[8:16]))
        if not (block_free8(A) and block_free8(B)):
            continue
        fD = fD_of(A, B)
        Nv = resultant_exact(dict(fD), n)
        done += 1
        if Nv == 0:
            continue
        aN = abs(Nv); logR.append(math.log(aN))
        fac = factorint(aN)
        omegas.append(len([q for q in fac if q > 2]))   # odd omega
        mp = max(fac); maxprimes.append(mp)
        if any(acc_lo <= q <= acc_hi for q in fac):
            n_accident += 1
        for q, e in fac.items():
            band = ("p<10" if q < 10 else "10-100" if q < 100 else
                    "100-nn" if q < n * n else ">=nn")
            mass_by_band[band] += e * math.log(q)
    secs = time.time() - t0
    meanlog = sum(logR) / len(logR)
    total_mass = sum(mass_by_band.values())
    print(f"  sampled {K} random block-free m=8 config pairs ({secs:.0f}s); "
          f"disjoint pairs, k=|A Delta B|=16")
    print(f"  block-free m=8 subset count N_bf = {nbf_total:,}")
    print(f"  config-space size ~ C(N_bf,2) = {Nconfig:.3e}  (~2^{math.log2(Nconfig):.1f})")
    print(f"  mean log|R(S)| = {meanlog:.3f}  (|R|<=(2k)^{{n/4}}=(32)^8 -> log<= "
          f"{8*math.log(32):.1f})")
    print(f"  EXTRAPOLATED T(32,4) ~ C(N_bf,2) * mean log|R| = {Nconfig*meanlog:.3e} "
          f"(~2^{math.log2(Nconfig*meanlog):.1f})")
    print(f"  mean odd-omega(R) = {sum(omegas)/len(omegas):.2f}   "
          f"(avg_over_p_gcd: gcd small-prime; here R is a full norm)")
    print(f"  height mass by prime band (sample):")
    for band in ("p<10", "10-100", "100-nn", ">=nn"):
        v = mass_by_band.get(band, 0.0)
        print(f"      {band:8s}: {v:8.1f}  ({100*v/total_mass:5.1f}%)")
    smallf = (mass_by_band.get('p<10', 0) + mass_by_band.get('10-100', 0)) / total_mass
    print(f"  small-prime (p<100) mass fraction = {100*smallf:.1f}%")
    print(f"  configs with a prime factor in the ACCIDENT window [n^2/2,2n^2]="
          f"[{acc_lo},{acc_hi}]: {n_accident}/{K} = {100*n_accident/K:.2f}%")
    print(f"  max prime over sample: {max(maxprimes)}")
    print()
    return dict(meanlog=meanlog, small_frac=smallf, T_extrap=Nconfig * meanlog,
                acc_frac=n_accident / K)

# ================================================================ writeup
def writeup(n16, n32):
    print("=" * 78)
    print("PART 5.  HONEST WRITE-UP AND VERDICT")
    print("=" * 78)
    txt = f"""
CAP (restated, binding).  The Angle-A sieve delivers DENSITY-0 EXISTENCE ONLY:
  Sum_p Gamma(p) <= Sum_S omega(R(S)) <= T(n,w)/log P_min < infinity  => at fixed n only
  finitely many primes host a block-free collision (exceptional primes have density 0).
  It gives NO classification and NO certificate for the deployed prime: T(n,4) ~ 2^n
  (measured ~2^{math.log2(n32['T_extrap']):.0f} at n=32), which PERMITS up to exp(n) exceptional
  primes at fixed n; the bound is SILENT at the deployed ~2^200 prime, where a stronger
  banked fixed-word [THM] already exists (C1 map B.3).  Small n licenses nothing asymptotic.

DOES ANGLE A EVADE THE phi(n) CIRCULARITY OF avg_over_p_gcd?  -- SPLIT ANSWER, MEASURED.

  (1) The phi(n) relaxation IS PRESENT, exactly as in avg_over_p_gcd.  The config space
      (difference words f_D = subset PAIRS) is Galois-stable: sigma_t.(M,M') = (tM,tM')
      is another block-free config with the IDENTICAL integer R (resultant is
      Galois-invariant, part 3a).  So every fixed-embedding (standard-window) collision
      has phi(n)-1 Galois twists that DO NOT collide at the standard window yet share
      v_p(R)=ceil(w/2).  Measured B(p)/W(p) ~ phi(32)=16 at the family primes (part 3b) --
      the mirror of avg_over_p_gcd's measured 8=phi(16).  So the norm relaxation loses
      phi(n) HERE TOO.

  (2) BUT IT IS NOT CIRCULAR, unlike avg_over_p_gcd.  There the bound was
      Sum_p excess <= Sum_zeta omega(gcd) = phi(n)*Sum_p excess with NO independent
      handle on the RHS -> trivially true, vacuous.  Here the RHS Sum_S omega(R(S)) is
      bounded ABOVE, INDEPENDENTLY of any excess, by the archimedean height ceiling:
      R(S) is a FIXED nonzero integer (char-0 non-collision / Thm L: for n>N_0 char-0
      excess = 0, so f_D not divisible by Phi_n => R(S) != 0) with |R(S)| <= (2k)^{{n/4}}.
      The phi(n) is absorbed into T, not multiplied against the unknown.  So
      Sum_p Gamma(p) <= T(n,w)/log P_min is a genuine (finite) bound.  The relaxation
      that was FATAL for the average-over-p bound is merely LOSSY here.

  (3) Small-prime domination IS PRESENT too (death #2 of avg_over_p_gcd), and it is the
      real limiter -- but it caps STRENGTH, not existence.  Measured height mass:
        n=16 (exact): p<100 carries {100*n16['small_frac']:.0f}% of Sum v_p log p; the accident
              band p>=n^2/2 carries {100*n16['tail_frac']:.2f}%.
        n=32 (sampled): p<100 carries {100*n32['small_frac']:.0f}%; only {100*n32['acc_frac']:.1f}% of
              configs have ANY prime factor in the accident window [n^2/2,2n^2].
      Just as in avg_over_p_gcd (Sum log gcd ~1.6 n^6, needed n^4), the useful large-prime
      mass is a thin tail on a small-prime swamp.  For a QUANTITATIVE per-prime bound
      (excess <= C n^3, or a deployed-prime certificate) this is fatal -- the tail cannot
      be turned into a Markov bound of the needed strength.  For DENSITY-0 EXISTENCE it is
      HARMLESS: finiteness of T is all that is used, and T is finite regardless of how the
      mass is distributed.

VERDICT.  Angle A SURVIVES first contact with the data, but ONLY as the density-0
existence statement its own cap allows.  It does NOT die avg_over_p_gcd's death: the
phi(n) relaxation and the small-prime swamp are both present but are DEFANGED by the
independent archimedean ceiling on the fixed integer R(S) -- they degrade the constant,
not the truth of the finite bound.  It also does NOT reach further: the same two effects
(phi(n) loss + small-prime domination + T~2^n) block any quantitative or deployed-prime
strengthening, leaving Angle A strictly weaker than the banked fixed-word [THM].  This is
consistent with the family being observed BOUNDED-p (extinct past 2273 at m=8) rather than
persistent: a finite Sum_p Gamma(p) is exactly a bounded-p family.  Clean result, reported
plainly; it is an EXISTENCE lemma, not a step toward the missing factor log n.
"""
    print(txt)

# ================================================================ main
def main():
    out = "/home/user/proxigap/experiments/heights_incidence_angleA_out.txt"
    tee = Tee(out); sys.stdout = tee
    try:
        print("heights_incidence_angleA.py  --  Angle A first step + avg_over_p_gcd reconciliation")
        print("date 2026-07-23 ; n in {16,32}, w=4 ; all rows [MEASURED]/[EXACT]")
        print()
        part1_validate()
        fam = part2_family()
        part3_circularity(fam)
        n16 = part4_n16_full()
        n32 = part4_n32_sample()
        writeup(n16, n32)
        print("[done]")
    finally:
        sys.stdout = tee.stdout; tee.f.close()

if __name__ == "__main__":
    main()
