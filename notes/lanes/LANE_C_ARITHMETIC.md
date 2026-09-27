# LANE C — lattice / curve arithmetic over `𝔽_r`: (K), (K-a), (★′), transfer of the `⟨any⟩` theorems

*Lane file (see `notes/lanes/README.md`). Symbolic only: nothing was computed, enumerated or reduced; the numbers
below are hand evaluations of closed forms and are shown. Tags `[P] [T] [M] [C] [D] [X]`, field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`.
"The note" `=` `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`, "chain note" `=` `notes/THE_PROOF_CHAIN_20260920.md`,
"O026" `=` `notes/PRIZE_PROOF_O026_20260902.md`, "NS1001" `=` `notes/PRIZE_PROOF_NS1001_20260906.md`.*

**The prize is not proved.** Open in this lane: **(K)**, its sub-goal **(K-a)**, and **(★′)**.

---

## State of the lane (kept current; last update: round 3 — C9–C13: the field-tag audit of §219–§224, the window stratum, the floor audit, and Lane G's layer-2 residue priced)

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
  sum is *short* — **the window gate `w\,t < q^{2/n'}`**, `w_a` the coset concentration over `μ_{2^a}` (`w_0 = 1`,
  `w ≤ M/2`), which closes `(M,e) = (4,2)` outright. *`(4,3)` was claimed and is `[X]` retracted — see C11.9.*
- **The floor audit (C12, round 3)** `[P]`/`[D]`: one criterion, `h\log_2μ < 2\lvert J\rvert\log_2q`; three free moves
  (Newton, the fold `p_{2^a}(T) = e_1(2^aT)` = NS1003 §32(c), Galois = §65(i)); eight instances priced. **The wall is
  degree, not size**: the floor reaches exactly the conditions linear in the point multiset, because only those descend
  the fold tower. Mass wall `= q^{2/n'}`, and since `n' ≈ \log_2B` it is a **constant in the field** — no prime and no
  field size moves the `r`-side gate. Second shape named: **(F_a)**, one condition at `2^a`-fold depth. (Step B-2) is
  out of reach in its incidence readings and free in its layer-1 reading (C12.5).
- **Lane G's layer-2 residue O026 §170(C) priced (C13, round 3)** `[P]`: the twelve-term determinant is a *linear*
  functional on twelve polygon points, so it is of the one shape the floor decides. **At conductor `2n'` it is in reach
  by `15.80/12 = 1.32×`** (parametric frontier `n' < 2\log_2q/\log_212 = 142.2`; the prize sits at `128`); at conductor
  `n` it is out by `12×`. Residue **(C-res)**: no two equal-sign merges among the twelve monomials — linear algebra
  over `ℤ/2n'`, Lane G's to discharge. General cut: **a vanishing sum of `≤ \lfloor q^{2/n'}\rfloor` terms at the
  quotient conductor is decided; more is not** (`15` at the prize).
- **Depth on (Rank-core) step 5 (C14, round 3)** `[P]`: **depth is not parity** — it is a set-level invariance whose
  exponent form is *full-modulus* relations `b_{σ(i)} − b_i ≡ 2^jn' \bmod n`. **But it is blind to the labels**: every
  depth statement is a function of the position data alone, so it carries `≤ \lvert T\rvert\log_2M` bits ever.
  ⟦prize⟧ `16` bits against the `45` a five-parameter family needs — **depth alone cannot close step 5**, deficit `29`
  bits, all label information. Corollary: **the carry cocycle is the unique channel to the labels**, so step (E) of
  §221.5 is not a technicality but the whole of step 5. `𝔽_r`: mechanism `⟨any⟩`, input `⟨0⟩` — transfers free by
  C3.4, leaves (NA₂) untouched.
- **Answer to Lane A on the carry (C15, round 3)** `[P]`: **no** — `κ_g` is `ℤ/M`-valued, so `t ≤ \log_2M`, bounded by
  the **period**, not the conductor; A's accounting stands. But the carry is **not** modulus `2` either: it is the
  third tier (weight `\log_2M`, and the only sub-record mechanism that sees the labels), and its conditions
  *accumulate* — **one full-strength relation `=` `\log_2n/\log_2M` independent carry conditions** (⟦prize⟧ `4.5`).
  **I agree the depth law is the conclusion restated and supplies `0` as an input to (Rank-core)** — but §221.1's
  dictionary is `⟨any⟩` and unconditional, so it stays in the **(K)** column.
- **(Rank-core) ↔ (K), the map (C16, round 3)** `[P]`/`[D]`/`[S]`: the residue of (Rank-core)`⟨0⟩` over `𝔽_r` is the
  **alias cores**, graded by `(M,e,k)` and blind to `μ, p`; their relations are `k×k` minors `=` **products of `k`
  records**, length `L_k = k!\prod\binom t{j_i} ≥ (eM)^2`, exponential in the core size against a constant wall —
  **permanently out of reach**; ⟦prize⟧ the shortest is `1792` terms, out by `451×`. The only exception is the
  **linear** window sub-stratum (C11), closed at `(4,2)`. Negative: over `𝔽_r` **the fold survives as a symmetry, the
  twist does not** — no residual rigidity, only the group law, degree, and a constant threshold. Literature `[S]`:
  **(K) is a uniform effective Tate–Voloch statement for `𝔾_m^N`** (Tate–Voloch for tori; Scanlon for semi-abelian
  over `\barℚ_p`); qualitative version a theorem, uniform effective version at a named prime open.
- **Floor normalisation adjudicated; (GR_r) reformulated (C17, round 3)** `[P]`/`[D]`: **`h` always means the DEGREE
  `φ(N) = N/2`, never the conductor `N`** — so `q^{2\lvert J\rvert/h} = q^{4\lvert J\rvert/N}`, and C13.2 stands as
  written. One conductor down the floor is **squared** (`\lvert J\rvert = 1` fixed while `h` halves — C12's (F_a)
  shape, which Lane G found independently); ⟦prize⟧ `15.80 → 249.74`, and G's masses clear by `12.5×`, `13.9×`,
  `3.5×` (`≥ 6.9×` with the tightened cap `μ ≤ 3·12 = 36`). **So (Inv) closes — the first closed instance of (K)**,
  though not (K). **(GR_r) reformulated** after Lane I: *the Bad scheme is finite **and flat** over the line space at
  `𝔓`* — flatness is the real content (C3.0 says reduction only adds certificates), and the budget is then **derived**
  as the characteristic-`0` census, merging (GR_r)'s threshold with Step B's constant and retiring the `2^{100}`.
- **Deconvolution mod `r` (C18, round 3)** `[P]`/`[D]`: the degree-only half is classical and free — **Padé
  uniqueness** `Λ_1Ω_2 = Λ_2Ω_1`, `⟨any⟩`, and it **is** §206.5's core/padding dichotomy. It gives minimality, not
  periodicity; the missing step is the ruler, and the `⟨any⟩` substitute is a **fibre count** (Thm E_k, `R^{rel}`):
  aim at *"gap `+` `p ≥ 2k` full fibres `⟹` periodic"*. The gap conditions themselves are **line-dependent — they have
  no mass at all**, so the gate has nothing to weigh; their differences are short only in the termwise case that
  already escapes. And **(GR_r) `⟹` the deconvolution bound** (finite flatness absorbs pointwise failures by Bézout),
  so the two do not collapse — **the weaker one drops**. One obligation, not two.
- **(Fib) proved, and NS1002 §27 field-tested (C19, round 3)** `[P]`/`[X]`: **(Fib) is `⟨any⟩`** — the last step closes
  by iterating `R^{rel}` on the quotient (`d ∣ m`; `ψ = χ(x^d)` by the Lüroth degree count; `k` is preserved so
  `p ≥ 2k` survives; induct on `m`). **But the gap is inert in it** `[X]` — `R^{rel}` needs only the fibres, so the
  content is deriving the fibre hypothesis from the gap: *gap `→` Padé `→` rank `k` `→` pencil `→` NS1001 §15(b)
  `→ R^{rel}`*, all `⟨any⟩` **except NS1001 §15(b), whose tag is now load-bearing and unverified**. O026 §138(c) is
  the **equality case**, not a counterexample: the conclusion is **`μ_{M/k}`-periodic**, and at `k = 2` that is a
  half-coset union exactly. **NS1002 §27:** the split, the conductor halving and the accumulation are all `⟨any⟩` —
  **the machine transfers, the base does not** (O026 §99 `=` NS1003 §32's Galois energy, `⟨0⟩`). And the base is
  where my gate lives: the descent halves the mass while squaring the floor, so **the mass gate replaces §99 as the
  base over `𝔽_r`** once `\frac{n}{2^{j+1}}\log_2\frac{\lvert S\rvert}{2^j} < 2\log_2q`.
- **Gate vs Halász (C20, round 3)** `[P]`/`[D]`: **not two factors of one product formula — two instances of one
  method** (a `2k`-th moment over a dual group `=` an additive-energy count) at two different dual groups. The shared
  object is the **energy identity**, and **NS1003 §32(a) is the multiplicative-side Halász input** — the corpus has
  held both halves since July. Gate `=` **pointwise, consumes integrality**; Halász `=` **aggregate, consumes none**.
  (a) Halász is **already an `𝔽_p` theorem**, its only input `⟨any⟩` (char `> w`) and Lean-checked — but it cannot
  replace §99 (pointwise); it replaces those *uses* of §99 that are censuses. (b) The decoupling is already done
  (tilting, Lean-checked): cost `(s+1)`, needs `m ≳ 4\ln s`. (c) **Inside sweep #10's wall**, because our atoms
  `u_x + γw_x` are **line-dependent** — the same wall as C18.3 in Fourier language: *no energy bound, just as no
  height*.
- **(E-inv) refuted; the weighted energy stated correctly (C21, round 3)** `[P]`/`[X]`/`[C]`: **(E-inv) as proposed is
  false** `[X]` — `T = μ_M ∪ R` with `\lvert R\rvert = (K^{1/3}−1)M` has `E ≥ \lvert T\rvert^3/K` and a *constant
  fraction* exceptional set; the correct form is the large-piece one (BSG `+` **Green–Ruzsa** `[S]`), whose conclusion
  the chain collapses (A23: a GAP's span is one `μ_{2^j}`) but whose proof it does not shorten. **Exemption, exactly:**
  `E(T) ≤ \lvert T\rvert^3` with equality iff `T` is a coset of `μ_{\lvert T\rvert}`; **fold identity `E(T) = M^3E(C)`**
  so the energy ratio is a quotient invariant; **maximal excess over annealed `= [μ_n:μ_{\lvert T\rvert}]`** — the
  number a corrected diagonal-exactness must subtract. **(c) The census's atoms are `V_x = c_x v(x)` on the moment
  curve — a *weighted* energy `R^{(c)}_w`. The weights absorb for free by Vandermonde on `k ≤ w` distinct nodes, and
  never beyond**: at `k = w+1` a line with `c = \ker(\text{Vandermonde})` manufactures the relation. **So the missing
  input is a node-count (degree) hypothesis, not a weight or height one — and the lane already owns three (spread,
  `μ+k ≤ p`, E_k).**
- **(WE) made precise and tested (C22, round 14)** `[P]`/`[X]`/`[C]`: literal (WE) is **false** for a hostile line at one
  `γ` (a word is free on all `n` nodes; `⌊n/(w+1)⌋` disjoint manufactured relations) **and that is harmless** — what
  Halász consumes is a **count**, (WE-count): non-diagonal relation tuples `≤ C_w n^w`. Proved `⟨any⟩`: a relation on `Y`
  is membership of the twisted pencil `D_η(u+γd)\rvert_Y` in the short code `RS_{k−w}(Y)`, so it holds at `0`, `1` or all
  `γ` (**all** `⟺` carrier`×`envelope on `Y`); by Prony the last `⌊w/2⌋` nodes are determined whatever the weights, so
  relations on `k ≤ ⌊3w/2⌋` nodes never hurt and `R^{(c)}_w ≤ \text{diag} + C_wn^{⌈3w/2⌉}`; the dangerous range is
  `3w/2 < k ≤ 2w`. Proved `⟨0⟩`: weights in a field linearly disjoint from `ℚ(ζ_n)` (incl. monomial carriers, any
  window shift) carry only coset pairs of `μ_{2^{⌊\log_2w⌋}}`; **overlapping relations eliminate the line weights** and
  leave cross-ratios of nodes, which *do* have a `(1−ζ)`-adic valuation — rational `⟹ ∈ \{−1,2,½\}`, so for `w ≥ 3` no
  two threshold relations share `w` nodes. **None of §205.3, §212.4, E_k implies (WE): all three are the absorption
  side (lower bounds on node count); E_k is the overlap-rigidity template in block form.** The 'two places' reading is
  banked (NS1003 §99(c),(e), §47; O026 §100(b); ROUND348/170) and needs the **third** place — the odd part `m` is (E4)/(K).
- **Squeezed-window toy experiment (C23, round 15)** `[T]`/`[M]`: harness `experiments/ns1011_squeezed_window.py`. Toy
  `K_L ≤ 2.19` in every family covered (`1.238`, `2.19`, `1.253` at `(16,8,3)`, `(32,16,5)`, `(32,16,3)`) — **no pivot
  trigger at slack `13.28`**; layer 1 is `[\binom{n'}{k'−1} − \binom{n'−ρ}{k'−1}]/C_1`, twists add a stable `≈ 0.25\,C_1` and are
  paid for by merges. Prime dependence: short-sum accidents (mass `4, 6`) are switched off exactly by the floor
  `q^{4/c}`; pencil accidents are far above the floor and follow a **folded codimension-one law `≈ X/q`**; merges at
  small `q` lower the count. A maximum over named families only, `n ≤ 32`.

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

### C11.3 Fold test, second pass (the archimedean face) `[P]`/`[D]` `⟨0⟩`
At infinity, by NS1003 §48(a) the locator of a fold-injective `T` is `c\,e^{ikφ/2}Φ(φ)`, `Φ = ∏_t\sin\frac{φ−θ_t}2` real,
with **`e_{k−j}(T) = ±c\,\widehatΦ(j − k/2)`**. A window of vanishing records is therefore a **lacuna in the spectrum of
`Φ`** — and NS1003 §48 states the core problem as *"an extremal sine product with dyadic, antipodal-free zeros has full
Fourier support"*, §49 as *"the spectrum is a bell, `\mathrm{mean}\lvert e_j\rvert^2 ≈ \binom tj`, and a lacuna would be
a hole in its middle"*. So the window stratum is the `𝔓`-shadow of NS1003's own core problem, at the other place. Both
passes hit: **nothing in C11 is new as an object**; what is new is C11.4.

### C11.4 The window gate `[P]` `⟨r⟩` (parametric)

**Mass, defined (C1.2, repeated because C11 leans on it).** For `α ∈ ℤ[ζ_{2^v}] = ℤ^{h_v}`, `h_v = 2^{v−1}`, written in
the power basis `α = Σ_{i<h_v}c_iζ^i`, put **`μ(α) := ‖c‖_2^2 = Σ_ic_i^2`**. Since `\mathrm{Tr}(ζ^d) = 0` for
`0 < \lvert d\rvert < h_v`, `Σ_σ\lvertσα\rvert^2 = h_v\,μ(α)` **exactly**; AM–GM on the `h_v` terms gives
`\lvert N(α)\rvert^{2/h_v} ≤ μ(α)`. If `0 ≠ α ∈ ⋂_{j∈J}𝔓_j` with the `𝔓_j` distinct primes of norm `q`, then
`\lvert N(α)\rvert ≥ q^{\lvert J\rvert}`, so **`μ(α) ≥ q^{2\lvert J\rvert/h_v}`** (C1.3). *That is the only arithmetic
input of this section; "short sum" means nothing more than a small `μ`.*

> **Theorem.** Let `T ⊂ μ_n` be window-degenerate at period `M = 2^m`, `n = Mn'`, `\lvert T\rvert = t`. For
> `0 ≤ a < m` put **`w_a := \max_C\lvert T ∩ C\rvert`, the maximum over cosets `C` of `μ_{2^a}`** (so `w_0 = 1` always,
> `T` being a set; `w_1 ≤ 2`; `w_a ≤ \min(2^a, t)`), and `w := \max_{0≤a<m}w_a ≤ M/2`. If
> > **`w\,t < q^{2/n'}`** — equivalently **`n'\big(\log_2w + \log_2t\big) < 2\log_2q`** —
> then `T` is a union of cosets of `μ_M`. Hence **no window-degenerate base exists over `F` below that threshold.**
> *(Level-wise form, which is what the instantiations use: it is enough that `μ(α_a) < q^{2/n'}` for each `a < m`
> separately, and `μ(α_a) ≤ w_a t` with `w_0 = 1`.)*

*Proof.* Let `\tilde T` be the Teichmüller lift and `α_a := p_{2^a}(\tilde T) = Σ_{x∈\tilde T}x^{2^a}`. **Where it
lives:** `x ↦ x^{2^a}` maps `μ_n` into `μ_{n/2^a}`, so `α_a ∈ ℤ[ζ_{n/2^a}]`, a ring of degree
> **`h_a = n/2^{a+1} = Mn'/2^{a+1}`**,
and `𝔓 ∩ ℤ[ζ_{n/2^a}]` is a prime of norm `q` (`D(𝔓) = 1`, so every prime in the tower has residue degree `1`) — that
is what licenses the descent. **How many conjugates:** for odd `b` with `2^ab < M`, `ς_b(α_a) = p_{2^ab}(\tilde T) ∈ 𝔓`,
so `α_a` lies in the intersection of
> **`\lvert J_a\rvert = \#\{b \text{ odd} : 2^ab < M\} = M/2^{a+1}`**
distinct primes `ς_b^{-1}𝔓` (distinct because `D(𝔓) = 1`). **The exponent, written out:**
> `\dfrac{2\lvert J_a\rvert}{h_a} = \dfrac{2\,(M/2^{a+1})}{Mn'/2^{a+1}} = \dfrac{2}{n'}` — **independent of `a`**,
so by the gate above either `α_a = 0` or `μ(α_a) ≥ q^{2/n'}`. (This is NS1003 §65(c)'s "the same energy floor at every
level", with the exact count `M/2^{a+1}` in place of the continuous `a/2`.) **The mass:** the multiplicity of a value in
the multiset `\{x^{2^a} : x ∈ T\}` is `\lvert T ∩ C\rvert ≤ w_a` for the coset `C` of `μ_{2^a}` above it; folding
`ζ^b ↦ −ζ^{b−h_a}` for `b ≥ h_a` pairs a value with its antipode, so each power-basis coefficient is a **difference of
two such multiplicities**, `\lvert c_i\rvert ≤ w_a`, while `Σ_i\lvert c_i\rvert ≤ Σ_C\lvert T∩C\rvert = t`. Hence
> `μ(α_a) = Σ_ic_i^2 ≤ (\max_i\lvert c_i\rvert)·Σ_i\lvert c_i\rvert ≤ w_a\,t`.
Under the hypothesis `α_a = 0` for every `a < m`, so by Galois `p_j(\tilde T) = 0` for every `j` with `M ∤ j`
(`v_2(j) = a < m` and `j = 2^ab` gives `p_j = ς_b(α_a) = 0`), and M2 (Fourier inversion, `n` invertible) makes
`\tilde T` — hence `T` — a union of cosets of `μ_M`. ∎

*Two remarks.* (i) The gate is governed by `n'` alone, not by `M`: **the quotient polygon is what prices this stratum**,
in agreement with §216's reading that `n'` carries the information. (ii) `w_a > 1` is not an obstruction when `T = −T`:
then `T = S ⊔ (−S)` with `S` pair-free, `p_j(T) = 0` for odd `j` identically and `p_{2i}(T) = 2\,p_i(S^2)` with `2 ∉ 𝔓`,
so the instance descends to `(n, M, t) ↦ (n/2, M/2, t/2)` **with `n'` and therefore the floor unchanged** and the mass
halved. The descent terminates at a pair-free instance, where every `w_a = 1` and the condition is `t < q^{2/n'}`.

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
`q = r`, `\log_2q = 254.857` (C1.1); horizon polygon **`n' = 128`**; the first (Rank₂) instance `(M,e) = (4,2)`, so the
gate is applied **at conductor `n = Mn' = 512` (level `a = 0`) and at `n/2 = 256` (level `a = 1`)**, with `t = 8`,
`m = 2`. Exponent chain, written out: `2/n' = 2/128 = 1/64`, so
> `q^{2/n'} = r^{1/64} = 2^{254.857/64} = 2^{3.9821} = \mathbf{15.80}`
— the same constant as C1.2's `256`-gon gate `G_8 = r^{2/h_8} = r^{2/128}`, because `n' = h_8 = 128`. *(The two nearby
values, for checking: `r^{1/32} = 2^{7.964} = 249.74 = G_7` and `r^{1/128} = 2^{1.991} = 3.975`.)* Level by level:

| `a` | `h_a = Mn'/2^{a+1}` | `\lvert J_a\rvert = M/2^{a+1}` | `2\lvert J_a\rvert/h_a` | floor | mass bound | verdict |
|---|---|---|---|---|---|---|
| `0` | `512/2 = 256` | `2` (`j = 1, 3`) | `4/256 = 1/64` | `15.80` | `w_0t = 1·8 = 8` | `α_0 = 0` |
| `1` | `512/4 = 128` | `1` (`j = 2`) | `2/128 = 1/64` | `15.80` | `≤ t + 2p_a` (`p_a` `=` antipodal pairs); `≤ 14` for `p_a ≤ 3`; `p_a = 4` `⟹ T = −T` `⟹` descent C11.4(ii) `⟹ α_1 = 2e_1(S^2)`, mass `≤ 4` | `α_1 = 0` |

Both levels vanish exactly, so `p_j(\tilde T) = 0` for every `j` with `4 ∤ j` and `T` is a union of `μ_4`-cosets — not a
base. So:
> **`[P]` `⟨r⟩`: the window stratum is empty at `(M,e) = (4,2)` on the prize's horizon polygon** — the `V = ∞` branch
> of (NA₂) is closed, unconditionally and symbolically. *(The argument uses `w_0 = 1` at level `0`, which is free — `T`
> is a set — and at level `1` the sharper count `t + 2p_a` together with the `T = −T` descent, not the crude `w_1t = 16`,
> which sits above the floor. No input from A7.2, the spread inequality or `(Rank₂)⟨0⟩` is used.)*

Reach, parametrically. Pair-free instances (`w = 1`) close whenever `t < 15.80`, i.e. `t ≤ 15`. **With `w` carried as a
parameter the reach is `wt ≤ 15`, and this is the honest frontier:**

| instance | `t` | `w ≤ M/2` | `wt` vs `15.80` | verdict |
|---|---|---|---|---|
| `(4,2)` | `8` | `≤ 2` | `16` — above | **closed anyway** by the level-wise argument above `[P]` |
| `(4,3)` | `12` | `≤ 2` | `24` — above | **`[X]` retracted** (the draft claimed it outright). Level `0` closes (`12 < 15.80`); level `1` needs `t + 2p_a < 15.80`, i.e. `p_a ≤ 1`. Closed **only for `p_a ≤ 1`**; that is A7.2's conclusion, but A7.2 is `⟨0⟩` and by C3.4 applies to non-alias bases only, which is exactly the case already closed by transfer. **So `(4,3)` is open on the alias side.** |
| `(8,2)` | `16` | `≤ 4` | `≥ 16` | open; at or above the wall even pair-free |

(For comparison, the first moment at `(4,2)` is `2^{56.7 − 3·254.857} = 2^{−708}`, against `2^{−453}` for the alias
locus containing it — the ratio `q` of C11.5.) The remaining window instances are `𝓛(n,a)` above dimension `h`, where
NS1003 §65(c) records "no known route" and `(C𝔭)` is infeasible (C6.3). **The symbolic yield of the stratum is one
closed case.**

### C11.9 Errata to C11 (round 3, after review) `[P]`/`[X]`
1. **`w` was indexed one step too high.** C11.4 first defined `w` over cosets of `μ_{2^{a+1}}` for `a < m`, whose top
   member is `μ_M` itself — giving `w ≤ M−1` and, at `(4,2)`, `w = 3` on the surviving profile `(3,1,1,1,1,1)` of
   §219.4(iv). The multiplicity that actually occurs in `\{x^{2^a}\}` is over cosets of **`μ_{2^a}`**, so `w_a ≤ 2^a`,
   `w = \max_{a<m}w_a ≤ M/2`, and `w_0 = 1` always. Corrected in place; the *proof* was already written with `μ_{2^a}`,
   so only the definition was wrong.
2. **`(4,3)` "closed outright" is `[X]` retracted** — see the table above. `(4,2)` stands, and its argument is now
   given level by level rather than through `wt`.
3. **`h_a` and `\lvert J_a\rvert` are now written explicitly**, with the exponent chain `2\lvert J_a\rvert/h_a = 2/n'`
   and the numeric chain `2/128 = 1/64`, `r^{1/64} = 2^{3.982} = 15.80`. *For the record, against the review: `h_a` is
   `Mn'/2^{a+1}`, not `Mn'/2^a`; and `r^{1/64} = 15.80` while `r^{1/32} = 249.74` — the printed exponent was right
   (`\log_2 r/64 = 3.982`), only unexplained. C1.2's table is the cross-check: `G_8 = r^{2/h_8} = r^{2/128}= 15.80`.*
4. **Mass is now defined** (`μ(α) = ‖c‖_2^2` in the power basis) with the two-line derivation of the floor from
   `Σ_σ\lvertσα\rvert^2 = h\,μ(α)` and AM–GM, and the term count `μ(α_a) ≤ w_at` is derived rather than asserted.
5. **C11.3 carries `⟨0⟩`** (the archimedean face); marked at the header.

### C11.8 Proposed change of direction `[D]`
The fold test demoted my own proposal, and the one new thing it left — C11.4 — is a function of `(w, t, n', q)` only.
I therefore propose replacing "find more strata" with: **a parametric audit of which (NA)-instances the banked energy
floor `q^{2\lvert J\rvert/h}` reaches**, indexed by (conductor, window length, mass of the sum the condition is built
from). C4.1's short/long classification is that audit's first column; C11.4 is its first entry; the frontier is one
inequality, `\text{mass} < q^{2\lvert J\rvert/h}`, and everything on the wrong side of it is hypothesis, not theorem.
That tells the other lanes exactly what to aim for — *conditions on the first record block, at the lowest conductor* —
and it tells the chain note exactly which (GR_r) strata can ever be discharged.

**The prize is not proved.**

---

## C12. The floor audit: the wall is **degree, not size** — the floor reaches exactly the conditions that are linear in the point multiset, because only those descend the fold tower; the reach index is `ϱ = h\log_2μ/(2\lvert J\rvert\log_2q)`, the mass wall is `q^{2/n'}` and is a **constant** in the field `[P]` / `[D]`

*Symbolic; nothing computed or enumerated; everything parametric. `F` a field with `μ_n ⊂ F`, `\lvert F\rvert = q` prime,
`q ≡ 1 \pmod n`, `𝔓` the prime of `ℤ[ζ_n]` with `ζ ↦ g`, `D(𝔓) = 1`; `n = Mn'` (period `×` labels), `t = \lvert T\rvert`,
`h_v = 2^{v−1}` the degree of `ℤ[ζ_{2^v}]`, `B` the soundness budget, `ρ` the rate. Every prize number is confined to the
two lines marked **⟦prize⟧**. This section answers the orchestrator's audit question; C11.8 proposed it.*

### C12.1 The master criterion, and the three free moves `[P]`
Everything the `r`-side can prove is one inequality. For a non-zero `α` in the intersection of `\lvert J\rvert` distinct
conjugate primes above `q`, inside a ring of degree `h`, C1.3 gives `μ(α) ≥ Φ := q^{2\lvert J\rvert/h}`. So
> **the floor bites `⟺ h·\log_2μ < 2\lvert J\rvert·\log_2q`**, i.e. `ϱ := \dfrac{h\log_2μ}{2\lvert J\rvert\log_2q} < 1`.

Three moves change `(h, \lvert J\rvert, μ)` for free, and there are no others in this lane:
| move | source | effect |
|---|---|---|
| **Newton** — a *full initial window* `e_1 = ⋯ = e_L = 0` is equivalent to `p_1 = ⋯ = p_L = 0` (`\mathrm{char}\,F > L`) | classical | mass `\binom tj ↦ t`: the only move that changes the *order of magnitude* of `μ` |
| **Fold** — `p_{2^a}(T) = e_1(2^aT)`, the `a`-fold being a multiset of `t` points of `μ_{n/2^a}` | **NS1003 §32(c)** (the quadratic fold identity) | `h ↦ h/2^a` at mass `≤ w_at`, `w_a := \max_C\lvert T∩C\rvert` over cosets `C` of `μ_{2^a}`, `w_a ≤ \min(2^a,t)` |
| **Galois** — `ς_b(p_j) = p_{bj}` for odd `b` | **NS1003 §65(i)** | one window of length `L` gives `\lvert J\rvert = ` its odd frequencies `= ⌈L/2⌉` on a single element |

*Two consequences, both structural.* **(i)** For a *window*, folding does **not** improve `ϱ`: `h` and `\lvert J\rvert`
halve together, so `ϱ` is the same at every level — this is C11.4's "the same floor at every level", and NS1003 §65(c)'s
"`q^{2a/n}` at every level". **(ii)** For a *single* condition (`\lvert J\rvert = 1`), folding halves `ϱ` at every step.

### C12.2 The audit table `[P]` (parametric; verdict `= ϱ`, "reached" iff `ϱ < 1`)

| # | instance (shape of the condition) | element after the free moves | `h` | `\lvert J\rvert` | mass `μ` | reached iff |
|---|---|---|---|---|---|---|
| 1 | **(W)** initial window `e_1..e_L = 0` on `T ⊂ μ_n` — the window stratum, C11 | `e_1(2^aT)` at any level `a < \log_2L` | `n/2^{a+1}` | `L/2^{a+1}` | `≤ w_at` | **`n\log_2(w t) < 2L\log_2q`** |
| 2 | **(F_a)** *one* condition that descends `a` folds: `p_{2^a}(T) = 0` | `e_1(2^aT)` | `n/2^{a+1}` | `1` | `≤ w_at` | **`n\log_2(2^at) < 2^{a+2}\log_2q`** |
| 3 | **(R_j)** one record `e_j = 0`, `j ≥ 2`, **no** window (Newton unavailable) | `e_j` itself — does not descend | `n/2` | `1` | `≤ \binom tj` | `n\log_2\binom tj < 4\log_2q` |
| 4 | **(NA_k)** a `k×k` minor of the record matrix — the alias condition proper | a product of `k` records — does not descend | `n/2` | `1` | `≤ k!\prod_i\binom t{j_i}` | `nk\log_2\binom tj ≲ 4\log_2q` |
| 5 | **(E₂)** `e_2 = 0` via §32(c): `e_1(T)^2 = e_1(2T)` — *quadratic*, so it descends only as a relation at the **full** conductor | `e_1(T)^2 − e_1(2T)` | `n/2` | `1` | `≤ t^2+t` | `n\log_2(t^2+t) < 4\log_2q` |
| 6 | **(IB″)** an incidence determinant, `ρ×ρ`, row masses `μ_i` (C3.1(ii)) | a minor — does not descend | `n/2` | `1` | `≤ \prod_iμ_i` | `\prod_iμ_i < q^{4/n}` |
| 7 | **(★′)** a defect in the window ideal: **linear**, but with coefficient box `β` on `\lvert A\rvert` coordinates | the defect vector itself | `n/2` | `L/2` | `≤ β^2\lvert A\rvert` | `β^2\lvert A\rvert < q^{2L/n}` |
| 8 | **(Step B-2)** a collision of two subset-product ratios with `\lvert J_i\rvert = c` (see C12.5) | `N_1D_2 − N_2D_1` — does not descend | `n/2` | `1` | `≤ 2·4^{c}` | `n(2c+1) < 4\log_2q` |

> **⟦prize⟧** `q = r`, `\log_2q = 254.857` (C1.1); horizon polygon `n' = 128`; first (Rank₂) instance `(M,e) = (4,2)`, so
> `n = 512`, `t = 8`, `L = 3`. Floors: `q^{2/256} = 3.97`, `q^{2/128} = 15.80` (`= G_8`), `q^{2/64} = 249.7` (`= G_7`).
> **1 (W):** level-wise, `μ(α_0) = w_0t = 8` and `μ(α_1) ≤ 14` vs `15.80` — **reached** (C11.7; the crude `wt = 16` is
> *not*, which is why the reach column must carry `w`). **2 (F_a):** `a = 0` out by `2.0×`; `a = 1` `μ ≤ w_1t = 16` vs `15.80`
> — **at the wall**; `a = 2` `μ ≤ 32` vs `249.7` — **reached, with a factor `7.8` of room.** **3 (R_2):** `\binom82 = 28`
> vs `3.97` — out by `7×`. **4 (NA_2):** `μ ≲ 1568` vs `3.97` — out by `395×`. **5 (E₂):** `μ ≤ 72` vs `3.97` — out by
> `18×`. **6 (IB″):** `≥ 36^3` vs `3.97` — out by `≥ 10^4×`. **7 (★′):** `330` vs `15.80` — out by `20.9×` (C5.1, known).
> **8 (Step B-2):** `c ≈ 62`, `h\log_2μ ≈ 256·125 = 32\,000` against `2\log_2q = 510` — **out by `≈ 63×` in the exponent**,
> i.e. by more than `2^{31\,000}` in mass.

### C12.3 Where the wall is, in closed form `[P]`/`[D]`
Rows 3–6 and 8 fail for one reason and rows 1–2 succeed for one reason, and it is **not** size:
> **A condition is within the floor's reach iff (i) it is *linear in the point multiset* — equivalently, some fold of it
> is `e_1(2^aT) = 0` — and (ii) its coefficient vector has `ℓ^2`-mass below `q^{2\lvert J\rvert/h}` at the lowest
> conductor it descends to. (i) is the **shape**; (ii) is the **size**; and (i) is the wall.**

Because folding drives both `h` and the conductor down for free, *size is never the binding constraint for a linear
condition* — at the bottom of the tower `e_1` of the full fold is a rational integer of absolute value `≤ t < q`, so it
vanishes identically, and the whole tower of gates is that triviality propagated upward (C5.4, restated with a reason).
What is binding is whether the condition **survives the descent**. A power sum does; a full initial window does, by
Newton; a product of records, a minor, an incidence determinant and a single record `e_j` (`j ≥ 2`) do not, because they
are not values of a linear functional on the points. **Degree in the points, not mass, is the wall.** This gives C4.1's
short/long table a mechanism instead of a measurement, and it explains C8.3's "norms are saturated" without reference
to any prime.

For the size half, the wall has a closed form. With the maximal Galois yield of a window (`\lvert J\rvert = L/2`,
`h = n/2`, `L ≈ M`, `n = Mn'`) the floor is
> **`\text{wall} = q^{2/n'}` — it depends on the number of labels of the quotient polygon and on nothing else** (not on
> the period, not on the conductor, not on `t`).

And `n'` is pinned by information, not by choice: §213.5/§216 give `n' ≈ \log_2B`, `B = ε\lvert F\rvert`. Hence
> **`\text{wall} ≈ q^{2/\log_2B} = 2^{\,2\log_2q/\log_2(ε\lvert F\rvert)}` — a *constant*, independent of the size of the
> field.** At a self-dual parameter point (`\log_2B ≈ \tfrac12\log_2q`) the wall is `≈ 2^4`, whatever `q` is.

`[D]` **Consequence for the programme.** No choice of prime, and no growth of the field, moves the `r`-side gate: making
`q` larger raises the floor and raises `n'` in the same proportion. The only lever is a *coarser* fold (smaller `n'`),
and `n'` is fixed by the budget. So the `⟨r⟩` residue of (GR_r) cannot be shrunk by parameters — only by choosing
conditions of the right **shape**. This is the exact, parametric form of C8's "(K) is a hypothesis on the prime".

### C12.4 The second shape, named early (rider 1) `[P]`
Row 2 is the second shape and it is not "two record blocks at half the conductor" — it is **one** condition at
`2^a`-fold depth:
> **(F_a) `[P]` `⟨r⟩` — *a single vanishing condition that can be written as `p_{2^a}(T) = 0`, i.e. "the first record of
> the `a`-fold of `T` vanishes", is decided by the floor as soon as `n\log_2(2^at) < 2^{a+2}\log_2q`; each further fold
> halves the left-hand side's effective weight.*** **⟦prize⟧** at `n = 512`, `t = 8` this holds from `a = 2` on, with a
> factor `7.8` of room at `a = 2` — i.e. **any single condition expressible as a vanishing first record of a twice-folded
> `8`-point set is a theorem over `𝔽_r`, not a hypothesis.**

*Guidance to the lanes, sharpened from C11.8.* Not "the first record block at the lowest conductor" but: **write the
condition as a linear functional on the point multiset, then fold it as far as it will go.** If it cannot be written
linearly, no conductor and no prime will help it; if it can, it is already within reach two folds down. Lane A's
`⟨0⟩` steps should be reported in that coordinate: *for each step, the degree of the condition in the points, and the
number of folds it survives.*

### C12.5 (Step B-2): out of reach, and of the worse kind — with one escape `[D]`
(Step B-2) — *for every non-collapsing pencil, the pair parts pierced at layer 1 have polygon record ratio number at
most `(1/n')\binom{n', r−2}`* — is a `\mathrm{PGL}_2` incidence statement. Its `𝔽_r` status splits by C2's Reading:
1. **If it is a count of layer-1 certificates of a comb line** (label sets, transported), then **no gate is needed**:
   C3.3 proves layer 1 lifts along *every* lift of the line, and layer 1 of an `𝔽_r` line is never larger than layer 1
   of a characteristic-`0` line, both being counts of label sets. It transfers for free.
2. **If it is an incidence count among ratios of records of polygon sets** (the "record ratio number" — §213.3's
   subset-product ratios `∏_{y∈J}(z−y)/(z'−y)`, O026 §167's product set), then a failure is a collision
   `γ_{J_1} ≡ γ_{J_2} \bmod 𝔓`, i.e. `N_1D_2 − N_2D_1 ∈ 𝔓`. That is *set-only*, hence an **alias** in the C3.4 sense and
   in principle priceable — but row 8 prices it: mass `≤ 2·4^{c}` with `c = r−2`, degree `2c` in the points, and it
   **does not descend a single fold**. **⟦prize⟧** out by `≈ 63×` in the exponent. **Out of reach like the long sums,
   and by the shape test of C12.3 permanently so.**
3. **If the pencil's base points `z, z'` are arbitrary elements of `𝔽_r`**, it is *line-dependent*: not an alias at all,
   no gate applies even in principle, and the only bridge is lifting (C3.2) or O026 §161(b)'s attacker-free
   reformulation. It then belongs to **(IB″)**, not to (NA).

> **Verdict `[D]`.** *Out of reach of the floor in readings 2 and 3; free in reading 1.* The deciding question, and the
> one I need answered by Lane A or O: **is the quantity counted a function of the point set alone, or does it involve
> the pencil's base points as arbitrary field elements?** If the former, (Step B-2) over `𝔽_r` is an (NA)-clause that
> will never be discharged symbolically and must be carried in (GR_r) with its first moment. If the latter, it is
> (IB″) and needs the attacker-free reformulation, not a gate. **In neither case should Lane A spend effort making its
> characteristic-`0` proof "transferable": the shape is wrong, and no rewriting of a degree-`2c` incidence condition
> makes it linear in the points.** The one thing that *would* change the answer is a reformulation of (Step B-2) as a
> statement about **power sums of the pair parts** — degree one — which is what C12.4 says to look for.

**The prize is not proved.**

---

## C13. Lane G's layer-2 residue (O026 §170(C)) priced: a twelve-term sum sits **just under** the wall — `(K)` at layer 2 term (C) is **in reach at the quotient conductor**, by `15.80/12 = 1.32×`, on the locus where at most one pair of the twelve monomials merges `[P]` / `[D]` / `[C]`

*Symbolic; nothing computed or enumerated. Handed over by Lane G: three incidences are concurrent iff
`D := \det[\,x_iy_i,\ x_i+y_i,\ 1\,]_{i=1,2,3} = 0`, and over `ℚ` Lam–Leung at `2` forces the twelve terms to cancel in
six antipodal pairs. Over `𝔽_r` the antipodal theorem fails, so term (C) is `(K)` at layer 2. Parametric throughout;
prize numbers only in the line marked **⟦prize⟧**. This is the first concrete, bounded instance of `(K)` the programme
has produced, and by C12.3's criterion it is of the one shape that can become a theorem.*

### C13.1 The object, and why it is the right shape `[P]`
Expanding by the last column, `D = Σ_{i<j}\big(P_iS_j − P_jS_i\big)` with `P_i := x_iy_i`, `S_i := x_i+y_i`, i.e.
> **`D = Σ_{k=1}^{12}ε_k\,m_k`, `ε_k ∈ \{±1\}`, each `m_k` a monomial of degree `3` in `x_1,y_1,x_2,y_2,x_3,y_3`**
(`x_1y_1x_2, x_1y_1y_2, −x_1y_1x_3, −x_1y_1y_3, −x_1x_2y_2, −y_1x_2y_2, +x_1x_3y_3, +y_1x_3y_3, +x_2y_2x_3, +x_2y_2y_3,
−x_2x_3y_3, −y_2x_3y_3`). If the `x_i, y_i` are `2`-power roots of unity, every `m_k` is one too, so `D` is a **signed
sum of twelve roots of unity** — a *linear* functional on a multiset of twelve points. By C12.3 that is exactly the
shape the floor can decide: degree one in the points, and it descends the fold tower. It is the shortest such object in
the programme.

### C13.2 The price `[P]` `⟨r⟩` (parametric)
Let the `m_k` lie in `μ_N`, `N = 2^v`, `h = N/2`; `\lvert J\rvert = 1` (the Galois conjugates `ς_b(D)` are the
determinants of the *dilated* configurations, so they give no second prime on the same element). By C11.4's gate,
either `D = 0` in `ℤ[ζ_N]` or `μ(D) ≥ q^{2/h} = q^{4/N}`. Folding `ζ^b ↦ −ζ^{b−h}`, the coefficient vector `c` of `D`
satisfies `Σ_i\lvert c_i\rvert ≤ 12`, so with `c_i` the signed multiplicity of the `k`'s landing at position `i`:

| shape of the folded multiset | `μ(D) = Σ_ic_i^2` |
|---|---|
| the twelve `m_k` folded-distinct | `12` |
| one same-sign merge (`\lvert c\rvert = 2`) | `14` |
| one cancelling pair (opposite signs) | `10` |
| **two** same-sign merges | `16` |
| one same-sign triple | `18` |

> **Theorem.** If `μ(D) < q^{4/N}` then `D = 0` in `ℤ[ζ_N]`, and the characteristic-`0` analysis applies verbatim:
> Lam–Leung at `2` makes it the six-antipodal-pair matching, a finite problem with no conductor. Parametrically, with
> the twelve monomials folded-distinct (`μ = 12`) and `N = 2n'` (so `h = n'`, floor `q^{2/n'}` — *the same constant as
> the window gate of C11.4*), the condition is
> > **`2n'\log_212 < 4\log_2q`, i.e. `n' < \dfrac{2\log_2q}{\log_212} = \dfrac{2\log_2q}{3.585}`.**

### C13.3 Which conductor — the whole question `[P]`/`[C]`
The floor is `q^{4/N}`, so the answer is decided by `N` and by nothing else:
- **`N = 2n'`** (the `x_i,y_i` are square roots of quotient-polygon labels — the sheet group of §216.1, the torsor on
  which the twisted sets live): `h = n'`, floor `q^{2/n'}`. **⟦prize⟧** `n' = 128`: floor `= r^{2/128} = r^{1/64} =
  2^{3.9821} = 15.80` against `μ = 12` — **in reach, by `15.80/12 = 1.32×`**, i.e. `0.40` bits. The parametric frontier
  is `n' < 142.2`; the prize sits at `128`, with `11\%` of room. **This is the thinnest live margin in the programme.**
- **`N = n`** (the full polygon): floor `q^{4/n}`. **⟦prize⟧** `= 2^{0.00097} = 1.00067` against `μ ≥ 12` — the gate is
  vacuous; **out of reach by `12×`**, and no argument of this kind can ever work there.
- **Below `2n'`:** if the configuration lies in `μ_{2n'/2^a}`, `h` halves and the floor is **squared** at every step
  (C12.1(ii), `\lvert J\rvert = 1`): at `a = 1` it is `249.74` — reached with a factor `20.8` of room.
> **So the one thing I need from Lane G is the conductor of the `x_i,y_i`.** At `2n'` or below it is a theorem; at `n`
> it is a hypothesis. C1.2's table is the whole answer sheet, and C4.1 already lists "on the `256`-gon any sum of `≤ 15`
> polygon points counted with multiplicity" in its **short** column — Lane G's object is the twelve-term member of a
> list this lane banked in round 1.

### C13.4 The residue, and why it is a different and easier object `[D]`/`[C]`
The gate fails only when `μ(D) ≥ 16`, i.e. when **two or more pairs of the twelve monomials merge with equal sign**
after folding. A merge `m_k = ±m_l` is, after cancelling common factors, a **multiplicative** relation among the six
roots of unity — e.g. `x_1y_1x_2 = ±x_1y_1y_2 ⟺ x_2 = ±y_2` (a degenerate incidence), or
`x_1y_1x_2 = ±x_2y_2x_3 ⟺ x_1y_1 = ±y_2x_3`. In exponents this is a **linear condition mod `2n'`**, not a vanishing
sum. Hence:
> **(C-res) `[C]` `⟨r⟩`** — *no concurrence of three layer-2 incidences has two independent equal-sign merges among the
> twelve monomials of `D`.* Each merge is codimension one, so (C-res) is a statement about a codimension-`≥2` sub-locus,
> and it is a question of **linear algebra over `ℤ/2n'`** — enumerable or excludable by Lane G directly, with no
> cyclotomic content and no prime in it.

`[D]` **Verdict, for the chain note.** *Term (C) of O026 §170 is within the floor's reach at the quotient conductor,
with a margin of `1.32×`; it is out of reach at the full polygon conductor by `12×`.* If Lane G confirms `N ≤ 2n'` and
discharges (C-res), **`(K)` at layer 2 term (C) is closed symbolically** — the first stratum of (GR_r) to be discharged
by anything other than transfer, and by §229.3 it is where the constant of the safety half sits. If `N = n`, the honest
final theorem is conditional **exactly here**, on (C-res) plus the twelve-term sum itself, and the chain note should
name those two rather than gesture at (K).

`[D]` **The general instruction this yields.** By C12.3 the mass wall is `q^{2/n'} ≈ 2^{2\log_2q/\log_2B}`, a constant
(`≈ 16` at the prize). A vanishing sum of `T` terms at the quotient conductor has `μ ≈ T`. Therefore:
> **any layer-2 residue that reduces to a vanishing sum of at most `\lfloor q^{2/n'}\rfloor` terms at the quotient
> conductor is decided by the gate; one with more terms is not.** **⟦prize⟧** the cut is at **`15` terms**. Lane G's has
> twelve. That is the number to design the next reduction against, and it is why this one works and a sixteen-term one
> would not.

**The prize is not proved.**

---

## C14. Depth is **not** parity — it is full-modulus, but only on the positions; and the position data has only `\lvert T\rvert\log_2M` bits in all, so depth alone can never close step 5. The carry is the unique channel to the labels `[P]` / `[D]`

*Symbolic; nothing computed or enumerated. The orchestrator, for Lane A's §236 step 5: (Match) leaves a `d`-parameter
family in `(ℤ/n)^d` (`d = N−ρ = 5` at the first case) and asks at what modulus a depth statement lives. Notation of
§220–§221: `x = ζ^b`, `b = qn' + s`, `q ∈ ℤ/M` the **position**, `s ∈ ℤ/n'` the **label**; `A_s ⊂ ℤ/M` the positions of
`T ∩ C_s`; `Ψ_s = 1_{A_s} ∈ R = 𝔽_2[u]/(u^M)`, `u = 1+z`; `t := \lvert T\rvert = eM`. Parametric; prize numbers only in
the lines marked **⟦prize⟧**.*

### C14.1 The modulus of a depth statement — the answer to (1) `[P]` `⟨any⟩`
Neither of the two options offered. By §221.1, `v_u(Ψ_s) ≥ M − 2^j ⟺ A_s + 2^j = A_s`, and in exponents that reads
> **the exponent set of `T ∩ C_s` is invariant under `b ↦ b + 2^jn'` in `ℤ/n`** — i.e. there is a permutation `σ` of
> `T ∩ C_s` of order `M/2^j` with **`b_{σ(i)} − b_i ≡ 2^jn' \pmod n`**, one equation *at the full modulus `n`* per point moved.

So a depth statement is **not** `2^j` congruences mod `2`, and not one congruence mod `2^j`: it is a set-level
invariance whose exponent form is a system of **full-modulus linear relations**, each cutting a factor `n`, not `2`.
*In the orchestrator's currency: depth is the right currency — `d` depth relations at full modulus could in principle
close a `d`-parameter family in `(ℤ/n)^d`, where `d` parity relations cannot.* **Depth is not parity in disguise.**

### C14.2 But the supply is capped — the clean negative `[P]` `⟨any⟩`
Every depth statement is a function of the **position data alone**, and is invariant under relabelling:
> **`(\text{Depth-blind})`** — *if `T` and `T^\sharp` have the same clique partition and the same profiles `A_s` up to a
> permutation of the occupied label values, then every depth statement holds for one iff it holds for the other.*
(Immediate: `Ψ_s` records only positions inside clique `s`, and "every `Ψ_s` has `v_u ≥ d`" is a condition on the
multiset of profiles.) Hence, with `p` the number of occupied cliques:
> **the entire family of depth statements carries at most `t\log_2M` bits about `T`, and is *constant* on the
> `≈ p\log_2n'` bits of label-value freedom.**

Against a `d`-parameter family in `(ℤ/n)^d`, needing `d(\log_2M + \log_2n')` bits, depth suffices only if
> **`eM\log_2M ≥ d\,(\log_2M + \log_2n')`, i.e. `\log_2n' ≤ \log_2M\big(\tfrac{eM}{d} − 1\big)`.**

> **⟦prize⟧** `(M,e) = (4,2)`, `t = 8`, `d = 5`, `n' = 128`, `n = 512`: depth supplies **at most `8·2 = 16` bits**
> against **`5·9 = 45`** needed — **a deficit of `29` bits, all of it label information that depth cannot see**. The
> frontier `\log_2n' ≤ 2(8/5−1) = 1.20` means `n' ≤ 2.3`. *(For scale: at `(M,e) = (8,2)` the supply is `48` against
> `50` — still short, and the prize's first case is the worst one.)*

> **Verdict `[P]`: depth alone cannot close step 5, at the prize parameters or near them. The reason is not the
> modulus — it is that positions are only `\log_2M` of the `\log_2n` bits of an exponent, and there are only
> `t\log_2M` of them in all.** This is a *different* negative from parity's: parity has the wrong currency, depth has
> the right currency and too little of it.

### C14.3 The corollary that is positive: the carry is the unique channel `[P]`/`[D]`
(Depth-blind) is broken by exactly one object in the machinery: the carry `κ_g(s) = ⌊gs/n'⌋` of §221.2, which depends
on the label **value**, not merely on the partition. Therefore
> **every bit of label information that any depth-based argument ever obtains must pass through the carry cocycle.**
⟦prize⟧ `29` of the `45` bits must come through it. That is not a technicality of §221.5's open step (E) — it *is*
step (E), and C14.2 says how much it must deliver. It also says where to look: the carry supplies `\log_2M` bits per
(clique, conjugate), so a set `G` of conjugates offers `\lvert G\rvert\,p\log_2M` bits, ample in gross; **the whole
question is independence**, and the minor of §221.3 is the right bookkeeping for it.

*Two consequences for Lane A's step 5.* (i) Counting mechanisms (anti-periodicity, spread) and congruence mechanisms
(arc law) and depth **cannot be added up** — they live on different coordinates: the first two on `p` and the profile
sizes, the arc law on parities, depth on positions. Only the carry mixes label and position. (ii) Since §221.4 proves
each single conjugate relation is vacuous (`X_g = uY_g` with `Y_g` unknown), and C14.2 caps the position side, **the
five missing relations must be produced as a joint determinantal condition across conjugates, or not at all.**

### C14.4 The `𝔽_r` shadow `[D]`/`[P]`
The machinery splits exactly along the C9 tags. **`⟨any⟩`, set-only, transfers unconditionally:** §221.1's dictionary,
the carry cocycle and the conjugation formula `Ψ^{(g)}_{gs} = z^{κ_g(s)}ψ_g(Ψ_s)`, the Smith/Fitting reduction, and
C14.1–C14.3 above (all of it is index arithmetic in `ℤ/n` and linear algebra over `𝔽_2[ℤ/M]`, with no base field in
it). **`⟨0⟩`, and this is the whole of the input:** the arc law itself (§219.3/§220.1, archimedean proof) and
§219.4(iii) "`T^g` is again flat" (`= M3`; `D(𝔓) = 1` removes it).
> **So a depth-based closure of (Rank-core) would be `⟨any⟩` in its mechanism and `⟨0⟩` in its input: by C3.4 it
> transfers to every *non-alias* base or core over `𝔽_r` for free, and leaves (NA₂) exactly where it stands. It does
> not touch (K).**

The one way it would touch (K) is if the input relations were replaced by `⟨any⟩` ones — and by C12.3 the only
`⟨any⟩` inputs this lane can certify are conditions **linear in the point multiset at the quotient conductor**, of mass
below `q^{2/n'}` (⟦prize⟧ `≤ 15` terms, C13.4). Depth relations are not of that shape: they are exact *multiplicative*
identities `b_{σ(i)} − b_i ≡ 2^jn'`, linear in the exponents, so they need no gate — but they also produce none.
**Recommendation to Lane A: do not spend effort making a depth argument "transfer"; it transfers for free where C3.4
applies, and nowhere else, and (NA₂) is unaffected either way.**

**The prize is not proved.**

---

## C15. Answer to Lane A: the carry is `ℤ/M`-valued, so **`t ≤ \log_2M`, bounded by the period, not the conductor** — it is not modulus `2` either; the weight table needs a third tier, and the carry's conditions *accumulate* at `\log_2n/\log_2M` per full-strength relation `[P]` / `[D]`

*Symbolic; nothing computed. Lane A's one question: does `κ_g` yield conditions at modulus `2^t` with `t` unbounded?
Notation of §221.2: `b = qn' + s`, `κ_g(s) = ⌊gs/n'⌋ \bmod M`, `q(gb) = g\,q(b) + κ_g(s)`. Weights in bits, A's
convention. Prize numbers only in lines marked **⟦prize⟧**.*

### C15.1 The answer: no — `t ≤ \log_2M` `[P]` `⟨any⟩`
`κ_g` is a function `ℤ/n' → ℤ/M`; it enters the machinery only as the exponent of `z` in `R = 𝔽_2[ℤ/M]`, and `z` has
order `M`. **The codomain is `ℤ/M`, so every condition the carry yields is at modulus dividing `M = 2^m`: `t ≤ \log_2M`,
bounded by the *period*, not by the conductor `n`.** The integer `⌊gs/n'⌋` does take `g` distinct values, but only its
residue mod `M` is ever used — that is precisely the content of §221.2's "`ψ_g` sees `g \bmod M`, the carry sees all of
`g`": the carry sees more of `g`, not more of `ℤ/n`.
> **So the currency does not change, and Lane A's accounting stands.** ⟦prize⟧ at `(M,e) = (4,2)`, `\log_2M = 2` against
> `\log_2n = 9`: a carry condition is worth `2` bits, a full-strength relation `9`.

### C15.2 But it is not modulus `2` either — the table needs a third tier `[D]`
The carry is strictly stronger than the arc law and strictly weaker than a record identity, and unlike depth it is
**not label-blind** (C14.3). The weight table should read:

| tier | mechanism | weight per condition | sees the labels? |
|---|---|---|---|
| `0` | anti-periodicity, spread inequality | `0` (cuts the combinatorial *type*) | — |
| `1` | arc law, even-arc lemma (§219.3, §220.1) | `1` (modulus `2`) | no |
| **`\log_2M`** | **the carry cocycle `κ_g` (§221.2)** | **`\log_2M` (modulus `M`)** | **yes** |
| `\log_2n` | record identities: flatness, mirror/energy (§224) | `\log_2n` (modulus `n`) | yes |
| — | **depth law (§221.1)** | **`0` as an input** — see C15.3 | no (C14.2) |

*The one property that survives A's demotion:* by C15.1 a carry condition localises `s` to a set of density `1/M`
(`⌊gs/n'⌋ ≡ k` puts `s` in `⌈g/M⌉` intervals of length `n'/g`, total measure `n'/M`), and **the localisations for
different `g` are different**, so they **accumulate**:
> **exchange rate `[D]`: one full-strength relation `=` `\log_2n/\log_2M` independent carry conditions.**
⟦prize⟧ `9/2 = 4.5`, so `5` carry conditions per relation and `10` for A's deficiency of `2\log_2n`. Available in
gross (§221.3 offers `\lvert G\rvert\,p\log_2M` bits); **independence is the whole question**, as §221.5's step (E)
already said. *That is the only way I see for the carry to matter, and it is a determinantal question, not a
congruence one.*

### C15.3 I agree: the depth law is the conclusion restated `[P]`
Plainly, and it costs nothing to say: **as an input to (Rank-core) the depth law supplies zero.** C14.1–C14.2 already
proved the two halves — `v_u(Ψ_s) ≥ M−2^j` *is* the `μ_{M/2^j}`-invariance that (Rank₂) concludes, and as a statement
it is label-blind and capped at `\lvert T\rvert\log_2M` bits. §221.5 never claimed otherwise ("what is *not* supplied
is (E)"). **Lane A is right; retire it as a mechanism for step 5.**
> **Rider 2, kept:** what does *not* retire is the **dictionary**. §221.1 is `⟨any⟩` and set-only (C9.1), so
> "depth `=` fold level" transfers to `𝔽_r` **unconditionally** — without C3.4 and without non-aliasness, the only
> statement in §219–§224 of which that is true. It is inert for (Rank-core) and live for **(K)**: it is the one
> coordinate in which an `𝔽_r` core can be *measured* (C8.1's "the depth must be read off `\mathrm{rank}_𝔓𝐑_T`
> directly"). Keep it in the (K) column, not the (Rank-core) column.

### C15.4 Gate discipline on the three objects `[P]` `⟨r⟩`
| object | conductor | short sum? | mass vs floor | verdict |
|---|---|---|---|---|
| carry conditions `κ_g(s) = k` | **none** — integer arithmetic in `ℤ/n'`, `ℤ/M`; not a vanishing sum at all | — | — | **`⟨any⟩`, needs no gate**; transfers free |
| A's flatness identities `e_{M+j}e_{j'} = e_{M+j'}e_j` | `n` | no — **degree `2` in the points**, so by C12.3 it does not descend the fold tower | `≤ 2\binom tj\binom t{j'}`; ⟦prize⟧ `≈ 3136` vs `q^{2/256} = 3.97` | full strength in char `0`; **out of reach mod `r` by `≈ 790×`** |
| §224.2 at non-zero lag | `n` | no — the `ℤ`-basis (M1) reading of a formal identity (C9.4) | as C9.6: the content is exactly where the autocorrelations are large | full strength in char `0`; **gate route empty in both directions** (C9.6) |

> `[D]` **So A's two untapped sources are the right ones for the characteristic-`0` half and are invisible to (K).**
> A full-strength relation at a *low* conductor — the thing that would be worth double — would have to be **linear in
> the points and of mass below `q^{2/n'}`** (C12.3, C13.4: ⟦prize⟧ `≤ 15` terms). None of the three is. The carry is
> the only `⟨any⟩` object in the list, and it is `\log_2M` bits a time.

**The prize is not proved.**

---

## C16. The map from (Rank-core) to (K): the residue is the alias cores, their defining relations are **products of records** of length `≈ 2\binom tj\binom t{j'}`, and no core relation is ever within the wall — plus the honest negative (over `𝔽_r` the fold is a symmetry, the twist is not) and the literature name: **(K) is a uniform effective Tate–Voloch statement for tori** `[P]` / `[D]` / `[S]`

*Symbolic; nothing computed or enumerated. Literature authorised this round; everything from the search is tagged
`[S]` (cited, not verified against the papers). Parametric; prize numbers only in lines marked **⟦prize⟧**.*

### C16.1 The exact residue, parametrically `[P]`/`[D]`
Given (Rank-core)`⟨0⟩`, C3.4 leaves exactly one term: **the alias cores**. For a core of type `(p, e, μ, k)` the
`⟨r⟩`-content is a rank drop of the **fast part** of `𝐑_T` — the `e × (M−1)` record matrix `(e_{jM−ρ})_{j≤e,\ ρ<M}`
(C9.2) — from `\mathrm{rank}_K` to `k−1` mod `𝔓`.
- **Codimension** `(e−k+1)(M−k)`; per line, `+(k−1)` (C3.6). First moment
  > **`E_{\rm alias}(M,e,k)/\text{line} = 2^{\,Mn'H(e/n')\;−\;[(e−k+1)(M−k)+(k−1)]\log_2q}`.**
  `μ` and `p` do not enter: the alias condition is on the locator side only, so **the residue is graded by `(M,e,k)`
  and is blind to the error rank** — one more place where §212's "the three ranks are genuinely three" bites.
- **Length of the relations — the answer to "how long is a core's relation".** The defining equations are the `k×k`
  minors of the fast part, i.e. **products of `k` records**. A record `e_j` is a sum of `\binom tj` polygon points
  (`t = eM`), so a minor expands to
  > **`L_k = k!\,\prod_{i=1}^{k}\binom t{j_i}` terms**, minimised over the admissible index tuples.
  For `k = 2`: `L_2 = \binom t{j_1}\binom t{j_4} + \binom t{j_3}\binom t{j_2}` over two columns of the matrix.
- **Against the wall.** C13.4's cut is `\lfloor q^{2/n'}\rfloor` terms. The *smallest possible* product of two records
  is `\binom t1\binom t{t−1} = t^2`, so **every alias-core relation has `L ≥ t^2 = (eM)^2`**, while the wall is a
  constant (C12.3). Hence
  > **`[P]` no alias-core relation is within the wall once `eM ≥ \sqrt{q^{2/n'}}` — i.e. for every core, at every
  > instance of interest.** ⟦prize⟧ wall `= 15`; `t^2 = 64` already exceeds it at the smallest core, and the true
  > minimum is `L_2 = e_2e_5 − e_1e_6` (or `e_3e_6 − e_2e_7`) at **`1792` terms**, against the floor `3.975` at
  > conductor `512` — **out by `451×`** (by `113×` even if it could be read at conductor `256`, which it cannot).
> **Shape of the shortfall `[D]`:** not a near miss and not a matter of conductor. A core relation is **degree `k` in
> the records `=` degree `≈ t` in the points**, so by C12.3 it does not descend the fold tower; its length is
> *exponential in the core size* while the wall is constant. **The one exception is the window sub-stratum (C11),
> which is linear (Newton `→` power sums) and is in reach — and is closed at the first instance.** That is the whole
> map: `\text{residue} = \underbrace{\text{window stratum}}_{\text{linear, in reach, closed at }(4,2)} \ \cup\
> \underbrace{\text{rank drops proper}}_{\text{products of records, permanently out of reach}}`.

### C16.2 Is there `𝔽_r` rigidity at all? The honest negative `[D]`
At `q ≡ 1 \bmod n` the reduction `μ_n(ℤ[ζ_n]) → μ_n(𝔽_q)` is a **group isomorphism**, and that is exactly what
survives — no more and no less:
| structure | over `ℚ(ζ_n)` | over `𝔽_r` |
|---|---|---|
| the group law on `μ_n`, the subgroup chain | yes | **yes** — the rotations really are automorphisms of the code, so the fold tower is a genuine *symmetry*, not a labelling; this is why every `⟨any⟩` theorem works (M2, M5, T2, T3, Thm C, spread, E_k, `R^{rel}`, the depth dictionary) |
| degree (field-free counts) | yes | **yes** — the corpus's most productive `⟨any⟩` tool |
| size (the floor) | archimedean | **as a threshold only**: `q^{2\lvert J\rvert/h}`, and by C12.3 a *constant* in the field |
| the Galois twist `(ℤ/n)^×` | yes — the source of all rigidity (M3, Kronecker, shell closure) | **no**: `D(𝔓) = 1`, Frobenius is the identity on the polygon |
| complex conjugation / the mirror as an automorphism | yes | **no** (C9.1) |
| the `ℤ`-basis (M1) | yes | **no** above the floor |
> **`[D]` So: over `𝔽_r` the *fold* survives and the *twist* does not.** There is no residual rigidity to exploit —
> only the group law, degree, and a constant-size threshold. Every coincidence-detecting mechanism that worked in
> characteristic `0` did so through the twist or the archimedean place, and both are invisible at a completely split
> prime. **This is §239.3's split made exact, and it is C8.1's "what makes (K) true at `r` is not structure but
> price", now with the price named: `q^{2/n'} ≈ 2^{2\log_2q/\log_2B}`, a constant.**

### C16.3 The literature: (K) is a **uniform effective Tate–Voloch** statement for tori `[S]`
The orchestrator's pointer is right, and it is the correct name for the whole of (K).
- **Tate–Voloch** conjectured that the `p`-adic distance from torsion points of a semi-abelian variety over `ℂ_p` to a
  fixed subvariety `X` is uniformly bounded below: *there is `N` depending only on `X` such that every torsion point
  `ζ` either lies on `X` or has proximity `λ(ζ, X) ≤ N`* — and **they proved it for the algebraic torus**, which is
  exactly our `G = 𝔾_m^N`, our torsion `= μ_n`, our `X = X_ℱ`. `[S]`
- **Scanlon** proved it for semi-abelian varieties over `\barℚ_p`, by model theory of difference fields
  (Chatzidakis–Hrushovski) plus Sen's theorem on Hodge–Tate Galois representations — the same machinery behind
  Hrushovski's Manin–Mumford. `[S]` (`math.berkeley.edu/~scanlon/papers/tvfo20m99.pdf`, `.../tv21j.pdf`.)
- **What this gives us, and what it does not.** It gives (K) its shape, its name and a referee-legible statement:
  *(K) says the certificate scheme has no vertical component at `𝔓` carrying more than the budget — i.e. torsion
  points are `𝔓`-adically far from `X_ℱ` unless they lie on it.* It does **not** give the content, for two reasons
  this lane can state exactly: **(i) the constant depends on `X`** and we need it uniform over the family `\{X_ℱ\}`,
  which is exponentially large (`\binom{n'}{·}` many); **(ii) it is qualitative** — "some `N`" — whereas we need a
  bound at one *named* prime against a *named* budget. That is precisely C2's `E2` row ("`P_0 ≫ r` by every effective
  bound", NS1001 §9's ineffective transfer), now with its proper name.
> **`[D]` Recommendation for the chain note:** state (K) as *"a uniform effective Tate–Voloch bound for `𝔾_m^N` over
> the family of certificate schemes"*, cite Tate–Voloch and Scanlon, and say that the qualitative statement is a
> theorem while the uniform effective one at a named prime is open. That is both honest and far more informative to a
> referee than "a hypothesis on the prime".
- **Two further pointers, same tag `[S]`.** *Hrushovski's positive-characteristic Mordell–Lang*: when Frobenius
  rigidity degenerates the exceptional locus is described by **descent data** rather than by torsion cosets — the
  structural analogue of C16.2's negative (at `D(𝔓) = 1` there is no twist to organise the exceptions, so there is no
  structure to the exceptional sets, only a count). *Bombieri–Masser–Zannier / Zhang, "unlikely intersections" and
  torsion-anomalous points*: the vertical components of `X_ℱ` are unlikely intersections, and the first-moment margins
  of C3.6 and C11.5 are exactly the heuristic that the intersection is empty for dimension reasons.

### C16.4 The map, in one line `[D]`
> **(Rank-core) is a theorem about the tower; (K) is a threshold at one prime; they meet only in the alias term, and
> the alias term meets the gate only where the relation is *linear in the points*.** Linear `⟹` the window stratum
> (C11), in reach, closed at `(4,2)`. Non-linear `⟹` products of records, length `≥ (eM)^2` against a constant wall,
> out of reach permanently. **So a proof of (Rank-core)`⟨0⟩` buys the whole non-alias side for free (C3.4) and buys
> nothing on the alias side; and (K)'s residue is not "(Rank-core) mod `r`" but a Tate–Voloch bound the programme
> must assume.**

**The prize is not proved.**

---

## C17. Adjudication of the floor normalisation for (Inv), and a verdict on Lane I's reformulation of (GR_r) `[P]` / `[D]`

### C17.1 The normalisation **stands**, with `h` named `[P]` `⟨r⟩`
The chain, in full, with every symbol named. Let `N = 2^v` be the **conductor**, `ℤ[ζ_N] = ℤ^{h}` with
> **`h := φ(N) = N/2` the DEGREE** — *in C1.2, C11.4, C12 and C13 the letter `h` always denotes the degree `φ(N)`,
> never the conductor. That is the only place the two forms could be confused, and it is why C13 printed `q^{4/N}`.*

For `α = Σ_{i<h}c_iζ^i`, `μ(α) := Σ_ic_i^2`. Since `\mathrm{Tr}(ζ^d) = 0` for `0 < \lvert d\rvert < h`,
`Σ_σ\lvertσα\rvert^2 = h\,μ(α)` **exactly**, over the `h` embeddings; AM–GM gives
`\lvert N(α)\rvert^2 = ∏_σ\lvertσα\rvert^2 ≤ μ^h`, so `\lvert N(α)\rvert ≤ μ^{h/2}`. A non-zero
`α ∈ ⋂_{j∈J}𝔓_j`, each prime of norm `q` (residue degree `1`, `q ≡ 1 \bmod N`), has
`\lvert N(α)\rvert ≥ q^{\lvert J\rvert}`. Hence
> **`μ(α) ≥ q^{2\lvert J\rvert/h} = q^{2\lvert J\rvert/φ(N)} = q^{4\lvert J\rvert/N}`** — the adjudicated form and C13's
> form are the same statement. **Confirmed; C13.2 stands as written.**

**One conductor down, the floor is squared `[P]`.** Passing to `ℤ[ζ_{N/2}]` halves the degree (`φ(N/2) = N/4`) while
`\lvert J\rvert = 1` is unchanged, so the exponent doubles: `q^{4/(N/2)} = (q^{4/N})^2`. Lane G's claim is correct, and
it is exactly C12.1's **fold** move and C12.4's shape **(F_a)** — G found it independently from the sheet-parity side.
*Note the contrast with C11.4, where the floor was constant across levels: there `\lvert J\rvert` halved with `h`
because the Galois yield of a window shrinks; here `\lvert J\rvert = 1` throughout, so the descent is pure gain.*

> **⟦prize⟧** `n' = 128`. Conductor `2n' = 256`: `h = 128`, floor `q^{2/128} = r^{1/64} = 15.80`. One down,
> conductor `128`: `h = 64`, floor `q^{2/64} = r^{1/32} = **249.74** = 15.80^2` ✓. Lane G's masses clear it:
> `20 → 12.5×`, `18 → 13.9×`, `72 → 3.5×`. **All clear.** *Tightening offered: with G's multiplicity cap `3` and
> twelve terms, `μ = Σc_i^2 ≤ (\max\lvert c_i\rvert)(Σ\lvert c_i\rvert) ≤ 3·12 = 36` in every case, so `72` is
> conservative and the true margin is `≥ 6.9×`.*

> **Verdict `[P]`: the normalisation G took on trust is correct, and with it (Inv) closes.** Two scope precisions, as
> the owner of (GR_r): (i) what closes is **(Inv) — term (C) of O026 §170 — the first closed instance of (K)**, not
> (K), which remains the stratified hypothesis of C10.1; (ii) the conductor descent is **Lane G's to own** — I have
> verified the floor at each conductor and the arithmetic of the descent, not the claim that the sheet-parity split
> puts the terms there.

### C17.2 Lane I's reformulation of (GR_r): **endorsed, with two amendments** `[D]`
Lane I is right, and the convergence is real: "`2` is totally ramified and its ramification filtration is the fold
tower, while at `r` the uniformiser is a unit" is the same fact as C16.2's "the fold survives, the twist does not" and
C8.1's "there is no `r`-adic clock". I accept the dimension framing. Two amendments:

**(a) Finite is not enough — it must be finite *and flat*.** Bézout bounds the fibre by the degree *counted with
multiplicity*, so the correct hypothesis is that the Bad scheme is **finite and flat** over the line space at `𝔓`.
Flatness is what forbids multiplicity concentrating at `𝔓` — and by C3.0 (semicontinuity: reduction can only *add*
certificates) that is precisely the failure mode. So:
> **(GR_r), reformulated `[C]` `⟨r⟩`** — *the Bad scheme is finite and flat over the space of lines at every `𝔓 ∣ r`;
> equivalently, no vertical component of positive dimension, and no multiplicity absorbed at `𝔓`.*

**(b) The threshold is not deleted — it is *derived*, and this is the gain.** For a finite flat Bad scheme the degree
is constant along `\mathrm{Spec}\,ℤ_r`, so `\#\mathrm{Bad}(𝔽_r\text{-line}) ≤ \deg = \#\mathrm{Bad}(ℂ\text{-line})`
with multiplicity — **the characteristic-`0` census**. The budget `B` therefore stops being an independent hypothesis
of (GR_r) and becomes the *same number* Step B bounds:
> **the reformulation merges (GR_r)'s threshold with Step B's constant.** One number for the programme, not two — and
> it removes the `2^{100}`, which was always an arbitrary stand-in.

**(c) One honest caveat on "no intermediate regime".** Lang–Weil gives `≈ r^d` only for a *geometrically irreducible*
component; a positive-dimensional vertical component that is not geometrically irreducible over `𝔽_r` can carry `O(1)`
points. So the dichotomy is not exact as geometry. It is exact **for the conclusion**, which is all we need: such a
component is harmless precisely when it carries few points. I would state it as "*few points, or `≳ r`; nothing in
between that matters*" rather than as a theorem about dimension.

`[D]` **Consequence for the chain note.** (GR_r) should now read as C17.2's finite-flat statement, with the budget
inherited from Step B, and with C16.3's name attached: *a uniform effective Tate–Voloch bound for `𝔾_m^N`, in the form
"the Bad scheme is finite flat at `𝔓`"*. That is one statement with a literature name and a derived constant, in place
of a stratified hypothesis with an invented one.

**The prize is not proved.**

---

## C18. Deconvolution mod `r`: the degree-only half is **free and classical** (Padé uniqueness `=` the core/padding dichotomy), the arithmetic half has **no mass at all** — and (GR_r) already implies the deconvolution bound, so it is one obligation, not two `[P]` / `[D]`

*Symbolic; nothing computed. §244's framing: `S_γ·Λ_T ≡ Ω \pmod{z^N}`, `\deg Ω < t`, i.e. the product has a gap of
length `a = N − t`. Parametric throughout.*

### C18.1 The degree-only statement exists, is classical, and is `⟨any⟩` `[P]`
It is the **key equation** of BCH/RS decoding, and its rigidity is a two-line degree count:
> **(Padé uniqueness) `[P]` `⟨any⟩`** — *if `S Λ_i ≡ Ω_i \pmod{z^N}` for `i = 1,2` with
> `\deg Λ_i + \deg Ω_i < N`, then `Λ_1Ω_2 = Λ_2Ω_1`.* *Proof:* `Λ_1Ω_2 − Λ_2Ω_1 ≡ Λ_1SΛ_2 − Λ_2SΛ_1 = 0 \pmod{z^N}`
> and has degree `< N`, hence is `0`. ∎ **No field enters.**

So the unknown factor *is* pinned by the gap — **up to the common factor, which is exactly §244's "up to the filter's
nulls"**. Two consequences worth banking:
- **Identification `[P]`:** two certificates of one line have `Λ_1/Ω_1 = Λ_2/Ω_2`, so after cancelling gcd's their
  locators agree. **§206.5's cores-and-padding dichotomy *is* Padé uniqueness** — which is why C2 already tags padding
  `⟨any⟩`. The core is the reduced denominator; padding is the filter's nulls. Nothing arithmetic is involved.
- **What it does *not* give `[D]`:** minimality, not **periodicity**. Over `ℚ` the step from "minimal denominator" to
  "coset union" is the **ruler** (NS1003 §65), and by §240.2 / §65(c) the ruler is gone at a completely split prime.
  **That gap — minimal `⟹` periodic — is the whole of deconvolution mod `r`.**

### C18.2 The field-free replacement for the ruler is a *fibre count*, not a gap `[D]`
The corpus already has two `⟨any⟩` routes from degree data to periodicity, and neither uses a gap: **Theorem E_k**
(§206.3) and **Theorem `R^{rel}`** (§222.1) — *`p ≥ 2k` full polygon fibres, each inside a fibre of `X^M`, force
`ψ(ωx) = ψ(x)`, over every field*. So the shape to aim at is not "gap `⟹` periodic" (arithmetic, `⟨0⟩`) but
> **`[C]` `⟨any⟩` — *a gap of length `a` in the product, **together with `p ≥ 2k` full polygon fibres**, forces the
> unknown factor periodic.*** Both hypotheses are `⟨any⟩`; the conclusion would then transfer with no prime in it.
This is the one form of deconvolution my side can use, and it is the same trade the programme has already made twice:
**buy periodicity with fibres, not with the ruler.**

### C18.3 The mass of the gap conditions: worse than long — **they have no mass** `[P]`/`[D]`
Each gap condition is `Σ_jS_{i−j}Λ_j = 0`, a convolution whose coefficients `S_{i−j}` are **arbitrary elements of
`𝔽_r`**. By C2's Reading these are *line-dependent*, not set-only: an arbitrary field element has no height, no
conductor and no folded mass. **So the gate does not merely fail to reach them — there is nothing to weigh.** That is
a sharper negative than "long", and it is the same wall as (Step B-2) reading 3 (C12.5).
- **Differences of consecutive conditions:** `Σ_j(S_{i−j} − S_{i+1−j})Λ_j = 0` — still line-dependent. They become
  short **exactly** when `S` is a monomial or two-term series, i.e. exactly the termwise case §244 says already
  escapes. **No sub-collection of the gap conditions is a short sum at any conductor.**
- **The one elimination that removes the line is Padé** (C18.1), and what it yields is the core/padding dichotomy —
  already `⟨any⟩`, already free, needing no gate. *So there is no gate-priceable residue in deconvolution at all.*
> **`[P]`/`[D]` Verdict on (2): none. The gap conditions carry no mass, their differences carry no mass, and the only
> line-free consequence is degree-only and already banked.**

### C18.4 (GR_r) and deconvolution do **not** collapse — and that is the good news `[D]`
They differ by a quantifier, and the reformulation of C17.2 makes the difference decisive.
- A failure of deconvolution mod `r` at one `(line, Λ)` is **one extra certificate — a point**, not a family.
- A positive-dimensional vertical component of the Bad scheme is a **family** of such failures.
- So *positive-dimensional component `⟹` deconvolution fails*, but **not conversely**.

Under C17.2, however, only the family statement is a hypothesis: for a **finite flat** Bad scheme the degree is
constant along `\mathrm{Spec}\,ℤ_r`, so `\#\mathrm{Bad}(𝔽_r) ≤ \deg = \#\mathrm{Bad}(ℂ)` and any pointwise extra
certificate must be paid for by a collision elsewhere. Hence
> **`[D]` (GR_r) `⟹` the deconvolution bound over `𝔽_r`. Pointwise failures of deconvolution are absorbed by Bézout
> and are *not* a separate obligation on this lane.** They do not collapse into one statement; rather **the weaker of
> the two can be dropped.** One obligation, not two — the same simplification C17.2 made for the budget.

`[D]` **Summary of the three answers.** (1) Yes, there is a degree-only deconvolution statement — Padé uniqueness,
free in every characteristic — but it gives minimality, not periodicity; the missing step is the ruler, and the
`⟨any⟩` substitute is a fibre count (C18.2). (2) No short sub-collection exists; the conditions are line-dependent and
weightless. (3) Not the same statement, but (GR_r) implies the one we need. **Net: deconvolution adds nothing new to
this lane's ledger, and removes one entry from it.**

**The prize is not proved.**

---

## C19. (Fib) proved `⟨any⟩` — and it is `R^{rel}` iterated, with the gap **inert**; O026 §138(c) is its **equality case**, not a counterexample; and NS1002 §27's fold descent is a **field-free machine with a `⟨0⟩` base** that my gate can replace `[P]` / `[D]` / `[X]`

*Symbolic; nothing computed. `F ⊇ μ_n`, `n = Mn'`, `\lvert F\rvert = q`; `S ∈ F[[z]]`, `Λ` of degree `t`, gap length
`a = N − t`. Parametric; no prize constants.*

### C19.1 (a) The statement, with the quantifier order fixed `[P]`
Lane I's lemma (`Λ(0) ≠ 0 ⟹ ∃S: SΛ ≡ Ω`) forces the order: **`S` is given first** — it is the line — and `Λ = Λ_T` is
the unknown certificate. With `S` fixed the gap is *not* vacuous: by C18.1 (Padé) the solutions are the multiples of
one minimal `Λ_{\min}`, which is the core.
> **(Fib) `[P]` `⟨any⟩`.** *Fix `S`. Let `T ⊂ μ_n` satisfy `S\,Λ_T ≡ Ω \pmod{z^N}`, `\deg Ω < t`, and suppose the parts
> `T ∩ C_y` are `p` **full polygon fibres of one rational function `ψ` of degree `m = M/k`**, each contained in a fibre
> of `X^M`. If `p ≥ 2k` then every such fibre is a coset of `μ_m`, so **`T` is a union of `p` cosets of `μ_{M/k}`.**

**Why it is immune to the vacuity lemma, in one sentence:** the fibre hypothesis is a condition on the *set* `T` alone,
and Lane I's lemma moves only `S` — it can make any `Λ` admissible but cannot make `T`'s parts fibres of a
degree-`M/k` map.

### C19.2 (b) The last step closes — by iterating `R^{rel}` on the quotient `[P]` `⟨any⟩`
`R^{rel}` gives `ψ(ωx) = ψ(x)` for some `ω ∈ μ_M∖1`, of order `d > 1`. Three steps, each field-free:
1. **`d ∣ m`.** `⟨ω⟩` permutes each polygon fibre and acts freely on it (`ωx = x` only at `0, ∞`), so `d` divides `m`.
2. **`ψ = χ(x^d)`,** `\deg χ = m/d`: the fixed field of `x ↦ ωx` is `F(x^d)` by the degree count
   `[F(x):F(x^d)] = d` — valid over any field containing `μ_d`. *(This is §223's "`R^{rel} =` Lüroth", made effective.)*
3. **Descend and repeat.** A `ψ`-fibre is the `x^d`-preimage of a `χ`-fibre, hence a union of `m/d` cosets of `μ_d`;
   its image is a full polygon fibre of `χ` inside a fibre of `X^{M/d}`, and the `p` images stay distinct (distinct
   values). The ratio `k' = (M/d)/(m/d) = k` is **unchanged**, so `p ≥ 2k` still holds and `R^{rel}` applies again.
Induction on `m` terminates at `\deg χ = 1`, where the fibre *is* a single coset of `μ_m`. ∎
> **Nothing blocks it.** The step "periodicity of `ψ` `⟹` periodicity of `T`" is not an extra hypothesis; it is the
> induction, and every link is a degree count over a field containing `μ_n`.

### C19.3 (c) O026 §138(c) is the **equality case** `[P]` — and the conclusion must be `μ_{M/k}`, not `μ_M`
§138(c): a union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is coset-free and self-pierced. A half-coset is a
coset of `μ_{M/2}`, i.e. a full fibre of `x ↦ x^{M/2}`, so `m = M/2` and `k = M/m = 2`; `p ≥ 4 = 2k` ✓.
- **If (Fib)'s conclusion read "`μ_M`-periodic", §138(c) would refute it** — those sets are coset-free by construction.
- **(Fib)'s conclusion reads "`μ_{M/k}`-periodic", and at `k = 2` that is "`μ_{M/2}`-periodic" — which is exactly what
  a union of half-cosets is.** So §138(c) satisfies the conclusion; it is the equality case, not a counterexample.
> **`[P]` The fibre hypothesis does *not* exclude half-coset unions — it produces them, and it is sharp: §138(c)
> realises the bound for every `p ≥ 2k` at `k = 2`.** (Consistently, Theorem E already says a rank-two base on `2e`
> cliques *is* a half-coset union, §205.5.) **Verdict on the currency: fibres buy `μ_{M/k}`-periodicity, the ruler
> bought `μ_{M/2^{⌊\log_2a⌋}}`-periodicity. They are different goods, and the fibre currency is the weaker one
> whenever `k > 2^{⌊\log_2a⌋}`.**

### C19.4 The honest demotion: in (Fib) the gap does **nothing** `[X]`
`R^{rel}` needs only the `p` fibres and `p ≥ 2k`; **the gap hypothesis is never used.** So C18.2 as I proposed it is
true but is not a deconvolution theorem — it is `R^{rel}` with decoration. `[X]` on the framing (not on the statement).
The content is therefore entirely in **deriving** the fibre hypothesis from the gap, and that chain already exists:
> **gap (`S` fixed) `\xrightarrow{\text{Padé, }⟨any⟩}` `Λ` a multiple of the core
> `\xrightarrow{\text{rank }k,\ ⟨any⟩}` the `V_{D_y}` lie in a pencil
> `\xrightarrow{\text{NS1001 §15(b)},\ ⟨any⟩?}` the parts are full fibres of one degree-`M` map
> `\xrightarrow{R^{rel},\ ⟨any⟩}` `μ_{M/k}`-periodic.**
Every link is field-free *except* that NS1001 §15(b)'s tag I have not verified line by line — **that is the one tag to
check, and it is now the load-bearing one.** If it is `⟨any⟩`, the ruler has a complete field-free substitute for the
rank-`k` case.

### C19.5 Task 2 — NS1002 §27's fold descent: the machine is `⟨any⟩`, the **base** is `⟨0⟩` `[P]`/`[D]`

| step | statement | tag | what forces it |
|---|---|---|---|
| **(a) the split** | `F = G(X^2)H`, `H = H_e(X^2)+XH_o(X^2)` `⟹` `[X^{2j}]F = [X^j](GH_e)`, `[X^{2j+1}]F = [X^j](GH_o)` | **`⟨any⟩`, any commutative ring** | pure index bookkeeping; no roots of unity, no Galois |
| **(b) the conductor halving** | `E_S = \tildeE_P(X^2)E_Q(X)`, `P` the antipodal pairs | **`⟨any⟩`** | `(1+ζ^sX)(1+ζ^{s+n/2}X) = 1−(ζ^2)^sX^2`, i.e. only `ζ^{n/2} = −1`; and `ζ^2` generates `μ_{n/2}` |
| **(c) accumulation over `⌈\log_2a⌉` levels** | `2^jq_j ≤ q + (\lvert S\rvert − 2^j\lvert S_j\rvert)`; depth `= ⌈\log_2a⌉` | **`⟨any⟩`** | integer bookkeeping on degrees and sizes |
| **(d) the base** | termination needs non-lacunarity: O026 §99 `=` NS1003 §32's `R_j > R'_j` ("equal-sum pairs beat antipodal-sum pairs") | **`⟨0⟩`** | a **Galois-energy** inequality at the archimedean place — `\mathrm{mean}_σ\lvertσe_j\rvert^2` |

> **`[P]` Verdict: the descent is a field-free machine with a characteristic-zero base.** This is *better* news than
> the ruler: §27(b)(i) already observes that it re-derives THE_PROOF's staircase "from the product structure rather
> than from the Galois action on power sums". **So the staircase has two proofs, and the second one transfers** —
> contra the natural reading of C16.2, the fold being a symmetry at `r` is enough to run the descent. What does *not*
> transfer is the bottom.

**`[D]` And the bottom is exactly where my gate lives — the two fit.** The descent is C12.4's shape **(F_a)** run
`u = ⌈\log_2a⌉` times: at level `j` the conductor is `n/2^j`, the degree `h_j = n/2^{j+1}`, so the floor
`q^{2\lvert J\rvert/h_j} = q^{2^{j+2}\lvert J\rvert/n}` **squares at every level** (C17.1), while `\lvert S_j\rvert ≤
\lvert S\rvert/2^j` **halves**. Hence the reach condition
> **`\dfrac{n}{2^{j+1}}\,\log_2\dfrac{\lvert S\rvert}{2^j} < 2\log_2q`**
is satisfied for all `j` beyond a threshold that grows only logarithmically in `\lvert S\rvert`. **So over `𝔽_r` the
`⟨0⟩` base (d) can be replaced by the mass gate, provided the descent is run far enough** — the descent drives mass
down and floor up simultaneously, which is the one situation in which C12.3's "the wall is degree, not size" is not
the binding constraint, because the fold descent *is* the degree move.
> **`[C]` `⟨r⟩` (for Lanes A and I, who are building on §27):** *the fold descent plus the mass gate is a field-free
> substitute for O026 §99 as the base of the descent, at every conductor where `\frac{n}{2^{j+1}}\log_2\frac{\lvert
> S\rvert}{2^j} < 2\log_2q`.* **Build on §27 — its machine is `⟨any⟩` — but do not build on its base; replace it.**

**The prize is not proved.**

---

## C20. Gate vs Halász: **not two factors of one product formula — two instances of one method at two dual groups**; the shared object is the energy identity, and NS1003 §32(a) is the multiplicative-side Halász input. Our census is **inside** sweep #10's wall, for the same reason C18.3 gave: the line's atoms have no height and no energy bound `[P]` / `[D]`

*Symbolic; nothing computed. Sources: `notes/halasz_w2_proof.md` (`[P]`, parts Lean-checked),
`notes/delta_N_vs_sweeps_10_11.md`, sweeps #10/#11/#18. Parametric; `q = \lvert F\rvert`, polygon size `s`, subset size
`m`, moment order `w`, conductor `N`, degree `h = φ(N)`. No prize constants except the line marked **⟦prize⟧**.*

### C20.1 The verdict: one method, two dual groups `[P]`/`[D]`
Both machineries are the **same three-step move** — *(i) a `2k`-th moment over the dual of a group is exactly an
additive-energy count; (ii) Markov/AM–GM on that moment; (iii) sum up* — run at two different dual groups:

| | gate (C17.1) | Halász (`halasz_w2_proof.md`) |
|---|---|---|
| dual group | `\mathrm{Gal}(ℚ(ζ_N)/ℚ) ≅ (ℤ/N)^×` — **multiplicative** characters of the polygon | `\widehat{𝔽_p^w} ≅ 𝔽_p^w` — **additive** characters |
| moment | `2`nd: `Σ_σ\lvertσα\rvert^2 = h\,μ(α)` | `2w`-th: `Σ_η\lvert P(η)\rvert^{2w} = p^wR_w` |
| the energy | **NS1003 §32(a): `Σ_u\lvertσ_ue_j(T)\rvert^2 = \tfrac n2(R_j − R'_j)`** | `R_w = \#\{2w`-tuples matching in the first `w` power sums`\}` |
| assembler | AM–GM `⟹ \lvert N(α)\rvert ≤ μ^{h/2}` | Markov `+` layer cake `⟹ S = O(p^w/s^w)` |
| conclusion | **pointwise**: *this* `α ∉ 𝔓` unless `μ ≥ q^{2\lvert J\rvert/h}` | **aggregate**: `\max_z\Pr[·] = O(1/s^w)` |
| what it consumes | **integrality** (a norm, a product formula) and a conductor | **nothing arithmetic** — arbitrary `v_a ∈ 𝔽_p^w` |

> **`[P]` The shared object is the energy identity, and the corpus has held both halves since July without joining
> them: NS1003 §32(a) *is* the multiplicative-side Halász input.** Its `R_j − R'_j` ("equal-sum pairs beat
> antipodal-sum pairs") is literally an additive energy of `j`-subset sums, computed as a Galois average — the exact
> analogue of `Σ_η\lvert P\rvert^{2w} = p^wR_w`.

**Are they two factors of one product formula? No `[D]`.** The gate *is* a product formula — `∏_v\lvertα\rvert_v = 1`,
split into an archimedean factor bounded by `μ^{h/2}` and a finite factor `≥ q^{\lvert J\rvert}`; Halász is a Fourier
inversion whose `ξ = 0` term is the annealed `p^{-w}`. The analogy *(archimedean factor ↔ `ξ=0` term; finite factor ↔
the `ξ ≠ 0` resonance)* is structurally right, but **the gate's finite factor is the very event Halász assigns a
probability to, not a factor of Halász's product.** They are not halves of one inequality.
> **What each sees that the other cannot — the orchestrator's suspicion, confirmed and sharpened.** The gate certifies
> **one** relation exactly, and pays for it with integrality: it cannot say how many relations there are. Halász
> bounds the **whole family's** largest fibre, and pays nothing arithmetic: it cannot certify any single sum non-zero.
> **This is the aggregate/pointwise wall again** (`delta_N_vs_sweeps_10_11.md` §3's standing lesson, "aggregate
> survives where pointwise fails, three for three"; §246 item 6; my C19.5(d)).
> **`[D]` The useful corollary: the two partition this lane's obligations.** After C17.2, **(GR_r) is a counting
> statement, so Halász is the right shape for it**; (Inv), (NA₂) and the window stratum are pointwise, so the gate is
> the right shape for those. Neither tool is missing — they were aimed at the wrong halves.

### C20.2 (a) Does the Halász route survive at `r`? **Yes — it never left** `[P]` `⟨any⟩`
There is no transfer question: the theorem is **already a statement over `𝔽_p` for arbitrary `p`**. The `\cos` are
values of additive characters of `𝔽_p`; the analysis lives on the character group, not on the base field.
Its **only** arithmetic input is `R_w` diagonal-exact — *`w` power sums determine `w` points* — valid over any field in
which `1,…,w` are invertible, and **machine-checked in Lean** (`PowerSumRigidity.lean`, `DiagonalEnergy.lean`, 0 sorry).
So the input is `⟨any⟩` for `\mathrm{char} > w`, hence `⟨r⟩` at any large prime.
> **`[P]` Halász is the first aggregate machine in this lane that needs no gate, no conductor and no lift.**

**But it does not replace NS1002 §27's base as I hoped in C19.5, and the reason is C20.1's wall.** O026 §99 is
*pointwise* (`e_j(T) ≠ 0` for this `T`); Halász is aggregate (few `T` are lacunary). **Corrected guidance for Lanes A
and I:** *where the descent uses §99 to certify one record non-zero, only the gate or §99 will do; where it uses §99
to bound a count, Halász supplies it `⟨any⟩` and unconditionally.* Split §27's uses of its base before replacing it.

### C20.3 (b) Fixed-size subsets: already done, cost `(s+1)`, with one hypothesis we fail `[P]`
`halasz_w2_proof.md` §6 carries out the decoupling by **exponential tilting** (Bernoulli `q = m/s`), and the passage is
a tautology, Lean-checked (`TiltedDecoupling.lean`):
> `X_z\,q^m(1−q)^{s−m} ≤ ρ_{\rm tilt}`, so **`Λ_{\max} ≤ ρ_{\rm tilt}\binom sm/\Pr[\mathrm{Bin}(s,q)=m] ≤
> ρ_{\rm tilt}\binom sm(s+1)`.**
**Cost: a factor `(s+1)`** — polynomial, against the `2^{s(1−H(m/s))}` that the naive route through the unrestricted
`±1` sum loses. **The hypothesis is the absorption of `e^{−q(1−q)s/2} ≈ e^{−m/2}` into `O(1/s^2)`**, i.e.
> **`m ≳ 4\ln s`.**
> **⟦prize⟧** at a core, `m = eM = 8` against `s = n' = 128`: `4\ln 128 = 19.4 > 8`. **We fail it by a factor `≈ 2.4`.**
So for small cores on a large quotient polygon the tilted bound degrades to `O(1)`. *(The file's own hypothesis, "rate
bounded away from `0`", is stronger than needed; `m ≳ 4\ln s` is the honest form, and we still miss it.)*

### C20.4 (c) The comparison, run for this programme's object: **inside sweep #10's wall** `[D]`
Our object is the census `Λ_{\max} = \max_γ\#\{T : γ_T = γ\}`, and by M5 `γ_T = −u[T]/w[T]`, so the fibre is
> `\#\{T : \lvert T\rvert = m,\ Σ_{x∈T}(u_x + γ\,w_x) = 0\}` — **exactly sweep #10's `N(T,z)` at `z = 0`, with `w = 1`
> and atoms `v_x := u_x + γ\,w_x ∈ F`.**

| | sweep #10 | `δ_N` (the note that escaped) | **ours** |
|---|---|---|---|
| atoms | arbitrary `r_j` | **subgroup elements** `μ_h`, structured | **`u_x + γw_x` — chosen by the line** |
| energy input | needs `R_k` near-random | published: MRSS, Heath-Brown–Konyagin `[FACT-L]` | **none available** |
| verdict | *partial* | **outside the wall** (easier) | **inside the wall** |

> **`[D]` So our object is *not* outside sweeps #10/#11's `[NOT FOUND]`s the way `δ_N` was.** `δ_N` escaped because its
> atoms were subgroup elements with a published additive-energy bound. **Ours are arbitrary elements of `F`: the line
> chooses them.** At `w = 1` there is no diagonal-exactness to appeal to — `R_1` is the ordinary additive energy of the
> atom set, and it is exactly what a hostile line may inflate.
> **This is C18.3 in Fourier language, and it is the same wall:** *line-dependent coefficients have no height, so the
> gate cannot weigh them; and no energy bound, so Halász cannot average them.* **One obstruction, two vocabularies.**

**Where it *is* outside `[D]`.** For a **comb or monomial line** the atoms are roots of unity — structured — and the
subgroup-energy literature (MRSS; Heath-Brown–Konyagin) applies, exactly as for `δ_N`. That is the termwise case §244
already says escapes. And in the file's own regime the wall is the other one: its theorem needs **`w` fixed** while our
`w` (the codimension, i.e. the rung) is comparable to or larger than `s`, where the file states its own bound is
vacuous — "the higher energies `R_k`, `k > w`, no longer diagonal-exact — the genuine residual".

`[D]` **Net for the lane.** The central limit / Halász direction is real and free (`⟨any⟩`, Lean-checked), and it is
the right instrument for the *aggregate* half of (GR_r) that C17.2 isolated. It does **not** reach the census of a
general line, for the identical reason the mass gate does not. **The instrument to build is the one that gives
line-dependent atoms an energy bound — that, and not a better gate or a better moment, is the single missing input on
this side.**

**The prize is not proved.**

---

## C21. (E-inv) as stated is **false**; the exact exemption is `E(T) ≤ \lvert T\rvert^3` with the fold identity `E(T) = M^3E(C)` and maximal excess `[μ_n:μ_{\lvert T\rvert}]`; and the census's real object is a **weighted** energy whose weights absorb by Vandermonde on `k ≤ w` nodes and **never beyond** — so the missing input is a **node-count** hypothesis, not a weight hypothesis `[P]` / `[X]` / `[C]` / `[S]`

*Symbolic; nothing computed or enumerated. `T ⊂ μ_n ≅ ℤ/n`, `n = 2^m`; `E(T) := \#\{(a,b,c,d) ∈ T^4 : ab = cd\}` (the
multiplicative energy, `=` the additive energy of `T` written additively). Parametric; no prize constants. Lane G owns
the Möbius half — not touched here.*

### C21.1 (b) The exemption, exactly `[P]` `⟨any⟩`
Three statements, all elementary, all field-free (they are statements about the *group*, not about `F`).
1. **The maximum and its equality case.** `E(T) = Σ_sr(s)^2` with `r(s) = \#\{(a,b) ∈ T^2 : ab = s\}`, `Σ_sr(s) =
   \lvert T\rvert^2` and `r(s) ≤ \lvert T\rvert`. So
   > **`E(T) ≤ \lvert T\rvert^3`, with equality iff `r(s) ∈ \{0, \lvert T\rvert\}` for every `s`, i.e. iff
   > `\lvert T\cdot T\rvert = \lvert T\rvert`, i.e. iff `T` is a coset of `μ_{\lvert T\rvert}`** (so `\lvert T\rvert`
   > is a power of two). *This is the whole of "maximal on subgroups", and it is an equality case, not a regime.*
2. **The fold identity — the exemption is a quotient invariant `[P]` (new here).** Let `T` be a union of `k` cosets of
   `H = μ_M`, with quotient set `C ⊂ μ_n/H`, `\lvert C\rvert = k`. A relation `ab = cd` needs `\barā\barb =
   \barc\bard` in the quotient, and then the `H`-parts satisfy `h_1h_2 = h_3h_4·(\text{fixed})`, which has `M^3`
   solutions. Hence
   > **`E(T) = M^3\,E(C)`, so `\dfrac{E(T)}{\lvert T\rvert^3} = \dfrac{E(C)}{k^3}`** — *the energy ratio is invariant
   > under the fold.*
   **Consequence:** a union of cosets is **not** automatically near-maximal — only if its *quotient* is. So the
   exemption list is not "unions of cosets" but "cosets", applied recursively down the chain. *(A union of `k` cosets
   in general position in the quotient has `E(T) ≈ \lvert T\rvert^4/n` — exactly the annealed value.)*
3. **The number a corrected diagonal-exactness must subtract `[P]`.** Against the annealed value `\lvert T\rvert^4/n`,
   > **`\dfrac{E(T)}{\lvert T\rvert^4/n} ≤ \dfrac{n}{\lvert T\rvert} = [\,μ_n : μ_{\lvert T\rvert}\,]`,**
   attained exactly on cosets. **So Halász's step 3 at the plain multiplicative level loses at most the index of the
   subgroup of order `\lvert T\rvert`, and that is the exact correction term.** *(Contrast the moment-curve case, where
   diagonal-exactness makes the loss `O(1)`; here the loss is the index, which is `n/\lvert T\rvert` — large.)*

### C21.2 (a) (E-inv) as stated is **false** `[X]`, and the correct form is in the literature `[S]`
**Counterexample.** Take `T = μ_M ∪ R` with `R ⊂ μ_n` arbitrary, `\lvert R\rvert = ρM`. Then `E(T) ≥ E(μ_M) = M^3` and
`\lvert T\rvert^3 = (1+ρ)^3M^3`, so
> **`E(T) ≥ \lvert T\rvert^3/K` with `K = (1+ρ)^3`, while the exceptional set has size `ρM = \lvert T\rvert(1 −
> K^{-1/3})` — a *constant fraction of `T`*, not `f(K)` points.**
(`ρ = 1`: `K = 8`, exceptional set `= \lvert T\rvert/2`.) **So no bound `f(K)` on the exceptional set can exist**: the
energy of a coset is large enough to carry an arbitrary equal-sized companion. `[X]` on (E-inv) as written.

**The correct form, and its status `[S]`.** What is true is the *large-piece* form: large energy `⟹` **a large subset**
of `T` is contained in a coset progression. That is **Balog–Szemerédi–Gowers `+` Freiman**, and for an arbitrary
abelian group it is **Green–Ruzsa**, *Freiman's theorem in an arbitrary abelian group*, J. London Math. Soc. **75**
(2007) (arXiv math/0505198) — the conclusion being a **coset progression** `H + P`, `H` a subgroup, `P` a proper GAP.
`[S]`, cited not verified.
> **What the chain buys, and what it does not `[D]`.** In `ℤ/2^m` the subgroups form a chain, and by A23 a proper
> symmetric GAP's span is canonically one member of that chain. So the Green–Ruzsa conclusion **collapses**: instead of
> "a coset progression of dimension `d(K)`" one gets **"a coset of some `μ_{2^j}`, plus a GAP whose span is another
> `μ_{2^{j'}}`"** — one chain, no lattice of incomparable subgroups, no zoo of approximate subgroups. *That is a real
> simplification of the statement.* **But it does not shorten the proof:** BSG and the density increment are what
> produce the large piece, and the chain does not replace them. The `2`-adic valuation gives the *spectral* step for
> free — `E(T) ≥ \lvert T\rvert^3/K` forces a non-trivial frequency with
> `\lvert\widehat{1_T}(ξ)\rvert^2 ≥ \lvert T\rvert^2/K − \lvert T\rvert^3/n`, and `v_2(ξ)` names the level of the chain
> — but a single large coefficient is a density increment, not containment.
> **Verdict `[D]`: in the literature, with the chain collapsing the conclusion but not the argument; and the
> exceptional-set form the task proposed must be dropped in favour of the large-piece form.**

### C21.3 (c) The census's real object is a **weighted** energy — and the weights absorb exactly on `k ≤ w` `[P]`
**The correct atoms.** C20.4 read the census at rung one, where the atoms `c_x := u_x + γw_x` are scalars and nothing
is structured. At rung `a` that is wrong: the certificate conditions are `Σ_{x∈T}c_x\,x^j = 0` for `0 ≤ j < a`, so the
atoms are
> **`V_x = c_x·v(x)`, `v(x) = (1, x, …, x^{a−1})` the moment curve on `μ_n` — structure in the *nodes*, freedom in the
> *weights*.** *This is exactly the orchestrator's "energy bound for the roots with arbitrary coefficients".*

The object Halász needs is therefore the **weighted energy**
> **`R^{(c)}_w := \#\{(x_1,…,x_{2w}) ∈ μ_n^{2w} : Σ_{i≤w}c_{x_i}x_i^{\,j} = Σ_{i>w}c_{x_i}x_i^{\,j},\ 0 ≤ j < w\}`.**

**Absorption theorem `[P]` `⟨any⟩`.** Group a tuple by its distinct nodes `y_1,…,y_k` (`k ≤ 2w`), with multiplicities
`m^±_j` on the two sides. The relation says the signed measure `λ_j := c_{y_j}(m^+_j − m^-_j)` has its first `w`
moments zero. The `k × w` Vandermonde matrix `(y_j^{\,i})` has full column rank when `k ≤ w`, so:
> **If `k ≤ w` distinct nodes occur, then `λ ≡ 0`; since `c_{y} ≠ 0` this forces `m^+ = m^-`, i.e. the tuple is
> diagonal. The weights never enter — they are absorbed by Vandermonde, for free, at no cost.**

**And never beyond `[P]` `[X]`.** For `k = w+1` the Vandermonde kernel is one-dimensional and non-zero: choose any
`w+1` distinct nodes `y_j` and let `λ` span `\ker(y_j^{\,i})_{i<w}`. **A line with weights `c_{y_j} := λ_j` realises the
relation.** So there is **no unconditional weighted diagonal-exactness**, and *a hostile line can manufacture the
energy excess by design*. **This is the mechanism behind C20.4's negative, now explicit: the failure is not that the
weights are large, it is that they are free on `w+1` nodes.**

### C21.4 The precise form of the missing input — and it is a *degree* hypothesis `[C]`
The absorption theorem says the weights are irrelevant and only the **node count** matters. So:
> **(WE) `[C]` `⟨any⟩`** — *for the certificates the census actually ranges over, the number of distinct nodes carrying
> a non-trivial weighted relation is at most `w`; equivalently `R^{(c)}_w` is diagonal-exact on that family.*

**This is a hypothesis about spread, not about weights or heights** — and the corpus already proves statements of
exactly that shape, field-free: the **spread inequality** (§205.3: any `k` cliques carry `≤ (k−1)M` points of a rank-`k`
base, `p ≥ ke/(k−1)`), **`μ + k ≤ p`** (§212.4), and Theorem E_k. **So the instrument to build is not an energy bound
at all; it is a node-count bound, and the lane already owns three of them.**
> `[D]` **This closes the loop with C12.3 from the other side.** My audit's verdict was *the wall is degree, not size*.
> The Fourier side now says the same thing about the *other* machine: Halász's weighted input fails for a degree
> reason (too many free nodes), not a size reason (large weights). **Gate and Halász fail on the same object for the
> same reason, and both are repaired by the same kind of hypothesis — a bound on how many distinct polygon points a
> relation may use.** That is the single missing input, stated correctly at last.

**The prize is not proved.**

---

## C22. (WE) made precise: literal (WE) is **false and harmless**; the needed input is a **count**; the pencil gives `0 / 1 / all γ`, Prony makes every relation on `≤ 3w/2` nodes free, overlaps **eliminate the line weights** — and none of §205.3, §212.4, `E_k` implies it (all three are the absorption side). The 'two places of `1−ζ`' reading is **banked, and needs the third place** `[P]` / `[X]` / `[C]` / `[S]` / `[D]`

*Round 14. Symbolic; nothing computed or enumerated. Parametric in `(n = 2^m, w, k, \lvert F\rvert, B)`; no prize
constants. Sources opened by me: `HANDOFF_20260920_DECONV.md`; note §205 (head, item 3), §206.3 (`E_k`), §212, §240.2,
§246.0/.5, §248.3/.4/.6, §250 (all), §162 (one bullet, `:2576`); NS1003 §32(a), §47(a,b), §48(a–c), §99(c–e); O026 §100(b)
and the 'two completions' passage (`:4615–4621`); `PRIZE_PROOF_ROUND348 :17,:20`, `ROUND170 :12,:46–50`, `ROUND82 :18`;
my C12.3, C21. **Anything else cited below is cited from those sources' own attributions and is unverified by me**
(marked `[S]`). **The prize is not proved.***

### C22.0 Insight, first `[D]`
1. **(WE) as written asks for too much and the wrong thing.** At one `γ` the word `c(γ) = u + γd` is an *arbitrary* word
   (every word lies on a line): free on all `n` nodes, not on `w+1`. So literal (WE) is false for a hostile line —
   and it does not matter, because Halász consumes `R^{(c)}_w ≤ C·\text{diag}`, a **count**, not exactness.
2. **The count is already free far past the threshold.** Prony/Sylvester: the last `⌊w/2⌋` nodes of any relation are
   determined by the others *whatever the weights*. So relations on `k ≤ ⌊3w/2⌋` distinct nodes never hurt; the manufactured
   relation at `k = w+1` is the *least* dangerous one. **The open range is `3w/2 < k ≤ 2w`.**
3. **The line's rigidity is real but lives across `γ` and across overlaps, not at one `γ`.** Same `Y`, two `γ`'s `⟹` the
   pencil is rank one on `Y` (carrier`×`envelope). Two relations sharing nodes `⟹` **the line weights cancel** and a pure
   node invariant (a cross-ratio, in general a low-degree rational function with small rational values) is left — and
   *that* has a height and a `(1−ζ)`-adic valuation. **The right next object is the *relation complex* of a word: which
   families of node sets can carry relations simultaneously.** `E_k` is exactly this, in block form.
4. **Disagreement with §250.6's last sentence.** §205.3, §212.4 and `E_k` have the right *shape* and the opposite
   *direction*: they are lower bounds on the node count of a relation (Singleton / dual-MDS distance) and their equality
   case. (WE) is an upper-side statement. They are the absorption half, already used.
5. **A flag for O/R on the model itself.** The census is linear in the **records** (`V_T ∈ H_γ`), and linear in the
   **point multiset** only in its `e_1`-direction; atoms indexed by nodes with `T`-independent weights are exact only
   there (C22.1(iii)). By C12.3 that is once more *the wall is degree*. (WE)/(WE-count) addresses the part linear in
   the points; the rest is (Loc).

### C22.1 (a) The statement, with the weights sorted into line-chosen and forced
**(i) `[P]` `⟨any⟩` The three forms of the certificate condition.** *fold: → §246.0 (primal convention), §205 (`Π_T ⊂ H_γ`);
place: → none (field-free).* Line `f_γ = u + γd` on `μ_n`, agreement set `J`, `\lvert J\rvert = N + a`, `T = μ_n∖J`,
`t = n−N−a`. With `V_TV_J = X^n−1`, `1/V_J'(x) = xV_T(x)/n` on `J`, and `φ_γ(x) := x f_γ(x)`:
> **node form:** `Σ_{x∈μ_n}φ_γ(x)\,V_T(x)\,x^{j} = 0`, `0 ≤ j < a` — **weight `= φ_γ(x)` (line-chosen, affine in `γ`,
> `n` free values at each `γ`) `×` `V_T(x)` (set-forced)**;
> **coefficient form:** `Σ_jS_{i−j}(γ)Λ_j = 0`, `t ≤ i < n−N` — the `a` gap conditions of the key equation
> `S_γΛ_T ≡ Ω \bmod z^{n−N}`; `S_γ = S_u + γS_d` is line-chosen (`2(n−N)` parameters), `Λ_T` set-only, `Ω` and the
> error values `E_x` **forced** (Forney) by `(γ, T)`;
> **flat form:** `V_T ∈ H_γ := \ker(L_u + γL_d)`, `L : F[X]_{≤t} → F^a`; `T` is a certificate for *some* `γ` iff
> `L_uV_T ∥ L_dV_T`, and then `γ_T = −L_uV_T/L_dV_T` (M5's `−u[T]/w[T]` at `a = 1`).
**(ii) `[P]` `⟨any⟩` The relation, exactly.** *fold: → C21.3 / §250.6 absorption; place: → none.* For a nowhere-zero
word `c` and `η = m^+ − m^- ∈ ℤ^{μ_n}` (`\lvert m^±\rvert = w`, `Y := \mathrm{supp}\,η`, `k := \lvert Y\rvert ≤ 2w`), the
relation `Σ_yη_yc_y\,y^i = 0` (`0 ≤ i < w`) says `(η_yc_y)_Y ∈ RS_w(Y)^⊥`, i.e.
> **`c_y = \dfrac{g(y)}{η_y\,V_Y'(y)}` on `Y`, for some `g` with `\deg g < k−w` and no root on `Y`.**
So on `Y` the admissible weights form a `(k−w)`-dimensional family (times finitely many `η`): **codimension `w`
whatever `k` is.** `k ≤ w ⟹ g = 0`: absorption. `k = w+1`: `g` constant, the manufactured relation.
**(iii) `[D]` The model caveat.** §248.6/§250.6's atoms `V_x = c_xv(x)` with `T`-independent `c_x` are the **fixed-atom
model (Model A)**. In the node form of (i) the weight carries `V_T(x)`, which depends on `T`; Model A is exact where the
condition is a subset sum (`e_1`-direction, M5 at rung one; coordinate lines by O026 §109(c) `[S]` as quoted in §246.5).
Everything below is about Model A unless marked.
**(iv) `[X]` Literal (WE) is false in Model A, for a degree-of-freedom reason.** At a fixed `γ_0`, `c(γ_0)` is any word;
choose disjoint `Y_1,…,Y_s`, `\lvert Y_i\rvert = w+1`, `s = ⌊n/(w+1)⌋`, and set `c\rvert_{Y_i} := λ_{Y_i}/ε` (§250.6).
That is `s·w ≤ n` linear conditions on `n` free values. *The line is free on `n` nodes, not `w+1`.*
**(v) `[C]` `⟨any⟩` The statement actually needed.**
> **(WE-count).** *For the words `c(γ)` the census ranges over, the number of non-diagonal relation tuples is
> `≤ C_w\,n^w` (the order of the diagonal `≈ w!\,n^w`), outside an exempt family of coset type.*
`[S]` Halász's bound is linear in `R_w`, so a constant factor there is a constant factor in the concentration bound
(standard; I did not re-open `halasz_w2_proof.md`).

### C22.2 What the pencil and the moment curve give for free
**(i) `[P]` `⟨any⟩` Pencil trichotomy.** *fold: → §190.2 carrier`×`envelope (`[S]`, as quoted in §206.4); place: → none.*
Fix `(Y, η)` and `D_η := \mathrm{diag}(η_yV_Y'(y))`. By C22.1(ii) the relation holds at `γ` iff
`D_η(u + γd)\rvert_Y ∈ RS_{k−w}(Y)` — **membership of a twisted pencil in a short Reed–Solomon code of length `k ≤ 2w`,
with zero errors.** A line meets a linear subspace in `∅`, one point, or entirely. Hence `Γ(Y,η) ∈ \{∅, \{γ_0\}, F\}`, and
> **`Γ = F ⟺ u\rvert_Y = κ g_u,\ d\rvert_Y = κ g_d` with `κ = 1/(ηV_Y')`, `\deg g_u, g_d < k−w`: the line is carrier `×`
> envelope on `Y`** (at `k = w+1`: rank one on `Y`). *A relation owned by the pencil is a local structured line.*
Cost ledger: a relation at one unspecified `γ` costs the line `w−1` of its parameters; owned, `2w`. So a hostile line
affords `≈ 2n/(w−1)` of the first kind, at **different** `γ`'s.
**(ii) `[P]` `⟨any⟩` Average over `γ`.** Each non-owned tuple is a relation at `≤ 1` value of `γ`, so
`Σ_γ\mathrm{ND}(γ) ≤ n^{2w}` and **`\#\{γ : \mathrm{ND}(γ) > C\,w!\,n^w\} ≤ n^w/(C\,w!)`.** *First non-trivial regime:*
**(WE-count) holds for every line at every `γ` outside a set that fits in the budget as soon as `n^w ≤ C\,w!\,B`,
up to owned relations.** Owned relations reduce to a single word: if `u = κg_u`, `d = κg_d` globally, they are the
relations of `κ` at order `w + \max\deg g`.
**(iii) `[P]` `⟨any⟩` Prony: the last `⌊w/2⌋` nodes are determined, whatever the weights.** *fold: → not found in the
lane file or the sections opened (`Prony` occurs in ORTH ×5, Scout ×8, G ×4 — not opened, unverified); place: → none.*
Let `q ≤ ⌊w/2⌋`. If `Y_1 ∪ Y_2` and `Y_1 ∪ Y_2'` (`\lvert Y_2\rvert, \lvert Y_2'\rvert ≤ q`) both carry relations for the
same `c`, agreeing on `Y_1`, subtracting leaves a relation on `≤ 2q ≤ w` nodes, so by absorption `Y_2 = Y_2'`. Hence
> **`\#\{(Y,η) : \lvert Y\rvert = k\} ≤ P_k\,n^{\,k−⌊w/2⌋}`** (`P_k ≤ k^{2w}` patterns), and with `k_0` diagonal nodes
> (`2k_0 + k_1 ≤ 2w`) **`R^{(c)}_w ≤ \text{diag} + C_w\,n^{⌈3w/2⌉}` for every nowhere-zero `c`**; tuples on
> `k ≤ w + ⌊w/2⌋` distinct nodes contribute `O_w(n^w)`.
`[X]` on my C21.4 and on §250.6's "one node past it": the threshold for *existence* is `w+1`, the threshold for *harm*
is `⌊3w/2⌋+1`. Combinatorial twin: the sets in one fibre of `A ↦ Σ_Ac_yv(y)` pairwise satisfy `\lvert A△B\rvert ≥ w+1`
— a constant-weight code, Johnson-bounded by `\binom{n}{t+1}/\binom{w}{t+1}`, `t = ⌊(w−1)/2⌋`.
**(iv) `[P]` `⟨any⟩` Disjoint fibres obey the parameter count exactly.** If `A_1,…,A_L` are pairwise disjoint `w`-sets
in one fibre, the `(L−1)w` linear conditions on `c` are independent (a dependency `Σ_ig_i(1_{A_i} − 1_{A_1}) = 0`,
`\deg g_i < w`, gives each `g_i` `w` roots), so `L ≤ n/w`. For `c ≡ 1` fibres are always disjoint (`V_A − V_B` is a
non-zero constant), which recovers the max-fibre loss `n/w = [μ_n:μ_w]` of C21.1(iii).

### C22.3 (c) The first regime where it is a theorem, and the obstruction exactly
**(i) `[P]` `⟨0⟩` Weights in a field linearly disjoint from `ℚ(ζ_n)`.** *fold: → C12.3 (a linear condition descends the
tower), Lam–Leung / O026 §139 (C4.2), C19.2 (`R^{rel}` iterated); place: → NS1003 §65 shell closure `[S]`.* Let
`K ⊂ F`, `[K(ζ_n):K] = n/2`, `c ∈ (K^×)^{μ_n}`, window `[s_0, s_0+w)` (carrier `x^{s_0}`), and cancel the common part of
`m^±` (mass `w' ≤ w` a side). Each odd exponent forces `λ_x = λ_{−x}` (`λ = ηc`; `\{ζ^v\}_{v<n/2}` is a `K`-basis); each
even one folds, `Σλ_xx^{2j} = 2Σλ'_yy^j`, halving support and mass. A window of length `w` contains every `2`-adic
valuation `s < L := ⌊\log_2w⌋`, so the descent runs at least `L` steps. Therefore
> **a non-diagonal relation exists only if its reduced mass is `w' = 2^L`, the window holds exactly one multiple
> `j_02^L` of `2^L` with `j_0` even (or `0`), and then `η = 1_{aμ_{2^L}} − 1_{bμ_{2^L}}` with `(a/b)^{2^Lj_0} = 1`,
> `c` constant up to sign on the two cosets. Node count `2^{L+1} > w`; number of such tuples `≤ (w!)^2(n/2^L)^2`.**
So **for rational weights and for monomial carriers at *every* window shift, (WE-count) holds with the coset exemption,
and nothing lives at `w < k < 2^{L+1}`.** (The shift costs nothing here because the condition is linear in the points;
§249's shifted-window difficulty is about records, which are not.) Hostile weights must be **`ζ`-entangled**.
`⟨r⟩`: `[K(ζ_n):K] = 1` for `K = 𝔽_r`, so this proof has nothing to act on — §240.2 verbatim.
**(ii) `[P]` `⟨any⟩` Overlap eliminates the line.** *fold: → `E_k`'s proof (§206.3: "all the `V_{D_y}` lie in one
pencil") — the same elimination in block form; place: → none.* If `(Y,η,g)` and `(Y',η',g')` are relations of one word
and `Z = Y∩Y'`, dividing C22.1(ii) for the two gives, on `Z`,
> **`\dfrac{η_z}{η'_z} = \dfrac{g(z)\,V_{Y'∖Z}(z)}{g'(z)\,V_{Y∖Z}(z)}` — `c` has cancelled**: a rational function of degree
> `≤ 2k−w−\lvert Z\rvert−1` takes rational values of height `≤ w` at `\lvert Z\rvert` points of `μ_n`.
**(iii) `[P]` `⟨0⟩` Threshold overlap rigidity.** *fold: → note §162 (`:2576`: leaf criterion, `\lvert`cross-ratio`\rvert`
determined by the leaf vector; Bass/Ennola `[S]`) — the lemma below is its rational case; place: → NS1003 §99(c)
(`𝔭` the only prime over `2`, `N𝔭 = 2`).* Take `k = w+1`, `Y = Z∪\{a\}`, `Y' = Z∪\{b\}`, `a ≠ b`. Then
`(z−b)/(z−a) = ρ\,η_z/η'_z` on `Z`, so for `z ≠ z'` in `Z` the cross-ratio
`x = \frac{(1−b/z)(1−a/z')}{(1−a/z)(1−b/z')}` is **rational**. Each `1−ζ^u` is a unit outside `𝔭 = (1−ζ)` with
`v_𝔭 = 2^{v_2(u)} ≤ n/2`, so `x = ±2^j` with `j·n/2 = v_𝔭(x)` and `\lvert v_𝔭(x)\rvert ≤ n−2`: `j ∈ \{0,±1\}`; the
permuted cross-ratios are rational too, which leaves
> **`x ∈ \{−1, 2, ½\}`: a rational cross-ratio of four points of `μ_{2^m}` is harmonic.**
Three points of `Z` would need three pairwise ratios in `\{−1,2,½\}` multiplying consistently, which is impossible. So
> **for `w ≥ 3`, over any field of characteristic `0` and for *any* weights, no two distinct threshold relations share
> `w` nodes.** *This is the first place the `(1−ζ)`-adic valuation weighs something the gate cannot — and it can only
> because the line weights were eliminated first.*
`⟨r⟩` `[D]`: the statement becomes "`x ≡ q \bmod 𝔓`, `q` of height `≤ w^2`" — an `8`-term sum of mass `≤ 8w^4` at
conductor `n`, inside the gate iff `(n/2)\log_2(8w^4) < 2\log_2r` (C12.1 with `\lvert J\rvert = 1`). Beyond that it is an
instance of (K).
**(iv) `[C]` The obstruction, exactly.** What is **not** proved: for `ζ`-entangled weights,
> **(WE-count)** *`\#\{(Y,η) : 3w/2 < \lvert Y\rvert ≤ 2w\} ≤ C_wn^w`* — equivalently (`k = 2w`, `η = ±1`) a collision bound
> for the weighted subset-moment map `Φ_c : A ↦ Σ_Ac_yv(y)` on `w`-sets. Proved: `n^{⌈3w/2⌉}` (C22.2(iii)). Parameter
> heuristic: `(n/w)^2` (C22.2(iv), a theorem for disjoint fibres). **The gap is the rank of the linear system
> `\{(1_{A_i} − 1_{A_1})x^j\}` when the sets overlap in `≤ (w−1)/2` points — a partial-design question on `μ_n`.**
In that range `g` has `k−w > w/2` free coefficients, the elimination of (ii) has degree `≥ w/2`, and neither Prony nor
the valuation argument closes. `[D]` The mechanism to try is (ii)+(iii) at higher degree: *many* overlapping relations
force the eliminated rational functions into one pencil — the inequality version of `E_k`.

### C22.4 (b) The three owned node counts against (WE)
| statement | what it is, in C22.1(ii)'s terms | implies (WE)? | regime / loss |
|---|---|---|---|
| **§205.3** spread `[P]` `⟨any⟩` | a word with `M−1` vanishing moments has `≥ M` points: **absorption with `w = M−1`**, block form. Its weights are `g(x) = b_{π(x)}a_x`: `b_y` chosen (`\lvert S\rvert ≤ k` parameters), `a_x` set-forced | **the free half only** (`k ≤ w ⟹` diagonal), lossless | says nothing for `k > w`. *Useful by-product:* in the comb model the chosen weights are `\lvert S\rvert`, not the node count `≥ M` — so manufacturing costs conditions on `T`, not on the line |
| **§212.4** `μ + k ≤ p` `[P]` `⟨any⟩` | two root counts (fast columns vanish on full-error labels; error rows on fully agreeing ones): a relation with rank data `(μ,k)` occupies `≥ μ+k` partial cliques | **no** — again a lower bound on node count | gives the parameter ledger (`k ≤ e`, `μ ≤ p−e`) for the comb model and nothing on the upper side |
| **Theorem `E_k`** `[P]` `⟨any⟩` | equality in §205.3: **every** `k`-set of partial labels carries a threshold relation with no zero coordinate — the manufactured relation, saturated; proof `=` overlap elimination (C22.3(ii)) `⟹` one pencil `⟹` cosets of `μ_{M/k}` | **(WE-count)-with-exemption, in the saturated regime only** | needs exact equality and `p ≥ 2k`; total loss off it. The stability version is what §206.4(ii) already asks for |
`[D]` **Verdict.** None implies (WE). All three are Singleton-type lower bounds or their equality case. What they do
supply is the *template*: in the comb model the weights are forced up to `\lvert S\rvert` parameters, so a threshold
relation is a constraint on `T`, and saturation of such constraints is rigid. (WE-count) for hostile weights is the
same statement with the forcing removed — which is why it needs C22.3(ii) in place of `E_k`'s pencil step.

### C22.5 Task 2 — the 'two places of `1−ζ`' reading
**(a) `[S]` Already banked — credit.** *Opened by me:* **NS1003 §99(c)** states it exactly — `𝔭` the only prime over `2`,
`N𝔭 = 2`, `N(x) = ±2^{v(x)}m`, `Σ_a\log_2\lvertσ_a(x)\rvert = v(x) + \log_2m` — and **§99(e)** draws the orchestrator's
conclusion and its limit: *"the `2`-adic content of a record is its total archimedean size over the Galois orbit minus
its odd part"*; **NS1003 §47** ("Parseval **is** the ramified residue": `\mathrm{mean}\lvertσx\rvert^2 ≡ x \bmod 𝔭`, the
two faces meet exactly in the mod-`2` shadow, and that is a *warning*); **O026 §100(b)** (the product formula as a
counting principle) and O026 `:4615–4621` (*"the same polynomial, two completions, one product formula"*;
`THE_BAND_THEOREM.md` named there, not opened). Archimedean side, from Lane I's pointer, opened: **ROUND348 `:17,:20`**
(uniform expansion, Lyapunov exponent `\log2`; the domain as backward orbit, Brolin–Lyubich equidistribution, Fekete
points, `\mathrm{disc}(x^n−1) = ±n^n`), **ROUND170 `:12,:46–50`** (`T_2` on the involution quotient, Chebyshev–Lobatto
nodes), and **ROUND82 `:18`** — the logistic/Lorenz form filed *spent and negative* ("no strange attractor").
**Nothing in the reading is new; NS1003 §99(c),(e) is the owner.**
**`[X]`/`[P]` One correction to it.** *fold: → NS1003 §99(c); place: → all three.* There are **three** kinds of place,
and the two machines do not sit at "the two places of `1−ζ`". The depth law is `𝔭`. The mass gate is archimedean
**against an odd split prime**: `\lvert N\rvert < r ⟹ r ∤ N`. The product formula ties them as
`Σ_{arch} = v_𝔭\log2 + \log m`, and the programme's target — (E4), (K), (GR_r) — is `m`, the **third** place. Gate and
depth law balance one another only on `S`-units (`m = 1`: NS1003 §99(c)'s small walls `[M]` there). Consistent with
C20 (gate vs Halász: one method at two dual groups, *not* two factors of one formula): gate vs depth law **is** one
formula, with the odd part as its defect.
**(b) `[P]`/`[D]` Do line-dependent coefficients have a `(1−ζ)`-adic profile a carry count could weigh? No — a clean
negative, with one exception.** *fold: → §246.5, C18.3; place: → `𝔭`.* §246.5's "no height" means *no a-priori bound*:
the adversary chooses the coefficient. The same adversary chooses its `𝔭`-adic valuation — §250.6's construction
`c_{y_j} := λ_j/ε_j` sets any profile at will, and over a transcendental extension of `ℚ(ζ_n)` there is no canonical
valuation at all. The depth law weighs `e_j(T)` because its coordinates `N_j(v)` are **counts** (Kummer's carries are
about binomials); a line coefficient is not a count. **So carries cannot weigh what the gate cannot.**
**The exception is C22.3(ii)–(iii):** quantities from which the line has been *eliminated* are set-only, have both a
height and a valuation, and there the valuation is strictly the better instrument — no conductor restriction, no norm
bound, only `\lvert v_𝔭\rvert < n`.
**What survives to `⟨r⟩` `[P]`/`[D]`.** Of the valuation: **nothing** — `2`, `1−ζ` and `1+ζ` are units in `𝔽_r`; the fold
`(1−ζ)(1+ζ) = 1−ζ^2` survives as an identity and as a symmetry, with no size attached (§240.2). What survives is
(1) every `⟨any⟩` item above — the pencil trichotomy, Prony's `n^{⌈3w/2⌉}`, disjoint-fibre independence, the overlap
elimination; (2) the chain `v_2(u)` of the *exponent*, i.e. the subgroup lattice, which is group structure and not
arithmetic of the field; (3) each `⟨0⟩` rigidity statement, as an instance of (K) with an explicit short sum — inside
the gate only under C22.3(iii)'s inequality.

### C22.6 Status
Proved here: C22.1(i),(ii),(iv); C22.2(i)–(iv); C22.3(i)–(iii); the verdict table. Conjectural: (WE-count) for
`ζ`-entangled weights in `3w/2 < k ≤ 2w`. Retracted: literal (WE) as the needed input (C21.4), "the weights hurt one
node past the moment order" (harm starts at `⌊3w/2⌋+1`). Not checked against the corpus beyond the sources listed in the
header: the Prony count and the rational-cross-ratio lemma — **for the scout before anything here is integrated.**
**(WE-count), (Loc), (Inv) over `ℚ`, (K), (★′) are open; the prize is not proved.**

### C22 addendum (insight round; no new computation — the counts below are C22's own toy numbers re-read) `[P]` / `[X]` / `[D]`
*Inputs not opened by me, hence unverified: G27 (Frégier / Theorem O reading, `R_2 ≤ 5D_2`), A25 (normal form, primitive
accidents), Theorem O itself (note §0–§3). Opened: my C13.4, note §241.1.* **The prize is not proved.**
**(a) `[P]` `⟨0⟩` Yes — and the harmonic lemma is the mirror family at its smallest instance.** In C22.3(iii),
`φ(z) = (z−b)/(z−a)` and `x = −1` means `φ(z') = −φ(z)`: `z, z'` are a pair of the involution **whose fixed points
`a, b` are polygon points**, i.e. the chord `zz'` passes through the pole `P` of the chord `ab` (Frégier with `P` on
two tangents; `x = 2, ½` are the same quadruple re-ordered). If `b = −a` then `z' = a^2/z`, the mirror of `z` in the
diameter. Count check against C22's private numbers: (diameter, mirror pair) in either role gives
`2·(n/2)·2·(n−2) − 4(n/2) = 80, 416, 1856` ordered quadruples at `n = 8, 16, 32` — **exactly** the measured totals. So
`[T]` (n ≤ 32) / `[C]` (all `m`): **the harmonic quadruples of the `2^m`-gon are precisely "a diameter plus a chord
perpendicular to it"** — A25's smallest accident and G's mirror family. `[X]` But Theorem O's census does **not** bound
overlapping threshold relations, and is not needed: a relation requires *all* of `Z` to have pairwise-rational `φ`-values,
which already forces `\lvert Z\rvert ≤ 2`; concurrency at `P` allows many chords whose `φ`-ratios are irrational. Mine is
the sub-case "`P` a pole of a polygon chord, and rational"; it is stronger than, not a corollary of, the census.
**(b) `[D]` `⟨any⟩` The geometric reading exists and is a correspondence, not an involution.** For the eliminated `ψ` of
degree `D` (C22.3(ii)), `ψ(z) = qψ(z')` is a `(D,D)` correspondence `C_q` on the conic. `q = 1`: the fibres of `ψ`, a
`g^1_D` — `E_k`'s pencil. `q = −1`: symmetric, so the chords `zz'` **envelope a curve of class `D`**; at `D = 1` that
curve is a point and this is concurrency. Other rational `q`: non-symmetric, no envelope. Bézout on `ℙ^1×ℙ^1` bounds
two such correspondences by `2DD'` common pairs — a bound in `w` alone — but it does not bite: *every* pair lies on
some `C_q`, and the hypothesis is only "`q` in a set of size `P_w`", which gives the trivial `\lvert Z\rvert ≤ D·P_w`.
**The arithmetic step (valuation of a cross-ratio) extends to degree `D` iff the roots of `g, g'` are polygon points
or `g` is constant**; for `ζ`-entangled weights they are not, and `ψ(z)/ψ(z')` is then no product of cyclotomic units.
That is the obstruction of C22.3(iv) in this vocabulary — a clean negative for the open range.
**(c) `[P]`/`[X]` `⟨r⟩` What I verified was a TRANSFER, never non-existence.** C13.4 + the floor of §241.1 prove:
*the twelve-term `D` of a concurrence, one conductor down, has mass `≤ 72 < q^{2/h}`-floor, so `D ≡ 0 \bmod 𝔓 ⟹ D = 0` in
`ℤ[ζ]`.* (C-res) is a merge-count condition (linear algebra mod `2n'`) that keeps the mass under the floor; it says
nothing about whether `D = 0` has solutions. So the correct reading of §241.1's "holds over `𝔽_r` **as over `ℚ`**" is
> **`\{`concurrences over `𝔽_r\} = ` reduction of `\{`concurrences over `ℚ\}`** — *if (Inv) is false over `ℚ` on Theorem
> O's families, it is false over `𝔽_r` on exactly their reductions and nowhere else; (Inv′) transfers verbatim.*
`[X]` §241's headline "(Inv) closes over `𝔽_r`" and the handoff's "closed over `𝔽_r`" are therefore wrong **as
non-existence** and right as **"no new concurrence mod `r`"**, which is what (K) asks. Two dependencies to re-audit:
the conductor descent is G's sheet-parity split (never verified by me — §241.1 says so); and the "multiplicity cap `3`"
quoted there is now (Inv′)'s own conclusion — the transfer does **not** need it (`72` clears the floor uncapped).
**On the synthesis `[D]`.** (1) Agreed, and it is the same lesson as C22.0.1: Halász eats counts. (2) **Half agreed:**
"involutions of the conic" is the common object **at order two only** (threshold, `D = 1`), where nothing is open on my
side. My open range has `D > w/2`, where the object is a `(D,D)` correspondence and the involution picture gives no
leverage. The unification is real at the bottom and should not be advertised above it.

---

## C23. The squeezed-window toy experiment: in every family covered the toy `K_L` is `≤ 2.19` and its twist part is a **stable `+0.24…0.25\,C_1`** — no pivot at prize-like slack; the prime-specific part splits into **short-sum accidents that the norm floor switches off exactly** and **pencil accidents that the floor never reaches and that cost the *folded* codimension, not `a−1`**; and at small `q` the prime more often **removes** bad `γ` (merges) than adds them `[T]` / `[M]` / `[P]` / `[D]`

*Round 15, at the user's request. Exact arithmetic, `n ≤ 32`; toy checks, never a proof step. Banked harness:
`experiments/ns1011_squeezed_window.py` (T0–T3, `ALL PASS`, 9 s; `--n32` 43 s). Private scratch scripts produced the
tables. Sources opened by me: `experiments/badgamma_hunt.py` (docstring), chain note §0 and §3,
`notes/o026_scripts/pipencil.py`. Not opened, hence unverified: O026 §157/§162–§164, A26, G27, Theorem O.
**The prize is not proved.***

### C23.0 Insight, first
1. **No pivot trigger.** Worst measured toy `K_L`: `1.238` at `(16,8,3)`, `2.19` at `(32,16,5)`, `1.253` at `(32,16,3)` —
   all below the prize slack `13.28`. At slack `1.05` the threshold is exceeded in all three settings, at `1.5` and `2`
   only at `(32,16,5)`, at `4` and `13.28` nowhere. **This is a maximum over the families of C23.2, not over lines.**
2. **`K_L` has two parts that behave differently.** Layer 1 is a closed form in the number `ρ` of carrier roots,
   `K_1(ρ) = [\binom{n'}{k'−1} − \binom{n'−ρ}{k'−1}]/C_1 ≤ n'/(k'−1)` (T2's `2.03` at the prize), reproduced exactly at
   `ρ = 1,2,3`. The twist part is `+5/21 = 0.238` at `n' = 8` and `+1266/5005 = 0.253` at `n' = 16`: **stable in `n'`.**
3. **Twists are paid for by merges.** Every twist-bearing line found has a collapsed layer 1 (`26 = 16+10`,
   `21 = 9+12`, `6271 = 2030+4241`). With three roots the twist-rich line drops to `32`, below the generic `46`.
   Nothing found has full layer 1 *and* many twists; that trade-off is the object Step B should bound.
4. **Two kinds of accident (Q2).** *Short-sum* (two-term lines): minors of mass `4` or `6`, a **finite** prime set, the
   same set at `n = 16` and `n = 32` (they live at the folded conductor), and gone once `q^{4/c} >` mass — the floor is
   sharp. *Pencil* (carrier lines): masses `8 … 10^8`, the floor never bites at toy primes; every accident set at
   `(32,16,5)` is `μ_2`-periodic minus the hole and has **exactly one** non-zero minor, so the law is `≈ X/q`
   (`X ≈ 1–2·10^3`), not `\binom{n}{t}/q^{a−1}` — accidents beat the naive first moment by `10^2–10^4`.
5. **The Proth direction is not monotone.** Accident primes are the prime divisors of finitely many norms:
   `241, 257, 337` are clean for the two-term line while `353, 577` are not. And the prime's commonest effect at small
   `q` is *negative*: merges pull the integer carrier line to `16–20` below its characteristic-`0` value `21`.

### C23.1 The object `[P]` `⟨any⟩` (not redefined)
*fold: → chain note §0 ("Certificates"), `badgamma_hunt.py`; place: → none.* Def. 4.3 as the campaign audited it: for
a line `u + γw` on `μ_n`, code `= F[X]_{<N}`, rung `a`, `t = n−N−a`,
> `BAD(u,w;a) = \#\{γ ∈ 𝔽_q : ∃\,T,\ \lvert T\rvert = t,\ (φ_u + γφ_w)(X^jV_T) = 0\ ∀j < a,\ (φ_u(X^jV_T))_j, (φ_w(X^jV_T))_j`
> not both zero`\}`, `φ` the syndrome functional, `σ_i = Σ_xf(x)x^{i+1}`, `i < n−N`.
The engine enumerates **every** `t`-set (depth-first, syndromes updated by `s'_j = s_{j+1} − xs_j`), so the count is
exact **for the given line**. `[T]` It equals a brute-force evaluation of Def. 4.3 (all `S`, all `γ`, Lagrange) at
`(8,4)`, `a ∈ \{2,3\}`, `q ∈ \{17,41\}` (harness T0). *What the banked harnesses count:* `badgamma_hunt.py` counts this
same object for sampled lines; O026's scripts count folded pierced pairs / distinct certificates of one pencil, not
`BAD` of a position-space line.

### C23.2 Design in symbols, and the families covered
`M = M_h = 2^{⌈\log_2a⌉−1}`, `n' = n/M`, `k' = N/M`, `C_1 = \binom{n'−1}{k'−2}`, critical rung `a = M+1`; threshold
`B = s·C_1`, `s ∈ \{1.05, 1.5, 2, 4, 13.28\}`; measured quantity `K := \max BAD/C_1`. Settings: `(16,8,3)` and
`(32,16,5)` (`C_1 = 21`), `(32,16,3)` (`C_1 = 5005`, `q = 268435649`). `n = 64` is **not covered**
(`\binom{64}{23}` sets). **Carrier lines:** `u = c(x)U(x^M)`, `w = c(x)W(x^M)`, `c = ∏_{r}(x − ζ^r)`, `\deg c ≤ M−1`;
in syndromes `σ_{Mi+j} = c_{M−1−j}s_i`. Families: (F1) all two-term lines; (F2) ternary comb lines without carrier root
(`3240` spans `×M`); (F3) generic folded `(U,W)` with `ρ = 1,2,3` roots in distinct cliques; (F4) structured folded
functionals — units `e_i`, evaluations at the `2n'`-gon (deep holes at the twist level), and `b + ζ_{2n'}^kb'` —
all `basic × any` pairs plus `60 000` sampled pairs at `(16,8,3)` (`121 180` lines), the top of them lifted to `n = 32`;
`48` `π`-shaped lines at `(32,16,3)`; (F5) an evolutionary search over **all** `𝔽_q`-lines at `q = 97, 257, 1153`
(weak adversary: it never left its seed). **Not covered:** hub lines with three or more functionals, Theorem-O /
altitude and reflection families as such, A26's tower-filter lines as such (two-term lines probe record gaps only),
carriers with an off-polygon factor, `ρ > 3`, lines with no characteristic-`0` model other than (F5).

### C23.3 Q1 — the toy `K_L` `[T]`/`[M]`
| `(n,N,a)` | `n',k'` | `C_1` | line | `BAD` | `K` |
|---|---|---|---|---|---|
| `(16,8,3)` | `8,4` | `21` | generic carrier, `ρ = 1` | `21` (21 certificates) | `1.000` |
| | | | best of (F4): `φ_1 = \mathrm{ev}` at an odd point of the `16`-gon, `φ_2 = e_0 + ζ^3e_3` | `26 = 16 + 10` (layer 1 `+` twists) | **`1.238`** |
| | | | (F1) max `4`; (F2) max `6`; (F5) best `21` | | `≤ 1` |
| `(32,16,5)` | `8,4` | `21` | generic, `ρ = 1, 2, 3` | `21, 36, 46` | `1, 1.71,` **`2.19`** |
| | | | same `π`-shaped line, `ρ = 1`; `ρ = 3` | `26`; `32` | `1.238`; `1.52` |
| | | | the `22 = 21+1` line of `n = 16`, `ρ = 3` | `43` | `2.05` |
| `(32,16,3)` | `16,8` | `5005` | generic, `ρ = 1` | `5005` | `1.000` |
| | | | best of `48` `π`-shaped (`\mathrm{ev}_1 \mid e_0 + ζ^7e_7`) | `6271 = 2030 + 4241` | **`1.253`** |
Neighbouring rungs at `(16,8)`, max over (F3)+(F4): `a = 2: 80`, `3: 26`, `4: 4`, `5: 3`, `6: 1` — the staircase, with the
ternary values `(3^{n/4}−1)/2 = 40` and `(3^{n/8}−1)/2 = 4` on two-term lines `[S]` (memory: R365).
`[T]` **The fold transports the count:** the same folded line gives `26` at `(16,8,3)` and at `(32,16,5)`, `21` at both.
| slack `s` | `(16,8,3)`: `26` vs `21s` | `(32,16,5)`: `46` vs `21s` | `(32,16,3)`: `6271` vs `5005s` |
|---|---|---|---|
| `1.05` | **exceeded** | **exceeded** | **exceeded** |
| `1.5` | ok | **exceeded** | ok |
| `2` | ok | **exceeded** (`46 > 42`) | ok |
| `4`, `13.28` | ok | ok | ok |
`[D]` Growth with `n`: layer 1 grows with `M` (more roots) and saturates at `n'/(k'−1)` — `2.67` at `n' = 8`, `2.29` at
`16`, `2.03` at the prize; the twist part did not grow from `n' = 8` to `16`. Whether twists can sit on a *full*
layer 1 with `ρ = n'` is untested and is the one way this table could understate `K_L`.

### C23.4 Q2 — the prime sweep `[T]`/`[M]`
Classification: a certificate `(T,γ)` is **structural** iff all `2×2` minors of `[φ_u(X^jV_T), φ_w(X^jV_T)]_{j<a}`
vanish in `ℤ[ζ_n]` (exact), else an **accident**; mass `= Σc_i^2` of a non-zero minor; floor `q^{4/c}`, `c` the conductor
the minor lives at. All `q ≡ 1 \bmod n`, `q < 2100` (`n = 16`; `36` primes) or `< 3300` / `< 1300` (`n = 32`), plus
`65537`, `1179649`.
| line | `q` | `BAD` | structural `γ` | accident `γ` (sets) | `q^{4/c}` | accident masses |
|---|---|---|---|---|---|---|
| two-term `(e_0,e_2)`, `(16,8,2)` | `17` | `16` | `16` | `0` (`384`) | `2.03` | `4–6` |
| | `97` | `56` | `40` | `16` (`80`) | `3.14` | `4–6` |
| | `113`, `193`, `353`, `577` | `40, 48, 48, 48` | `40` | `0, 8, 8, 8` (`16` each) | `3.26–4.90` | `6` |
| | every other `q` incl. `65537`, `1179649` | `40` | `40` | `0` | `≥ 3.94` | — |
| two-term `(e_0,e_4)`, `(32,16,4)` | `97`, `193`, `353`, `577` | `72, 56, 48, 48` | `40` | `32, 16, 8, 8` | `c = 16`: `3.14–4.90` | `4–176`, `6–32`, `6`, `6` |
| | every other `q` | `40` | `40` | `0` | | — |
| `π`-shaped, `(16,8,3)` | `17`; `97`; all `q ≥ 113` | `15; 25; 26` | `15; 25; 26` | `0` (`1` set at `17`) | | `1800–6328` |
| `π`-shaped, `(16,8,2)` | `97, 113, 193, 257, …, 2017` | `43, 42, 34, 36, …, 33` | `31–32` | `12, 10, 2, 4, …, 1` | `3.1–6.7` | `40–16736` |
| integer carrier, `(16,8,3)` | `17, 97, 113, 241, 257, 449`; others | `15, 19, 16, 20, 19, 20`; `21` | `= BAD` | `≤ 1` | | `550–70704` |
| `π`-shaped, `(32,16,5)`, `ρ = 1` | `97, 193, 257, 353, 449, 577, 673, 769, 1153` | `45, 31, 32, 29, 27, 28, 27, 28, 27` | `25–26` | `20, 5, 6, 3, 1, 2, 1, 2, 1` | | `8–1144` |
| | `641, 929, 1217, 1249, 65537` | `26` | `26` | `0` | | — |
| integer carrier, `(32,16,5)`, `ρ = 3` | `97 … 1249` | `38–47` | `37–46` | `≤ 2` | | `5900–1.8·10^8` |
| | `65537`; `1179649` | `45` (one merge); `46` | `45`; `46` | `0` | | — |
`[T]` **Threshold claim: no accident has mass below `q^{4/c}`** — true for every accident certificate classified
(`≈ 14\,000`, of which `12\,602` come from `q = 257`, where the integer line degenerates), as AM–GM requires. **It is
sharp only for short sums:** two-term accidents stop at `q = 577 < 6^4`; for pencil lines the smallest mass over floor
is `19.6`, and accidents persist to `q = 2017` (`n = 16`) and `q = 1217` (`n = 32`).
`[M]` **The accident law for a carrier line is folded.** At `(32,16,5)` every accident set is a union of
`μ_2`-cosets minus the hole, with exactly one non-zero minor. Observed sets `× q ≈ 2200, 970, 1800, 1400, 2300` at
`q = 97, 193, 257, 353, 1153`: a codimension-**one** law `≈ X/q`, against the naive `\binom{32}{11}/q^4 = 1.5, 0.09,
0.03, 0.008, 7·10^{−5}`. *The accidents are layer-2 objects — and that is where (K-a) says they should be.*
`[M]` **Excess over characteristic `0`:** largest seen `72` vs `40` (two-term, `q = 97`) and `45` vs `26`
(`π`-shaped, `q = 97`); at large `q` the largest is `47` vs `46` (`q = 1217`). **Deficit:** merges remove up to
`5` of `21` and `8` of `46`.

### C23.5 The symbolic statements these test, and honest scope `[D]`
- T2 / Step B layer 1: `K_1(ρ)` — confirmed at `ρ ≤ 3`, `n' = 8`. Step B layer 2: a twist part of `≈ 0.25\,C_1` on a
  one-root line; the chain note's `π`-pencil figure (`1.82\,C_1`) is for a different `ρ` and was not reproduced.
- Note §241.1 / §227 floor: confirmed as a *necessary* condition everywhere, *sufficient in practice* only for
  short sums. C12.3's "the wall is degree, not size" is visible directly: pencil minors are far above any floor.
- C13.4 / (K-a): accidents of comb lines are codimension one at the fold. At the prize `X/r` is what (K-a) must
  bound; the toy says the right `X` is the layer-2 candidate count, not `\binom{n}{t}`.
- **Scope.** Exact per line; a maximum over C23.2's families only. `n ≤ 32`. One structured vocabulary. The evolutionary
  search is not evidence of a global maximum. The prize-like settings have `n' ≤ 16`, where `n'/(k'−1)` is *larger*
  than at the prize, so the toy is if anything pessimistic for layer 1 and uninformative for `ρ = n'` twists.
**Step B, (★)/(F), (K), (K-a), (★′) are open; the prize is not proved.**

---

## Round 5 (2026-09-27) — C24–C28: attribution; the barrier as a theorem and the three separators priced; **the twist test is the horizon prime**; the horizon lemma; the final theorem over `𝔽_q` with an accident budget; route, needs, and a proposed chain `[P]` / `[T]` / `[D]` / `[C]` / `[X]`

*Symbolic only; nothing was run. Read for this round: the round-5 brief and its addendum (Q4); `notes/lanes/README.md`; this
file's state block, C3, C10, C12.1, C16, C17.2, C23; image note §83, §84, §86 (the rest of §79–§87 by title and by the brief
only); core note §15 (E0–E7). Numbers from harnesses are the brief's or the notes' and are marked `[T]`; hand arithmetic is
shown. Prize numbers only in lines marked ⟦prize⟧. Field tag `⟨r⟩` `=` over a prime field `𝔽_q`, `q ≡ 1 \bmod n`, at a named
prime. **The prize is not proved.***

**State of the lane, addendum (round 5).** Proved here: the minor ideal `I_S` and its three symmetries (C25.2); *the twist test
at `𝔭` is membership of `I_S` in the horizon prime `𝔭_h𝒪_0`* (C25.3), with the floors `q^{8/n}` (mirror), `q^{4/n'}` (twist orbit),
`\lVert·\rVert_∞ ≥ q` (full Galois orbit); the average accident law (C25.5); **the horizon lemma** at period `M/2`, rung `M`
(C26.2) — a set of sub-period shape is a certificate over a field iff its base is, with the same `γ`, over **every** field;
the conditional final theorem with an accident budget (C26.1). Retracted: the literal finite-flat form of (GR_r) (C17.2) `[X]`
(C26.4); any reading of C23.4's "every accident set is `μ_2`-periodic" as a law `[X]` (C24). Open: (GR_r) in the counted form;
the horizon lemma at the other sub-periods and at rung `M+1`.

**Notation.** `n = 2^s`; `K_0 = ℚ(ζ_n)`, `𝒪_0 = ℤ[ζ_n]`, degree `h_0 = n/2`, `ζ = ζ_n`. Level `M \mid n`, `M ≥ 2`, `n' = n/M`; horizon field
`F_h = ℚ(ζ_{2n/M})`, `𝒪_h = ℤ[ζ^{M/2}]`, degree `n'`; `Γ_M = \mathrm{Gal}(K_0/F_h) = \{k ≡ 1 \bmod 2n/M\} ⊂ (ℤ/n)^×`, of order `M/2` (the image of
§86's `G_M`; the element `1+n` of `G_M` acts trivially on `K_0`). `q ≡ 1 \bmod n` a prime, `𝔭 \mid q` a prime of `𝒪_0`, `ρ_𝔭 : 𝒪_0 → 𝔽_q`,
`𝔭_h = 𝔭 ∩ 𝒪_h`. `μ(α) = Σc_i^2` for `α = Σ_{i<n/2}c_iζ^i` (the lane's mass). A *chain line* is a carrier line of core note §15 with data
`(x, j)`, `x ∈ μ_{2n/M}` primitive; it is *twist-stable* iff `ζ^j ∈ F_h`, i.e. `j ≡ 0 \bmod M/2`.

### C24. Q1 — attribution

| banked / found | where it already is | what is new in it |
|---|---|---|
| **Finding 1** (the barrier; E4 false at `q ≤ 577`) | predicted `[D]` by **C3.7** (for (Rank₂): `≈ 2^{31}` expected alias bases at `p = 7681`); measured `[T]`/`[M]` by **C23.4** at the *same six primes* and beyond, on the `π`-shaped and integer carrier lines at `(32,16,5)` (accident `γ`: `20, 5, 6, 3, 1, 2` at `97…577`; `BAD` `45` against `26` at `q = 97`); "reduction only adds certificates" is **C3.0** `[P]` | the statement for E4 itself; the census by `(j, \text{rung})`; **the extras with no antipodal pair** |
| **Finding 2** (the twist separates, imperfectly) | not in this lane, not found in the corpus. Nearest: **C16.2** `[D]` "over `𝔽_r` the fold survives as a symmetry, the twist does not", and **C5.2(b)** `[P]` "Galois is a relabelling of instances" | the twist as a *test*; C25.3 below gives its exact meaning |
| §83.4, "`α(T)` is one fixed cyclotomic integer, `T` is an accident exactly at the primes dividing it" `[P]` | **C23.0(5)** ("accident primes are the prime divisors of finitely many norms"), C3.1(i), O026 §161(f) | the disjointness at seven primes `[T]` |
| §83.4, the `1/r` law | **C23.4** `[M]` (folded codimension-one law `≈ X/q`) | seven primes up to `2.7·10^8`, exact norms; C25.5 gives the constant |
| §83.3, the gate `q^{1/8}` | C17.1's normalisation (`q^{4\lvert J\rvert/n}` at `n = 32`, `\lvert J\rvert = 1`) | — ; with the mirror it is `q^{1/4}` (C25.2(iii)) |
| §83.3, `α = ζ^e\barα`, `q^2 ∥ N(α)`; §84.2–84.3, the mirror and the phase law | not in this lane (C12.1's three free moves are Newton, fold, Galois-on-windows; the mirror pair is not among them) | new to this lane; used in C25.2(iii) |
| §86.1–§86.3, deck `⟨any⟩` / twist `⟨0⟩` | C16.2's table (the split), E3 of the core note (deck) | the identification of the two actions with one group |
| §86.4, the Kummer grading | not in this lane | parametric caveat in C25.4 |
| §86.6, `P_S(u) = \text{unit}·π^{\lvert S\rvert}`, `1/γ` integral away from `2` | the fact behind it is C3's preamble ("differences of distinct roots of unity have `2`-power norm, units at `𝔓`") | the statement about `γ` |
| §79–§82, §85, §87 | not this lane's; no claim. §85 against G3 is Lane G's to settle; this lane's neighbour is **C3.5** (independent bases lift with the whole periodic family), a lifting statement, not a carrier-line criterion | — |

`[X]` **A sentence of C23.4 is withdrawn as a law.** C23.4 recorded `[M]` that on its `π`-shaped line at `(32,16,5)` "every accident set
is a union of `μ_2`-cosets minus the hole, with exactly one non-zero minor". Finding 1 exhibits accident sets with no antipodal pair
on a level-`4` line at `q = 97`. The C23.4 sentence stands for the line and primes it was measured on and for nothing else.

### C25. The barrier as a theorem; the three separators priced

**C25.0 The object** `[P]` `⟨any⟩`. *fold: → core note §15 E1 (the hyperplane `H'_γ`), image note §84 (`R_q`, `L_q`); place: → C23.4's
classification.* For a hole-completed set `S` and rung `a ≤ M`, let `𝐦_S = 𝐦_S(x,j) ∈ 𝒪_0^{a×2}` be the matrix with rows `(R_q, L_q)`,
`q` the read phases, `R_q = Σ_ix^iP_{q+Mi}`, `L_q = P_q + ζ^jP_{q+Mm'}`, `P_k` the coefficients of the locator (signed elementary symmetric
functions of the points: integer polynomials in the points). `I_S ⊂ 𝒪_0` is the ideal of its `2×2` minors. For a ring map
`ρ : 𝒪_0 → F`, `F` a field: **`S` is a certificate with parameter `γ ∈ F` iff `ρ(I_S) = 0` and `ρ(L) ≠ 0`**, and then `γ = −ρ(R_q)/ρ(L_q)` at any
`q` with `ρ(L_q) ≠ 0`. At `𝔭`: `S` is **structural** if `I_S = 0`, an **accident** if `0 ≠ I_S ⊂ 𝔭` and `ρ_𝔭(L) ≠ 0`. (Rungs above `M`: the wrap
rows of core note §65.2; below, only "the entries are integer polynomials in the points, in `x` and in `ζ^j`" is used, except where
a rung is named.)

**C25.1 The barrier** `[P]`/`[T]`.
(a) `[P]` `⟨any⟩` A statement "every certificate of a chain line of level `M` has property `𝒫`" (`𝒫` a property of the index set)
proved from the field axioms and `ζ^{n/2} = −1` holds in every field containing `μ_n`. By finding 1 `[T]` E4 fails in `𝔽_{97}` at
`(n, M) = (32, 4)`; so **E4 has no such proof**, as C3.7 said of (Rank₂).
(b) `[P]` `⟨0⟩→⟨r⟩` **The separating datum is one ideal.** Let `\mathrm{NP}` be the sets with no periodic part (no full coset of `μ_M` or
`μ_{M/2}`), and assume E4`⟨0⟩`, i.e. `I_S ≠ 0` for `S ∈ \mathrm{NP}`. Put `𝔑 = 𝔑(n, M, a, x, j) := ∏_{S ∈ \mathrm{NP}}I_S ≠ 0`. Then
> **`𝔭 ∤ 𝔑 ⟹` E4 holds over `𝒪_0/𝔭`; and if E4 holds over `𝒪_0/𝔭` then every `S ∈ \mathrm{NP}` with `I_S ⊂ 𝔭` has `ρ_𝔭(L) = 0`.**

*Proof.* A certificate mod `𝔭` has `I_S ⊂ 𝔭`; if `𝔭 ∤ 𝔑` no `S ∈ \mathrm{NP}` has. The converse is the definition. ∎ So the bad primes
of E4 are finitely many, `q ≤ \max_S μ(α_S)^{n/4}` — a bound far above any prime of interest; and **(O3) on chain lines is the
statement `𝔭 ∤ 𝔑`, or its counted weakening (C26).**
(c) `[P]` **Vanishing sums and the twist are one input.** "`\{ζ^i\}_{i<n/2}` is a `ℤ`-basis of `𝒪_0`" (the vanishing-sum principle for
`2`-power roots of unity), "`X^{n/2}+1` is irreducible over `ℚ`" and "`(ℤ/n)^×` acts on `K_0`" are equivalent. At a split prime all three
fail together (`𝒪_0/q = 𝔽_q^{n/2}`, `D(𝔭) = 1`). Size is the only one of the three with a meaning at `𝔭`, and it is a threshold.

**C25.2 Three symmetries of `I_S`** `[P]`.
(i) **Deck** `⟨any⟩`: `I_{ωS} = I_S` for `ω ∈ μ_M`. *Proof.* `P_k(ωS) = ω^{\lvert S\rvert−k}P_k(S)` and `ω^M = 1` give `R_q(ωS) = ω^{\lvert S\rvert−q}R_q(S)`, `L_q(ωS) =
ω^{\lvert S\rvert−q}L_q(S)`: each row is scaled by a unit. ∎ (E3 of the core note, at the level of the ideal.)
(ii) **Galois** `⟨0⟩`: for odd `k`, `σ_k𝐦_S(x, j) = 𝐦_{S^k}(x^k, kj)` row by row, `S^k = \{s^k\}`; so `σ_kI_S(x,j) = I_{S^k}(x^k, kj)`. For `k ∈ Γ_M`,
`x^k = x`, and `S^k = τ_kS` is §86's twist. *Proof.* `σ_kP_m(S) = P_m(S^k)` (integer polynomials in the points), `σ_kx = x^k`, `σ_kζ^j = ζ^{kj}`. ∎
(iii) **Mirror** `⟨0⟩`, rung `a ≤ M`: `\overline{I_S} = I_S`. *Proof.* By image note §84.2, `R_{q'} = c\,x^{m'}\overline{R_q}` and `L_{q'} = c\,ζ^j\overline{L_q}` with
`q ↦ q'` an involution of the read phases; so the conjugate of the minor on rows `(p, q)` is `c^{−2}x^{−m'}ζ^{−j}` times the minor on rows
`(p', q')`. ∎ (Given §84.2, which was read and not re-derived. Above rung `M` not checked.)

*Consequences at a split prime* `[P]` `⟨r⟩`. Both residue fields being the prime field, `ρ_𝔭∘σ_k = ρ_{σ_k^{−1}𝔭}`. Hence:
- every certificate mod `𝔭` has `I_S ⊂ 𝔭 ∩ \bar𝔭`; an accident has `q^2 \mid N(α)` for every `α ∈ I_S` (this is §83.3's `[T]` "the prime and its
  mirror", now for every rung `≤ M`), and its floor is `μ(α) ≥ q^{8/n}`, the square of the single-prime floor `q^{4/n}`;
- ⟦toy⟧ at §83's `(n, q) = (32, 1179649)`: `q^{1/8} = 5.74 ↦ q^{1/4} = 32.96`; the smallest accident mass there is `132` `[T]`.

**C25.3 The twist test is the horizon prime** `[P]` `⟨r⟩`. *fold: → not found (swept: this file, image note §83–§86, core note §15); place: →
the multi-prime gate C1.3 with `J` the twist orbit.*
> **Theorem.** Let `S` be a hole-completed set on a chain line `(x, j)`, `k ∈ Γ_M`. Then `τ_kS` satisfies the certificate equation of
> the line `(x, kj)` modulo `𝔭` iff `I_S(x,j) ⊂ σ_k^{−1}𝔭` and `ρ_{σ_k^{−1}𝔭}(L_S) ≠ 0`; its parameter is then `ρ_{σ_k^{−1}𝔭}(−R_q/L_q)`. On a twist-stable
> line the whole twist orbit of `S` consists of certificates modulo `𝔭` iff
> **`I_S ⊂ ⋂_{k∈Γ_M}σ_k𝔭 = 𝔭_h𝒪_0 = ⊕_{r<M/2}ζ^r𝔭_h`**, i.e. iff every `𝒪_h`-coordinate of every minor of `S` lies in `𝔭_h`.

*Proof.* C25.2(ii) and `ρ_𝔭∘σ_k = ρ_{σ_k^{−1}𝔭}`. For the intersection: `q` splits completely, so `𝔭_h𝒪_0` is the product of the `M/2` distinct
primes above `𝔭_h`, which are one `Γ_M`-orbit; distinct primes are coprime, so the product is the intersection; `𝒪_0` is free over `𝒪_h`
on `\{ζ^r\}_{r<M/2}`. ∎

*Corollaries.*
(a) `[P]` A structural certificate passes the twist test at every split prime at which `L` does not vanish; its twisted parameter
is `ρ_𝔭(σ_kγ)`, equal to `ρ_𝔭(γ)` whenever `γ ∈ F_h`. So **the first half of finding 2 is (H) read modulo `𝔭`**, and conversely "same `γ` at
the primes of a set whose norms multiply to more than the size of `σ_k(1/γ) − 1/γ`" proves (H) for that certificate.
(b) `[P]` **Horizon floor.** If the twist orbit of `S` passes at `𝔭` and `0 ≠ α ∈ I_S` (rung `≤ M`), every non-zero `𝒪_h`-coordinate `α_r` of `α`
lies in `𝔭_h\bar𝔭_h`, so `μ(α_r) ≥ q^{4/n'}`. *Proof.* The mirror C25.2(iii) and the theorem put `α` in `(𝔭_h\bar𝔭_h)𝒪_0 = ⊕ζ^r𝔭_h\bar𝔭_h` (`𝔭_h ≠ \bar𝔭_h` since
`−1 ∉ Γ_M` for `n' ≥ 2`); `\lvert N_{F_h}(α_r)\rvert ≥ q^2` and AM–GM in degree `n'`. ∎ *A set whose twist orbit passes and whose minors have all
coordinates of mass `< q^{4/n'}` is structural.*
(c) `[P]` **Full Galois orbit.** If `S^k` satisfies the equation of the line `(x^k, kj)` modulo `𝔭` for every odd `k`, then `I_S ⊂ q𝒪_0`, and
every non-zero minor has a coefficient of absolute value `≥ q`. *A set that passes all `n/2` conjugate tests and whose minors have
coefficients `< q` is structural.* ⟦toy⟧ at `n = 32` and `q ≥ 10^6` this is a complete test if the coefficients stay below `q` (masses
`≤ 10^8` `[T]`, so coefficients `≤ 10^4`). ⟦prize⟧ it is not: coefficients are sums of up to `\binom{\lvert S\rvert}{k}` roots of unity.
(d) `[P]` **What the test cannot see.** If, at the primes above `q`, `I_S` is extended from the horizon (`I_S = I'𝒪_0` there, `I' ⊂ 𝒪_h`), then
`I_S ⊂ 𝔭 ⟺ I_S ⊂ 𝔭_h𝒪_0`: an accident of this kind — a **horizon accident** — passes the whole twist test. Sufficient: `I_S` is `Γ_M`-stable
(the exponents of a stable ideal are constant on the `Γ_M`-orbits of primes, and for a prime unramified in `K_0/F_h` — every prime
not above `2` — the product over an orbit is the extension of the prime below). That holds when `τ_kS ∈ μ_MS` for all `k` (then
`σ_kI_S = I_{τ_kS} = I_S` by C25.2(i),(ii)). Sufficient also: `S` is of sub-period shape (C26.2(iii)).
(e) `[D]` **Reading of finding 2.** Pass rates among the extras at rung `4`: `22/322 = 6.8\%`, `3/140 = 2.1\%`, `1/25 = 4\%`, then `0/55`, `0/7`,
`0/11`, against `1/q = 1.03\%, 0.52\%, 0.39\%`: higher by `6.6×`, `4.1×`, `10×` at the three smallest primes, where an independent
second prime plus the equality of `γ` would give `≈ 1/q^2`. **Prediction, refutable on the existing dumps:** *the passing extras are
the horizon accidents of (d) — on the level-`4` line, sets with at least six antipodal pairs, or sets fixed by the twist up to
the deck group — and every extra of that kind passes.* A failing extra with six or seven antipodal pairs refutes C26.2 (a proof
error); a passing extra of another kind refutes only this reading.

**C25.4 A parametric caveat on §86.4** `[P]` `⟨0⟩`. `σ_k(ζ^r) = ζ^r·ζ^{r(2n/M)i}` for `k = 1 + (2n/M)i`, and `ζ^{r(2n/M)i} ∈ 𝒪_h` for all `r, i` iff
`(M/2) \mid (2n/M)`, i.e. **iff `M^2 \mid 4n`**. In that range the summands `ζ^r𝒪_h` are eigenspaces of the twist, as §86.4 says. Outside it the
twist *permutes* the summands (`r ↦ r(1 + (2n/M)i) \bmod M/2`, with horizon units as multipliers) and preserves only the index modulo
`2n/M`. ⟦toy⟧ `(32, 4)`, `(32, 8)`: in range. ⟦prize⟧ `M = 2^{13}`, `n = 2^{20}`: `M^2 = 2^{26} ∤ 2^{22}`, out of range. Unaffected: the decomposition
`𝒪_0 = ⊕ζ^r𝒪_h` itself, the splitting of an equation with `γ ∈ F_h` into its `M/2` coordinates, the twist-stability of the fibre of `γ`,
and all of C25.3 (which uses coordinates, not eigenspaces). For Lane R: a NOTE on §86.4, not a blocking item.

**C25.5 The accident law, as a theorem on average** `[P]`, and the constants `[D]`.
> **Proposition.** Let `𝒜 ⊂ 𝒪_0 ∖ \{0\}` be finite, `H = \max_{α∈𝒜}\lvert N(α)\rvert`, `Q ≥ 2`. The number of pairs `(α, 𝔭)`, `α ∈ 𝒜`, `𝔭` a prime of degree one
> with `N𝔭 ∈ [Q, 2Q)`, `α ∈ 𝔭`, is at most `\lvert𝒜\rvert\log H/\log Q ≤ \lvert𝒜\rvert\,\frac n4\,\log μ_{\max}/\log Q`.

*Proof.* For one `α` the primes in question divide `(α)`, and the product of their norms is `≤ \lvert N(α)\rvert`. ∎ With `≈ Q/\log Q` primes of degree
one in the window (`[S]`, the prime number theorem in progressions, `n` fixed), the **average** number of accidents of a family of `X`
candidate minors is `≤ X\log H/Q`: the law `X/q` with an explicit constant. It is an average over the prime and proves nothing at a named
prime (C5.2; `PRIZE_GRAPH.md` O3). It bounds accidents of one condition only: for a set needing `d ≥ 2` independent minors it does not
give `q^{−d}`, and no proof of that was found.
`[D]` *The constants in the data.* Rung `2` has one minor per set, so every non-certificate is a candidate: taking the `14`-subsets of
the `31` non-hole positions, `X = \binom{31}{14} = 265182525 = 2.65·10^8`, and §83.4's `r × \text{accidents}` is `3.95, 3.35, 2.95, 2.25, 2.28,
2.10` `(×10^8)` `[T]` — within a factor `1.5` of `X` throughout: **at rung `2` the accident census is the plain first moment `X/q`.** At rung `5`
of the level-`4` line a set with no structure needs four minors: `\binom{29}{11}/97^4 = 34597290/88529281 = 0.39` (`1.46` with `\binom{32}{11}`,
C23.4's figure), and `0.025` at `q = 193`; the two extras with no antipodal pair at `q = 97` are of that order, and the extras at
`q ≥ 193` cannot be of this kind on the first moment — they must need fewer conditions. Two events are not a test.

**C25.6 Verdict on the separating input** `[D]`. None of vanishing sums, size, the twist is a proof device at a split prime. What they
are: **one chain of primes, `𝔭 ⊂ 𝔭\bar𝔭 ⊂ (𝔭_h\bar𝔭_h)𝒪_0 ⊂ q𝒪_0`**, reached by the mirror (free), the twist orbit (a hypothesis on the set, testable),
the full Galois orbit (a hypothesis on the set and on the conjugate lines); size turns each into a floor, `q^{4/n}`, `q^{8/n}`, `q^{4/n'}`,
`\lVert·\rVert_∞ ≥ q`. Every floor but the last is a constant in the field (C12.3), and the last is below the coefficients at the prize. The
separation between `ℤ[ζ]` and `𝔽_q` is the ideal `𝔑` of C25.1(b), and the theorem over `𝔽_q` must carry a hypothesis on it.

### C26. The final theorem over `𝔽_q`, conditional on good reduction

**C26.1 The statement** `[P]` (conditional), parametric in `(n, N, a)`. `F = 𝔽_q ⊇ μ_n`, code `\mathrm{RS}[F, μ_n, N]`, `t = n − N − a`, `\mathrm{Bad}_a`
and `\mathrm{Cert}_a` as in C23.1 and C3. Hypotheses:
- **(Z; `B_0`)** `[C]` `⟨0⟩`: *for every field `L ⊇ μ_n` of characteristic `0` and every line over `L`, `\#\mathrm{Bad}_a ≤ B_0`.* (The output of the
  characteristic-`0` chain — step 0, E4, E5, the collision lemma, E7 — with Step B's constant.)
- **(GR_q; `B_1`)** `[C]` `⟨r⟩`: *every line `P` over `𝔽_q` has a lift `\tilde P` over a discrete valuation ring `𝒪'`, finite over `ℤ_q`, with
  `\#γ\big(\mathrm{Cert}_a(P) ∖ \mathrm{Cert}_a(\tilde P)\big) ≤ B_1`.*
> **Theorem.** (Z; `B_0`) and (GR_q; `B_1`) imply `\#\mathrm{Bad}_a(P) ≤ B_0 + B_1` for every line `P` over `𝔽_q`. In particular, if `B_0 + B_1 ≤ ε\lvert F\rvert`
> the bound of Def. 4.3 holds at rung `a` over `𝔽_q`.

*Proof.* Let `T ∈ \mathrm{Cert}_a(P) ∩ \mathrm{Cert}_a(\tilde P)`, with parameters `γ_T ∈ 𝔽_q` and `\tildeγ_T ∈ \mathrm{Frac}\,𝒪'`. A primitive vector of `\tilde P ∩ \tilde K_T` reduces
to a non-zero vector of `P ∩ K_T` (C3.0), which is the line through `σ_u + γ_Tσ_w`. If `\tildeγ_T` were not integral the primitive vector
would reduce to a multiple of `σ_w`, which is not on that line; so `\tildeγ_T ∈ 𝒪'` and it reduces to `γ_T`. Hence
`γ(\mathrm{Cert}(P) ∩ \mathrm{Cert}(\tilde P))` is contained in the reduction of `\mathrm{Bad}_a(\tilde P)`, of size `≤ B_0` by (Z) applied to `L = \mathrm{Frac}\,𝒪'`; the rest of
`\mathrm{Bad}_a(P)` is `γ(\mathrm{Cert}(P) ∖ \mathrm{Cert}(\tilde P))`, of size `≤ B_1`. ∎ (This is C10.2 with the budget written in; the form is not new, the
accounting is.)

*On chain lines* `[P]`: the line has coefficients in `𝒪_0`, it is its own lift, and `\mathrm{Cert}(P) ∖ \mathrm{Cert}(\tilde P)` is the accident set of C25.0. So
on the finite family of chain lines (GR_q; `B_1`) is **polygon-only**: *`\#γ(\mathrm{Acc}_𝔭(x, j)) ≤ B_1` for every `(x, j)`.* For a general line over `𝔽_q`
it is not: the hypothesis quantifies over lines, and that part is (K-a) (C10.2) and step 0 over `𝔽_q` (Lane G).

**C26.2 The horizon lemma** `[P]` `⟨any⟩`, level `M ≥ 4`, period `M' = M/2`, rung `a = M`. *fold: → core note §15 E4, the sub-period bullet
and the "general form" (which state it for structural certificates, `[T]`); place: → none.*
> **Lemma.** Let `F ⊇ μ_n` be any field, `S = π_{M/2}^{−1}(B) ⊔ K` with `B ⊂ μ_{2n/M}`, `\lvert K\rvert < M`, and `K` containing no coset of `μ_{M/2}`. Write the
> locator of `B` as `G = G^e(y) + wG^o(y)`, `y = w^2`, and let `𝐦_B^♭` be the matrix with rows `(ℓ, ℓ')` applied to `G^e, G^o` (if `\lvert K\rvert < M/2`)
> or to `G^e, G^o, yG^o` (if `\lvert K\rvert ≥ M/2`), where `ℓ(Q) = Q(x)`, `ℓ'(Q) = Q_0 + ζ^jQ_{m'}`. Then `\mathrm{rank}\,𝐦_S = \mathrm{rank}\,𝐦_B^♭` over `F`. So
> **`S` is a certificate with parameter `γ` over `F` iff `\mathrm{rank}\,𝐦_B^♭ = 1` with the same `γ`** — for every `K` at once.

*Proof.* `P_S = G(z^{M/2})P_K(z)`; with `P_K = A(z) + z^{M/2}B_1(z)`, `\deg A, \deg B_1 < M/2`, `A = Σa_qz^q`, `B_1 = Σb_qz^q`, and `z^M = y`, the phases are
`Q_q = a_qG^e + b_q\,yG^o` for `q < M/2` and `Q_{M/2+q} = b_qG^e + a_qG^o`. The functionals are linear, so `𝐦_S = C_K𝐦_B^♭` with `C_K` the `M×3`
matrix of rows `(a_q, 0, b_q)` and `(b_q, a_q, 0)`. If `b = 0` (the case `\lvert K\rvert < M/2`) the column of `yG^o` is absent and the remaining two
columns have disjoint supports and contain the entry `1` (`P_K` is monic): `C_K` is injective. Otherwise a kernel vector `(λ_1, λ_2, λ_3)`
satisfies `λ_1a = −λ_3b`, `λ_1b = −λ_2a`; if `a, b` are linearly independent it is `0`; if `b = c\,a`, `c ≠ 0`, then `P_K = A(z)(1 + cz^{M/2})` and
the `M/2` roots of `1 + cz^{M/2}`, which are among the points of `K`, form a coset of `μ_{M/2}` in `F^×` — excluded, the reduction being
injective on `μ_n`. So `C_K` is injective over `F` and the ranks agree; the rows of `𝐦_S` lie in the row space of `𝐦_B^♭`, so `γ` is the
same. ∎
*Consequences* `[P]`. (i) On a twist-stable line the entries of `𝐦_B^♭` lie in `𝒪_h`: **accidents of sub-period shape are horizon
accidents**, invisible to the twist test (C25.3(d)), and their number of distinct `γ` is the number of distinct `γ` of accident
*bases* — a census on the `2n'`-gon, of the kind of (IB″). (ii) One accident base gives an accident set for **every** residual `K`,
all with one `γ`: the census of sets grows, the census of `γ` does not. (iii) Localised at `𝔭`, `I_S = I_B^♭𝒪_0`.
*Not proved:* the other sub-periods `M' \mid M/4`; rung `M+1` (the wrap rows were not read); carriers with roots. For `\lvert K\rvert ≥ M` the
matrix `C_K` is not injective for a structural reason (the phases fill `F[y]_{≤m'}`) and the lemma says nothing.

**C26.3 The hypothesis, split by the twist** `[P]`/`[C]`. On a twist-stable chain line, `\mathrm{Acc}_𝔭 = \mathrm{Acc}_𝔭^{h} ⊔ \mathrm{Acc}_𝔭^{nh}`, horizon accidents
(`I_S ⊂ 𝔭_h𝒪_0`) and the others; the twist test decides which, by C25.3. So on these lines (GR_q; `B_1`) follows from
- **(HC_q; `B_h`)** `[C]` `⟨r⟩`: `\#γ(\mathrm{Acc}_𝔭^h) ≤ B_h` — by C26.2 it contains the census of accident bases at conductor `2n'`;
- **(TC_q; `B_t`)** `[C]` `⟨r⟩`: `\#γ(\mathrm{Acc}_𝔭^{nh}) ≤ B_t` — "the census at `𝔭` is twist-closed up to `B_t` parameters";
with `B_h + B_t ≤ B_1`. `[T]` (TC_q; `0`) is false at `q ≤ 577`, `n = 32` (finding 2: `300` of `322` extras fail at `q = 97`, `55` of `55` at `q = 353`).
On lines that are not twist-stable the twist relates different lines and no split is available.

**C26.4 Two corrections to earlier items** `[X]`.
(a) **C17.2's finite-flat form of (GR_r) is withdrawn.** Finite flatness gives `\#\mathrm{Bad}(𝔽_q\text{-line}) ≤ \#\mathrm{Bad}(ℂ\text{-line})` with
multiplicity. `[T]` it fails wherever an accident adds a parameter: `45` against `26` at `q = 97` (C23.4), `24956` against `24843` at
`q = 1179649` (§83.4). `[D]` it is expected to fail at the prize prime on some line (first moment `2^{−3.5}` per pencil, C3.6, over many
pencils). What survives of C17.2: the budget of (GR) and the constant of Step B are one account, `B = B_0 + B_1`.
(b) **(GR_q; `0`), "no accidents", is not the hypothesis to aim at**, for the same reason. The theorem must carry `B_1 ≥ 1`, and it has
the room: the slack of Step B.

**C26.5 Instantiation** ⟦prize⟧ `[P]` (hand arithmetic; `\log_2r = 254.86`, `n = 2^{20}`, `M = 2^{13}`, `n' = 128`). Floors: `r^{4/n} = 2^{0.00097}`, mirror
`r^{8/n} = 2^{0.0019}` — both trivial; horizon `r^{4/n'} = 2^{7.96} = 249.7` (the lane's `128`-gon gate, now reached by *any* minor of a set whose
twist orbit passes, not only by sums that descend the fold); full orbit `\lVert·\rVert_∞ ≥ r = 2^{254.86}`. Budget: `B = ε\lvert F\rvert`, `B_0 ≈ 3.97\,C_1` known
lower bound for Step B, room `9.31\,C_1` (README, round 2) — **the accident budget `B_1` may be as large as the room**, a number of the
order of `C_1`, against a first moment of order `2^{−3.5}` per pencil `[D]`. The margin is large; no proof of (GR_r; `B_1`) at any `B_1`
was found.

### C27. Q2 — the route; Q3 — needs

**C27.1 The route** `[D]`. *Characteristic-zero census plus an accident budget, the budget located at the horizon.* Theorem C26.1
is the last step; (Z) is Lanes A and G's; this lane discharges what it can of (GR_r; `B_1`) and names the rest. The accidents of a
chain line are sorted by the twist test (C25.3, C26.3); those the test cannot see are, where the horizon lemma applies, accidents
of a base on the `2n'`-gon with one `γ` each (C26.2), a polygon-only census of (IB″)'s kind with the horizon floor `r^{4/n'}`; those
it can see are assumed few, (TC_r).

**C27.2 The first lemma** `[C]` `⟨any⟩`, parametric in `(n, N, a, M, M', m', j, x)`. **Horizon lemma, full form.** *For `M ≥ 4`, `M' \mid M`,
`2 ≤ M' < M`, rung `a ∈ \{M, M+1\}`, carrier with or without roots, and `S = π_{M'}^{−1}(B) ⊔ K` with `\lvert K\rvert < M` containing no coset of `μ_{M'}`:
over every field `F ⊇ μ_n`, `\mathrm{rank}\,𝐦_S = \mathrm{rank}\,𝐦_B^♭`, where `𝐦_B^♭` is the matrix of the line's functionals on the generators `y^iG^{(r)}`
of the phase span (core note §15 E4, general form); the entries of `𝐦_B^♭` lie in `ℤ[ζ_c]`, `c = \mathrm{lcm}(n/M', 2n/M, \mathrm{ord}\,ζ^j)`.*
*Why I believe it:* it is proved at `M' = M/2`, `a = M` (C26.2), and the proof is one fact — `C_K` is the matrix of multiplication by
`P_K` on a space of lacunary polynomials, and its kernel forces a binomial factor of `P_K`, i.e. a full coset in `K`. *What would
refute it:* on the existing dumps, an extra with six or seven antipodal pairs on the level-`4` line whose twist image is not a
certificate with the same `γ` (that would refute C26.2 itself); at `M = 8`, a set `π_2^{−1}(B) ⊔ K` that is a certificate while its base
is not. *What it buys:* the part of (GR_r) that no symmetry test can see becomes a census at conductor `c`, where the floor is
`r^{8/c}` and the first moment is the corpus's (O026 §145(b)).

**C27.3 Needs** (Q3).
- *From the orchestrator (existing dumps, no new census):* for each extra of findings 1 and 2, four columns — the number of full
  cosets of `μ_{M/2}` in `S`; whether `τS ∈ μ_MS`; the number of rows of `𝐦_S` outside the line spanned by the others, computed in `ℤ[ζ]`
  (the number of conditions the accident costs); whether the non-zero minors lie in `ζ^r𝒪_h` for one `r`. These decide C25.3(e)
  and C25.5's reading.
- *From Lane A:* the wrap rows at rung `M+1` as linear functionals of the phases (to extend C26.2); and whether (Match) A14
  gives (H), since C25.3(a) turns (H) into a statement checkable prime by prime.
- *From Lane G:* step 0 in a form that is `⟨any⟩` **with the accident term explicit** — "a line over `F` with more than `θC_1`
  parameters whose certificates are not accidents of a lift is a carrier line" — since finding 1 forbids the form without it.
- *From Lane R:* the NOTE of C25.4 on §86.4; the rung restriction in C25.2(iii).

### C28. Q4 — a proposed chain: torsion points on the certificate variety

`[D]` throughout unless tagged; an idea for discussion, not a result. **Mechanism:** *a certificate is a torsion point of the torus
`𝔾_m^{\lvert S\rvert}` on a determinantal variety; a stratum is a torsion coset contained in that variety; structure is binomial and an
accident is not.* It rests on four facts. (1) `[P]` `⟨any⟩` The certificate equations are linear in the locator's coefficients (core
note §15 E1), so `X_γ = \{s : \mathrm{rank}\,𝐦_s ≤ 1 \text{ with parameter } γ\}` is a closed subvariety of the torus and certificates are its points with
coordinates in `μ_n`. (2) `[P]` for the pin, `[D]` for the other two (read from the core note's statements, not re-derived): every stratum the chain knows
is cut out by binomials in the points, i.e. is a torsion coset — rotation is `s_i/s_j ∈ μ_M`, the horizon reflection `y ↦ x^2/y` is
`(s_is_j)^M = x^2`, the pin `xG_{C,0} = ζ^j` is `∏_{b∈C}b = ±ζ^j/x` with `b = s^M`. (3) `[P]` `⟨any⟩` A binomial in roots of unity vanishes modulo `𝔭` iff it vanishes (the reduction is
injective on `μ_n`): this *is* E6's "field-free iff the minors factor as chord product `×` (root of unity `−` root of unity)". (4) `[S]`
The literature has the two halves: Laurent's theorem and its effective forms (the Galois step `s ↦ s^{1+n/2}` of Beukers–Smyth type
— which is §86's twist) in characteristic `0`, Tate–Voloch for tori at `𝔭` (C16.3).

1. **The object** `[P]` `⟨any⟩` — proved. The phase matrix, its ideal `I_S`, the exact rung induction (E1–E3), the deck symmetry.
2. **The toric lemma** `[C]` `⟨any⟩` — missing. *The torsion cosets of positive dimension contained in `X_γ` are those generated by
   the dihedral relations and the pin.* It is a statement about polynomial identities, so it is geometric and has the same
   answer in every characteristic outside a finite set decided by short sums (within the lane's gate). It replaces the list of
   strata by one definition, and step 0 becomes "a line with many parameters has a certificate variety containing a torsion
   coset of dimension `m'`".
3. **The descent** `[C]` `⟨0⟩` — missing; (H) is its first instance. *A certificate on no positive-dimensional torsion coset of `X_γ`
   is sporadic, and the sporadic ones carry at most `θC_1` parameters.* Mechanism: for a line defined over a field `k`, the group
   `\mathrm{Gal}(k(ζ_n)/k)` moves `S` inside `X`; either `X` is stable under the corresponding translation (a coset, step 2) or `S` lies on a
   proper intersection of `X` with its translate, and the dimension drops. **It is available exactly when the line is defined
   over a field smaller than `K_0`** — the twist-stable lines — and not on lines with `ζ^j` primitive, where only the rung induction
   acts.
4. **The proximity** `[C]` `⟨r⟩` — missing at a named prime. (GR_r; `B_1`): the points of `μ_n^{\lvert S\rvert}` that are on `X_γ` modulo `𝔭` and not on
   it carry at most `B_1` parameters; split by C26.3, reduced at the horizon by C26.2.
5. **Assembly** `[P]` — Theorem C26.1.

*What would refute it.* For step 2: a family of structural certificates, growing with `n`, whose points satisfy no binomial
relation beyond those of the known kinds — the sub-period strata are the place to look, since their base carries a rank condition
that is not visibly binomial. For step 3: a twist-stable line on which the sporadic certificates are not twist-closed in `ℤ[ζ]`
(this is (H) failing). For step 4: the four columns of C27.3 showing accidents at `q ≥ 193` that are neither horizon accidents nor of
the first-moment order. *Honest limit:* steps 2–4 rename the open core (step 0 and E4's classification; E4's exclusion; (O3)); what
the frame adds is one definition of "stratum", the reason the field-free strata are field-free, the exact domain of the twist,
and the literature. No step was proved by it this round.
*Questions for the cross-discussion.* **Lane A:** is the ideal of each stratum binomial after the chord products are removed — in
particular, what is the binomial form of the rank condition on the base of a sub-period stratum? **Lane G:** is G3 the statement
that the certificate variety of a rich line contains a torsion coset with the base free, and does the residue of step 0 consist
of lines whose certificate variety contains no such coset? **Lane I:** the effective bounds for torsion cosets on a variety of
given degree (Ruppert, Beukers–Smyth, Aliev–Smyth) at `2`-power order — is any of them polynomial in the dimension?

**Open after round 5: (Z) — step 0, E4, the collision lemma; (GR_r; `B_1`) in the split form (HC_r), (TC_r); the horizon lemma beyond
period `M/2` and rung `M`; (K-a) for general lines; (★′). The prize is not proved.**

---

## Round 6 (2026-09-27) — C29–C32: answer to Q-C (the uniform statement lives in `O(M)` coordinates and is a statement about chord products, not torsion points; no usable effective bound; the Galois equations exist on every line); objections; what is adopted and what is retracted; the joint chain `[P]` / `[D]` / `[C]` / `[X]` / `[S]`

*Symbolic only; nothing was run. Read for this round: `DISCUSSION_ROUND6_20260927.md`; Lane A's A29–A32; Lane G's G37–G39; Lane
R's R18 "What the review suggests". The literature statements are from memory and are tagged `[S]`, unverified — no search was
authorised. Prize numbers only in lines marked ⟦prize⟧. **The prize is not proved.***

**State of the lane, addendum (round 6).** Retracted: C28 step 3's clause "available exactly when the line is defined over a
field smaller than `K_0`" `[X]` (C29.3); C28's step 3 as a *counting* step `[X]` (C29.2). Proved: the factorisation of the
certificate variety through the moment–bulk map (C29.1); the Galois equations on every chain line (C29.3); the termination
count of the descent (C30.4); **(H) on the sub-period shape, unconditionally** (C31.1, a corollary of C26.2 that closes A29.3(ii)
and is the case `M' = M/2` of R's (H-fold)); Lemma U fails modulo `𝔭` for `0/±1` vectors by pigeonhole (C31.2). One prediction of
C26.2 is exposed to the table being computed (C30.5).

### C29. Answer to Q-C

**C29.1 The uniform statement** `[P]` `⟨any⟩`, rung `a = M`, `\lvert S\rvert = Mm' + M − 1`. *fold: → image note §80 (the ends polynomial is the moment
polynomial), A30.3(d), A31 (Ends); place: → none.* Let
`Φ = (β, 𝗆) : 𝔾_m^{\lvert S\rvert} → 𝔾_m^M × 𝔸^{2M−1}`, `β_t(s) = ∏_i(u_t − s_i)` (the bulk at the `M` deep holes), `𝗆(s) = (e_1, …, e_{M−1}, e'_1, …, e'_{M−1}, ω)` with
`e_k = e_k(s)`, `e'_k = e_k(s^{−1})`, `ω = ∏s_i`. The top block of the locator's coefficients is `±e_k`, `k < M`, the bottom block is `±ωe'_k`,
`k < M`, so `L_S(u_t) = Λ_t(𝗆)` with `Λ_t` a linear form in `(1, e_k, ωe'_k, ω)` whose coefficients are monomials in `u_t` and `ζ^j`. Hence
> **`X = Φ^{−1}(Y_M)`, `Y_M = \{(b, 𝗆) : \mathrm{rank}\,[\,b_t \mid Λ_t(𝗆)\,]_{t∈ℤ/M} ≤ 1\} ⊂ 𝔾_m^M × 𝔸^{2M−1}`, `\dim Y_M = 2M`.**

The variety `Y_M` depends on `(M, ζ^j, (u_t))` and not on `n`, `m'` or `\lvert S\rvert`; the conductor enters only through the map `Φ`. *Proof.* C25.0
in the deep-hole form (the phase rows and the rows at the deep holes differ by the Fourier matrix of `μ_M`, invertible since
`\mathrm{char} ∤ M`); the two coefficient blocks are read off `∏(z − s_i)`. ∎
**So yes: the statement uniform in `n` is a statement about the image `Φ(\text{polygon sets}) ∩ Y_M`, in `3M − 1` coordinates.** But in these
coordinates the points are **not torsion points**. `[P]` `⟨0⟩` For a polygon set, `β_t = (\text{unit})·π^{\lvert S\rvert}` (image note §86.6): the bulk
coordinates lie in the group `𝒞` generated by the chords, of rank `n/2` (A30.1, given its `[S]`); the moment coordinates are
algebraic integers with `\lvert e_k\rvert ≤ \binom{\lvert S\rvert}{k}`, `e'_k = \bar e_k`, `\lvertω\rvert = 1`. The frame in the uniform coordinates is therefore a **unit equation in
the chord group** (Mordell–Lang for a finitely generated group), and its content is Lane A's:
> the image of the certificates in the quotient `𝔾_m^M/𝔾_m` of bulk ratios is the image of the sets of at most `2M − 2` points —
> which is **(Ends)** (A31) read through Lemma M (A30.2).

I adopt (Ends) as the uniform form of C28's steps 2 and 3. What remains of the torus frame is what is independent of the
dimension: the definition of a stratum as a torsion coset, the reason the binomial strata are field-free (C28 fact (3)), and
the Galois equations (C29.3).

**C29.2 Is any effective bound polynomial in the dimension? None that I know; and the known shape is useless here** `[S]`/`[P]`.
`[S]` (from memory, unverified): the effective forms of Laurent's theorem I know of (Beukers–Smyth for curves; Ruppert,
Aliev–Smyth, Amoroso–Viada in higher dimension) bound the number of maximal torsion cosets polynomially in the degree and at
least exponentially in the dimension `N`; the bounds for unit equations in a group of rank `ρ` (Evertse–Schlickewei–Schmidt) are
exponential in `ρ`. `[P]` Any bound of the form `c^N`, `c ≥ 2`, is above the budget: `N = \lvert S\rvert ≥ n/2 − M` while `B ≤ 2^{n'+4}`, `n' = n/M`, so
`c^N > B` for `M ≥ 4`, `n ≥ 64` (`n/2 − M > n/M + 4`); and with `ρ = n/2` the same holds for the unit-equation bounds. **So C28's step 3 is withdrawn as a counting
step `[X]`**: the descent can give equations, not a census. The census has to come from an exact identity (Lemma U, Lemma M:
unique factorisation, not a count of solutions) or from a field-free degree count in `γ` (G37). For Lane I, if a pass is
authorised: is any bound for torsion points of **fixed `2`-power order** on a determinantal variety better than exponential in the
dimension?

**C29.3 Lines with `ζ^j` primitive: the Galois equations exist on every line** `[P]` `⟨0⟩`; `[X]` for C28's clause. For `k ∈ Γ_M`, C25.2(ii) gives
`σ_k𝐦_S(x, j) = 𝐦_{τ_kS}(x, kj)` on every chain line. So
> **`S ∈ X_{(x,j)} ⟹ τ_kS ∈ X_{(x,kj)}`, i.e. `S ∈ X_{(x,j)} ∩ ε_k^{−1}X_{(x,kj)}`, `ε_k = (ζ^{a_s(2n/M)i})_s`,**

and `X_{(x,kj)}` is an explicit variety (the certificate variety of the conjugate line). The Beukers–Smyth step needs the second
variety to be known, not to be a translate of the first. What twist-stability adds is (i) that the second variety is the first,
so that "stable under the translation" is a property of one variety, and (ii) that the two parameters can be compared, which is
(H). On a line with `ζ^j` primitive the frame therefore says: the same `(M/2 − 1)(M − 1)` further equations hold; the censuses
of the lines `(x, kj)`, `k ∈ Γ_M`, are in bijection by `(S, γ) ↦ (τ_kS, σ_kγ)`, so `\#\mathrm{Bad}` is constant on the orbit; there is no
statement about `γ`. The invariant of a line under rotation of the polygon is `j \bmod \gcd(Mm', n)` (`s ↦ ζ^cs` sends `(x, j)` to
`(xζ^{−cM}, j − cMm')`), so the lines with `j` odd are not rotations of twist-stable ones `[P]` `⟨any⟩`. The tools that act on every
line are the deck group, the mirror (the phase law) and Lemma M, which is archimedean and indifferent to `j`. **No statement of
E4 special to primitive `ζ^j` was found.**

**C29.4 Answers to the two questions addressed to this lane.**
*To A31 (the `𝔽_r` form of A30)* `[P]`/`[D]` `⟨r⟩`. The conditions of a certificate are the same equations on the sum side and on the
product side, so the first moment of an accident is the same number, and (GR_r) on the product side is the same hypothesis.
What changes is the rigidity behind it. Lemma U fails modulo `𝔭` already for vectors with entries in `\{0, ±1\}` as soon as
`2^{n/2} > q` (C31.2). `[D]` ⟦prize⟧ For the whole bulk vector: `\log_2\binom{n}{n/2}^2 = 2097131` against `M\log_2r = 8192 × 254.86 = 2087813`, so
the expected number of pairs of polygon sets with equal bulk vectors modulo `𝔭` is `≈ 2^{9300}`: A30.3(b)'s rigidity has no analogue
at the prize prime even heuristically, and the product-side hypothesis must be stated on certificates, not on sets.
*To G38.3 (the accident term as a count; how many rows)* `[P]` given C26.2. On a set of sub-period shape the accident costs the
rank of the base matrix: **one** condition if `\lvert K\rvert < M/2` (a `2×2` matrix), **two** if `M/2 ≤ \lvert K\rvert < M` (a `3×2` matrix), whatever the
rung's `a − 1`. That is the mechanism by which the measured extras decay more slowly than `\binom ntq^{−(a−1)}`. The count in parameters
is the number of accident bases, not of accident sets (C26.2(ii)).

### C30. To all, (i): objections

**C30.1 To the R-chain.** It is a chain on the twist-stable lines, `j ≡ 0 \bmod M/2`, and R says so; on the other lines S4 and S5
have no statement. S5 carries the whole of E4 and (H) only multiplies the equations in front of it (image note §86.7, A29.7).
Two precisions: the grading is an eigen-decomposition only for `M^2 \mid 4n` (C25.4; ⟦prize⟧ out of range), so S4 should be stated in
coordinates over `𝒪_h`; and (H-fold) at `M' = M/2`, rung `M`, is no longer a conjecture (C31.1).

**C30.2 To the A-chain.** Lemma M needs the moduli of the bulk on the fibre; the certificate supplies the bulk only as
`−γL_S(u_t)`, so the hypothesis of Lemma M is available only after (Ends), and (Ends) is E4 (A30.4 says it). The engine is proved
and idle. Second: the engine is archimedean and exact, so it has no `⟨r⟩` shadow at all (C29.4) — the A-chain's step 5 inherits
nothing from steps 2–3. Third: Lemma U rests on an `[S]` at `p = 2` not re-read by anyone this round.

**C30.3 To the G-chain.** (Size) is tagged `⟨r⟩` and assigned to this lane, but as stated — "the split eigenvectors of flats with
`r(Y) ≥ 2`, accidents included, number at most the budget minus the main term" — it contains the characteristic-zero statement
that non-periodic certificates are few, which is E4 and step 0's residue and needs a `⟨0⟩` input by the barrier. (Size) is
(Z) `+` (GR_r; `B_1`) in one sentence; it is weaker than (O3) in being counted, which I agree with (C26.4), and not weaker than
the two together. Second: G37 at level `1` is far above the budget (G37.7), and (Drop) below level `M` is not stated (G38.2a), so
the chain bounds what was never the danger.

**C30.4 To O's amendments.**
(a) **Agreed**, and it is C25.2(ii)–C25.3, which were stated on the minor ideal with `γ` eliminated. It extends to every chain
line (C29.3).
(b) **The mechanism is dimension-free; its termination is not** `[P]`. Only the `M/2` translations `ε_k`, `k ∈ Γ_M`, are available, each
contributing at most `M − 1` equations. The descent therefore ends on `X_h = ⋂_kε_k^{−1}X_{(x,kj)}`, of dimension
`≥ \lvert S\rvert − (M/2)(M − 1)`, on which nothing further acts. ⟦toy⟧ `(n, M) = (32, 4)`: `15 − 6 = 9 > 0`, and E4 holds there `[T]` — so at the one
conductor with evidence the reason E4 holds is **not** that the dimension has dropped to zero. ⟦prize⟧ `(M/2)(M−1) ≈ 2^{25} > \lvert S\rvert ≈ 2^{19}`: the
count is sufficient there, independence unproved. Moreover `ε_k` is defined per index type of `S`, and the torsion points of one
type are not Zariski dense in a family at fixed `n`; so "a component is stable, or the dimension drops" turns into a count only
through Bézout, which is exponential in the codimension (C29.2). (b) is a dichotomy, not a census.
(c) **The evidence is consistent with C25.3(d) and does not show a mechanism** `[D]`. A set the twist does not move has a
`Γ_M`-stable minor ideal, so its accidents are horizon accidents and pass by C25.3(d): "only trivially" is what the theorem
predicts. For an accident that the twist moves, passing costs a second prime, `≈ 1/q` at best; with `1208` extras at `q ≥ 97` a handful
at most is expected, so their absence is what the first moment gives and is not evidence for a structure.

**C30.5 A prediction of mine that the table can refute** `[P]`/`[D]`. By C26.2(ii), at rung `M` the certificate condition of
`S = π_{M/2}^{−1}(B) ⊔ \{k\}` does not depend on `k`: the four phases are `−kG^e, G^e, −kG^o, G^o`. So **every passing extra with seven
antipodal pairs and one further point has siblings** — the same pairs with every other admissible point `k` — which are extras
with the same `γ`, and those with `k` of odd index are moved by the twist and pass. The preliminary report ("all `37` passing
extras are sets the twist does not move") is compatible with this only if every such extra has its holes placed so that no
sibling contains the hole set, or if the count of points outside pairs is taken on the set without its holes. I cannot decide
from the summary. **If the table shows a seven-pair extra at rung `M` whose siblings containing the holes are not extras, C26.2
is wrong, or the engine's rows at rung `M` are not the hole-completed rows of C25.0.** Needed with the table: the rung; whether
the pairs are counted on `S` or on `S` minus the holes; whether the twist test is applied to the hole-completed set; the
exceptions behind "almost every case".

### C31. To all, (ii): what I adopt, and two statements that follow

Adopted. **From A:** Lemma U and Lemma M as the `⟨0⟩` engine, (Ends) as the uniform form of my steps 2–3 (C29.1), A29.2 ((H) up
to a sign is one resultant). **From G:** G37 as the counting step my frame lacked — finiteness in `γ` by degree, field-free —
and G37.7's definition of structure by excess generic kernel. **From R:** the divisibility form and (H-fold) as the induction
along the fold. **From O:** (a) in full; (b) as a dichotomy. **Retracted:** the two clauses of C28 step 3 named in the state
addendum.

**C31.1 (H) on the sub-period shape** `[P]` `⟨0⟩`; and its reduction `[P]` `⟨r⟩`. *fold: → A29.3 (which proves case (i) and leaves (ii)
conditional on E4-full), R18 (H-fold); place: → none.* Let the line be twist-stable, `M ≥ 4`, rung `M`, and `S = π_{M/2}^{−1}(B) ⊔ K` a
certificate with `\lvert K\rvert < M` and no coset of `μ_{M/2}` in `K`. Then **`γ ∈ F_h`**, and the three vectors `v(G^e), v(G^o), v(yG^o)` are collinear.
*Proof.* By C26.2, `C_K` is injective, so the kernel equation `C_K(φ_e, φ_o, φ_{yo})^T = 0` of A29.3 forces `φ_e = φ_o = φ_{yo} = 0`: the rows of
`𝐦_B^♭` that occur are all proportional to `(−γ, 1)`. They have entries in `F_h`, and one of them is non-zero (`(G^e(x), G^o(x)) ≠ 0`,
A29.3), so `γ ∈ F_h`. A29.3(ii)'s quadratic relation `φ_e^2 = φ_oφ_{yo}` with `φ_e ≠ 0` occurs only when the two halves of `P_K` are
proportional, i.e. when `K` contains a coset of `μ_{M/2}`, which belongs to `B`. ∎ So on this shape the clause of E4-full "the base
carries the degeneracy" is a theorem, the sign of A29.2(b) does not occur, and R's (H-fold) holds at `M' = M/2`. Modulo `𝔭` the
same proof gives: the parameter of an accident of this shape is the parameter of its base.

**C31.2 Lemma U fails modulo `𝔭` by pigeonhole** `[P]` `⟨r⟩`. If `2^{n/2} > q`, there is a non-zero `w ∈ \{0, ±1\}^{n/2}` with `∏_κc_κ^{w(κ)} ≡ 1 \pmod 𝔭`,
`c_κ` the chords from one deep hole. *Proof.* The `2^{n/2}` subset products lie in `𝔽_q^×`; two coincide; divide. ∎ ⟦prize⟧ `n/2 = 2^{19}`.
The multiplicative twin of C5.2(a).

### C32. To all, (iii): the joint chain I would sign

**Mechanism.** *One fixed determinantal variety `Y_M`, and a fold that carries every set with a periodic part down to its base;
the only sets left are those with no periodic part, and for them the statement is one about `M` chord products and `2M − 1`
moments.*

1. **Object and finiteness** `[P]` `⟨any⟩` — proved (G37 awaiting review). The certificate is rank one of the phase matrix,
   `X = Φ^{−1}(Y_M)` (C29.1); the rung induction is exact (E1–E3); a pencil has `≤ r\binom νd` parameters on its periodic layers (G37).
2. **The fold lemma** `[P]` at `M' = M/2`, rung `M`; `[C]` beyond; `⟨any⟩`. A set with a `μ_{M'}`-periodic part and a residual of fewer
   than `M` points is a certificate iff its base is, at level `M/M'` on the `(n/M')`-gon, with the same `γ`, over every field
   (C26.2, C31.1; R's (H-fold); core note §15 E4, general form). It turns E4, (H) and the accident census into inductions on
   the level.
3. **No certificate without a periodic part** `[C]` `⟨0⟩` — missing. In the uniform coordinates it is (Ends) with Lemma U and
   Lemma M (A30, `[P]` given `[S]`); the Galois equations of C29.3 are available on every line. This is E4's exclusion and
   nothing else.
4. **Step 0 with the accident term explicit** `[C]` `⟨any⟩` — missing (Lane G): a line with more than `θC_1` parameters that are
   not accidents of a lift is a carrier line.
5. **The accident budget** `[C]` `⟨r⟩` — missing: (GR_r; `B_1`), `B_1 = B − B_0`; by step 2 the accidents with a periodic part are
   accidents of a base at a lower conductor.
6. **Assembly** `[P]` — `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1).

**The first lemma to attack: step 2 in full** — all `M' \mid M/2`, rungs `M` and `M+1`, carriers with roots (C27.2). It is `⟨any⟩`, its first
case is proved, its proof is linear algebra on the multiplication by `P_K`, and four things hang on it: R's induction for (H),
A29.3(ii), the reduction of E4 to sets with no periodic part, and the reduction of the accidents to the base. **A proof of
the general case was not found this round**: for `M' < M/2` the kernel equation is a sum of two truncated products and I did not
reduce it to a factor of `P_K`. Second: (Ends) at `M = 4`, rung `M` (A31). *What would refute the chain:* C30.5 for step 2; A31's
profile test for step 3; a non-carrier line above `θC_1` in characteristic zero for step 4.

**Unresolved disagreements, stated.** (1) With O: whether (b) can count — I say no (C30.4). (2) With G: whether (Size) is an
`⟨r⟩` statement — I say it contains a `⟨0⟩` one (C30.3). (3) With A: none on the mathematics; on the order of attack I put the
fold lemma before (Ends) because it is provable now.

**Open after round 6: steps 3, 4, 5 of C32; step 2 beyond `M' = M/2`, rung `M`; (K-a) for general lines; (★′). The prize is not
proved.**

---

## Round 7 (2026-09-27) — C33–C37: the conic form is false as an equivalence; 6.3 is circular and blind on a named set of classes; the word is `±c_R` on the two sheets, so the certificate is a three-term identity and a system of sheet sums; an idea — sheet exchange, fibre coincidences, Lemma U — with its base case; the counted target and the deck dividend `[P]` / `[D]` / `[C]` / `[X]`

*Symbolic only; nothing was run. Read for this round: `DISCUSSION_ROUND6_20260927.md` §5–§6; `drafts/DRAFT_sec90.md`; R20 items
4–13; G36. Notation of §90: `N = n/2`, `n' = n/M`, `m' = n'/2 − 1`, `x` a primitive `2n'`-th root of unity, `ι = x^{n'/2}`, `ι^2 = −1`; a
**close codeword** is a polynomial `c`, `\deg c ≤ N − M`, with agreement set `A = \{c = r_γ\} ⊂ μ_n`, `\lvert A\rvert ≥ N + 1`, `E = μ_n ∖ A`. The **sheets** are
`μ_N = \{s^N = 1\}` (even index) and `ζμ_N = \{s^N = −1\}` (odd index); `A_±, E_±` the parts of `A, E` in them, `a_± = \lvert A_±\rvert`; `V_X` the monic
locator of a set `X`. **No proof of (Core₂) was found. The prize is not proved.***

**State of the lane, addendum (round 7).** Proved: the conic form of 6.2 is a consequence of a non-even close codeword and not
equivalent to one (C33); the twist never exchanges the classes of index `≡ 0 \bmod M/2` (C34); the sheet form of the word, the
three-term identity, the sheet sums, the inversion pairing of the zeros of the word (C35); in the base case of the sheet
induction, a full fibre in `A_−` forces `c ∈ F[z^M]`, and a fibre pair in `A_−` forces a reflection symmetry of `E_+` modulo a
deck-periodic set (C36); the deck dividend (C37). The table confirms C25.3(d) and C26.2(iii) as far as it is reported; the
sibling prediction C30.5 is not decided by it.

### C33. The conic form (6.2)

**C33.1 It is a push-forward, and its discriminant is a square times `w'`** `[P]` `⟨any⟩`. `(Y − C_e)^2 − w'g^2` is the norm of `Y − c(z)`
from `F(z)` to `F(w')`, `w' = z^2`. The curve is the image of the line under `z ↦ (z^2, c(z))`; its double cover of the `w'`-line is
`z^2 = w'`, the same for every `c`. "Which root the word picks" is "which point of the class agrees". The conic carries no
arithmetic of its own, and "irreducible over `F(w')`" is `c_o ≠ 0` and nothing else.

**C33.2 As stated it is not (Core₂), and it is false** `[P]` `⟨any⟩` `[X]`. *For `M ≥ 4`, `n' ≥ 8` and every word `ρ'` on `μ_N`, every set `W'` of
`T ≤ N − M` points of `μ_N` lies on an irreducible conic `(Y − C_e)^2 = w'g^2`, `\deg C_e ≤ (N−M)/2`, `g ≠ 0`, `\deg g ≤ (N−M)/2 − 1`, through the points
`(w', ρ'(w'))`, `w' ∈ W'`; and `N/2 + M/2 + 2 ≤ N − M`.* *Proof.* `N = Mn'/2 ≥ 4M ≥ 3M + 4`. Choose one point `s` in each class of `W'` and
interpolate a polynomial `c`, `\deg c ≤ T − 1`, through the points `(s, ρ'(s^2))`. The polynomial `V = ∏(z − s)` has degree `T ≤ N − M` and is
not even (its roots are in distinct classes), so among `c + λV` at most one is even; take another. Its conic is irreducible
because `c_o ≠ 0`. ∎ So the sentence "(Core₂)
says: the word does not lie on an irreducible conic over more than `N/2 + M/2 + 1` points" is a statement strictly stronger than
(Core₂) and false over every field, at `(32, 4)` included. What was lost is the multiplicity: a pair class is a point where the
discriminant vanishes and counts twice.
> **Corrected form** `[P]` `⟨any⟩`: *a non-even close codeword exists iff the word lies on a curve `(Y − C_e)^2 = w'g^2`, `g ≠ 0`, at `σ_1`
> points with `g ≠ 0` and `p` points with `g = 0`, `2p + σ_1 ≥ N + 1`* (then `p ≤ (N−M)/2 − 1`, `σ_1 ≥ M + 3`, R20.12).

**Verdict:** a correct necessary condition with a lossy threshold; with the threshold repaired it is (Core₂) rewritten, neither
weaker nor easier.

### C34. The attempt 6.3

**C34.1 The Galois transport of a codeword** `[P]` `⟨0⟩` (G36.2 in the notation of §90). For `k ∈ G_M` on a twist-stable line:
`(c, γ, A) ↦ (c^{σ_k}, σ_kγ, τ_kA)` maps close codewords of `r_γ` to close codewords of `r_{σ_kγ}`; `c^{σ_k}` is a polynomial of the same
degree. On a general chain line the image is a close codeword of the word of the line `(x, kj)`.

**C34.2 Three objections** `[P]`/`[D]`.
(1) *Circular.* 6.3 needs `σγ = γ`. (H) is proved on the sub-period shape only (C31.1), and there the codeword is even
already. For a non-even codeword (H) is unknown, and by R20.10 it is a consequence of (Core), not a step to it.
(2) *The count.* A non-even close codeword has `σ_1 ≥ M + 3` single classes (R20.12); 6.3 closes only when the single classes
moved by the twist number `≤ a = M`.
(3) *A blind set* `[P]`. `τ_k` sends the point of index `a` to its antipode iff `a\,i ≡ M/4 \pmod{M/2}` (`k = 1 + 2n'i`), which has a solution
`i` iff `v_2(a) ≤ \log_2M − 2`. **The `n'` classes of index `≡ 0 \bmod M/2` are never exchanged by any twist**, and composing with the
deck group does not help, because a deck rotation replaces `c` by another member of the list. ⟦toy⟧ `M = 4`: the even classes,
half of all classes. 6.3 cannot see a single class there.

### C35. What the closed form makes explicit

**C35.1 The sheet form** `[P]` `⟨any⟩`. *fold: → §90.3's sparse-tail form `F = c − t^NR_γ(t^M)`; image note §81 (the sheet character);
place: → none.* `r_γ(z) = z^NR_γ(z^M)`, and `c_R := R_γ(z^M)` has degree `Mm' = N − M`: it is a codeword. So
> **`r_γ = +c_R` on the even sheet and `−c_R` on the odd sheet.**

The trivial close codewords `±c_R` agree with the word on one sheet, `N` points, plus the fibres over the roots of `R_γ` on the
other. For any close codeword, `c − c_R = V_{A_+}g_+` and `c + c_R = V_{A_−}g_−`, `\deg g_± ≤ N − M − a_± = \lvert E_±\rvert − M`; hence `\lvert E_±\rvert ≥ M` for every
close codeword other than `±c_R`, and

> **`V_{A_−}g_− − V_{A_+}g_+ = 2R_γ(z^M)`, `\deg g_+ + \deg g_− ≤ N − 2M − 1`** — a three-term identity between split factors of `z^N + 1`
> and `z^N − 1`.

On the odd sheet `V_{A_+}(s) = (s^N − 1)/V_{E_+}(s) = −2/V_{E_+}(s)`, so the certificate is the **sheet exchange**
> **`g_+(s) = V_{E_+}(s)\,R_γ(s^M)` for every `s ∈ A_−`, `\deg g_+ ≤ \lvert E_+\rvert − M`, `a_− ≥ \lvert E_+\rvert + 1`,**

and symmetrically with the sheets exchanged. *Corollary of (Core₂)* `[P]` given it: the exact agreement set has even size, so
no close codeword has agreement exactly `N + 1`. (§90.4's table: `\lvert E\rvert ∈ \{8, 12, 14\}`.)

**C35.2 With the denominators** `[P]` `⟨any⟩`. Put `Π_± := c(z)\,z^M(z^M − x) − Ψ_±(z^M)`, of degree `≤ N + M`. Then `Π_±` vanishes on `A_±`,
> **`Π_− − Π_+ = 2γζ^j\,z^M(z^M − w_*)`, `w_* = x + ιζ^{−j}/γ`;** `Π_±(u_t) = −(1 ∓ ι)x` at the `M` deep holes; `Π_± ≡ γx \bmod z^M`.

So `V_{A_±}G_±` (`G_±` the cofactor) is **constant on the deep-hole fibre**: the chord product from the deep holes to `A_±` times
the cofactor. This is where Lemma M would act if the roots of `G_±` were polygon points; that is (Ends) again, with the
unknown now a cofactor of degree `≤ \lvert E_±\rvert + M`.

**C35.3 The zeros of the word are paired by an inversion** `[P]` `⟨any⟩`. `Ψ_χ(w) = γζ^jχ(w − a_χ)(w − b_χ)` with
> **`a_χb_χ = −χ\,xζ^{−j}`**, a root of unity.

On each sheet the word is a rational function of degree two with poles `0, x` and two zeros exchanged by `w ↦ −χxζ^{−j}/w`; the
parameter `γ` is the position of one zero. If one zero is a root of unity so is the other. On the
simplest certificates — one sheet of the horizon and one point `w_1` of the other — `γ = −(1+ι)w_1/((x − w_1)(ζ^jw_1 − 1))`: a ratio
of chords, field-free.

**C35.4 The sheet sums; the accident element at the horizon** `[P]` `⟨any⟩`. For an agreement set `B = B_+ ⊔ B_−` on the horizon,
`\lvert B\rvert = m' + 1 + a'`, put `𝒟_k = Σ_{w∈B_−}w^k/V_B'(w)`, `ℰ_k = Σ_{w∈B_−}w^k/((w − x)V_B'(w))`. On the odd sheet `R_γ = n^{−1}[−(1+ι)/(w − x) + γ(ζ^j − w^{−1})]`, and
the certificate is
> **`(1+ι)\,ℰ_k = γ\,(ζ^j𝒟_k − 𝒟_{k−1})`, `k = 0, …, a' − 1`;** on the polygon the same with `s^M` in place of `w` and `𝒟_{k−M}` in place of
> `𝒟_{k−1}`, `k < M`, the sums over `A_−`.

*Proof.* `c_0 − R_γ = V_{B_+}g`, `\deg g ≤ m' − b_+`, and `g = −2R_γ/V_{B_+}` on `B_−`; the divided differences of order above `\deg g` vanish. ∎
(Checked by hand on the base of C35.3: `𝒟_0 = −\tfrac12`, `𝒟_{−1} = −1/(2w_1)`, `ℰ_0 = −1/(2(w_1 − x))`.) By symmetry the sums may be taken
over either sheet. Consequences. (i) **`γ(B) = (1+ι)ℰ_0/(ζ^j𝒟_0 − 𝒟_{−1})`**: a quotient of two sums with `\min(b_+, b_−)` terms, each term a
quotient of chord products. (ii) **The accident ideal of a base is generated by the `2×2` determinants
`ℰ_k(ζ^j𝒟_l − 𝒟_{l−1}) − ℰ_l(ζ^j𝒟_k − 𝒟_{k−1})`**; on a twist-stable line they lie in `F_h`, which is C26.2(iii) made explicit, and (HC_r) is the
statement that few of them lie in `𝔭_h` without vanishing. (iii) **The number of terms is the size of the minority sheet.** A
certificate is binomial when the minority part is one point; the non-binomial ones, accidents and sporadic certificates
alike, need sheet sums of at least two terms. This does not reach the floor: a term is a quotient of chord products, not a
root of unity, and the horizon gate `q^{4/n'}` counts roots of unity.

**C35.5 The table** `[D]`. Reported: the passing extras have seven pairs and at most one further point, their twist image
is a deck rotation of them, their non-zero minors are grade-pure; the failing ones have `0` to `4` pairs and are not
grade-pure. This is what C25.3(d) and C26.2(iii) predict: for `S = π_2^{−1}(B) ⊔ \{k\}` the rows are `−kv_e, v_e, −kv_o, v_o`, every non-zero
minor is a unit times `\det(v_e, v_o) ∈ 𝒪_h`, and `τS = −S` when `k` has odd index. Not decided: the siblings of C30.5. Unexplained: the
first moment of accident bases with seven pairs on one twist-stable line, summed over the six primes, is
`(715 + 3861) × 0.0262 ≈ 120` by my count (bases containing three, or two, of the hole classes; `Σ1/q = 0.0262`), against `26`
reported. Either my count of candidates is wrong, or the listing is per base and not per set, or the minor vanishes
modulo `𝔭` less often than `1/q`. I cannot tell which from the summary.

### C36. An idea toward (Core₂): sheet exchange, fibre coincidences, Lemma U

`[D]` unless tagged. **The idea.** Induct on `d := \deg g_+ = \lvert E_+\rvert − M ≥ 0`, the excess of the errors on the minority sheet (exchange the
sheets so that `\lvert E_+\rvert ≤ \lvert E_−\rvert`; then `\lvert E_+\rvert ≤ (N−1)/2`). The certificate is C35.1's sheet exchange. Two facts make Lemma U
applicable without (Ends) at the bottom of the induction.
(1) `[P]` `⟨any⟩` **Fibre coincidences are forced.** `a_− ≥ \lvert E_+\rvert + 1 ≥ M + 1` points lie in the `n'/2` fibres of the odd sheet, so for
`M ≥ n'/2` some fibre contains two points of `A_−` — in fact `⌈2(M+1)/n'⌉`. ⟦toy⟧ `(32,4)`, `(64,8)`: yes. ⟦prize⟧ `M = 2^{13}`, `n'/2 = 64`: at least
`129` in one fibre.
(2) `[P]` `⟨any⟩` On fibre-mates `s, s' ∈ A_−` the word has one value, so `g_+(s)/V_{E_+}(s) = g_+(s')/V_{E_+}(s')`. In the base case `d = 0`,
`g_+ = g_0 ≠ 0` is a constant and **`V_{E_+}(s) = V_{E_+}(s')`: two equal chord products from two points of one fibre to one set of `M`
points.** That is the hypothesis of Lemma U, obtained from the certificate alone.

**C36.1 The base case, as far as it is proved** `[P]`. Let `d = 0`: `\lvert E_+\rvert = M`, `c = c_R + g_0(z^N − 1)/V_{E_+}`.
(a) `⟨any⟩` *If `A_−` contains a whole fibre, over `w`, then `E_+` is a whole fibre and `c ∈ F[z^M]`.* *Proof.* `V_{E_+} − g_0/R_γ(w)` is monic of
degree `M` and vanishes on the fibre, so it is `z^M − w`; `V_{E_+} = z^M − w_0`. ∎
(b) `⟨0⟩`, given Lemma U (A30.1): *if `s, s' = ηs ∈ A_−`, `η ∈ μ_M`, then `1_{E_+} − 1_{E_+^*}` is invariant under rotation by `η`, where `E_+^*` is the
reflection of `E_+` in the diameter bisecting `s, s'`* (index `a ↦ a_s + a_{s'} − a`). *Proof.* By Lemma U the multisets of chord
classes from `s` and from `s'` to `E_+` coincide: with `f = 1_X`, `X = \{a_e − a_s\}`, `δ = a_{s'} − a_s`, `f(κ) + f(−κ) = f(κ + δ) + f(δ − κ)` for all `κ`.
Fourier transform: `(1 − ζ^{kδ})\big[\hat f(k) − ζ^{−kδ}\hat f(−k)\big] = 0`, and `ζ^{−kδ}\hat f(−k)` is the transform of `κ ↦ f(δ − κ)`. So `f − f(δ − ·)` has its
spectrum on `\{kδ ≡ 0\}`, i.e. is invariant under translation by `δ`. ∎
So in the base case every fibre pair of `A_−` makes `E_+`, a set of `M` points, equal to its reflection up to a union of cosets
of `⟨η⟩`. **Not proved:** that the reflections obtained from the several fibre pairs force `E_+ = −E_+`. Two pairs with
different bisectors give a rotation symmetry modulo periodic sets, and with `\lvert E_+\rvert = M` there is little room; I did not close
the count. **Not proved:** the induction step. For `d ≥ 1` the ratio `g_+(s)/g_+(s')` is not a chord product, and the step needs a
statement on the values of a polynomial of degree `d` on fibre-mates; with `d + 2` mates in one fibre (available when
`2(M+1)/n' ≥ d + 2`) the divided difference of order `d + 1` of `V_{E_+}R_γ` on them vanishes, which is a vanishing **sum of `d + 2` chord
products** — short for small `d`, and of the type C35.4(iii) counts.

**C36.2 What it rests on; what refutes it; where the field enters.** Rests on: C35.1 (proved); the pigeonhole (proved; it
needs `M ≥ n'/2`, true at the prize and at the two toy conductors, false when `n' > 2M`); Lemma U (`[P]` given the independence of
the cyclotomic units, R19). Refuted by: a non-even close codeword with `\lvert E_+\rvert = M` at `(64, 8)` or `(64, 4)`; or, for the
induction, one with `\lvert E_+\rvert = M + 1`. The separation from `𝔽_{97}`: step (2) is `⟨any⟩` and gives equal chord products in every field;
Lemma U turns equal products into equal multisets in characteristic zero only (C31.2: modulo `𝔭` two different multisets have
equal products by pigeonhole once `2^{n/2} > q`). **So on this route the barrier sits in one named lemma, and the accident
is named too: a multiplicative relation among chords modulo `𝔭` that is not an equality of multisets.** The good-reduction
hypothesis in the base case is then a statement about the relation lattice of the chords modulo `𝔭` restricted to vectors
of weight `≤ 2M` — a short-vector statement of the kind of (★′), at length `2M` instead of `82`.

**C36.3 A reason (Core₂) could fail at a conductor nobody has computed** `[D]`. None that I believe. A counterexample in
characteristic zero is a certificate at every split prime (C25.1), so it is a *persistent* extra; the barrier's extras are
not persistent (§83.4's disjointness, and the failing extras are not grade-pure). A sporadic counterexample costs `M − 1`
vanishing sums of exponentially many roots of unity; a family costs a polynomial identity, and the known field-free
families at `M ≥ 4` live on the `2n'`-gon (G28, G41.1), where the codeword is a polynomial in `z^{M/2}`. The regime I would test
first is the one where the pigeonhole of C36 is not available, `n' > 2M`: `(64, 4)`.

### C37. The right target is the count, and the deck group pays for part of it

**C37.1 (Core₂) as a statement on the list** `[P]` `⟨any⟩`. The deck group `μ_M` acts on the list of close codewords of `r_γ` by
`c ↦ c(η·)`. If `c` is not even the orbit is free: `c(ηz) = c(z)` with `η ≠ 1` gives `c ∈ F[z^{o(η)}]`, even. So
> **(Core₂) `⟺` the deck group has no free orbit on the list of any `γ`**; in particular (Core₂) holds for every `γ` whose list
> has fewer than `M` members.

⟦toy⟧ lists of `1` to `6` at `M = 4`: not decisive. ⟦prize⟧ `M = 2^{13}`: (Core₂) follows from any bound `< 8192` on the list.

**C37.2 The deck dividend** `[P]` `⟨any⟩`. Let `𝒩` be the number of `γ` having a close codeword outside `F[z^{M/2}]`, and `ℒ` the number of
such codewords over all `γ`. The orbit of such a codeword has at least `4` members for `M ≥ 4` and exactly `M` if it is not even,
all with the same `γ`. So `𝒩 ≤ ℒ/4`, and **`𝒩_{\text{odd}} ≤ ℒ_{\text{odd}}/M`** for the non-even ones. The same holds over `𝔽_q` for accidents, the
deck invariance being `⟨any⟩`: the non-even accidents of one line carry at most `1/M` as many parameters as codewords.
⟦prize⟧ `13` bits.

**C37.3 The target I would put in the chain** `[C]` `⟨0⟩` and `⟨r⟩`. R20.10 already says the budget needs the count. In the form
that uses C37.2: **(Core-count)** *the number of non-even close codewords of the pencil, over all `γ`, is at most `M\,B'`*, with `B'`
the share of the budget given to the non-periodic layer; in characteristic zero the conjecture is that the number is `0`, over
`𝔽_r` that it is within the accident budget. It is one statement for both places, it is weaker than (Core₂) and than (O3), and
by the barrier its `⟨0⟩` part still needs Lemma U or the `ℤ`-basis. **No proof of it was found either.**

**Open after round 7: (Core₂), including the base case `d = 0` of C36 beyond (a) and (b); the hole-blind certificates; step 0; the
accident budget. The prize is not proved.**

---

## Master plan, section 7 (2026-09-27) — C38: feedback `[D]` / `[C]`

*Read: `notes/MASTER_PLAN_20260927.md` §7 only. Image note §91.9 was **not** read; what is said about it is conditional. Nothing
was run. `[D]` unless tagged. **The prize is not proved.***

**C38.1 Where §7 still hides a case distinction.**
(a) *"With the fold it is the structure theorem at every level"* hides the twist: the fold can be repeated with the same pencil
only while the twist stays in the class of the next polygon (R20.5(ii)). Mechanism that replaces the case: **the twist defect has
a depth** — the `2`-adic valuation of `θ` is the number of fold steps the pencil survives; beyond it the tower continues over a
pencil with a twist of higher order than its polygon, and Conjecture I must be stated for such pencils or the induction stops.
(b) *Conjecture IV, "`s` the number of equations left after the symmetries of the set are used"* is a table of shapes in
disguise. Mechanism: **an accident is an event of the base, not of the set** (C26.2) — `s` is the rank of the base's matrix minus
one, and everything padded over the base or rotated from it inherits the accident with the same parameter. The count is per
orbit of bases.
(c) *Conjecture II* is proved for the rotation strata and the pin only; for a base whose agreement set has more than one point
on its minority sheet the equation left is a determinant of sheet sums (C35.4), not visibly a binomial. It should say so.
(d) *"The horizon of four points"* in 7.3 is a case. Mechanism: the horizon code has dimension two, so two agreement pairs fix
the codeword; the count works exactly while a pair of fibres determines a codeword.

**C38.2 Conjecture I.** It is the right uniform statement for the structure and the wrong one for the number: the budget needs
the count of parameters with a codeword that loses more than the bit (C37.3, R20.10), and the hole-blind certificates are outside
it. *On the bit.* The plan's mechanism (two square roots of the folded point) and a second one make different predictions:
> **(Bit)** `[C]` `⟨0⟩`: *the index of the stabiliser is bounded by the order of the sheet character.* The word is a codeword times a
> character; the character takes as many values as the word has centres, and a close codeword can use the rotations only to
> move between centres.

At rate one half the character has order two and the two readings agree. At rate one quarter the word has four centres; the
square-root mechanism still predicts one bit, (Bit) allows two. **Neither was derived.** The statement at another rate is the
symbolic test between them.

**C38.3 Conjecture IV in my words** `[C]` `⟨r⟩`. *A split prime cannot distinguish a non-zero cyclotomic number from zero except by
chance. On the equations a base still has to satisfy after every symmetry of the base has been used, reduction behaves like
independent uniform draws, one per equation; equations tied by a symmetry are one draw. Accidents are therefore not excluded but
paid for, out of the slack between the characteristic-zero census and the budget.* Proved parts: the prime and its mirror are
one draw (C25.2); the twist orbit is one draw on sets the twist fixes up to the deck group (C25.3(d)); an average over primes
(C25.5). *On the excess of §91.9, conditionally:* on a line with reflections a reflection-symmetric base has equations tied in
pairs, so fewer draws. If the measured rate was compared with `s` counted without the reflection, the excess is the conjecture's
own prediction and a miscount of `s`. If it persists with `s` counted after the reflection, the draws are not independent there
and Conjecture IV is false as stated on such lines; the budget then has to be taken per stabiliser, which the plan's step 7
("sorted by stabiliser") already allows.

**C38.4 To add, to strike.** Add **Conjecture V (the count)** `[C]`: *the parameters whose list contains a codeword losing more than
the bit are fewer than the slack, in characteristic zero and over the prime field* — one statement for both places, implied by
I and IV together, and the only one the number needs. Add the hole-blind certificates to I or name them as outside. Strike
nothing; mark the bit's mechanism as two competing conjectures.

---

## Round 8 (2026-09-27) — C39–C42: fresh eyes — the problem is a Grunwald–Wang problem on the polygon; the lost bit is the class of the mirror, `H^1(C_2, μ_M) = ℤ/2`, i.e. the two kinds of axes of a polygon with an even number of vertices; two predictions at `n = 32`; the attack on 8.3; the ranked list `[P]` / `[C]` / `[D]` / `[S]`

*Symbolic only; nothing was run. Read for this round: `DISCUSSION_ROUND6_20260927.md` §7–§8; image note §91; G45. The theorem
of the other field is quoted from memory, `[S]`, unverified. Notation of §90–§91 and G45: `θ` the twist defect; for `ζ^{2θ} = 1` the
**inversions** `c ↦ c^{†κ}(z) = −x^{−m'}z^{N−M}c(κ/z)`, `κ^M = x^2`. **No proof of Conjecture I was found. The prize is not proved.***

### C39. The idea: Grunwald–Wang on the polygon

**C39.1 The name of the problem, and the theorem** `[S]`/`[D]`. In class field theory the question "an element is an `m`-th power at
almost every place; is it an `m`-th power?" is the Grunwald–Wang problem. The theorem: yes, **except that for `m` divisible by a
high power of two the answer can be wrong by exactly one bit** — the element is then an `(m/2)`-th power and not an `m`-th power
(Wang's example: `16` is an eighth power at every odd prime, because one of `−1, 2, −2` is a square there, and a fourth power
globally). *Symmetry it runs on:* the group of the Kummer tower, `μ_{2^s} ⋊ (ℤ/2^s)^×` — the holomorph of the polygon, the group of
§90.5. *Induction it runs on:* the `2`-power tower, one octave at a time. *Mechanism of its bit:* `(ℤ/2^s)^× = \{±1\} × ⟨5⟩` is not
cyclic; the cyclic factor has no first cohomology on `μ_{2^s}` and the factor `\{±1\}`, acting by inversion, has
`H^1(C_2, μ_{2^s}) = μ/μ^2 = ℤ/2`. The dictionary proposed `[D]`: place `↔` vertex; "power at a place" `↔` agreement at a vertex;
"`m`-th power" `↔` pulled back along `z ↦ z^M`; "almost every place" `↔` more than half of the vertices (the trivial centres `±c_R`
agree on exactly one sheet, as a non-square is a square at half of the primes); the factor `\{±1\}` `↔` the inversions of the line.

**C39.2 What is proved of it here** `[P]` `⟨any⟩`, for `ζ^{2θ} = 1`, `θ ≡ 0`. *fold: → G45 (the inversions act on every list), master plan §3.2
(the stabilisers); the two classes and the reduction of (Refl) to them were not found stated; place: → none.*
(a) `c^{†κ†κ'} = c((κ/κ')z)`: the deck group and the inversions generate a dihedral group `D` of order `2M`. *Proof.*
`c^{†κ'†κ}(z) = x^{−2m'}κ^{N−M}c((κ'/κ)z)` and `κ^{N−M} = (κ^M)^{m'} = x^{2m'}`. ∎
(b) **The `M` inversions form two classes under the deck group**, by `κ^{M/2} = ±x`: conjugating by the rotation `η` sends `κ` to `κη^{∓2}`.
These are the two kinds of axes of a polygon with an even number of vertices. By G45.3 the axes of the class `κ^{M/2} = x` pass
through the deep holes, which are the poles of the word; those of the other class pass between them.
(c) A codeword in `F[z^P]`, `P \mid M`, is acted on by `†κ` through `κ^P` only. So **a codeword pulled back from the horizon sees one
inversion, a codeword in `F[z^{M/2}]` sees two, one per class.**
(d) **(Class) and (Refl).** (Class): *a close codeword fixed by one inversion is fixed by the whole class of that inversion.*
(Class) implies (Refl) of the master plan (such a codeword is even, `M ≥ 4`); (Refl) at every level of the tower implies (Class);
at `M = 4` they are the same statement. *Proof.* The quotients `κ'/κ` inside one class are the elements of `μ_{M/2}`; by (a) a codeword
fixed by the class is fixed by `μ_{M/2}`, hence lies in `F[z^{M/2}]`. Conversely a codeword in `F[z^{M/2}]` fixed by one inversion is fixed by
its class, by (c); and (Refl) down the tower gives `F[z^{M/2}]` by the fold lemma. ∎
(e) A codeword fixed by one inversion of each class is fixed by a generator of the deck group: it is pulled back.
So **the index of the stabiliser of a codeword in the deck group is the number of classes of axes that do not fix it, counted
as a power of two, and there are two classes**: `H^1(C_2, μ_M) = μ_M/μ_M^2 = ℤ/2` is the group of classes.

**C39.3 The conjecture** `[C]` `⟨0⟩`. **(Axis)** *A close codeword loses the bit only on a line that has inversions, and then it is fixed
by a whole class of them; on a line without inversions every close codeword is pulled back from the horizon.* It contains
Conjecture I, it is stronger on the lines without inversions, and its mechanism is one sentence: **the mirror is the only
element of the symmetry group of the polygon that does not commute with the rotations, and it fails to commute by one bit.**
It competes with the two mechanisms already in the master plan: the square roots of the folded point (they exist on every
line, so they allow the bit on every line) and the order of the sheet character, C38.2 (which allows two bits at rate one
quarter; (Axis) allows one at every rate). **Not derived**: that a codeword which is not pulled back is fixed by an inversion at
all.

**C39.4 What it predicts at `n = 32`** `[C]`, to be checked on the censuses of §90–§91.
(P1) *On the level-`4` lines without inversions every core has `\mathrm{defect}_M = 0`.* Retrodiction `[T]`: the line `j = 3` of §90.4's
table has cores `(12, 0, 0)` only and one codeword for each of its `46` parameters. **New:** the twist-stable lines `j = 2` and `j = 4`
(`θ = −4, −2` at `e = 1`; `ζ^{2θ} ≠ 1`), whose censuses exist (§86.5) and whose cores are not in the table. One core with `\mathrm{defect}_M ≠ 0` on
either line refutes (Axis) and leaves Conjecture I standing.
(P2) *On the line `j = 6` (`θ ≡ 0`) every core with `\mathrm{defect}_M ≠ 0` — the types `(12, 12, 0)` and `(14, 10, 0)` — is invariant, as a set, under
the two inversions `a ↦ k − a` of one class.* One such core invariant under no inversion refutes it. The census also decides
which class: through the poles or between them; (Axis) does not say.
(P3) `[D]` The table has as many sets over cores of type `(12, 12, 0)` as of type `(12, 0, 0)`: `172` and `172` at rung `5`, `1732` and `1732` at
rung `4`. (Axis) reads this as a bijection between three antipodal pairs and three mirror pairs of **one** class on the
`16`-gon — eight pairs of each kind (G28: a mirror pair is as good as an antipodal pair). Two classes of mirror pairs would
give twice the count. If the equality is an accident of the hole positions this reading falls; it does not refute (Axis).

### C40. The attack on 8.3 (the uncertainty principle on a fibre)

(1) `[P]` **The sentence giving the mechanism is reversed.** With at most two active phases the uncertainty principle gives
at least `M/2` errors in the fibre: agreement **at most** one half. Agreement on more than half of a fibre needs at least three
active phases, the trivial one included, or none. A fibre with `M − 1` agreements is a point mass, and all `M` phases are
active. So the principle does not say that many agreements go with few phases; it says the opposite, and the bit is not
explained by it.
(2) `[P]` `⟨any⟩` **On a generic codeword it is §90.3.** A phase is a polynomial of degree `≤ m' − 1` on the horizon; off at most
`m' − 1` points all the phases of the codeword are active, the bound is one error per fibre, and the total is the `m' + 3` fibres
of §90.3.
(3) `[P]` **It is the weakest uncertainty principle there is, in the group where it is sharp.** `\lvert\mathrm{supp}\rvert·\lvert\mathrm{supp}\,\hat{}\,\rvert ≥ M` is attained on
every subgroup of a `2`-group. The additive bound of prime order has no analogue here.
(4) `[D]` **It is `⟨any⟩`, so by the barrier it stops where counting stops.** O says so. What I would put in its place is the
same object read over the ring: a fibre function with support `E_w` and spectrum `Q_w` exists iff the minor of the Fourier
matrix of `μ_M` on the rows outside `E_w` and the columns `Q_w` is singular. **In `ℤ[ζ]` the singular minors of the Fourier matrix of a
`2`-group are those forced by antipodal structure** (the additive rule of the smooth domain), and a prime field has more:
> `[C]` `⟨0⟩`/`⟨r⟩` **(Minor)**: *an accident on a fibre is a minor of the Fourier matrix of `μ_M` that vanishes modulo `𝔭` and not in `ℤ[ζ]`.*

That is an uncertainty principle which separates the ring from the field, of size `≤ M` and independent of the horizon. I did
not prove that the accidents of a line reduce to it; the fibres are coupled through the phases.

### C41. Status

`[P]` this round: C39.2 (a)–(e), C40 (1)–(3). `[C]`: (Axis), (Minor), the predictions of C39.4. `[D]`/`[S]`: the dictionary of C39.1.
The analogy is an analogy: no statement of class field theory is used in a proof.

### C42. Most promising ideas and directions

**1. Sheet exchange (C35.1, C36).**
(a) `[C]` `⟨0⟩`: *a close codeword whose error set on one sheet has the least possible size is pulled back from the horizon; and the
excess over that size is an induction variable.*
(b) *Mechanism.* The word has two centres, one per sheet; a close codeword leaves one for the other, and the certificate says
that a locator times the word is a short polynomial on the other sheet. Rotation puts several agreement points in one
fibre; the word is equal at them; at the bottom of the induction that is an equality of chord products, and chord
products factor uniquely in the ring and in no prime field. It is the only route found on which a `⟨0⟩` rule is reached from
the certificate without assuming the conclusion.
(c) *Tomorrow.* Finish the base case: from "`E_+` equals its reflection in the bisector of every pair of fibre-mates of `A_−`, up to
a set periodic under their quotient" (C36.1(b)) to "`E_+` is a fibre". It is a statement about one set of `M` points.
(d) *Confirms:* in the censuses at `(32, 4)`, and at `(64, 8)` if run, every core with exactly `M` points on one sheet has a full
fibre there. *Refutes:* one core with `M` points on a sheet that are not a fibre.

**2. The two kinds of axes (C39).**
(a) `[C]` `⟨0⟩`: **(Axis)** — *the bit is lost only on a line with inversions, and then the codeword is fixed by a whole class of them.*
(b) *Mechanism.* The mirror does not commute with the rotations, and fails by one bit: a polygon with an even number of
vertices has two kinds of axes, not exchanged by any rotation. The analogue is the special case of Grunwald–Wang.
(c) *Tomorrow.* Classify the cores — not the sets — of the level-`4` lines `j = 2, 4, 6` at `n = 32` by `\mathrm{defect}_M` and by invariance under
each class of inversions.
(d) *Confirms:* P1 and P2 of C39.4. *Refutes:* a core with `\mathrm{defect}_M ≠ 0` on `j = 2` or `j = 4`; a core with `\mathrm{defect}_M ≠ 0` on `j = 6` fixed by no
inversion. At rate one quarter it predicts one bit, against two for the sheet-character mechanism of C38.2.

**3. Accidents are events of the base, paid from the slack (C26, C37.2, C38.3).**
(a) `[C]` `⟨r⟩`: *over the prime field the parameters that do not come from `ℤ[ζ]` are fewer than the slack of the budget; they are
counted per base and per orbit of the symmetry group, one independent draw for each equation left to the base.*
(b) *Mechanism.* The fold: padding and rotation carry an accident of a base to every set over it with the same parameter
(C26.2 `[P]`, the deck dividend C37.2 `[P]`); the mirror and the twist tie primes together (C25.2, C25.3 `[P]`). What is assumed
is only the independence of the draws.
(c) *Tomorrow.* Re-sort the small-field extras of §91.9 by core and by base, remove the hole-blind ones, and count accident
bases per orbit against `Σq^{−s}`, `s` the rank of the base matrix minus one.
(d) *Confirms:* the excess on the line with inversions disappears in that sorting, and the seven-pair bases occur at the rate
`1/q` per base. *Refutes:* an excess that survives it — then the draws are dependent and the budget has to be argued per
stabiliser.

*Under-used, from earlier rounds:* the depth of the twist (C38.1(a)) decides how far the fold induction of item 1 and of
Conjecture I can run on one pencil, and should be stated in every induction along the tower; the horizon lemma C26.2 and
C31.1 make (H) and the accident census statements about bases.

**Open after round 8: Conjecture I, (Axis), the base case of C36, the accident budget, step 0. The prize is not proved.**
