# THE PRODUCT PIN: a new construction, proved and verified from both sides, and **the banked
# `δ* = 0.49609375` FALLS.** For `f = αx^{s−1} + βx^{ρs}` on `μ_s`, the codewords at agreement
# `ρs+1` correspond EXACTLY to the `b`-subsets `B ⊂ μ_s` (`b = (1−ρ)s−1`) with **pinned product**
# `∏B = (−1)^{b+1}β/α` — and products live in the GROUP `μ_s`, so no Lam–Leung rigidity applies:
# **`Λ = C(s, ρs+1)/s` EXACTLY** (perfect equidistribution because `b` is odd and `s` a `2`-power),
# level-exact (no higher-agreement words, proved), and `q`-invariant. Verified: `u=8 → 7` (four
# primes, mine; through `q=769`, the experimentalist's), `u=16 → 715` — **the banked "reflection
# record" `715` was this family all along: `715 = C(16,7)/16`** — and the lift `x ↦ x^g` carries it
# to every fold rung, `7/7` verified at `(n,u,h) = (16,8,2)`. Consequence at the prize instance:
# **`Λ(RS[μ_{2^20}, 2^19], 0.49609375) ≥ C(256,127)/256 = 2^{243.66} ≫ 2^{128} ≥ ε*|𝔽|`.** The list
# challenge's `δ*` is strictly below the `u=256` rung: **`δ* ∈ [0.4921875, 0.49609375)`**, at every
# rate `u*` halves (`u* = 128` at `ρ = 1/2, 1/4`), and the additive crystal was never the extremizer
# — **the sum is rigid (Lam–Leung), the product is free (group law). The corpus spent the session on
# the rigid pin and the prize sits on the free one.**

*Orchestrator round, analytical. Theorem proved by hand (two index slips caught by machine en route —
both fixed against hand-verification at `u=4` and machine at `u=8`), then cross-verified against the
experimentalist's independent report (`EXPT_the_gap_family_holds_its_excess.md`, 08e1be3). **[P]**
marks proved, **[M]** measured, **[M-x]** the experimentalist's measurements.*

---

## 1. THE THEOREM

**Theorem (product-pin family).** Let `𝒞 = RS[𝔽_p, μ_s, ρs]` with `s` a `2`-power, `ρ ∈ {1/2, 1/4,
1/8, 1/16}`, `p ≡ 1 (mod s)`. Let `b := (1−ρ)s−1` (always odd), `a := ρs+1`. For `α, β ≠ 0` set
`f := αx^{s−1} + βx^{ρs}`. Then:

1. A set `A ⊂ μ_s`, `|A| = a`, is the agreement set of a codeword with `f` **iff** its complement
   `B` satisfies **`∏_{β'∈B} β' = (−1)^{b+1}β/α`**. **[P]**
2. If `(−1)^{b+1}β/α ∈ μ_s` the number of such `B` is **exactly `C(s,b)/s = C(s, ρs+1)/s`**, the
   same for every pinned value; otherwise `0`. **[P]**
3. **No codeword has agreement `> a`** — every list word is level-exact, so all `C(s,b)/s` words are
   distinct and `Λ(𝒞, 1−ρ−1/s, f) = C(s, ρs+1)/s`. **[P]**
4. The count is **independent of `p`** — it is a root-of-unity identity, immune to the pigeonhole
   regime. **[P, M: q = 17, 97, 193, 257 (mine), through 2081 (M-x)]**

**Proof of 1.** `E := f − w` has coefficient window `(α, 0^{b−1}, β)` on exponents `s−1..ρs` and free
low part. Reverse: `Ẽ(x) = x^{s−1}E(1/x) ≡ α + βx^b (mod x^{b+1})`. If `E` vanishes on `A`
(`|A| = a`), then `Ẽ = P·Q̃` with `P = ∏_{t∈A^{−1}}(x−t)` and `deg Q̃ ≤ s−1−a = b−1`. Since `P(0) ≠ 0`,
`Q̃ ≡ (α+βx^b)P^{−1} (mod x^{b+1})`; `Q̃` has coefficients only up to `x^{b−1}`, so the single overflow
condition is `[x^b]((α+βx^b)P^{−1}) = 0`, i.e. `α·h_b(A) + β = 0` (the `P^{−1}` coefficients are the
complete homogeneous functions of `A`, normalized). By the complement identity — from
`∏_{t∈μ_s}(1−tx) = 1−x^s`, so `Σ_m h_m(A)x^m ≡ ∏_{β'∈B}(1−β'x) (mod x^s)` — we get
`h_b(A) = (−1)^b σ_b(B) = (−1)^b ∏B`, giving the pin. Conversely every pinned `B` yields `Q̃` by
truncation and hence a word. ∎

**Proof of 2.** In exponent coordinates the pin reads `Σ_{t∈B'} t ≡ T (mod s)` for `B' ⊂ ℤ/s`,
`|B'| = b`. By the character sum `N_T = (1/s)Σ_j ω^{−jT}[z^b]∏_t(1+zω^{jt})` and
`∏_t(1+zω^{jt}) = (1−(−z)^m)^{s/m}` for `ord(ω^j) = m`: the `z^b` coefficient needs `m | b`; `m` is a
`2`-power and `b` is odd, so only `m = 1` (`j = 0`) survives: `N_T = C(s,b)/s` exactly. ∎

**Proof of 3.** Agreement `a+j` (`j ≥ 1`) means `|B_w| = b−j` and `deg Q̃ ≤ b−1−j`, giving overflow
conditions `[x^m]` for `m = b−j..b`. At `m = b−j`: only the `α`-term contributes and
`h_{b−j}(A_w) = ±σ_{b−j}(B_w) = ±∏B_w ≠ 0`, forcing `α = 0`. Contradiction. ∎

**Lemma (the lift).** For `u | n`, `g = n/u`: `F := f_base(x^g) = αx^{n−g} + βx^{gρu}` (note
`gρu = ρn = k` exactly) and each base word `w` lifts to the codeword `W := w(x^g)`
(`deg W ≤ g(ρu−1) < k`), agreeing with `F` precisely on the union of the `a` fibres over the base
agreement set: `a·g = (1−(1−ρ−1/u))n` points. Distinctness is inherited. Hence
**`Λ(RS[μ_n, k], 1−ρ−1/u) ≥ C(u, ρu+1)/u` at every fold rung `u | n`.** **[P; M: 7/7 lifted words
verified at `(n,u,h) = (16,8,2)`, agreement exactly `10/16`]**

## 2. VERIFICATION LEDGER

| cell | prediction | measured | source |
|---|---|---|---|
| `u=8`, four primes | `C(8,3)/8 = 7`, all agreements exactly 5 | `7`, exact, pinned-`B` sets = complements | mine **[M]** |
| `u=8`, `q → 769` | `7`, `q`-invariant | `7`, `q`-invariant | **[M-x]** |
| `u=8` non-`μ` pin | `0` | `0` | mine **[M]** |
| `u=16` | `C(16,7)/16 = 715` | `715`, `q`-invariant across six primes | **[M-x]** + **banked** (the "reflection record") |
| lift `(16,8,2)` | 7 words at radius `6/16` | `7/7`, agreement exactly `10` | mine **[M]** |
| `u=8` global max over ALL syndromes | — | `7` — **the family is exactly extremal at `u=8`** | mine + **[M-x]** |

**The retro-identification.** `ORCH_interleaving_is_free.md` §2–3 banked `Λ_refl = 715` at
`n=16, d=7`, `q`-invariant, isolated single-orbit peak — attributed to a reflection family with the
conclusion "`δ*` is not threatened." **`715 = C(16,7)/16`. That object was the product-pin family**;
its `q`-invariance and sharp peak are this theorem; and the safety conclusion drawn from the falling
`refl/rot` ratio was wrong — the family's exponent is `uH(ρ) − log u`, the SQUARE of the crystal's.
The experimentalist's independent ladder (`0.351 → 0.593` bits/`u`, ×3.5 per doubling) is the
finite-size approach to exponent `H(ρ) = 1`: predicted next points `log₂(C(32,15)/32)/32 = 0.755`,
then `0.858`, `→ 1`. Their `h=1` caveat is discharged by the lift lemma.

## 3. WHAT FALLS AND WHAT THE LANDSCAPE NOW IS

- **`δ* = 0.49609375` at `ρ = 1/2` is REFUTED.** `Λ(𝒞_prize, 0.49609375) ≥ C(256,127)/256 =
  2^{243.66}`, against a budget `ε*|𝔽| ≤ 2^{128}`. The two-sided challenge forces
  **`δ* < 1/2 − 1/256` strictly.** The rung ladder: `u=128` gives `C(128,63)/128 = 2^{117.15}` (under
  budget), so **`δ* ∈ [1/2 − 1/128, 1/2 − 1/256) = [0.4921875, 0.49609375)`**, with the exact
  location the (renewed) step problem. **[verify — C-values script-checked]**
- **At every rate the crossing halves:** `u*` solves `uH(ρ) − log₂u ≤ log₂(ε*|𝔽|)`: at
  `|𝔽| → 2^{256}`, `u* = 128` for `ρ = 1/2` and `1/4` (checked: `C(128,33)/128 = 2^{94.2}` under,
  `C(256,65)/256 = 2^{196}` over). The master formula's constant moves from `2β` to `β`:
  **`δ* ≈ 1 − ρ − H(ρ)/β`** modulo quantization and the step. **[verify]**
- **The C.6 story completes.** C.6 is pinched out at lattice `(n,k)` (that adjudication stands), but
  its SIZE `≈ 2^{uH(ρ)}` was the truth — the product pin is the missing lattice-point mechanism, at
  the C.7 radius with the C.6 count. The editorial clause "no family denser than ours at these radii"
  in `ORCH_the_proof_architecture.md` §1 is refuted; consistent with the prize paper's own asymptotic
  Thm 3.15 (`2^{H₂(ρ)s−O(log s)}` near capacity), which promised exactly this size on non-lattice
  codes.
- **The mechanism, in one sentence:** the agreement-set constraint at a rung is one symmetric-function
  pin; pinning the SUM (`σ_1`, the C.5/C.7 route) is rigid over `2`-power cyclotomics by Lam–Leung
  and costs the exponent half; pinning the PRODUCT (`σ_b`, the last coefficient) lands in the group
  `μ_s` and costs only the factor `s`. **The crystal corpus studied the additive (rigid) shadow of a
  multiplicative (free) object.**
- **Physics reading.** In exponent space the pin is `Σ t ≡ T (mod s)`: **total crystal momentum.**
  The list at a rung is the microcanonical shell of fixed momentum — size = phase space over one
  conservation law, entropy `uH(ρ) − log u`. The Lam–Leung antipodal crystal is the zero-measure
  ground-state configuration inside that shell. The `u=8` exhaustive maximum being EXACTLY the shell
  count says: **no second conservation law exists at that rung** — a maximum-entropy statement.
  Two-beam reading: `f = αx^{n−g} + βx^k` is a two-beam (Laue) interference pattern; its agreement
  sets are the momentum-conserving configurations.
- **The two challenges now separate at top field size.** The MCA lower half (DG25 + annealed) still
  crosses at `h ≈ H(ρ)/log₂|𝔽| = 1/256`; the list side now crosses at `h ≈ H(ρ)/128`-quantized. For
  `|𝔽| < 2^{243.66}` the product-pin list also exceeds `|𝔽|`, and Theorem 5.2's contrapositive then
  pushes CA/MCA down as well. **[verify — second-order, not developed]**
- **The new extremal conjecture** (replacing the crystal-extremal clause everywhere):
  > **`Λ(RS[𝔽, μ_u, ρu], 1−ρ−1/u) = C(u, ρu+1)/u` exactly, with the product-pin family the unique
  > extremizer (up to monomial equivalence).** Exact at `u = 8` (global max `7`); consistent at
  > `u = 16` (max found `715`); open beyond.
  If true, the list challenge has a CLOSED-FORM answer: `δ* = 1−ρ−1/u*` with `u*` the largest
  `2`-power satisfying `C(u, ρu+1)/u ≤ ε*|𝔽|` — modulo the between-rungs step, where the level-`t`
  ladder (pin product AND sum AND higher power sums — each level one more symmetric function, each
  more rigid than the last) interpolates. **The upper half of the prize is now: prove the shell is
  the maximum.**

## 4. Standing

**BIT-GAIN +120.49 on the construction side at the `u=256` rung** (`2^{243.66}` vs the crystal's
`2^{123.17}`) — the first banked-number movement of the program, and it moves AGAINST the old bracket:
`δ*` drops one rung at every rate.

Owned this round: the **product-pin theorem** (parts 1–4) with proofs; the **lift lemma** with proof
and verification; the **refutation of the banked `δ*`** and the new bracket
`[1/2−1/128, 1/2−1/256)`; the **retro-identification `715 = C(16,7)/16`** and the correction of
`ORCH_interleaving_is_free.md`'s safety conclusion; the **rigid-sum/free-product mechanism** and the
momentum-shell reading; the **new extremal conjecture**. Two of my own index slips en route were
caught by hand-check at `u=4` and machine at `u=8` before anything was claimed.

**Not claimed:** the extremal conjecture (verified only at `u=8` globally); the exact `δ*` within the
new bracket (the step problem, renewed); the level-`t` ladder counts (sketched, not derived); the
Thm 5.2 MCA consequence (flagged only); uniqueness of the extremizer.

**Corpus patches this commit:** banners/corrections in `SPEC_the_code_crystal.md` §9a,
`ORCH_the_proof_architecture.md` (§1 editorial clause + §3 step numbers + L4 target),
`ORCH_the_elementary_chain.md` (§5 anomaly RESOLVED — it was the theorem, and the counter was
vindicated on the gap family), `ORCH_interleaving_is_free.md` §2 (safety conclusion retracted).
