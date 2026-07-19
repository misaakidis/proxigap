# Layer 1's constant is explicit: `C(κ) ≤ 2^{2κ−1}`, so `C₀ = 4`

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

From `a0_monodromy_family.md:12`: `𝓕_j` is **rank 2**, **lisse on `𝔾_m`**, **tame
at `0`**, **`Swan_∞ = 1` with both breaks `= ½`**. Duality preserves rank,
tameness and breaks, so `D(𝓕_j)` has the same invariants.

**None of these depends on `j` or on `d`.** That is the whole reason the resulting
constant is `d`-uniform — the clause Layer 1 needs.

## The count

Put `𝓣 = ⊗_{i=1}^{2κ} 𝓖_i` with each `𝓖_i ∈ {𝓕_{j_i}, D(𝓕_{j'_i})}`, so

    rank(𝓣) = 2^{2κ} = 4^κ.

**Breaks.** `break(A ⊗ B) ≤ max(break A, break B)`, so every break of `𝓣` at `∞`
is `≤ ½`, whence

    Swan_∞(𝓣) = ∑ breaks ≤ ½·rank(𝓣) = 2^{2κ−1},    Swan_0(𝓣) = 0  (tame).

**Euler–Poincaré (Grothendieck–Ogg–Shafarevich)** for `𝓣` lisse on `𝔾_m`, using
`χ_c(𝔾_m) = 0`:

    χ_c(𝔾_m ⊗ 𝔽̄_p, 𝓣) = rank(𝓣)·χ_c(𝔾_m) − Swan_0(𝓣) − Swan_∞(𝓣) = −Swan_∞(𝓣).

**Cohomology.** `H⁰_c(𝔾_m, 𝓣) = 0` (affine connected curve). `H²_c(𝔾_m, 𝓣) = 0` is
exactly Layer 1's obligation, discharged by GKR (ESDE Prop. 1.8.2) + FKM Thm 2.10's
parity criterion on non-paired tuples. Hence

    dim H¹_c(𝔾_m, 𝓣) = −χ_c = Swan_∞(𝓣) ≤ 2^{2κ−1}.

**Lefschetz + Deligne.** Each `𝓕_j` is pure of weight 0 in the normalization
`T_j = √p·K_j`, so `𝓣` is pure of weight 0 and `H¹_c` is mixed of weight `≤ 1`:

    |∑_{t∈𝔾_m(𝔽_p)} ∏_i K_{j_i}(t)·conj(K_{j'_i}(t))| = |tr(Frob | H¹_c)|
                                                       ≤ dim H¹_c · p^{1/2}
                                                       ≤ 2^{2κ−1}·√p.

**Back to `F_κ`.** With `T_j = √p·K_j`, the `2κ`-fold product carries `p^κ`, so

    |F_κ^dense| ≤ ((p−1)/p²)·p^κ·2^{2κ−1}√p ≤ 2^{2κ−1}·p^{κ−1/2}.

## Result

> **`C(κ) ≤ 2^{2κ−1} = 4^κ/2`, i.e. `C₀ = 4`** — independent of `p`, of `j`, and
> of the twist order `d`.

- **Inside budget.** `4^κ ≪ 16^κ`; the Halász assembler's `16^κ(2κ)!` denominators
  absorb it with room to spare (`layer1_all_k_680.md:38-40`).
- **Uniform in `κ`** — the binding requirement, met by construction: the only
  `κ`-dependence is through `rank(𝓣) = 4^κ`.
- **`d`-uniform** because rank, tameness and `Swan_∞` are `j`- and `d`-free.

## Against the measurements

`experiments/k_scan_layer1.py` measured `max|F_κ|/p^{κ−1/2}` over 120–200
non-paired selection-allowed tuples:

| κ | measured (`d=28/p=1009`) | measured (`d=62/p=4093`) | this bound `2^{2κ−1}` |
|---|---|---|---|
| 3 | 3.0 | 3.1 | 32 |
| 4 | 5.9 | 3.3 | 128 |
| 5 | 9.6 | 4.7 | 512 |

The bound holds with 10–50× slack, and the slack **grows** with `κ` — measured
growth is `≈1.35–1.6` per step against the proved `4`. That is expected and not a
defect: the count assumes **no cancellation** among the `≈4^κ/2` Frobenius
eigenvalues of `H¹_c`, whereas the data shows the usual square-root-type
cancellation. A sharp constant would need eigenvalue equidistribution, which is
neither available nor required.

**Do not read the table as a test of the bound.** It cannot fail here — a
proved-loose bound checked against a much smaller measured quantity is exactly the
"verified N/N checks that cannot fail" that `HANDOFF_2026-07-19.md` §10ter warns
about. Its only role is a consistency floor: had any measured value exceeded
`2^{2κ−1}`, one of the local invariants would be wrong.

## What this does and does not finish

**Finishes:** the explicit-`C₀` item, for the `w = 2` template, at all `κ`.

**Does not finish** (still open, unchanged by this note):

1. **The axis terms at general `κ`** — done for `κ = 3` only
   (`layer1_all_k_680.md:92`).
2. **Layer 2**, the `κ`-uniform mixing box. Per-class bounds summed blindly over
   `∼d^{2κ−1}` tuples are a factor `√p` short of (V), *uniformly in `κ`*
   (`layer1_all_k_680.md:97-98`). This note improves a per-class constant; it does
   **nothing** for that gap.
3. **`w > 2`.** The quasi-homogeneous collapse to one `t`-line is `w = 2`-specific
   (`layer1_all_k_680.md:115-117`); Katz–Tiep §10.3 (`B ≥ 2`) is unread.
4. The formal retirement of `M1_goursat_2kappa.md` §6 gap 1 given §9 + A0(5).

**A required sanity check on any general argument:** `d = 2` (Salié) degenerates —
measured `p^{1.7}`-ish (`HANDOFF_2026-07-19.md:73-75`), *"any general argument must
break at `d=2`."* This one does: at `d = 2` the only `j ≢ 0` is `j = 1`, every
tuple is forced paired, so the non-paired hypothesis is vacuous and the bound says
nothing — it does not falsely apply. Checked, not assumed.

---

*Reproduction:* `experiments/layer1_C0_check.py` (consistency floor; local
invariants restated). Sources: FKM Prop. 1.1 and §2 as read in
`M1_gap62_fkm_source_read.md`; local invariants from `a0_monodromy_family.md:12`.
