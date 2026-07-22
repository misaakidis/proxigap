#!/usr/bin/env python3
"""
defect_edge_m12.py -- the k>=11 door: an m=12 block-free census (w=4 only) at TARGETED
primes, measuring the defect-spectrum invariant

    P(K) = max{ p : the window resultant N = Res(Phi_32, f_D) of some block-free
                     balanced +-1 config f_D with support parameter k <= K is
                     MONOPRIME-SATURATED at p  (N = +-2^a * p^2, p the SOLE odd
                     prime factor, v_p(N) = 2 = ceil(w/2)) }.

(2026-07-22, supersolid-informed / defect-edge agent.  Companions:
 notes/pte_discriminator_predictive_tests.md (family {1217,1249,2113,2273,2657},
 bounded-p: extinct by 2657 at m<=10, ceiling ~11585, the k>=11 door), notes/
 pte_bridge_and_pure_products.md (the Res discriminator), notes/blockfree_census_B4.md
 (+ addendum).  Reuses the census engine of experiments/blockfree_census_B4.py and the
 Res(Phi_32,.) path of experiments/pte_discriminator_predict.py, INDEPENDENT of the
 census power-sum path (sympy resultant on the recovered subsets).)

WHY MONOPRIME, not literal p^2|N.  Every block-free collision at a split working prime p
(p = 1 mod 32) satisfies p^2 | N automatically: the odd window indices {1,3} force
f_D(zeta^1) = f_D(zeta^3) = 0 mod the prime 𝔭 above p, and complex-conjugate pairing makes
v_p even, hence >= 2 (pte_bridge §2-3, MEASURED = 2).  So "literal p^2|N" tracks only gas
death (grows with the block-free capacity N_bf^{2/w} ~ 15033 at m=12) and does NOT single
out 2273/2657.  The invariant that DOES is monoprime-saturation: p the sole odd factor of
N.  P(K) is defined on that signature, matching the measured P(8)=2273, P(10)=2657.

CELLS.  n=32, d0=8, B=4, w=4, m=12 (k = |M Δ M'|/2 in {>=1 .. 12}, so k up to 12 = the
k>=11 door).  Block-free = no full residue class mod B=4 (no full mu_8-coset).

TARGETS.  Family probe {1249, 2273, 2657} (m=12 amplification vs m=10) FIRST, then every
prime p = 1 mod 32 in (2657, 12000] ascending (65 primes).  Ascending order means an
honest cap (if too slow) still covers the low band where events are densest.

PER PRIME (w=4): sorted base-p syndrome keys (chunked, memory-light) -> groups -> all
colliding block-free pairs -> dedupe to dilation orbit-events (canonical rotation) ->
factor N = Res(Phi_32, f_D) of each distinct event (sympy factorint, instant on <= 17-digit
N) -> classify monoprime / composite_shared / char0.  Records: n_pairs, orbit-events,
max_fibre, symdiff k-histogram, per-event resultant classes, and every MONOPRIME event
(N, v_p, k).  P(12) = max p with >= 1 monoprime event.  Also reports P_literal (max p with
any collision = gas edge) for contrast.

UNITS: subset pairs; /32 for dilation orbit-events.  All numeric rows [MEASURED]; n=32,w=4.

Resumable: writes SCRATCH/defect_edge_m12.json after every prime; on restart skips primes
already present.  build subcommand streams the block-free m=12 combos to an int8 memmap
(2.71 GB) once.

Usage:
  python3 experiments/defect_edge_m12.py build            # one-time memmap (~min)
  python3 experiments/defect_edge_m12.py calibrate <p>    # time a single prime
  python3 experiments/defect_edge_m12.py census [pmax]    # full run (default pmax=12000)
Output: SCRATCH/defect_edge_m12.json
"""
import sys, os, json, time, math, itertools
from collections import Counter, defaultdict

import numpy as np
from sympy import isprime, primitive_root, symbols, Poly, resultant, ZZ, factorint

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)
N, B, D0, W, M = 32, 4, 8, 4, 12
CHUNK = 4_000_000
X = symbols('x')
_PHI32 = Poly(X**16 + 1, X, domain=ZZ)
OUT = os.path.join(SCRATCH, "defect_edge_m12.json")
FAMILY = [1249, 2273, 2657]

# ---------------------------------------------------------------- primes / roots

def band_primes(lo, hi):
    return [p for p in range(lo, hi + 1) if p % N == 1 and isprime(p)]

def h_of(p):
    g = primitive_root(p)
    h = pow(g, (p - 1) // N, p)
    assert pow(h, N // 2, p) != 1, p
    return h

# ---------------------------------------------------------------- memmap

def nbf_of(m):
    total = math.comb(N, m)
    bad = 0
    for j in range(1, B + 1):
        if j * D0 > m:
            break
        bad += (-1) ** (j + 1) * math.comb(B, j) * math.comb(N - j * D0, m - j * D0)
    return total - bad

def memmap_path(m):
    return os.path.join(SCRATCH, f"bf_combos_n32_m{m}.npy")

def build_memmap(m=M):
    path = memmap_path(m)
    nbf = nbf_of(m)
    if os.path.exists(path) and os.path.getsize(path) == nbf * m:
        print(f"[build] m={m} memmap already present: N_bf={nbf:,}")
        return path, nbf
    print(f"[build] streaming block-free m={m} combos -> {path} (N_bf={nbf:,}, "
          f"{nbf*m/1e9:.2f} GB)")
    mm = np.memmap(path, dtype=np.int8, mode="w+", shape=(nbf, m))
    it = itertools.combinations(range(N), m)
    pos, t0 = 0, time.time()
    while True:
        flat = np.fromiter(
            itertools.chain.from_iterable(itertools.islice(it, CHUNK)),
            dtype=np.int8)
        if flat.size == 0:
            break
        arr = flat.reshape(-1, m)
        res = arr % B
        full = np.zeros(len(arr), dtype=bool)
        for j in range(B):
            full |= (res == j).sum(axis=1) == D0
        keep = arr[~full]
        mm[pos:pos + len(keep)] = keep
        pos += len(keep)
        if pos and (pos // CHUNK) != ((pos - len(keep)) // CHUNK):
            print(f"    ... {pos:,}/{nbf:,} ({time.time()-t0:.0f}s)", flush=True)
    assert pos == nbf, (pos, nbf)
    mm.flush(); del mm
    print(f"[build] done: N_bf={pos:,} in {time.time()-t0:.0f}s")
    return path, nbf

def load_bf(m=M):
    path = memmap_path(m)
    nbf = nbf_of(m)
    assert os.path.exists(path) and os.path.getsize(path) == nbf * m, \
        f"memmap missing/wrong size; run `build` first ({path})"
    return np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, m)), nbf

# ---------------------------------------------------------------- syndrome keys (w=4)

def w4_keys(bf, nbf, p, h):
    """Sorted-later base-p keys z1..z4 (chunked, no full index materialization)."""
    Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        X0 = Hs[bf[a:b].astype(np.intp)]      # (chunk, m) int64 < p
        k = X0.sum(axis=1) % p                # z1
        Y = X0.copy()
        for _ in range(W - 1):                # z2, z3, z4
            Y = (Y * X0) % p
            k = k * p + (Y.sum(axis=1) % p)
        key[a:b] = k
    return key

def groups_from_keys(k):
    order = np.argsort(k)          # default introsort; grouping needs no stability
    ks = k[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    return np.split(order, bnd)

# ---------------------------------------------------------------- resultant / class

def fD_of(M_, Mp):
    f = defaultdict(int)
    for e in M_: f[e] += 1
    for e in Mp: f[e] -= 1
    return {e: a for e, a in f.items() if a}

def norm_via_resultant(fD):
    fpoly = Poly(sum(a * X**e for e, a in fD.items()), X, domain=ZZ)
    return int(resultant(_PHI32, fpoly))

def classify_resultant(Nv, p):
    """(class, v_p, factorization-of-odd-part). Classes: char0 (N=0), pure2power,
    monoprime (p sole odd factor, v_p==2), monoprime_offvp (p sole odd factor, v_p!=2),
    composite_shared (extra odd prime)."""
    if Nv == 0:
        return "char0", None, {}
    a = abs(Nv); v2 = 0
    while a % 2 == 0:
        a //= 2; v2 += 1
    if a == 1:
        return "pure2power", 0, {}
    fac = factorint(a)
    vp = fac.get(p, 0)
    other = {q: e for q, e in fac.items() if q != p}
    if vp >= 1 and not other:
        return ("monoprime" if vp == 2 else "monoprime_offvp"), vp, dict(fac)
    return "composite_shared", vp, dict(fac)

def canon_pair_dilation(A, Bs):
    best = None
    for c in range(N):
        rA = tuple(sorted((e + c) % N for e in A))
        rB = tuple(sorted((e + c) % N for e in Bs))
        key = tuple(sorted((rA, rB)))
        if best is None or key < best:
            best = key
    return best

# ---------------------------------------------------------------- per prime

def analyze_prime(p, bf, nbf, pairs_cap=400_000):
    t0 = time.time()
    h = h_of(p)
    key = w4_keys(bf, nbf, p, h)
    groups = groups_from_keys(key)
    del key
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
    EU = (nbf * (nbf - 1) // 2) / p ** W
    out = dict(p=p, n_pairs=npairs, max_fibre=int(maxfib),
               E_U_pairs=round(EU, 3),
               ratio_r=(round(npairs / EU, 4) if EU > 0 else None))
    if npairs == 0:
        out["secs"] = round(time.time() - t0, 1)
        out["monoprime_events"] = 0
        return out
    if npairs > pairs_cap:
        out["note"] = f"npairs>{pairs_cap}: gas-bulk, per-pair resultants skipped"
        out["discriminator"] = "not_computed(gas_bulk)"
        out["secs"] = round(time.time() - t0, 1)
        out["monoprime_events"] = None
        return out
    # dedupe to dilation orbit-events, k-hist
    events = {}
    khist = Counter()
    for (i, j) in pairs:
        A = tuple(int(x) for x in bf[i]); Bs = tuple(int(x) for x in bf[j])
        khist[len(set(A) ^ set(Bs)) // 2] += 1
        cr = canon_pair_dilation(A, Bs)
        if cr not in events:
            events[cr] = (A, Bs)
    out["dilation_orbit_events"] = len(events)
    out["symdiff_k_hist"] = {int(kk): int(c) for kk, c in sorted(khist.items())}
    # factor every distinct event
    ev_classes = Counter()
    mono_details = []          # every monoprime event: (N, v_p, k)
    mono_khist = Counter()
    examples = defaultdict(list)
    for cr, (A, Bs) in events.items():
        fD = fD_of(A, Bs)
        Nv = norm_via_resultant(fD)
        cls, vp, fac = classify_resultant(Nv, p)
        ev_classes[cls] += 1
        kk = len(fD) // 2
        if cls in ("monoprime", "monoprime_offvp"):
            mono_details.append(dict(N=Nv, v_p=vp, k=kk))
            mono_khist[kk] += 1
        if len(examples[cls]) < 3:
            examples[cls].append(
                dict(N=Nv, v_p=vp, k=kk,
                     factor={int(q): int(e) for q, e in fac.items()}))
    out["event_resultant_classes"] = dict(ev_classes)
    out["event_examples"] = {c: v for c, v in examples.items()}
    n_mono = ev_classes.get("monoprime", 0) + ev_classes.get("monoprime_offvp", 0)
    out["monoprime_events"] = int(n_mono)
    out["monoprime_k_hist"] = {int(k): int(v) for k, v in sorted(mono_khist.items())}
    if mono_details:
        # keep a few, with the extremal-k ones
        mono_details.sort(key=lambda d: (-d["k"],))
        out["monoprime_detail"] = mono_details[:8]
    comp = ev_classes.get("composite_shared", 0)
    char0 = ev_classes.get("char0", 0)
    if n_mono and not comp:
        disc = "monoprime_saturated"
    elif comp and not n_mono:
        disc = "composite_shared"
    elif n_mono and comp:
        disc = "mixed"
    elif char0:
        disc = "char0_only"
    else:
        disc = "other"
    out["discriminator"] = disc
    out["secs"] = round(time.time() - t0, 1)
    return out

# ---------------------------------------------------------------- driver

def load_out():
    if os.path.exists(OUT):
        try:
            return json.load(open(OUT))
        except Exception:
            pass
    return dict(n=N, m=M, w=W, d0=D0, B=B, N_bf=nbf_of(M),
                gas_capacity_Nbf_2overw=round(nbf_of(M) ** (2.0 / W), 1),
                units="subset pairs; /32 = dilation orbit-events; all [MEASURED]",
                note=("P(12)=max p with a MONOPRIME-saturated event (p sole odd factor, "
                      "N=2^a p^2). Every collision has p^2|N (split floor) so literal "
                      "p^2|N = gas edge; monoprime is the exceptional signature."),
                results={})

def save_out(o):
    tmp = OUT + ".tmp"
    with open(tmp, "w") as f:
        json.dump(o, f, indent=1)
    os.replace(tmp, OUT)

def summarize(o):
    res = o["results"]
    mono_primes = [int(ps) for ps, r in res.items()
                   if r.get("monoprime_events")]
    collide_primes = [int(ps) for ps, r in res.items() if r.get("n_pairs", 0) > 0]
    o["P12_monoprime"] = max(mono_primes) if mono_primes else None
    o["P_literal_gasedge"] = max(collide_primes) if collide_primes else None
    o["monoprime_primes"] = sorted(mono_primes)
    o["above_2657_monoprime"] = sorted(p for p in mono_primes if p > 2657)
    o["verdict_new_exceptional_above_2657"] = bool(o["above_2657_monoprime"])

def census(pmax=12000):
    path, nbf = load_bf(M)
    bf, _ = path, nbf
    bf = np.memmap(memmap_path(M), dtype=np.int8, mode="r", shape=(nbf, M))
    o = load_out()
    targets = FAMILY + band_primes(2658, pmax)
    print(f"[census] {len(targets)} targets (family {FAMILY} + {len(targets)-3} band "
          f"primes in (2657,{pmax}]); N_bf={nbf:,}; gas capacity ~{nbf**(0.5):.0f}")
    for p in targets:
        if str(p) in o["results"]:
            print(f"  p={p}: already done, skip")
            continue
        r = analyze_prime(p, bf, nbf)
        o["results"][str(p)] = r
        summarize(o)
        save_out(o)
        print(f"  p={p}: pairs={r['n_pairs']} ev={r.get('dilation_orbit_events','-')} "
              f"maxfib={r['max_fibre']} r={r['ratio_r']} mono={r.get('monoprime_events')} "
              f"disc={r.get('discriminator','-')} kh={r.get('symdiff_k_hist','-')} "
              f"[{r['secs']}s]  P12={o['P12_monoprime']}", flush=True)
    summarize(o); save_out(o)
    print(f"\n[census] DONE. P(12) monoprime = {o['P12_monoprime']}; "
          f"gas edge = {o['P_literal_gasedge']}; "
          f"new exceptional >2657: {o['above_2657_monoprime']}")
    return o

# ---------------------------------------------------------------- main

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "census"
    if cmd == "build":
        build_memmap(M)
    elif cmd == "calibrate":
        p = int(sys.argv[2]) if len(sys.argv) > 2 else 2689
        bf, nbf = load_bf(M)
        r = analyze_prime(p, bf, nbf)
        print(json.dumps(r, indent=1))
    elif cmd == "census":
        pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 12000
        census(pmax)
    else:
        raise SystemExit(f"unknown subcommand {cmd}")
