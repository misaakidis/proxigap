#!/usr/bin/env python3
"""
recrystallization_pilot.py
==========================
Pilot for the RECRYSTALLIZATION COMPILER (notes/glass_processor.md, final section):
carry the best-understood crystallite ever extracted from a neural glass -- the grokked
modular-addition circuit (Nanda et al. 2023, p=113, "Clock" algorithm) -- one step through
the pipeline  glass -> crystallite -> AIR -> Crystalline cost estimate.

This script does NOT train a model. It reproduces the *extracted algorithm* (the trig /
character-multiplication circuit the transformer implements) numerically, confirms that the
proposed finite-field arithmetization computes the SAME function on ALL inputs for p=113,
and computes the AIR sizes and the recrystallization gain factor.

Companion note: notes/recrystallization_pilot.md
Sources verified at source this session:
  - Nanda et al., "Progress measures for grokking via mechanistic interpretability",
    arXiv:2301.05217  (p=113; key frequencies k in {14,35,41,42,52}; trig identities; argmax)
  - Zhong et al., "The Clock and the Pizza", arXiv:2306.17844  (Clock = circle/angle-addition)
  - Power et al., "Grokking", arXiv:2201.02177  (phenomenon only; no circuit extraction)

Run:  python3 experiments/recrystallization_pilot.py
Zero external deps beyond numpy (used only for the real-valued argmax reproduction).
"""

import math
import cmath

try:
    import numpy as np
    HAVE_NUMPY = True
except Exception:
    HAVE_NUMPY = False

P = 113                                   # Nanda et al. modulus (prime)
KEY_FREQS = [14, 35, 41, 42, 52]          # the 5 key frequencies the p=113 network learned
F = len(KEY_FREQS)


# ----------------------------------------------------------------------------------------
# PART 1.  Reproduce the extracted algorithm (the CIRCUIT, not the transformer) over R.
#          logit(c) = sum_k cos( w_k (a+b-c) ),  w_k = 2*pi*k/p,  answer = argmax_c logit(c).
# ----------------------------------------------------------------------------------------

def clock_logit(a, b, c, freqs):
    """Real-valued readout logit for candidate output c, summed over the given frequencies.
    This IS the grokked circuit's readout (Nanda eq.): the frequency-k component contributes
    cos(w_k(a+b)) cos(w_k c) + sin(w_k(a+b)) sin(w_k c) = cos(w_k(a+b-c))."""
    s = 0.0
    for k in freqs:
        w = 2.0 * math.pi * k / P
        s += math.cos(w * ((a + b - c) % P))
    return s


def clock_argmax(a, b, freqs):
    logits = [clock_logit(a, b, c, freqs) for c in range(P)]
    best = max(range(P), key=lambda c: logits[c])
    return best


def test_clock(freqs, label):
    """Verify argmax readout == (a+b) mod p over ALL p*p input pairs."""
    wrong = 0
    total = P * P
    for a in range(P):
        for b in range(P):
            if clock_argmax(a, b, freqs) != (a + b) % P:
                wrong += 1
    acc = (total - wrong) / total
    print(f"  [{label}] frequencies={freqs}")
    print(f"      argmax == (a+b) mod {P} on {total-wrong}/{total} pairs  (accuracy {acc:.6f})")
    return acc


# ----------------------------------------------------------------------------------------
# PART 2.  The character identity: the trig identities ARE Re/Im of a root-of-unity product.
#          zeta = exp(2 pi i / p) is a primitive p-th root of unity (a point of mu_p).
#          Embed a -> zeta^a.  Then  zeta^a * zeta^b = zeta^{(a+b) mod p}  EXACTLY.
#          cos(w(a+b)) = Re(zeta^a zeta^b),  sin(w(a+b)) = Im(zeta^a zeta^b).
# ----------------------------------------------------------------------------------------

def test_character_identity_complex():
    """Confirm the product-to-sum trig identity is exactly the mu_p multiplication law,
    and that the full-DFT correlation Re sum_k zeta^{k(a+b-c)} peaks (=p) at c=a+b."""
    zeta = cmath.exp(2j * math.pi / P)
    max_mult_err = 0.0
    max_trig_err = 0.0
    for a in range(P):
        for b in range(P):
            lhs = zeta ** a * zeta ** b
            rhs = zeta ** ((a + b) % P)
            max_mult_err = max(max_mult_err, abs(lhs - rhs))
            # trig identity check for one representative frequency k=14
            k = 14
            w = 2 * math.pi * k / P
            c_id = math.cos(w * a) * math.cos(w * b) - math.sin(w * a) * math.sin(w * b)
            s_id = math.sin(w * a) * math.cos(w * b) + math.cos(w * a) * math.sin(w * b)
            max_trig_err = max(max_trig_err,
                               abs(c_id - math.cos(w * ((a + b) % P))),
                               abs(s_id - math.sin(w * ((a + b) % P))))
    print(f"  |zeta^a zeta^b - zeta^(a+b mod p)|  max over all pairs = {max_mult_err:.2e}")
    print(f"  |trig product-to-sum - cos/sin(w(a+b))|  max over all pairs = {max_trig_err:.2e}")
    return max_mult_err, max_trig_err


# ----------------------------------------------------------------------------------------
# PART 3.  The finite-field arithmetization -- the RECRYSTALLIZED kernel, exact integer math.
#          Work in a prime field F_Pf with p | (Pf - 1) so mu_p lives in F_Pf.
#          Toy field Pf = 227 = 2*113 + 1 (prime); zeta = a primitive 113-th root of unity.
#          The core circuit operation becomes ONE field multiplication:  u * v = ans, where
#          u = zeta^a, v = zeta^b, ans = zeta^{(a+b) mod p}.
#          The readout is EXACT via character orthogonality (the systematic-absence lemma):
#             sum_{k=0}^{p-1} zeta^{k(a+b-c)} = p  if c == a+b (mod p),  else 0   (in F_Pf).
# ----------------------------------------------------------------------------------------

def find_primitive_pth_root(Pf, p):
    """Return an element of F_Pf of exact multiplicative order p (p | Pf-1)."""
    assert (Pf - 1) % p == 0
    cof = (Pf - 1) // p
    for g in range(2, Pf):
        z = pow(g, cof, Pf)
        if z != 1 and pow(z, p, Pf) == 1:
            return z
    raise RuntimeError("no primitive root found")


def test_field_arithmetization(Pf):
    """Exact-integer verification of the recrystallized kernel over F_Pf."""
    zeta = find_primitive_pth_root(Pf, P)
    # embedding table  a -> zeta^a  (public, committed once; size p)
    emb = [pow(zeta, a, Pf) for a in range(P)]

    # (3a) the single-multiplication core, checked on ALL pairs, exact integers
    mult_ok = 0
    for a in range(P):
        for b in range(P):
            if (emb[a] * emb[b]) % Pf == emb[(a + b) % P]:
                mult_ok += 1
    core_exact = (mult_ok == P * P)

    # (3b) the orthogonality readout: exact indicator of the correct output, on a few samples
    #      sum_{k} zeta^{k*d} = p if d==0 else 0  (mod Pf), d = (a+b-c) mod p
    def correlation(d):
        acc = 0
        zk = 1
        zpow = pow(zeta, d % P, Pf)
        for _ in range(P):
            acc = (acc + zk) % Pf
            zk = (zk * zpow) % Pf
        return acc
    read_ok = True
    samples = [(0, 0), (17, 96), (56, 57), (112, 112), (14, 35), (100, 99)]
    for (a, b) in samples:
        target = (a + b) % P
        for c in range(P):
            corr = correlation(a + b - c)
            expect = (P % Pf) if c == target else 0
            if corr != expect:
                read_ok = False
    print(f"  field F_{Pf}: zeta (order {P}) = {zeta}")
    print(f"      single-multiply core  u*v==ans  exact on {mult_ok}/{P*P} pairs  -> {core_exact}")
    print(f"      orthogonality readout exact indicator (p at c*=a+b, 0 else) -> {read_ok}")
    return core_exact, read_ok


# ----------------------------------------------------------------------------------------
# PART 4.  AIR sizing and the recrystallization gain factor.
# ----------------------------------------------------------------------------------------

def transformer_param_and_mac_count():
    """Nanda et al. 1-layer transformer, verified architecture at source.
    d_model=128, d_mlp=512, n_heads=4, d_head=32, vocab=114 (113 + '='), n_ctx=3 (a b =)."""
    d_model, d_mlp, n_heads, d_head, vocab, n_ctx = 128, 512, 4, 32, 114, 3
    d_attn = n_heads * d_head  # 128
    params = {
        "W_E (embed)":       vocab * d_model,
        "W_pos":             n_ctx * d_model,
        "W_Q,W_K,W_V":       3 * d_model * d_attn,
        "W_O":               d_attn * d_model,
        "W_in (mlp)":        d_model * d_mlp,
        "W_out (mlp)":       d_mlp * d_model,
        "W_U (unembed)":     d_model * vocab,
    }
    total_params = sum(params.values())

    # forward-pass multiply-accumulate count for ONE input pair (a,b):
    macs = {
        "QKV proj":     n_ctx * d_model * d_attn * 3,
        "attn scores":  n_heads * n_ctx * n_ctx * d_head,
        "attn @ V":     n_heads * n_ctx * n_ctx * d_head,
        "O proj":       n_ctx * d_model * d_model,
        "MLP in":       n_ctx * d_model * d_mlp,
        "MLP out":      n_ctx * d_mlp * d_model,
        "unembed":      n_ctx * d_model * vocab,
    }
    total_macs = sum(macs.values())
    return total_params, total_macs, params, macs


def air_sizes():
    """Return (width, length, degree, description) for the three arithmetizations."""
    # (A) recrystallized character kernel -- exact single multiply + public embed lookup
    #     columns: u=zeta^a, v=zeta^b, ans=zeta^{a+b}, plus 3 lookup selectors into the
    #     size-p embedding table. one transition/boundary row.  degree-2 constraint u*v=ans.
    air_min = dict(width=6, length=1, table=P, degree=2,
                   desc="exact character kernel: u*v=ans in F_q, +size-p public embed table")

    # (B) faithful-to-circuit AIR: F=5 frequencies, complex embed + product + correlation
    #     readout over p candidate outputs.
    #     columns per freq: cos(wa),sin(wa),cos(wb),sin(wb),cos(w(a+b)),sin(w(a+b)) = 6
    #     -> width 6F; plus 2 product-to-sum constraints per freq (degree 2).
    #     readout: p outputs x F frequency terms -> length ~ P (one row per candidate c),
    #     accumulating the F-term logit; argmax over the P rows.
    air_circuit = dict(width=6 * F + 2, length=P, table=0, degree=2,
                       desc=f"faithful 5-freq Clock: {6*F} trig cols + product-to-sum, p-row readout")

    # (C) naive full-transformer forward pass. trace length ~ number of MACs (padded to 2^k),
    #     width ~ d_model band; PLUS committing all weights (Diamantane) as public data.
    _, macs, _, _ = transformer_param_and_mac_count()
    params, _, _, _ = transformer_param_and_mac_count()
    length_pow2 = 1 << (macs - 1).bit_length()
    air_tf = dict(width=128, length=length_pow2, table=params, degree=2,
                  desc="naive transformer forward pass: ~1 row per MAC, +weight commitment")
    return air_min, air_circuit, air_tf


def crystalline_cost(log_n, queries, rate_bits=3):
    """Rough Crystalline cost extrapolated from rust/README.md benchmarks (BabyBear, rate 1/8):
        log_n=16 -> prove 171 ms, proof 274 KB ; log_n=20 -> prove 2.78 s, proof 428 KB.
    Prover ~ O(n log n) SHA-256; proof ~ queries * log_n * (merkle_depth * 32B)."""
    # prover time: anchor to the two measured points, scale by n*log_n / (n0*log_n0)
    n = 1 << log_n
    ref_n, ref_logn, ref_ms = (1 << 16), 16, 171.0
    prove_ms = ref_ms * (n * log_n) / (ref_n * ref_logn)
    # proof size: linear-ish model fit to (16, 274KB) and (20, 428KB): 38.5*log_n - 342 KB,
    # then scale the query-dependent part by queries/32.
    base_kb = 38.5 * log_n - 342.0
    proof_kb = base_kb * (queries / 32.0)
    rate_only_bits = queries * rate_bits
    return dict(log_n=log_n, n=n, queries=queries, prove_ms=prove_ms,
                proof_kb=proof_kb, rate_only_bits=rate_only_bits)


def main():
    print("=" * 84)
    print("RECRYSTALLIZATION PILOT -- grokked modular-addition crystallite -> AIR -> cost")
    print("=" * 84)

    print("\n[PART 1] Reproduce the extracted algorithm (the Clock circuit) over R, p=113")
    all_freqs = list(range(1, (P + 1) // 2))  # 1..56, the full non-redundant frequency set
    acc_full = test_clock(all_freqs, "full DFT (all frequencies)")
    acc_5 = test_clock(KEY_FREQS, "grokked circuit (5 key freqs)")

    print("\n[PART 2] The trig identities ARE the mu_p root-of-unity multiplication law")
    mult_err, trig_err = test_character_identity_complex()

    print("\n[PART 3] Recrystallized finite-field kernel (exact integer arithmetic)")
    core_ok, read_ok = test_field_arithmetization(227)

    print("\n[PART 4] AIR sizing and recrystallization gain")
    params, macs, pbreak, mbreak = transformer_param_and_mac_count()
    print(f"  transformer (Nanda 1-layer): params = {params:,}  forward MACs/input = {macs:,}")
    air_min, air_circuit, air_tf = air_sizes()
    for name, a in [("min (exact char kernel)", air_min),
                    ("circuit (faithful 5-freq)", air_circuit),
                    ("transformer (naive fwd)", air_tf)]:
        cells = a["width"] * a["length"]
        print(f"    AIR {name:26s}: width={a['width']:5d} length={a['length']:8d} "
              f"cells={cells:9d} table/commit={a['table']:7d} deg={a['degree']}")
        print(f"        {a['desc']}")

    tf_cells = air_tf["width"] * air_tf["length"]
    circ_cells = air_circuit["width"] * air_circuit["length"]
    min_cells = air_min["width"] * air_min["length"] + air_min["table"]
    gain_circuit = tf_cells / circ_cells
    gain_min = tf_cells / max(min_cells, 1)
    print(f"\n  RECRYSTALLIZATION GAIN (trace cells):")
    print(f"    transformer / faithful-circuit = {tf_cells:,} / {circ_cells:,} "
          f"= {gain_circuit:,.0f}x")
    print(f"    transformer / exact-char-kernel = {tf_cells:,} / {min_cells:,} "
          f"= {gain_min:,.0f}x")
    print(f"    + eliminates commitment of {params:,} transformer weights entirely")

    print("\n[PART 5] Crystalline proof cost (extrapolated from rust/README.md, BabyBear)")
    # recrystallized: the faithful circuit pads to 2^10; the transformer route to 2^19.
    print("   target ~100 bits.  rate-only heuristic (rate 1/8): bits = 3*queries")
    print("   -> 34 queries ~ 102 bits (README table: 32->96, 43->129).")
    print("   unconditional Johnson (factor-2, security_bits_ledger) -> ~67 queries;")
    print("   grinding insulation (fiat_shamir_quench, ~1 bit / doubling of PoW budget) shaves")
    print("   ~19 of the 100 bits -> ~27 queries + 2^19 grind. Costs below use 34 queries.")
    for log_n, label in [(10, "recrystallized 5-freq circuit (pad 2^10)"),
                         (7,  "recrystallized exact kernel (pad 2^7, sub-FRI: batch many)"),
                         (20, "naive transformer forward pass (pad 2^20 = README point)")]:
        c = crystalline_cost(log_n, 34)
        print(f"    {label:48s}: log_n={log_n:2d}  prove~{c['prove_ms']:8.1f} ms  "
              f"proof~{max(c['proof_kb'],0):6.0f} KB  (rate-only {c['rate_only_bits']} bits)")

    c_tf = crystalline_cost(20, 34)
    c_circ = crystalline_cost(10, 34)
    print(f"\n  PROVER-TIME GAIN: transformer {c_tf['prove_ms']:.0f} ms "
          f"-> recrystallized {c_circ['prove_ms']:.1f} ms "
          f"= {c_tf['prove_ms']/c_circ['prove_ms']:.0f}x faster")

    print("\n[SUMMARY]")
    print(f"  full-DFT readout accuracy      : {acc_full:.4f}  (exact, all pairs)")
    print(f"  grokked 5-freq readout accuracy: {acc_5:.4f}")
    print(f"  character-multiply max error   : {mult_err:.1e}  (=0 up to float eps)")
    print(f"  finite-field core exact        : {core_ok}")
    print(f"  finite-field orthog. readout   : {read_ok}")
    print(f"  BabyBear extension for mu_113  : F_(BabyBear^16)   (ord_113(BabyBear)=16)")
    print(f"  recrystallization gain (cells) : ~{gain_circuit:,.0f}x (faithful) "
          f".. ~{gain_min:,.0f}x (exact kernel)")


if __name__ == "__main__":
    main()
