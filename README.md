# Proxigap

Lean 4 / mathlib formalization of the [Proximity Prize](https://proximityprize.org/)
challenges — the Ethereum Foundation's $1M open problems on list decoding and
(mutual) correlated agreement for Reed–Solomon codes — following the companion
paper [ePrint 2026/680](https://eprint.iacr.org/2026/680) (Arnon–Boneh–Fenzi,
`[ABF26]`; a copy lives at `2026-680.pdf`).

The project has two thrusts:

1. **Reference formalization.** Machine-checked statements of the definitions
   (Δ, Λ, ε_pg ≤ ε_ca ≤ ε_mca) and of the two boxed *grand challenges*, so
   that claimed resolutions and the conjectures deployed proof systems rest on
   have one unambiguous form. The field has repeatedly suffered "conjecture
   drift" (the BCIKS 8.4 / DEEP-FRI 2.3 / WHIR 4.12 capacity conjectures were
   all refuted in 2025–26 while systems cited them); a Lean statement is the
   antidote.
2. **Certified attack instances.** The known limitations (Table 1 of [ABF26])
   are, at concrete parameters, *finite decidable statements*. We verify them
   with `native_decide` certificates — starting with a toy field and scaling
   to the production fields (M31, QM31, BabyBear, Goldilocks).

## Build

```sh
elan default stable   # or any toolchain matching lean-toolchain
lake exe cache get    # fetch prebuilt mathlib
lake build
```

## Module map

| Module | Contents | Status |
|---|---|---|
| `Proxigap.Basic` | Δ, Δ_T, δ-close, (S,δ)-close, pair/interleaved variants (Def. 2.3, Sec. 1); counting lemmas; bridge lemma `closeTo_iff_exists_sClose` | ✅ proved |
| `Proxigap.Code` | interleaved code C^{≡m}, list size Λ(C,δ,f), `RSCode`, smooth domains (Def. 2.8–2.12) | ✅ proved |
| `Proxigap.Agreement` | ε_pg / ε_ca (Def. 4.1, with proximity loss) / ε_mca (Def. 4.3) + attack interfaces; **Fact 4.5** (both halves) and **Lemma 4.16** (unconditional MCA lower bound) | ✅ proved |
| `Proxigap.Challenges` | ε* = 2⁻¹²⁸, `MCABoundHolds`, `ListBoundHolds`, and the two grand-challenge answer predicates | ✅ builds |
| `Proxigap.KKH` | **Lemma C.1** (KKH attack template), vanishing-polynomial toolkit, **Lemma C.5 engine** (`kkh_list_lower_bound_of_head`), **Corollary C.6** and the common-sum (q = 1) case, all proved; C.7's antipodal pair-partition combinatorics as `proof_wanted` | ✅ proved |
| `Proxigap.Instances.F97` | fully concrete attack over 𝔽₉₇, certificates by `native_decide`; headline theorem sorry-free | ✅ proved |

**Axiom audit** (`#print axioms`): `kkh_ca_lower_bound`, `mcaError_ge_of_linear`,
`caErrorLE_of_mcaErrorLE`, `pgErrorLE_of_caErrorLE` use only
`propext`, `Classical.choice`, `Quot.sound`.  The 𝔽₉₇ headline additionally
trusts the compiler for its four `native_decide` certificates.

Notes recorded while formalizing:
- Lemma 4.16's information-set/Singleton-bound argument can be replaced by a
  direct minimum-distance argument (any coordinate set of size `n − r` works);
  the Lean proof does so, adding only the implicit hypothesis `δ ≤ 1`.
- Kambiré (arXiv:2604.09724) has a benign slip in the CA-failure step
  ("at most k roots" should be "(r−1)m roots"); the formal proof uses the
  correct bound, which still beats the `r·m` agreement.
- In Lemma C.5's list bound, distinctness of the codewords `u_S` does not
  need distinctness of vanishing polynomials: the agreement set of `u_S`
  with `f` is exactly `ψ^{-1}(S)`, so `S` is recoverable by sampling one
  fiber point per subgroup element. C.7's `k ≤ r·m` upper constraint is
  also unnecessary for the pure list-size claim.
- Corollary C.7 implicitly needs odd characteristic (its antipodal pairs
  `{α, −α}` must have size 2); the `proof_wanted` statement records this.

## The 𝔽₉₇ pilot instance

`RS[𝔽₉₇, ⟨28⟩, 10]`: smooth domain of size n = 32 (order-2⁵ subgroup),
ψ(x) = x² two-to-one onto G = ⟨8⟩ of order 16, attack parameters r = 6,
δ = 1 − r/s = 5/8. Machine-checked facts:

- the 6-subset sums of G cover **all 97 field elements**
  (`badSums_eq_univ`) — so via Lemma C.1 every γ is a bad challenge:
  ε_ca(C, 5/8) = 1;
- δ = 5/8 is strictly **above the Johnson radius** ≈ 0.470
  (`johnson_lt_delta`, a real-arithmetic proof, no `sorry`);
- 136 subsets share sum 0 (`zeroSum_count`), and `listSize_ge_136` **proves**
  ≥ 136 > 97 = |𝔽| codewords at radius 5/8 around a single word — a
  machine-checked instance of "list size exceeds field size above Johnson".

Toy field, so no "sufficiently large field" conjecture is touched — but the
certificate skeleton is parameter-generic.

## Roadmap

1. ~~Prove `kkh_ca_lower_bound` (Lemma C.1)~~ — **done**.
2. ~~Prove Lemma 4.16 (`mcaError_ge_of_linear`)~~ — **done**.
3. ~~Corollary C.6 + list-decoding engine~~ — **done** (the engine
   `kkh_list_lower_bound_of_head` proves Lemma C.5's essence; injectivity of
   `S ↦ u_S` turned out to be purely combinatorial — the agreement set is
   exactly `ψ^{-1}(S)` — no polynomial-uniqueness machinery needed). Open:
   C.7's antipodal pair-partition count (`proof_wanted`, needs char ≠ 2).
4. **Production-field certificates.** Port the 𝔽₉₇ instance to
   M31 = 2³¹ − 1, QM31 ≈ 2¹²⁴, BabyBear, Goldilocks: certified admissibility
   of (q, a, b) tuples / subset-sum counts mapping which deployed FRI fields
   admit the near-capacity attack instances of [BCHKS25, KKH26]. Sums over
   `(s choose r)` subsets need a verified counting strategy (meet-in-the-
   middle + `native_decide`, or a certified external count).
5. **Small-case cartography.** Exhaustively map the true δ*(ρ, n, q) for all
   tiny smooth-domain RS codes to distinguish the candidate answers
   (Johnson 1 − √ρ vs. capacity − Θ(1/log n)) before picking which theorem
   to attempt at scale.
6. **Upstream** (on hold until approved) definitions to [ArkLib](https://github.com/Verified-zkEVM/ArkLib)
   (EF's Verified-zkEVM formalization of FRI/STIR/WHIR), where they can anchor
   protocol soundness statements with the open conjectures as named axioms.

## Trust notes

- `native_decide` certificates trust the Lean compiler (not just the kernel).
  Kernel-only `decide` is feasible for the 𝔽₉₇ facts but slow; production-
  field instances will need compiled evaluation regardless.
- Prize rules: peer-reviewed publication required; formal verification
  encouraged; partial results eligible; AI-assisted work allowed if
  human-verified.
