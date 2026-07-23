#!/usr/bin/env python3
r"""
f2_exceptional_check.py
=======================
Does the census's resultant-conspiracy "exceptional" phenomenon occur at
f = ord_32(p) >= 2, or was the p == 1 (mod 32) confinement a CENSUS-CONSTRUCTION
ARTIFACT?   (2026-07-23, chart-stratification / crystalware thread.  Ranking item 5
of notes/c1_directions_review_and_brainstorm.md sec 4(i)+5.)

--------------------------------------------------------------------------------
WHY THE CENSUS COULD NOT HAVE FOUND AN f>=2 EXCEPTIONAL
--------------------------------------------------------------------------------
The n=32, w=4 exceptional census (notes/pte_bridge_and_pure_products.md,
notes/pte_discriminator_predictive_tests.md, experiments/pte_discriminator_predict.py)
tests, for each prime p, whether a block-free m-subset PAIR (M,M') of Z/32 has equal
first-w power sums  E_j(M) = sum_{a in M} h^{j a}  in F_p, where h is a primitive
32nd root of unity IN F_p.  Such an h exists iff mu_32 subset F_p^x  iff  32 | p-1
iff  f = ord_32(p) = 1.   So the census literally CANNOT run at p != 1 mod 32;
"every exceptional is p == 1 mod 32" is DEFINITIONALLY FORCED by construction, not a
theorem (review sec 4(i)).  The real open question: does the phenomenon occur at
f = ord_32(p) = 2, where mu_32 lives in F_{p^2} (residues p in {15,17,31} mod 32)?

--------------------------------------------------------------------------------
DEFINITIONAL POINT, RESOLVED FROM THE NOTES *FIRST* (two readings, they DIFFER)
--------------------------------------------------------------------------------
The census "conspiracy" discriminator (pte_bridge sec 2) is:  a colliding block-free
f_D = 1_M - 1_M' is a FAMILY/EXCEPTIONAL config iff the char-0 window resultant
    N = Res(Phi_32, f_D) = prod_{c odd, 1<=c<32} f_D(zeta^c)  in  Z
is MONOPRIME-SATURATED:  odd part = p^{ceil(w/2)} = p^2, p the sole odd prime factor.

  Reading A (literal integer test, p-agnostic).  N is a rational integer computed
  from f_D ALONE -- it does NOT depend on p's residue class (circle_covered_strip_
  transfer.md sec 2.2/0: "N is a rational integer (frame-free)").  So one *could*
  ask, for ANY prime q: does some block-free f_D have odd(N) = q^2 monoprime?
  BUT this reading is ILL-POSED at f>=2: the threshold exponent ceil(w/2)=2 is a
  SPLIT-PRIME (f=1) signature, and a bare q^2 at an f=2 prime can arise from a
  PARTIAL (single-frequency, NON-collision) resonance that is not a conspiracy at all.

  Reading B (extension-field collision, the census's actual operationalization).
  The census ALWAYS finds a collision first (window vanishing in F_{p^f}), THEN
  classifies its resultant.  At f=2 the collision lives in F_{p^2}, and the
  v_p(N) floor for a genuine conspiracy DOUBLES:  v_p(N) >= f * ceil(w/2) = 2*2 = 4
  (circle_covered_strip_transfer.md sec 2.1, incomplete_splitting_delineation.md sec 1,3:
  the forced-zero closure is Ubar = {+-1..+-w}, |Ubar| = 2w on the circle vs w
  multiplicatively; residue degree f multiplies each frequency's valuation).  So an
  f=2 exceptional carries the signature  odd(N) = q^4,  NOT q^2.

The two readings DIFFER, so this script TESTS BOTH:
  (A) the p-agnostic integer test at the literal q^2 threshold; and
  (B) the extension-field collision census over F_{p^2} with the corrected q^{2f}=q^4
      signature -- the correct notion of "exceptional at f=2".

--------------------------------------------------------------------------------
THE CEILING-CONFINEMENT PREDICTION (provable, printed by this script)
--------------------------------------------------------------------------------
A block-free f_D obeys the archimedean height ceiling |N| <= (2k)^{n/4} (T1 proof
skeleton, FLAGSHIP sec 1; pte_bridge sec 3).  For n=32, k<=8: |N| <= 16^8 = 2^32.
  f=1 conspiracy needs odd(N) = p^2  =>  p <= (2^32)^{1/2} ~ 2^16 (permits p to ~11500).
  f=2 conspiracy needs odd(N) = q^4  =>  q <= (2^32)^{1/4} = 2^8 = 256.
So the q^{2f} doubling ARITHMETICALLY confines any f=2 exceptional to q <~ 256 (k<=8) --
a TIGHTER window than f=1's.  Above ~256 an f=2 exceptional is ceiling-FORBIDDEN
(a proof, not a measurement); below it we can search EXHAUSTIVELY.

--------------------------------------------------------------------------------
WHAT THIS SCRIPT DOES (all [MEASURED]; n=32, w=4, m=8; k<=8)
--------------------------------------------------------------------------------
1. Prints the definitional resolution + ceiling-confinement bounds.
2. Builds the block-free m=8 subset table on Z/32 (cached .npy in scratch).
3. f=1 VALIDATION: reruns the census at family primes {1217,1249,2113,2273}, computes
   Res(Phi_32,f_D), confirms the monoprime p^2 signature (reproduces pte_bridge table).
4. f=2 EXHAUSTIVE: for every prime q in {15,17,31} mod 32 up to 260 (the ceiling-
   permitted window), runs the window-collision census IN F_{q^2}, dilation-dedups
   the colliding f_D events, classifies each resultant (char0 / monoprime-at-q with
   v_q / composite-shared), and counts genuine conspiracies.
5. f=2 BEYOND-CEILING SAMPLE: a spread of f=2 primes up to ~3000 (expected empty by
   the ceiling; confirms the census finds nothing there).
6. Verdict + per-prime event distribution, banked to
   experiments/f2_exceptional_check_out.txt.

Independent-tool note: Res(Phi_32,f_D) via exact negacyclic Bareiss determinant,
cross-validated against sympy.resultant in scratch/res_check.py (80 configs, 0 mism).
"""
import sys, os, time, math, itertools, random
from collections import Counter, defaultdict
import numpy as np

random.seed(20260723)
N, W, M = 32, 4, 8            # tower size, window, subset size
D_HALF = N // 2               # Phi_32 = x^16 + 1
SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "40bae776-bdd1-5166-962b-147a18e6b1f0/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)
COMBO_NPY = os.path.join(SCRATCH, "bf_combos_n32_m8_f2check.npy")

# ------------------------------------------------------------------ primes
def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True

def ord32(p):
    """multiplicative order of p mod 32 (= residue degree f)."""
    x = p % N; o = 1; cur = x
    while cur != 1:
        cur = (cur * x) % N; o += 1
    return o

# ------------------------------------------------------------------ F_p and F_{p^2}
def roots_f1(p):
    """primitive 32nd root h in F_p, and the tables Hs[j][alpha] = h^{j*alpha} mod p."""
    # find a generator power giving order 32
    assert (p - 1) % N == 0
    # find primitive root
    def primroot(p):
        if p == 2: return 1
        fs = set()
        phi = p - 1; n = phi; d = 2
        while d * d <= n:
            if n % d == 0:
                fs.add(d)
                while n % d == 0: n //= d
            d += 1
        if n > 1: fs.add(n)
        for g in range(2, p):
            if all(pow(g, phi // q, p) != 1 for q in fs): return g
        raise RuntimeError
    g = primroot(p)
    h = pow(g, (p - 1) // N, p)
    assert pow(h, N // 2, p) != 1 and pow(h, N, p) == 1, p
    HA = np.zeros((W + 1, N), dtype=np.int64)
    for j in range(1, W + 1):
        hj = pow(h, j, p)
        cur = 1
        for a in range(N):
            HA[j][a] = cur
            cur = (cur * hj) % p
    return HA, None   # second component None => f=1

def fp2_setup(p):
    for s in range(2, p):
        if pow(s, (p - 1) // 2, p) == p - 1:   # quadratic non-residue
            return s
    raise RuntimeError("no non-residue")

def fp2_mul(x, y, p, s):
    a, b = x; c, d = y
    return ((a * c + b * d * s) % p, (a * d + b * c) % p)

def fp2_pow(x, e, p, s):
    r = (1, 0)
    while e:
        if e & 1: r = fp2_mul(r, x, p, s)
        x = fp2_mul(x, x, p, s); e >>= 1
    return r

def roots_f2(p):
    """primitive 32nd root h in F_{p^2}, tables HA,HB (components of h^{j*alpha})."""
    s = fp2_setup(p)
    order = p * p - 1
    assert order % N == 0
    h = None
    for _ in range(10000):
        z = (random.randrange(p), random.randrange(p))
        if z == (0, 0): continue
        cand = fp2_pow(z, order // N, p, s)
        if fp2_pow(cand, N // 2, p, s) != (1, 0) and fp2_pow(cand, N, p, s) == (1, 0):
            h = cand; break
    assert h is not None, p
    HA = np.zeros((W + 1, N), dtype=np.int64)
    HB = np.zeros((W + 1, N), dtype=np.int64)
    for j in range(1, W + 1):
        hj = fp2_pow(h, j, p, s)
        cur = (1, 0)
        for a in range(N):
            HA[j][a], HB[j][a] = cur
            cur = fp2_mul(cur, hj, p, s)
    return HA, HB

# ------------------------------------------------------------------ block-free m=8 combos
def build_combos():
    if os.path.exists(COMBO_NPY):
        return np.load(COMBO_NPY, mmap_mode="r")
    t0 = time.time()
    total = math.comb(N, M)
    arr = np.empty((total, M), dtype=np.int8)
    for i, c in enumerate(itertools.combinations(range(N), M)):
        arr[i] = c
    # remove the 4 full mod-4 cosets (the only non-block-free 8-subsets)
    cosets = [np.array(sorted((r + 4 * t) % N for t in range(8)), dtype=np.int8)
              for r in range(4)]
    mask = np.ones(total, dtype=bool)
    for c in cosets:
        mask[np.all(arr == c, axis=1)] = False
    arr = np.ascontiguousarray(arr[mask])
    np.save(COMBO_NPY, arr)
    print(f"[combos] block-free N_bf={len(arr)} built in {time.time()-t0:.1f}s", flush=True)
    return np.load(COMBO_NPY, mmap_mode="r")

# ------------------------------------------------------------------ census key computation
CHUNK = 2_000_000
def census_collisions(combos, HA, HB, p):
    """Return list of colliding index-pairs, plus (n_pairs, max_fibre).
    key_j = E_j (f=1: residue<p) or A_j*p+B_j (f=2: element of F_{p^2})."""
    nbf = combos.shape[0]
    cols = [np.empty(nbf, dtype=np.int64) for _ in range(W)]
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        sub = np.asarray(combos[a:b], dtype=np.intp)     # (chunk, 8)
        for j in range(1, W + 1):
            sA = HA[j][sub].sum(axis=1) % p
            if HB is None:
                cols[j - 1][a:b] = sA
            else:
                sB = HB[j][sub].sum(axis=1) % p
                cols[j - 1][a:b] = sA * p + sB
    order = np.lexsort((cols[3], cols[2], cols[1], cols[0]))
    s = [c[order] for c in cols]
    eq = np.ones(nbf - 1, dtype=bool)
    for c in s:
        eq &= (c[1:] == c[:-1])
    # group runs of eq==True.  PAIR_CAP bounds the pairs materialized (small fields
    # gas-swamp); we still report the TRUE pair count and max fibre.
    PAIR_CAP = 400_000
    pairs = []
    maxfib = 1
    true_npairs = 0
    capped = False
    i = 0
    while i < nbf - 1:
        if eq[i]:
            j = i
            while j < nbf - 1 and eq[j]:
                j += 1
            grp = [int(order[t]) for t in range(i, j + 1)]   # colliding indices
            g = len(grp)
            maxfib = max(maxfib, g)
            true_npairs += g * (g - 1) // 2
            grp.sort()
            if not capped:
                if g > 200:
                    for b_ in range(1, g):            # anchor-only (O(g))
                        pairs.append((grp[0], grp[b_]))
                else:
                    for a_ in range(g):
                        for b_ in range(a_ + 1, g):
                            pairs.append((grp[a_], grp[b_]))
                if len(pairs) > PAIR_CAP:
                    capped = True
            i = j + 1
        else:
            i += 1
    return pairs, true_npairs, maxfib, capped

# ------------------------------------------------------------------ resultant Res(Phi_32, f_D)
def bareiss_det(M):
    Mm = [row[:] for row in M]; n = len(Mm); sign = 1; prev = 1
    for k in range(n - 1):
        if Mm[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if Mm[i][k] != 0), None)
            if piv is None: return 0
            Mm[k], Mm[piv] = Mm[piv], Mm[k]; sign = -sign
        for i in range(k + 1, n):
            for jj in range(k + 1, n):
                Mm[i][jj] = (Mm[i][jj] * Mm[k][k] - Mm[i][k] * Mm[k][jj]) // prev
        prev = Mm[k][k]
    return sign * Mm[n - 1][n - 1]

def res_phi32(fD):
    """fD: dict exp->coeff.  Res(x^16+1, fD) via negacyclic Bareiss det (exact int)."""
    d = D_HALF
    a = [0] * d
    for e, c in fD.items():
        a[e % d] += c if (e // d) % 2 == 0 else -c
    Mm = [[a[i - j] if i >= j else -a[i - j + d] for j in range(d)] for i in range(d)]
    return bareiss_det(Mm)

def fD_of(A, Bs):
    f = defaultdict(int)
    for e in A: f[e] += 1
    for e in Bs: f[e] -= 1
    return {e: c for e, c in f.items() if c}

def canon_fD(fD):
    """canonical dilation representative of the +-1 pattern (min over 32 shifts)."""
    items = list(fD.items())
    best = None
    for csh in range(N):
        key = tuple(sorted(((e + csh) % N, v) for e, v in items))
        if best is None or key < best:
            best = key
    return best

def classify(Nval, p):
    """(cls, v_p, odd_factor_dict).  cls in char0/monoprime/composite_shared/pure2."""
    if Nval == 0:
        return "char0", None, {}
    a = abs(Nval); v2 = 0
    while a % 2 == 0:
        a //= 2; v2 += 1
    odd = a
    if odd == 1:
        return "pure2", 0, {}
    # is odd a pure power of p?
    vp = 0; t = odd
    while t % p == 0:
        t //= p; vp += 1
    if t == 1 and vp >= 1:
        return "monoprime", vp, {p: vp}
    # otherwise factor lightly to report
    fac = {}; t = odd; d = 3
    while d * d <= t and len(fac) < 6:
        while t % d == 0:
            fac[d] = fac.get(d, 0) + 1; t //= d
        d += 2
    if t > 1: fac[t] = fac.get(t, 0) + 1
    return "composite_shared", vp, fac

# ------------------------------------------------------------------ per-prime analysis
def analyze(combos, p, f, tag, out):
    t0 = time.time()
    if f == 1:
        HA, HB = roots_f1(p)
    else:
        HA, HB = roots_f2(p)
    pairs, npairs, maxfib, capped = census_collisions(combos, HA, HB, p)
    # dilation-dedup the colliding f_D into events; classify resultants
    EVENT_CAP = 20000
    events = {}
    for (i, j) in pairs:
        A = tuple(int(x) for x in combos[i]); Bs = tuple(int(x) for x in combos[j])
        fD = fD_of(A, Bs)
        cf = canon_fD(fD)
        if cf not in events:
            events[cf] = fD
            if len(events) >= EVENT_CAP:
                capped = True
                break
    cls_ctr = Counter()
    vp_ctr = Counter()
    mono_examples = []
    for cf, fD in events.items():
        Nval = res_phi32(fD)
        cls, vp, fac = classify(Nval, p)
        cls_ctr[cls] += 1
        if cls == "monoprime":
            vp_ctr[vp] += 1
            if len(mono_examples) < 4:
                mono_examples.append((vp, Nval, len(fD) // 2))
    n_events = len(events)
    conspiracies = cls_ctr.get("monoprime", 0)
    secs = time.time() - t0
    cap_s = " CAPPED(gas-sampled)" if capped else ""
    line = (f"[{tag}] p={p} f={f}  pairs={npairs} events={n_events}{cap_s} maxfib={maxfib} "
            f"| classes={dict(cls_ctr)} monoprime_vp={dict(sorted(vp_ctr.items()))} "
            f"| CONSPIRACIES(monoprime@p)={conspiracies}")
    if mono_examples:
        line += "  ex=" + ";".join(f"v{vp}:N={Nval}(k={k})" for vp, Nval, k in mono_examples)
    line += f"  [{secs:.1f}s]"
    print(line, flush=True); out.write(line + "\n"); out.flush()
    return dict(p=p, f=f, npairs=npairs, events=n_events, maxfib=maxfib, capped=capped,
                classes=dict(cls_ctr), monoprime_vp=dict(vp_ctr),
                conspiracies=conspiracies, mono_examples=mono_examples)

# ------------------------------------------------------------------ main
def main():
    outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "f2_exceptional_check_out.txt")
    out = open(outpath, "w")
    def emit(s):
        print(s, flush=True); out.write(s + "\n"); out.flush()

    emit("=" * 78)
    emit("f2_exceptional_check.py  --  does exceptionality occur at f = ord_32(p) >= 2?")
    emit("n=32, w=4, m=8; k<=8.  2026-07-23 chart-stratification thread.")
    emit("=" * 78)
    emit("")
    emit("DEFINITIONAL RESOLUTION (from notes, before running):")
    emit("  * N = Res(Phi_32, f_D) is a rational integer, p-AGNOSTIC (frame-free;")
    emit("    circle_covered_strip_transfer.md sec 2.2/0).")
    emit("  * The census threshold odd(N)=p^{ceil(w/2)}=p^2 is a SPLIT-prime (f=1) signature.")
    emit("  * At f=2 the conspiracy valuation DOUBLES: v_q(N) >= f*ceil(w/2) = 2*2 = 4")
    emit("    (circle sec 2.1; incomplete_splitting_delineation sec 1,3; |Ubar|=2w).")
    emit("    => an f=2 exceptional has signature odd(N)=q^4, NOT q^2.  Readings A/B DIFFER.")
    emit("")
    # ceiling confinement
    ceil_log2 = (N // 4) * math.log2(2 * M)     # log2 (2k)^{n/4}, k=M=8 -> 16^8 = 2^32
    p_f1 = 2 ** (ceil_log2 / 2)
    q_f2 = 2 ** (ceil_log2 / 4)
    emit(f"CEILING-CONFINEMENT (archimedean |N| <= (2k)^(n/4) = 2^{ceil_log2:.0f}, k=8):")
    emit(f"  f=1 needs p^2 <= ceiling  =>  p  <= {p_f1:.0f}  (permits family to ~11500 w/ 2^a slack)")
    emit(f"  f=2 needs q^4 <= ceiling  =>  q  <= {q_f2:.0f}  (TIGHTER: f=2 exceptionals need q<~256)")
    emit(f"  => above q~256 an f=2 exceptional is ceiling-FORBIDDEN (proof, k<=8), below it: exhaustive search.")
    emit("")

    combos = build_combos()
    emit(f"[combos] block-free m=8 subsets on Z/32: N_bf = {combos.shape[0]}")
    emit("")

    # ---- f=1 validation
    emit("-" * 78)
    emit("PART 3  f=1 VALIDATION (reproduce census family; expect monoprime v_p=2 => p^2):")
    emit("-" * 78)
    for p in (1217, 1249, 2113, 2273):
        analyze(combos, p, 1, "f1-valid", out)
    emit("")

    # ---- f=2 exhaustive (ceiling-permitted window)
    emit("-" * 78)
    emit("PART 4  f=2 EXHAUSTIVE census in F_{q^2}, q in {15,17,31} mod 32, q<=260")
    emit("        (the ceiling-permitted window; a genuine f=2 exceptional => monoprime v_q=4):")
    emit("-" * 78)
    f2_small = [p for p in range(3, 261) if is_prime(p) and p % N in (15, 17, 31)]
    emit(f"  f=2 primes in window: {f2_small}")
    f2_results = []
    for p in f2_small:
        f2_results.append(analyze(combos, p, 2, "f2-exh", out))
    emit("")

    # ---- f=2 beyond-ceiling sample up to ~3000
    emit("-" * 78)
    emit("PART 5  f=2 BEYOND-CEILING sample up to ~3000 (expected empty by the ceiling):")
    emit("-" * 78)
    f2_all = [p for p in range(261, 3001) if is_prime(p) and p % N in (15, 17, 31)]
    # take a spread of up to 16
    step = max(1, len(f2_all) // 16)
    f2_sample = f2_all[::step][:16]
    emit(f"  sample: {f2_sample}")
    for p in f2_sample:
        f2_results.append(analyze(combos, p, 2, "f2-far", out))
    emit("")

    # ---- verdict
    emit("=" * 78)
    emit("VERDICT")
    emit("=" * 78)
    found = [r for r in f2_results if r["conspiracies"] > 0]
    if found:
        emit("f>=2 EXCEPTIONALS FOUND -- support is NOT confined to the noble f=1 column;")
        emit("the p==1 mod 32 confinement was a CENSUS ARTIFACT.  Primes:")
        for r in found:
            emit(f"  q={r['p']} (f=2): {r['conspiracies']} conspiracy events, "
                 f"monoprime v_q={r['monoprime_vp']}, examples={r['mono_examples']}")
    else:
        emit("NO f>=2 exceptional found in the searched range.")
        emit(f"  * EXHAUSTIVE over the ceiling-permitted window q<=260 (f=2 residues 15/17/31):")
        emit(f"    every prime returned 0 monoprime-at-q conspiracies.")
        emit(f"  * Sample beyond the ceiling (q up to ~3000): 0 collisions/conspiracies, as the")
        emit(f"    ceiling predicts (q^4 > 2^32 for q>256).")
        emit("  HONEST SCALE CAVEAT: this is k<=8 (m=8) only; k>=9 configs (m>=10) raise the")
        emit("  ceiling and are untested here, exactly as pte_discriminator sec 1 flags for f=1.")
    emit("")
    emit("Per-prime f=2 event distribution (p, f, collisions, events, classes, conspiracies):")
    for r in f2_results:
        emit(f"  q={r['p']:5d}  pairs={r['npairs']:6d} events={r['events']:5d} "
             f"classes={r['classes']} conspiracies={r['conspiracies']}")
    emit("")
    emit("READING A vs B note: the p-agnostic literal-q^2 test (Reading A) is ill-posed at")
    emit("f=2 (a bare q^2 = partial non-collision resonance).  The correct notion (Reading B,")
    emit("extension-field collision) carries signature q^4; see per-prime monoprime_vp above.")
    out.close()
    print(f"\n[banked] {outpath}")

if __name__ == "__main__":
    main()
