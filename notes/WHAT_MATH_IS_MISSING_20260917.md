# What mathematics we need to invent

*2026-09-17. **Assessment, not a result — no new harness.** Every claim below cites a harness that
already passes, named inline. Written after a session that tried a dozen imports and banked the
outcome of each. **`(K1)`, `(KS)` and the prize are not proved.**

---

## 0. The empirical finding first

This session applied one test to every candidate tool:

> **Acceptance test.** `(K1)` is **true** at `H = 8, 16` and **false** at `H = 6` — for odd `p ∣ H`
> the coset `T = \{i·H/p\}` is pair-free with `e_1(T) = 0` (`ns1003fd` D7, `ns1003fg` A1).
> **Does the tool distinguish them?** If not, no consequence of it can prove `(K1)`.

Applied to: slopes, consimilarity, spinors, real structures, Jordan type, antilinear maps,
`SU(n)`/representation theory, generalized Pauli / Weyl–Heisenberg, quantum information, Lee–Yang
and zero-location, positive kernels, Clifford-cyclotomic exact synthesis. **Every one either failed
the test or turned out to be banked already** (`ns1003fd`, `ns1003fe`, `ns1003fj`, `ns1003fm`,
`ns1003fn`, `ns1003fo`). `CM_BLINDNESS_20260917` proves a whole class blind *in advance*.

**`[X]` Refinement of the test (2026-09-17, `ns1003fr_backtrack.py` B5).** As stated the test judges
a tool used **alone**, as *the* engine. In a **chain** one link may supply the conductor-sensitivity
and leave the others free to be conductor-agnostic — `ns1003fr`'s guessed proof does exactly that:
Lam–Leung supplies it at link 1, and links 2 and 3 hold verbatim at `H = 6`. The verdicts above are
unaffected, because each of the twelve was proposed as the engine; but the test must be applied to
the **chain**, not to every link of it.

**So the first answer is negative and should be said plainly: we do not need another import.** The
test is cheap and belongs *before* the work, not after.

## 1. The one positive asset

The problem is now stripped to an elementary statement (`ns1003fk`, `ns1003fl`):

> For pair-free `T ⊂ ℤ/2^{k+1}` with `|T| = 2J`, the polynomial
> `A_J^T(y) = \sum_{|S|=J} y^{σ(S)} \in ℕ[y]` is **not divisible by `y^h+1`**.

No cyclotomic field, no representation theory, no valuations. That is a good place to be for
inventing mathematics: it can be handed to a combinatorialist or a number theorist with none of the
campaign's apparatus.

---

## 2. What is genuinely absent, ranked

### (i) A cyclotomic-divisibility theory for **subset-sum polynomials** `[D]`

**Exists.** For `T` an *interval*, `A_J^T` is the Gaussian binomial `\binom nJ_q`, whose cyclotomic
factorisation is classical: `Φ_m \mid \binom nJ_q` exactly when adding `J` and `n-J` in base `m`
carries. With `n < H` there is no carry, so **`(K1)` holds for every interval, outright**
(`ns1003fl` T6).

**Missing.** Any criterion for `Φ_m \mid A_J^T` when `T` is an arbitrary set. There is no theory of
the cyclotomic factorisation of `\sum_{|S|=J}y^{σ(S)}`.

**Why this is the right target.** Every success in `ns1003fl` came from *knowing* the factorisation;
the open case is exactly where it is unknown. The interval case is a worked example of what a
solution looks like. And a carry criterion in base `H` is inherently conductor-aware — **it passes
the acceptance test by construction.**

### (ii) A tie-breaker that survives an `𝔽_2` residue field `[D]`

**Exists.** Over a local field with residue field `𝔽_q`, `q > 2`, a sum of equal-valuation terms
generically does not cancel. Frenkel's one-page proof of Chebotarev at prime order runs on exactly
that genericity.

**Missing.** At `q = 2` there is none: a sum of `r` minimal-valuation terms has strictly larger
valuation **iff `r` is even** (`ns1003fd` D8; `THE_OCTAVE_CHAIN` L11, `300/300`), and `L13` shows
palindromy *forces* the ties rather than permitting them. The campaign's own `§88` measured the
state needed to resolve a tie growing like `4^{\text{level}}` — **unbounded**. `ns1003ff` showed the
merge tree's tie is coordinate-free, so it cannot be dissolved by a change of representation the way
the binomial form's tie could (`ns1003fe`).

**What would have to be invented.** An invariant finer than the valuation profile but still
*bounded* — or a proof that none is needed. This is the single failure mode shared by the binomial
form, the Frobenius descent, the decimation merge and the Merkle recursion.

### (iii) An upper bound on `𝔭`-adic valuation from a **combinatorial** description `[D]`

**Exists.** Exact valuations for objects given as *words in generators* — FGKM15 Thm 4.1, KMM13
Lemmas 2 and 5, all converted to our units in `ns1003fo` — and the trivial height bound
`v < h(\lfloor\log_2\binom nJ\rfloor+1)` (`ns1003fh`), which is **20–60× above** what is observed.

**Missing.** Anything that bounds `v` from above for an object given by a **set** rather than a word.
`[X]` *(DEPTH2) was REFUTED 2026-09-17 — see `notes/DEPTH2_IS_FALSE_20260917.md`. The
implication below is sound; its premise is false, so this route is closed.*

`(DEPTH2)` — `v(e_J(T)) < 3h` — is exactly this, and the corpus records that **it implies `(K1)`
outright**.

**Sharpened by this session.** The cascade is provably finite, so this is a question of a *constant*,
not a phenomenon: prove the ceiling is `3` octaves rather than `\log_2\binom nJ`.

### (iv) Chebotarev at prime-power order `[D]` — and why naming it is not progress

`[X]` *corrected 2026-09-17.* This paragraph read: *"`THE_BOOLEAN_CHART` §1410 already identifies
`(K1)` as the additive uncertainty principle at prime-power order on the locus that excludes the
combs, with fold-injectivity replacing primality. That is the cleanest statement of the theorem we
want."* **That identification is refuted** — `UP_LOCUS_REFUTED_20260915:56`: the fold-injective locus
does **not** exclude the combs; half-combs (`\{0,2,4,6\} ⊂ ℤ/16`) are fold-injective and violate the
bound by `3`, exhaustive at `n = 8, 16`, with no threshold in `k`.

The cleanest statement of the theorem we want is instead `PRIZE_PROOF_O026_20260902:3916-3921` §83(a),
stated without cyclotomy: *`G` a finite abelian `p`-group, `T ⊆ G` with `x ↦ px` injective,
`|T| ≥ 3` ⟹ `M_j` has no nontrivial period, for every `1 ≤ j < |T|`.* See
`THE_PARAMETRIC_CONDITION_20260917` §2.

At `G = ℤ/2^m` that **is** `(K1)`, so naming it is still not progress. What is missing is not the
statement, it is the technique — and the technique is (ii): Frenkel's proof fails at `p = 2`
*because the residue field is `𝔽_2`*, which the corpus states as *"the obstruction is the residue
field, not the group."*

`[+]` *2026-09-17, sharper.* NS1003 §51(f) `:1354` locates the seed more precisely than "the residue
field": it is the **nilpotency of the full group's shadow** — `e_j(ℤ/M) ≡ c_j·N`, `N = Σ_g g`,
`N² = 0` — and *"not a property of `𝔽_2` as such; `𝔽_2` only makes it appear at the smallest possible
`M`."* §51(g) then names the missing object outright: **a second-order term beyond the shadow**, for
a one-per-coset `T` whose fold is near-complete. That is the brief, and it is narrower than "find an
invariant".

---

## 3. What a solution would have to look like

Any of (i)–(iii) closes `(K1)` if it lands. They are not independent: (i) is (iv) made constructive,
and (ii) is what (i) would have to overcome at the last step. The shape of a solution, judging by the
one family that fell:

1. attach to `A_J^T` an object whose cyclotomic factorisation is *forced* by the combinatorics of
   `T` (for intervals, the `q`-binomial's product formula);
2. read `Φ_H`'s exponent off a **carry** condition in base `H` — this is where two-power-ness enters
   and where `H = 6` must fail;
3. and get the last step past an `𝔽_2` tie without appealing to genericity.

Step 3 is where every attempt in the corpus has stopped.

---

## 4. What we do **not** need

- **More imports.** Twelve tried this session; the test is one line and should be applied first.
- **More census.** The censuses are exhaustive where they can be and misleading where they cannot —
  `THE_ONE_OPEN_PROBLEM` §3b records that random sampling does not find the extremes, and `ns1003fh`
  reproduced that.
- **Another equivalent restatement.** The problem now has at least a dozen (`THE_RESIDUE`,
  `ns1003fi`, `ns1003fk`, `ns1003fm`). One more buys nothing.

**Fence.** §§0–4 are assessment; every factual claim cites a named harness or corpus section and none
is re-proved here. **`(K1)`, `(KS)` and the prize are not proved.**
