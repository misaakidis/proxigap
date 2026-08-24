# TECHNIQUE TRANSFER — how BCIKS20 proves safety, and what survives translation into the digital frame

**2026-08-24. Analysis, not a new theorem.** Read `refs/DIGEST_bci20_2020-654.md` (§§4–6) for the
mechanism of the only proof of MCA-type safety that exists, and asked what transfers. Findings:
their engine is **not** a census — it is a rank-drop plus a degree bound on *one* object; it stops
for a reason we can state in one line; and that reason **does not apply to our frame**, which
explains in their own terms why the digital route can pass Johnson. Also a calibration that matters:
their bound is far stronger than the prize needs, and ours is barely strong enough — the two methods
are complementary, not competing.

---

## 1. Their engine, exactly

**Unique-decoding half (their §4.3), three steps:**

1. Form the Berlekamp–Welch system for the *formal* word `w = u₀ + Z·u₁` over `𝔽_q[Z]`. The matrix
   `M(Z)` is `n × (k+2e+2)` and **affine in `Z`**, so every maximal minor is a polynomial `R(Z)` of
   degree `≤ e+1`. Each bad `z` makes the specialised system singular, so `R` vanishes on the whole
   good set `S`. **`|S| > e+1` forces `R ≡ 0`** — the rank drops *at the generic point* — and
   homogeneous Cramer yields a **polynomial** solution `(A(X,Z), B(X,Z))`.
2. **Polishchuk–Spielman** (their repaired Lemma 4.3) upgrades "`A(x,Z) | B(x,Z)` for many `x`, and
   `A(X,z) | B(X,z)` for many `z`" to formal divisibility `A(X,Z) | B(X,Z)`, under the density
   condition `b_X/n_X + b_Z/n_Z < 1`.
3. The quotient is forced to be `v₀(X) + Z·v₁(X)` by a degree argument — correlated agreement.

**List-decoding half (their §5), same shape with GS in place of BW:** interpolate `Q(X,Y,Z)` with
multiplicity `m`; every `z ∈ S` forces `Y − P_z(X) | Q(X,Y,z)`; pigeonhole onto **one irreducible
factor `R_i` responsible for many `z`** (their Claim 5.7 — they explicitly avoid a full
factorisation); Hensel-lift a root `γ(X)` in `𝕃[[X]]` from a good `x₀`; show `γ` is a *polynomial*
of degree `≤ k` and `Z`-linear; read off the agreement set by double counting.

> ### The whole method is: **assume many bad challenges ⟹ force a formal object to degenerate ⟹ contradict a degree bound.** No agreement set is ever enumerated.

## 2. Why it stops — one line each

**BW stops at unique decoding** because the system stops being overdetermined. It has `e+1` unknowns
in `A` and `k+e+1` in `B` against `n` constraints, so a nonzero solution exists **unconditionally**
once `k+2e+2 > n`, i.e. `e > (n−k−2)/2` — exactly past the unique-decoding radius. There the rank
drop is automatic for *every* word, formal or not, and step 1 conveys no information.

**GS stops at Johnson** for the same reason one level up: multiplicity `m` buys overdetermination in
the bivariate interpolation, and the budget runs out precisely at `δ = 1 − √ρ` (the `√ρ` in their
`D_X = (m+½)√ρ n` is that budget).

> ### In both halves the barrier is identical: **the interpolation system ceases to be overdetermined.** Johnson is where their overdetermination runs out, not where the truth changes.

## 3. Their overdetermination is not ours — and that is the point

Their surplus comes from the **degree budget** (multiplicity against interpolation dimension), and it
is exhausted at `1 − √ρ`. Ours comes from somewhere else entirely: with an agreement set of size
`|S| = k + a`, the interpolation has `k+1` unknowns (the codeword's `k` coefficients plus `γ`) and
`k+a` equations, so there are **`a − 1` excess constraints** — and `a`, the rung, is the gap to
capacity *measured in coordinates*.

| | BCIKS20 | this chain |
|---|---|---|
| source of overdetermination | degree/multiplicity budget | the **rung** `a = n(1−ρ−δ)` |
| runs out at | `δ = 1 − √ρ` (Johnson) | never, while `a ≥ 2` |
| what it is spent on | forcing a factor of `Q` | the `a−1` vanishing conditions `e_j = ⋯ = 0` |
| what bounds the bad set | a **degree** (of a minor, or of an algebraic function) | a **census** (so far) |

> ### That is the honest answer to "why can the digital frame go past Johnson": it is not a better bound, it is a **different resource**. Their surplus is archimedean and expires at `1−√ρ`; ours is a coordinate count and survives to `1 − ρ − a/n`.

Worth stating in the paper exactly this way — it locates our contribution against the literature
without overclaiming.

## 4. Calibration — the two methods are aimed at different targets

BCIKS20 deliver `ε_J ≈ n²/q`: *polynomially* small. The prize asks for `ε^* = 2^{−128}` with
`|𝔽| < 2^{256}` — i.e. it permits `|Bad|` up to about `2^{127}`, which is **astronomically weaker**
than `n²`.

> Their method proves far more than the prize needs, over a radius that stops at Johnson.
> Ours proves barely what the prize needs (`2^{124.15}` against `2^{127}`), over a radius reaching
> to within `a/n` of capacity. **Complementary, not competing** — and it explains why a census that
> looks hopelessly lossy by their standards is exactly the right instrument here.

## 5. The transfer table

| BCIKS20 device | digital analogue | status here |
|---|---|---|
| formal word over `𝔽_q(Z)` | the char-0 model `ℤ[ζ_n] ⊂ ℚ_2(ζ_n)`, `γ` an algebraic integer | in place |
| "nonzero object of degree `d` has `≤ d` roots" | **Strassmann's theorem** / Newton polygon: a nonzero `𝔮`-adic series has root count bounded by its polygon | **named, untried** (R465) |
| Hensel lifting in `𝕃[[X]]` (Step 5) | Hensel/root-first reconstruction, well-posed because the ultrametric has no carries | in place (B55) |
| one irreducible factor responsible for many `z` (Claim 5.7) | one branch of the carry tree responsible for many bad `γ` | this is the stratification; R478's kill is its "responsible factor" argument |
| Polishchuk–Spielman: many specialisations divide ⟹ formal divisibility, under a **density** condition | many specialisations vanish mod `𝔮^k` ⟹ formal vanishing, under a **valuation-budget** condition | **missing — the real gap** |
| rank drop of `M(Z)` at the generic point | rank drop of the window matrix over the `𝔮`-adic model | not attempted |

## 6. What is actually importable, ranked

1. **Stop censusing; bound one object.** Their method never counts witnesses, and our five vacuity
   theorems say counting cannot decide at capacity. The instruction is to convert the rung's `a−1`
   excess constraints into a *single* object whose degeneracy is bounded — the digital bound being a
   Newton polygon rather than a degree. R478 is already this shape (a valuation forces emptiness);
   the transfer says to push it to bounding `|Bad|` directly rather than emptying strata.
2. **A digital Polishchuk–Spielman.** PS is the load-bearing lemma of their easy half and has no
   analogue here. Its content — *many local degeneracies force one global one, provided a density
   budget* — is exactly what our cascade wants: many bad `γ` forcing a formal vanishing, provided a
   valuation budget. This is the single most valuable thing to try to prove.
3. **The pigeonhole-onto-one-factor move** (Claim 5.7). They avoid classifying by finding one factor
   responsible for a `1/D_Y` share. Our analogue: do not classify all carry trees — find one branch
   carrying a `1/\text{poly}` share of `Bad` and bound its yield. This is a *lossy* argument, and the
   chain has repeatedly noted a lossy bound suffices at the answer rung.

**Not importable:** the degree bounds themselves (they are archimedean and expire at Johnson); the
GS interpolation (its surplus is the resource we do not use); the `n²/q` target (wrong regime, §4).

## Fences

§1 and §2 are readings of BCIKS20 with their numbering; §2's BW argument is their arithmetic
restated. §3–§6 are analysis and strategy — **no new theorem about the prize is claimed here**, and
nothing in this note changes any status in `CHAIN.md`. **The prize is not proved.**
