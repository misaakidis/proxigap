#!/usr/bin/env python3
r"""
exceptional_residual_entropy.py
===============================
Test the falsifiable hypothesis:

  "The five exceptional primes {1217,1249,2113,2273,2657} are EXACTLY the primes
   with anomalous RESIDUAL ENTROPY = ground-state DEGENERACY N_max > 1, while
   generic primes have N_max = 1."

DEFINITIONS PINNED FROM THE CORPUS (2026-07-23):

* The exceptional set (arithmetic definition, pte_bridge_and_pure_products.md,
  pte_discriminator_predictive_tests.md, blockfree_census_B4.md) is defined at
      n = 32,  w = 4,  m = 8  (m=10 promotes 2657 and strengthens all five),
  domain mu_32 subset F_p^* (needs p == 1 mod 32, i.e. f = ord_32(p) = 1),
  on the BLOCK-FREE stratum (subset != a full mu_8-coset).
  p is EXCEPTIONAL iff there is a block-free f_D = 1_M - 1_{M'} with
  E_j(M)=E_j(M') (j=1..4) in F_p AND Res(Phi_32,f_D) = +-2^a * p^2 monoprime.

* The residual-entropy / ground-state-degeneracy object (ENTROPY_ROUND2_CORRECTIONS.md):
      G(z) = #{ M subset mu_n : |M|=m,  (E_1..E_w)(M) == z in F_p^w }
      Lambda_max = max_z G(z)          (ground-state ENERGY, = worst-case list size)
      N_max      = #{ z : G(z)=Lambda_max }   (ground-state DEGENERACY = residual entropy exp)
      residual entropy S(T->0) = log2 N_max.

  The corpus banked N_max only at w=2.  To test the hypothesis on the SAME object at
  the SAME parameters as the exceptional set, we compute Lambda_max / N_max for the
  FULL w=4 fibre object G(z), z=(E_1,E_2,E_3,E_4) in F_p^4, at n=32, m=8 (and m=10),
  over a range of primes p==1 mod 32 including all five exceptionals.

We report, per prime, for the FULL fibre object AND the z!=0 (bulk) sub-object AND the
block-free stratum:
  - Lambda_max, N_max, whether the argmax is the condensate z=0, G(0)
  - Lambda_max_bulk (max over z != 0), N_max_bulk, its number of mu_n dilation orbits
  - Lambda_max_bf (block-free max) -- the census object where exceptionality is defined

All fibre tables are EXACT integer enumeration; every prime asserts sum G = C(n,m).

Usage: python3 experiments/exceptional_residual_entropy.py [m8|m10|both]
"""
import sys, os, json, time, math, itertools
import numpy as np

N = 32
EXCEPTIONAL = {1217, 1249, 2113, 2273, 2657}
SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "19ba64e3-525d-5bdc-9790-f0574cbe4738/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)
OUTDIR = os.path.dirname(os.path.abspath(__file__))


def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0:
            return False
        i += 2
    return True


def primes_1mod32(lo, hi):
    return [p for p in range(lo, hi + 1) if p % N == 1 and is_prime(p)]


def prim_root(p):
    fac, mm, d = [], p - 1, 2
    while d * d <= mm:
        if mm % d == 0:
            fac.append(d)
            while mm % d == 0:
                mm //= d
        d += 1
    if mm > 1:
        fac.append(mm)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def mu_root(p, n):
    """A generator h of the order-n subgroup (n a power of 2)."""
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    assert pow(h, n, p) == 1 and pow(h, n // 2, p) != 1
    return h


def build_combos(m):
    """int8 array of all C(N,m) m-subsets of Z/N, cached."""
    path = os.path.join(SCRATCH, f"combos_n{N}_m{m}.npy")
    if os.path.exists(path):
        return np.load(path, mmap_mode="r")
    t0 = time.time()
    total = math.comb(N, m)
    arr = np.empty((total, m), dtype=np.int8)
    for i, c in enumerate(itertools.combinations(range(N), m)):
        arr[i] = c
    np.save(path, arr)
    print(f"[combos] m={m}: {total} subsets built in {time.time()-t0:.1f}s", flush=True)
    return np.load(path, mmap_mode="r")


def coset_row_indices(combos, m):
    """Indices (in the combos array) of the 4 full mu_8-cosets {r,r+4,...,r+28}.
    These are the only non-block-free m=8 subsets; for m!=8 returns []."""
    if m != 8:
        return []
    idx = []
    for r in range(4):
        coset = np.array(sorted((r + 4 * t) % N for t in range(8)), dtype=np.int8)
        hit = np.where(np.all(np.asarray(combos) == coset, axis=1))[0]
        assert hit.size == 1, (r, hit)
        idx.append(int(hit[0]))
    return idx


def power_sum_keys(combos, p, m, chunk=3_000_000):
    """Return int64 array keys[i] = encode(E1,E2,E3,E4)(subset i) in F_p,
    plus the length-N power tables for locating z=0. Exact; no overflow for p^4<2^63."""
    h = mu_root(p, N)
    # x[a] = h^a ; powers x1..x4
    x1 = np.array([pow(h, a, p) for a in range(N)], dtype=np.int64)
    x2 = (x1 * x1) % p
    x3 = (x2 * x1) % p
    x4 = (x2 * x2) % p
    tabs = [x1, x2, x3, x4]
    nsub = combos.shape[0]
    keys = np.empty(nsub, dtype=np.int64)
    assert p ** 4 < 2 ** 62, f"p={p} too large for int64 4-tuple key"
    for a in range(0, nsub, chunk):
        b = min(a + chunk, nsub)
        sub = np.asarray(combos[a:b], dtype=np.intp)          # (chunk, m)
        e1 = tabs[0][sub].sum(axis=1) % p
        e2 = tabs[1][sub].sum(axis=1) % p
        e3 = tabs[2][sub].sum(axis=1) % p
        e4 = tabs[3][sub].sum(axis=1) % p
        keys[a:b] = ((e1 * p + e2) * p + e3) * p + e4
    return keys


def analyze_prime(combos, p, m, coset_idx):
    t0 = time.time()
    keys = power_sum_keys(combos, p, m)
    nsub = keys.shape[0]
    # z = 0 key
    z0key = 0  # E1=E2=E3=E4=0 -> encoded 0

    uniq, counts = np.unique(keys, return_counts=True)
    assert int(counts.sum()) == nsub == math.comb(N, m)

    Lam = int(counts.max())
    Nmax = int((counts == Lam).sum())
    # G(0) and whether argmax is z=0
    z0pos = np.searchsorted(uniq, z0key)
    G0 = int(counts[z0pos]) if (z0pos < uniq.size and uniq[z0pos] == z0key) else 0
    argmax_is_z0 = (G0 == Lam)

    # BULK object: exclude z=0
    if z0pos < uniq.size and uniq[z0pos] == z0key:
        bulk_counts = np.delete(counts, z0pos)
    else:
        bulk_counts = counts
    Lam_bulk = int(bulk_counts.max()) if bulk_counts.size else 0
    Nmax_bulk = int((bulk_counts == Lam_bulk).sum()) if bulk_counts.size else 0
    # bulk max fibres come in mu_n dilation orbits (size dividing n); report orbit count
    orbits_bulk = Nmax_bulk / N  # generic orbit size = n; informational

    # BLOCK-FREE object (m=8): remove the 4 coset subsets, which all sit at z=0.
    Lam_bf = Nmax_bf = None
    if coset_idx:
        mask = np.ones(nsub, dtype=bool)
        mask[coset_idx] = False
        bf_uniq, bf_counts = np.unique(keys[mask], return_counts=True)
        assert int(bf_counts.sum()) == nsub - len(coset_idx)
        Lam_bf = int(bf_counts.max())
        Nmax_bf = int((bf_counts == Lam_bf).sum())
        # block-free BULK max (exclude z=0) -- the census's actual worst case
        bf_z0 = np.searchsorted(bf_uniq, z0key)
        if bf_z0 < bf_uniq.size and bf_uniq[bf_z0] == z0key:
            bf_bulk = np.delete(bf_counts, bf_z0)
        else:
            bf_bulk = bf_counts
        Lam_bf_bulk = int(bf_bulk.max()) if bf_bulk.size else 0
        Nmax_bf_bulk = int((bf_bulk == Lam_bf_bulk).sum()) if bf_bulk.size else 0
    else:
        Lam_bf_bulk = Nmax_bf_bulk = None

    secs = time.time() - t0
    rec = dict(p=p, m=m, exceptional=(p in EXCEPTIONAL),
               Lam=Lam, Nmax=Nmax, argmax_is_z0=argmax_is_z0, G0=G0,
               Lam_bulk=Lam_bulk, Nmax_bulk=Nmax_bulk, orbits_bulk=orbits_bulk,
               Lam_bf=Lam_bf, Nmax_bf=Nmax_bf,
               Lam_bf_bulk=Lam_bf_bulk, Nmax_bf_bulk=Nmax_bf_bulk,
               secs=round(secs, 1))
    star = "*EXC*" if p in EXCEPTIONAL else "     "
    print(f"[{star}] p={p:5d} m={m}  Lam={Lam:3d} Nmax={Nmax:8d} z0argmax={int(argmax_is_z0)} "
          f"G0={G0:3d} | bulk: Lam={Lam_bulk:3d} Nmax={Nmax_bulk:6d} orb={orbits_bulk:6.1f} "
          f"| bf_bulk: Lam={Lam_bf_bulk} Nmax={Nmax_bf_bulk}  [{secs:.1f}s]", flush=True)
    return rec


def run(m, lo, hi, extra=(), only=None):
    combos = build_combos(m)
    coset_idx = coset_row_indices(combos, m)
    if only is not None:
        prlist = sorted(set(only) | set(EXCEPTIONAL))
    else:
        prlist = sorted(set(primes_1mod32(lo, hi)) | set(EXCEPTIONAL) | set(extra))
    prlist = [p for p in prlist if p ** 4 < 2 ** 62]
    print(f"\n=== m={m}: {len(prlist)} primes p==1 mod 32 in [{lo},{hi}] (+exceptionals) ===")
    print(f"    range logged: {prlist[0]}..{prlist[-1]};  exceptionals in range: "
          f"{sorted(EXCEPTIONAL & set(prlist))}", flush=True)
    recs = []
    outpath = os.path.join(OUTDIR, f"exceptional_residual_entropy_m{m}.json")
    for p in prlist:
        recs.append(analyze_prime(combos, p, m, coset_idx))
        json.dump(recs, open(outpath, "w"), indent=1)  # incremental
    return recs


def adjudicate(recs, m):
    print(f"\n----- ADJUDICATION  (m={m}) -----")
    exc = [r for r in recs if r["exceptional"]]
    gen = [r for r in recs if not r["exceptional"]]
    print("Hypothesis A (literal): exceptional <=> N_max(full) > 1")
    exc_Nm = {r["p"]: r["Nmax"] for r in exc}
    gen_Nm1 = [r["p"] for r in gen if r["Nmax"] == 1]
    gen_Nmg = [r["p"] for r in gen if r["Nmax"] > 1]
    print(f"  exceptional N_max(full): {exc_Nm}")
    print(f"  generic with N_max(full)==1: {len(gen_Nm1)}/{len(gen)}  e.g. {gen_Nm1[:8]}")
    print(f"  generic with N_max(full)>1 : {len(gen_Nmg)}/{len(gen)}  {gen_Nmg}")
    print("Alt reading: exceptional <=> block-free BULK degeneracy Lambda_bf_bulk >= 2")
    exc_bf = {r["p"]: r["Lam_bf_bulk"] for r in exc}
    gen_bf2 = [r["p"] for r in gen if (r["Lam_bf_bulk"] or 0) >= 2]
    print(f"  exceptional Lambda_bf_bulk: {exc_bf}")
    print(f"  generic with Lambda_bf_bulk>=2: {gen_bf2}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "m8"
    all_recs = {}
    if mode in ("m8", "both"):
        # full sweep at m=8: p==1 mod 32 up to 4000 covers all five exceptionals
        # (1217,1249,2113,2273,2657 all < 4000); plus a fresh-band spot check.
        r8 = run(8, 97, 4000, extra=(4001, 4993, 6113, 7297))
        adjudicate(r8, 8)
        all_recs[8] = r8
    if mode in ("m10", "both"):
        # m=10 is heavier (C(32,10)=64.5M); 2657 is m=10-only. Targeted subset:
        # all five exceptionals + a spanning generic sample (small live-gas -> past death).
        r10 = run(10, 97, 3200, only=(97, 193, 353, 641, 1153, 1409, 2593, 3169))
        adjudicate(r10, 10)
        all_recs[10] = r10
    print("\n[done]")
