 # THE PRIZE — ROUND 332 (analytic): T4 attacked at the antipodal-pencil extremal question — **the parity stratum is closed, unconditionally**: on antipodal sets the two member-conditions **decouple by chirality** (332-C: window `j` sees only spectrum positions `≡ j mod 2`), the divisor cloud admits **no nonzero quadric** (332-E, a slot-freeing interpolation lemma), so a pencil whose Wronskian quadric swallows the full stratum has its `2×2` condition matrix of **rank `≤ 1` over the function field** — hence is either a **pinch** (row-proportional: `≤ 1` bad `γ`, the rest of the stratum lands in the mutuality-deleted base) or a **one-condition ride** (column-proportional: every antipodal set names its member through *one* downstairs rung-1 map, so the stratum's bad-`γ` count is the image of a degree-1 rational map on the level-`n/2` cloud, `≤ C(128,63) = 2^{124.149}`) — **the antipodal pencil, the crystal-ratio pencil and the pure-odd pencil are exactly the rides, and `2^{124.149}` is the cap for every pencil with full parity contact: 1.85–3.85 bits under the allowance across all admissible `p`, 2.85 at the design point**; partial contact recurses down the fold and **terminates at the prize's own parameters** (`|T̃| = 63` is odd, so the downstairs pair-stratum is empty and the odd-crystal residue is `2^{67}`-grade); the **boundary mechanism is capped elementarily** (332-D: members within Hamming distance `r ≤ 32` of the code contribute `≤ 2r+2 ≤ 66` bad `γ`, with the mutual condition doing exactly the work of deleting the joint agreements); and the assembly leaves T4 resting on **the same two debts T3 already owes** (cleanliness; the char-0 no-third-mechanism classification) — **no new debt**: the antipodal pencil is extremal among every classified mechanism, and rung 2 is revealed as **the first rung where a safety mechanism exists at all** — one window per member has no determinant, which is *why* rung 1 is attacked and rung 2 is defensible

  **2026-08-19.** Analytic; no computation run. Instruction: prove T4 at the antipodal-pencil
  extremal question; reread `INSIGHTS.md`. Notation as in R331: threshold `s = k+2 = 130`,
  `T = S^c`, `m = n-s = 126`; the two rung-2 forms of a word `w` at `T` are consecutive windows
  `L_j^{(w)}(T) = \sum_l (-1)^l e_l(T)\,u^w_{j+l}`, `j = 0,1`, linear in `w` (R125/321-A; the exact
  index origin never enters below). Pencil `(f_1,f_2)`, members `W_γ = f_1 + γf_2`.

  ---

  ## 0. The object (332-A), sharpened from R331

  By R331's Lemma 331-A1 and the size-`s` reduction, with `B := \{T : \text{all four forms of }
  f_1,f_2\text{ vanish}\}` (the correlated/base family — exactly what Def 4.3's *mutual* clause
  deletes):

  > ### `\;\#\{\text{bad }γ\} \;=\; \#\{γ ∈ 𝔽 \;:\; Z^{(s)}(W_γ) \setminus B \;≠\; ∅\}\;` — **the number of pencil members owning at least one non-correlated witness set.** A member with `2^{250}` witness sets
  and a member with one witness set each contribute exactly one bad `γ`.

  Two degeneracies, settled first: if the window data of `f_2` is a scalar multiple of `f_1
  (row-proportionality as constants), every member's conditions are proportional to `f_1`'s and at
  most one `γ` kills the constant — `≤ 1` bad `γ`. If `f_2 ∈ 𝒞`, no bad `γ` at all. WLOG ne

  **Why rung 2 and not rung 1.** A member is close iff its `\binom{}{}`two forms vanish at
  cloud point. At rung 1 there is **one** form per member; every cloud point `T` then names one
  member (`γ(T) = -L^{(f_1)}(T)/L^{(f_2)}(T)`), no coincidence is demanded, and the count i
  image size — which is why rung 1 is attacked (331-C's quotient pencil realises `2^{243.6}` of
  it). At rung 2 a member needs **two** windows to vanish at the *same* `T`:

  > **332-B (the Wronskian quadric).** `T` is rank-`≤1` for the pencil iff
  > `\;Q(T) := L_0^{(f_1)}L_1^{(f_2)} - L_1^{(f_1)}L_0^{(f_2)}\,(T) = 0` — one quadratic condition
  > in `(e_l(T))`, the fold Wronskian of R204/R297, equivalently the coincidence locus of t
  > degree-1 rational maps `γ_0 = -L_0^{(f_1)}/L_0^{(f_2)}` and `γ_1 = -L_1^{(f_1)}/L_1^{(f_2)}`.
  > Generic heuristic: one field-element condition, `\binom{n}{m}/p = 2^{-3.4} < 1` **sets*
  > a generic pencil has not even one rank-1 set. All super-background mass must come from
  > structure, and INSIGHT 5's law (one free condition per structure) is what the rest of t
  > round cashes at the quadric level.

  ---

  ## 1. 332-C: the fold decouples the two windows by chirality (proved)

  Let `T` be antipodal: `m = 126` points in `63` pairs `\{t,-t\}`, `T̃ = \{t^2\} ⊂ μ_{128}`,
  `|T̃| = 63`. Then `e_{odd}(T) = 0` and `e_{2i}(T) = (-1)^i e_i(T̃)`)

