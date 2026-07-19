# STARK designer playbook: advice and tricks from the Proxigap research

*2026-07-19. Practical guidance for FRI/STIR/WHIR-based systems, distilled from
this corpus. Every item is tagged with its backing: [Lean] machine-checked,
[audited] independently replayed computation, [THM] proved on paper + verified,
[FACT-C] exact computation, [conj] conjectured with evidence. Companion:
`ethereum_fri_pcs.md` (scope), `linter/` (tooling), `lines_above_johnson.md`
(theory).*

## A. Parameter discipline (use today, no conjectures consumed)

1. **Know your band. Run the linter.** `linter/stark_lint.py` classifies any
   (field, n, ρ, δ): GREEN-deep (δ < (1−ρ)/3, unconditional ε ≤ (n+1)/|F|
   [Lean]), GREEN-Johnson (δ < 1−√ρ, list ≤ (1−δ)/((1−δ)²−ρ), every batching
   arity [Lean]), AMBER (the open kernel — nothing unconditional either way),
   RED (δ ≥ audited floor: provably broken [audited]). If you are GREEN, your
   soundness never touches the open problem.

2. **Don't buy radius — buy margin.** The unsafe floor is a cliff (≈31.2 bits
   of list-budget margin per single step in m/n [audited]). No affordable
   query count, OOD sampling, or alphabet trick crosses it. If you're tempted
   to push δ toward capacity, spend the same budget on more queries at fixed
   δ instead — the cliff means the extra radius was never real.

3. **Batch wide below Johnson, freely.** The below-Johnson list constant is
   field-independent and identical for EVERY interleaving arity m [Lean]. Wide
   batching costs nothing in the list bound; for >2-wise power batching
   (curves), budget the relation-theorem factor ℓn+1 instead of n+1 [Lean].

4. **Small-field budgets: check the degenerate case.** With a small extension
   (e.g. q_line ≈ 2¹²⁸) the prize-style budget 2⁻¹²⁸·q_line ≈ 1 and *no* list
   bound passes; extension-list pricing costs ~10 soundness bits on
   BabyBear-class fields (Fenzi–Sanso). Price at max over *intermediate*
   fields A_B(t), never the top field alone [THM — top-field-only is FALSE].

## B. Domain and field selection (cheap, structural wins)

5. **Pure 2-power domains only.** The divisor-floor theorem gives mixed-radix
   domains (2^a·3^b…) strictly larger worst-case list floors — measured 15×
   from a 1.5× domain change [THM+FACT-C]. Odd prime factors create μ_q-coset
   condensates the fold cannot kill [FACT-C]. If your field forces 3-smooth
   domains, you inherit provably worse floors.

6. **Check the accident onset before adopting a prime.** Gas (characteristic-p
   accidental) relations switch on at s_m(p) = Θ((m!·p)^{1/(m−1)}) [FACT-C at
   m=4,6; conj general]. For any candidate FFT prime you can tabulate onset
   sizes in advance (BabyBear s₄ ≈ 2^11.8 — matched by the first measured
   failure at s=4096; Goldilocks s₄ ≈ 2^22.9). Keep deployed fold domains
   below onset and the only large-fiber threat is the *enumerable* condensate.

7. **Gas-emptiness is a finite per-field computation.** Below onset you can
   *certify* (not conjecture) the absence of accidental relations for your
   exact (p, s) by census [FACT-C infrastructure]. This upgrades AMBER-band
   operation to a per-field conditional certificate — the cheapest path to
   defensible above-Johnson parameters that exists today.

8. **M31 / Circle-STARK caveat.** v₂(p−1)=1: no multiplicative smooth domain;
   the unsafe-floor transport to the circle group is NOT audited. Don't quote
   multiplicative-domain results for circle deployments.

## C. Protocol-level tricks (inspired by the fold/two-fluid structure)

9. **The antipodal statistic is free — use it.** A FRI verifier already reads
   f(x) and f(−x) at every fold query. The only error family that survives
   folding is supported on the antipodal-symmetry locus (fold-invariant
   condensate [THM: rung identity, Lean]); generic errors die at rate
   (n−|Z|)/t under fresh challenges. Aggregating the already-available
   antipodal-consistency statistics gives a structured-cheating detector at
   zero extra queries. (Design sketch: flag committed words whose measured
   antipodal agreement is far above the annealed baseline.)

10. **Fresh, ungroomable fold challenges are the real defense.** Fold
    randomness is what anneals the gas [THM B8: for every f₁, all but a
    q^{−s}+n/q fraction of generators are harmless, Lean]. Fiat–Shamir
    derivations must not let a prover grind challenges toward the fold axis /
    subgroup structure: the challenge space a cheater needs to hit is tiny
    (the exceptional generator set), so challenge-grinding resistance
    (salting, wide challenge fields) is directly a soundness parameter.

11. **Don't fear near-codeword or scalar generators.** Scalar lines cost 1/q
    unconditionally [Lean B2]; near-codeword generators have ε_mca = 0 at
    proximity loss w/n [Lean B2⁺]; value-structured extension lines are
    harmless despite L̄²-scale cluster counts [THM B9⁺, verified]. The ONLY
    family that resists reduction is domain-structured (subgroup-supported)
    error — worth knowing when triaging an anomaly.

12. **Test against the condensate, not random errors.** Random-error tests
    exercise the gas, which folding kills anyway. The adversarial family is
    constructive: Sivek/Lam–Leung antipodal words (the repo has certified
    end-to-end break instances over F97 [Lean, native_decide]). Inject
    subgroup-supported errors (error on μ_s ⊂ μ_n) in regression tests — they
    fold to μ_{s/2} ⊂ μ_{n/2} with *exactly* preserved relative weight s/m
    [THM], so a correct implementation must show the predicted persistence,
    and a soundness-relevant bug shows up as deviation from it.

13. **Per-round accounting beats end-to-end accounting.** The kernel object
    is fold-stable, so pricing soundness per fold (condensate enumerated,
    gas annealed by that round's randomness) is strictly more informative
    than one global δ. Ambient-n averaging is provably vacuous at deployed
    sizes (live-atom count grows ≈ 2^{0.37n} [FACT-C]); per-fold budgets are
    the only averaging that can work. This is the "rung = fold, mode 3+"
    program — the highest-ceiling open protocol direction in the corpus.

## D. If you need more radius than Johnson (known trades, priced honestly)

14. **Reserve law: reserve = H₂(ρ)/resolution** [conj, matches audited floor
    to 3 decimals]. To shrink the gap to capacity you must raise resolution
    (bits per excess agreement): folded RS / subspace designs (pay alphabet
    𝔽^s, s > 16/η² inherent — usually cancels the SNARK gain), random domains
    (lose the FFT), or half-threshold CA (2× queries, annealed guarantees
    [external]). There is no free knob; pick the price you can afford and say
    so in your security claims.

15. **Label conjectured vs proven modes.** Post-2025 capacity disproofs make
    "priced at 1−ρ" indefensible. Follow the RISC Zero pattern (explicit
    conjectured/proven soundness modes); the linter's GREEN/AMBER/RED is a
    machine-checkable version of the same discipline.

## Update (end of 2026-07-19 research round)

Status changes to the items above, all evidence-graded:

- **C.9 (antipodal statistic) — downgraded to enumerative form.** The
  depth-collapse fact behind the detector is now machine-checked
  (`Proxigap/DepthCollapse.lean`), but B3 thresholding **failed at toy
  scale** (generic words can sample zero fold-variance; contamination breaks
  exactness at weight 1). Until a large-n concentration analysis exists, use
  the **enumerative side-check** — compare against the explicitly enumerable
  condensate list — not a variance threshold. The regression-test item
  (C.12, inject condensate errors, check the exact `s/m` fold-persistence)
  is unaffected and remains the strongest free test.
- **C.13 (per-round accounting) — upgraded**: the gas-half per-round theorem
  and the near-even transfer (sharp constant `4w/n`) are now proved
  (`m1_gas_half_theorem.md`), and the middle band is measured **unpopulated
  by every natural error model** (0/200) — it requires engineered structure.
  Per-round budgets can cite theorems for both wings.
- **The AMBER band's basis — strongest to date**: the open kernel is now
  literally one mixing statement (everything else — per-class bounds at
  every moment order, uniform in the domain co-index — is proved;
  `layer1_all_k_680.md`). The two-fluid advisory `δ* ≈ 1−ρ−0.68/log₂n`
  stays advisory, but its structural half is theorem-backed.
- **New designer vocabulary — the excess `w = (1−δ−ρ)n`**: price your radius
  by excess, not by δ alone. `w = O(1)` slices are understood (worst =
  average, but the average is huge); the rate gains live at `w = Θ(n)`,
  which is exactly one (posed, circulating) mixing statement away at the
  template level. See `ethereum_fri_pcs.md` §6 for the full band table.

## One-paragraph summary

Stay GREEN when you can (it's free below Johnson, for any batching width);
when you can't, choose a pure 2-power domain in a prime you've censused below
its accident onset, certify gas-emptiness for your exact parameters, treat the
enumerable antipodal condensate as your adversary (test against it, watch it
via the free antipodal statistic, keep fold challenges ungroomable), and buy
security with queries at fixed δ — never with radius. Everything past that is
a priced trade (alphabet, FFT, or 2× queries), not a trick.
