# Layer 1's constant is explicit: `C(κ) ≤ 4^κ`, so `C₀ = 4`

*2026-07-20. Closes the one item of Layer 1 that three notes call untouched —
`specialist_review_layer1.md:93` ("the conductor/Betti accounting giving an
explicit `C₀` … **untouched**"), `layer1_all_k_680.md:90-93`,
`HANDOFF_2026-07-19.md:203`. The accounting is a two-line Euler–Poincaré count
once the local invariants of `𝓕_j` are in hand, and it lands at `C₀ = 4`,
comfortably inside the assembler's `16^κ` budget.*

**Scope check first.** The FKM *assembly* is **not** open — `M1_gap62_fkm_source_read.md`
§10.3/§11 discharges every hypothesis of FKM Prop. 1.1 and ESDE Prop. 1.8.2, and
says so: *"Nothing on this list is now unobtainable… What remains is the
write-up."* The two 2026-07-20 notes (`a2_finite_branch.md:94`,
`a0_distinctness_theorem.md:92`) call the assembly remaining because their author
had not read `M1_gap62` — the same cross-track miss that `f57c259` corrects. This
note does **not** redo the assembly. It supplies the constant.

---

## What is being bounded

Layer 1's per-class statement (`layer1_all_k_680.md:58-63`): for every `κ ≥ 1` and
every non-paired selection-allowed tuple `(J;J')` with no `0`-slots,

    |F_κ^dense(J;J')| ≤ C(κ)·p^{κ−1/2},    C(κ) ≤ C₀^κ,

**uniformly in the twist order `d`**, where

    F_κ^dense(J;J') = ((p−1)/p²)·∑_{t≠0} ∏_{i=1}^{κ} T_{j_i}(t)·conj(T_{j'_i}(t)).

Only *uniformity in κ* binds; sharpness does not (`layer1_all_k_680.md:39-40`).

## Local invariants (all `j`- and `d`-independent)

> **CORRECTED 2026-07-20.** This section originally read: *"`𝓕_j` is rank 2,
> lisse on `𝔾_m`, tame at `0`, `Swan_∞ = 1` with both breaks `= ½`."* That is
> **wrong** — those are the invariants of `N_j`, not of `𝓕_j = FT_ψ(N_j)`. The
> parenthetical in `a0_monodromy_family.md:12` attaches to `N_j`, and I read it
> as attaching to `𝓕_j`. The true local structure is the **mirror image**; the
> corrected derivation is below. `C₀ = 4` survives, with the bound `4^κ` rather
> than `4^κ/2`.

By Laumon's stationary phase as presented in Katz, *Travaux de Laumon*
(Sém. Bourbaki 691), applied to `𝓕_j = FT_ψ(N_j)` with
`N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)` (rank 2, tame at `0` with `N_j^{I(0)} = 0`,
`Swan_∞ = 1`, breaks `½`):

- **At `∞`:** `NFT_ψ(N_j)(∞) = FTloc(0,∞)(N_j(0)) ⊕ FTloc(∞,∞)(N_j(∞))` (Thm 3).
  The second term **vanishes**, since `N_j(∞)` has all breaks `½ ≤ 1`
  (Cor. 7). The first is tame of rank `Sw_0 + dim = 0 + 2 = 2` (Prop. 6(1),
  Thm 13's slope rule sending break `0 ↦ 0`). So **`𝓕_j` is tame at `∞`:
  `Swan_∞(𝓕_j) = 0`.**
- **At `0`:** the `∞`-part of `N_j` contributes via `FTloc(∞,0)`. Thm 13's slope
  rule, inverted, sends `N` of break `a/(a+b)` with multiplicity `a+b` to `M` of
  break `a/b` with multiplicity `b`; with break `½` and multiplicity `2` this is
  `a = b = 1`, giving break `1` with multiplicity `1`. So
  **`Swan_0(𝓕_j) = 1`**, max break `1`.
- **Rank 2**, by Thm 2(3): `Σ_{breaks>1 at ∞}(λ−1) + Σ_{x finite}(Swan_x + drop_x)
  = 0 + (0 + 2) = 2`. ✓

Consistency: `−χ_c(𝔾_m, 𝓕_j) = Swan_0 + Swan_∞ = 1`, so `dim H¹_c = 1`; and
directly `∑_{t≠0} T_j(t) = −g(ρ^j) ≠ 0`, confirming `H¹_c ≠ 0`. ✓

Duality preserves rank, tameness and breaks, so `D(𝓕_j)` has the same
invariants. **None of these depends on `j` or on `d`** — which is the whole
reason the resulting constant is `d`-uniform, the clause Layer 1 needs.

## The count

Put `𝓣 = ⊗_{i=1}^{2κ} 𝓖_i` with each `𝓖_i ∈ {𝓕_{j_i}, D(𝓕_{j'_i})}`, so

    rank(𝓣) = 2^{2κ} = 4^κ.

**Breaks.** `break(A ⊗ B) ≤ max(break A, break B)`, so every break of `𝓣` at `0`
is `≤ 1`, whence

    Swan_0(𝓣) = ∑ breaks ≤ 1·rank(𝓣) = 4^κ,    Swan_∞(𝓣) = 0  (tame at ∞).

**Euler–Poincaré (Grothendieck–Ogg–Shafarevich)** for `𝓣` lisse on `𝔾_m`, using
`χ_c(𝔾_m) = 0`:

    χ_c(𝔾_m ⊗ 𝔽̄_p, 𝓣) = rank(𝓣)·χ_c(𝔾_m) − Swan_0(𝓣) − Swan_∞(𝓣) = −Swan_0(𝓣).

**Cohomology.** `H⁰_c(𝔾_m, 𝓣) = 0` (affine connected curve). `H²_c(𝔾_m, 𝓣) = 0` is
exactly Layer 1's obligation, discharged by GKR (ESDE Prop. 1.8.2) + FKM Thm 2.10's
parity criterion on non-paired tuples. Hence

    dim H¹_c(𝔾_m, 𝓣) = −χ_c = Swan_0(𝓣) ≤ 4^κ.

**Lefschetz + Deligne.** Each `𝓕_j` is pure of weight 0 in the normalization
`T_j = √p·K_j`, so `𝓣` is pure of weight 0 and `H¹_c` is mixed of weight `≤ 1`:

    |∑_{t∈𝔾_m(𝔽_p)} ∏_i K_{j_i}(t)·conj(K_{j'_i}(t))| = |tr(Frob | H¹_c)|
                                                       ≤ dim H¹_c · p^{1/2}
                                                       ≤ 4^κ·√p.

**Back to `F_κ`.** With `T_j = √p·K_j`, the `2κ`-fold product carries `p^κ`, so

    |F_κ^dense| ≤ ((p−1)/p²)·p^κ·4^κ√p ≤ 4^κ·p^{κ−1/2}.

## Result

> **`C(κ) ≤ 4^κ`, i.e. `C₀ = 4`** — independent of `p`, of `j`, and of the twist
> order `d`.

- **Inside budget.** `4^κ ≪ 16^κ`; the Halász assembler's `16^κ(2κ)!` denominators
  absorb it with room to spare (`layer1_all_k_680.md:38-40`).
- **Uniform in `κ`** — the binding requirement, met by construction: the only
  `κ`-dependence is through `rank(𝓣) = 4^κ`.
- **`d`-uniform** because rank, `Swan_0` and tameness at `∞` are `j`- and `d`-free.

## Against the measurements

`experiments/k_scan_layer1.py` measured `max|F_κ|/p^{κ−1/2}` over 120–200
non-paired selection-allowed tuples:

| κ | measured (`d=28/p=1009`) | measured (`d=62/p=4093`) | this bound `4^κ` |
|---|---|---|---|
| 3 | 3.0 | 3.1 | 64 |
| 4 | 5.9 | 3.3 | 256 |
| 5 | 9.6 | 4.7 | 1024 |

The bound holds with 10–50× slack, and the slack **grows** with `κ` — measured
growth is `≈1.35–1.6` **[unreproducible: `k_scan_layer1.py` is a docstring stub
and its code was never committed — `notes/audit_three_items.md` §1]** per step
against the proved `4`. That is expected and not a
defect: the count assumes **no cancellation** among the `≈4^κ` Frobenius
eigenvalues of `H¹_c`, whereas the data shows the usual square-root-type
cancellation. A sharp constant would need eigenvalue equidistribution, which is
neither available nor required.

**Do not read the table as a test of the bound.** It cannot fail here — a
proved-loose bound checked against a much smaller measured quantity is exactly the
"verified N/N checks that cannot fail" that `HANDOFF_2026-07-19.md` §10ter warns
about. Its only role is a consistency floor: had any measured value exceeded
`4^κ`, one of the local invariants would be wrong.

## What this does and does not finish

**Finishes:** the explicit-`C₀` item, for the `w = 2` template, at all `κ`.

**Does not finish** (still open, unchanged by this note):

1. ~~The axis terms at general `κ`~~ — **done**, `notes/layer1_axis_and_sparsity.md` §1.
2. **Layer 2**, the `κ`-uniform mixing box. Per-class bounds summed blindly over
   `∼d^{2κ−1}` tuples are a factor `√p` short of (V), *uniformly in `κ`*
   (`layer1_all_k_680.md:97-98`). This note improves a per-class constant; it does
   **nothing** for that gap.
3. **`w > 2`.** Re-attributed in `notes/layer1_axis_and_sparsity.md` §2: the
   binding parameter is the sparsity `r = |supp ξ|`, not `w`. `r ≤ 2` strata are
   curve problems at every `w`; `r ≥ 3` is the real obstruction. For the `r = 2`
   sheaves the analogue of this note's count gives `C₀ = k²`, which is **absorbed
   by the assembler's `16^κ(2κ)!`** since `k ≤ w < κ` wherever (V) has content
   (Newton triviality). Their blocker is `H²_c = 0`, not the constant —
   `notes/layer1_ik_sheaf_invariants.md`.
4. The formal retirement of `M1_goursat_2kappa.md` §6 gap 1 given §9 + A0(5).

**A required sanity check on any general argument:** `d = 2` (Salié) degenerates —
measured `p^{1.7}`-ish (`HANDOFF_2026-07-19.md:73-75`), *"any general argument must
break at `d=2`."* This one does: at `d = 2` the only `j ≢ 0` is `j = 1`, every
tuple is forced paired, so the non-paired hypothesis is vacuous and the bound says
nothing — it does not falsely apply. Checked, not assumed.

---

*Reproduction:* `experiments/layer1_C0_check.py` (consistency floor; local
invariants restated). Sources: FKM Prop. 1.1 and §2 as read in
`M1_gap62_fkm_source_read.md`; local invariants of `𝓕_j` derived here from Katz,
*Travaux de Laumon* (Sém. Bourbaki 691) — Thm 2(3) (rank), Thm 3 (stationary
phase), Prop. 6, Cor. 7, Thm 13 (slope rules). **Not** from
`a0_monodromy_family.md:12`, whose parenthetical describes `N_j`.
