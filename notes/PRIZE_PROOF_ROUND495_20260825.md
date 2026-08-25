# PRIZE ROUND 495 — the exact depth recursion, the wiring of the classification into the engine, and the RS fold as self-similarity of the code itself

**2026-08-25. Analytical only; elementary.** Three parts: the depth–weight law upgrades from an
inequality to an **exact two-line recursion**; that recursion wires the coset classification into
the engine's deficit condition with no counting at all; and the RS fold's own properties join the
elementary reading — smoothness is *self-similarity of the code*, and the prize is the fixed-point
question of the protocol's own step.

---

## 1. The exact depth recursion `[P — two lines; supersedes B96's inequality proof]`

Split `S ⊆ ℤ/h` by address parity, `χ_S = A(X²) + X·B(X²)`, `A = χ_{S_e}`, `B = χ_{S_o}`. In
char 2, `X = 1 + u` is a unit and `X² + 1 = u²`, so
`χ_S = (A+B)(X²) + u·B(X²)` — the first term has **even** `u`-valuation, the second **odd**:
they can never collide (the antichain separates parities of depth), hence *equality*, not a bound:

> ### `d(S) = \min\big(\,2·d(S_e\,Δ\,S_o),\ \ 1 + 2·d(S_o)\,\big)` — exact, with `d(∅) = ∞`.

Everything of B96 falls out by unwinding: odd `|S|` ⟹ depth 0; pullbacks double; the `+1` is the
odd branch; `d(S) ≤ h − h/2^{v_2(|S|)}` with coset extremals. But the recursion is stronger than
the law: it computes `d` exactly, and — the point of this round — it converts "deep" into a
**structural cascade**:

> ### `d(S) ≥ K ⟺ d(S_e Δ S_o) ≥ K/2` **and** `d(S_o) ≥ (K−1)/2` — *both* derived sets deep at half scale.

Deep sets are exactly the sets whose parity-halves **nearly agree** (small, deep symmetric
difference), recursively at every level: a *self-matching trie*, quantified level by level.

## 2. The wiring `[P]` — deficits are strata, mechanically

The engine's deficit condition (R487): an even-size subset `I` of movable addresses with
`d(I) ≥ 3·2^{σ_{\min}(I)}` (deep balance beyond triple shell depth; odd `|I|` has `d = 0` and never
deficits). Unwind §1's cascade `⌈\log_2 3⌉ + σ_{\min}` levels:

- at each level, either the **odd half** carries the depth (recurse), or the halves' **symmetric
  difference** is deep — i.e. the two halves agree up to a deeper defect;
- iterated agreement of parity-halves of the *address set* is precisely **cell structure in the
  folded domain**: the movable addresses contain level-`t` cells (antipodal pairs of the `t`-th
  fold) for `t` up to the depth scale.

> ### **Wiring theorem.** Every deficit of the (sign or staged) engine forces the movable addresses to contain fold-cells at the deficit's scale — the configuration lies in a **deeper stratum of the renormalized problem**, and B85 re-books it with rung gain `(a,u) ↦ (a+u)/2^τ`. On the stratum where the relevant folded addresses are pair-free, **`D = 0` exactly** — the engine's kernel is grain and nothing else.

No first moment, no union bound: the deficit *is* a stratum membership, decided by an exact
recursion. This discharges the standing `D`-residue as structure (matching the measured `D = 0`
throughout R487), and leaves the engine's residues at: the `β = 0` cascade and the per-stage bits
— parity data only.

## 3. The RS fold, in the elementary reading `[P for the identities]`

The protocol folds **words**: `f = f_e(X²) + X f_o(X²) ↦ f_e + γ f_o`. On a smooth domain this is
not an operation *applied to* the code — it is the code's own structure:

> ### `\mathrm{RS}_n(ρ) = \mathrm{RS}_{n/2}(ρ) ⊕ X·\mathrm{RS}_{n/2}(ρ)` — **the code is two copies of itself, glued by a unit. Smoothness = self-similarity of the code.**

Consequences, each one line:

- **The protocol's fold step is a binomial-type line at half length**: `(f_e, f_o)` with challenge
  `γ` is exactly the pair-and-challenge object of the MCA definition, one level down. So *FRI's
  per-level soundness question **is** the half-length MCA question*: the protocol and the census
  renormalize by the same map, which is why `(a,u) ↦ (a+u)/2` exists at all — **the prize is the
  renormalization fixed point of the protocol's own step.**
- **The word-side carry dictionary**: an agreement point `x` of `f` descends to an agreement of
  `(f_e, f_o)` at `x²` iff *both* `±x` agree — full agreement cells descend; half cells are the
  `γ`-sensitive boundary. The carry grading is the same object on the word side: `U` = the
  half-agreement cells, and the classical FRI distance-preservation lemmas are exactly "the carry
  word is small". Locator side and word side are the two faces of one polyphase split,
  intertwined by the syndrome pairing (A9).
- **Degree/rate bookkeeping**: degree `< k` splits as two degrees `< k/2` on half the domain —
  rate is a fixed point of the fold; the readout depth `τ` (= the rate, B89) is the only
  rate-dependent datum. The unique code family fixed by its own fold on a chain of domains is RS
  on `μ_{2^ν}` — self-similarity is not a convenience of the analysis; it characterizes the
  deployed object.

So the paper's arch gains its protocol face: *unique decoding capacity of smooth domains* is the
fixed-point value of the self-similar code's own fold, the census landscape is the RG flow of that
step, and the elementary mechanisms (chain lattice, exact depth recursion, cancellation-costs-
parity, grain) are the flow's conserved quantities.

## 4. Owed

1. Write the `β = 0` cascade (now the only engine residue besides per-stage bits).
2. The count-digit ranks (unchanged).
3. Capstone v2: open with §3's self-similarity, then the arch (B96), then the engine.

## Fences

§1 is proved (two lines; the parity-of-depth separation is exact, hence equality). §2 is proved at
the level stated: the forcing "deficit ⟹ fold-cells at the deficit's scale" follows from §1's
cascade; the per-stratum re-booking is B85's standard transition; "`D = 0` on pair-free strata" is
the contrapositive. §3's identities are elementary and standard once stated; their role
(protocol = renormalization) is the reading this program gives them. **The prize is not proved.**
