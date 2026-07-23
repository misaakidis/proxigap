#!/usr/bin/env python3
"""
Probe: at the w=2 / d0=4 level, is C1 exactly an L-infinity bound on the block-free
syndrome-fibre distribution, with rigidity supplying the L^2 bound?

Setup (matches STATUS_convolution_residual_inequality.md / translate_cluster_hierarchy.md):
  mu_n = <zeta> subset F_p^x, n=2^v, zeta primitive n-th root (needs n | p-1).
  syndrome  p(S) = (sum_{x in S} x, sum_{x in S} x^2) mod p          (the two power sums, w=2)
  mu4-coset = orbit {g, g i, -g, -g i} (i = zeta^{n/4}); a full coset has p(S)=(0,0).  [coset lemma]
  block-free seed S = subset containing NO full mu4-coset.
  N_{4j}(z) = #{ block-free S : |S|=4j, p(S)=z }.
  Lambda_0 = C(n/4, m/4).

Independently checks:
  (0) coset lemma: every full mu4-coset has (sum x, sum x^2) = (0,0).
  (1) the RETRACTION witness: naive activity sum C(n/4,(m-|S|)/4) OVER-COUNTS the true fibre G(z).
  (2) corrected exact fibre decomposition  G(z) = sum_{block-free S: p(S)=z} C(n/4 - tau(S), (m-|S|)/4).
  (3) THE L2/Linfty PICTURE at a genuinely in-phase (above-threshold) prime:
        - L2 identity:  sum_z N(z)^2  =  #{ordered pairs (S,S') block-free, same size, p(S)=p(S')} (= collisions).
        - measure  max_z N(z)  (the L-inf, = C1's object)  vs  mean  vs  (sum N^2)^{1/2}/#z (L2 spread)
        - the 4th moment  sum_z N(z)^4  and whether it detects a spike (Linf <= (sum N^4)^{1/4}).
        - test the reduced sub-claim  sum_{j>=1} N_{4j}(z) <= (n/4 - m/4 + 1)/(m/4)  for all z!=0.
Pure python + sympy (isprime, nthroot). Exhaustive at n=16; n=32 sampled sizes.
"""
import sys, itertools, json
from collections import defaultdict
from sympy import isprime, primitive_root

def find_prime_in_phase(n, min_bits):
    """least prime p ≡ 1 (mod n) with log2 p > min_bits."""
    import math
    start = 1 << min_bits
    k = (start - 1)//n + 1
    while True:
        p = k*n + 1
        if isprime(p): return p
        k += 1

def zeta_of(n, p):
    """a primitive n-th root of unity in F_p (n | p-1)."""
    g = primitive_root(p)
    z = pow(g, (p-1)//n, p)
    # sanity: order exactly n
    assert pow(z, n, p) == 1 and all(pow(z, n//q, p) != 1 for q in [2] if n % q == 0)
    return z

def elements(n, p):
    z = zeta_of(n, p)
    return [pow(z, i, p) for i in range(n)]   # mu_n

def coset_id(i, n):  # mu4-coset index of element zeta^i : classes of i mod n/4
    return i % (n//4)

def syndrome(idxs, els, p):
    s1 = sum(els[i] for i in idxs) % p
    s2 = sum(els[i]*els[i] % p for i in idxs) % p
    return (s1, s2)

def coset_lemma(n, p, els):
    bad = 0
    for c in range(n//4):
        coset = [c + t*(n//4) for t in range(4)]   # {c, c+n/4, c+n/2, c+3n/4}
        if syndrome(coset, els, p) != (0,0): bad += 1
    return bad

def is_block_free(idxs, n):
    cnt = defaultdict(int)
    for i in idxs: cnt[coset_id(i,n)] += 1
    return all(v < 4 for v in cnt.values())

def tau(idxs, n):
    return len({coset_id(i,n) for i in idxs})

def C(a,b):
    from math import comb
    return comb(a,b) if 0 <= b <= a else 0

def brute_fibre(n, m, p, els):
    """exact G(z) = #{M subset mu_n, |M|=m, p(M)=z}, and max over z."""
    fib = defaultdict(int)
    for M in itertools.combinations(range(n), m):
        fib[syndrome(M, els, p)] += 1
    return fib

def decomp_fibre(n, m, p, els):
    """corrected decomposition: sum over block-free seeds S of C(n/4 - tau(S), (m-|S|)/4)."""
    ncos = n//4
    fib = defaultdict(int)
    # block-free seeds of every size s with 4 | (m - s) and (m-s)/4 <= free cosets
    for s in range(0, m+1):
        if (m - s) % 4 != 0: continue
        need = (m - s)//4
        for S in itertools.combinations(range(n), s):
            if not is_block_free(S, n): continue
            t = tau(S, n)
            if need <= ncos - t:
                fib[syndrome(S, els, p)] += C(ncos - t, need)
    return fib

def naive_fibre(n, m, p, els):
    """the RETRACTED naive activity: sum over block-free seeds of C(n/4, (m-|S|)/4)."""
    ncos = n//4
    fib = defaultdict(int)
    for s in range(0, m+1):
        if (m - s) % 4 != 0: continue
        need = (m - s)//4
        for S in itertools.combinations(range(n), s):
            if not is_block_free(S, n): continue
            fib[syndrome(S, els, p)] += C(ncos, need)
    return fib

def blockfree_seed_fibre(n, p, els, sizes):
    """N_{4j}(z) buckets for block-free seeds of the given sizes (union), and per-size."""
    total = defaultdict(int)
    persize = {s: defaultdict(int) for s in sizes}
    for s in sizes:
        for S in itertools.combinations(range(n), s):
            if not is_block_free(S, n): continue
            z = syndrome(S, els, p)
            total[z] += 1; persize[s][z] += 1
    return total, persize

def moments(fib, exclude_zero=True):
    items = [(z,c) for z,c in fib.items() if not (exclude_zero and z==(0,0))]
    if not items: return {}
    cs = [c for _,c in items]
    nz = len(cs)
    m1 = sum(cs)/nz
    m2 = sum(c*c for c in cs)
    m4 = sum(c**4 for c in cs)
    mx = max(cs)
    zmax = max(items, key=lambda kv: kv[1])[0]
    return {"num_nonzero_buckets": nz, "max": mx, "mean": round(m1,4),
            "max_over_mean": round(mx/m1,3), "sum_sq(L2)": m2,
            "L2_rms": round((m2/nz)**0.5,4), "sum_4th": m4,
            "4th^(1/4)": round(m4**0.25,4), "argmax_z": zmax}

def main():
    out = {}
    # ---- (0) coset lemma + (1)(2) decomposition sanity at small in-phase p ----
    for (n,m,p) in [(16,8,193),(16,12,1153),(16,8,97)]:
        els = elements(n,p)
        bad = coset_lemma(n,p,els)
        G = brute_fibre(n,m,p,els)
        D = decomp_fibre(n,m,p,els)
        Nv = naive_fibre(n,m,p,els)
        L0 = C(n//4, m//4)
        # max over z!=0
        gmax = max((c for z,c in G.items() if z!=(0,0)), default=0)
        nmax = max((c for z,c in Nv.items() if z!=(0,0)), default=0)
        decomp_ok = all(D[z]==G[z] for z in G) and all(D[z]==G.get(z,0) for z in D)
        out[f"check_n{n}_m{m}_p{p}"] = {
            "coset_lemma_bad_cosets": bad,
            "decomposition_matches_brute": bool(decomp_ok),
            "Lambda_0": L0,
            "G_at_0": G.get((0,0),0),
            "max_G(z!=0)": gmax,
            "max_naive_activity(z!=0)": nmax,
            "naive_overcounts_(FALSE (i))": bool(nmax > L0),
            "true_Lambda_max<=Lambda_0": bool(max(gmax, G.get((0,0),0)) <= L0),
        }
    # ---- (3) L2/Linfty picture at a genuinely above-threshold prime ----
    # n=16, w=2: rigidity threshold ~ (1/(2*gamma))(1+log2 K), gamma=1/8 -> factor 4; K<=16 -> ~20 bits.
    n = 16
    p_hi = find_prime_in_phase(n, 22)   # comfortably above the ~20-bit melting threshold
    els = elements(n, p_hi)
    sizes = [4, 8, 12]                   # block-free seed sizes (j=1,2,3)
    total, persize = blockfree_seed_fibre(n, p_hi, els, sizes)
    # reduced sub-claim RHS for a target m (use m so that m<=n/2): m=8 -> a=2, B=4 -> (B-a+1)/a = 3/2
    picture = {"n": n, "p": p_hi, "log2_p": round(p_hi.bit_length()-1 + 0.0,1),
               "threshold_bits_approx": 20}
    picture["N_total(sizes 4,8,12)"] = moments(total)
    for s in sizes:
        picture[f"N_{s}"] = moments(persize[s])
    # reduced sub-claim: sum_j N_{4j}(z) <= (B - a + 1)/a  for the m=8 melting cell (a=2,B=4 => 1.5)
    B, a = n//4, 2
    rhs = (B - a + 1)/a
    max_total = picture["N_total(sizes 4,8,12)"].get("max", 0)
    picture["reduced_subclaim_RHS_(m=8)"] = rhs
    picture["reduced_subclaim_holds(maxN<=RHS?)"] = bool(max_total <= rhs)
    picture["NOTE"] = ("max over ALL sizes vs the m-specific RHS is only heuristic; the true claim is "
                       "per-size-weighted. Reported to expose the L-inf magnitude.")
    out["L2_to_Linfty_picture"] = picture

    # ---- (4) the injectivity dichotomy: above vs below the rigidity threshold ----
    # T1 states the block-free stratum is E_w-injective ABOVE threshold => N_{4j}(z) in {0,1}.
    # Below threshold, injectivity must FAIL (else Lambda_max=Lambda_0 unconditionally). Confirm.
    dich = {}
    for p in [97, 113, 193, 769, p_hi]:      # 97,113 below ~2^20 threshold; p_hi above
        try:
            e = elements(n, p)
        except Exception as ex:
            dich[f"p={p}"] = f"skip ({ex})"; continue
        tot, per = blockfree_seed_fibre(n, p, e, [4, 8])
        maxper = {s: (max((c for z,c in per[s].items() if z!=(0,0)), default=0)) for s in [4,8]}
        dich[f"p={p}"] = {
            "log2_p": round(p.bit_length()-1,1),
            "max_N4(z!=0)": maxper[4],
            "max_N8(z!=0)": maxper[8],
            "block_free_syndrome_injective": bool(maxper[4] <= 1 and maxper[8] <= 1),
        }
    out["injectivity_dichotomy"] = dich
    out["READING"] = ("If injective==True exactly when p is above the T1 threshold, then the reduced "
                      "sub-claim = T1 (block-free E_w-injectivity) + Pascal identity "
                      "sum_{j>=1} C(B-j-1,a-j) = C(B-1,a-1) < C(B,a)=Lambda_0. It is then OPEN only "
                      "BELOW threshold, NOT above -- relocating C1's difficulty off the above-threshold "
                      "accumulation the STATUS note emphasized.")
    print(json.dumps(out, indent=2, default=str))

if __name__ == "__main__":
    main()
