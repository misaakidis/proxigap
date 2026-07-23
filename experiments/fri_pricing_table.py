#!/usr/bin/env python3
"""fri_pricing_table.py -- benchmark deployed FRI systems against the three
soundness-pricing regimes (2026-07-23, Track-A FRI deployment benchmark note
notes/fri_deployment_benchmark.md).

For each deployed/published parameter set we price the query-phase security
bits three ways, from the SAME actual (rate rho, query count s, grinding zeta):

  (a) PROVEN  (Johnson, BCIKS/BCHKS, unconditional):
        per query contributes  -log2(1-delta_J) = -log2(sqrt(rho)) = R/2 bits,
        R = log2(1/rho).  This is the only UNCONDITIONAL FRI radius today.
  (b) CONJECTURED (up-to-capacity, what every high-perf deployment ACTUALLY
        assumes):  per query contributes -log2(1-delta_cap) = -log2(rho) = R
        bits.  This is the list-decoding-to-capacity conjecture that
        Crites-Stewart 2025/2046 / KKH 2026/782 / Diamond-Gruen 2025/2010
        DISPROVED at the boundary.
  (c) OURS  (covered-strip norm-per-rung [THM], past Johnson, in a STRIP):
        proved radius delta* = 1-rho-gamma*, gamma* = (1+log2 n)/(2 log2 p),
        VALID ONLY WHEN gamma* < gamma_J (strip nonempty). Then per query
        contributes -log2(rho+gamma*) bits, strictly between R/2 and R.
        Conditional on the list->proximity-gap transfer (ca_transfer note):
        [THM] only for scalar / near-codeword / low-degree (d2 <~ 0.8t) lines;
        the general FRI FOLD line (d2 ~ n/2) is the OPEN self-averaging half,
        so (c) is a research target for the deployment-relevant case, not a
        deploy-today guarantee.  EMPTY (adds nothing over Johnson) when
        gamma* >= gamma_J.

Security bits (query phase) = s * bits_per_query - log2(Lambda_max) + zeta.
We report the leading query term s*bits_per_query + zeta (the list-size term
log2 Lambda is O(1)-O(n) and field-size-suppressed; see note sec 4). Commit-
phase / interleaving terms are additive and field-size-dominated; omitted.

Every (field, rho, s, zeta, regime) below is [VERIFIED at source] this session
unless tagged; see the note's ledger for the citation of each cell.

Pure stdlib. Run: python3 experiments/fri_pricing_table.py
"""

from math import log2, sqrt

# ---------------------------------------------------------------------------
# coverage / phase math (norm-per-rung [THM]; matches field_design_map.py)
# ---------------------------------------------------------------------------


def gamma_J(rho):
    return sqrt(rho) - rho


def gamma_star(log2n, log2p):
    return (1.0 + log2n) / (2.0 * log2p)


def bits_per_query_proven(rho):
    # Johnson: 1-delta_J = sqrt(rho) -> -log2(sqrt(rho)) = 0.5*log2(1/rho)
    return -log2(sqrt(rho))


def bits_per_query_capacity(rho):
    # capacity: 1-delta_cap = rho -> -log2(rho) = log2(1/rho)
    return -log2(rho)


def ours(rho, log2n, log2p):
    """Return (nonempty, delta_star, bits_per_query, gamma_star, gamma_J)."""
    gJ = gamma_J(rho)
    gs = gamma_star(log2n, log2p)
    if gs >= gJ:
        return (False, None, None, gs, gJ)
    dstar = 1.0 - rho - gs               # proved radius, past Johnson
    bpq = -log2(rho + gs)                # -log2(1-delta*)
    return (True, dstar, bpq, gs, gJ)


# ---------------------------------------------------------------------------
# deployed parameter sets  [VERIFIED at source this session unless tagged]
# ---------------------------------------------------------------------------
# fields
BABYBEAR = 2**31 - 2**27 + 1          # 15*2^27+1  log2 ~ 30.90
KOALABEAR = 2**31 - 2**24 + 1         # 127*2^24+1 log2 ~ 30.99
M31 = 2**31 - 1                       # 2^31-1     log2 = 31.00 (CIRCLE: no mult 2-pow domain)
GOLDILOCKS = 2**64 - 2**32 + 1        # log2 = 64
ETHSTARK_P = 2**61 + 20 * 2**32 + 1   # log2 ~ 61.00

L2P = {
    "BabyBear": log2(BABYBEAR),
    "KoalaBear": log2(KOALABEAR),
    "M31": log2(M31),
    "Goldilocks": log2(GOLDILOCKS),
    "ethSTARK-p": log2(ETHSTARK_P),
}

# Each row: label, base_field, rho, queries s, grinding zeta, log2n (repr.),
#           regime the system ACTUALLY assumes, note/verification tag.
SYSTEMS = [
    # ethSTARK 2021/582 (VERIFIED at source, mirror liamzebedee/ethstark.pdf):
    #   base p=2^61+20*2^32+1; rho=1/4 (R=2); zeta=20; extension e=2 or 3.
    #   CONJECTURED (Conj.1/eq.19 lambda>=min{zeta+R*s, log2|K|}-1): s=41@100b.
    #   PROVEN (Thm3 eq.10, Johnson): s=104@100b.  <-- both quoted at source.
    dict(label="ethSTARK (conj, 2021/582)", field="ethSTARK-p", rho=0.25,
         s=41, zeta=20, log2n=20, assumes="capacity",
         src="[VERIFIED src] eq.19; s=41@100b conj"),
    dict(label="ethSTARK (proven, 2021/582)", field="ethSTARK-p", rho=0.25,
         s=104, zeta=20, log2n=20, assumes="proven",
         src="[VERIFIED src] Thm3; s=104@100b proven"),
    # RISC Zero (VERIFIED src proof-system-in-detail.pdf):
    #   BabyBear, extension e=4 (|K|~2^124); rho=1/4; nqueries=50; fold ti=16;
    #   theta=1-rho(1+1/2m) => per-query CAPACITY; conjectured (Conj 8.4 [BCIKS]
    #   + Conj 2.3 [DEEP-FRI]). No explicit query-PoW in the core spec (zeta=0).
    dict(label="RISC Zero zkVM", field="BabyBear", rho=0.25,
         s=50, zeta=0, log2n=20, assumes="capacity",
         src="[VERIFIED src] nqueries=50, theta=capacity, Conj 8.4/2.3"),
    # SP1 Turbo (VERIFIED src succinct docs): BabyBear; num_queries=100/log_blowup,
    #   pow=16; CONJECTURED 100b. Take log_blowup=1 (rho=1/2) => s=100, zeta=16.
    dict(label="SP1 Turbo", field="BabyBear", rho=0.5,
         s=100, zeta=16, log2n=21, assumes="capacity",
         src="[VERIFIED src] s=100/log_blowup, pow=16, conjectured"),
    # SP1 Hypercube (VERIFIED src): KoalaBear; PROVEN, UNIQUE-DECODING regime
    #   (2020/654), delta<(1-rho)/2 -- BELOW Johnson. Priced separately (note).
    dict(label="SP1 Hypercube", field="KoalaBear", rho=0.5,
         s=100, zeta=16, log2n=21, assumes="unique-decoding",
         src="[VERIFIED src] proven, unique-decoding regime"),
    # Plonky3 (VERIFIED src config.rs): FriParameters{log_blowup,num_queries,
    #   query_pow}; conjectured soundness = log_blowup*num_queries+query_pow
    #   (ethSTARK conjecture, per the code comment). Production ~ log_blowup=1,
    #   num_queries=100, pow=16 [VERIFIED src search]. Field: Baby/Koala/Goldi.
    dict(label="Plonky3 (BabyBear, prod)", field="BabyBear", rho=0.5,
         s=100, zeta=16, log2n=20, assumes="capacity",
         src="[VERIFIED src] conj = log_blowup*nq+pow"),
    dict(label="Plonky3 (Goldilocks, prod)", field="Goldilocks", rho=0.5,
         s=100, zeta=16, log2n=20, assumes="capacity",
         src="[VERIFIED src] conj; Goldilocks base"),
    # Stone / Cairo (VERIFIED src: blowup 16 => rho=1/16, R=4, "each query n
    #   bits"; conjectured). Query count deployment-specific -> [UNVERIFIED s].
    dict(label="Stone/Cairo (rho=1/16)", field="Goldilocks", rho=1.0/16,
         s=24, zeta=24, log2n=20, assumes="capacity",
         src="[VERIFIED src] rho=1/16 conj; [UNVERIFIED] s,zeta repr."),
    # Stwo (VERIFIED src): M31 CIRCLE STARK; 96b conjectured, FRI list-decoding
    #   regime. CIRCLE domain: no multiplicative 2-power subgroup -> our
    #   MULTIPLICATIVE covered strip does NOT literally apply (f=2 twisted, see
    #   note). rho representative 1/2. Priced as capacity; ours = N/A (circle).
    dict(label="Stwo (M31 circle)", field="M31", rho=0.5,
         s=96, zeta=0, log2n=20, assumes="capacity-circle",
         src="[VERIFIED src] 96b conj; circle (f=2), mult-strip N/A"),
]


def price():
    print("=" * 100)
    print("CENTRAL PRICING TABLE -- deployed FRI systems, query-phase security bits")
    print("  (a) PROVEN (Johnson, uncond.)  (b) CONJECTURED (capacity, what they assume)")
    print("  (c) OURS (covered strip, past-Johnson [THM], if nonempty; else EMPTY)")
    print("  bits ~ s * bits_per_query + zeta  (list-size term O(1)-O(n) omitted; see note)")
    print("=" * 100)
    hdr = (f"{'system':<30}{'field':<11}{'rho':>7}{'s':>5}{'zeta':>5}"
           f"{'(a)proven':>11}{'(b)conj':>9}{'(c)ours':>10}{'strip':>16}")
    print(hdr)
    print("-" * 100)
    for sy in SYSTEMS:
        lp = L2P[sy["field"]]
        rho = sy["rho"]
        s = sy["s"]
        z = sy["zeta"]
        bpq_p = bits_per_query_proven(rho)
        bpq_c = bits_per_query_capacity(rho)
        a = s * bpq_p + z
        b = s * bpq_c + z
        # ours: only for MULTIPLICATIVE-domain systems (not circle/M31)
        if sy["assumes"] == "capacity-circle" or sy["field"] == "M31":
            c_str = "N/A(circle)"
            strip = "f=2 twisted"
        else:
            ok, dstar, bpq_o, gs, gJ = ours(rho, sy["log2n"], lp)
            if ok:
                c = s * bpq_o + z
                c_str = f"{c:.0f}"
                strip = f"({gs:.3f},{gJ:.3f})"
            else:
                c_str = "EMPTY"
                strip = f"g*={gs:.2f}>gJ={gJ:.2f}"
        print(f"{sy['label']:<30}{sy['field']:<11}{rho:>7.4f}{s:>5}{z:>5}"
              f"{a:>11.0f}{b:>9.0f}{c_str:>10}{strip:>16}")
    print("-" * 100)
    print("Reading: (b) is the number each system PUBLISHES/ASSUMES. (a) is what is")
    print("uncond. proved TODAY at that same s (the honest floor). (c) is what our")
    print("covered-strip [THM] proves past Johnson -- NONEMPTY only for >=~60-bit base")
    print("fields (ethSTARK-p, Goldilocks); EMPTY at every 31-bit deployed field.")
    print("Circle (M31/Stwo): multiplicative strip N/A; needs the f=2 twisted analog.")
    print()


def gap_summary():
    print("=" * 100)
    print("THE CONJECTURED->PROVEN GAP (b)/(a), and where OURS lands, at n=2^20")
    print("=" * 100)
    print(f"{'rho':>8}{'R=log2(1/rho)':>15}{'proven b/q':>12}{'conj b/q':>10}"
          f"{'ratio':>7}{'ours b/q @Goldi':>17}{'ours b/q @61b':>15}")
    for rho in (0.5, 0.25, 0.125, 1.0/16):
        R = -log2(rho)
        p = bits_per_query_proven(rho)
        c = bits_per_query_capacity(rho)
        og = ours(rho, 20, L2P["Goldilocks"])
        oe = ours(rho, 20, L2P["ethSTARK-p"])
        og_s = f"{og[2]:.3f}" if og[0] else "EMPTY"
        oe_s = f"{oe[2]:.3f}" if oe[0] else "EMPTY"
        print(f"{rho:>8.4f}{R:>15.3f}{p:>12.3f}{c:>10.3f}{c/p:>7.2f}"
              f"{og_s:>17}{oe_s:>15}")
    print()
    print("ratio (b)/(a) = 2.00 at EVERY rate: the exact factor-2-in-queries")
    print("(security_bits_ledger.md). Ours sits strictly between: a proved radius")
    print("PAST Johnson, recovering a fraction of the factor-2 -- in the strip, for")
    print("Goldilocks-class base fields, conditional on the list->gap transfer.")
    print()


def strip_reach():
    print("=" * 100)
    print("WHERE OUR STRIP REACHES (gamma* < gamma_J), by field and domain size")
    print("  gamma* = (1+log2 n)/(2 log2 p);  gamma_J = sqrt(rho)-rho (rho=1/2)")
    print("=" * 100)
    rho = 0.5
    gJ = gamma_J(rho)
    print(f"  Johnson gap gamma_J = {gJ:.4f} (rho=1/2)")
    print(f"{'field':<13}{'log2p':>7}" + "".join(f"{'n=2^'+str(n):>12}" for n in (16, 20, 24)))
    for f in ("BabyBear", "KoalaBear", "M31", "ethSTARK-p", "Goldilocks"):
        lp = L2P[f]
        cells = []
        for log2n in (16, 20, 24):
            gs = gamma_star(log2n, lp)
            cells.append(f"({gs:.3f},{gJ:.3f})" if gs < gJ else "EMPTY")
        print(f"{f:<13}{lp:>7.2f}" + "".join(f"{c:>12}" for c in cells))
    print()
    print("BabyBear/KoalaBear/M31 (31-bit): EMPTY at every deployed n -> our")
    print("worst-case theorem adds NOTHING to their pricing (only the low-weight")
    print("m-lens sector is covered, which is not the deployed worst case).")
    print("ethSTARK-p (61-bit) & Goldilocks (64-bit): NONEMPTY -> our theorem bites.")
    print()


if __name__ == "__main__":
    price()
    gap_summary()
    strip_reach()
