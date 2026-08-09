# Why the whole coherent-sheaf package cannot reach the prize: annihilator and support see the
# SET of syndromes, and `Λ_max` is the MULTIPLICITY on it — one reason covering five links

*My own adjudication of six links plus the quoted list of coherent-sheaf cohomology's core results
(finite-dimensionality, vanishing, Serre duality, Hodge theory, Riemann–Roch). Script:
`experiments/orch_sheaf_multiplicity_check.py`. Coverage: `support of a module` 1 file,
`coherent sheaf` 3, `Serre duality` 3, `Julia set` **0**; `annihilator` 64, `vector bundle` 36,
`flatness` 62 — the vocabulary is present, the specific frame is not.*

---

## 1. The right object exists, and naming it is the round's first real gain

Let `X` be the (finite, reduced) scheme of `m`-subsets of `μ_s` and `π : X → A¹` the map recording
`Σ_{α∈S} α`. Then

> **`π_*O_X` is a coherent sheaf on `A¹_{F_p}` of finite length `C(s,m)`, and `Λ(σ)` is the length
> of its stalk at `σ`. The prize is: `max_σ length(π_*O_X)_σ ≤ ε*|F|`.**

This is the sheaf-theoretic statement of the challenge, and it is exact. It also names the
difficulty in one word: **`π` is finite but not flat.** For a finite *flat* map the stalk length is
constant; the entire prize is the failure of flatness, and `Λ_max` is the worst stalk.

**And the module packaging of the comb reduction is clean.** With `Z^s ≅ Z[X]/(X^s−1)`, evaluation
at `ζ_s` has kernel the **principal ideal `(Φ_s)`**, so for `s = 2^v`

  `Rel = (X^{s/2} + 1)`, free of rank `s/2` — the antipodal pairs, as one generator.

And `Spec Z[X]/(X^s−1)` has one component per divisor `d | s`, with `deg Φ_d = φ(d)`: computed,
`1+1+2+4+…+128 = 256`. **The components of the spectrum are the levels of the fold tower**, `Rel` is
supported on the top one, and the fold deletes it. That is the corpus's tower, in module language,
with the comb reduction as "the kernel is principal".

## 2. THE KILL, and it is one reason for five of the six links

Every invariant in the annihilator/support/coherent-sheaf package is an invariant of the **support**
of `π_*O_X` — which `σ` occur — or of its module structure over `O_{A¹}`. Compute them:

- **`Supp(π_*O_X)`** = the set of achievable sums. At the prize that is essentially all of `F_p`.
- **`Ann(π_*O_X)`** = the ideal of polynomials vanishing on that set = `(σ^p − σ)`. Nothing else.

> **Both are blind to multiplicity.** They record *which* syndromes are hit; `Λ_max` records *how
> many times* the worst one is hit. **Support and annihilator are exactly the invariants that forget
> the multiplicity function, and the multiplicity function is the entire prize.**

That single sentence disposes of **annihilator, support of a module, sheaf associated to a module,
coherent sheaf, and holomorphic vector bundle** — not because the analogies are wrong (they are all
correct, and §1 shows the dictionary is exact) but because they are invariants of the wrong slot.

**It is also the module-theoretic form of a banked row.** `BOX.NOT.A.GROUP`: the constraint set is
the ternary box `{−1,0,1}^s`, which is **not a submodule**. Sheaf/module machinery computes with
submodules and quotients; our object is a box inside a module. The two statements — *"the box is not
a submodule"* and *"support forgets multiplicity"* — are the same obstruction seen from the two
sides of §1's dictionary.

## 3. Finite-dimensionality is TRUE here, and 123.66 bits too weak

The quoted first core result is finite-dimensionality of cohomology. In our setting it holds
trivially and it is worth pricing rather than waving at:

  `π_*O_X` has finite length **`C(256,129) = 2^{251.66}`**, so `Λ_max ≤ 2^{251.66}`.

> Against the budget `2^{128}` that is **123.66 bits too weak**, and against the truth
> `C(127,64) = 2^{123.17}` it is **128.49 bits too weak**. Finite-dimensionality gives the trivial
> bound "the list is no larger than the whole space", which is the volume bound under a new name.

**Qualitative finiteness is never the missing ingredient here** — everything in sight is finite. The
useful direction would be the *quantitative* ones the quote lists: vanishing plus Riemann–Roch to
compute the length. §4 prices exactly that.

## 4. Riemann–Roch / Serre duality land on the Weil bound — and it is 120 bits away, on both sides

The route from Riemann–Roch to a count on our object is the classical one: `open_problem.md`'s third
face is a **subgroup–curve collision count**, point-counting on a plane curve of degree `w+1`, where
RR and Serre duality give the Weil bound and hence the banked interior estimate
`max_z X_z ≤ A + C(w√p + m − 1, m)`, valid when `s > w√p`. Computed:

| instance | `log₂ s` | `log₂ w` | `log₂(w√p)` | **deficit** |
|---|---|---|---|---|
| full prize, `n = 2^{20}`, `q = 4096` | 20 | 12 | 140.0 | **120.0 bits** |
| reduced comb, `s = 256`, `w = 1` | 8 | 0 | 128.0 | **120.0 bits** |

> **The deficits are equal.** The comb reduction — which collapsed 4096 conditions to one — moves
> the cohomological route **not at all**: `s` drops by 12 bits and `w√p` drops by 12 bits, exactly.
> So the reduction is a genuine simplification for the *combinatorics* and an exact null for the
> *Weil/RR* route. That is a consistency check on the reduction and a closure for the route.

`120` bits is the honest distance from "Riemann–Roch applies" to the prize, and it is the same
`120` on both sides of the reduction. Serre duality, Hodge theory and Euler characteristics all sit
downstream of the same curve and inherit the same deficit — there is no separate door.

## 5. Arithmetic dynamics — one genuine sharpening of a banked kill

The fold `x ↦ x²` is an arithmetic dynamical system, and the corpus banks *"every point is
preperiodic, so the dynamical system is trivial"* — a statement about `μ_n` only. `p`-adic dynamics
upgrades it:

> **`x ↦ x²` has good reduction at every odd `p`** (the degree is preserved mod `p`, and
> `2^{20} | p−1` forces `p` odd). For a map of good reduction on `P¹(C_p)` the **Julia set is
> empty** — all of `P¹` is Fatou. So there is no chaotic set, no repelling cycles to organise, and
> no dynamical complexity anywhere on the `p`-adic line, not merely on `μ_n`.

`Julia set` is at **zero files**, so this is new to the ledger; it is a strictly stronger form of a
kill we already had. Consistent with the height reading too: `μ_n` is torsion, canonical height `0`,
so the dynamical height machinery sees nothing — which is why `P1`'s door is the *arithmetic* height
of vanishing-sum norms and not a dynamical height.

## 6. What would actually be needed, stated so it is not a shrug

The package fails because it computes with submodules and supports. What the prize needs is a
**multiplicity/length bound on a non-flat finite morphism**, and the honest shape of such a theorem
is a *degeneration* statement: bound how far `π` can be from flat. In our case the only handle on
that is exactly the crystal classification — which is where the program already is.

Two things this round does add to that programme:

- **`Λ_max` = worst stalk of `π_*O_X`, and flatness is the whole difficulty** — a formulation in
  which the prize is a statement about one sheaf, not about a max over `p` unrelated counts. It is
  the same reframing the ℓ^p ladder gave from the analytic side (max as a moment); this is its
  algebraic twin.
- **The `120`-bit Weil deficit is reduction-invariant**, which retires "simplify the instance until
  Weil applies" as a strategy: no reduction of this type can help, because `s` and `w√p` move
  together.

## 7. Standing

**BIT-GAIN 0.0000.** Nothing bounds `Λ_max`; §3 and §4 price two routes and close them.

Owned: the **sheaf formulation** of the challenge (`Λ_max` = maximal stalk length of `π_*O_X`, with
non-flatness as the entire difficulty) and the **module packaging of the comb reduction**
(`Rel = (Φ_s)` principal, `Spec` = the fold tower, verified `Σφ(d) = 256`); a **single kill covering
five of the six links** — support and annihilator are invariants of *which* syndromes occur while
`Λ_max` is *how many times*, i.e. exactly the invariants that forget multiplicity — shown to be the
module-side twin of the banked `BOX.NOT.A.GROUP`; the **pricing of finite-dimensionality** at
`2^{251.66}`, i.e. `123.66` bits weaker than the budget and `128.49` weaker than the truth; the
**Weil/Riemann–Roch deficit computed at `120` bits and shown to be identical before and after the
comb reduction**, which closes "reduce until Weil applies"; and a **strictly stronger form of the
dynamics kill** — good reduction at every odd `p` gives an empty Julia set on all of `P¹(C_p)`, not
just preperiodicity on `μ_n` (`Julia set`: zero prior coverage).

**Not claimed:** that no cohomological approach can ever work — only that the five specific
invariants named are multiplicity-blind, and that the one quantitative route (RR via the curve) is
120 bits short, reduction-invariantly. Nothing here touches `L2`, whose census is still running, or
`L3`.
