#!/usr/bin/env python3
"""
FRI-DAS repricing table — the DAS analogue of the STARK pricing table
(experiments/fri_pricing_table.py).

Prices the data-availability-sampling (DAS) guarantee for a FRI-based DAS
construction (FRIDA 2024/248 line; 2026/1055 beyond-unique-decoding) at FOUR
proximity radii, and answers the sharp question:

    Does DAS's small-domain regime (n ~ 2^13..2^16) REVIVE the 31-bit strip?

Model (the generic query-phase / sampling term; see notes/fri_das_repricing.md
for the fence and the paper-specific commitment-size constants tagged
[UNVERIFIED] behind the eprint PDF wall):

  A FRI-DAS commitment is a Merkle root over an alleged word w. FRI proximity
  guarantees w is delta-close to the RS code; a queried symbol may be one of
  the delta*n CORRUPTED positions (errors, not erasures). To force a unique
  reconstructable codeword the scheme must guarantee decoding up to some radius
  delta. The larger the guaranteed delta, the more corruption each sample
  detects: per-sample EVASION probability = (1-delta), so

        bits_per_sample = -log2(1 - delta),
        samples for confidence lambda:  q = ceil(lambda / bits_per_sample).

  Larger radius (Johnson > unique) => more bits/sample => FEWER samples =>
  smaller commitments/proofs. This is exactly why 2026/1055 (Johnson) beats
  FRIDA (unique), and why KZG-DAS (per-cell binding => pure ERASURE decoding at
  the info-theoretic capacity limit) is off this axis entirely.

The four radii (relative agreement m/n = 1-delta = rho + gamma, gap gamma):
  (a) unique decoding   delta_U   = (1-rho)/2        1-delta_U = (1+rho)/2
  (b) Johnson           delta_J   = 1 - sqrt(rho)    1-delta_J = sqrt(rho)     (gamma_J = sqrt(rho)-rho)
  (c) our covered strip delta*    = 1-rho-gamma*     1-delta*  = rho+gamma*    (gamma* = (1+log2 n)/(2 log2 p))
  (d) capacity          delta_cap = 1-rho            1-delta_cap = rho

  Strip (c) is PAST JOHNSON and nonempty iff gamma* < gamma_J.

Workload anchor: EIP-4844/PeerDAS blobs = 4096 field elements, 2x RS extension
(=> rho=1/2, n = 8192 = 2^13). DAS blows domains up to n ~ 2^13..2^16; the field
is a CHOICE (KZG-DAS uses the 255-bit BLS scalar field; a transparent FRI-DAS
picks its own). We show a 31-bit (BabyBear-class) and a 64-bit (Goldilocks-class)
instantiation so the table itself displays the field-gating.

Pure stdlib. Regenerates every number in notes/fri_das_repricing.md.
"""

import math

# ---- fields (base prime; log2 p is what gates the strip, R6 base-field lever) ----
FIELDS = {
    "BabyBear(31b)": (1 << 31) - (1 << 27) + 1,          # 2013265921, log2 ~ 30.907
    "Goldilocks(64b)": (1 << 64) - (1 << 32) + 1,        # ~ 2^64, log2 ~ 64.000
}
LOG2P = {name: math.log2(p) for name, p in FIELDS.items()}

RATES = {"1/2 (2x, deployed)": 0.5, "1/4 (4x)": 0.25, "1/8 (8x)": 0.125, "1/16 (16x)": 0.0625}
DOMAINS = [9, 10, 11, 12, 13, 14, 15, 16]   # log2 n; DAS small-domain regime (2^9 = 2D-danksharding COLUMN .. 2^16)
LAMBDAS = [20, 30, 50]       # confidence targets (bits); DAS per-client soundness

# Deployed workload anchors (per-codeword message length k, in field elements):
#   EIP-4844 blob (1D RS over whole blob, DEPLOYED PeerDAS): k = 4096 = 2^12  ->  n = k/rho  (row codeword)
#   FUTURE full-2D-danksharding COLUMN (256 blobs -> 512):  k = 256  = 2^8   ->  n = k/rho  (short codeword; roadmap, KZG)
BLOB_K_LOG2 = 12      # 4096-element EIP-4844 blob = danksharding ROW codeword (deployed 1D)
DANK2D_K_LOG2 = 8     # 256-element future-2D-danksharding COLUMN codeword (roadmap, not deployed)


def gamma_star(log2n, log2p):
    return (1.0 + log2n) / (2.0 * log2p)


def gamma_J(rho):
    return math.sqrt(rho) - rho


def bits_per_sample(one_minus_delta):
    # -log2(evasion prob); one_minus_delta = agreement fraction = rho + gamma
    return -math.log2(one_minus_delta)


def radii(rho, log2n, log2p):
    """Return dict of (radius delta, agreement 1-delta, bits/sample) for the 4 regimes."""
    gs = gamma_star(log2n, log2p)
    gj = gamma_J(rho)
    out = {}
    # (a) unique decoding
    a_agree = (1.0 + rho) / 2.0
    out["unique"] = (1.0 - a_agree, a_agree, bits_per_sample(a_agree))
    # (b) Johnson
    b_agree = math.sqrt(rho)
    out["Johnson"] = (1.0 - b_agree, b_agree, bits_per_sample(b_agree))
    # (c) our covered strip (only meaningful if nonempty)
    c_agree = rho + gs
    out["ours"] = (1.0 - c_agree, c_agree, bits_per_sample(c_agree))
    # (d) capacity
    out["capacity"] = (1.0 - rho, rho, bits_per_sample(rho))
    out["_gamma_star"] = gs
    out["_gamma_J"] = gj
    out["_nonempty"] = gs < gj
    return out


def hr(c="-", n=94):
    print(c * n)


def section(title):
    print()
    hr("=")
    print(title)
    hr("=")


# --------------------------------------------------------------------------- #
section("1. THE SHARP QUESTION: does DAS's small-domain regime revive the 31-bit strip?")
# --------------------------------------------------------------------------- #
log2p31 = LOG2P["BabyBear(31b)"]
print(f"BabyBear log2 p = {log2p31:.4f}  (strip nonempty iff gamma* = (1+log2 n)/(2 log2 p) < gamma_J = sqrt(rho)-rho)\n")
print(f"  {'rho':>16} {'gamma_J':>9} | " + " ".join(f"n=2^{v}" for v in DOMAINS))
revival = []
for rlabel, rho in RATES.items():
    gj = gamma_J(rho)
    cells = []
    for v in DOMAINS:
        gs = gamma_star(v, log2p31)
        if gs < gj:
            width = gj - gs
            cells.append(f"NONEMPTY(w={width:.4f})")
            revival.append((rlabel, rho, v, gs, gj, width))
        else:
            cells.append("empty        ")
    print(f"  {rlabel:>16} {gj:>9.4f} | " + " ".join(f"{c:>14}" for c in cells))

print()
print("  31-bit REVIVAL cells (nonempty covered strip on a 31-bit field):")
if not revival:
    print("    (none)")
for rlabel, rho, v, gs, gj, width in revival:
    delta_star = 1.0 - rho - gs
    delta_J = 1.0 - math.sqrt(rho)
    print(f"    rho={rlabel:<16} n=2^{v}: strip (gamma*,gamma_J)=({gs:.4f},{gj:.4f}) width {width:.4f}; "
          f"delta*={delta_star:.4f} > delta_J={delta_J:.4f}  (+{(delta_star-delta_J)/delta_J*100:.1f}% radius, PAST JOHNSON)")

print()
print("  ==> Deployed PeerDAS rho=1/2 (2x extension): 31-bit strip EMPTY at every DAS domain n>=2^12.")
print("  ==> Higher redundancy rho<=1/4 AND small domains: 31-bit strip NONEMPTY (thin).")

# ---- exact domain ceiling per rate: 31-bit strip nonempty iff log2 n < 2 log2 p (sqrt(rho)-rho) - 1 ----
print()
print("  EXACT 31-bit domain ceiling  n_max = 2^floor(2 log2 p (sqrt(rho)-rho) - 1)  (strip nonempty iff n <= n_max):")
print("  (gamma_J = sqrt(rho)-rho is MAXIMIZED at rho=1/4 -> the field-gating is loosest there; ceiling peaks at rho=1/4)")
for rlabel, rho in RATES.items():
    ceil_log2n = 2 * log2p31 * gamma_J(rho) - 1.0
    nmax = math.floor(ceil_log2n)
    print(f"    rho={rlabel:<16} gamma_J={gamma_J(rho):.4f}  log2 n_max = {ceil_log2n:6.2f}  -> n_max = 2^{nmax}")

# --------------------------------------------------------------------------- #
section("1b. THE ANSWER PER WORKLOAD (domain n COUPLED to blob size n=k/rho; deployed 1D vs roadmap 2D)")
# --------------------------------------------------------------------------- #
print("For a fixed message length k, redundancy and domain are LINKED: n = k/rho, so log2 n = log2 k + log2(1/rho).")
print("More redundancy (smaller rho) => LARGER domain => larger gamma* => harder for the 31-bit strip. Two anchors:\n")
for klabel, klog2 in [("EIP-4844 1D blob (DEPLOYED) k=4096=2^12 [row codeword]", BLOB_K_LOG2),
                      ("future-2D-danksharding COLUMN (roadmap) k=256=2^8", DANK2D_K_LOG2)]:
    print(f"  {klabel}  (n = k/rho):")
    print(f"    {'rho':>16} {'log2 n':>7} {'gamma*(31b)':>12} {'gamma_J':>8} {'31-bit strip':>22} {'delta*':>8}")
    for rlabel, rho in RATES.items():
        log2n = klog2 + math.log2(1.0 / rho)
        gs = gamma_star(log2n, log2p31)
        gj = gamma_J(rho)
        if gs < gj:
            ds = 1 - rho - gs
            dj = 1 - math.sqrt(rho)
            status = f"NONEMPTY w={gj-gs:.4f}"
            dstr = f"{ds:.4f}(+{(ds-dj)/dj*100:.1f}%)"
        else:
            status = "empty"
            dstr = "--"
        print(f"    {rlabel:>16} {log2n:>7.1f} {gs:>12.4f} {gj:>8.4f} {status:>22} {dstr:>8}")
    print()
print("  READOUT:")
print("   * EIP-4844 1D-over-blob (k=4096, the DEPLOYED PeerDAS geometry): 31-bit strip EMPTY at")
print("     rho=1/2 (n=2^13); a THIN revival only at rho=1/4 (n=2^14, at the edge of n_max=2^14).")
print("   * FUTURE-2D-danksharding COLUMN (k=256, short codeword n=2^9..2^12; roadmap, KZG-based):")
print("     31-bit strip NONEMPTY even at rho=1/2 (n=2^9, width 0.045, +15% radius). Short codewords")
print("     buy a 31-bit FRI-DAS a proved strip -- a DESIGN RULE, not a property of deployed PeerDAS.")

# --------------------------------------------------------------------------- #
section("2. STRIP STATUS AND RADII, both fields, at the DEPLOYED anchor rho=1/2")
# --------------------------------------------------------------------------- #
rho = 0.5
print(f"rho=1/2 (deployed 2x extension).  delta_U={(1-rho)/2:.4f}  delta_J={1-math.sqrt(rho):.4f}  delta_cap={1-rho:.4f}\n")
print(f"  {'field':>16} {'n':>7} {'gamma*':>8} {'gamma_J':>8} {'strip':>10} {'delta*':>8} {'past J?':>8}")
for fname, log2p in LOG2P.items():
    for v in DOMAINS:
        r = radii(rho, v, log2p)
        ds = 1 - rho - r["_gamma_star"]
        status = "NONEMPTY" if r["_nonempty"] else "empty"
        pastj = "yes" if ds > (1 - math.sqrt(rho)) and r["_nonempty"] else "-"
        print(f"  {fname:>16} 2^{v:<5} {r['_gamma_star']:>8.4f} {r['_gamma_J']:>8.4f} {status:>10} "
              f"{ds if r['_nonempty'] else float('nan'):>8.4f} {pastj:>8}")

# --------------------------------------------------------------------------- #
section("3. BITS-PER-SAMPLE and SAMPLE COUNTS at the four radii (DAS-specific output)")
# --------------------------------------------------------------------------- #
print("bits/sample = -log2(1-delta); samples q = ceil(lambda / bits_per_sample). Larger radius => fewer samples.\n")
for rlabel, rho in RATES.items():
    print(f"rho = {rlabel}:")
    # (a),(b),(d) are field/n independent; (c) shown for both fields at n=2^13 and n=2^16
    a = (1 + rho) / 2
    b = math.sqrt(rho)
    d = rho
    print(f"    {'radius':>22} {'delta':>8} {'1-delta':>8} {'bits/samp':>10} | " +
          " ".join(f"q@lam={L}" for L in LAMBDAS))
    def row(label, agree):
        bps = bits_per_sample(agree)
        qs = " ".join(f"{math.ceil(L/bps):>8}" for L in LAMBDAS)
        print(f"    {label:>22} {1-agree:>8.4f} {agree:>8.4f} {bps:>10.4f} | {qs}")
    row("(a) unique decoding", a)
    row("(b) Johnson [2026/1055]", b)
    for fname, log2p in LOG2P.items():
        for v in (13, 16):
            gs = gamma_star(v, log2p)
            if gs < gamma_J(rho):
                row(f"(c) ours {fname[:9]} 2^{v}", rho + gs)
            else:
                print(f"    {'(c) ours ' + fname[:9] + ' 2^' + str(v):>22} {'--':>8} {'--':>8} "
                      f"{'strip empty':>10} |  (no proved past-Johnson radius)")
    row("(d) capacity [conj]", d)
    print()

# --------------------------------------------------------------------------- #
section("4. FRIDA -> 2026/1055 and -> ours: sample/proof-size reduction (generic query term)")
# --------------------------------------------------------------------------- #
print("Proof size ~ #Merkle paths ~ sample count (to first order). Reduction = 1 - bps_from/bps_to.\n")
print(f"  {'rho':>16} | {'unique->Johnson':>16} | {'Johnson->ours(Goldi,2^13)':>26} | {'Johnson->ours(31b revival)':>27}")
for rlabel, rho in RATES.items():
    bU = bits_per_sample((1 + rho) / 2)
    bJ = bits_per_sample(math.sqrt(rho))
    uj = f"{(1 - bU/bJ)*100:>5.1f}% fewer"
    # Goldilocks n=2^13
    gsG = gamma_star(13, LOG2P["Goldilocks(64b)"])
    if gsG < gamma_J(rho):
        bG = bits_per_sample(rho + gsG)
        jg = f"{(1 - bJ/bG)*100:>5.1f}% fewer"
    else:
        jg = "strip empty"
    # 31-bit best revival domain if any
    best = None
    for v in DOMAINS:
        gs31 = gamma_star(v, log2p31)
        if gs31 < gamma_J(rho):
            best = (v, gs31)
            break
    if best:
        b31 = bits_per_sample(rho + best[1])
        j31 = f"n=2^{best[0]}: {(1 - bJ/b31)*100:>4.1f}% fewer"
    else:
        j31 = "empty (no revival)"
    print(f"  {rlabel:>16} | {uj:>16} | {jg:>26} | {j31:>27}")

print()
print("Note: unique->Johnson is 2026/1055's PROVEN 'beyond unique decoding for free' gain (MCA, at Johnson).")
print("      Johnson->ours is the CONDITIONAL past-Johnson frontier (list-size proved; list->gap transfer OPEN for fold lines).")

# --------------------------------------------------------------------------- #
section("5. KZG-DAS reference point (off the FRI decoding-radius axis)")
# --------------------------------------------------------------------------- #
print("KZG per-cell binding => present cell is a TRUE evaluation => pure ERASURE decoding from any rho*n cells")
print("=> operates at the info-theoretic CAPACITY limit (bits/sample = log2(1/rho)); NO decoding-radius tax.")
print("The four-radius axis above is the TRANSPARENT FRI-DAS axis; KZG-DAS sits at (d).\n")
for rlabel, rho in RATES.items():
    print(f"    rho={rlabel:<16} KZG-DAS bits/sample = log2(1/rho) = {math.log2(1/rho):.4f} "
          f"(same as our (d) capacity column)")
print()
print("Done.")
