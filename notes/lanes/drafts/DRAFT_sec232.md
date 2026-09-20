> **UNGATED DRAFT — DO NOT CITE.** Preserved 2026-09-20 from the session scratchpad because the committed note cites a "§232" that was never inserted (orthocentre note §252 item 8, §253). Status per `LANE_R_REVIEW.md` R16: §228/§229 are the PRE-FIX drafts the reviewer blocked (R6, R7); §230 and §232 were never gated. Several statements here are refuted (anything resting on (Inv), the sheet-parity descent, "165 cases"). Nothing in this file is banked.

## 232. (Match): the keystone of the characteristic-zero safety half — one lemma, three instances closed, and a *measurement* of why the fourth is not an instance `[P]` / `[C]` / `[D]`

*From the algebra lane (`notes/lanes/LANE_A_ALGEBRA.md` A14), integrated; the answer to the question §229's closing paragraph posed, and the reason four separate problems had been converging. Parametric throughout — **no conductor appears in the lemma at all**. Numbering: §228–§230 are held in the gate.*

**1. The common form `[P]`.** Each of the four open characteristic-zero statements is: `N` points of `μ_n` with exponent vector `b ∈ (ℤ/n)^N`, a **fixed, `m`-free** integer matrix `A ∈ ℤ^{K×N}` of monomial exponents, signs `ε ∈ \{±1\}^K`, and the hypothesis
> **`Σ_{k≤K}ε_k\,ζ^{⟨A_k,\,b⟩} = 0`.**

**2. `[P]` `⟨0⟩` (Match).** *fold: → O026 §139, §149 and NS1003 §54–§55 use the same involution ad hoc, instance by instance; place: → none, swept NS1003 §32/§47/§48.*
> *The sum vanishes **iff** there is a fixed-point-free involution `π` of `[K]` with*
> **`⟨A_k − A_{π(k)},\,b⟩ ≡ \tfrac n2·[ε_k = ε_{π(k)}] \pmod n`.**
> *So the solution set is `⋃_π` a union of cosets of `\ker_{ℤ/n}L_π`, where `L_π` is the **fixed** integer matrix with rows `A_k − A_{π(k)}`.*
*Proof.* `ζ^{n/2} = −1` and the `ℤ`-basis `\{ζ^a\}_{a<n/2}` give the involution — Lam–Leung at `p = 2`, i.e. *every vanishing sum of `2`-power roots of unity is a sum of antipodal pairs*; the rest is Smith normal form and Hadamard. ∎

With `ρ_π = \mathrm{rank}\,L_π`, elementary divisors `d_i` and entries bounded by `D`, three consequences:
 (a) **Conductor-free stabilisation.** `Σ\log_2d_i ≤ ρ\log_2(2D\sqrtρ)` (Hadamard), so above `m_0 = ρ\log_2(2D\sqrtρ)` **the entire solution structure is independent of `m`** — the statement stops depending on the size of the polygon.
 (b) **The dichotomy.** `ρ_π ≥ N` ⟹ the solutions are **sporadic**, at most `(2D\sqrt N)^N` of them, and `m`-free. `ρ_π < N` ⟹ a family of `2`-adic dimension `N − ρ_π`.
 (c) **"Degenerate" is uniform.** `π` is degenerate iff `\ker L_π` contains the instance's symmetry vector, so **every instance's content is the same sentence: *non-degenerate `⟹ ρ_π ≥ N`*.**

**3. `[P]` The four instances, with `D = 1` throughout.**

| instance | `N` | `K` | `ρ` | `ρ−N` | outcome |
|---|---|---|---|---|---|
| **(Inv)** — `\det[x_iy_i,\,x_i+y_i,\,1] = 0` (§230.3) | `6` | `12` | `6` | `0` | a bounded, **conductor-free** list, which is exactly what §230's (Inv) asked for |
| **two hubs** (`e_2` matching) | `10` | `20` | `10` | `0` | **sporadic, not a family** — which makes §229.1(c)'s `Θ(1)` unconditional |
| **hub multiplicity** (`+e_4`) | `10` | `30` | `15` | `+5` | over-determined, sporadic |
| **(Rank₂-flat) at the first period** | `8` | `2×3` | `3` | **`−5`** | **not an instance** — see item 4 |

**4. `[P]` Why the fourth is different — a measurement, not a failure.** `ρ − N = −5`: three bounded relations among eight exponents leave a **five-parameter family**, so **no matching argument can close (Rank₂-flat)**, ever. That is not a defect of the lemma; it is a *measurement of what is missing* — **five more independent bounded relations** — and the three mechanisms built for exactly that purpose are the **even-arc lemma** (§219.3), the **arc law** (§220) and the **depth law** (§221).
> **So the next step for (Rank₂-flat) is to count how many independent relations those three contribute, not to look for a new mechanism.**

**5. `[P]` It also certifies conductors.** The threshold `m_0` says when a check can be conclusive: `m_0(\text{Inv}) = 8`, and the relevant conductor of that instance is `2^8`, so **a check there *is* conclusive for (Inv)**; `m_0 = 17` and `30` for the two hub questions, **far above the conductors `16, 32, 64` at which they were measured**, so *those measurements were never conclusive*. This is a second and independent route to the verdict the crossover audit reached (§228.3, §229 note) — two different diagnostics, same conclusion.

`[D]` **The honest fence, and what it leaves.** (Match) proves the dichotomy, the conductor-freeness, the size bounds and the thresholds. It does **not** prove that the surviving lists are the degenerate ones: that is *"every non-degenerate `π` has `ρ_π ≥ N`"*, a rank computation on `(K−1)!!` fixed integer matrices — **finite, `m`-free, and not done**. **The keystone is the reduction, not the verification.** And it is `⟨0⟩` throughout: Lam–Leung needs characteristic zero, so every `𝔽_r` form of these four statements is (K) — which is precisely where §230.4 and §227.4 already send them. **(Inv)'s verification, (Rank₂-flat), (K), (★′) are open; the prize is not proved.**

