# The final parametric condition — my guess was wrong, and the repo already had the right one

*2026-09-17, branch `claude/prize-proof-continuation-itiwt2`. Harness
`experiments/ns1003fs_slice.py` (`PASS S1–S6`, 17.0 s, stdlib, exhaustive in every stated range).
Asked to guess the final structural, elegant, generalized, parametric proof condition and backtrack
from it. I guessed one, checked the repository before building on it, and the check killed the guess
and handed back a better statement that has been banked since 2026-09-02. That inversion is the
round.*

## 1. `[X]` What I guessed, and the witness that kills it

> **(SLICE)** *— my guess, refuted below.* For a finite abelian group `G`, an injective weight
> `w : [n] → G`, a character `χ` and a level `J`, the slice character sum
> `Σ_{|S|=J} χ(Σ_{i∈S} w_i)` vanishes **only if** `w([n])` contains a coset of a subgroup on which
> `χ` sums to zero.

It is false, and the counterexample is `notes/PRIZE_PROOF_O026_20260902.md:3928` (§83(b)),
re-verified here in exact integer arithmetic (S1):

| | |
|---|---|
| `T = {2,5,7,8,9,16} ⊂ ℤ/20` | pair-free — no two elements differ by `10` |
| `M_3(u)` | `1` for **every** `u ∈ ℤ/20` — perfectly flat, hence `10`-periodic |
| so | `e_3(T) = 0` |
| `μ_5`-coset inside `T`? | **no** — residues mod `4` are `{0:2, 1:2, 2:1, 3:1}`; a `μ_5`-coset needs five elements in one class |
| `μ_2`-coset inside `T`? | **no** |

A vanishing slice sum with **no annihilating coset anywhere inside `T`**. The mechanism there is
§83(b)'s `(3,3)` **Pell split** — halves `A = {1,4,8}`, `B = {2,3,4} ⊂ ℤ/10`, with
`|a_c||a_{3c}| = 1` at every embedding and `aa^* = φ^{±4}` in `ℚ(√5)` — not a coset at all.

**The error, named.** Lam–Leung's cosets live in the **subset-sum multiset `M_j`**, not in `T`. My
guess put them in `T`. That is one level off, and one level is the whole difference.

## 2. The right statement — `PRIZE_PROOF_O026_20260902.md:3916-3921`, §83(a)

> *"For a finite abelian group `G`, `T ⊆ G`, and `M_j(u) = #\{X ⊆ T : |X| = j, ΣX = u\}`, say **`T`
> is fold-injective at `p`** if `x ↦ px` is injective on `T`, and say **`M_j` is `H`-periodic** if
> it is invariant under translation by a subgroup `H`. … §79 reads: *no fold-injective subset of a
> cyclic 2-group of size `≥ 3` has a periodic triple-sum count.* **The general question is the same
> sentence with `G` any finite abelian `p`-group.**"*

> ### The condition
> `G` a finite abelian **`p`-group**, `T ⊆ G` **fold-injective at `p`**, `|T| ≥ 3`. Then `M_j` has
> **no nontrivial period**, for every `1 ≤ j < |T|`.

Parameters `(G, p, j)`. Two remarks, both repo facts rather than mine:

- **Fold-injectivity at `p` is exactly "`T` is a partial section of `G → G/G[p]`"**, since
  `px = py ⟺ x − y ∈ G[p]`. At `G = ℤ/2^m`, `G[2] = \{0, h\}` and this is pair-freeness.
- **The statement carries no cyclotomy.** §83 is titled "the theorem in the group ring"; the
  cyclotomic form `e_j(T) = 0` is the *cyclic* specialisation, via `Φ_{p^a}(x) = Φ_p(x^{N/p})`.

Note also that periodicity has only one nontrivial notion to test: if `M_j` is `H`-periodic and
`H' ≤ H` is nontrivial then `M_j` is `H'`-periodic, so **"`M_j` has a nontrivial period" ⟺ "`M_j` is
`H`-periodic for some minimal (order-`p`) `H`"**. That is what the harness tests throughout.

### What it specialises to

| `G` | behaviour | source |
|---|---|---|
| any finite abelian **`p`-group** | no periodic count found — `(ℤ/4)²`, `ℤ/8×ℤ/2`, `(ℤ/4)²×ℤ/2` exhaustive, six more sampled | §83(a) `[M]` |
| `ℤ/2^m` | **`(K1)`, open** | — |
| `ℤ/p^m` | `(K1_p)`; `e_j(T)=0 ⟺ M_j` constant on `Q`-cosets; exhaustive at `n = 9, 27, 25, 49` (`12.3` M pairs) | NS1003 §51(iii),(d) `:1334` |
| `G` of exponent `p` | **vacuous** — `G[p] = G`, one coset, so `|T| ≤ 1` | §83(a); S2b |
| `ℤ/20` | **FALSE** — the `(3,3)` Pell split | §83(b); S1 |

**This is what "smooth domain" buys, stated parametrically.** §83(b): *"what closes `(3,3)` and
`(4,4)` on smooth domains is the prime `p` itself."* With one prime the relation module of `M_j` is
the coset module; with two it is strictly bigger, and the Pell split lives in the excess.

## 3. Two measurements the condition needed, and one guess of mine it corrected

**(a) The hypothesis must be all of `G[p]`, not one minimal subgroup (S3, new).** §83(a) records the
parenthetical that *"section of `G → G/H`" admits counterexamples in non-cyclic 2-groups* but does
not exhibit one. Exhaustively, over the `T` that are `H`-sections for a single minimal `H` and are
**not** fold-injective — exactly what the weaker hypothesis lets through — periodic `(T,j)` pairs
appear at every minimal `H` of `(ℤ/4)²` and `ℤ/8×ℤ/2`, and **at `j ≥ 2`, not only the degenerate
`j = 1`**: e.g. `T = \{(0,0),(0,1),(2,0),(2,1)\} ⊂ (ℤ/4)²`, `j = 3`, period `\{(0,0),(2,0)\}`. And
over all `T` in `(ℤ/4)²` with no hypothesis, each of the three minimal subgroups carries `1096` of
the `3144` periodic pairs — **perfectly evenly**. No single `H` can serve; the hypothesis must block
every minimal subgroup at once, which is what `x ↦ px` injective does.

**(b) `[X]` Transversality is group-dependent, and I had guessed it was general.** At `(ℤ/4)²` a
period *never* uses the very `H` the section was taken against — `0` self-periodic cases at all
three minimal subgroups. I read that as a theorem in draft. It is not: at `ℤ/8×ℤ/2` the counts are
`16, 64, 16`. Homocyclic and non-homocyclic behave differently, and the clean-looking statement was
an artefact of testing one group. Reported as measured, not proved.

**(c) The carry/section identity is parametric in `(G,H)` (S4, new).** NS1003 §51(e) `:1352` gives
the carry/section form for **cyclic** `ℤ/p^m`; last round's `ns1003fr` proved it at `p = 2` cyclic.
Fixing a minimal `H ≤ G` and a transversal `r`, an `H`-section is `T = \{r(v) + z(v)\}` and
`ΣS = r(σ_V(S̄)) + [c(S̄) + ⟨z, 1_{S̄}⟩]` with the carry `c(S̄) ∈ H`. Then

> `M_j` is `H`-periodic `⟺` for every residue `ρ ∈ G/H`, the map `S̄ ↦ c(S̄) + ⟨z, 1_{S̄}⟩` is
> equidistributed on `H` over the fibre `\{S̄ : |S̄| = j, σ_V(S̄) = ρ\}`.

`0` mismatches in `34 272` `(H,T,j)` triples on `(ℤ/4)²`, exhaustive. So last round's `p = 2` cyclic
version was the shallowest case of a form that holds in the full generality of the condition.

## 4. The backtrack

| link | status | evidence |
|---|---|---|
| **(1)** the hypothesis is necessary — drop fold-injectivity and the `G[p]`-coset itself gives a periodic count | **PROVED** | combs; S3 |
| **(2)** the `p`-group hypothesis is necessary — two primes make the relation module bigger than the cosets | **PROVED** | §83(b); S1 |
| **(3)** the first rung, for every `p`: `Σ(p,p)` holds, since `p ∤ \binom kj` for `k < p` | **PROVED** | §51(f) `:1354`; S5a |
| **(4)** above the first rung the mod-`p` shadow `Σ(p,M)` is **false** — `4` failing `(V,j)` pairs at `M = 8`, **`564`** at `M = 16`, `|V| ∈ \{6,8,10,12,13,14\}`, `j` from `2` to `11` (S5 reproduces §51(f)'s counts exactly) — so a **second-order term past the shadow** is required | **THE GAP** | §51(g); S5b,c |

Link (4) is the whole content, and §51(g) already names the missing object: *"a proof therefore
needs, for a one-per-coset `T` whose fold is near-complete, a **second-order** term beyond the
shadow: at `p = 2` that is the exact `𝔭`-adic valuation of §29(c) … **Nothing found here is that
term.**"*

**What the backtrack adds.** Last round (`d2cd5b09`) I framed the brief as *"a replacement for
Frenkel's residue-field genericity"*. That is too vague and, per §51(f), slightly misplaced: the
seed of the gap is the **nilpotency of the full group's shadow** — `e_j(ℤ/M) ≡ c·N`, `N = Σ_g g`,
`N² = 0` — and *"not a property of `𝔽_2` as such; `𝔽_2` only makes it appear at the smallest possible
`M`."* The brief is therefore narrower and concrete: **a second-order term past a nilpotent
shadow**, for a one-per-coset `T` with near-complete fold. §3(c) shows the carry/section identity is
available in that full generality — it is the right shape of object, and it is still not the term.

## 5. `[X]` Three corrections owed, all mine, all from this session

**(a) I cited a refuted clause three times.** `notes/UP_LOCUS_REFUTED_20260915.md:56` refutes the
restoration clause of `THE_BOOLEAN_CHART:1410`: *"the **restoration clause is refuted** … `(K1)` is
not 'the additive uncertainty principle on the locus that excludes the combs', because that locus
does not exclude the combs."* Half-combs (`\{0,2,4,6\} ⊂ ℤ/16`) are fold-injective and violate the
bound by `3`; exhaustive at `n = 8, 16`; no threshold in `k`. I asserted that refuted clause at
`notes/THE_QI_TOOLKIT_20260917.md:25`, `notes/THE_QI_FRAMING_20260917.md:27-29` and
`notes/WHAT_MATH_IS_MISSING_20260917.md:93-99`. All three are `[X]`-ed in place. What **stands** —
and is the half this note's §4 actually uses — is *"the obstruction is the residue field, not the
group"*, and the identification of Chebotarev with the uncertainty principle.

**(b) `(K1)` + `(K2)` do not by themselves finish prize safety.** `UP_LOCUS_REFUTED:72-79` §3(c),
quoting `THE_OCTAVE_CHAIN` Finding 1: the gap form is derived only for **cyclotomic** lines, and the
safety half additionally needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4. I used the
two-inputs framing all session. Added as a standing caveat to
`notes/BRIEFING_FOR_A_NEW_AGENT_20260917.md`.

**(c) (SLICE) itself**, refuted in §1 above, and the transversality overclaim, in §3(b).

## Fence

S1 is exact integer arithmetic on the one witness; S2 is exhaustive over every fold-injective `T`
with `|T| ≥ 3` in `(ℤ/4)²`, `ℤ/8×ℤ/2`, `ℤ/4×ℤ/2`, `ℤ/16`, at **all** `j`, and is a **re-derivation**
of §83(a)'s banked result (`experiments/o026bt_group_ring.py`) with the `j`-range as the only
extension — and the two harnesses agree on the census size independently (`512` fold-injective sets
in `(ℤ/4)²` and in `ℤ/8×ℤ/2`, both); S3 and S4 are exhaustive in the stated groups and new; S5 is exhaustive at `p = 3,5,7`
and over all `2^{16}` subsets at `M = 16`, and **reproduces §51(f)'s banked counts exactly**
(`4`; `564`; `|V| ∈ \{6,8,10,12,13,14\}`; `j` from `2` to `11`) — it is a re-derivation, not a new
result. §2's condition is **quoted from §83(a)**, not invented here; the specialisation table's rows
are quoted from the cited lines. Nothing here proves `(K1)`, `(K1_p)`, `(K2)`, `(D)` or `(DEPTH2)`;
nothing touches `δ*`; nothing is banked in `corpus/` — the hold is on. Per §5(b), even `(K1)` would
not finish prize safety.

**The prize is not proved.**
