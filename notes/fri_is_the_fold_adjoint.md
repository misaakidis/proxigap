# FRI folding IS the crystal's fold — the structure is machine-checked, the soundness is harith-adjacent

*Task #134 / M7 (2026-07-30). References fetched first: BBHR18 "Fast Reed–Solomon
Interactive Oracle Proofs of Proximity" (ECCC TR17-134, `pdftotext`, §3.2 COMMIT
phase and Thm 1.2 verbatim). Deployment-facing; the discipline of this note is **bank
the structure, not the security.***

## 0. The one-line finding

**FRI's round map is literally `foldGamma`** — the corpus's `γ`-fold
`foldγ f = foldE f + γ·foldO f` with `γ` the verifier's random challenge — and
its **completeness and the easy (agreement-preserving) direction of soundness are
already machine-checked** (`foldGamma_mem_RSCode`, `card_both_le_card_agr_foldGamma`,
`relDist_foldPair_le`, `card_agr_le_add_card_both`, `FoldNetwork.DepthSector`). What is
**not** proved — the *converse*, that random-`γ` proximity of the fold certifies a single
large agreement set — is exactly **mutual correlated agreement** (`MCA.LINEKERNEL.ONLY.ROUTE`),
which is the **proximity-gap conjecture** and is **harith-adjacent**. So this round banks a
**Tier-2 cybersecurity result: FRI's folding *structure* is verified; FRI's *soundness at the
list-decoding radius* is not — it rests on the same conjecture family as the prize.**

## 1. FRI's round map, from the primary source

BBHR18 §3.2 (COMMIT phase), verbatim structure. The verifier has oracle access to
`f^{(i)} : L^{(i)} → F`; a small coset `L_0^{(i)} ⊂ L^{(i)}` of dimension `η` is fixed;
`q^{(i)}(X) = Zero_{L_0^{(i)}}(X)` is the subspace polynomial and `L^{(i+1)} = q^{(i)}(L^{(i)})`.

> *"The verifier's `i`th message is a uniformly random `x^{(i)} ∈ F`. The Prover's next
> oracle `f^{(i+1)} : L^{(i+1)} → F` is computed for each `y_S ∈ L^{(i+1)}`, `y_S = q^{(i)}(S)`,
> by interpolating `f^{(i)}|_S` to obtain a polynomial `P_S(X)`, `deg P_S < 2^η`, and then
> setting `f^{(i+1)}(y_S) = P_S(x^{(i)})`."*

At the **folding-by-2** parameter `η = 1` this is exactly the even/odd split: the fibre `S`
has two points `{x, −x}` (additive) / `{x, ζ^{n/2}x}` (multiplicative), the local interpolant
is linear, `P_S(X) = a_S + b_S·X`, and

```text
        f^{(i+1)}(y)  =  a_S + b_S · x^{(i)}   where   f^{(i)}|_S ↔ (a_S, b_S) .
```

Writing `f^{(i)}(x) = P_e(x²) + x·P_o(x²)`, the fibre constant is `a_S = P_e(y)` and the fibre
slope is `b_S = P_o(y)`, so

```text
        f^{(i+1)}(y)  =  P_e(y) + x^{(i)}·P_o(y)  =  (foldE f)(y) + x^{(i)}·(foldO f)(y)
                     =  foldGamma(x^{(i)}, f)(y) .          ← FRI round map = foldGamma, exactly
```

This is definitional, not an analogy: `Fold.lean`'s `exists_evenOdd_split` produces the same
`P_e, P_o`, `foldE`/`foldO` read off exactly those halves (`foldE_foldO_of_eval`), and
`foldGamma`'s own docstring already records it — *"at random `γ ∈ F` it is what a folding
protocol actually sends."*

**The multiplicative case is not a port.** BBHR18 Remark 1.4: *"We call a multiplicative group
`H ⊂ F_q` smooth if `|H| = 2^k`. … Theorem 1.2 holds with respect to the family of smooth RS
codes."* Our domain `μ_n`, `n = 2^v`, **is** a smooth multiplicative subgroup, and the deployed
STARKs (ethSTARK, Plonky2, Circle-STARK on `μ_{2^k}` / the size-`2^k` circle group) use precisely
this multiplicative FRI. So `foldGamma` is the deployed round map, and BBHR18's own theorem is
stated for our setting.

## 2. The operator picture — fold and unfold are adjoints, not inverses

Canonical convention (R35, machine-checked). Let `T : ℂ[μ_n] → ℂ[μ_{n/2}]`,
`(Tf)(y) = Σ_{x²=y} f(x)` be the **fold**. Then (R35, `[EXACT]`):

```text
        T*T = I + σ = 2·P_even        (σ = antipodal map;  ker T = odd sector, dim n/2)
        TT* = 2·I
        singular values of T :  √2 (mult n/2)  and  0 (mult n/2)
```

So, reading each direction with its FRI/STARK and its black-hole/white-hole role
(DEEP "White holes", user seed):

| operator | map | role | rigidity | physics |
|---|---|---|---|---|
| **`T` = fold = `foldGamma`** | `μ_n → μ_{n/2}` | **FRI verifier** round map (coarsening) | **co-isometry** `TT* = 2I`; kills the odd sector | black hole / collapse; **lossy** |
| **`T*` = unfold = `powDescend`** | `μ_{n/2} → μ_n` | **STARK prover** LDE / blowup (encoder) | **isometry**, distance-preserving (`Descent.relDist_powDescend`) | white hole / emission |

> **The honest split, in operator form.** The fold and the unfold are **exact adjoints**
> (`T*T = 2·P_even`, machine-checked) but **not inverses** (`T*T ≠ TT*`; the fold has a
> half-dimensional kernel = the odd/antipodally-antisymmetric sector). The forward fold is
> therefore **lossy**: it discards the odd sector. Consequently **verifier-soundness does not
> invert to prover-completeness for free** — recovering top-level proximity from folded
> proximity is not the adjoint of anything already proved, and the gap where that recovery lives
> is exactly the proximity-gap conjecture. *FRI is the black-hole direction of the crystal's
> partial isometry, sound exactly to the extent the discarded (odd/collar) sector is empty —
> which is collar-emptiness, which is `harith`-adjacent.*

**Convention note (so this does not contradict a machine-checked file).** In R35's symbols the
**fold is `T`** (the co-isometry, `TT* = 2I`) and the **unfold is `T*`** (the isometry). The
coordinator's phrasing "FRI folding = the co-isometry `T*`" has the right *object* (the fold is
the co-isometry, the lossy/coarsening/black-hole map) but the opposite *symbol*; and
`FoldNetwork.lean`'s "pullback = co-isometry `(T*/√2)^k`" already flags (line 66) that it uses
"co-isometry" **loosely** for the unfold, which is strictly the isometry. The load-bearing,
convention-free statements are the three identities `T*T = 2·P_even`, `TT* = 2I`, `ker T = odd`
— everything else is a label.

## 3. What is machine-checked: the folding STRUCTURE (the bankable half)

Each FRI round-property has a named theorem already on `main`:

| FRI round property | machine-checked theorem | what it says |
|---|---|---|
| **degree / domain halving (completeness)** | `foldGamma_mem_RSCode` | the `γ`-fold of a codeword of `RS[μ_n, k]` is a codeword of `RS[μ_{n/2}, k']` for `k ≤ 2k'`, **for every `γ`** |
| **fibre recovery (fold is well-defined)** | `exists_evenOdd_split`, `foldE_foldO_of_eval`, `fold_recover` | `P = P_e(X²) + X·P_o(X²)` is a bijection; the fold reads the halves |
| **per-round distance does not blow up** | `relDist_foldPair_le` : `Δ(fold f, fold c) ≤ 2·Δ(f, c)` ; `card_agr_le_add_card_both` : `agr(f,c) ≤ n/2 + |Both|` | the honest factor-2 (the `γ = −1` interleaving degeneracy) |
| **easy soundness direction (agreement preserved)** | `card_both_le_card_agr_foldGamma` : `∀γ, agr(foldγ f, foldγ c) ≥ |Both(f,c)|` | on `Both`, every linear combination agrees |
| **exact-height / which modes survive a fold** | `FoldNetwork.monomial_mem_depthSector_iff_le_factorization` : `χ_r ∈ depth-k ↔ k ≤ v₂(r)` | a boundary mode dies at height `v₂(r)`; the crystal survives one level past the band's reach |

**So FRI's folding structure — round map, degree halving, per-round distance control, the
survival-height of each mode — is not a heuristic here: it is a set of theorems.** That is the
Tier-2 deliverable.

## 4. What is NOT proved: FRI soundness (the security)

FRI's **soundness** is the *converse* of `card_both_le_card_agr_foldGamma`: proximity of the
folded word `foldγ f` to the half-code, at a *random* `γ`, must certify a **single** large set
`Both(f,c)` on which *both* components agree — i.e. proximity of `f` itself. `Fold.lean` states
this exactly and leaves it open:

> *"The converse — that proximity of `foldγ f` to `foldγ c` at a random `γ` certifies a single
> large `Both` set — is mutual correlated agreement, and it is not proved here because it is the
> open challenge (`MCA.LINEKERNEL.ONLY.ROUTE`)."*

This is the **proximity-gap** property (Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, "Proximity Gaps
for Reed–Solomon Codes", FOCS 2020), and in the corpus it is `harith`-adjacent: it is the same
"a random linear combination is close ⟹ the pieces share one large agreement set" statement whose
sharp (list-decoding-radius) form the whole program has fenced. Two honest gradations:

- **BBHR18's own soundness is unconditional but only to `≈` the unique-decoding radius.** Thm 1.2:
  there is `δ₀ ≥ ¼(1−3ρ) − 1/√n` such that a `δ`-far word is rejected with probability
  `≥ min{δ, δ₀} − 3n/|F|`. No proximity-gap conjecture is needed for this regime.
- **Deployed STARKs claim soundness up to the list-decoding (Johnson, `1−√ρ`) radius**, which is
  what makes their query counts small — and *that* rests on the proximity-gap results/conjectures.
  It is the same radius, and the same mutual-correlated-agreement object, that `MCA.LINEKERNEL.ONLY.ROUTE`
  and `harith` live at.

> **The Tier-2 line, stated for a deployment audience.** *The folding is provably correct — the
> round map is an exact operator identity and its completeness, degree-halving, per-round distance
> bound, and mode-survival heights are machine-checked. FRI's **security margin at the aggressive
> (list-decoding) radius** is a separate object: it is the proximity-gap property, which this
> program has isolated as `harith`-adjacent and has **not** proved. Bank the folding; do not bank
> the soundness.*

## 5. Fences (do not overclaim)

- **Structure ≠ security.** Everything in §3 is a theorem; nothing in §3 is FRI soundness.
  Soundness is §4 and is conjectural at the deployed radius.
- **`foldGamma = FRI round map` is definitional, not a distance theorem.** The identity of the
  *maps* is exact (both are `foldE + γ·foldO`); the *soundness* of the protocol is the converse
  direction, which is open.
- **No new Lean was added.** The correspondence is carried by existing theorems
  (`foldGamma_mem_RSCode`, `card_both_le_card_agr_foldGamma`, `relDist_foldPair_le`,
  `card_agr_le_add_card_both`, `FoldNetwork.*`); a wrapper lemma
  `fri_round_eq_foldGamma` would be a rename and would cost a root build for no new content, so it
  is deliberately not built. If a downstream consumer wants the identification to *typecheck*, the
  one-line statement is: *the linear interpolant of `f|_{{x,−x}}` evaluated at `γ` equals
  `foldGamma γ f`*, immediate from `foldE_foldO_of_eval`.
- **Convention.** §2's symbol assignment follows R35 (fold `= T`). Any writeup that says "FRI
  folding `= T*`" must carry the note that this is the opposite symbol for the same (co-isometric,
  lossy, verifier/black-hole) object.
- **This does not touch `harith`.** Bit-gain toward the prize: `0.0000`. It converts a **heuristic**
  (FRI folding "resembles" our fold) into a **theorem** (it *is* `foldGamma`, with the structure
  machine-checked), and it names precisely where FRI's security re-enters the prize's own open
  question.

corpus: `FRI.FOLDING.IS.FOLDGAMMA.STRUCTURE.CHECKED.SOUNDNESS.IS.PROXIMITY.GAP` (this note);
inputs `MCA.LINEKERNEL.ONLY.ROUTE`, `FOLDING.NOT.INTERLEAVING`, R35's `T*T = 2·P_even`.
