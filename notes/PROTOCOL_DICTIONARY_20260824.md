# THE PROTOCOL DICTIONARY — family, image, fibre, rung, stratum, in FRI/AIR terms

**2026-08-24 (R470 companion).** The census is stated in symmetric-function language because that
is where it is provable. This note is the translation back: what each counted object *is* in the
protocol, and — the part that repeatedly misleads — **why the Merkle-tree intuition about
collisions inverts here**. Nothing new is claimed; this is the reader's bridge owed by the paper.

---

## 0′. The one-page dictionary (see also `notes/PRIZE_PROOF_ROUND472_20260824.md` §1)

| our term | [ABF26] / standard term |
|---|---|
| configuration `T` | the **error support** `T = ℒ ∖ S`; **error locator** `V_T(X) = ∏_{α∈T}(X−α)` |
| family `ℱ` | candidate agreement sets `S` for which the punctured interpolation is **consistent** |
| certificate | the **forced batching coefficient** `γ` |
| image / `Bad` | the **bad set** `B ⊆ 𝔽` of Def 4.3; `ε_mca = |B|/|𝔽|` |
| fibre | the **multiplicity** of `γ` |
| rung `a` | `a = |S| − k = n(1−ρ−δ)`: the **gap to capacity in coordinates**; `a−1` excess constraints |
| cell | a **fibre of the FRI fold** `x ↦ x²`, i.e. a sibling pair `{x,−x}` |
| carry grading `t` | (number of unpaired positions)/2 — the error support's **symmetry type under negation** |
| crystal | the **negation-invariant** error supports |
| horizon | the **last FRI layer** |
| teleport | the exact **self-reduction** to `RS[𝔽, ℒ², k/2]` |
| rigidity | `(error support) ↦ (forced γ)` **injective mod `Aut(ℒ)`** |
| width | the **rank of the stratum's linear condition** (`= t`) |

## 0. Two different trees, and only one of them is ours

| | the **cryptographic** Merkle tree | the **algebraic** fold tower |
|---|---|---|
| leaves | the committed word's evaluations | the domain points `μ_n` |
| node | hash of two children | `x ↦ x²`, merging `x` with `−x` |
| height | `log₂ n` | `log₂ n` |
| security | collision-resistance (computational) | none — it is an *identity* |
| its job | pin the prover to *one* word | the FRI recursion itself |
| do we count it? | **no** — assumed, standard | **yes** — this is the whole census |

Everything below concerns the **second** tree. The first one does its usual job upstream: it makes
"the word the prover committed to" well-defined. Our question begins *after* that, and is
information-theoretic — there is no hardness assumption anywhere in the chain (audited, C20).

The two trees have the same shape, which is why the vocabulary transfers — and the same shape is
why the intuition transfers *wrongly* (§3).

## 1. The setup, in protocol terms

The verifier draws a random field element `γ` — in a STARK this is either an **AIR batching
coefficient** (combining constraint quotients into the composition polynomial) or a **FRI folding
challenge** (`f ↦ f_e + γ f_o`). Either way the object under test is a **line** `f₁ + γ f₂` through
word space, and the soundness question is the mutual-correlated-agreement one:

> if `f₁ + γ f₂` is `δ`-close to the code, were `f₁` and `f₂` close *on a common agreement set*?

`γ` is **bad** when that fails. Soundness error `ε_mca = |Bad| / |𝔽|`, and the prize demands
`ε_mca ≤ 2^{−128}` at the largest possible `δ`.

Fix a claimed radius `δ`, write `s = (1−δ)n` for the agreement-set size and `κ = ρn` for the code's
degree bound. Then:

> ### `s = κ + a`. The **rung** `a` is how many agreement points the prover must produce *in excess of the code's dimension*.

A polynomial of degree `≤ κ` has `κ+1` coefficients, so `s = κ + a` agreement points impose `a − 1`
**excess constraints**. That is the entire source of difficulty, and it is why the answer point is
a rung:

- `a = 1`: `κ+1` points, `κ+1` unknowns — *exactly determined, always solvable*. No constraint on
  the prover at all. **This is the attack** (Theorem A), and it is why capacity is unreachable.
- `a = 2`: one excess constraint. Marginal — the case the prize sits on.
- `a ≥ 3`: two or more. Comfortable.

And `δ = 1 − ρ − a/n`: the rung is the answer, in units of one evaluation point.

## 2. The three quantities

Let `T ⊆ μ_n` be the **error support** — the `m = n − s` points where the prover's word departs from
the codeword it is pretending to be near. `T` is the prover's *plan*: where to put the corruption.

| our word | what it counts | in the protocol |
|---|---|---|
| **family** `ℱ` | error supports `T` satisfying the `a−1` excess constraints | **the prover's option set**: the distinct corruption patterns that are algebraically consistent at radius `δ`. Structurally available lies. |
| **certificate** `cert(T)` | one field element, `±e_{j+a−1}(T)` | **the challenge that this particular lie defeats**. Each plan works at exactly one `γ`. |
| **image** `Bad = cert(ℱ)` | distinct certificate values | **the set of challenges the prover can defeat at all**. This — and only this — is the soundness error: `ε = |Bad|/|𝔽|`. |
| **fibre** | `|ℱ|/|Bad|`, plans per challenge | **redundancy in the option set**: two plans, one winning challenge. The second buys the prover nothing. |

Hence the identity the whole safety half rests on:

> ### `|Bad| = |ℱ| / ⟨\text{fibre}⟩` — exactly.

Read it aloud: **the prover's advantage is not how many lies they can build, but how many distinct
challenges those lies cover.** Fibre is the overlap they waste.

*(Why "certificate": the family conditions say the interpolation problem is solvable on `T`'s
complement; the remaining free coefficient is forced, and its value is the `γ` that certifies the
forgery. Family = solvability, certificate = the value forced, rung = the overdetermination.)*

## 3. Why the Merkle intuition inverts

In a Merkle commitment a collision is catastrophic: two leaf-sets under one root lets the prover
**equivocate** — open the same commitment two ways. Collision-*resistance* is the security
property, and "many preimages" reads as weakness.

Here it is the reverse, and the reason is the quantifier, not the tree:

| | Merkle binding | proximity soundness |
|---|---|---|
| adversary wants | one root, two openings | to **cover** a random `γ` |
| resource | preimage multiplicity | **image size** |
| security is | few preimages per root | few *roots reachable* |
| collisions are | the attack | **wasted adversarial work** |

The prover does not get to see `γ` before committing. They must cover it *in advance*. So their
resource is coverage, and every collision shrinks it. Same tree, opposite sign, because the attack
is different: **equivocation vs. coverage.**

Two further reasons the crypto reflex misfires here:

- **The map is expanding, not compressing.** A hash squeezes 512 bits into 256, so collisions are
  forced and security must be computational. Our certificate map sends `≈2^{124}` configurations
  into a field of `2^{255}` elements. *Nothing forces a single collision.* Where collisions exist
  they are structural — and where the structure runs out, there are none (§5).
- **Binding is not even the load-bearing claim.** It is a *theorem* at one end of the tower and
  irrelevant there, because those strata are nearly empty. See §5.

## 4. The fold tower: sibling pairs, and what the certificate can see

FRI's fold merges `x` with `−x`. On `μ_n` that is the pair `\{c, c+h\}`, `h = n/2` — **the two
leaves under one node of the fold tower**. Grade the prover's error support by how it meets those
pairs:

- a **full cell** — *both* siblings corrupted. The fold cannot separate them; the corruption
  survives intact and reappears as a corruption of the folded word **one layer up**.
- a **lone sibling** — exactly one of the two corrupted. The fold mixes it with a clean value; it
  stays at *this* layer.

The carry index `t` counts the lone siblings (in pairs): `t = m/2 − \#\{\text{full cells}\}`. So `t`
is precisely **how much of the corruption is local to this FRI layer versus inherited from the
layer below** — and it controls what the verifier's single field element can resolve:

> ### The certificate reads the tower at a height set by `t`. Full cells fold upward and are seen only through their fold; lone siblings are seen at full resolution.

Two proved consequences, each a one-liner once stated this way:

- **`t = 0`** (every error is a full sibling pair): the whole pattern is the pullback of a
  layer-down pattern, and `cert(T) = ±e_{(j+1)/2}(πT)` — *literally the layer-down certificate*.
  The prover has effectively committed one layer up, and everything below is free.
- **`t = 1`** (exactly one lone pair): the only thing either functional sees of it is
  `ζ^{u_1} + ζ^{u_2}`, a **unit**, which divides out — so this stratum **is** the whole problem at
  order `n/2`, with `image(t{=}1)_n = Bad_{n/2}` *as a set*. The `4\binom f2` placements of the lone
  pair are invisible to the verifier. `[P + M, exact at two orders]`

So **abundance is binding one layer up**: the certificate binds the *folded* configuration and is
blind to what the fold destroyed. It was never the opposite of binding.

## 5. The prover's dilemma — the census in one paragraph

The grading `t` makes the whole safety question a single trade-off, and it is best read as a choice
the prover faces:

| | **concentrate**: errors in full sibling pairs (`t` small) | **spread**: errors on lone siblings (`t` large) |
|---|---|---|
| the fold | absorbs them — the pattern lives one layer up | sees each one individually |
| option set | **huge** (`\binom{h}{m/2}` and more) | small — and at the extreme, **empty** |
| certificates | collapse onto few values (fibre `1960, 86, 62`) | one apiece (fibre `= g` exactly) |
| coverage | poor | efficient |

Neither pure strategy works. Concentration gives the prover many plans that mostly defeat the same
challenges; spreading gives distinct challenges but almost no legal plans — at the extreme, a
corruption with a lone sibling in *every* pair cannot satisfy the excess constraint at all (the top
stratum is empty: measured `0` of `1{,}966{,}080` at `n = 32`, and proved whenever the two missing
cells sit at odd 2-adic distance, R469).

> ### Safety is the statement that **no mixture** of the two strategies covers enough of the challenge space:
> ### `|Bad| ≤ Σ_t |ℱ^{(t)}| / \text{fibre}(t) ≤ ε^*|𝔽|`.

And the open region is exactly the mixtures — the intermediate `t`, where the band the stratum
presents is wide enough to couple layer-down coefficients but not wide enough to resolve the
configuration. In the chain's category language: **width `≥ 2`**.

## 6. The measured numbers, read as protocol statements

`n = 32`, `ρ = ½`, rung `a = 2`, i.e. `δ = 14/32 = 1 − ρ − 2/n` — *the answer point itself*. Exact,
exhaustive (`experiments/prize_round470_stratum_fibres.c`):

| `t` | plans `|ℱ^{(t)}|` | challenges covered | plans per challenge |
|---|---|---|---|
| 0 — all errors in full sibling pairs | 11,440 | 2,004 | 5.7 |
| 1 — one lone pair | 70,560 | **36** | **1960** |
| 2 | 299,648 | 3,476 | 86 |
| 3 | 280,960 | 4,564 | 62 |
| 4 | 41,728 | 4,808 | 8.7 |
| 5 | 11,776 | 1,440 | 8.2 |
| 6 | 7,168 | 896 | **8.0 = the symmetry orbit** |
| 7 — no full sibling pair | **0** | 0 | — |

Protocol readings, in order:

1. **The prover's best plans are not their most numerous.** Strata `t = 2,3` hold 80 % of the
   option set and buy 51 % of the coverage; strata `t ≥ 4` hold 8 % of the option set and buy
   **45 %**. Concentrated corruption is abundant and redundant; spread corruption is scarce and
   efficient.
2. **At `t ≥ 4` the fold hides nothing.** Fibre `= 8 = gcd(j+1, n)` exactly — the rotation orbit,
   i.e. the trivial symmetry of the domain and nothing else. Every distinct plan there is a
   distinct challenge. *Binding is a theorem, and it does the prover a favour.*
3. **What stops the prover at that end is scarcity, not concealment.** The top stratum is empty.
4. **The self-similar stratum is negligible.** `t = 1` reproduces the entire problem one octave
   down — and that is 36 challenges out of 15,900. The recursion **contracts**; the mass is in the
   strata that are *not* copies.
5. **At the instance rung 2 does not fit.** Two independent extrapolations of the drift
   (`|Bad|/\text{crystal}` and `|Bad|/\text{image}(t{=}0)`) put `n = 256` at `2^{127.96}` and
   `2^{129.4}` against an allowance of `2^{127}` — so the rung-2 line is an *attack* at the prize
   parameters and the answer point is `a^* ≥ 3`. `[bracket, from 2–3 data points per route]`

## 7. What this dictionary does **not** say

- It does not weaken Merkle binding or FRI's use of it. The commitment scheme is assumed and
  untouched; the census is downstream of it and unconditional.
- "Collisions help the prover's opponent" is a statement about the **certificate map on the fold
  tower**, never about a cryptographic hash. Do not export it.
- The `t`-grading and the identity `|Bad| = |ℱ|/⟨fibre⟩` are exact for **binomial lines**. General
  lines ride the same category with wider bands (items 29–31); that reduction is proved, but the
  numbers above are the binomial ones.
- The instance readings in §6.5 are extrapolations from three orders (`n = 8, 16, 32`), stated as a
  bracket. **The prize is not proved.**
