# The information-theoretic lens: what it gives, and what it provably cannot

*2026-07-21. Asks whether information theory *proper* — as distinct from the statistical-mechanics
entropy already used in `ENTROPY_EXPLAINED.md` — offers new leverage. Answer: **one new
impossibility (proved here), one candidate technique that provably caps at Johnson (settled by
reasoning, no computation needed), excellent vocabulary, and one genuinely useful external
corroboration.** No new leverage on the residue. Companion to `ENTROPY_EXPLAINED.md`,
`THE_RESIDUE.md` §5.*

---

## 1. Exact reformulations (clarifying, not leverage)

Since `Z = E_w(M)` is a *deterministic* function of `M`, the chain rule is exact:

```
    H(M)  =  H(Z)  +  H(M|Z)        ⟹      H(M|Z) = log₂C(n,m) − H(Z) .
```

So the leak is the **equivocation of a deterministic channel**, and the average/worst-case
distinction is exactly Shannon `H(Z)` versus min-entropy `H_∞` — the Rényi family again.

**Sufficiency, sharply.** `E_w` is *not* a sufficient statistic for `M`, and the insufficiency is
completely identified: by core-invisibility, the missing information is precisely the
**block-fill pattern** (which `m/d₀` of the `B` blocks are full). A minimal sufficient statistic
is `E_w` *plus* that pattern, costing exactly `B·H(μ)` extra bits. This is the cleanest statement
of the condensate in IT terms, and it is a theorem, not an analogy.

## 2. NEW IMPOSSIBILITY: min-entropy chain rules give exactly the trivial bound, and are tight

The general-purpose IT tool for this shape of question is the min-entropy chain rule
`H_∞(X|Z) ≥ H_∞(X) − log|supp Z|`. With `X` uniform on `m`-subsets:

```
    H_∞(M|Z)  ≥  log₂C(n,m) − w·log₂p  =  log₂ A         ⟹      Λ_max  ≥  A .
```

That is exactly the pigeonhole/saturation bound we already have — and it is a **lower** bound.

> **[THM] General information theory provides no non-trivial *upper* bound on `Λ_max`.**
> An upper bound on `max_z |F_z|` requires knowing the map is *not* concentrated. But the chain
> rule is **tight** for concentrated maps (a map sending everything to one syndrome satisfies it),
> so no inequality using only `(H(M), |supp Z|, H(Z))` can exclude concentration. Any upper bound
> must consume the *arithmetic* of `E_w`, not its information-theoretic profile.

This is the IT-native form of the barrier, and it belongs in the excluded-tool-classes table
alongside the moment, lattice, and packing exclusions. It is the same shape as the
MacWilliams-blindness impossibility: a functional that cannot see the evaluation set cannot
answer a question whose answer depends on it.

## 3. The one distinct technique — the entropy method — provably caps at Johnson

The *entropy method* (Shearer's lemma, Han's inequality; Radhakrishnan/Friedgut/Kahn) bounds
combinatorial counts via entropy inequalities and is genuinely a different tool class from
moments. Applied here: let `X` be uniform on the fibre `F_z`, so `log₂|F_z| = H(X)`, and bound
`H(X)` by decomposing coordinates.

**It cannot beat Johnson, and this settles without computation.** By (R4), `F_z` is a
constant-weight code of length `n`, weight `m`, minimum distance `≥ 2(w+1)`. Shearer/Han applied
to `F_z` uses **only the distance property** — that is what the coordinate-subset inequalities
see. And we **proved** that distance-only bounds cap exactly at Johnson (`GV = Johnson`, banked
`[THM]`, `e944660`). Therefore:

> **[DERIV] The entropy method applied to (R4) provably caps at Johnson.** To exceed it, the
> entropy argument would have to condition on arithmetic structure (which subsets are
> `μ_{d₀}`-coset unions) rather than on coordinate subsets — i.e. consume the same arithmetic
> input every other route requires.

Recorded so the route is not re-opened: it is a distinct technique, and it is closed for a
structural reason rather than by failed attempt.

The block-conditioned variant fares no better. Writing `H(X) = Σ_b H(X_b | X_{<b})` over the `B`
blocks and bounding each conditional by a block-level fibre count is a **recursion on blocks** —
and `PROOF_STRATEGY.md` §2 proves the whole recursion/descent class reproduces the trivial count,
because the connecting map's fibres are counting-generic.

## 4. The useful reframing: worst-case injectivity vs average extraction

IT names our difficulty in vocabulary where the distinction is known to be hard.

- FRI's fold `f' = even + β·odd` with random `β` is, structurally, **applying a universal hash /
  extractor** to the (visible, invisible) sector pair. The verifier's randomness is doing
  extraction.
- The **leftover hash lemma** and standard extractor theory deliver *statistical closeness* —
  which permits a small exceptional set.
- We need **poly-to-one-ness of `E_w` in the worst case** — a zero-error, every-syndrome
  guarantee.

That gap — average extraction vs worst-case injectivity — is precisely "our methods average, the
question is extremal," now stated in a field that has its own name for the strong version:
**lossless condensers**. Our residue is literally the question *"is RS on `μ_n` a good lossless
condenser?"*

## 5. External corroboration — and it is informative

The pseudorandomness literature hit this exact wall and **detoured around it**. Guruswami–Umans–
Vadhan build lossless condensers from **Parvaresh–Vardy** codes, and the property they need is
list-decodability well beyond Johnson. They do not use plain Reed–Solomon — because plain RS
list-decoding beyond Johnson is *not available*, which is our residue.

> ⚠ **CORRECTED against the source** (`refs/TR06-134.pdf`; see `LOSSLESS_CONDENSER_LENS.md` §4a).
> GUV **do** give an RS-based condenser — the abstract claims it "for the first time" — but a
> **lossy** one, retaining a `(1−α)` fraction of min-entropy. PV is what buys the **lossless**
> case. So the distinction is *lossy vs lossless*, not *RS fails vs PV works*, and
> **(R) is exactly the statement that the RS condenser is lossless up to `poly`** — a sharper
> form of a question open in that literature too. My earlier "the workaround is to change the
> code" was too strong.

This is a fifth independent field arriving at the same wall (after coding theory, statistical
mechanics, number theory, and complexity) — and, with the correction above, the sharpest external
calibration we have: **the lossless regime has been reached only with PV codes, while RS has been
shown to reach only the lossy regime, and whether RS can be lossless is open there as it is
here.** (R) is a sharper form of that open question.

## 6. Net

| item | verdict |
|---|---|
| equivocation / chain-rule reformulation | exact, clarifying, **no leverage** |
| `E_w` insufficient; insufficiency = block-fill pattern, `B·H(μ)` bits | **[THM]**, sharpest IT statement of the condensate |
| min-entropy chain rules ⟹ only the trivial `Λ_max ≥ A`, and tight | **[THM] NEW IMPOSSIBILITY** — general IT gives no upper bound |
| entropy method (Shearer/Han) | **[DERIV] provably caps at Johnson** via GV = Johnson; closed |
| block-conditioned entropy recursion | closed by `PROOF_STRATEGY.md` §2 (recursion class) |
| folding as extraction; residue = "is RS on `μ_n` a lossless condenser?" | **useful reframing**, names the exact object |
| GUV: RS gives a **lossy** condenser (`1−α` of min-entropy); PV gives the **lossless** one | **[VERIFIED at source]** `refs/TR06-134.pdf`. (R) = "the RS condenser is lossless up to `poly`" — open there too |
| lossless condenser ⟺ bipartite expander with expansion "greater than half the left degree" | **[VERIFIED at source]** — this is Kahale's `d/2` spectral barrier, i.e. our ℓ² exclusion proved independently |

**Bottom line.** Information theory supplies the sharpest available *statement* of the problem
and one genuine new impossibility, and it independently confirms the diagnosis from a fifth
direction. It supplies **no new proof technique**: its general-purpose machinery is provably
confined to the trivial bound, and its one combinatorial counting method caps at Johnson for a
reason we had already proved. The requirement is unchanged — the arithmetic of `μ_n` must be
consumed, which remains the polynomial method's territory.
