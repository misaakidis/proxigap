# PRIZE ROUND 486 — the reorganization: one kernel (anticoncentration), one calculus (trace/norm of the 2-tower), one correspondence (digits ↔ levels)

**2026-08-25. Analytical/symbolic.** Asked for the simpler, more intuitive chain latent in the
current one. It exists, and it is a genuine reorganization, not a re-labelling: the two kernels of
R485 are **one** statement read at two places; the tower's algebra is the **trace/norm calculus**
of the cyclotomic 2-tower (the Pell identity is a norm equation, the fold is a norm map); and the
proof scheme for the one kernel is a **martingale down the tree**, whose per-step inputs the chain
has already proved. The five-line chain is §4.

---

## 1. One kernel, not two `[P for the implication; honest caveats stated]`

For a function `F` on a finite set `Ω`, `Σ_c |F^{−1}(c)| = |Ω|`; so a **max-fibre bound** gives both
halves at once. Define the concentration function of the coefficient functionals

> ### `Q_k(N) := \max_c\ P_{|V| = r}\big[e_k(V) = c\big]` over `r`-subsets `V ⊆ μ_N`.

- **Safety** uses `Q` at `c = 0` **on banded slices**: `|Bad(a,n)| ≤ |ℱ(a,n)| = Σ_{u,U}\#\{T_1\}`,
  each inner count cut by one `Q`-type bound per surviving condition (R485 §3; the union bound is
  exact on families and ~50 bits of slack absorb it at `a^*`).
- **The attack** uses `Q` at **all** `c`: `|Bad| ≥ |ℱ|/\max_c\text{fibre} ≥ |ℱ|/(C(n,m)·Q)`, with
  `|ℱ| ≥ C(h, m/2)` **already proved** (the antipodal stratum lies in every alive family, item
  47a/B31). By the copy chain (B85) the attack only ever needs this at rung 2 after telescoping,
  where any explicit exponent suffices parametrically.

> ### **K-S at all values ⟹ K-A.** The two kernels of R485 are the concentration function `Q` read at `0` (verify: *the condition is rare*) and at level sets (build: *no value is popular*). One Lévy-concentration statement, both directions — "building and verifying act together" as a single inequality.

**Caveats, honestly:** (i) at *tight* instances (small `n`, answer rung inside a bracket) the attack
needs max-fibre ≈ average-fibre — sharper than any crude `Q`; there the injection route (B55
numerals / the `k = 1` shell-rigidity argument) is the fallback. (ii) `k = 1` is **proved exactly**:
`e_1(V) = e_1(V′) ⟺` identical lone parts (shell rigidity), so the fibre of any value is the
full-cell freedom `C(h−l, f)` — exponentially small. The open case is middle `k`, on both counts.

## 2. The algebra is the trace/norm calculus of the 2-tower `[P; the H90 reading is a reading]`

With `σ : X ↦ −X` the generator of `\mathrm{Gal}` of one layer:

| tower object | classical name |
|---|---|
| `V_T(X)·V_T(−X) = ±V_{π_*T}(X²)` | **the fold is the norm map**: `N(V_T) = ±V_{π_*T}` |
| `A² − yB² = ±V_{Ū}` (Pell, B49/B67) | **the norm equation of one layer**: `N(D_U) = ±V_{Ū}` |
| polyphase split `D = A(X²) + XB(X²)` | trace / anti-trace decomposition |
| condition reads `B`, certificate reads `A` (B62) | **verify reads the trace (descends); build writes the anti-trace (stays)** |
| carry words with a common folded image | the fibre of the norm map — a "Hilbert-90 torsor" (norm-1 twists), restricted to squarefree μ-supported locators |
| `Res(A,B) = ±∏(u+u′)`, `v = Σ2^{v_2(Δ)}` (B81) | the layer's **different/discriminant-type invariant**: the tree-coincidence depth |
| `(a,u) ↦ (a+u)/2` (B85) | conservation of mass under the norm: carry spent = rung gained |

So the entire Part-B machinery is one sentence: **iterated norm maps down
`ℚ(ζ_n) ⊃ ℚ(ζ_{n/2}) ⊃ ⋯`, with conditions as anti-invariants, certificates as invariants, and the
census as the fibre statistics of the norm tower.** Nothing in it is bespoke; every identity the
chain proved piecewise is an instance of trace/norm calculus for a quadratic layer.

## 3. The digit–level correspondence, and why the problem is marginal `[P for the value groups; calibration for capacity]`

The value group of the level-`b` subfield is `2^bℤ` (`v_𝔮(ζ_{n/2^b} − 1) = 2^b`), so in any product
of level data the valuation decomposes as a **numeral**: `v(\text{term}) = Σ_b 2^b·v_b(\text{level-}b\text{ factor})`
— *level `b` writes at `2^b`-grained digit positions*. Meanwhile the configuration entropy is
`\log_2 C(n,m) = Θ(n)` and the certificate's usable digit range is `Θ(m)` (the product-formula cap),
at one bit per digit (`𝔽_2` residue). **The two budgets coincide**:

> ### the certificate map is an (approximately) **capacity-achieving code** from carry trees to `𝔮`-digit strings — one bit per error position (R473's calibration, now with its mechanism). *FRI at its capacity ⟺ the certificate map at its own capacity.* The census is the map's residual entropy, which is why every coarse bound was vacuous and only exact identities have ever moved it.

**The martingale scheme for `Q` (the proof shape).** Reveal the tree coarse-to-fine (verifier's
direction). At each level the revealed datum moves a prescribed digit block of `e_k` by the current
level's contribution; the step is **nondegenerate** — the block actually varies with the level
choice — unless the configuration sits in a degenerate stratum, and the degeneracies are exactly
the proved list: the kills (B76), the profile ties (B75, Pascal row `w−1`), the resultant locus
(B81, never zero, depth `Σ2^{v_2(Δ)}`). Degenerate steps are not exceptions but **transitions**:
re-book by `(a,u) ↦ (a+u)/2` and continue a level down. Each nondegenerate step multiplies the
concentration by `≤ 1/2`-type factors; `Θ(n)` effective steps give `Q ≤ 2^{−αn}`.
*Per-step nondegeneracy is proved; the assembly (uniformity of the transition bookkeeping over the
nucleus's finitely many states) is the remaining work — one induction, not many.*

## 4. The simpler chain, in five lines

> **(i)** A subset of `μ_{2^ν}` **is** its carry tree: `V_T = ∏_b D_{U_b}(X^{2^b})`. `[P]`
> **(ii)** The coefficient functionals read the tree by **trace/norm calculus**: conditions are
> anti-invariants, certificates invariants, and strata renormalize by `(a,u) ↦ (a+u)/2` — descent
> never lowers the rung, and shallow strata are exact copies. `[P]`
> **(iii)** The `𝔮`-digits of any coefficient scan the tree **level by level** (value groups
> `2^bℤ`); the first digit is Lucas-blind, and every later step is nondegenerate off the proved
> degeneracy list (profile law, kills, resultant). `[P for the inputs; assembly owed]`
> **(iv)** Hence **one concentration function `Q` decides both halves**: safety = `Q` at `0` on the
> nucleus bands at rung `a^*`; attack = `Q` at level sets, telescoped to rung 2 by the copy chain
> — with squared margin at dyadic-bracket edges. `[K: the one open kernel]`
> **(v)** `δ^* = 1 − ρ − a^*/n`, `a^*` read off the dyadic bracket ladder; the field enters through
> one stated hypothesis (★). `[P modulo (iv)]`

Five lines, one open kernel, no collision law, no image machinery, no per-stratum case analysis
(absorbed into (iii)'s re-booking).

## 5. What the reorganization eliminates, and what smoothness is for

Eliminated from the critical path: item 68 (collision law) — already exited in R485; the separate
image-recursion machinery (B74) — subsumed by `Q` at level sets; the stratum-by-stratum kill
taxonomy — absorbed as the martingale's transition list. Retained as the **only** uses of
smoothness: **(α)** the group algebra is local (`𝔽_2[ℤ/n] = 𝔽_2[u]/(u^n)` — one filtration, no
cross terms, B66); **(β)** the norm tower exists (`n = 2^ν` — every layer quadratic); **(γ)**
Lucas/profile nondegeneracy (the digit steps have computable parity). These are the domain axioms
A1–A3, now attached each to its exact role.

## 6. Owed

1. **The kernel `Q` for middle `k`** via §3's martingale: write the per-level conditional step
   (one lemma: conditioned on the coarse tree, the level datum moves its digit block with
   probability ≤ 1/2 of any fixed value), then the automaton assembly. `k = 1` is the template and
   is done.
2. The **banded/relativized `Q`** (safety needs `Q` on nucleus slices) — same martingale, bands as
   initial states.
3. Re-derive the deployed-length table from (iv)+(v) as a consistency check, then restate
   `CHAIN_PAPER`'s Part V–VI around §4's five lines.

## Fences

§1's implication and `k = 1` case are proved; its caveat (i) is a real limitation at non-generic
parameters. §2 is proved identity-by-identity (the Hilbert-90 sentence is a *reading*, used for
organization only). §3's value-group stratification is proved; the capacity statement is a
calibration (`[M]`-anchored), and the martingale is a **scheme** — its per-step inputs are proved,
its assembly is not. §4 is the target architecture with statuses marked. **The prize is not
proved.**
