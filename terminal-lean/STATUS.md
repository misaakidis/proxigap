# STATUS — CHAIN.md item ↦ Lean

*2026-08-20.  Step 0 of `notes/LEAN_HANDOFF_20260820.md`: the machine-checked
frontier, item by item, against `CHAIN.md` (repo root, the source of truth).*

**Baseline.** `lake build` in this directory: **0 sorries, 3007 jobs, clean.**
The parent repo's historical `Proxigap/` library (60+ modules) carries **116
`sorry`s** and is *not* a trust anchor; it is cited below only where a module
plainly shadows a CHAIN item, and every such citation is marked `[Proxigap,
unaudited]`.

**Legend.**

| tag | meaning |
|---|---|
| **P** | proved here, parametrically (any code / any domain, as the item is scoped) |
| **P·i** | proved here, but only at the **instance** `(n,κ,a) = (256,128,·)` — the parametric statement is absent |
| **S** | *stated* as a named `Prop` (the library's convention for open items — never `sorry`) |
| **—** | absent |

**Convention note.** This library states open items as named `Prop` definitions
(`T1`…`T5`, `Separation`, …) rather than as `theorem … := sorry`, so the build
stays sorry-free and `#print axioms` remains meaningful on everything proved.
New CHAIN targets follow the same rule.

---

## Part A — the reduction

| id | item | status | Lean |
|---|---|---|---|
| A1 | the grid | **P** | `Basic.gridThreshold`, `gridThreshold_le_iff`, `relDist_le_iff`; `List.listAt_gridThreshold`; `MCA.mcaBadSetFrac_eq`; `Filtration.certifiedSetFrac_eq` — the *dictionary* (every `δ` in a grid cell gives the same object) is proved for all three primitives; the words "right-continuous step function" are not themselves a Lean statement |
| A2 | capacity is an integer | — | no `δ*_x` definition exists; `Obligations.sAttack/sAnswer` are the instance's two grid points, not the `max` |
| A3 | one-sidedness | **P** | `List.listAt_antitone`, `listSizeAt_antitone`; `MCA.mcaBadSet_antitone`, `mcaBadCount_antitone`; `Obligations.exceeds_listSizeAt_of_le`, `exceeds_mcaBadCount_of_le` (the upward propagation of an attack) |
| A4 | existence, `ε_mca(𝒞,0) = 1/\|𝔽\|` | — | |
| A5 | span | **P** | `Filtration.forall_certified_iff_pairAgreesOn`, `certifiedSet_eq_univ_of_pairAgreesOn`, `agreesOn_combo_of_pairAgreesOn` |
| A6 | subtraction — the only lemma | **P** | `Basic.pairAgreesOn_of_two_combos` (331-A1's engine) |
| A7 | the certificate map / MCA is an image count | **P** | `Basic.badGamma_unique`; `MCA.mcaBadCount_le_ncard_witness` (the count form) |
| A8 | syndrome, and the rung | — | no `R_S` and no MDS uniformity |
| A9 | **the locator dictionary** | **P·i** | `R125.coeff_vanishing_mul_r125Poly_card_add_128`, `coeff_vanishing_mul_r125Poly_255` are A9 for the one word `x²⁵⁵+x¹²⁸`; the general `R_S(f) = top a coeffs of V_T·f̂ mod Z_𝒟` is absent.  `[Proxigap, unaudited]` `Proxigap/Locator.lean` proves the *max-fibre* correspondence, a different statement |
| A10 | rank stratification | partial **P** | `Basic.RankZeroAt`, `RankLeOneAt` (definitions); `MCA.mcaBadSet_eq_empty_of_pairAgrees` (rank 0 deletes the stratum); `Filtration.mcaBadSet_subset_certifiedSet`, `certifiedSet_dichotomy`.  The chain `ε_pg ≤ ε_ca ≤ ε_mca` is not stated as an inequality of three numbers |
| A11 | the geometry of the rung | — | needs A8 |
| A12 | the answer point, 1st derivation | **P·i** | `Obligations.gridThreshold_attack/_answer` pin `s = 129, 130` to `δ = 127/256, 126/256`; the parametric `δ* = 1−ρ−a/n` is absent |
| A13 | **collapse** | **P** | `Filtration.exists_pairAgreesOn_of_choose_lt`, `certifiedSet_eq_univ_iff`; instance: `Obligations.certified_collapse` with `choose_lt_card` |
| A14 | two counting forms | partial **P** | `Filtration.certifiedSet_dichotomy` is the rank-0 ⊔ rank-1 split; the two-term soundness formula is absent |
| A15 | vacuity I — the pigeonhole | partial **P** | the *bound* is proved (`Filtration.ncard_certifiedSet_le_choose`); its **vacuity** (`C(n,s) > 2^A` at the answer point) is absent |
| A16 | vacuity II — overlap counting | — | |
| A17 | vacuity III — the second moment | — | |
| A18 | vacuity IV — digital blindness | — | |

## Part B — the domain

Nothing in Part B is formalized.  The only Lean that touches it is
instance-level and lives in `R125.lean`, where the word `x²⁵⁵ + x¹²⁸` is a
binomial line (B6) at `n = 256` and the product fibre (`card_productFibre`,
`r125FamilyCount`) is its list census.

| id | item | status |
|---|---|---|
| B1–B5 | ramification at 2, mod-`𝔮` collapse, lowbit law, fold = Frobenius, Merkle readout | — |
| B6 | the binomial-line formula | **P·i** (shadow only: `R125.interpolant_mem_listAt`, `not_agrees_r125_of_card_ge_130`) |
| B7–B9 | grain, reciprocity, closed form | — |
| B10 | the digital theorem | — |
| B11–B26 | radius/criterion/carry grading/strata/ladder/rigidity/cell-closed injection | — |
| B27–B37 | the digit calculus (shell rigidity, tie telescoping, master object, banded families, **move expansion**, generator, universal kernel, ultrametric toolkit, `t = 2`) | — |

## Part C — the field, the budget, the theorems

| id | item | status | Lean |
|---|---|---|---|
| C1–C5 | reduction principle, TIV, char-0 theorem, weight floor, genericity | — | |
| C6 | **Theorem A — the attack** | **P·i** | both halves at the instance: (1) `R125.r125FamilyCount` = `≥ 2¹³⁶` list elements at `s = 129` (the product-fibre count, with `card_productFibre` and `choose_256_127_ge_two_pow_144`); (2) `Pencil.quotient_transfer`, `quotient_badValues_subset`, `ncard_badValues_le` = the quotient line hands each `q ∈ Λ` the bad challenge `−q(z)`, plus `Pencil.not_agreesOn_inv_sub` (no correlated agreement).  Assembled as `Obligations.t1`, `T2_of_Separation`.  The *parametric* C6 (any `n`, any rate) is absent, as is the separation step O2 |
| C7 | the census and the budget | — | |
| C8 | the dyadic bracket | — | |
| C9 | the four ceilings | partial **P·i** | `Obligations.choose_256_128_lt` (`C(256,128) < 2²⁵⁴`, kernel `decide`), `R125.choose_256_127_ge_two_pow_144`.  The four rows themselves, and `C(128,63) < 2¹²⁷`, `C(256,129) > 256·2¹²⁸`, `C(256,130) < 2²⁵⁵`, are absent |
| C10–C13 | the band, the derived parameters, rate scope, the cliff | — | |
| C14 | the list side | **S** | `Obligations.T3` (instance form) |
| C15 | interleaving | partial **P** | `List.listSizeAt_le_mListSizeAt`, `Obligations.mList_attack_of_T1`, `MListResolvedAt126`; the invariance `ε_mca(𝒞^{≡d}) = ε_mca(𝒞)` itself is absent |
| C16 | what the chain establishes | partial **P·i** | `Obligations.resolved_of_obligations`, `exists_resolved_of_obligations` — the instance-level assembly |
| C17 | the rigidity-free place | — | |

## Part D — open

| id | status |
|---|---|
| K1 the kernel law | — (instance cousin: `Obligations.T4`, **S**) |
| K2 the weight law `[M]` | — |
| K3 cleanness at the named prime | — |
| K4 the list side's universal half | — (instance cousin: `Obligations.T3`, **S**) |
| K5 the interleaved list | — (instance cousin: `Obligations.T5`, **S**) |

Also **S**: `Instance.PrizeFieldInhabited` (a 255-bit admissible prime exists —
mathlib has `lucas_primality`, but the certificate needs a ~255-step modular
square ladder), `Obligations.R125FamilyCount` (**proved**, `R125.r125FamilyCount`),
`Obligations.Separation` (O2).

---

## Reading of the map

The formalized spine is exactly **Part A's domain-free core** — A1, A3, A5, A6,
A7, A10 (partly), A13, A14 (partly) — plus the **instance** shadow of A9/B6/C6
in `R125.lean` and `Pencil.lean`.  Every parametric statement about the *domain*
(all of Part B) and every statement about the *budget* (C7–C13) is absent.

So the frontier for new work is where the handoff puts it: A9 (the bridge from
the reduction to symmetric functions), then B6, then the digit calculus B33/B25,
which are elementary identities in a commutative ring and carry no open input.

New CHAIN-facing modules land under `TerminalLean/Chain/`.
