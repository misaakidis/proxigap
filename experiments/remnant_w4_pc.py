#!/usr/bin/env python3
r"""
remnant_w4_pc.py  --  HEAVY, self-contained.  Run on your own machine.
=====================================================================
Tests the black-hole conjecture at the MATCHING WEIGHT (w=4), using the
exceptional family's OWN definition (block-free power-sum collisions on Z/32),
not the w=2 pQ_NP proxy (which returned NULL, see period_core_hasse_davenport.md
sec 5a).

QUESTION
--------
Are the classified exceptional primes {1217,1249,2113,2273,2657} "remnants" =
super-thermal outliers of the w=4 collision moment?

THE OBSERVABLE (the w=4 "energy" / second moment)
-------------------------------------------------
For a prime p == 1 mod 32, let h be a primitive 32nd root of unity in F_p and
E_j(M) = sum_{a in M} h^{j a} mod p   (j = 1..4)   for each block-free 8-subset
M of Z/32.  Define

    R4(p) = #{ ordered pairs (M, M'), M != M' : E_j(M) = E_j(M') for all j=1..4 }.

R4 is the w=4 collision moment.  Its THERMAL (random-phase) baseline is

    E[R4] ~ N_bf (N_bf - 1) / p^4       (Poisson: each of the 4 sums uniform in F_p),

with sd ~ sqrt(E[R4]) for the fluctuation.  An EXCEPTIONAL prime carries a FORCED
algebraic collision (the monoprime block-free config + its orbit), so it should
show R4 ABOVE the thermal baseline -- and, if the remnant picture is right, above
the CONTROL primes' R4 by a detectable margin.  We also report the max fibre
(largest set of block-free subsets sharing one (E1..E4) key) -- a large fibre is
the direct "coherent orbit" = remnant signature.

WHAT TO LOOK FOR
----------------
* If exceptional R4 (or excess R4 - baseline, or max fibre) is a clear positive
  OUTLIER vs the control distribution (z > ~2)  => conjecture SUPPORTED at w=4:
  the exceptional family IS the remnant/super-thermal set.  (Strong C1-mechanism
  evidence: the Layer-1 rarity census and the Layer-2 coherence coincide.)
* If exceptional and control are indistinguishable  => the exceptional family is
  a single rare EXACT coincidence, thermally invisible in the moment => the
  remnant/black-hole picture is decoration, and Layer-1 (height/rarity) and
  Layer-2 (coherence) are DECOUPLED.  Either way it is a decisive, honest answer.

COST / TUNING
-------------
n=32, m=8 block-free: N_bf = C(32,8) - 4 = 10,518,296 subsets.
Per prime: one (N_bf x 4) gather-sum + a sort of N_bf int64 keys.
~0.34 GB for the key array; a few seconds to ~1 min per prime with numpy.
Knobs below: PRIMES_EXC / PRIMES_CTL (edit freely), CHUNK (memory), and
QUICK=True for a fast m=6 smoke test before the full m=8 run.

Requires: numpy only.  No repo files.
"""
import math
import time
import itertools
import statistics as st
import numpy as np

# ----------------------------- knobs --------------------------------------
N = 32          # tower Z/N
W = 4           # window (matching the exceptional family's weight)
M = 8           # subset size (block-free m=8); set 6 with QUICK for a smoke test
QUICK = False   # True -> M=6, tiny, ~1e5 subsets, seconds total (sanity only)
CHUNK = 1_000_000

# all == 1 mod 32.  Edit / extend as your machine allows.
PRIMES_EXC = [1217, 1249, 2113, 2273, 2657]        # the classified exceptional family
PRIMES_CTL = [1153, 1409, 1601, 1697, 1889,        # non-exceptional controls == 1 mod 32
              2017, 2081, 2593, 2689, 2753, 2801, 3041, 3169]

if QUICK:
    M = 6

# ----------------------------- primes / roots -----------------------------
def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True

def primitive_root(p):
    fs, n, d = set(), p - 1, 2
    while d * d <= n:
        if n % d == 0:
            fs.add(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: fs.add(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs):
            return g
    raise RuntimeError("no primitive root")

def root32_powers(p):
    """HA[j][a] = h^{j a} mod p, h a primitive 32nd root of unity in F_p."""
    assert (p - 1) % N == 0, f"{p} != 1 mod {N}"
    g = primitive_root(p)
    h = pow(g, (p - 1) // N, p)
    assert pow(h, N // 2, p) != 1 and pow(h, N, p) == 1
    HA = np.zeros((W + 1, N), dtype=np.int64)
    for j in range(1, W + 1):
        hj = pow(h, j, p); cur = 1
        for a in range(N):
            HA[j][a] = cur
            cur = cur * hj % p
    return HA

# ----------------------------- block-free subsets -------------------------
def block_free_combos():
    """All m-subsets of Z/N, minus the non-block-free ones.
    For m=8: the only non-block-free 8-subsets are the 4 full mod-4 cosets."""
    combos = np.array(list(itertools.combinations(range(N), M)), dtype=np.int8)
    if M == 8:
        cosets = [np.array(sorted((r + 4 * t) % N for t in range(8)), dtype=np.int8)
                  for r in range(4)]
        mask = np.ones(len(combos), dtype=bool)
        for c in cosets:
            mask[np.all(combos == c, axis=1)] = False
        combos = np.ascontiguousarray(combos[mask])
    return combos

# ----------------------------- the w=4 collision moment -------------------
def collision_moment(combos, HA, p):
    """R4 = # ordered colliding pairs; max fibre; # distinct colliding keys."""
    nbf = combos.shape[0]
    # composite key = ((E1*p + E2)*p + E3)*p + E4  (fits int64 iff p^4 < 2^63)
    assert p ** 4 < 2 ** 63, f"p={p} too large for int64 composite key"
    key = np.empty(nbf, dtype=np.int64)
    for lo in range(0, nbf, CHUNK):
        hi = min(lo + CHUNK, nbf)
        sub = np.asarray(combos[lo:hi], dtype=np.intp)     # (chunk, M)
        k = np.zeros(hi - lo, dtype=np.int64)
        for j in range(1, W + 1):
            Ej = HA[j][sub].sum(axis=1) % p
            k = (k * p + Ej) % (p ** 4)                    # keep < p^4
        key[lo:hi] = k
    key.sort()
    # run-length over equal keys
    R4 = 0
    maxfib = 1
    ncoll_keys = 0
    i, n = 0, nbf
    while i < n:
        j = i + 1
        while j < n and key[j] == key[i]:
            j += 1
        g = j - i
        if g > 1:
            R4 += g * (g - 1)            # ordered pairs
            maxfib = max(maxfib, g)
            ncoll_keys += 1
        i = j
    return R4, maxfib, ncoll_keys

# ----------------------------- driver -------------------------------------
def main():
    t0 = time.time()
    print("=" * 74)
    print(f"REMNANT w={W} TEST (block-free collision moment on Z/{N}, m={M})")
    print("=" * 74)
    combos = block_free_combos()
    nbf = combos.shape[0]
    print(f"block-free subsets N_bf = {nbf}   (QUICK={QUICK})")
    print(f"pairs C(N_bf,2) = {nbf*(nbf-1)//2:.3e}\n")

    def run(primes, tag):
        rows = []
        for p in primes:
            if not is_prime(p) or (p - 1) % N:
                print(f"  skip p={p} (not prime or != 1 mod {N})"); continue
            ta = time.time()
            HA = root32_powers(p)
            R4, maxfib, nk = collision_moment(combos, HA, p)
            base = nbf * (nbf - 1) / p ** 4                 # thermal E[R4] (ordered)
            excess = R4 - base
            z = excess / math.sqrt(base) if base > 0 else float("inf")
            rows.append(dict(p=p, R4=R4, base=base, excess=excess, z=z, maxfib=maxfib, nk=nk))
            print(f"[{tag}] p={p:5d}  R4={R4:7d}  thermal={base:8.2f}  "
                  f"excess={excess:+8.2f}  z={z:+6.2f}  maxfibre={maxfib:3d}  "
                  f"[{time.time()-ta:.1f}s]")
        return rows

    print("--- EXCEPTIONAL ---")
    exc = run(PRIMES_EXC, "EXC")
    print("\n--- CONTROL ---")
    ctl = run(PRIMES_CTL, "CTL")

    print("\n" + "=" * 74 + "\nVERDICT\n" + "=" * 74)
    if not exc or not ctl:
        print("insufficient data"); return
    # compare excess and maxfibre distributions
    cex = [r["excess"] for r in ctl]; eex = [r["excess"] for r in exc]
    cmf = [r["maxfib"] for r in ctl]; emf = [r["maxfib"] for r in exc]
    cmu, csd = st.mean(cex), (st.pstdev(cex) or 1.0)
    print(f"control excess(R4 - thermal): {cmu:+.2f} +/- {csd:.2f}   "
          f"maxfibre {st.mean(cmf):.1f} (max {max(cmf)})")
    print(f"except. excess(R4 - thermal): {st.mean(eex):+.2f}          "
          f"maxfibre {st.mean(emf):.1f} (max {max(emf)})")
    print("\nper-exceptional z vs CONTROL excess distribution:")
    supported = 0
    for r in exc:
        z = (r["excess"] - cmu) / csd
        flag = "  <-- REMNANT" if z > 2 else ""
        if z > 2: supported += 1
        print(f"  p={r['p']:5d}  excess={r['excess']:+8.2f}  z_vs_ctl={z:+6.2f}"
              f"  maxfibre={r['maxfib']}{flag}")
    print()
    if supported >= 3:
        print(f"=> {supported}/5 exceptional primes are super-thermal outliers:")
        print("   CONJECTURE SUPPORTED at w=4 -- exceptional family = remnant set.")
    elif supported >= 1:
        print(f"=> only {supported}/5 exceptional primes pop: PARTIAL / inconclusive.")
    else:
        print("=> NO exceptional prime is a super-thermal outlier at w=4:")
        print("   the exceptional family is a rare EXACT coincidence, thermally")
        print("   invisible in the moment.  Remnant/black-hole picture is DECORATION;")
        print("   Layer-1 (rarity) and Layer-2 (coherence) are DECOUPLED.")
    print(f"\ntotal {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
