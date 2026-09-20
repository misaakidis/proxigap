# LANE C — lattice / curve arithmetic over `𝔽_r`: (K), (K-a), (★′), transfer of the `⟨any⟩` theorems

*Lane file (see `notes/lanes/README.md`). Symbolic only: nothing was computed, enumerated or reduced; the numbers
below are hand evaluations of closed forms and are shown. Tags `[P] [T] [M] [C] [D] [X]`, field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`.
"The note" `=` `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`, "chain note" `=` `notes/THE_PROOF_CHAIN_20260920.md`,
"O026" `=` `notes/PRIZE_PROOF_O026_20260902.md`, "NS1001" `=` `notes/PRIZE_PROOF_NS1001_20260906.md`.*

**The prize is not proved.** Open in this lane: **(K)**, its sub-goal **(K-a)**, and **(★′)**.

---

## State of the lane (kept current; last update: round 3 — C9, C10, C11 added: the field-tag audit of §219–§224 and the window stratum)

- **Proved this lane** (`[P]`): the multi-prime and Hadamard gates (C1.3, C3.1); *transverse / proper
  configurations lift* (C3.2, Hensel and Serre's dimension inequality); *constructions lift*, *a non-alias base
  (core) over `𝔽_r` is a characteristic-0 base (core) of the same rank*, *independent bases lift together with the
  whole periodic family* (C3.3–C3.5); transfer of O026 §139's Lam–Leung step to `𝔽_r` for twists `|c| ≤ 4` (C4.2);
  for (★′): instances for different `g` are dilates of one another, no box vector lives on one phase class, the
  tower of relative-norm gates is one inequality `|N| ≥ r` (C5).
- **Reduction** `[P]`: on comb lines with monomial carrier at full window, the whole `⟨r⟩`-specific content of (K)
  is two statements about the polygon and `𝔓`: **(NA)** "alias cores carry `≤ 2^{100}` parameters per line" (an alias
  is a set whose certificate matrix `𝐑_T` drops rank mod `𝔓`) and **(IB″)** (O026 §161) — C3.6.
- **Negative, with reasons** `[P]`/`[D]`: the norm route reaches determinants of row-mass product `< 15.8`
  (`256`-gon) or `< 249.7` (`128`-gon) and nothing more; (Rank₂) cannot have a characteristic-free proof `[D]`;
  no symmetry, descent or transference argument shrinks the (★′) enumeration by more than `≈ 2–3` bits `[D]`;
  a design variant without the parity gadget has rank `82` and margin `2^{−66.5}` `[D]` (C5.6).
- **Slips found in the notes** (C6): M2 is `⟨any⟩` (tagged `⟨0⟩`); note §206.4's "`e ≤ 8` at `n' = 128`" needs
  `M_1 ≥ 128`; NS1003 §31 / `STATE.md` "(E1) needs no computation" is `⟨0⟩`-only.
- **Sharpest open statement**: (NA₂) at its smallest instance and (K-a) in Schubert form — C7.
- **Opinion (C8, `[D]`)**: (K) is a good-reduction hypothesis (GR_r) on the prime, attacker-free, not an inverse
  theorem; `1 = \mathrm{rank}_π ≤ \mathrm{rank}_𝔓 ≤ \mathrm{rank}_0`; provable by transfer only where the
  characteristic-`0` proof is field-free above the horizon polygon and uses M1 on short sums at conductors `128`/`256`;
  (NA₂) at `(4,2)` lives at conductor `512`, beyond every gate; `a^* = 8193` is not judged to be at risk on the `r`-side.
- **Field-tag audit of §219–§224 (C9, round 3)**: two mis-tags (§224.1 is `⟨any⟩`, not `⟨0⟩` — and formal, hence
  vacuous over `𝔽_r`; §221.1's `⟨2⟩` is not a field tag at all); one hidden `⟨0⟩` (§219.1's converse uses M3);
  `V = −e_{M+j}/e_j` is field-free (C9.2). **(Rank₂) over `𝔽_r` `=` (Rank₂)`⟨0⟩` `+` (NA₂)**, nothing more (C10).
- **The window stratum (C11, round 3)** `[P]`: the `V = ∞` branch is *not* a new stratum — the fold test identifies it
  with NS1003 §65(c)'s failures of shell closure mod one prime, the family `𝓛(n,a)` of NS1003 §§59–62 whose member at
  the prize conductor is `(C𝔭)`; at the archimedean face it is NS1003 §48/§49's lacuna. It sits **inside** (NA), one
  codimension deeper. New and positive: it is the one part of (NA) that the banked energy floor reaches, because the
  sum is *short* — **the window gate `w\,t < q^{2/n'}`**, which closes `(M,e) = (4,2)` and `(4,3)` outright.

---

## C1. Constants and the gates (hand arithmetic) `[P]` `⟨r⟩`

**C1.1 The prime.** `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`. The lowest `32` bits are
`0x00000001` and the next word `0xffffffff` is odd, so **`v_2(r − 1) = 32` exactly**. Cross-check: `r = x^4 − x^2 + 1`
with `x = −\texttt{0xd201000000010000} = −2^{16}x_0`, `x_0` odd; `r − 1 = x^2(x−1)(x+1)` with `x ± 1` odd, so
`v_2(r−1) = 2·16 = 32`. Top bits `0x73ed = 29677`, `29677/2^{15} = 0.90567`, `\log_2 0.90567 = −0.14294`:
**`\log_2 r = 254.857`**. `r ≡ 1 \pmod{2^{32}}`, hence `r` splits completely in every `K_v = ℚ(ζ_{2^v})`, `v ≤ 32`:
`e = f = 1`, the decomposition group of every `𝔓 ∣ r` is trivial, the completion of `ℤ[ζ_{2^v}]` at `𝔓` is `ℤ_r`
and `ζ ↦` the Teichmüller lift of `g`. **`ℚ_r ⊃ μ_{2^{32}}` is a field of characteristic `0` containing the polygon.**

**C1.2 The gates** (note §187.3; O026 §104(a); `notes/ORCH_the_parseval_gate.md` with the constant corrected in
`ORCH_the_gate_is_minkowski.md`). On `𝒪_v = ℤ[ζ_{2^v}] = ℤ^{h_v}` (`h_v = 2^{v−1}`, power basis, mass
`μ(α) := ‖c‖_2^2`), `Σ_σ|σα|^2 = h_vμ(α)` exactly, so by AM–GM `|N(α)| ≤ μ(α)^{h_v/2}`; a non-zero `α ∈ 𝔓_v` has
`|N(α)| ≥ r`, so `μ(α) ≥ G_v := r^{2/h_v}`:

| `v` (polygon `2^v`) | `7` | `8` | `9` | `10` | `20` |
|---|---|---|---|---|---|
| exponent `\log_2r·2/h_v` | `7.96428` | `3.98214` | `1.99107` | `0.99554` | `0.00097` |
| `G_v` | `256·2^{−0.03572} = 249.74` | `16·2^{−0.01786} = 15.80` | `3.975` | `1.994` | `1.0007` |
| least integer mass allowed in `𝔓_v ∖ 0` | `250` | `16` | `4` | `2` | `2` |

**C1.3 Multi-prime gate `[P]`.** For a set `J` of conjugate primes of `𝒪_v` above `r`, a non-zero
`α ∈ ⋂_{j∈J}𝔓_j` has `μ(α) ≥ r^{2|J|/h_v}` (same proof, `|N(α)| ≥ r^{|J|}`). This is the floor "`≈ 16` at every
level" of O026 §125(d) (`|J|/h_v = a/n`); at the levels above the base the BCH bound (weight `≥ |J| + 1`, O026 §130)
is the stronger one.

**C1.4 Near the gate the ideal must be principal `[P]`** (implicit in note §188.4). The smallest odd ideal norm
`> 1` of `𝒪_7` and of `𝒪_8` is `257` (an odd `p < 257` has residue degree `f ≥ 2`, so `p^f < 257` needs `p ≤ 16`; but
`3, 5, 7, 11, 13` have order `≥ 16` in `(ℤ/2^v)^×` — e.g. `7^2 = 49`, `7^4 ≡ 97`, `7^8 ≡ 65 \pmod{128}` — so `p^f ≥ 3^{16}`). Hence if `α ∈ 𝔓_v ∖ 0` has
`μ(α)^{h_v/2} < 257r` then `N(α) = ±2^ir`, `(α) = π^i𝔓_v`, and **`𝔓_v` is principal**. Thresholds:
`μ < 2^{262.863/32} = 297.0` on the `128`-gon, `μ < 2^{262.863/64} = 17.2` on the `256`-gon. So `[P]`, conditionally:
*if `𝔓_7` is not principal, every non-zero vector of `𝔓_7` has mass `≥ 297 > 256`, the corner of note §188.4 is
empty and `e_1` is injective mod `r` on the trit vectors of the `128`-gon; if `𝔓_8` is not principal the `256`-gon gate
rises from `16` to `18`.* (`h^-(ℚ(ζ_{128})) = 359057`, quoted from memory; deciding principality is a class-group
computation, not run, and the gain on the `256`-gon is marginal.)

---

## C2. Inventory of the safety branch: true field tags, what fails mod `r`, size of the failure set

Every entry was re-read for hidden uses of characteristic `0` (the `ℤ`-basis, Galois, Kronecker, conjugation,
Lucas). "Heur." sizes are first-moment counts from the corpus, *not* bounds. `𝔓` is the prime of `ℤ[ζ_n]` with
`ζ ↦ g`; "accident" `=` a non-zero cyclotomic integer lying in `𝔓`.

| link (where) | tag in the notes | true tag | what fails mod `r` / the `𝔽_r` substitute | failure set and its size |
|---|---|---|---|---|
| C0 / E0 certificates `=` bad set (NS1001 §6) | `⟨any⟩` | `⟨any⟩` `[P]` | nothing | — |
| monotonicity in the rung (chain §0) | `⟨any⟩` | `⟨any⟩` `[P]` | nothing (two codewords agreeing on `≥ N` points) | — |
| **M1** diameter | `⟨0⟩` | `⟨0⟩`; `⟨r⟩` below the gate `[P]` | the `ℤ`-basis: `Σm_bg^b = 0` does not force balance. Substitute: M1 holds for every signed multiset of folded mass `< G_v` (C1.2) | `𝔓_v ∖ 0` in the box concerned. Level `7`: empty for sets (mass `≤ 64`), for differences of two sets only the corner `(63,1)` of §188.4 (`≤ 64·2^{64}` vectors, empty unless `𝔓_7` principal, C1.4). Level `8`: mass `≥ 16`; ternary: heur. `3^{128}/r = 2^{−52}`; box `\{−2..2\}^{128}`: **non-empty** by pigeonhole (O026 §161(a)). Level `20`: **M1 is false**: by pigeonhole (`\binom{2^{19}}{16} = 2^{259.7} > r`) two distinct `16`-subsets of a half-polygon have equal sums mod `r` — a vanishing sum of `≤ 32` polygon points that does not vanish over `\barℚ` `[P]` (heur. weight `≈ 15`, §185.5) |
| **M2** comb | `⟨0⟩` | **`⟨any⟩`** `[P]` — see C6.1 | nothing: "`p_k(f) = 0` for all `M ∤ k` `⟺ f` constant on cosets" is Fourier inversion on `ℤ/n` over any field with `μ_n`, `n` invertible (multiplicities read mod `r`). The `⟨0⟩` input in the applications is M3, which extends `0 < k < M` to all `M ∤ k` | — |
| **M3** twist `+` Kronecker | `⟨0⟩` | `⟨0⟩` | everything: `D(𝔓) = 1`, `ψ_r = \mathrm{id}`; `ς_g` maps a relation mod `𝔓` to a relation mod `ς_g𝔓 ≠ 𝔓`. No substitute in general; special substitutes: degree counts (Thm C, spread), rotation count (Thm E_k) | window of `H` odd power sums vanishing mod `𝔓` `⟺` ternary defect in `⋂_{j ≤ 2H−1, odd}𝔓_j` (O026 §125(c), (TIV`^{(k)}`)); weight `≥ \max(16, H+1)` (C1.3, BCH); heur. `2^{−52·2^{s−1−k}}` at level `k` |
| **M4** parity / Lucas mod `π` | `⟨0⟩` | `⟨0⟩` | "`e_j(T)` is a `π`-unit" is true of the lift, but `e_j(T) \bmod 𝔓` can vanish. Substitute only for folded records of mass `< G_v`; one island / one hole: units, never in `𝔓` (§191) `[P]` | `\{T : 𝔓 ∣ e_j(T) ≠ 0\}`; density `≈ 1/r` per record, no gate at level `20` |
| **M5** rung one is free | `⟨any⟩` | `⟨any⟩` `[P]` | nothing (`1/V_J'(y) = yV_{J^c}(y)/n`, `n` invertible) | — |
| **T1** window theorem (§192) | `⟨0⟩` | `⟨0⟩` | M3, M4. Substitute for head `d = 0`: the even/odd descent of O026 §125(a), an equivalence over every field of odd characteristic | chains with a non-empty pair-free defect at some level, each a (TIV`^{(k)}`) violation (row M3). Head `d > 0`: not banked over `𝔽_r` |
| **T2** transport, census of one carrier | `⟨any⟩` | `⟨any⟩` `[P]` | nothing; the census `≤ \binom{n'}{k'+1}` counts label sets. *Distinctness* of the `γ_{J'}` mod `r` is not claimed and not needed for safety | — |
| **T2b** ternary family | constr. `⟨any⟩`, distinct `⟨0⟩`, `⟨r⟩` open | same | distinctness uses M1 on the `256`-gon at mass up to `330` | (★′), C5; heur. `2^{−61.3}` |
| **T3(a–d)** interleaving, bridge, kernel scroll, rank-one lemma | `⟨any⟩` | `⟨any⟩` `[P]` (checked: `Σ_xx^eF(x^M) = 0` unless `M ∣ e`; Kronecker's pencil theory; quadric-density is combinatorial; (c) needs `|F| > n'−k'`) | nothing | — |
| **T3(e)** Theorems R, R′, R⁺, F, G (§183, §184, §193) | `⟨0⟩` | `⟨0⟩` | half-turn descent, Lang / Kronecker. No `𝔽_r` proof; the only field-free bound on full polygon fibres of a degree-`M` map is the trivial `k ≤ n/M` (a rotation count over `μ_n` gives `kM ≤ 2(n−1)`, weaker) | `k`-tuples of `M`-sets whose locators lie in one pencil mod `𝔓` but not over `K`; heur. `\binom nMr^{−(M−1)} ≪ 2^{−10^6}` per extra fibre |
| rung–period, packing (§190.4, §194.2) | `⟨any⟩` | `⟨any⟩` `[P]` (syzygy argument) | nothing | — |
| §190.5 one direction, small span | `⟨0⟩` (via R) | `⟨0⟩` | as T3(e) | as T3(e) |
| **Theorem A** (chain §4) | `⟨0⟩` | `⟨0⟩` | the step "`p_k = 0` for `0 < k < M` `⟹` all `M ∤ k`" (M3). Converse (construction) `⟨any⟩` | multisets `T' + D` with `e_k(T^{-1}) ≡ 0`, `0 < k < M`, not coset unions: (TIV`^{(k)}`) violations; heur. `\binom ntr^{−(a−1)} ≈ 2^{−10^6}` |
| **Theorem C** (§204.2) | `⟨any⟩` | `⟨any⟩` `[P]` (re-checked: `r+1` nodes, `R` of degree `< M` with `M` roots) | nothing | — |
| **Theorem D** (§204.3) | `⟨0⟩` | `⟨0⟩` | the mirror is complex conjugation. Over `𝔽_r`, `V_T^* = V_T(0)V_{T^{-1}}` relates `T` to *another set*; the second relation is a relation for `T^{-1}`, not for `T`. But the *structure part* is a statement about the single set `T` and transfers to every non-alias base (C3.4) | alias bases with `e = 2` (C3.6) |
| form `V_T = G(X^M) + F(X)c(X^M)` of a rank-two base (§204.4) | `⟨0⟩` context | algebra `⟨any⟩`; "`F^† ∝ F`", "`\mathrm{ord}_0F = M − \deg F`", periodicity by the ruler: `⟨0⟩` | over `𝔽_r` only the pull-back of §206.1 is available | — |
| **spread inequality** (§205.3) | `⟨any⟩` | `⟨any⟩` `[P]` (Vandermonde / dual MDS distance) | nothing | — |
| real form, oscillation bound (§205.4, §206.2) | `⟨0⟩` | `⟨0⟩` | uses `ℝ` (sign changes). No analogue | all |
| **Theorem E** (§205.5) → **E_k** (§206.3) | `⟨0⟩` → `⟨any⟩` | `⟨any⟩` `[P]` (re-checked: numerator of `ψ(ωx) − ψ(x)` is `x·(\deg ≤ 2m−2)`; `ψ(ωx) = ψ(x) ⟹ ψ ∈ F(X^{m'})` as `\mathrm{ord}\,ω` is a `2`-power) | nothing | — |
| §205.6 reduction to a primitive base | `⟨0⟩` (T1) | superseded by §206.1 pull-back `⟨any⟩` `[P]` | — | — |
| pair count (§206.4) | `⟨any⟩` | `⟨any⟩` `[P]`, **but see C6.2** for the constant | nothing | — |
| padding (§206.5) | `⟨any⟩` | `⟨any⟩` `[P]` (a construction) | nothing | — |
| (Rank₂), (Rank-core) | `[C]` `⟨0⟩` | `⟨0⟩`, **cannot be `⟨any⟩`** `[D]` (C3.7) | — | alias bases (C3.6) |
| **Step B**, layer 1 | `⟨0⟩` | the count `≤ 2.03C_1` per carrier is `⟨any⟩` `[P]` | nothing | — |
| **Step B**, layer `j ≥ 2` | `⟨0⟩` | `⟨0⟩` (Lam–Leung at conductor `256`) | over `𝔽_r` it is (IB) / (IB″) of O026 §145, §161: `N^{(j)}_{\max}(𝔽_r)`, polygon-only | accidental collinearities of twist points; layer `2`: `|N(D)| ≲ 2^{1400}`, heur. `2^{−3800}` beyond allowance (O026 §161(d)); per pencil heur. `2^{−3.5}` accidental twisted incidences (O026 §145(b)) — accidents exist, few |
| staircase junction | `⟨0⟩` given (F), Step B | `⟨any⟩` logic given the inputs | needs the `𝔽_r` versions of its inputs | — |
| **E2** transfer (NS1001 §9) | `p > P_0` | `[P]`, ineffective | `P_0 ≫ r` by every effective bound | one integer `𝒫` with `r ∤ 𝒫 ⟹` no accident (O026 §161(d)) |

**Reading `[D]`.** The `⟨0⟩` links are of two kinds. *Set-only* statements (M1–M4, T1, Theorems A, D-structure, R, E,
(Rank₂), (Rank-core)) concern cyclotomic integers attached to sets; they hold over `𝔽_r` for every object whose
defining integers are not accidents, and C3.4 makes this exact for bases. *Line-dependent* statements ((F) for general
lines, Step B's maximum over pencils) involve arbitrary elements of `𝔽_r`, which have no size; for them the only
bridge is lifting (C3.2) or an attacker-free reformulation (O026 §161(b)).

---

## C3. Lifting lemmas

Setting `⟨any⟩` (note l. 404; NS1001 §8): syndrome space `F^N`, `K_T := \mathrm{span}\{v(x) : x ∈ T\}` (`v` the
moment curve; `\dim K_T = t`, the syndromes of words supported on `T`). A line is a `2`-plane `P ⊂ F^N`; **`T` is a
certificate of `P` iff `\dim(P ∩ K_T) = 1`**, and `γ_T` is the point `P ∩ K_T` of `ℙ(P)` (`P ⊂ K_T` is the correlated
case). `Σ(K_T) = \{P : P ∩ K_T ≠ 0\} ⊂ \mathrm{Gr}(2,N)` is a Schubert variety of codimension `N − t − 1 = a − 1`;
`X_ℱ := ⋂_{T∈ℱ}Σ(K_T)`. Over `ℤ_r`: `\tilde K_T ⊂ ℤ_r^N` is a direct summand of rank `t` with reduction `K_T`
(Vandermonde minors are products of differences of distinct roots of unity: `2`-power norms, units at `𝔓`).
"**Lifts**" means: there is a discrete valuation ring `𝒪' ⊇ ℤ_r`, finite over `ℤ_r`, and a point of `X_ℱ(𝒪')`
reducing to `P`. Then `ℱ` consists of certificates of a characteristic-`0` line, the `\tilde γ_T` reduce to the
`γ_T`, the number of distinct `γ` does not drop, and every `⟨0⟩` theorem applies to the lifted line (its field embeds
in `ℂ`).

**C3.0 Semicontinuity `[P]` `⟨any⟩`** (NS1001 §9(a)). For every lift `\tilde P` of `P`: `\mathrm{Cert}(\tilde P) ⊆
\mathrm{Cert}(P) ∪ \mathrm{Corr}(P)` (a primitive vector of `\tilde P ∩ \tilde K_T` reduces to a non-zero vector of
`P ∩ K_T`). Reduction can only add certificates; (K) is the statement that it adds few parameters.

**C3.1 Rank stability and the Hadamard gate `[P]` `⟨r⟩`.** *(i)* For a matrix `A` over a discrete valuation ring
with uniformiser `ϖ`: every kernel vector of `A \bmod ϖ` lifts to a kernel vector of `A` iff
`\mathrm{rank}(A \bmod ϖ) = \mathrm{rank}\,A` iff some minor of size `\mathrm{rank}\,A` is a unit (Smith normal form;
this is "the defect is `𝔓`-torsion" of note §185.4). *(ii)* Let `A` have entries in `𝒪_v`, row masses
`μ_i = Σ_jμ(A_{ij})`, and let `D` be a non-zero `ρ×ρ` minor on the rows `I`. Then
> **`|N(D)| ≤ \big(∏_{i∈I}μ_i\big)^{h_v/2}`, so `D ∉ 𝔓_v` whenever `∏_{i∈I}μ_i < G_v`.**

*Proof.* Hadamard at each embedding, `|σD|^2 ≤ ∏_iΣ_j|σA_{ij}|^2`; take the product over `σ`, and AM–GM row by row
with `Σ_σ|σA_{ij}|^2 = h_vμ(A_{ij})`. ∎ *Scope:* with entries `0` or polygon points, a minor is protected iff the
product of its row weights is `≤ 249` (`128`-gon) or `≤ 15` (`256`-gon): e.g. `2×2` with rows of weight `≤ 3, 5`, or
seven rows of weight `2` on the `128`-gon — and nothing of the size of the incidence determinants of (IB)
(`63×63`, binomial entries). This is the corpus's "norm route saturated" with its exact reach.

**C3.2 Transverse and proper configurations lift `[P]`** (mixed characteristic; not found in the corpus). Let `ℱ`
be a finite family of `t`-sets and `P ∈ X_ℱ(𝔽_r)`.
 *(i) Hensel.* On the incidence scheme `\{(σ_u, σ_w, (γ_T)) : R_T(σ_u + γ_Tσ_w) = 0\}` (`a|ℱ|` bilinear equations,
 `2N + |ℱ|` unknowns), if the Jacobian `[R \mid ΓR \mid \mathrm{diag}(R_Tσ_w)]` has full row rank `a|ℱ|` mod `r` at the
 point, the scheme is smooth over `ℤ_r` there and the configuration lifts to `ℤ_r` itself. (In NS1001 §14(d)'s
 language: no non-zero `Γ`-stable syzygy orthogonal to the `w`-windows.)
 *(ii) Serre.* If `\dim_P(X_ℱ ⊗ 𝔽_r) ≤ 2(N−2) − |ℱ|(a−1)` (a proper intersection in the special fibre), then `P`
 lifts. *Proof.* `\mathrm{Gr}(2,N)_{ℤ_r}` is smooth over `ℤ_r`, so `A = 𝒪_{\mathrm{Gr},P}` is regular of dimension
 `2(N−2) + 1`. Each `Σ(\tilde K_T)` is the image of a projective bundle over `ℙ(\tilde K_T)`, hence integral, flat
 over `ℤ_r`, of codimension `a − 1`; let `𝔭_T ⊂ A` be its prime. By Serre's inequality for regular local rings
 (`\mathrm{ht}\,𝔫 ≤ \mathrm{ht}\,𝔭 + \mathrm{ht}\,𝔮` for `𝔫` minimal over `𝔭 + 𝔮`; induct on `|ℱ|`), every
 irreducible component `Z` of `X_ℱ` through `P` has `\dim 𝒪_{Z,P} ≥ 2(N−2) + 1 − |ℱ|(a−1)`. A component contained in
 the special fibre has `\dim 𝒪_{Z,P} ≤ \dim_P(X_ℱ⊗𝔽_r)`, which is smaller by hypothesis. So every component through
 `P` dominates `\mathrm{Spec}\,ℤ_r`; a horizontal integral curve in it through `P`, normalised, gives `𝒪'`. ∎
 *(iii) Relative form.* The same holds inside any smooth `ℤ_r`-scheme `𝒴` of lines, with the `Σ(\tilde K_T)`
 replaced by integral flat closed subschemes `D_T ⊂ 𝒴` of codimension `c_T`: a point of `⋂D_T` at which the special
 fibre has dimension `≤ \dim 𝒴_s − Σc_T` lifts inside `𝒴`.
 *Scope.* (ii) needs `|ℱ|(a−1) ≤ 2(N−2)`: at the prize `|ℱ| ≤ 127` (`127·8192 = 1040384 ≤ 1048572 < 128·8192`).
 **Non-liftable `⟹` excess intersection in the special fibre that is not the specialisation of an excess intersection
 in characteristic `0`.** Rich families are always excess intersections (NS1001 §14(d)), so (ii) is the base case, not
 (K-a); what it says for (K-a) is that a counterexample line is a point of a *vertical component* of `X_ℱ` —
 `𝔓`-torsion in the structure sheaf, the scheme form of §185.4.

**C3.3 Constructions lift `[P]` `⟨any⟩ → ⟨r⟩`.** Let `ℓ = c(X)·(U, W)(X^M)` over `𝔽_r`, `c = V_Zc_1`, `Z` the polygon
roots of `c`. Lift `c_1, U, W` coefficientwise to `ℤ_r` arbitrarily and `Z` by Teichmüller. Then `\tilde c_1` has no
polygon root (`\tilde c_1(x) ≡ c_1(x) ≠ 0`), and by T2 **every periodic certificate `π^{-1}(J'^c) ∖ Z` of `ℓ` with
`W[J'] ≠ 0` is a certificate of `\tilde ℓ` at the same rung, with `\tilde γ_{J'} = −\tilde U[J']/\tilde W[J'] ≡ γ_{J'}`.**
*Layer 1 lifts, together, along every lift of the line*; the same holds for T2b, the padded bases of §206.5 and every
family produced by an `⟨any⟩` construction with parameters. In particular layer 1 of an `𝔽_r`-line is never larger
than layer 1 of a characteristic-`0` line (it is a count of label sets in both).

**C3.4 A non-alias base is a characteristic-`0` base; a non-alias core is a characteristic-`0` core `[P]` `⟨r⟩`.**
Setting of note §204–§206 (comb line, monomial carrier, full window; `λ_γ` a functional on `F[Y]_{≤e}` after
contraction; `𝐑_T` the matrix of polyphase components, entries in `𝒪 = ℤ[ζ_n]`). Call a base `T` over `𝔽_r` an
**alias** if `\mathrm{rank}_{𝔽_r}𝐑_T < \mathrm{rank}_K𝐑_T`. *If `T` is not an alias, then:* (a) the saturated lattice
`\tilde Π_T ⊂ ℤ_r[Y]_{≤e}` is a direct summand of rank `k` with reduction `Π_T`; (b) every `λ ⟂ Π_T` over `𝔽_r` lifts
to `\tilde λ ⟂ \tilde Π_T` (the annihilator of a direct summand is a direct summand with the right reduction), so `T`
is a base of rank `k` of a characteristic-`0` comb line; (c) if `(T, λ)` is a core, so is `(T, \tilde λ)` (were
`\tilde λ ⟂ \tilde Π(V_{T∖x}) + \tilde Π(XV_{T∖x})`, reduction would give `λ ⟂ Π(V_{T∖x}) + Π(XV_{T∖x})`).
> **Hence every characteristic-`0` theorem about a single base or core — the structure part of Theorem D, Theorem E,
> (Rank₂), (Rank-core) when proved — holds verbatim for every non-alias base or core over `𝔽_r`, with no lifting of
> the line.** The Frobenius being trivial is irrelevant here: the statement is about the set, and the set lifts.

**C3.5 Independent bases lift with the whole periodic family `[P]` `⟨r⟩`.** (Write `ρ + 1 = N/M` for the number of
blocks — the note's `r`, renamed here to keep `r` for the prime — so that `λ_u, λ_w` are functionals on `F[Y]_{≤ρ}`.)
Let `T_1, …, T_m` be non-alias bases of an `𝔽_r` comb line `(λ_u, λ_w)`, completed by full cliques `Y_f^{(i)}`, with
parameters `γ_i` and uncontracted spans `Π_i = V_{Y_f^{(i)}}Π_{T_i} ⊂ 𝔽_r[Y]_{≤ρ}`, and suppose `ΣΠ_i` is direct. Then
`⊕\tilde Π_i → ℤ_r[Y]_{≤ρ}` is a split injection (its reduction is injective), and for arbitrary lifts
`\tilde γ_i, \tilde λ_w` there is a lift `\tilde λ_u` with `\tilde λ_u + \tilde γ_i\tilde λ_w ⟂ \tilde Π_i` for all `i`
(prescribe `\tilde λ_u = −\tilde γ_i\tilde λ_w` on `\tilde Π_i`; the prescription is congruent to `λ_u` mod `r`;
extend by any lift on a complement). By C3.3 all periodic certificates come along, since they follow *every* lift.
With C3.2(iii) (the locus of `T_i` in the `(λ_u, λ_w)`-space `𝔸^{2(ρ+1)}` is the pull-back of the generic `2 × k_i`
determinantal variety under a split surjection: integral, flat, codimension `k_i − 1`) the same holds whenever the
intersection of these loci is proper in the special fibre, which needs `Σ(k_i − 1) ≤ 2(ρ+1)`.

**C3.6 The reduction for comb lines `[P]`.** For a comb line with monomial carrier at full window over `𝔽_r`,
`\mathrm{Bad} = γ(\text{periodic}) ∪ γ(\text{non-alias cores}) ∪ γ(\text{alias cores})`, padded certificates belonging
to higher rungs (§206.6). By C3.3 the first set is bounded as in characteristic `0`; by C3.4 the second consists of
cores with the characteristic-`0` structure, so — granting (Rank-core) `⟨0⟩` — they are fold-type, and their census
over `𝔽_r` is the attacker-free incidence count (IB″) of O026 §161(b)–(c) at conductor `2^jn'`. Therefore
> **(K) on comb lines `⟸` (Rank-core)`⟨0⟩` `+` (IB″)`⟨r⟩` `+` (NA)`⟨r⟩`**, where **(NA)**: *the alias cores of any
> one `𝔽_r` comb line carry at most `2^{100}` parameters* (expected: none at primitive period `M_1 ≥ 4`; see the first
> moments below).

(IB″) is polygon-only; in (NA) the notion of alias is polygon-only (a rank drop of a matrix of records) while the
count is per line; its rank-two case (NA₂), "no rank-two alias base", is polygon-only. (O026 §145(e) already lists "(A1′) over the ring and an accident count over
`𝔽_p`"; what is added is that the accident count is *exactly* the rank drop of `𝐑_T`, that cores stay cores, and
C3.5.) *First moments `[D]` (heuristic, not bounds).* A base of rank `≤ k` at primitive period `M_1` with `e` missing
cliques: the fast parts form an `e × (M_1 − 1)` matrix of rank `≤ k − 1`, i.e. `(e−k+1)(M_1−k)` conditions, against
`\binom{n'M_1}{eM_1} = 2^{128M_1H(e/128)}` sets (`H` the binary entropy). *Rank two*, `e = 2`:
`2^{14.86M_1 − 254.86(M_1−2)}`, i.e. `2^{−450}` at `M_1 = 4` and smaller beyond — no rank-two alias is expected.
*Rank `e`* (one block of `M_1 − e` conditions): the exponent `128M_1H(e/128) − 254.86(M_1 − e)` is positive as soon as
`e > M_1/2` roughly (e.g. `(M_1, e) = (8, 7)`: `313 − 255`, about `2^{58}` sets) — bases of high `𝔽_r`-rank that are
not characteristic-`0` bases are *not* rare. They are harmless for the census for another reason: a rank-`k` base lies
on a given line only under `k − 1` further conditions, so that a set is a certificate of a given line under
`(M_1 − e) + (e − 1) = M_1 − 1 = a − 1` conditions in all, and the expected number per line is
`2^{128M_1H(e/128) − 254.86(M_1−1)}`: `≤ 2^{−252}` at `M_1 = 4`, `≤ 2^{−760}` at `M_1 = 8`; only at `M_1 = 2` (the twisted
sets, which *are* characteristic-`0` bases) is it near one, `2^{251.5}/r = 2^{−3.5}` (O026 §145(b)). **So (NA) is a
per-line statement about low rank; what is expected is "no alias core on any line at `M_1 ≥ 4`", and at `M_1 = 2` the
residue is (IB″), where a few accidents per pencil do occur and are harmless.** A line can be *designed* through
`⌊(2(ρ+1) − 4)/(k−1)⌋` bases of rank `k` — `O(1)` parameters.

**C3.7 (Rank₂) cannot have a characteristic-free proof `[D]`.** For a small prime `p ≡ 1 \pmod{512}` (say
`p = 7681 = 15·512 + 1`) the smallest instance `M_1 = 4`, `e = 2` asks for `8`-subsets of `μ_{512}` with a `2×3`
matrix of rank one: two conditions of probability `≈ 1/p` each against `\binom{512}{8} ≈ 2^{56.7}` sets — about `2^{31}`
expected alias bases. So over small fields (Rank₂) is (heuristically) false, and a proof of (Rank₂) over `ℂ` *must*
contain a genuinely `⟨0⟩` step; Theorem E_k shows the extremal case has none. For Lane A: the transfer of a proof of
(Rank₂) to `𝔽_r` is automatic for non-alias bases (C3.4), and for alias bases it is possible only if the `⟨0⟩` step
is M1 applied to sums of folded mass `< 249.7` / `< 15.8`.

---

## C4. Which vanishing sums are short, which are long, and what (K-a) needs

**C4.1 Classification `[P]`/`[D]`.** A certificate condition `(φ_u + γφ_w)(X^jV_T) = 0` of a general `𝔽_r`-line is an
`𝔽_r`-linear form in the records of `T` with coefficients of no size: it is *not* a vanishing sum of roots of unity,
and no norm applies to it. Vanishing sums appear only (a) for lines with coefficients in `\{0, ±1\}·μ_n` (two-term
lines, T2b, Theorem A, O026 §139), where the conditions are termwise, or (b) after eliminating the line, as minors.
 - **Short** (protected by a gate, independent of `M`): folded first records `e_1(Y)`, `Y ⊂ μ_{128}` (mass `≤ 64`),
   their pairwise differences except the corner (§188.4); on the `256`-gon any sum of `≤ 15` polygon points counted
   with multiplicity; `e_{s−1} = π\,e_1(·^{-1})` likewise; minors within the Hadamard gate (C3.1). After the fold
   `e_{jM}(π^{-1}Y) = ±e_j(Y)` these are the records of the periodic family at `j = 1` — exactly what the attack
   uses.
 - **Long**: every record `e_j`, `j ≥ 2`, of a set with more than a handful of points (`e_2` of `6` points has `15`
   terms — the last short one); every unfolded record (level `≥ 10`: gate `< 2`); every rank condition on `𝐑_T`
   (C3.6); every incidence determinant of (IB″) (layer `2`: row mass `≥ 4 + 4 + 28`, product `≥ 36^3 ≫ 15.8`;
   O026 §161(d): `|N(D)| ≲ 2^{1400}`).

**C4.2 O026 §139's Lam–Leung step over `𝔽_r`, for twists `|c| ≤ 4` `[P]` `⟨r⟩`.** For the class-`0` two-term line
through `x^k`, the row collapse of §139(a) is an identity over every field, and a pierced `\mathrm{lift}(T'')∖\{x\}`
satisfies (A′) `e_1(c) + e_1(c') = 0`, `c' = \{−u/z : z ∈ c\}`, and (B) `e_1(c) − c_x − u'/c_x = 0` in `𝔽_r`. With
`x, y ∈ \{0,±1\}^{128}` the folded vectors of the pair-free sets `c, c'`, `p` agreeing and `q` opposite positions,
`μ(x+y) = 2|c| + 2p − 2q`; if `x = y` then `α = 2e_1(c)` and `𝔓 ∣ e_1(c)` needs `|c| ≥ 16`; otherwise
`μ ≤ 4|c| − 2`. So **for `|c| ≤ 4` (A′) holds in `ℤ[ζ_{256}]`**, and (B), of mass `≤ |c| + 8`, holds in `ℤ[ζ_{256}]`
for `|c| ≤ 7`; then §139(b) applies: `|c| ≤ 2` and the certificate is a function of the pair part. *The layers
`|c| = 2, 4` of this line add nothing over `𝔽_r`.* For `|c| ≥ 6` an accident needs `2|c| + 2p − 2q ≥ 16`. (Corpus:
"weight `≤ 15` certified", `PRIZE_GRAPH.md` O3; this is its application to §139, which §139(c)(3) left as
"TIV-type accidents".) It does not touch the census-bearing pencils, whose conditions are not termwise.

**C4.3 What (K-a) needs `[D]`.** Two filters exist for "`α ∈ 𝔓 ∖ 0` is impossible": exact vanishing and the norm
(O026 §161(f)), plus BCH for windows. Everything long is beyond both. Looked at in this lane and found empty: the
`2^{32}`-adicity of `r − 1` (it makes more polygons split, and the gates above level `9` are trivial); `r = Φ_{12}(x)`
(the `12`-th roots are small, the `2`-power roots are unrelated — O026 §161(f)); relative norms down the tower
(C5.4: implied by `|N| ≥ r`); principality near the gate (C1.4: marginal). **(K-a) therefore needs either a third
filter, or an organisation of the characteristic-`0` proof in which every `⟨0⟩` step is a set-only statement** —
then C3.4 transfers it to all non-alias objects for free, and the `⟨r⟩` residue is a finite list of polygon-only
statements of the type (NA), (IB″), (★′), each with a large first-moment margin and none with a symbolic proof.

---

## C5. (★′) as an ideal-lattice statement

**C5.1 The object `[P]`.** `𝔯 := (r, ζ − g) ⊂ ℤ[ζ_{256}] = ℤ^{128}` (O026 §104(a), §151(b)), determinant `r`, invariant
under the negacyclic shift `ζ·`. With `A = A_0 ∪ \{126,127\}`, `|A| = 84`, the lattice of (★′) is the coordinate
section `L_A = 𝔯 ∩ ℤ^A` (determinant `r`: the coefficient functional is onto `ℤ/r`), and (★′) is
`L_A ∩ \big(\{−2..2\}^{A_0} × \{−1,0,1\}^2\big) = \{0\}`. Box: `5^{82}·9 = 2^{193.6}` points, maximal mass
`4·82 + 2 = 330`; gate `15.80`: **the box reaches `330/15.80 = 20.9 = 2^{4.38}` times the gate in mass**, i.e.
`|N| ≤ 330^{64} = 2^{535.4} = r^{2.10}`. A typical box vector has mass `≈ 2·82 = 164` and, for a flat-random spectrum,
geometric mean `e^{−0.577}·164 ≈ 92`, `|N| ≈ 2^{418}`: the norm filter removes only vectors of mass `≲ 28`.

**C5.2 Symmetries `[P]`.** *(a) `ζ`:* `μ_{256}` acts on `𝔯` by signed cyclic shifts and preserves
`\{−2..2\}^{128}`, but not `A`; the shift-invariant statement "`𝔯 ∩ \{−2..2\}^{128} = 0`" is **false** (pigeonhole,
O026 §161(a)). *(b) Galois and conjugation:* `ς_k` is a signed permutation of coordinates sending `𝔯_g` to
`𝔯_{g^{k'}}`; since `D(𝔯) = 1` no non-trivial `ς_k`, and no `ς_k` composed with a shift, stabilises `𝔯`. What Galois
gives is a **relabelling of instances**: `(g^k, A)` and `(g, kA \bmod 128)` describe the same subsets of
`μ_{256} ⊂ 𝔽_r` (`g^{ka} = ±g^{a'}`, `a' = ka \bmod 128`, and the signs are absorbed by the box), and a dilate of an
admissible index set is admissible (couples `\{a, −a\}` go to couples, the binary gadget `G` to `kG`, still a complete
system of subset sums mod `128`, the parity pair to an even and an odd index). So the choice of the primitive root is
not an extra hypothesis: the instances are the admissible index sets for one fixed `g`, one good one suffices, and no
averaging over them is a proof.

**C5.3 One phase class is empty `[P]` `⟨r⟩`.** If `0 ≠ d ∈ L_A ∩ \text{box}` is supported on one residue class mod
`2^j`, `j ≥ 1`, then `d = ζ^bd'(ζ^{2^j})` with `d' ∈ 𝔯 ∩ ℤ[ζ_{2^{8−j}}]`, a prime of norm `r`, so
`μ(d) = μ(d') ≥ G_{8−j} ≥ 249.74`. But an odd class holds at most `62` indices of `A_0` (`1 ∈ G` and `127` are
excluded) and the gadget index `127`: `μ ≤ 4·62 + 1 = 249`; an even class at most `56` and `126`: `μ ≤ 225`.
**Every non-zero box vector has non-zero coordinates of both parities.** More generally, if `d = u·w` with
`w ∈ ℤ[ζ_{2^{8−j}}]` and `N(u)` prime to `r`, then `μ(w) ≥ G_{8−j}`; e.g. no box vector is `(1 + ζ^{b})w(ζ^2)`, `b` odd
(`μ(d) = 2μ(w) ≥ 500`). These exclusions are a negligible part of the box.

**C5.4 The tower of gates is one inequality `[P]`.** For `0 ≠ d ∈ 𝔯` and `j ≤ 8`,
`μ\big(N_{K_8/K_j}d\big) ≥ r^{2/h_j}` (the relative norm lies in the prime of `K_j`); all of these follow from
`|N(d)| ≥ r` (AM–GM at level `j`), and through the only general coefficient bound, Young's
`‖E^2 − YO^2‖_2 ≤ ‖E‖_1‖E‖_2 + ‖O‖_1‖O‖_2 ≥ μ(d)`, they are weaker than the level-`8` gate. Sub-field descent gives
nothing beyond `|N(d)| ≥ r` except on the structured vectors of C5.3.

**C5.5 Minkowski, transference `[P]`** (banked: `ORCH_the_gate_is_minkowski.md`, O026 §161(a)). `𝔯` is well-rounded
(`d, ζd, …, ζ^{127}d` are independent): `λ_1 = ⋯ = λ_{128} ∈ [4, 22.3]` (gate; Minkowski `2(\det/V_{128})^{1/128}`). For
`L_A`: `r^{1/84} = 2^{3.034} = 8.19`, Minkowski `λ_1 ≤ 37.6`, Gaussian heuristic `18.78` against the box radius `\sqrt{330} = 18.17`
(`(18.17/18.78)^{84} = 2^{−4.0}` expected points in the ball, as in O026 §157). Every certificate of the type
`λ_1 ≥ \min‖b_i^*‖` or `λ_1 ≥ 1/λ_n(L^*)` is capped by `r^{1/84} = 8.19 < 18.17`; dual vectors have weighted
`ℓ_1`-norm `≈ 4`, four times too long to certify the box coordinatewise. **No argument of these types can prove
(★′).** Meet-in-the-middle on `E(g^2) ≡ −gO(g^2)` costs `≈ 5^{42} = 2^{98}`: worse than enumeration.

**C5.6 Can structure shrink the enumeration? `[D]`** *By symmetry:* `A` is invariant under `a ↦ a + 128/2^i` only if
`2^i ∣ |A|`; `84 = 4·21` allows a group of order `≤ 4`, and the two gadget coordinates carry a different box, so at
most `≈ 2` bits. *By design:* (i) `3^{80} = 2^{126.80} < B = 2^{126.857} < 3^{81}`, so `P ≥ 81` ternary coordinates are
forced; `P = 81` with the gadget is rank `83`, margin `2^{−63.6}`, heuristic ball count `2^{−7}`. (ii) **Dropping the
parity gadget:** restrict the family of O026 §157(b) to the `ε` with `u` and `Σ_{\mathrm{supp}}a` both even
(`δ_1 = δ_2 = 0`; the indices `126, 127` return to the filler). The family has `≥ 3^{82}/4 = 2^{127.96} > B` members,
differences satisfy `Σd_a ≡ Σa\,d_a ≡ 0 \pmod 2`, and the statement becomes: *the rank-`82` lattice
`L_{A_0} ∩ \{Σd_a, Σad_a \text{ even}\}`, of determinant `4r`, has no non-zero vector in `\{−2..2\}^{82}`* — expected
count `5^{82}/(4r) = 2^{−66.5}`, two dimensions fewer. To be checked by whoever runs it; the gain is a few bits, not
feasibility. **Answer to the lane's question: no structured argument found shrinks the `≈ 2^{55}` nodes by more than a
few bits; (★′) remains a computation, to be run only on request.**

---

## C6. Slips and mis-tags found (reported to the orchestrator; nothing edited outside this file)

**C6.1 M2 is `⟨any⟩` (chain note §1, tagged `⟨0⟩`).** As stated — all `M ∤ k` — it is Fourier inversion on `ℤ/n`
over any field containing `μ_n` with `n` invertible; for integer multiplicities the conclusion is read mod the
characteristic (harmless for multiplicities `< r`, as in Theorem A). The tag is conservative, not dangerous; the point
is that in T1 and Theorem A the *only* `⟨0⟩` inputs are M3 and M4, which sharpens the accident set of both to
"(TIV`^{(k)}`) violations" (O026 §125).

**C6.2 Note §206.4, "at `n' = 128`: `e ≤ 8`, over every field", and "every rank-two base over `𝔽_r` is the pull-back of
a primitive one with `e_1 ≤ 8`".** The inequality proved is `e^2 < (n'/2 + 1 + e)(1 + e/M)` with `M` the period *of the
primitive base*. It gives `e ≤ 8` only for `M ≥ 128` (`e = 9` needs `81 < 74(1 + 9/M)`, i.e. `M < 95.1`). For the
small primitive periods reached by pull-back it gives `e ≤ 26, 15, 11, 9, 9` at `M_1 = 4, 8, 16, 32, 64`. The
field tag is right; the constant is not uniform in `M_1`.

**C6.3 NS1003 §31(b) and `STATE.md` l. 605, "(E1) needs no computation".** True over `\barℚ` (Lam–Leung). Over `𝔽_r`
NS1003 §31(d) itself replaces it by (C𝔭), a count `≤ 2^{67}` in rank `128` for which no feasible certificate is known
(O026 §151(b): `2^{84}` nodes). The chain note's (★′) (rank `84`, emptiness) is the correct and cheaper `⟨r⟩`
statement; the wording at the two sources should carry `⟨0⟩`.

**C6.4 No statement tagged `⟨any⟩` in chain note §1–§4 or note §204–§206 was found to use characteristic `0`.**
(Checked: C0, monotonicity, M5, T2, T3(a–d), rung–period, Theorem C, spread inequality, pull-back, Theorem E_k,
pair count, padding.) Caveats: T3(c) and the rank-one lemma need `|F|` larger than the degrees involved — true at `r`.

---

## C7. Open statements in sharpest form, and next moves

1. **(NA₂), smallest instance** `⟨r⟩` `[C]`: *the only `8`-subsets `T` of `μ_{512}` containing no coset of `μ_4` with
   `e_3(T)e_2(T^{-1}) = e_2(T)e_1(T^{-1})` and `e_3(T)e_3(T^{-1}) = e_1(T)e_1(T^{-1})` in `𝔽_r` are those for which both
   hold in `ℤ[ζ_{512}]`* (rank one of the fast parts `(−e_3, e_2, −e_1)`, `(−e_7, e_6, −e_5)` with
   `e_{8−j} = e_8\,e_j(T^{-1})`). With (Rank₂)`⟨0⟩` and C3.4 this is (Rank₂) over `𝔽_r` at `(M_1, e) = (4, 2)`. General
   form: (NA) of C3.6.
2. **(K-a), Schubert form** `⟨r⟩` `[C]`: *for every `2`-plane `P ⊂ 𝔽_r^N` there is a discrete valuation ring of
   characteristic `0` and a lift `\tilde P` with `\#γ\big(\mathrm{Cert}_a(P) ∖ \mathrm{Cert}_a(\tilde P)\big) ≤ 2^{100}`.*
   Proved: for configurations of `≤ 127` certificates in proper position (C3.2); for layer 1 of comb lines (C3.3);
   for independent non-alias bases (C3.5). Equivalent failure: a vertical component of `X_ℱ` with `|γ(ℱ)| > 2^{100}`.
3. **(IB″)** `⟨r⟩` (O026 §161(c)) — Step B over `𝔽_r`; untouched here.
4. **(★′)** `⟨r⟩` — C5; a computation (`≈ 2^{55}` nodes; variant C5.6(ii) at rank `82`).

**Next in this lane.** (i) Carriers with roots (`a = M + 1`): redo C3.4–C3.6 in the multiset form once Lane A fixes
it, so that the reduction covers the prize rung. (ii) The monodromy half: formulate "alias" for general lines as a
rank drop of a *set-only* matrix (the syzygy module of NS1001 §14(d) mod `𝔓` against over `K`), so that (K-a) becomes
(NA) for families. (iii) Look for a third filter on the one family where structure is maximal: alias bases are fibres
of one polynomial `F` on parts of cliques (`F(ωx) − F(x)`, a linear system in the coefficients of `F` with entries
`x'^ρ − x^ρ` of mass `2`) — the only place where an accident is a kernel vector of a matrix of *binomials*.

**Wanted from the other lanes.** *A:* for each `⟨0⟩` step in a proof of (Rank₂)/(Rank-core)/carriers-with-roots, the
level and the mass of the sums on which M1 or Kronecker is invoked (transfer is automatic iff the step is set-only,
C3.4; alias objects need mass `< 249.7` / `< 15.8`). *O:* the core criterion in terms of `𝐑_T` (needed to state (NA)
for cores rather than bases), and C6.2. *G:* whether (D′)/(Sym) can be stated as "a rich line lies in a smooth
parametrised family `𝒴` of lines" — by C3.2(iii)/C3.3 that form lifts.

**The prize is not proved.**

---

## C8. Insight and directions (round 2; opinion — `[D]`/`[C]` throughout, nothing here is proved unless marked `[P]`)

*Written at the orchestrator's request after reading note §207–§209. No new derivations; this is the arithmetic
specialist's reading of where the proof comes from and what the `r`-side really is. Kept apart from C1–C7.*

**C8.1 Is (K) "(Q) at another place of the coefficient ring"? Half right, and the wrong half matters `[D]`.**
The three places do order one object: for every certificate matrix,
> **`1 = \mathrm{rank}_π𝐑_T ≤ \mathrm{rank}_𝔓𝐑_T ≤ \mathrm{rank}_0𝐑_T`** `[P]` (semicontinuity; §209.2(c) for the left end).

`π` is the prime of *total collapse* (everything is a fold), the archimedean place sees the real form, and `𝔓` is
supposed to be a prime of **no collapse**. An alias (C3.4) is a partial `π`-like collapse at a prime that is not `2`.
That is the `r`-side analogue of "modulo `π` every certificate matrix has rank one", and it is worth stating because
it says what (K) is: **not an inverse theorem but a good-reduction statement.** By C3 the scheme `X_ℱ` depends on the
family `ℱ` alone; the attacker only chooses a point on it. So (K) is attacker-free:
> **(GR_r)** `[C]` — *the certificate scheme `⋃_ℱX_ℱ` over `ℤ[ζ]` has no vertical component at `𝔓` carrying more than
> `2^{100}` parameters.*

Where the framing of §207 misleads: (Q) at the place `𝔓` is **false as a structural statement** — over small split
primes coincidences that are not symmetries exist in bulk (C3.7), and over `𝔽_r` itself they exist too
(sums of `≤ 32` polygon points, C2; bases of high rank, C3.6). In characteristic `0` (Q) is proved by symmetries
(Galois twist, mirror, Kronecker); at a completely split prime those are exactly the symmetries that are
*invisible* (`D(𝔓) = 1`). What makes (K) true at `r` is not structure but **price**: an unstructured certificate costs
`a − 1 = 8192` conditions of `255` bits against `≈ 2^{20}` bits of entropy, and the only way to pay less is dependence
of the conditions, which in characteristic `0` is the fold and mod `𝔓` is the fold plus `𝔓`-torsion. There is no
`r`-adic clock either: `𝔓` is unramified, the polygon is `r`-adically rigid (Teichmüller), so "bit of precision `=`
level of the tower" has no `r`-side counterpart — the depth must be read off `\mathrm{rank}_𝔓𝐑_T` directly (it can be:
pull-back, contraction and padding are `⟨any⟩`, and cores stay cores, C3.4(c); **the two-variable (depth, rung)
picture is compatible with what I see mod `r`**; a characteristic-`0` core may become padded mod `r`, which moves it
to a higher rung with the *same* parameter and is harmless).

**C8.2 Why I believe (K), and where it could fail `[D]`.** Believe: `r` is related to the polygon only through being
split, which is the generic condition among admissible primes; the per-line first moments are `2^{−252}` and below at
every primitive period `M_1 ≥ 4`, and `2^{−3.5}` at `M_1 = 2`, where accidents *do* occur and add `O(1)` parameters
each. To move `a^*` the `r`-side would need `≈ 10\,C_1 ≈ 2^{126}` alias parameters on one line — a vertical component
of the size of the whole periodic family. The only primes known to produce collapse on that scale are `π` and primes
far below the budget. **I do not think `a^* = 8193` is in danger on the `r`-side.** If it is wrong, it is wrong where
§208.5 says: the constant of Step B (a symmetric superposition), in characteristic `0`. Two `r`-side remarks on that
constant: multiplicative coincidences in the cyclic group `𝔽_r^×` (the log-lattice of NS1001 §10 has ternary vectors
in abundance, `3^{256}/r`) only *merge* parameters — they help safety and are the attack's problem (★′); and the
prize maximises over `𝔽_r`-rational lines, while the characteristic-`0` extremal line may be defined over a field in
which `𝔓` has no degree-one prime, so `K_L(𝔽_r) ≤ K_L(ℂ)` is possible on the structured side. Neither threatens `8193`.
What I do think is in danger is not the truth of (K) but its **provability for a named prime**: see C8.4.

**C8.3 Which mechanism? `[D]`** *Hensel / verticality* is the right **language** — it shows (K) is attacker-free and
produces the exact hypothesis on `r` — but it is not a tool: rich families are excess intersections, and excess is
where Hensel is silent. *Norms* are the only **tool**, and they are saturated: they work at conductors `128` and
`256` and nowhere else (`r^{2/h} < 4` from conductor `512` on). *The `2^{32}`-adicity of `r − 1`, the pairing-friendly
form, CM:* I would **abandon** these. The explicit arithmetic of `r = x^4 − x^2 + 1` lives at level `2`: `[P]`
`i ≡ x − x^{-1} \pmod r` (from `x^2 + x^{-2} = 1`), `𝔓_2 = (x^2 − 1 − ix)`, and there the gate is attained exactly; the
horizon polygon of the prize is at levels `7–8`, where `r` is a generic split prime and no small-height description of
`ζ_8` and above exists (O026 §107(c), §161(f)). *Ideal-lattice structure:* `𝔓` is well-rounded and that is all;
"certify the absence of short vectors in a given ideal" is exactly the problem lattice cryptography assumes hard.
Also abandon: any symbolic attack on (★′) (C5).
 What a proof of (NA) would look like, honestly: **it is decided by the shape of the characteristic-`0` proof, not by
this lane.** Every `⟨0⟩` argument, read over `ℤ[ζ]`, produces an integer `𝒫_{\rm proof}` (the product of the norms of
the non-zero cyclotomic integers it declares non-zero), and it transfers to `𝔽_r` iff `r ∤ 𝒫_{\rm proof}`. A
field-free degree count (Theorem C, E_k) has `𝒫 = 1`. M1 on folded sums of mass below the gate has `𝒫` prime to `r`
by C1.2. A use of `ς_3`, Kronecker, the mirror or Lucas on an *unfolded* object produces no controllable `𝒫` at all.
So **the single most promising direction in this lane is a discipline on the other lanes' proofs rather than a
theorem of mine: degree counts and rotation counts above the horizon polygon; M1 only on short sums at conductors
`128`/`256`; then (K) is a corollary with a finite list of certificates at the horizon** (C3.6: (IB″), (★′), and the
horizon instances of (NA)). The obstruction to this programme is sharp: (Rank₂) is false over small fields (C3.7), so
its proof *must* contain a step that is not field-free, and its smallest instance `(M_1, e) = (4, 2)` lives at
conductor `512`, above the last effective gate. **So (NA₂) at `(4,2)` cannot be proved by gate-transfer even in
principle**; for the named prime it is a finite computation (polygon-only, of the order of O026 §161(e)'s `2^{47}`)
or a hypothesis.

**C8.4 What I think the programme is missing `[D]`.** (i) The four open statements are not of one kind. (★)/(F) and
Step B are theorems awaiting a mechanism; (★′) is a computation; **(K) above the horizon conductor is a hypothesis on
the prime awaiting a certificate, and for most of its strata no feasible certificate exists** — already for the
simplest line: O026 §125(f) shows that the coordinate line needs (TIV`^{(k)}`) at every level `k`, with margins
`2^{−104}` and beyond, "certifiable by no known method". Nor does "for almost all primes" rescue the upper strata:
there are more accident integers than primes (NS1001 §7(d)). The realistic end state is therefore: *a
characteristic-`0` theorem; its transfer for `p > P_0`; and for `𝔽_r` a theorem conditional on (GR_r), with (GR_r)
stratified by conductor, discharged symbolically at `128`/`256` below the gates, by finite certificates where
feasible, and recorded with its first-moment margin elsewhere.* The chain note should say this rather than list (K)
as the fourth of four like statements. (ii) Symmetry arguments applied to anything that depends on the line (rather
than to sets, pencils of locators, bases) create an `r`-side obligation that cannot be discharged; C3.4 transfers
set-only theorems for free, but only to non-alias objects, so each `⟨0⟩` step adds one (NA)-type clause to (GR_r).
§208.4(ii)'s hope that (Rank-core) is "a stability theorem around E_k" is, from here, the best news in the note — E_k
is field-free — but by C3.7 the stability version cannot be entirely field-free, and *which* step breaks is what
decides (K). (iii) The gauge step: if (D′) is reached through Galois or monodromy, (K-a) for general lines is an
independent inverse problem over `𝔽_r` with no tool in sight; if it is reached through the density route
(locator-spanning, O026 §147, characteristic `> D`, plus the rank-one lemma), it is `⟨any⟩` and (K) collapses to comb
lines, where C3.6 applies.

**C8.5 The one question, for Lane G.** *Is there a threshold `K_0 ≤ 2^{100}`, proved by the field-free density route
only (locator-spanning `+` rank-one lemma, no Galois, no conjugation, no monodromy over `ℂ`), such that over **every**
field containing `μ_n` a line with more than `K_0` parameters carried by cores of one octave has those cores
quadric-dense in a flat — hence is carrier `×` envelope on it?* If **yes**: (K) for general lines is a corollary,
(K-a) reduces to (NA) `+` (IB″) on comb lines, and this lane turns to writing (GR_r) stratum by stratum with its
certificates. If **no** (the gauge needs a characteristic-`0` symmetry): I would stop looking for a lifting theorem
for rich lines and recommend stating the final theorem conditionally on (GR_r). (The companion question to Lane A is
already in C7: the first step of a proof of (Rank₂) that fails over `𝔽_{7681}`, and the conductor and mass of the sums
it touches.)

**The prize is not proved.**

---

## C9. Field-tag audit of note §219–§224 (round 3; the lane owns the field tags of the chain)

*Audit only, no new derivations except where marked "new". Notation of §219: a base `T ⊂ μ_n`, `|T| = eM`, no full coset
of `μ_M`; `f = ∏_{x∈T}(w−x) = Σ_{ρ<M}w^ρF_ρ(w^M)`; `k = \mathrm{rank}\,𝐑_T`. Throughout, a **field tag** classifies the
base field `F` of the code and the polygon — `⟨any⟩` means "every field containing `μ_n`", which forces `\mathrm{char}\,F ∤ n`.*

### C9.1 The table

| statement | tag in the note | true tag | the step that forces it |
|---|---|---|---|
| §219.1 rank formula `k = \dim\mathrm{span}\{F_ρ\}`; `k=2 ⟺ \mathrm{span}\{F_ρ\}_{ρ≠0} = ⟨F⟩` | `⟨any⟩` | `⟨any⟩` `[P]` | linear algebra only; needs `n' > e` labels and `n` invertible — true at `r` |
| §219.1, `e=2`: **flat at a finite `V`, `c≠0` `⟹` rank two** | `⟨any⟩` | `⟨any⟩` `[P]` | `f = c + (w^M−V)h ⟹ (Y−V) ∣ F_ρ` for `ρ≠0`; `c=0` would put a full clique in `T` |
| §219.1, `e=2`: **rank two `⟹` flat at a finite `V`** | `⟨any⟩` | **`⟨0⟩`** | the exclusion of `F ≡ \text{const}`, i.e. "`e_j(T)=0` for `0<j<M ⟹ T` periodic" `=` Newton `+` **M3** `+` M2 — the Theorem-A step of C2. Newton is harmless (`j < M ≪ \lvert F\rvert`); **M3 is the `⟨0⟩`**. See C11 for the branch it leaves open |
| §219.2 `V(T^{-1}) = 1/V(T)`, `c(T^{-1}) = c/(εV^2)` | (not stated separately) | **`⟨any⟩` `[P]` (new)** | reversal `w^{2M}f(1/w) = ε\,V_{T^{-1}}(w)` — a formal identity, valid over every field |
| §219.2 `\lvert V\rvert = 1`, `c = \lvert c\rvert V\sqrtε` | `⟨0⟩` | `⟨0⟩`, and **no `𝔽_r` shadow** | *not* "CM structure" in any transferable sense: it is the identification `\overline{e_j(T)} = e_j(T^{-1})`, i.e. conjugation as a **field automorphism** of `ℚ(ζ_n)` acting on the polygon by inversion. Over `𝔽_r`, `D(𝔓) = 1`: the mirror moves `T` to *another set* (C2, Theorem D row), and `\lvert·\rvert` is archimedean, so the conclusion has no meaning mod `r` |
| §219.3 even-arc lemma; §220.1 arc law `Σ_sz^{δ(s)}Ψ_s = 0` | `⟨0⟩` | **proof `⟨0⟩`; statement set-only** | proof: `R(θ)` real, sign changes, `τ = \arg V` — archimedean. Statement: a condition on `T ⊂ ℤ/n` inside `𝔽_2[ℤ/M]`, with no base field in it |
| §219.4(iii) `T^g` is a rank-two base with `V^g = σ_g(V)` | implicit | `⟨0⟩` | `σ_g` a field automorphism of `ℚ(ζ_n)` — the M3 step again; `D(𝔓)=1` removes it |
| §220.4 / §221.2 carry `κ_g(s) = ⌊gs/n'⌋`, cocycle law | `⟨0⟩` (§220.4) | `⟨any⟩` (field-free: arithmetic of `ℤ/n` indices); the **system** inherits `⟨0⟩` from §219.4(iii) | `κ_g` is defined by index arithmetic alone |
| §221.1 chain-ring dictionary `v_u(1_A) ≥ M−2^t ⟺ A` is `⟨2^t⟩`-invariant | `⟨2⟩` | **not a field tag; set-only, `⟨any⟩`** | `𝔽_2[ℤ/M]` is an *auxiliary* ring recording parities of the exponent set; it is not the base field. The dictionary is unconditional and transfers verbatim to a base over `𝔽_r` — **without** C3.4 and without non-aliasness, because it never mentions rank |
| §221.3 Smith/Fitting minor reduction | (`⟨2⟩` by inheritance) | `⟨any⟩` as linear algebra over the chain ring; **the input data is `⟨0⟩`** | the entries `z^{c_g(s)}`, `c_g(s) = g'(κ_g(s)+δ_g(gs))`, need `δ_g` — which side of the **conjugate flat point** the label falls on: archimedean, and it exists only because §219.4(iii) makes `T^g` flat |
| §222.1 Theorem `R^{rel}` | `⟨any⟩` | `⟨any⟩` `[P]` confirmed `=` *any field containing `μ_n`*, hence `\mathrm{char} ≠ 2` | the degree count is characteristic-free: `[x^{2m}]` of `A(ωx)B(x)−A(x)B(ωx)` cancels and `x ∣ \mathrm{Num}`, so `≤ 2m−2` non-trivial roots per `ω`, against `p\,m(m−1)` ordered pairs, and `pm > 2(M−1) ⟸ p ≥ 2k`. **In characteristic `2` it is vacuous, not false** (`μ_{2^k} = 1`; there is no polygon). At `r`: fibre points stay distinct (`𝔓` unramified, differences of distinct roots of unity have `2`-power norm) and `r ∤ n` forbids an inseparable `ψ`, so `⟨any⟩` is safe |
| §224.1 `e_j\bar e_j = e_{M−j}\bar e_{M−j}` | `⟨0⟩` | **`⟨any⟩` `[P]` — mis-tagged** | one line (C9.4): separability `e_{M+j}=Ce_j` (`⟨any⟩`, `=` rank two) `+` the mirror law `e_{t−j} = ε\,e_j(T^{-1})` (`⟨any⟩`, formal). The archimedean detour (`\lvertσ(κ)\rvert = 1` at every place `+` CM) is not needed |
| §224.2 combinatorial form `A_j(a)−A_j(a+n/2) = A_{M−j}(a)−A_{M−j}(a+n/2)` | `⟨0⟩` | `⟨0⟩` `[P]` | the **`ℤ`-basis** of `ℤ[ζ_n]` — M1 — to read the identity coefficientwise. This is where *all* of §224's content sits |
| §224.3 "far from Sidon"; §224.4 the smallest case | `⟨0⟩` | `⟨0⟩` `[P]` | §224.2, plus for §224.4 the anti-periodicity input `p_a ≤ 1` (Lane A A7.2, itself `⟨0⟩`) |

### C9.2 `V` is field-free `[P]` `⟨any⟩` (new)
With `f = Σ_i(−1)^ie_iw^{eM−i}` and `M` even, `F_ρ(Y) = (−1)^ρΣ_{j=1}^{e}e_{jM−ρ}Y^{e−j}` for `ρ ≠ 0`. So for `e = 2`
rank two is exactly **separability** `e_{M+j} = C\,e_j` (`0<j<M`, `C := β/α` in `F = αY+β`), and the flat point is
> **`V = −C = −e_{M+j}/e_j`** for any `j` with `e_j ≠ 0`.

The *virtual clique* of §219 is therefore a ratio of records, defined over every field. §219.2's content is exactly
`\lvert C\rvert = 1`, an archimedean statement with no `𝔽_r` meaning; its field-free residue is §224.1 (C9.4).
*Corollary:* `\deg F_ρ = e−1 ⟺ e_{M−ρ} ≠ 0`, so "`V = ∞`" is a **degree drop of the fast polyphase blocks** — C11.

### C9.3 The third branch mod `r` `[P]`/`[D]`
`F ≡ \text{const}` (`α = 0`) `⟺ e_j(T) = 0` for `0 < j < M` `⟺` "`V = ∞`". In characteristic `0` this forces `T` periodic
(Newton + M3 + M2) and is excluded for a base. Over `𝔽_r` it survives; C11 identifies it in the corpus and gives its gate.
Two precisions: (i) it does **not** affect the *transfer* of (Rank₂) — a non-alias base lifts and the characteristic-`0`
theorem applies to the lift (C10.1); it affects only a **direct** `𝔽_r` proof through the flatness dictionary of §219–§221,
which must close it separately; (ii) a non-alias base can nevertheless have `V ≡ ∞ \bmod 𝔓` (it needs only `α ∈ 𝔓`, not a
rank drop), so "non-alias" does not by itself supply a finite flat point mod `r`.

### C9.4 §224.1 is formal `[P]` `⟨any⟩`
`e_j\,e_j(T^{-1}) = ε^{-1}e_je_{2M−j} = ε^{-1}e_j\,C\,e_{M−j}`, which is symmetric under `j ↔ M−j`. ∎
(Used: `e_{t−j}(T) = e_t(T)\,e_j(T^{-1})`, valid over any field; and `e_{M+j} = Ce_j`, which *is* rank two.)
**Consequence:** §224.1 holds over `𝔽_r` for **every** rank-`≤2` base, alias or not — and, being formal, it says nothing
there. All of §224's arithmetic is the passage to subset-sum counts (§224.2), i.e. M1. The note's derivation through
`\lvertσ(κ)\rvert = 1` proves a formally true identity by an archimedean detour.

### C9.5 What survives mod `r` — the set-only transfer `[P]`
C3.4 applies verbatim to §219.2–§221.3 and §224.2–4: they are statements about the **single set** `T` (its records and
its exponents), so for every **non-alias** rank-two base over `𝔽_r`, `T` is a characteristic-`0` rank-two base and every
one of them holds for it, with no lifting of the line. In particular:
> **(Arc-`𝔽_r`) `[P]`** — *every non-alias rank-two base over `𝔽_r` admits a cyclic interval `I ⊂ ℤ/n'` of labels with
> `Σ_{s∈I}Ψ_s = z\,Σ_{s∉I}Ψ_s` in `𝔽_2[ℤ/M]`*, and the same for every conjugate `T^g` with the carry twist of §221.2.

The `δ`/`τ` data comes from the lift and has no mod-`r` definition; what transfers is the *existence* of the interval.
`\lvert V\rvert = 1` transfers to nothing (no archimedean place at `𝔓`). §221.1 transfers unconditionally.

### C9.6 The one gate computation `[D]`
Could §224.2 be had over `𝔽_r` directly, by M1 below the gate? The element is `X := e_j\bar e_j − e_{M−j}\bar e_{M−j}`,
a signed multiset of `2\binom{eM}{j}^2` polygon points; its folded mass is `Σ_a(ΔA_j(a))^2`, which is below the gate
`\lvert F\rvert^{2/h}` only when the subset-sum autocorrelations are spread — and §224.3's whole content is that they
are **not**. **So the gate route to §224 over `𝔽_r` is empty in both directions**, confirming C8.3.

### C9.7 Verdict on the route `[D]`
§219–§224 is a characteristic-`0` route. Its `𝔽_r` value is entirely through C3.4 (non-alias objects, free) and it adds
**nothing** on the alias side: the one statement of the route that is `⟨any⟩` and therefore bites on alias bases
(§224.1) is formal. Of the `⟨0⟩` steps exactly three are load-bearing: **M3** (§219.1 converse, §219.4(iii), hence the
whole Galois system of §220.4/§221.3), **conjugation as a field automorphism** (§219.2), and **the `ℤ`-basis / M1**
(§224.2). The first two produce no controllable `𝒫_{\rm proof}` (C8.3); the third does, but not at the conductors and
masses that occur here.

---

## C10. (GR_r) and (K-a), sharpest current form

**C10.1 (GR_r), stratified `[C]` `⟨r⟩`.** *For the certificate scheme `X_ℱ ⊂ \mathrm{Gr}(2,N)_{ℤ[ζ_n]}` of C3
(attacker-free: it depends on the family `ℱ` alone, the attacker only picks a point of it), no vertical component at
`𝔓 ∣ r` carries more than `B` parameters `γ`* (`B` the soundness budget, `B = ε\lvert F\rvert` at the prize). By C3.6,
on comb lines with monomial carrier at full window it is the conjunction of three strata, by conductor:
1. **(NA)** — the alias cores of one `𝔽_r` comb line carry `≤ B` parameters; first case **(NA₂)** at `(M_1,e) = (4,2)`.
   Its deepest sub-stratum is the **window stratum** of C11 (not a fourth clause: a proper part of this one).
2. **(IB″)** (O026 §161(b)–(c)) — the attacker-free incidence count, the `M_1 = 2` residue.
3. **(★′)** — the attack half only; running, not to be touched.
Discharge: symbolically below the gates `\lvert F\rvert^{2\lvert J\rvert/h}` (C1.2, C1.3, C11.4); by a finite polygon-only
certificate where feasible; **recorded with its first-moment margin above the last effective conductor**, where no
filter exists (C4.3, C9.6).

**C10.2 (K-a), Schubert form `[C]` `⟨r⟩`.** *For every `2`-plane `P ⊂ 𝔽_r^N` there is a discrete valuation ring `𝒪'` of
characteristic `0`, finite over `ℤ_r`, and a lift `\tilde P ∈ X(𝒪')` with
`\#γ\big(\mathrm{Cert}_a(P) ∖ \mathrm{Cert}_a(\tilde P)\big) ≤ B`.* Proved: for `\lvertℱ\rvert(a−1) ≤ 2(N−2)`
certificates in proper position (C3.2(ii)); for layer 1 of comb lines, along every lift (C3.3); for independent
non-alias bases with `Σ(k_i−1) ≤ 2(ρ+1)` (C3.5). **Sharpened this round:** for a *single* object (K-a) is not needed at
all — C3.4 transfers every set-only characteristic-`0` theorem to every non-alias base or core with no lift of the line,
and C9 shows §219.2–§221.3 and §224.2–4 are all set-only. What is left of (K-a) is exactly (i) alias objects and (ii) the
*joint* position of many certificates; equivalent failure: a vertical component of `X_ℱ` with `\lvertγ(ℱ)\rvert > B`.

**C10.3 (Rank₂) over `𝔽_r`, precisely `[P]`.** *`(Rank₂)⟨0⟩` `+` `(NA₂)` `⟹` `(Rank₂)` over `𝔽_r`*, and nothing further
is needed: a rank-two base over `𝔽_r` is either an alias (excluded by (NA₂)) or not (then it is a characteristic-`0`
rank-two base by C3.4, excluded by `(Rank₂)⟨0⟩`). The `V = ∞` branch of C9.3 is a sub-case of the first alternative,
not a third one.

---

## C11. The window stratum: `V = ∞` is the failure of shell closure at `𝔓` — corpus identification, the gate, and where it sits

*Symbolic; nothing computed or enumerated. Everything parametric: `F` a field with `μ_n ⊂ F`, `\lvert F\rvert = q` a
prime with `q ≡ 1 \pmod n`, `𝔓` the prime of `ℤ[ζ_n]` with `ζ ↦ g` (`D(𝔓) = 1`), `n = Mn'`, `M = 2^m` the period,
`n'` the number of labels, `h_v = 2^{v−1}` the degree of `ℤ[ζ_{2^v}]`, `t = \lvert T\rvert`, `B` the budget. The prize
numbers appear only in C11.7.*

### C11.1 The object `[P]`
> **Window-degenerate.** `T ⊂ μ_n` with `\lvert T\rvert = t` is *window-degenerate at period `M`* if `e_j(T) = 0` in `F`
> for every `0 < j < M`.

Five equivalent readings, all `⟨any⟩` for `\mathrm{char}\,F > M` (Newton is invertible on the window):
*(a) records:* the first record block vanishes; *(b) power sums:* `p_j(T) = 0` for `0<j<M`; *(c) Fourier:* `\widehat{1_T}`
vanishes on the `M−1` consecutive frequencies `[1, M−1]`, i.e. `1_T` is a word of the BCH/RS code of designed distance
`M`; *(d) polyphase (C9.2):* every fast block `F_ρ` (`ρ ≠ 0`) has degree `≤ e−2`, i.e. **the leading coefficients of the
fast blocks all vanish**; *(e) flatness (§219):* the virtual clique escapes — `V = ∞`.
Over `\barℚ` a window-degenerate set is a union of cosets of `μ_M` (NS1003 §65(ii), the sharp form of M3+M2). Over `𝔽_r`
it need not be, and that failure is the stratum.

### C11.2 Fold test, first pass (through the fold): the object is banked `[P]`
Read in row space, at conductor `n` instead of period `M`, the stratum is **exactly NS1003 §65(c)**: *"shell closure is
Galois; over `𝔽_p` the correct statement is `\hat f(i) ≡ 0 \bmod 𝔭 ⟹ \hat f(bi) ≡ 0 \bmod σ_b^{-1}𝔭` — a different prime;
the accidental pierced sets are exactly the failures of shell closure modulo one prime."* NS1003 §66(ii) makes the loss
exact: with `e(p) := \min\{e : 1 + 2^eℤ/n ⊆ ⟨p⟩\}`, a window of length `a` closes only the shells `2^{s+e(p)} ≤ a`. **At a
completely split prime `⟨q⟩ = \{1\}` in `(ℤ/n)^×`, so `e(q) = m` and §66(ii) closes no shell at all** — the theorem is
vacuous precisely at the prize's prime. §65(c) even names the family: *"their count is the number of ternary vectors in
the odd-window ideal of `ℤ[ζ_n]` — the family `𝓛(n,a)` with `a/n` fixed by the rung, of which `(C𝔭)` is the member at the
horizon conductor — with the same energy floor `q^{2a/n}` at every level and no known route above dimension `h`."*
> **So the `V = ∞` branch is not a new stratum. It is the corpus's oldest `⟨r⟩` residue — `𝓛(n,a)` / `(C𝔭)` — seen in
> position space instead of row space.** *(This corrects my own round-2 wording: I called it "invisible before". It was
> visible, under another name; C6.3 of this file already discussed `(C𝔭)`.)* What C9.2 adds is only the dictionary line
> `V = ∞ ⟺` shell-closure failure `⟺` fast-block degree drop.

### C11.3 Fold test, second pass (the archimedean face) `[P]`/`[D]`
At infinity, by NS1003 §48(a) the locator of a fold-injective `T` is `c\,e^{ikφ/2}Φ(φ)`, `Φ = ∏_t\sin\frac{φ−θ_t}2` real,
with **`e_{k−j}(T) = ±c\,\widehatΦ(j − k/2)`**. A window of vanishing records is therefore a **lacuna in the spectrum of
`Φ`** — and NS1003 §48 states the core problem as *"an extremal sine product with dyadic, antipodal-free zeros has full
Fourier support"*, §49 as *"the spectrum is a bell, `\mathrm{mean}\lvert e_j\rvert^2 ≈ \binom tj`, and a lacuna would be
a hole in its middle"*. So the window stratum is the `𝔓`-shadow of NS1003's own core problem, at the other place. Both
passes hit: **nothing in C11 is new as an object**; what is new is C11.4.

### C11.4 The window gate `[P]` `⟨r⟩` (parametric)
> **Theorem.** Let `T ⊂ μ_n` be window-degenerate at period `M = 2^m`, `n = Mn'`, `\lvert T\rvert = t`. Put
> `w := \max_{0≤a<m}\max_{C}\lvert T ∩ C\rvert`, the maximum over cosets `C` of `μ_{2^{a+1}}` (so `w = 1` iff `T` is
> pair-free, `w ≤ M/2` for a base). If
> > **`w\,t < q^{2/n'}`** — equivalently **`n'\big(\log_2w + \log_2t\big) < 2\log_2q`** —
> then `T` is a union of cosets of `μ_M`. Hence **no window-degenerate base exists over `F` below that threshold.**

*Proof.* Let `\tilde T` be the Teichmüller lift and `α_a := p_{2^a}(\tilde T) = Σ_{x∈\tilde T}x^{2^a} ∈ ℤ[ζ_{n/2^a}]`,
`0 ≤ a < m`. For odd `b` with `2^ab < M`, `ς_b(α_a) = p_{2^ab}(\tilde T) ∈ 𝔓`, so `α_a` lies in the intersection of the
`\lvert J_a\rvert = M/2^{a+1}` distinct primes `ς_b^{-1}𝔓` (distinct because `D(𝔓)=1`). The ring `ℤ[ζ_{n/2^a}]` has
degree `h_a = n/2^{a+1}`, so by the multi-prime gate C1.3 either `α_a = 0` or
> `μ(α_a) ≥ q^{2\lvert J_a\rvert/h_a} = q^{2M/n} = q^{2/n'}` — **the same floor at every level `a`**
(this is §65(c)'s "`q^{2a/n}` at every level", with the exact count `\lvert J_a\rvert = M/2^{a+1}` in place of the
continuous `a/2`). For the mass: the multiplicity of a value in the multiset `\{x^{2^a}\}` is `\lvert T ∩ C\rvert` for a
coset `C` of `μ_{2^a}`, and folding `ζ^b ↦ ±ζ^{b \bmod h_a}` pairs a value with its antipode, so every coefficient
satisfies `\lvert c_i\rvert ≤ w` while `Σ_i\lvert c_i\rvert ≤ t`; hence `μ(α_a) = Σ_ic_i^2 ≤ w\,t`. Under the hypothesis
`α_a = 0` for every `a`, so by Galois `p_j(\tilde T) = 0` for every `j` with `M ∤ j`, and M2 (Fourier inversion) makes
`\tilde T` — hence `T` — a union of cosets of `μ_M`. ∎

*Two remarks.* (i) The gate is governed by `n'` alone, not by `M`: **the quotient polygon is what prices this stratum**,
in agreement with §216's reading that `n'` carries the information. (ii) `w > 1` is not an obstruction when `T = −T`:
then `T = S ⊔ (−S)` with `S` pair-free, `p_j(T) = 0` for odd `j` identically and `p_{2i}(T) = 2p_i(S^2)`, so the instance
descends to `(n, M, t) ↦ (n/2, M/2, t/2)` **with `n'` and therefore the floor unchanged** and the mass halved. The
descent terminates at a pair-free instance, where `w = 1` and the condition is `t < q^{2/n'}`.

### C11.5 Expected size `[D]` (first moment, not a bound)
Candidates: `\binom{n}{t}` sets, `M−1` conditions each of probability `q^{-1}`, so
> **`E_{\rm window}(M,e,n') = \binom{Mn'}{eM}\,q^{-(M−1)} = 2^{\,Mn'H(e/n')\;−\;(M−1)\log_2q}`**,

against C3.6's rank-two alias locus `2^{\,Mn'H(e/n') − (M−2)\log_2q}`: the window stratum is **one factor of `q` rarer**
than the alias stratum that contains it — as it must be, since for `e = 2` "first row zero" is `M−1` conditions inside
"rank `≤ 1`"'s `M−2`. Per line, one further factor `q` in each (C3.6's `k−1` incidence conditions apply to both).

### C11.6 Where it sits in (GR_r) `[D]`
Not a fourth stratum beside (NA), (IB″), (★′): a **proper sub-stratum of (NA)**, of codimension one more, distinguished
by two properties. *(a) It is the only part of (NA) with a gate*, because it is a condition on the **first** record block
— short sums of mass `≤ wt` (C4.1's "short" column) — whereas the rest of the alias locus is a rank condition on the
full block matrix, long at every conductor. *(b) It is the part that a direct `𝔽_r` proof through the flatness
dictionary must close separately* (C9.3), since rank two does not imply a finite flat point mod `𝔓`. Its role in
(GR_r) is therefore not to add a clause but to **carve a provable piece off (NA)**: the instances with `wt < q^{2/n'}`
leave the hypothesis and become theorems.

### C11.7 Instantiation at the prize parameters `[P]` (the only section with numbers)
`q = r`, `\log_2q = 254.857` (C1.1); horizon polygon `n' = 128`; the first (Rank₂) instance `(M,e) = (4,2)`, so `n = 512`,
`t = 8`. Floor `q^{2/n'} = r^{1/64} = 2^{3.982} = 15.80` — *the same constant as C1.2's `256`-gon gate `G_8`, because
`n' = h_8`.* Levels: `a = 0` has `\lvert J_0\rvert = 2` (`j = 1, 3`) and mass `≤ t = 8 < 15.80`; `a = 1` has
`\lvert J_1\rvert = 1` (`j = 2`) and mass `≤ t + 2p_a` (`p_a` antipodal pairs), which is `≤ 14 < 15.80` for `p_a ≤ 3`,
while `p_a = 4` means `T = −T` and the descent of C11.4(ii) applies. So:
> **`[P]` `⟨r⟩`: the window stratum is empty at `(M,e) = (4,2)` on the prize's horizon polygon** — the `V = ∞` branch
> of (NA₂) is closed, unconditionally and symbolically.

Reach, parametrically: pair-free instances close whenever `t < 15.80`, i.e. `t ≤ 15` — that is `(M,e) = (4,2)` and
`(4,3)` and nothing beyond; `(8,2)` has `t = 16` and sits exactly at the wall. (For comparison, the first moment at
`(4,2)` is `2^{56.7 − 3·254.857} = 2^{−708}`, against `2^{−453}` for the alias locus containing it — the ratio `q`
of C11.5.) The remaining window instances, `t ≥ 16`, are `𝓛(n,a)` above dimension `h` — where NS1003 §65(c) records
"no known route" and `(C𝔭)` is infeasible (C6.3). **This is the whole symbolic yield of the stratum, and it is small.**

### C11.8 Proposed change of direction `[D]`
The fold test demoted my own proposal, and the one new thing it left — C11.4 — is a function of `(w, t, n', q)` only.
I therefore propose replacing "find more strata" with: **a parametric audit of which (NA)-instances the banked energy
floor `q^{2\lvert J\rvert/h}` reaches**, indexed by (conductor, window length, mass of the sum the condition is built
from). C4.1's short/long classification is that audit's first column; C11.4 is its first entry; the frontier is one
inequality, `\text{mass} < q^{2\lvert J\rvert/h}`, and everything on the wrong side of it is hypothesis, not theorem.
That tells the other lanes exactly what to aim for — *conditions on the first record block, at the lowest conductor* —
and it tells the chain note exactly which (GR_r) strata can ever be discharged.

**The prize is not proved.**
