# What formalizing the domain taught us

*Running log. Each entry is something that was **not** visible in the prose
corpus and became visible only because the proof had to typecheck. Newest
last. Companion register of what is still missing: `GAPS.md`.*

---

## 1. The PTE floor and block elimination are the same theorem

`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md` §1 proves "the floor": a nontrivial
PTE pair has size `a ≥ w + 1`, because `p_1…p_a` determine `σ_A`.
`notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §3 proves `t`-block elimination by a
step it states independently: "Newton's identities give `e_1…e_{|U|}`, hence
`σ_U`, hence `U`."

These are one lemma. In Lean, `Ew_inj_of_card_le` (`Elimination.lean`) is a
ten-line corollary of `IsPTE.card_ge` (`PTE.lean`) — a collision between two
sets of size `≤ w` *is* a nontrivial PTE pair below the floor.

**Consequence.** There is no independent leverage on the two. Any improvement
to the floor improves block elimination by the same amount, and any argument
that cannot move the floor cannot move `IT.INJECTIVITY` either. The corpus's
`MILE.PTE` and `MILE.TBLOCK` should be read as one claim with two faces, not
as two results that happen to agree.

## 2. The condensate is characteristic-free; every upper bound is not

`Smooth.choose_le_lambdaMax` (`Condensate.lean`) has exactly two hypotheses:
`d ∣ n` and `w < d`. **No characteristic condition, no primality, nothing
about `p` at all.** The blocks vanish because a geometric series over `μ_d`
sums to zero, which is true in every field.

Every upper bound in the directory carries `∀ k ≤ w, (k : F) ≠ 0` — the
Newton-inversion hypothesis. `Ew_inj_of_card_le`, `IsPTE.card_ge`,
`card_fibre_le_of_selector`, `lambdaMax_le_injectivity`: all of them.

**Consequence.** The corpus's forced/accidental split
(`notes/THE_MECHANISM.md`) has a sharper formulation than "structured vs
generic":

> **forced = provable without knowing the characteristic;
> accidental = everything the characteristic hypothesis is needed to exclude.**

That is a criterion you can apply to a candidate argument before running it:
if a proposed bound never uses `p`, it can only ever see the condensate.

## 3. Complement duality is exact only on `m ≤ n`, and Lean found the boundary

`MILE.DUALITY` is stated unconditionally in the notes. The Lean proof would
not close without `m ≤ n`, and the counterexample is immediate: at `m > n` the
fibre is empty so `Λ_max(m,w) = 0`, while `n − m` truncates to `0` and
`Λ_max(0,w) = 1` (the empty set has syndrome `0`). Also needed: `w < n`, so
that `p_r(μ_n) = 0` covers every syndrome coordinate.

Trivial once seen, and it changes nothing — but it is the first of several
places where a note's "exactly" was one hypothesis short of true, and the
hypothesis is the interesting part: `w < n` is what makes the duality an
argument about the *domain* rather than about the fibre.

## 4. Block vanishing does not need the block index to be in range

`psum_block_eq_zero` holds for **every** `j : ℕ`, not only `j < B`. Only the
*counting* statements (`card_blockUnion`, `blockUnion_injOn`, the condensate)
need `j < B`, and they need it for disjointness, not for vanishing.

**Consequence.** Syndrome-invisibility is a property of the subgroup `μ_d`,
not of the coset representatives or of how blocks are indexed. Anything that
tries to exploit a clever indexing of the blocks is exploiting nothing.

## 5. The blocks are within a factor two of the floor, and that is forced

`lt_d0 : w < d₀(w)` and `d0_le_two_mul : d₀(w) ≤ 2w` sandwich the block size
against the PTE floor `a ≥ w + 1`:

```text
        w + 1  ≤  d₀(w)  ≤  2w .
```

The blocks are a structured family sitting at most a factor two above the
smallest size any collision can have. This is why "are there other structured
families?" is a sharp question rather than a vague one: there is almost no
room between the floor and the blocks for a second family to hide.

*(Correction, 2026-07-27: this entry originally added "and the census confirms
the first non-block pair appears at `d₀+2`". It does not —
`notes/THE_PTE_NULL_WAS_WRONG.md` §4.2 finds 32 non-block pairs at exactly
`d₀ = 8` at two primes. See entry 11.)*

## 6. The ℓ²/ℓ^∞ gap is exactly two inequalities, with nothing between them

`Λ_max^r ≤ Σ_z h_z^r ≤ Λ_max^{r−1} · C(n,m)` (`Energy.lean`). Both are
one-liners: the left is `single_le_sum`, the right is `h ≤ Λ_max` termwise.

`GAP.SA.TO.C1` records that an ℓ² programme cannot reach an ℓ^∞ target. Its
entire content is the `r`-th root between those two lines. There is no subtler
relation to look for and no third inequality to find — which is worth knowing
before spending another session looking for one.

## 7. Triage rule: algebraic witness vs unbounded search

The claims that formalized in an afternoon all have an **algebraic witness**:
a geometric series (`Vanishing`), a bijection (`Duality`), a locator
polynomial (`PTE`), an explicit family (`Condensate`), a pigeonhole
(`Elimination`).

The claims that did not are exactly the ones whose content is an **existential
over an unbounded search**: `CondensateExact` ("no syndrome ever accumulates
more"), `OnlyBlocksBelow` ("there is no other structured family"). These are
`def`s in `Targets.lean`, not theorems, and no amount of Lean effort would
have changed that — they are open because they are open.

This is usable as triage. Before attempting a claim, ask which kind it is. A
`MEASURED` claim with an algebraic witness is a formalization task; a
`MEASURED` claim whose content is the absence of a counterexample is a
research task wearing a formalization costume.

## 8. The seam between the Domain layer and the 680 challenge is unproved

This is the one that matters, and it is recorded in full as `G-DICT` in
`GAPS.md`.

`objects.md` line 18 states `Λ_max` is a "reparameterization of the list face
**[exact]**", and `notes/core_object.md` derives it "via the
interpolation/Prony bijection". Neither the bijection nor its exactness is
proved anywhere in the corpus, and it is not formalized here.

What *is* provable, and is the honest content of `notes/THE_MECHANISM.md`, is
one step short of it:

```text
    E_w(M) = E_w(M')   ⟺   deg(σ_M − σ_{M'}) < k ,        k := m − w
```

for `m`-subsets `M, M'` — the syndrome fibre is exactly the set of `m`-subsets
whose locators lie in **one coset of the degree-`<k` polynomials**, i.e. one
coset of the Reed–Solomon code in the space of monic degree-`m` polynomials.
That is a genuine RS statement and it is now `Locator.lean`.

The remaining step — from "coset of `RS_k` in locator space" to
"`|Λ(RS[F,μ_n,k], δ, f)|` for a received word `f`" — is a different statement
about a different object (agreement of *values*, not splitting of *locators*),
and it is the load-bearing seam of the whole programme. It has no proof in the
corpus.

## 9. The two proved lower bounds on `Λ_max` are exactly `THE_FORMULA`'s two terms

`notes/THE_FORMULA.md` posits

```text
    log₂ Λ_max  ≈  max( source entropy − constraint capacity ,  invisible entropy )
              =  max( log₂ C(n,m) − w·log₂ p ,  B·H(μ) ) .
```

Both terms are now theorems, and they are proved by completely disjoint means:

| term | theorem | uses |
|---|---|---|
| capacity deficit | `Energy.choose_le_lambdaMax_mul`: `C(n,m) ≤ Λ_max·\|F\|^w` | pigeonhole. **Nothing about the domain** — true for any map to `F^w`. |
| invisible entropy | `Condensate.choose_le_lambdaMax`: `C(B,t) ≤ Λ_max(t·d,w)` | the block structure. **Nothing about the field** — no characteristic hypothesis at all. |

That is a sharper statement than "the formula has two terms": the terms are
*independent* in the strongest sense, each provable while knowing nothing about
what the other one depends on. It also explains why `THE_FORMULA` takes a
`max` rather than a sum — the two bounds are separate lower bounds on the same
quantity, and there is no proved interaction between them.

The capacity bound cost fifteen lines and follows from the census identity
`Σ_z h_z = C(n,m)` that was already there. It had not been written down.

## 10. The maximal-condensate points are `d₀ | m`, and the sweep is missing the biggest one

The condensate `C(B, m/d₀)` is largest when `d₀ | m` — the *aligned* points —
and largest of all at `m = n/2`, which is also the fixed point of complement
duality (`Duality.lambdaMax_compl`). At `B = 4` that maximum is `C(4,2) = 6`;
the non-aligned points only reach `C(3, ⌊m/d₀⌋) ∈ {1,3}`.

`notes/MILESTONE_B4_FIRST_MEASUREMENT.md`'s `n = 32` rows are `m = 21, 22, 21`
— none aligned, so the maximal-condensate point was never measured. Its
reported `Λ_max ∈ {1,3,4}` is consistent with that: `4 = C(4,1)` comes from the
aligned `m = 8`, and `6` never appears because `m = 16` is absent.

**Measured** (`experiments/aligned_condensate_sweep.py`):

```text
  n=16, w=2, m=8 aligned, Λ₀ = C(4,2) = 6
      p= 97 → 8  (+2)      p=113 → 7  (+1)      p ≥ 193 → 6  (+0)
  n=16, w=2, m=7 non-aligned, Λ₀ = 3
      p= 97 → 6  (+3)                       ← a factor two over the condensate
  n=32, w=4, m=8 aligned, Λ₀ = C(4,1) = 4
      p ∈ {97, 193, 257, 353} → 4  (+0)     at every prime
```

Three things follow.

1. **The `w = 2` gas is prime-dependent and decreasing in `p`**, not "a `+1` at
   one prime". The note's exception is a statement about the three primes it
   sampled; at the smallest admissible prime the excess is `+2` at the aligned
   point and `+3` (a factor two) at `m = 7`.
2. **It does not survive to `w = 4`.** At `n = 32, w = 4` the aligned point is
   exactly the condensate at every prime tested, including `p = 97 ≪ n²`. This
   is `NEG.D2.DEGENERATE` confirmed from a direction that could have refuted
   it, and it is reassuring for the milestone rather than threatening.
3. **`CondensateExact` is false as an unrestricted statement.** The `Prop` in
   `Targets.lean` is parameterized by a family precisely so it can carry the
   strip and large-`p` conditions; the data above is what those conditions are
   for. Recorded in the Lean docstring.

**The open check this suggests**, stated so nobody re-derives it: `n = 32`,
`w = 4`, `m = 16` — aligned, self-dual, `Λ₀ = C(4,2) = 6`, absent from the
sweep. It needs `p ≥ 257`, because at `p = 97` the capacity bound
`C(32,16) ≤ Λ_max·p⁴` already forces `Λ_max ≥ 6.8 > 6` for free, with no
arithmetic — the point is inside the refuted capacity strip there and says
nothing. `C(32,16) = 6.0×10⁸`, so it is a real but affordable computation, and
it is the cheapest place a `B = 4` gas above the condensate could still show up.

## 11. What `THE_PTE_NULL_WAS_WRONG` does to the Lean — and what it does not

`notes/THE_PTE_NULL_WAS_WRONG.md` (2026-07-27) rederives the PTE census null
and lands five corrections. Checked against `Proxigap/Domain/PTE.lean` line by
line:

### Confirmed, independently

* Its **Lemma (rigidity)** — *disjoint matching `m`-sets need `m ≥ w+1`*, by
  Newton — is `IsPTE.card_ge` verbatim, with the same proof. The note derives
  it in prose; the Lean is the machine-checked copy. Two independent arrivals
  at the same lemma.
* Its **Lemma (cosets)** — *`d ∣ n`, `d > w` ⟹ every coset of `μ_d` has
  `p_1 = … = p_w = 0`* — is `Smooth.psum_block_eq_zero`, and its
  `D(d) ≥ C(n/d, 2)` is `Smooth.block_isPTE` plus `Condensate.choose_le_lambdaMax`.
* Its `§7` derivation of the condensate as `C(B − occ, t)` is the seed-extended
  `Λ₀^gen` this directory already carries.

### Refuted, and I had inherited it

The note's `§4.2` measures the disjoint-pair counts `D(a')` at `n = 32, w = 4`
across primes and finds `D(8) = 6 + 32` at `p = 1217` and `p = 2113`: **32
accidental non-block PTE pairs at exactly the block size `d₀ = 8`.** The older
census reading — "only blocks up to `d₀+1`, first non-block at `d₀+2`" — was
true at `p = 1153` and nowhere established beyond it. I had copied it into four
places (entry 5 here, `Targets.OnlyBlocksBelow`, and twice in `Instances.lean`);
all four are corrected.

**`Targets.OnlyBlocksBelow` itself survives** — accidents at size exactly `d`
satisfy `d ≤ |A|`, and `D(5) = D(6) = D(7) = 0` at every prime measured. The
gloss died, not the statement. That is the second time in this directory a
`MEASURED` gloss attached to a `Prop` turned out to be prime-specific while the
`Prop` held (`G-STRIP` was the first), which is an argument for stating targets
as `Prop`s over families and keeping the measurements in the docstring where
they can be corrected without touching the mathematics.

### Newly formalizable, now done

The note's identity `(*)`,
`M = Σ_{a'} D(a')·C(n − 2a', a − a')`, has structural content that is one lemma:
a collision **is** a PTE pair with an arbitrary common part glued on. That is
now `Ew_eq_iff_exists_decomposition`. It explains the note's most striking
number — a single disjoint `5`-pair at `n = 32` contributes `C(22,5) = 26334`
collisions — as the multiplier on one term.

### A caveat that my parameterization already covered

The note's `§1.3` caveat: the relevant block size is the least **divisor of
`n`** exceeding `w`, not the least *power of two* — they coincide only for
2-power `n`. Every theorem here takes `d` as a **parameter** with hypothesis
`d ∣ n`, so all of them already state the general fact; `d0` is a convenience
definition used in no theorem's hypotheses. `Smooth.d0_dvd` now records the
2-power specialization explicitly (`d₀ ≤ n ⟹ d₀ ∣ n`), with the caveat in its
docstring.

### The one that does not touch the Lean at all

`PTE.EXCESS.IS.WEYL` (§1.1b): `E_a(ξ)` is a polynomial in `P(ξ), P(2ξ), …`,
so the PTE excess *is* a measurement of the large values of the Weyl sum `P`.
That is an identity over ℂ with additive characters — a different formalization
project (mathlib has the character theory, but the `R_a = p^{−w} Σ_ξ |E_a(ξ)|²`
orthogonality would need building). Recorded as a candidate, not attempted.

## 12. The two halves are joined by one fact, and it is `E_w(A ⊔ B) = E_w(A) + E_w(B)`

`G-WEYL` asked to connect the combinatorial half of this directory to the
analytic half where every corpus bound lives. The whole connection turns out to
be a single structural observation:

> **The syndrome map is additive. Therefore any additive character of the
> syndrome group pulls back along it to a multiplicative weight on the domain.**

`χ(E_w M) = ∏_{x ∈ M} χ(E_w{x})` (`char_Ew_eq_prod`) is `Ew_union` plus
`χ(a+b) = χ(a)χ(b)`, run over an induction — eight lines. Everything analytic
is downstream of it *mechanically*:

* the character sum over `a`-subsets is an **elementary symmetric function** of
  the pointwise weights, because a sum over subsets of a product over elements
  is what `e_a` is;
* so **Newton applies**, and `E_a` is a polynomial in the power sums of those
  weights — which are exactly the Weyl sums `P(ξ), P(2ξ), …, P(aξ)`;
* and the Fourier transform of the fibre census **is** that same `E_a`
  (`sum_fibreCard_mul_char`), because summing `χ(E_w M)` fibrewise is summing
  `h_z χ(z)`.

`notes/THE_PTE_NULL_WAS_WRONG.md` calls this `PTE.EXCESS.IS.WEYL` and phrases
it as a discovery — *"the PTE side-quest and the main object are one object"*.
It is not a coincidence to be discovered; it is forced by additivity, and once
stated that way there is nowhere else it could have gone.

**The reusable form of the observation:** *the analytic half exists because the
combinatorial invariant is a group homomorphism.* Any statistic that is
additive over disjoint unions has a Fourier theory attached to it for free, and
any that is not, does not. That is a triage rule for proposing new invariants —
check additivity first, because it decides whether the analytic toolkit is
available at all.

### What the chain does and does not buy

Composing `norm_Ea_newton_le` → `census_plancherel` →
`Energy.lambdaMax_pow_le_moment` gives, in Lean:

```text
    bound the Weyl sums  ⟹  bound Σ_z h_z²  ⟹  bound Λ_max ,
```

with the loss being **exactly** the square root that entry 6 identified and
`GAP.SA.TO.C1` records. So the corpus's ℓ²/ℓ^∞ complaint and its
"bound the Weyl sums" programme are now visibly the *same* chain, and the
square root is visibly its only leak.

What is *not* bought: any actual bound. `newton_Ea` is a socket. Nothing is
plugged into it, and nothing will be until an exponential-sum estimate is
formalized (`G-BOUNDS`). The bridge was missing infrastructure; what is left is
missing mathematics, and it is worth being clear which is which.

## 13. `Λ_max` is **not** the list size — the corpus's `[exact]` is false

`objects.md` line 18 records `Λ_max` as a "reparameterization of the list face
**[exact]**", sourced to an "interpolation/Prony bijection" in
`notes/core_object.md` that is written down nowhere. Writing it down settles it
in both directions, and the second answer is not the recorded one.

**The bijection is real, and one-directional.** Take as received word
`f = −σ_{M₀}|_{μ_n}` — minus the locator of any `m`-subset. Then the fibre over
`E_w(M₀)` is *exactly* the set of agreement sets of `f` with codewords of
`RS[F,μ_n,k]` (`Dictionary.mem_fibre_iff_agreement`). Numerically: at
`p=97, n=16, k=w=2`, `Λ_max = 4` and the max over **all** locator words is
exactly `4`.

**And it is strict.** One explicit word at the same parameters has **seven**
codewords in its list:

```text
    Λ_max = 4          max over locator words = 4          one word: 7
```

Their seven agreement sets carry **seven distinct syndromes**, so no fibre
contains them. The mechanism falls out of the proof: for a locator word the
prefix is monic of degree exactly `m`, so the cofactor in `f + R = σ_M·Q` is
`Q = 1` and the agreement set *determines* the syndrome. For a general word `Q`
varies with the codeword, and the condition on `M` becomes `w` **`f`-dependent
linear functionals** of the locator coefficients. `Λ_max` is the one sub-family
where those functionals are "the top `w` coefficients".

### The consequence, stated plainly

* Every **lower** bound on `Λ_max` is a lower bound on the challenge quantity.
  The corpus's negative results — `CAP.FALSE`, the capacity deficit — are
  *strengthened*: they now provably speak about `|Λ(C,δ,f)|`.
* Every **upper** bound on `Λ_max` is not. `IT.INJECTIVITY`, block elimination,
  and the `B = 4` milestone all bound `Λ_max`. **`JOHNSON.MILESTONE` as stated
  is not the grand challenge.** It is still hard, still new mathematics if
  proved — but it is a weaker statement, and the corpus has been reading it as
  the prize.

### The methodological reading

This is the third `[exact]`/`[THM]`-tagged claim this session that turned out
to be a statement about a *sub-family* (`MILE.DUALITY` needed `m ≤ n`;
`CondensateExact` needed large `p`; now the dictionary needs locator words).
All three were tagged with the strength of the special case and used with the
strength of the general one.

The common cause is worth naming: **each was verified on the family where it is
true.** The duality was checked on `m ↔ n−m` pairs from a sweep; the condensate
on non-aligned points; the dictionary — never checked at all, but the object it
was checked *against* was the fibre itself. Verification inside the class where
a claim is definitionally true is not verification.

The check that catches all three in one line: *what is the largest family the
statement could be about, and did I sample outside the one that makes it
trivial?* Here the sample outside took twenty minutes of hill-climbing.

## 14. The refutation handed over the right object, and the right object was easier

`G-DICT` ended with `Λ_max` demoted to a strict lower bound and the challenge
quantity `max_f |Λ(RS_k, δ, f)|` left with nothing proved about it. The
expectation was that the real object would be harder. It was not: the first
unconditional upper bound on it took an afternoon and is *shorter* than
`IT.INJECTIVITY`, which bounds the wrong thing.

```text
        |Λ(RS_k, δ, f)| · C(m,k)  ≤  C(n,k)        for every f
```

The proof is one metric fact — two distinct degree-`<k` polynomials agree on
`< k` points — plus a packing argument: the `k`-subsets inside distinct
agreement sets are disjoint families. No characteristic hypothesis, no
primality, no Johnson-radius restriction.

**Why it was easier is the point.** `Λ_max` is defined by an *algebraic*
condition (a prescribed syndrome), and algebraic conditions are hard to bound
above — that is the whole difficulty of the corpus. The list is defined by a
*metric* condition (closeness to one word), and metric conditions come with
packing arguments for free. The corpus traded a metric problem for an
algebraic one at the very first step, via a dictionary that turned out to hold
in only one direction, and then spent the programme on the harder object.

That is not a wasted trade — the algebraic object is where any *poly* bound
would have to come from, since `JOHNSON.THREE.CONSTRAINTS` proves the metric
route caps at `√ρ − ρ` and the packing bound here is duly exponential
(`≈ 2^{0.48n}` at the milestone parameters). But it is worth naming: **the two
objects have different difficulty for a structural reason, and the corpus's
`Λ_max` is the hard one.**

### The bracket, and where the slack is

```text
    n=16, k=2, m=4:     Λ_max = 4    ≤    true worst case = 7    ≤    bound = 20
```

Both inequalities are strict, and both gaps are real: the first because the
dictionary is one-directional, the second because packing ignores everything
arithmetic. Improving the upper end needs arithmetic input the packing
argument does not use — which is exactly what `Weyl.lean` is a socket for, and
what `G-BOUNDS` says is missing.

---

## 15. The corpus's two "analytic inputs" are not the same kind of thing, and one of them was already ours

`G-BOUNDS` was written as a single gap: *no analytic bound is formalized*. It
listed three inputs — Weil's `|T_j(ξ)| ≤ 2√p`, the exact fourth moment
(Lemma M4), Deligne's generic saving — as if they were three items on one
shopping list. They are not. Two of them are algebraic geometry. **The moment
is not an estimate at all.**

The corpus says so itself, in passing: Lemma M4 "is the twist-level
`R_2 = 2n² − n`". Read the other way, that sentence says the moment is a
consequence of Newton rigidity — of `E_w` being injective on small sets — which
`Elimination.Ew_inj_of_card_le` has had all along. So the moment was formalizable
from material already in this directory, and `Moment.lean` is ~200 lines of
bookkeeping over `census_plancherel` and `Ew_inj_of_card_le`. No new mathematics
entered.

**This is a triage lesson, not a technical one.** A gap register that lists
"missing inputs" by *name* hides the distinction between an input that is deep
and an input that is a restatement of something you already proved. The right
axis is not "is it a `[THM]` on paper" but "what does it need that we do not
have". Sorted that way, `G-BOUNDS` was never one gap.

### And the moment, once exact, closes its own programme

The reason to want a second moment was `census_plancherel`: bound
`Σ_χ ‖E_a(χ)‖²` and you bound `Λ_max`. In the diagonal range `a ≤ w` we can now
*compute* that sum rather than bound it:

```text
        Σ_χ ‖E_a(χ)‖²  =  |F|^w · C(n,a)              (exactly)
        ‖E_a(χ)‖       ≤  C(n,a)                      (trivially, attained at χ = 1)
```

So `E_a` has **exactly square-root cancellation on average**, with no arithmetic
input. Feed the exact value into `lambdaMax_sq_mul_le` and it returns

```text
        Λ_max(a,w)  ≤  √C(n,a)
```

— which is exponential. The second moment is *sharp here* and still cannot see a
polynomial bound. `T3.MOMENT.BAR` was a heuristic ("bounding the `r`-th moment
controls the max only after an `r`-th root"); this is the same statement with the
root taken against an exact value, in the one range where both sides are known.
A bounded-order moment programme is not merely unpromising — in the range we can
check, it is *provably* insufficient, and the obstruction is not slack in the
argument but the true size of the moment.

What that leaves for `G-BOUNDS` is only the genuinely geometric half: a bound
that beats `‖E_a(χ)‖ ≤ C(n,a)` pointwise, off the trivial character. That is
Weil and Deligne, and mathlib cannot yet host them.

---

## 16. "Believed routine" hid two hypotheses, and the reduction buys a constant

`G-SANDWICH` said the upper half of `MILE.SEED.SANDWICH` needed *uniqueness of
the seed decomposition*, "believed routine". It is not routine — it is
**vacuous**. There is nothing to prove: `J(M) = {j < B : block j ⊆ M}` and
`S(M) = M ∖ ⋃_{j∈J(M)} block j` are functions of `M`, and
`M = ⋃_{j∈J(M)} block j ⊔ S(M)`, so `M ↦ (J(M), S(M))` is injective by
`congrArg`. The prose called it uniqueness because it was thinking of the
decomposition as *existing* and then asking whether it is unique; writing it
down canonically removes the question. `Sandwich.lean` is 200 lines and none of
them is a partition argument.

**What the formalization actually cost was two hypotheses the prose omits.**

### (1) `Ψ` lives on a residue class of seed sizes, and an ASCII ambiguity decides it

The bound is a sum over every `J ⊆ range B` with `|J|·d ≤ m`, so seeds of every
size `m − t·d` appear — all congruent to `m` mod `d₀`, and nothing narrower.
The corpus writes

```text
    Psi = max_z #{block-free S : syn(S) = z, |S| = m mod d_0}
```

and in ASCII `|S| = m mod d_0` is genuinely two statements. Read as
`|S| ≡ m (mod d₀)` it is `seedMaxOn` and the corpus is **right**. Read as the
single size `m mod d₀` it is not what the sum ranges over and does not follow.
`Targets.PolySeedMultiplicity` had taken the literal reading — one seed size
`s v` per depth — and it **does not imply** `PolyLambdaMax`.

Two things worth separating here. The formalization did not catch an error in
the corpus; it caught an *ambiguity*, and forced the choice. And the wrong
choice had already propagated into our own Lean `Prop` before anyone noticed,
which is the more useful warning: a `Prop` that "states the target" is a place
where a misreading can sit silently, because nothing type-checks against it.

For completeness the single-size bound is **not refuted** — the script finds no
violation at `n = 16`. It just is not what this argument gives.

### (2) `2^B` is a constant only if `B` is one

`polyLambdaMax_of_polySeedMax` needs `∀ v, blockCount = B` for a *fixed* `B`.
Drop it and the theorem is false in the direction that matters: at fixed `d`
and growing `n`, `B = n/d → ∞`, `2^B` is not `poly(n)`, and
`Condensate.lambdaMax_exp_lower` proves `Λ_max` really is exponential there.
So the sandwich upper half and `CAP.FALSE` are not in tension — they are
consistent *because* the reduction is confined to fixed `B`. The corpus's
"`B = 4`" is not a convenient special case; it is the hypothesis.

### And the seed reduction buys a constant, not a structure

`experiments/seed_sandwich_slack.py` computes `Ψ` exhaustively over all `2^16`
subsets at `n = 16, w = 2, d₀ = 4, B = 4`:

```text
    p = 97:   Lambda_max(8,2) = 8    condensate C(4,2) = 6    Psi(8) = 5
    p = 113:  Lambda_max(8,2) = 7    condensate      = 6      Psi(8) = 5
    p = 193:  Lambda_max(8,2) = 6    condensate      = 6      Psi(8) = 4
```

The picture the corpus works from is that the condensate is the structured bulk
and `Ψ` is the residual hard part, so passing to block-free sets should divide
`Λ_max` by roughly `C(B,t)`. It divides it by **≈ 1.6**. At `n = 16` the "gas"
is already comparable to the blocks, and stripping the blocks is a small
constant saving rather than a change of object.

The *sharp* form of the bound — `Σ_J Ψ(d, m−|J|d, w)`, which keeps the size
bookkeeping — is within a factor 3 of the truth at the peak. The crude
`2^B · Ψ_max` form, which is the one the target `Prop` uses, loses a factor 10
at `B = 4` and is what any future reduction will actually be graded against.
Worth knowing before someone spends effort proving `Ψ ≤ poly(n)` expecting the
constant to be benign.

### The corpus's exact formula is right

`MILE.SEED.SANDWICH` also gives the exact count,
`Λ_max(m) = max_z Σ_{block-free S, syn(S)=z} C(B − t(S), (m−|S|)/d₀)` with
`t(S)` the number of blocks `S` meets. The script verifies it as an **equality
at every `m`, every `w`, every prime tested**. That is the sharp statement, and
`2^B · Ψ` is what remains after throwing the `C(B − t(S), ·)` weights away —
which is exactly where the factor 10 goes.

*(Caveat, recorded because it looks like a stronger result than it is: at
`n = 16, w = 4` the same script finds `Ψ(s) = 1` for every seed size — the
syndrome map is injective on block-free sets outright. That is not evidence for
the seed conjecture. At `w = 4, p = 97` the syndrome space has `97⁴ ≈ 8.8×10⁷`
points against `2^16` subsets, so collisions are not forced by capacity at all.
Only the `w = 2` rows, where `97² = 9409 < 2^16`, are in the informative
regime.)*


---

## 17. Closing a gap bounds the route it was in, and the bound is one surviving block

`G-AVERAGING` read like an errand: `t`-block elimination was proved *given* a
rule picking `t` low-occupancy blocks, the rule was known to follow from "among
`B` numbers summing to `m`, some `t` sum to `≤ tm/B`", and the register said
"provable by double counting … not written". Write it and `MILE.TBLOCK` becomes
a theorem for every `t`.

It does. `sum_sum_powersetCard` is the double count, `exists_powersetCard_sum_le`
the extremal consequence, both about an arbitrary `Finset` with an arbitrary
`ℕ`-weight. Neither knows what a block is. `lambdaMax_le_tblock` follows.

**And then the family, once unconditional, can be asked what it is worth.** Two
answers, and I got the first one wrong before checking the second.

### The ceiling is one block, not the selection rule

Above the injectivity threshold `m > w`, the occupancy hypothesis
`t·m < (w+1)·B ≤ d·B = n` forces `t < B` — at least one block always survives
elimination — and that block contributes its full `2^d` of residue:

```text
        C(B,t)·2^{(B−t)d}  ≥  2^{d₀(w)}  >  2^w        (two_pow_le_tblock)
```

So no `t` proves better than `2^w`, ever. `poly(n)` would need `w = O(log n)`;
the open window has `w = 2γn`. **The obstruction is not the averaging step and
never was** — sharpening the selection rule cannot help, because one block
survives regardless.

Sharper still at the point that matters: if `2m ≥ n` then `t·m < n ≤ 2m` gives
`t ≤ 1` outright (`tblock_le_one_of_balanced`). At half agreement — the extremal
point under duality, where the milestone lives — **the `t`-family *is*
`IT.INJECTIVITY`.** Closing `G-AVERAGING` adds no strength exactly where
strength was wanted. The measurement confirms it: at `m = n/2` the best
admissible `t` is `1` or `0` at every `n` and `w` tested, and the `t`-block
column equals the injectivity column to the digit.

### The correction I had to make

My first reading of this was "`t`-block elimination is worthless — it loses to
`Λ_max ≤ C(n,m)`, one line of counting". That is true at small `w`, where `d₀`
is small and `B` is huge, and I had only swept that regime. The corpus reports
gains at `B = 4`, which is the *opposite* regime: `w` comparable to `n/B`, so
`d₀ ≈ n/4`. Checking there:

```text
    n = 4096, B = 4, w = 1023, m = 1024, t = 3
        t-block   2^1026        <-- t = 3 genuinely used
        C(n,m)    2^3317
        IT.INJ    2^3074
```

The corpus is right and the gain is real. What is also true is that the optimum
sits essentially *on* the `2^{d₀}` floor at every point tested, so the floor
theorem is tight, and `d₀ ≈ 2γn` at the milestone.

The lesson is narrow and worth stating plainly: **a negative result measured in
one regime is not a negative result.** I had a proved ceiling and a sweep that
agreed with it, and still drew a false conclusion, because the sweep and the
corpus's claim lived in disjoint parameter ranges. The ceiling theorem was the
thing that survived — it holds in both regimes and explains both.

### Two smaller things

`lambdaMax_le_tblock_compl` composes the bound with `Duality.lambdaMax_compl` in
four lines, running the elimination at `min(m, n−m)`; that is what having both
statements in one vocabulary is for. And `tblock_step_le` makes the `t`-trade-off
exact — raising `t` pays precisely while `B − t ≤ (t+1)·2^d` — which is what let
the optimum be computed rather than guessed.

---

## 18. The prize is a conjunction, and half of it was never attempted

`GrandListChallengeAnswer ρ m δ*` is

```text
    ListBoundHolds ρ m δ* ε*    ∧    ∀ δ > δ*, ¬ ListBoundHolds ρ m δ ε* .
```

Everything in this repository — the Johnson bound, the parameter cards, the
certified attack instances, all of `Domain/` — served the **first** conjunct or
the arithmetic behind it. Grepping for `¬ ListBoundHolds` returned exactly two
hits, both inside the *definition* in `Challenges.lean`. The second conjunct had
never been touched.

That is not because it is hard. It is because the campaign's mental model was
"prove a bound", and the second conjunct asks to *refute* one — a different
verb, on the same predicate, needing none of the machinery.

### The refutation is one line of Reed–Solomon

Fix `S ⊆ μ_n` with `|S| = n − d` and take

```text
        P_λ  =  λ · ∏_{x ∈ S} (X − x) ,        λ ∈ F .
```

Degree `n − d`, so `P_λ ∈ RS[F, μ_n, k]` once `n − d < k`. Vanishes on `S`, so
within relative distance `d/n` of the **zero word**. Distinct for distinct `λ`
because they differ at any point of `μ_n ∖ S`. So the list around `0` has `≥ |F|`
members, against a challenge budget of `ε*·|F| = 2^{-128}|F|`.

No counting argument, no ball-volume estimate, no near-capacity tower — and the
failure is by a factor `2^{128}`, not marginally. `n − d < k` with `d/n ≤ δ` is
`ρ + δ > 1`: the Singleton obstruction, which any coding theorist would name in
a second. It took four sessions of arithmetic machinery before anyone wrote it
down in Lean.

### What made it *formalizable* was `G-SMOOTH`

`ListBoundHolds` opens with `∃ Q₀, ∀ F, Q₀ ≤ |F| → …`, so a refutation must
produce fields of **unbounded** size. That is why `Cartography`'s certified
tower — the obvious candidate, and much deeper mathematics — cannot do it: it
lives at 𝔽₁₉₃, and no amount of tower depth makes `193 ≥ Q₀`.

The fix is to keep the *domain* fixed and grow the *field*: primes `p ≡ 1 mod
2^v`, the element of order `2^v` in `(ZMod p)ˣ`, and `Smooth (ZMod p)`. That
last step is `Bridge.isSmoothDomain`, closed two sessions ago as a tidiness gap
("without this the arithmetic layer and the definitions layer were formally
unrelated even where they visibly coincide"). It turned out to be the load-
bearing step of a result about the prize predicate. Housekeeping gaps are not
reliably distinguishable from structural ones in advance.

### The scoreboard changes shape

```text
    before:   δ*(ρ) ≥ 1 − √ρ        (theorem)
              δ*(ρ) ≤ ?             (nothing)

    after:    1 − √ρ  ≤  δ*(ρ)  ≤  1 − ρ        both theorems, same predicate
```

`answer_le_capacity` and `johnson_le_answer` state it directly about
`GrandListChallengeAnswer`: *any* answer to the prize lies in the bracket. And
the negative side is on standard axioms with **no `native_decide`**, unlike the
certified-instance layer it replaces for this purpose.

The ceiling is coarse — `1 − ρ` is Shannon capacity, and the corrected
conjecture puts `δ*` at list-decoding capacity `H_q^{-1}(1−ρ)`, strictly below.
But the shape of the remaining work has changed from "no ceiling exists" to
"the ceiling is off by the `Θ(1/log q)` that `Cartography` already measures",
and that is a target rather than a void.

---

## 19. The ceiling has an endpoint and a wall, and the wall is the quantifier

The obvious next move after `δ* ≤ 1 − ρ` was to sharpen it to the *list-decoding*
capacity `H_q^{-1}(1−ρ)`, which the corrected conjecture ([Crites–Stewart,
ePrint 2025/2046]) names and which `Proxigap.Cartography`'s certified tower
already measures at `Θ(1/log q)` below Shannon. Attempting it produced one
genuine sharpening and one hard no.

### The sharpening: the endpoint is not admissible either

At the capacity radius exactly, take the received word `x ↦ x^k`. For **every**
`k`-subset `T` of the domain, `X^k − σ_T` has degree `< k` (both terms are monic
of degree `k`) and agrees with `x^k` exactly on `T`. So

```text
        |Λ(RS_k, (n−k)/n, x^k)|  ≥  C(n, k) ,
```

and `WorstCase`'s packing bound at `m = k` gives `≤ C(n,k)` for every received
word, so `C(n,k)` is the exact worst case there. Hence `δ*(1/2) < 1/2` strictly.

The construction needed a family with the **domain large relative to the field**,
because `C(n,k)` knows nothing about `|F|`. Fermat numbers give it: every odd
prime factor of `2^{2^j}+1` is `≡ 1 mod 2^{j+1}`, so `minFac F_j` carries a
smooth domain of size `n = 2^{j+1}` while the field is at most `2^{n/2}+1`, and
`C(n,n/2) > 2^{n−j} > |F|`. The list beats the entire field, never mind
`2^{-128}|F|`.

### The wall: `δ*` is field-independent and `H_q^{-1}(1−ρ)` is not

`ListBoundHolds` reads `∃ Q₀, ∀ F, Q₀ ≤ |F| → …`. So `δ*` is **one rational**
that must work for arbitrarily large fields. But `H_q^{-1}(1−ρ) → 1−ρ` as
`q → ∞`; the whole gap is `Θ(1/log q)`. **A field-dependent radius cannot bound
a field-independent constant.**

Both mechanisms available hit it identically:

```text
   counting / covering   avg list ≈ q^{n(ρ + H_q(δ) − 1)}
                         refutes at δ = 1−ρ−θ only if θ·log₂ q < H₂(δ)
                         ⟹ q is BOUNDED in terms of θ

   Cartography towers    lists 2^{Θ(n)} at gap Θ(1/n)
                         at fixed gap θ the depth is n ≈ 1/θ, so the list is a
                         CONSTANT — and loses to ε*·|F| once |F| is large
```

The second line also explains, in one sentence, why the certified tower over
𝔽₁₉₃ was never going to refute the predicate: not because 193 is small, but
because a fixed gap forces a fixed depth forces a fixed list.

So a refutation at any fixed `δ < 1 − ρ` needs **super-constant lists at a fixed
radius strictly below capacity over unboundedly large fields** — which is
verbatim the negation of the challenge's positive half. Sharpening the ceiling
past the endpoint is not a step toward the prize. It *is* the prize.

### A correction to the repository's own framing

`Proxigap.Bracket` and `Proxigap.Cartography` both describe the tower as
witnessing `δ*(ρ) ≤ capacity(ρ) − Θ(1/log|𝔽|)`, and `Bracket`'s docstring
presents that as one side of a bracket on the open `δ*`. Against the repo's own
`Challenges.lean` definition it is not: `δ*` there is a single rational and the
envelope degenerates to `δ* ≤ 1 − ρ` as the field grows. The `Θ(1/log|𝔽|)`
statement is true and interesting about a per-field quantity; it is not a bound
on the prize's `δ*`. Worth stating plainly, because the two readings differ by
exactly the amount everyone cares about.

### The methodological point

Three sessions running, the useful move has been to take the formal statement
literally and see what its quantifiers actually permit. `G-SMOOTH` looked like
housekeeping and was load-bearing; `G-AVERAGING` looked like an errand and
retired a route; here the `∀ F` prefix — a detail of how the prize was
formalized — turns out to determine what can be proved about `δ*` at all. The
formal statement is not a transcription of the informal one, and the differences
are where the content is.

---

## 20. Two halves of an intuition, made into theorems

Asked what `δ*` actually is, I gave two structural claims. Both turned out to be
Lean-shaped, and formalizing them changed how much I believe each.

### (a) The prize predicate asks for a maximum, and may not have one

`ListBoundHolds` is **antitone** in the radius (`listBoundHolds_antitone`, from
`listSize_mono`), so the admissible set `A = {δ | ListBoundHolds ρ m δ ε*}` is a
down-set of `ℚ`, and `GrandListChallengeAnswer ρ m δ*` says exactly that `δ*` is
its **maximum**. A down-set of `ℚ` need not have one.

`not_grandListChallengeAnswer_of_not_attained` makes the consequence exact: if
every radius strictly below `c` is admissible and `c` is not, then **no `δ*`
answers the challenge** — below `c` the second clause fails (pick a rational in
between), at or above `c` the first fails by antitonicity.

At rate `1/2` the second hypothesis is already discharged unconditionally by
`not_listBoundHolds_at_half_capacity`. So `no_answer_of_admissible_below_capacity`
reads: *if smooth-domain RS is list-decodable at every radius strictly below
Shannon capacity, the prize has no answer at all.* The substantive guess is
isolated as the single remaining hypothesis; everything else is proved.

This is a defect in the boxed statement, not in the mathematics. The honest
target is `sup A`, and the prize asks for `max A`.

### (b) `Cartography`'s certified tower is the condensate

The tower's rows are `(s, n = 2s, ρ = (s−2)/(2s), δ = 1/2, gap = 1/s,
list = C(s/2, s/4))`. Translating into this directory's vocabulary:

```text
    m = (1−δ)n = s ,   k = ρn = s − 2 ,   w = m − k = 2 ,
    d₀(2) = 4 ,        B = n/4 = s/2 ,    t = m/d₀ = s/4 ,
    condensate C(B,t) = C(s/2, s/4)          ← the tower's list column, exactly
```

and `cartography_tower_is_condensate` proves `C(2a,a) ≤ Λ_max(4a,2)` on any
domain with `n = 8a`, which is `Condensate.choose_le_lambdaMax` at `d = 4`,
`w = 2`, `t = a`. The four certified rows `2, 6, 70, 12870` are
`C(2,1), C(4,2), C(8,4), C(16,8)`.

**The tower is certified at the single field 𝔽₁₉₃ by `native_decide`; the same
numbers are a theorem about every smooth domain over every field, on standard
axioms.** The field plays no role and the certification is not carrying the
weight. The mechanism is block unions — nothing else.

### Why that matters for the guess

The repository has two apparently independent near-capacity lower-bound
mechanisms: the condensate (`CAP.FALSE`) and the certified tower. They are one
mechanism. So *every* lower bound anyone here has exhibited has the same law,

```text
        log₂(list)  =  Θ(1/γ) ,        γ = 1 − ρ − δ ,
```

which is a **constant at fixed `γ`** and superpolynomial only as `γ → 0`. That
is exactly the shape under which `A ⊇ [0, 1−ρ)` and `sup A = 1 − ρ`, and it also
reproduces the `Θ(1/log q)` per-field envelope of `Bracket`/`Cartography`, since
the budget `ε*·|F|` is beaten precisely when `2^{1/γ} > 2^{−128}q`.

The convergence raised my confidence in `sup A = 1 − ρ`. What holds it below
certainty is `G-DICT`: every measurement supporting "blocks are the only
mechanism" is about `Λ_max`, which is a **strict** lower bound on `max_f |Λ|`
(7 vs 4 at `n = 16`). The general-`f` family has never been swept, and it is the
only place a different mechanism can hide.

---

## 21. Two theorems proved for unrelated reasons halve an exponent

The directory was built to compose. This is the clearest instance so far, and it
improves the standing best bound on the challenge quantity by more than a factor
two in the exponent — with no new mathematics at all.

`WorstCase.listSize_mul_choose_le` is **metric**: two distinct degree-`<k`
polynomials agree on `< k` points, so the `k`-subsets inside distinct agreement
sets are disjoint families, giving `|Λ|·C(m,k) ≤ C(n,k)`.
`Duality.lambdaMax_compl` is **algebraic**: `p_r(μ_n) = 0` for `1 ≤ r < n`, so
complementation negates syndromes and `Λ_max(m,w) = Λ_max(n−m,w)`. Nothing in
either proof mentions the other.

Packing is sharper when the agreement set is small. Complementation makes it
small. So run the packing argument at `n − m` instead of `m`:

```text
    direct         Λ_max(m,w) · C(m, k)   ≤ C(n, k)      k  = m − w
    complementary  Λ_max(m,w) · C(n−m, k') ≤ C(n, k')    k' = n − m − w
```

Both are now theorems (`lambdaMax_mul_choose_le'`,
`lambdaMax_mul_choose_le_compl`). Measured at `n = 4096, ρ = 1/2`
(`experiments/dual_packing_gain.py`):

```text
    δ = 0.30   direct 2^1621   complementary 2^793    gain 828 bits
    δ = 0.34          2^1936                 2^1397        539
    δ = 0.40          2^2499                 2^2282        217
    δ = 0.48          2^3598                 2^3589          9
    δ = 0.50   equal — the self-dual point
```

**The gain is largest exactly at the Johnson edge** — the bottom of the open
window, where the bound matters most — and vanishes at capacity, where `m` is
already self-dual. The earlier session scoreboard quoted `2^506` as the best
proved bound at `n = 1024, δ = 0.35`; the correct figure is now about `2^390`.

### One lemma the composition needed

`WorstCase.lambdaMax_mul_choose_le` bounded the fibre over a syndrome *realised*
by some `M₀`, not `Λ_max`. `lambdaMax_mul_choose_le'` closes that: the worst
fibre is either empty (so `Λ_max = 0`, done) or realised by any of its members.
Three lines, and it is what let the bound be composed with anything at all —
a statement about "the fibre over `E_w(M₀)`" does not chain, a statement about
`Λ_max` does.

### The general shape

Every upper bound in this directory is proved *at* a parameter point. Duality is
a free symmetry of that parameter space. So **every** upper bound here has a
complementary form, and one should always be evaluated at `min(m, n−m)`. This
was already done for `t`-block elimination (`lambdaMax_le_tblock_compl`) and is
now done for packing; `IT.INJECTIVITY` and the seed sandwich are the remaining
candidates. That is a cheap, mechanical sweep over the whole directory, and it
costs nothing but the composition.

---

## 22. The duality sweep, completed — and it has a dichotomy

Every upper bound in this directory is proved *at a parameter point*, and
`lambdaMax_compl` is a free symmetry of that parameter space. Sweeping it across
the directory (`DualSweep.lean`) took one rewrite per bound and turned up a
clean rule.

**A bound gains from duality exactly when it is not already symmetric under
`m ↦ n − m`.** Three of the directory's bounds are symmetric, and provably so —
all three by `Nat.choose_symm`:

```text
    Λ_max ≤ C(n,m)                     dual C(n, n−m) = C(n,m)      no gain
    C(n,m) ≤ Λ_max·|F|^w               same identity                 no gain
    C(B,t) ≤ Λ_max(t·d,w)              dual C(B,B−t) at (B−t)d       no gain
```

`choose_self_dual` and `condensate_self_dual` check them. This is *why* packing
gained and counting did not: the counting bound is a binomial coefficient in
`m`; the packing bound is a **ratio** of two, and a ratio of symmetric things
need not be symmetric. That is the whole content of the dichotomy, and it is
worth knowing before dualising anything else.

### The one worth naming

`lambdaMax_le_one_of_min_le`:

```text
        min(m, n − m) ≤ w        ⟹        Λ_max(m, w) ≤ 1 .
```

**Syndrome fibres are singletons at both ends of the range.** `IT.INJECTIVITY`'s
core fact — `E_w` separates sets of size `≤ w` — was only ever stated at the
bottom end, in this corpus and in the notes it came from. The top end is the
same theorem read through complementation and costs one rewrite. It had been sitting
there since `Duality.lean` was written and nobody, including me, had looked.

### The rest of the sweep

* **`IT.INJECTIVITY`** (`lambdaMax_le_injectivity_compl`): the *value* `B·2^{(B−1)d}`
  does not depend on `m` at all — only the occupancy hypothesis does. So duality
  does not improve the bound, it **opens a second window** for it, at high
  agreement, where it previously said nothing. Gains of this shape are invisible
  if you only look at the right-hand side.
* **The seed sandwich** (`lambdaMax_le_seedMaxOn_compl`): the complement lands in
  the residue class `s ≡ −m (mod d)`, a *different* class unless `2m ≡ 0`. So it
  is a genuinely different bound — and, unlike packing, **neither form
  dominates**. Measured at `n = 16, w = 2`: at `p = 97, 193` the dual wins at
  `m ∈ {3,7,11,15}` (`64` against `80`) and loses at `m ∈ {1,5,9,13}`; at
  `p = 113` and at `w = 4` they tie. A genuine `min`, which is a less tidy
  outcome than packing's and worth recording as such.

### The methodological residue

Three different kinds of gain came out of one symmetry: a better *value*
(packing), a wider *hypothesis* (injectivity), and an incomparable *alternative*
(sandwich). Only the first is what one expects from "apply the symmetry", and
the second is the one that would be missed by inspection, since the bound's
statement does not change at all.

---

## 23. Read the paper, not the rendering

Asked whether the prize's authors knew about the attainment problem, I opened
`2026-680.pdf` — which has been sitting in the repo root all along — instead of
reasoning from `Challenges.lean`. The answer is more interesting than either
"yes" or "no", and it cost me a published claim.

### They flagged existence, for the right reason, and it isn't my issue

Page 5, verbatim:

> determine the largest `δ*_C ∈ [0,1]` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`,
> **assuming `|F|` is sufficiently large so that such a `δ*_C` exists**

They anticipated non-existence explicitly. Their reason is the **bottom** end:
if `|F| < 2^128` then `ε*·|F| < 1`, so no radius admits any list at all and
`δ*_C` does not exist. That is a different phenomenon from the half-open set I
found at the top.

### And the top-end problem is ours, not theirs

The subscript in `δ*_C` is not decoration:

> Ideally we could determine this `δ*_C` for **every** Reed–Solomon code
> `RS[F,L,k]`, namely, for every choice of `F`, `L`, and `k`. However, we are
> mostly interested in … `k ≤ 2^40`, and **`|F| < 2^256`**.

**The paper's quantity is per-code and its regime is bounded.**
`Challenges.ListBoundHolds` renders it as `∃ Q₀, ∀ F, Q₀ ≤ |F| → ∀ L, …` — one
rational, all large fields. For a *fixed* code the list size is a step function
with jumps only at multiples of `1/n`, so "the largest `δ`" has an obvious grid
reading and exists. Taking `|F| → ∞` smears the grid away and opens the set at
the top. **The non-attainment is an artifact of the transcription.**

### The claim I got wrong

I wrote, in `G-NEGATIVE`, `Capacity.lean` and the ledger, that
`Proxigap.Bracket` and `Proxigap.Cartography` were mis-framing the tower as
bounding `δ*`, because `δ* ≤ capacity − Θ(1/log|𝔽|)` is field-dependent and
`δ*` is not. **That was aimed at the wrong target.** The paper's `δ*_C` *is*
field-dependent, so `Bracket` and `Cartography` bound exactly the right object
and the `Θ(1/log|𝔽|)` envelope is correct. `Challenges.lean` is the outlier.
All three files now say so.

### What it changes downstream

*The results get simpler, not weaker.* Per code, the endpoint refutation needs
no number theory at all: any smooth-domain RS code with `C(n,k) > ε*·|F|` has
`δ*_C < 1 − ρ`, and at rate `1/2` with `|F| < 2^256` that holds for every
`n ≳ 135`. The Fermat family existed only to manufacture unboundedly large
fields, which is a demand the transcription makes and the paper does not.
`card_le_listSize_interleave_zero` and `choose_le_listSize_interleave_capacity`
are already per-code statements; only the packaging was universal.

*And the third divergence is the one to watch.* The rendering's `∀ L` lets an
adversary pick `n ≈ |F|` after seeing `F`. That decoupling drove several of this
session's conclusions — the "field-free bound versus field-scaled target"
framing, and the claim that sharpening past the endpoint is equivalent to
solving the prize. Those arguments are sound *about the rendering*. Whether they
survive the per-code reading is now an open question, and the honest status of
`G-NEGATIVE`'s sharpest conclusions is "proved about `ListBoundHolds`, not yet
checked against `δ*_C`".

### The lesson, which is not subtle

The source document was in the repository for the entire session. Four rounds of
theorems were proved against a transcription of it, and one published criticism
pointed at the wrong file, because I read the Lean and inferred the paper.
Formalizations are evidence about the formalizer.

---

## 24. The prize's resolution requirement is unsatisfiable, per code, for a boring reason

`PerCode.lean` states the challenge the way [ABF26] does — one code `RS[F,L,k]`,
one interleaving, `ListBoundHoldsFor` and `IsDeltaStar` — and re-derives against
it. The headline is `no_isDeltaStar`:

> **For every code and every `δ* ≥ 0`, the paper's resolution requirement fails.**

The reason is arithmetic, not mathematics. `relDist` takes values in `{i/n}`, so
`listSize` depends on `δ` only through which interval `[j/n, (j+1)/n)` it lies
in (`listSize_eq_of_grid`). The admissible set is a union of such intervals and
has no maximum in `ℚ`: propose any `δ*`, and a slightly larger `δ` in the same
interval has the *identical* list, violating "for all `δ > δ*_C` we have
`|Λ| > ε*·|F|`".

That lemma is the first real use of `Proxigap.Hamming` — `relDist f c =
hammingDist f c / n` is exactly what makes "the list only sees the grid"
provable in three lines. A dedup found by a loogle query two turns ago turned
out to be load-bearing.

### Correcting myself again, one notch

Last turn I said the non-attainment was *an artifact of the rendering* because
per code the list is a step function with an obvious grid reading. The grid
reading part is right; the "artifact" part was too strong. **The literal
`max`-over-`ℚ` statement fails in both readings.** What differs is whether a
repair exists:

* per code there is *one* grid `{j/n}`, and restricting `δ` to it makes the
  requirement satisfiable — `IsDeltaStarGrid`, with `exists_isDeltaStarGrid`
  proving an answer exists as soon as `δ = 0` is admissible and some radius is
  not, which is precisely the paper's own side condition;
* in the rendering `δ` must serve every smooth `L` at once and the grids
  `{j/2^v}` are dense in `[0,1]`, so there is no grid to restrict to and no
  repair of this kind.

That is the sharp statement, it is machine-checked, and it is the third time
this session that being more careful about a claim made it *more* interesting
rather than less.

### The number theory was load imposed by the transcription

`not_listBoundHoldsFor_above` and `not_listBoundHoldsFor_at_capacity` follow
directly from the witnesses already in `Capacity.lean` — no primes, no Fermat
numbers, no `exists_large_prime_smooth`. That whole construction existed to
manufacture unboundedly large fields, which `∃ Q₀, ∀ F` demands and the paper
does not. At rate `1/2` in the paper's stated regime (`|F| < 2^256`) the
capacity-radius refutation applies to every domain with `n ≳ 135`, because
`C(n, n/2) ≥ 2^n/(n+1)` beats `ε*·|F| < 2^128`.

Worth stating plainly: **a chunk of this session's hardest Lean was work created
by a mis-transcription, not by the problem.**

---

## 25. The mismatch that looked like the obstruction is the criterion

Closing the two items `G-TRANSCRIPTION` left open produced the cleanest
statement in the directory and killed two of my own conclusions.

### Packing works for interleaved codes with no loss

Two distinct codewords of `C^{≡m}` differ in some slot, and agreement of the
tuples implies agreement in every slot — so the interleaved agreement sets sit
inside the base ones and still meet in `< k` points. The packing proof therefore
goes through verbatim: `listSize_mul_choose_le_interleave`, **no `m`-th power**,
unlike the generic `Interleaving.interleave_listBound` route which costs `L^m`.
Refactoring `listSize_mul_choose_le` through an abstract agreement hypothesis
(`listSize_mul_choose_le_of_agreement`) made both instances one proof.

### And then the capacity radius is decided outright

```text
    capacity_admissible_iff :   δ = (n−k)/n admissible   ⟺   C(n,k) ≤ ε*·|F|
```

An **iff**, because the two sides meet: `choose_le_listSize_interleave_capacity`
says the list there is at least `C(n,k)`, packing says at most, so it *is*
`C(n,k)`. `isDeltaStarGrid_capacity_iff` lifts it to the answer: `n − k ≤ j*`
iff the same inequality. And `listBoundHoldsFor_at_capacity_of_le` is the first
admissibility result in this directory that is not below Johnson.

### Two of my conclusions do not survive

I argued, twice and at length, that

1. *every proved upper bound is field-free while the target is field-scaled, and
   that mismatch is why the bounds are stuck*, and
2. *sharpening the ceiling past the endpoint is equivalent to solving the prize.*

**Per code, (1) is false and (2) is vacuous.** The field-free-versus-field-scaled
comparison is not an obstruction — it is exactly the quantity that decides the
capacity radius. And there is no sharpening to do at the endpoint, because one
explicit inequality settles it.

Both were sound *about `ListBoundHolds`*. Both were artifacts of divergence (3):
the rendering's `∀ L` lets `n` grow with `|F|`, so no single comparison between a
field-free bound and a field-scaled budget ever settles anything — you can always
push `n` up. Fix the quantifier and the same two quantities become a decision
procedure.

### What this says about the session

Three conclusions I stated with confidence have now been overturned or narrowed,
and every one of them by the same root cause: reasoning about the prize through
a transcription instead of the source. The theorems were never wrong — the
witnesses, the bracket, the tower identification are all per-code statements that
were merely packaged universally, and they survive intact. What was wrong was
every claim of the form *"and therefore the problem is like this"*.

---

## 26. The first complete answer, and it is a small one

Asked where the full proof stands, I went looking for what the pieces already
compose to — and they compose to a resolution.

```text
    isDeltaStarGrid_eq_capacity :
        C(n,k) ≤ ε*·|F|      ⟹      δ*_C = (n − k)/n = 1 − ρ
```

Both halves of the paper's own requirement, discharged at one code: admissible at
the capacity radius by packing, refuted at every larger grid radius by the
Singleton family at `d = n−k+1`. Ten lines, and neither ingredient was new — the
positive half is `listBoundHoldsFor_at_capacity_of_le` (§25), the negative half
is `not_listBoundHoldsFor_above`, and nobody had put them next to each other.

**The lesson is about auditing, not about mathematics.** `capacity_admissible_iff`
was stated as a *criterion* — "the answer reaches capacity iff …" — and phrased
that way it reads as partial information. It is not: paired with the refutation
above capacity it pins the answer exactly. A directory accumulates results
faster than it accumulates compositions of them, and the compositions are where
the headline statements are.

### What it is worth, honestly

At rate `1/2` in the paper's regime the hypothesis holds for `n ≤ 130`, so for a
smooth domain `n ≤ 128`; it fails from `n = 256`. Deployed parameters have
`n ≤ 2^30`. So the resolved family is far below the interesting one, and the
content is a shape statement: **for small domains the Singleton bound is the
entire answer.** No Johnson, no list-decoding capacity, no `Θ(1/log q)` — those
phenomena need `C(n,k)` to exceed the budget, which is to say they need the
domain to be large compared with `log|F|`.

That also locates the prize precisely. The window `(1−√ρ, 1−ρ)` is empty for
`n ≤ 128` and opens at `n = 256`, exactly where packing stops certifying and
`G-WORSTCASE` starts. The open problem is not "somewhere above Johnson"; it is
`max_f |Λ|` for `n ≥ 256`, and the first unresolved code is explicit.

---

## 27. The MCA side, and what "we've already done lots of work" actually means

Two things came out of opening the second grand challenge. One is the theorems;
the other is a correction to how I had been describing the repository.

### The counting cap was sitting there the whole time

For a fixed set `S`, the map `γ ↦ f₁|_S + γ·f₂|_S` is **affine**. So the
challenges at which the line lands in `C|_S` form an affine subspace of a
one-dimensional space: empty, a point, or everything. And "everything" means
`f₁|_S` and `f₂|_S` are both in `C|_S`, which is `PairAgreesOn` — precisely the
condition that disqualifies `S` as a witness. Therefore **each witness set
carries at most one bad challenge**, and

```text
        ε_mca(C, δ)  ≤  #{S : |S| ≥ (1−δ)n} / |F|
```

for every linear code, every line, every radius. No minimum distance, no Johnson
radius, no list bound. It is the exact MCA analogue of the packing bound — a
field-free count over `|F|` — and paired with ABF Lemma 4.16 it sandwiches
`ε_mca` between two combinatorial counts.

That this had no formalization is not an accident of effort. The corpus's MCA
work is all *lower* bounds (attacks); the upper-bound side went through
`LineDecoding.LineKernel`, an unproved per-line hypothesis. The cap is weaker
than the kernel but unconditional, and nobody had written down the weak version.

### The attack, and where it stops — stated so the boundary is a theorem

The spike line `(x^k, 1_{x₀})` is bad at `−σ_T(x₀)` for **every** `k`-subset `T`
of `L ∖ {x₀}`, because a codeword that looks like a spike on a `(k+1)`-set would
vanish at `k` points while being nonzero. So the attack's strength is exactly the
size of the subset-product image `{∏_{x∈T}(x₀ − x)}`.

I stated the attack against the whole image rather than against the sub-family I
could count, which turns the limitation into a single named quantity instead of a
paragraph of prose. What is free is the *one-element orbit*: fix `k−1` points and
vary the last, giving `n − k`. Everything past that is a sum–product bound for
`{x₀ − y : y ∈ μ_n}`.

Practical consequence, sharp: for `|F| < 2^128` the budget `ε*·|F|` is below `1`,
so one bad challenge is one too many and **every deployed STARK field fails at
this radius outright**. That is the paper's own "assuming `|F|` is sufficiently
large", proved on the MCA side.

### The correction: "the remaining route" is not untouched work

I had described the remaining route as needing Weil/Deligne, as though that were
one missing brick. Looking across the repository, the same brick is missing in
**five** places, and in each one the surrounding structure is fully proved:

| module | structure proved | the input, and how it is carried |
|---|---|---|
| `InteriorBound` | all of it | Weil, as a **named hypothesis** |
| `TowerInduction` | all of it | the per-level step lemma, as a **hypothesis** |
| `LineDecoding` | the whole MCA reduction | `LineKernel`, as a **hypothesis** |
| `NormPerRung` | — | two theorems as `proof_wanted` **statements only** |
| `KKH` / `Cartography` | the attack template | subgroup facts by **`native_decide` at 𝔽₁₉₃** |
| `Domain/Weyl` | the bridge | the Weyl-sum bound: **socket, empty** |

So the honest description is not "one thing left to do". It is: **the repository
is a large, carefully assembled set of reductions, and every one of them
terminates in the same kind of missing input — a uniform-in-`p` analytic
estimate.** `Domain/MCA.lean` adds a seventh instance of the pattern, with the
input this time being sum–product rather than Weil.

That is a real result about the programme, and it is more useful than any
individual bound: it says the marginal value of another reduction is low, and
that the binding constraint is a class of inputs mathlib does not have. The one
counterexample to the pattern is `Domain/PerCode.lean`, where the capacity
dichotomy needed *no* analytic input at all — because fixing the quantifier
turned a comparison that could never settle into one that settles outright.

---

## 28. The quantifier-fixing route, swept — and it is now exhausted

Asked to find more cheap wins of the `PerCode` kind, I swept the repository for
the pattern instead of guessing at it. The result is worth recording because it
is negative in a useful way.

### The sweep

The `PerCode` win came from one specific over-generality: the `∃ Q₀, ∀ F,
Q₀ ≤ |F| →` prefix, which lets the adversary grow the domain with the field so
that no comparison between a field-free bound and a field-scaled budget ever
settles. Grepping for it returns **exactly two occurrences in the repository**,
both in `Challenges.lean`: `ListBoundHolds` and `MCABoundHolds`. `PerCode.lean`
fixed the first. `Domain/MCA.lean` §8–9 now fixes the second. **That pattern is
used up.**

### What the second one bought

More than I expected, and for less work. Per code, at `δ = 0` the only witness
set is the whole domain, so the counting cap of §1 reads `ε_mca ≤ 1/|F|`. And the
matching lower bound is trivial once looked at: take the line through the origin
in the direction of *any* non-codeword `w`. At `γ = 0` the line **is** the zero
codeword, so it agrees with `C` everywhere, while the pair `(0, w)` cannot be
explained. One bad challenge, always. So

```text
        ε_mca(C, 0)  =  1/|F|        exactly, for every proper linear code.
```

With monotonicity in `δ` that decides the entire range at once: **below `2^128`
no radius is admissible at all.** That is the paper's caveat "assuming `|F|` is
sufficiently large so that such a `δ*_C` exists" with the threshold named, and it
subsumes the spike ceiling of §6, which needed `δ ≥ 1 − (k+1)/n` to say anything.

Cheaper than `capacity_admissible_iff`, too: no packing bound, no capacity word,
one comparison between a field-free `1` and a field-scaled budget.

### The other quantifier defects are bookkeeping, not unlocks

Three remain, and none of them is a `PerCode`-style win:

* `Targets.CondensateExact` quantifies over a family of fields with no
  large-`p` condition, and `G-STRIP` measured it **false** at aligned points over
  `𝔽₉₇`. Fixing the quantifier makes a false `Prop` true; it does not decide
  anything that was previously undecidable.
* `Targets.PolySeedMultiplicity` takes the literal single-size reading of `Ψ`
  where the argument gives a residue class. `G-SANDWICH` already found this and
  introduced `PolySeedMax`; the defective `Prop` is kept and documented.
* `ListBoundHolds`'s `∀ L` — divergence (3) of `G-TRANSCRIPTION` — is the *same*
  defect as the `∃ Q₀` one, and was analysed with it.

So the honest report is: the route existed twice, both instances are now taken,
and what is left is the analytic-input wall of insight #26. The lesson to carry
is the diagnostic rather than the trick — **when a bound and a target are
measured in different units (field-free count vs field-scaled budget), check
whether a quantifier is letting the adversary move the exchange rate.** That is
what both wins were, and it is worth checking first because it costs nothing.

---

## 29. Re-reading the source: what checks out, what was over-claimed, and one real target

Extracted 2026-680.pdf again (hand-rolled zlib/regex extractor — `pypdf` is still
broken in this container) and read it against the repository rather than against
my memory of it. Also `etr058.pdf`, which turns out to be **Cassuto–Bruck, *A
Combinatorial Bound on the List Size*** — a Johnson-type worst-case list-size
bound, i.e. the same family as `WorstCase`'s packing bound; worth knowing it is
sitting in the repo root. Ben-Sasson et al. [BCIKS20] checked against its ePrint
abstract: proximity gaps up to the Johnson/Guruswami–Sudan bound over fields of
size polynomial in the dimension, and error `n/q` below unique decoding —
`ProximityGap.lean`'s scope note is accurate.

### Definitions: the repository is faithful

All exact, no drift:

| repo | source |
|---|---|
| `Code.IsSmoothDomain` | Definition 2.12 — "a multiplicative **coset** of a subgroup `H ⊆ F*` whose order is a power of two". The intro's looser "multiplicative subgroup" is prose; the repo follows the definition. |
| `Agreement.mcaBadFrac` / `MCAErrorLE` | Definition 4.3, term for term |
| `Code.interleave` | Definition 2.9 (alphabet `Σ^m`, block length `n`) |
| `Code.listSize` | Definition 2.8 |
| `Challenges.ListBoundHolds` budget `ε*·\|F\|`; `MCABoundHolds` budget `ε*` | the paper's own asymmetry — Lemma 6.8 gives protocol error `ε_mca(C,δ) + \|Λ(C^{≡2},δ)\|/\|F\|` |

One scope note: Definition 4.3 is for `F`-additive `C ⊆ (F^s)^n`; the repo
formalizes `s = 1`, which is `F`-linear and is the right case for `RS[F,L,k]`.

### A naming error of mine

The paper defines **capacity := `δ_min(C) = (n−k+1)/n`**, explicitly: "we will
refer to `δ_min(C)` as the capacity of `C`". I have been calling `(n−k)/n = 1−ρ`
the "capacity radius" throughout `PerCode` and `Capacity`. It is `δ_min − 1/n`.
The theorems are unaffected — and the right description is sharper anyway:
`(n−k)/n` is the **largest radius at which any list bound is conceivable**, since
the Singleton family puts `\|F\|` codewords in the ball at `δ_min`. So
`isDeltaStarGrid_eq_capacity` should be read as *`δ*_C attains its maximum
possible value*, not *`δ*_C` reaches capacity*.

### Two cross-checks that passed

* **`choose_le_listSize_interleave_capacity` is Corollary C.6 at `m = 1`.**
  The paper's Appendix C, with `s = n`, `r = k`, `m = 1`, gives
  `\|Λ(C, δ_min − 1/n)\| ≥ C(n,k)` — literally the lower bound I proved, derived
  there from [KKH26]. Independent confirmation of the harder half of
  `capacity_admissible_iff`.
* **Theorem 3.9 ([ST20] generalized Singleton) is exactly tight at that
  configuration.** `\|Λ(C,δ)\| ≤ ℓ ⟹ \|C\| ≤ \|F\|^{n−⌊(ℓ+1)/ℓ·δn⌋}`; at
  `δ = (n−k)/n` and `ℓ = C(n,k)` it reads `\|F\|^k ≤ \|F\|^k`. So the equality
  `\|Λ\| = C(n,k)` sits exactly on the ST20 bound rather than violating it.

### Three over-claims in yesterday's MCA module, now corrected

1. **`ε_mca(C,0) = 1/\|F\|` is Table 1's first row, marked "trivial".** I wrote it
   up as "the MCA counterpart of `capacity_admissible_iff`, at a fraction of the
   cost". The Lean is new; the mathematics is the paper's trivial entry.
2. **The counting cap is weak.** `#{S : \|S\| ≥ (1−δ)n} ≈ 2^{H(δ)n}`, so it is
   non-vacuous only when `H(δ)·n < log₂\|F\| ≤ 256`. Table 1 gives `O(n)/\|F\|`
   below `δ_min/2` and `n·poly(1/η)/\|F\|` near Johnson. Its only tight point is
   `δ = 0`. It is a cap on any attack, not a competitive bound.
3. **The spike attack is Lemma 4.16 done worse — and Lemma 4.16 was already in
   the repository** as `Agreement.mcaError_ge_of_linear`. The paper's proof uses
   a *multi-point* spike `f₂ = 1_D` with **freely chosen** bad challenges `γ_x`,
   one per point of `D`, giving `⌊δn⌋/\|F\|` at every `δ < δ_min` against my
   `n − k` at one radius. Added `not_mcaBoundHoldsFor_of_minDist` so the module
   points at the better bound.

   The instructive part is *why* mine is weaker. Lemma 4.16 chooses the bad
   challenges; my construction reads them off a subset-**product** image. And
   [ABF26] Lemma C.1 — the KKH template, already in `KKH.lean` — uses subset
   **sums**, where `r`-subset sums of an `s`-set have the classical lower bound
   `≥ min(p, r(s−r)+1)` (Erdős–Heilbronn / Dias da Silva–Hamidoune). **Products
   are sum–product territory; sums are a solved classical problem.** I picked the
   hard side of a choice the paper had already made correctly.

### The real target the re-reading turned up

**Corollary C.7.** For smooth `L` with `n = m·s`, `s` even, `1 ≤ r < s`,
`(r−2)m < k ≤ rm`:

```text
        |Λ(C, δ_min(C) − (rm−k+1)/n)|  ≥  C(s/2, r/2) .
```

`log₂(list) ≈ s/2` while the gap below `δ_min` is `≈ 2m/n = 2/s`, so
`gap ≈ 2/log₂(list)`. To beat `ε*·|F|` with `|F| < 2^256` needs `list > 2^128`,
i.e. `s > 256`, giving

```text
        δ*_C  ≤  δ_min(C) − ~1/128
```

— a **concrete per-code ceiling strictly inside the Johnson–capacity window**,
which is exactly what `G-WORSTCASE` says is missing and far stronger than
`isDeltaStarGrid_lt_capacity`'s one grid step. `Cartography.lean` already has
C.7, but only as `native_decide` instances at 𝔽₁₉₃. **Stating Corollary C.7 as a
general theorem and deriving the per-code ceiling from it is the highest-value
Lean target now visible**, and unlike the Weil wall it needs no analytic input —
the family is explicit and the count is a binomial coefficient.

---

## 30. Formalizing KKH: the general lemma is easy, and the corollary is empty

`Proxigap/Domain/Tower.lean` proves [ABF26] Lemma C.5 in general and derives the
per-code ceiling. Two things came out of it that I did not expect.

### The `(G,r,q)`-useful condition should be stated where it bites

Definition C.3 says a family is useful if its members share their first `q`
elementary symmetric functions. Formalizing *that* means Newton/Vieta
bookkeeping. But the proof only ever uses the consequence — that
`σ_S` agrees with a common head `P` down to degree `r−q−1`. Stating the
hypothesis as

```text
        deg(P − σ_S)  ≤  e
```

removes the symmetric-function layer entirely and separates the two moving
parts: **`e` decides whether `u_S` is a codeword; `r` decides the radius.** The
whole lemma is then two facts — a degree cancellation *before* the substitution
`Y = x^m`, and `f(x) = u_S(x) ⟺ σ_S(x^m) = 0 ⟺ x^m ∈ S`.

The smooth instantiation was also free once looked at properly: **the fibres of
`x ↦ x^m` on `μ_n` are exactly the blocks `g^j·μ_m`** already in `Basic.lean`
(`Smooth.filter_pow_eq_block`). The block machinery built for the seed/gas
arguments turned out to be the fibre machinery for KKH.

### Corollary C.6 is worth nothing at the prize rates

This is the part I would have got wrong without measuring. The gain over
`PerCode.isDeltaStarGrid_lt_capacity` is `m·r − k` grid steps. With `q = 0` the
constraint `(r−1)·m < k` caps `r` at `⌈k/m⌉`. And at a prize rate with `n = 2^v`,
**both `k = ρn` and `m` are powers of two, so `m ∣ k`**, forcing `r = k/m` and

```text
        m·r − k  =  0 .
```

So C.6 — which reads like a strict improvement on the Singleton bound, and which
is what I would naturally have formalized and stopped at — is *exactly* the
Singleton bound on the parameters the prize asks about. `Cartography.lean`'s
tower avoids this only because it uses `ρ = 15/32`, not a prize rate.

The gain lives entirely in `q = 1`, and specifically in C.7's **odd** branch:
`e = r−2` makes `r = k/m + 1` usable, the gain is exactly `m`, and at `ρ = 1/2`
that `r = s/2 + 1` is odd. The even branch — the one this module gets for free by
reindexing `(m,s,r) ↦ (2m, s/2, r/2)`, which is a genuinely pretty simplification
— lands right back on `m·r = k`. **The pretty simplification is the useless
half.**

Measured optimum (`experiments/kkh_ceiling_gain.py`), and it is independent of
`n` and of `ρ`, because the binding constraint is only that the list beat the
budget:

```text
        |F| = 2^256, ε* = 2^{−128}  ⟹  s ≈ 512,   δ*_C  <  (1 − ρ) − 1/512 .
```

At `ρ = 1/2`: `δ*_C < 0.498`, inside the window `(0.293, 0.5)`.

### The lesson

Formalizing a corollary is not the same as formalizing what the corollary is
*for*. I read C.6 and C.7 as "the same theorem, C.7 slightly better", formalized
the general lemma plus C.6, found a clean reindexing that gave me C.7's even
case, and only on checking the arithmetic discovered that everything I had
discharged was numerically vacuous on the target parameters. The general lemma
is the right object and it is done; what is left is one polynomial identity for
the odd family, and it is now the cheapest open item in the directory — the only
one that moves the ceiling into the window, and it needs no analytic input.

---

## 31. The odd antipodal family, and why the exponent picture made it easy

`Tower.lean` §9 discharges [ABF26] Corollary C.7's odd branch, so the ceiling
now actually moves: `isDeltaStarGrid_lt_antipodal_of_eq` gives

```text
        k = 2·t·m    ⟹    j  <  n − k − m ,
```

exactly `m` grid steps below `PerCode.isDeltaStarGrid_lt_capacity`, and at the
best `m` that keeps the list above the budget, `δ*_C < (1 − ρ) − 1/512`.

### Two choices made the proof short

**Index by exponents, not by elements.** The paper's proof partitions `G` into
antipodal pairs and fixes a set of representatives. In Lean that means choosing
a transversal, which is unpleasant. But on `μ_n` the antipodal partner of
`g^{jm}` is `g^{(j+B/2)m}` — because `g^{n/2} = −1` and `(B/2)·m = n/2` — so the
pairs are `{j, j + B/2}` in exponent space and the representatives are just
`range(B/2)`. No choice, no transversal, and the disjointness/counting facts all
become `omega` goals about naturals.

**Factor the locator instead of computing coefficients.** Definition C.3 is about
elementary symmetric functions; the `q = 1` condition says `Σ_{α∈S} α` is
constant. Extracting that as a coefficient of `σ_S` needs Vieta. But the family
is built from antipodal pairs, so `σ_S` *factors*:

```text
        σ_S  =  (X − 1) · ∏_{j∈T} (X² − (g^{jm})²)  =  (X − 1) · σ_Γ(X²) .
```

and the head is read off the factorization rather than from any coefficient. The
degree bound is then one line of composition arithmetic:
`σ_S − (X^{2t+1} − X^{2t}) = (X − 1)·(X^t − σ_Γ)(X²)`, of degree
`≤ 1 + 2(t−1) = 2t−1 = r−2`.

That last step is the *same move* as Lemma C.5's own: the monic difference
`X^t − σ_Γ` drops a degree **before** the substitution `Y = X²` doubles it. The
whole KKH construction is that trick used twice, at two levels.

### What it is worth, and what it is not

The gain is `m` grid steps, and the binding constraint is only that
`C(n/(2m) − 1, t)` beat `ε*·|F|`. That forces `n/(2m) ≳ 136`, so the best `m` is
`n/512` and the gap is `1/512` — **independent of `n` and of `ρ`**, because `n`
cancels. At `ρ = 1/2` that is `δ*_C < 0.498`.

Honest accounting: the window `(1−√ρ, 1−ρ)` has width `≈ 0.207` at `ρ = 1/2`, so
`1/512 ≈ 0.002` closes about **1%** of it. This is a real ceiling strictly inside
the window — the first one in the directory — and it is not a dent in the open
problem. What it does settle is that the ceiling side of `G-WORSTCASE` is
reachable without any analytic input at all: explicit family, binomial count, no
`native_decide` anywhere in the chain. Everything still missing is on the *upper*
bound side.

---

## 32. The stronger family, and where the family type runs out

`Tower.lean` §10 replaces the antipodal pairs of §9 by **cosets of `μ_c`**. The
gain doubles, from `1/512` to `1/256`, and — more usefully — the two-parameter
picture makes it clear that this is the end of the road for this construction.

### The generalization is exactly the same idea, one letter changed

Pairing `α` with `−α` makes `σ_S` a polynomial in `Y²`. Grouping into cosets of
`μ_c` makes it a polynomial in `Y^c`. A full block `g^j·μ_c` is the root set of
`X^c − (g^j)^c` — mathlib's `X_pow_sub_C_eq_prod` gives this directly once the
block generator is recognised as a primitive `c`-th root — so `t` blocks
contribute `σ_Γ(X^c)`, and a fixed tail of `c−1` points lifts `r` without
changing `e`:

```text
        r = tc + (c−1),   e = tc − 1,   q = r − e − 1 = c − 1 .
```

Everything else — the head, the degree bound, the family count — is §9 with `2`
replaced by `c`. The tail is what produces the gain: without it `c ∣ r` and the
constraint `e < k` snaps `r` back down to `k`.

### The two knobs are the same knob

Writing the power map `m` and the coset size `c` together, the gain is `q·m`
grid steps and the list is `C(u−1, u/2)` with `u = n/(mc)` the number of free
blocks. The budget forces `u ≥ 256`, hence `mc = n/256`, hence

```text
        gain = (c−1)·m = mc − m = n/256 − m ,      maximised at  m = 1 .
```

So `m` is *pure loss*: every factor spent on the power map is a factor not spent
on `q`. §9 put all the leverage in `m` (`q = 1`) and got `n/512`; §10 puts all of
it in `q` (`m = 1`) and gets `n/256 − 1`; nothing in between beats either
endpoint. That is a small, clean optimization result about the construction, and
it is the kind of thing that is invisible until both parameters are formalized
in the same statement.

### Where it stops, and why that is structural

`gap = q/n` while `log₂|𝓕| ≈ u = n/(mc)`, and the budget pins `log₂|𝓕| ≥ 128`.
For every family here `q` and `log₂|𝓕|` are locked: raising `q` means larger
blocks, which means fewer of them, which means a smaller family. The product is
fixed at `n/256`. So

```text
        gap  ≈  1/log₂(list)  ≈  1/256 ,
```

the `Θ(1/log)` shape of [ABF26] Table 1 with the log pinned at the budget rather
than at `n`. Beating it needs a family whose `q` is large *relative to* its size
— i.e. many `r`-subsets sharing many symmetric functions without being a coset
union. That is a genuine combinatorial question and I have no candidate.

Honest accounting, again: the window has width `≈ 0.207` at `ρ = 1/2`, so
`1/256` closes about **2%** of it. Doubling 1% to 2% is worth having and is not
progress on the open problem. What the exercise does establish is that the
ceiling side is fully mined at this level of technique: the construction is
formalized in general, its optimum is computed, and the barrier past it is named.

---

## 33. The SA barrier is one line, and it is a `k = 1` accident

Asked to think about the `Conj:SA` lane in Lean rather than in prose, and the
prose turned out to be hiding a short proof.

### The free bound

`GAP.SA.TO.C1` says the ℓ²→ℓ^∞ route "gives `Λ_max(3) ≪ n^{3/2}`, worse than the
free unconditional `Λ_max(3) ≤ ⌊n/3⌋`". I had been treating that free bound as
folklore. It is three steps:

* at `w = m−1` the syndrome pins every locator coefficient except the constant
  one — that is `Locator.Ew_eq_iff_degree_sub_lt` at `k = 1`, already in the
  directory;
* the constant coefficient **is** `(−1)^m ∏_{x∈M} x`;
* `μ_n` is a *group*, so that product lands back in `μ_n`.

Hence `M ↦ ∏_{x∈M} x` injects each fibre into the domain and
`Λ_max(m, m−1) ≤ n`, with no analytic input, no primality, and no hypothesis on
`p` beyond Newton invertibility. Fifteen lines of Lean
(`Smooth.lambdaMax_le_card`), and nothing in the directory had it — the closest
was `Averaging.lambdaMax_le_choose`, which gives `C(n,3) ≈ n³/6` at these
parameters, off by `n²`.

### The barrier, phrased so it cannot be argued with

The natural way to state "the ℓ² route is lossy" is a comparison of exponents,
which invites quibbling about constants. The formal version avoids that
entirely:

```text
    sa_route_redundant :   Λ_max(m, m−1)²  ≤  C·n³ ,     no hypothesis.
```

`Conj:SA`'s *entire ℓ² conclusion* is a theorem of the free bound. Not "weaker
by a factor", not "asymptotically dominated" — **derivable with the conjecture
deleted.** That is the sharpest form of `GAP.SA.TO.C1`, and it is sharper than
the corpus's own phrasing.

### And why it is an accident of `k = 1`

The injection needs the fibre pinned by a *single* free coefficient. At general
`k = m − w` the same argument reaches only `F^{k−1} × μ_n`, i.e. `|F|^{k−1}·n`,
which is vacuous for `k ≥ 2`. The prize has `k = ρ·n`.

So the free bound exists exactly where `Conj:SA` lives and nowhere near where the
prize lives — which is `CAP.DICHOTOMY` seen from the other side. **`Conj:SA` is
not a weak form of the target; it sits at the one place where the target is
free.** Formalizing the free bound made that concrete in a way the regime
argument did not: you can see the `k` in the proof.

### The methodological point

Two things came out of writing this down that reading would not have produced.
The free bound was not in the directory despite being cited as known, and the
barrier has a hypothesis-free formulation that is strictly stronger than the
comparison-of-exponents version everyone had been quoting. Both were invisible
while the statement lived in prose.

Residual, unchanged: `G-MULTISET`. All of this is proved for `m`-**subsets**;
`Exc` and `Conj:SA` are about 3-**multisets**. Nothing in the proofs uses
distinctness, so the transfer should be routine — and it is still not written.

---

## 34. Definitional audit against the source, item by numbered item

Extracted every `Definition/Lemma/Theorem/Corollary/Construction/Fact/Remark`
header from 2026-680 and checked each repository definition that cites one.

### Faithful, no changes

`RSCode` = Def 2.11 · `IsSmoothDomain` = Def 2.12 (a multiplicative **coset**) ·
`interleave` = Def 2.9 · `listSize` = Def 2.8 · `relDist` = Def 2.3 (`Δ`) ·
`caBadFrac`/`CAErrorLE` = Def 4.1 (`δ_fld` is the paper's `δ_gd`) ·
`mcaBadFrac`/`MCAErrorLE` = Def 4.3 · `mcaError_ge_of_linear` = Lemma 4.16 ·
`Johnson`'s three functions = Def 3.1, and `Corollary 3.3`'s constant ·
`δ_min(C) = (n−k+1)/n`, with **capacity defined as `δ_min`**.

Two citation checks that could have gone wrong and didn't. The **Construction
6.9** references in `ProximityGap`, `Attack`, `Interface` and `ParameterCard` are
right: 6.9 *is* the batching protocol (the verifier samples `γ` and outputs
`y* = f₁ + γ·f₂`), and Lemma 6.13 lower-bounds its soundness by `ε_ca`, which is
what `Attack.lean` uses. Construction 6.2 is the separate toy protocol, whose
round-by-round error is Lemma 6.8's `ε_mca + |Λ(C^{≡2},δ)|/|F|`. And
`ListToMCA`'s reference (Gao–Yang–Xu–Kan, arXiv 2607.10572) exists with exactly
those authors — and is a **different paper** from ABF's Theorem 5.1 source
[GCXK25] = Gao–**Cai**–Xu–Kan, ePrint 2025/870. Easy to conflate; they are
opposite directions.

### Three things that changed text

**(1) The paper already states the grid.** Remark 4.2: `Δ(f,g) ∈ {0,1/n,…,1}`,
and Remark 4.10 *uses* it to collapse a proximity loss below `1/n`. So the
discreteness `PerCode.no_isDeltaStar` turns on is the paper's own observation,
and quantifying `δ` over the grid is the paper's own idiom — which settles the
earlier back-and-forth about whether non-attainment says anything. It does not.

**(2) Corollary C.6 is not weak in general — the prize rates are degenerate.**
Theorem 3.15's proof *uses* C.6 productively, with
`m := 2^{⌊s/C − log₂ s⌋}`, `r := ⌈k/m⌉`, radius loss
`(rm − k + 1)/n ≤ 1/s + 1/n`. The gain `rm − k` is nonzero precisely because
`m ∤ k` at a general rate. The prize's rates force `k = ρn = 2^{v−i}`, a power of
two, so every 2-power `m ≤ k` divides it and the gain collapses to `0`.
`KKH.C6.VACUOUS.AT.PRIZE.RATES` stands, but the cause is **power-of-two
arithmetic**, not a defect of C.6 — and I can now point at the paper's own proof
for the mechanism instead of inferring it.

**(3) The Crites–Stewart attribution was overstated.** CS25's abstract disproves
three up-to-capacity conjectures (CA, MCA-from-WHIR, list-decodability-from-
DEEP-FRI) and proposes minimal modifications "up to the list-decoding capacity
bound" — **without stating the replacement formula**. So "the corrected
conjecture is `δ* = H_q^{-1}(1−ρ)`" is this repository's *interpretation*, and it
is now labelled as such in `Bracket.lean`, `Cartography.lean` and
`Domain/Capacity.lean`. It may well be right; it is not quoted.

### And one thing I said in conversation that was under-specified

I described "does a good list bound imply a good MCA bound" as Section 5's open
problem. Sharper: Theorem 5.1 ([GCXK25]) **does** give list ⟹ MCA — but only at
the *Johnson-transformed* radius `1 − √(1−δ) + η`, with error
`O_δ(L²·n/(η|F|))`, so it loses a Johnson step and does not collapse the
challenges. Theorems 5.2 and 5.3 run the other way (CA ⟹ list), and Theorem 5.4
([BGKS20], char 2, `ρ = 1/8`) is evidence the two notions are genuinely separate
in some regimes.

### Scope note

Def 2.13's `IRS[F,L,k,s] := (RS[F,L,k/s])^{≡s}` carries **total** message length
`k`, a different convention from the repo's `interleave (RSCode F L k) m`. The
repo never uses `IRS`, so nothing is affected — but the two must not be equated.

---

## 35. The `m` was free all along, and the paper's regime says so

Asked to rethink in Lean and find something *elegant*, I went looking for
structure to remove rather than bounds to improve. [ABF26] Theorem 4.7 ([Jo26])
was the hint: `ε_mca(C^{≡t}, δ) = ε_mca(C, δ)` — MCA simply does not see
interleaving. The list challenge is stated for `C^{≡m}` and has no such theorem.
It should.

### The argument

Collapse the slots by a random linear combination, `⟨γ,c⟩ = Σ_j γ_j c_j`. It
lands in `C` because `C` is a subspace, and it preserves agreement because
agreement of the *tuples* at a point is agreement of every slot. So the entire
content is injectivity on the list, and for a fixed pair the bad `γ` kill one
fixed nonzero vector — a hyperplane, `|F|^{m−1}` out of `|F|^m`. Fewer than
`N(N−1)` ordered pairs, so:

```text
        N(N−1) < |F|   ⟹   the interleaved list collapses to a base list.
```

Three lines of mathematics; the Lean is mostly the hyperplane count, done by an
explicit injection (restrict `γ` off the pivot coordinate) rather than
rank–nullity.

### The side condition is the prize's regime, on the nose

Breaking the challenge needs `N > ε*·|F|`, so run at `N = ⌊ε*·|F|⌋ + 1` and the
condition becomes `ε*²·|F| < 1`. I estimated `|F| < 2^257`; measured
(`experiments/interleave_regime.py`) the exact cutoff is **`2^256 − 1`** — which
is [ABF26]'s stated regime `|F| < 2^256`, exactly.

And it is not a coincidence:

```text
        ε²·|F| < 1     ⟺     ε·|F| < √|F| .
```

"The budget sits below the square root of the field" and "a pairwise union bound
closes" are the *same inequality*. So the regime the paper chose for other
reasons — deployed field sizes — is precisely the regime in which interleaving
is invisible to the list challenge. That is the sort of thing worth formalizing:
the constant is not tuned, it is forced.

### What it changes

`m` may be **deleted from the grand list-decoding challenge** throughout the
prize's regime. Positive results now only need proving for the base code
(`listBoundHoldsFor_interleave_of_base` transports them up); negative results
already went the other way (`listSize_le_interleave`). It also explains a small
mystery: no bound anywhere in [ABF26] depends on `m`, despite the challenge
being stated with it.

### The methodological note

Every previous round in this session improved a *bound*. This one removed a
*parameter*, and it was cheaper than any of the bound work — the whole module is
smaller than the coset-family section that bought a factor two. Looking for
structure to delete seems to be a better-value move than looking for constants to
sharpen, at least while the parameters are still carrying weight they need not
carry.

---

## 36. The challenge's `∀ f` is a `∀ f mod C`, and an information set gives the transversal

Last round deleted the `m` from the grand list challenge. This one deletes most
of the `f`.

### The observation the statement never uses

`Λ(C, δ, f)` is the set of codewords near `f`. Translate `f` and the codeword
together by a fixed `c₀ ∈ C`: Hamming distance is unchanged, and `u ↦ u + c₀` is
a bijection of `C`. Hence

```text
        |Λ(C, δ, f + c₀)|  =  |Λ(C, δ, f)|         for every c₀ ∈ C ,
```

so the list size is a function of the **coset** `f + C` — of the *syndrome* of
`f`, not of `f`. Three lines of mathematics, and the challenge as stated in
[ABF26] never mentions it.

The same argument gives the other two symmetries of a linear code for free:
scaling (`listSize_smul`) and any domain permutation stabilising `C`
(`listSize_comp_perm`). The last one is not vacuous on a smooth domain — `p(gX)`
has the degree of `p`, so every rotation `x ↦ g·x` of `μ_n` is a code
automorphism (`Smooth.listSize_comp_rotate`).

### The transversal is Lagrange interpolation

For `RS[F,L,k]` the cosets have an explicit set of representatives. Pick any
`I ⊆ L` with `|I| ≤ k`. The Lagrange interpolant through `f|_I` has degree
`< |I| ≤ k`, so it **is a codeword**, and subtracting it makes `f` vanish on `I`.
Every word is therefore congruent mod `C` to one vanishing on `I`, and

```text
        ListBoundHoldsFor F L k m δ ε
          ↔  ∀ f vanishing on I,  |Λ(C^{≡m}, δ, f)| ≤ ε·|F| .
```

Composed with `listBoundHoldsFor_iff_base` from the previous round, the whole
grand challenge becomes a statement about `|F|^{n−k}` words instead of `|F|^{nm}`
— at the prize parameters, `|F|^{64}` instead of `|F|^{128m}`.

### Why `G-DICT` does not bite

`G-DICT` measured that the worst `f` is *not* a locator word (4 vs 7 at `n = 16`),
which killed the hope of pinning the maximum at one explicit word. That hope was
too strong. We never needed a single worst `f` — only a small **transversal** of
the cosets, and linear algebra hands one over with no combinatorics at all. The
failed guess and the successful reduction are asking different questions.

### The pattern, again

Second round in a row where deleting a parameter cost less than sharpening a
constant, and bought more. Both times the deletion came from a symmetry the
statement of the problem had simply not been written to exploit: interleaving
(random slot combination), then translation (coset invariance). Worth asking, of
any remaining parameter in a target statement, *which group acts on it* before
asking how to bound it.

---

## 37. "Up to capacity" is true for `n ≤ 128`, approximately true to `n ≈ 200`, and refuted beyond

The suspicion was that the smooth-domain geometry lets us certify essentially the
capacity radius. Testing it turned up a sharper answer than either yes or no —
and one that does not mention the geometry at all.

### The packing bound at every agreement level

`WorstCase.listSize_mul_choose_le` gives `|Λ| · C(a,k) ≤ C(n,k)` at agreement
`a`, so `(n−a)/n` is admissible once `C(n,k) ≤ ε·|F|·C(a,k)`. The existing
capacity theorem is the case `a = k`, where `C(k,k) = 1`. Writing the certified
radius as `capacity − t/n`, each step down buys exactly a factor `C(k+t,k)`
(`listBoundHoldsFor_capacity_sub`).

Measured (`experiments/capacity_reach.py`) at `ρ = 1/2`, `|F| = 2^256`:

```text
        n     certified δ     capacity     gap        vs Johnson
       128       0.5000        0.5000     0.0000      AT CAPACITY
       132       0.4924        0.5000     0.0076      past Johnson
       160       0.4625        0.5000     0.0375      past Johnson
       256       0.3516        0.5000     0.1484      past Johnson
       332       ——            0.5000     ——          Johnson takes over
      2^20       0.0001        0.5000     0.4999      hopeless
```

So the suspicion is **right, and proved, up to `n = 128`**; still nearly right to
`n ≈ 200`; and by deployed block lengths the packing route certifies nothing.
The threshold moves with the field: `|F| = 2^192` holds capacity only to `n = 64`,
`|F| = 2^160` only to `n = 32`.

### The part that is not merely unproven

`capacity_admissible_iff` is an **iff**. So for `C(n,k) > ε*·|F|` the capacity
radius is *refuted*, not open: `isDeltaStarGrid_lt_capacity_of_budget_lt` puts
`δ*_C` strictly below it. No cleverer argument can recover the radius, because
the obstruction is one explicit word — `x ↦ x^k`, with exactly `C(n,k)` codewords
around it.

### And the geometry is on the other side

Neither bound in the sandwich uses the multiplicative structure. The packing
bound needs only minimum distance; the refuting word `x ↦ x^k` is the same word
on any evaluation set. Meanwhile the one place the group structure *does* enter
this directory — Tower.lean's KKH coset families, built out of the blocks
`g^j·μ_d` — works for the **adversary**, pushing `δ*_C` down by `(c−1)/n`.

That asymmetry is worth stating plainly: in everything formalised here, smoothness
has never once helped the prover. If the geometry is going to buy a radius, it
has to buy it strictly between the packing reach and the KKH ceiling, and nothing
in the literature or the repo currently occupies that window.

---

## 38. Feeding the coset geometry to the prover: it loses, termwise, and here is exactly why

The instruction was to occupy the `G-CAPREACH` window with a prover-side bound
that uses the geometry. The attempt failed, but it failed *informatively* — and
the failure is now a theorem rather than a hunch.

### The packing bound never needed the whole domain

`WorstCase.listSize_mul_choose_le` counts `k`-subsets of agreement sets inside
`μ_n`. Nothing in that argument cares about the arena: run it inside any
`T ⊆ μ_n` and it gives `|Λ|·C(b,k) ≤ C(|T|,k)`, with `b` the agreement
guaranteed inside `T` (`listSize_mul_choose_le_on`). Taking `T = g^j·μ_d` a
block is exactly the geometric move this directory has been circling.

### Shrinking the arena always costs more than it saves

Two inequalities, both proved by comparing the `i`-th factors of the descending
factorials:

```text
    C(B·N,k)·C(M,k) ≤ C(N,k)·C(B·M,k)     factors differ by  i·(B−1)·(N−M) ≥ 0
    C(s+b+e,k)·C(b,k) ≤ C(b+e,k)·C(s+b,k)  factors differ by  s·e ≥ 0
```

The first says `N ↦ C(B·N,k)/C(N,k)` is antitone: the *ratio* the packing bound
computes only gets worse in a smaller arena. The second says the same for
deleting points. Between them they cover both natural localisations, and both
lose. Brute-forced over 53 298 parameter tuples, zero failures.

### At the prize rate it is not weaker — it is vacuous

For the localised bound to say anything you need `k ≤ b`, and proportional
agreement `B·b ≤ a ≤ n` forces `B·k ≤ n`, i.e. **`ρ ≤ 1/B`**. At `ρ = 1/2` that
kills every `B ≥ 2` outright: a block would need agreement `a ≥ 2k = n`, i.e.
`δ = 0`. Measured: vacuous at `ρ = 1/2`, and `8.9×` to `10^16×` weaker at
`ρ = 1/8`.

### What is left, stated precisely

Localisation can only win by **concentration** — a block where *every* list
element agrees on strictly more than its proportional share
(`concentration_necessary`), and `listSize_le_of_concentration` is the bound it
would then give. So the obligation is no longer vague.

And now the uncomfortable part. KKH's families are built to deny exactly that:
their agreement sets are unions of *whole* blocks, so the density is exactly
`a/n` in every block and `global_le_block_of_proportional` applies with equality. The
adversary's optimal configuration is precisely the one that defeats the
geometric bound. That is not a coincidence to be worked around — it is what
"the extremal example is block-structured" means.

### The pattern worth remembering

Three rounds ago a symmetry the problem statement ignored deleted a parameter.
This round a structure the problem statement *emphasises* — the smooth
decomposition — turned out to be the adversary's, not the prover's. Being
handed a rich structure is not the same as being handed a tool: the question to
ask first is *which side of the inequality it sits on*.

---

## 39. The zeroth Fourier coefficient already ties the best construction we have

The Fourier picture of the challenge is the coset weight enumerator: `|Λ(C,δ,f)|`
is the number of words of weight `≤ δn` in `f + C`, and Poisson summation splits
it into a main term and a character sum over `C^⊥`. The main term is the `w = 0`
coefficient, and it needs no character theory at all — it is double counting:

```text
        Σ_f |Λ(C, δ, f)|  =  Σ_{c ∈ C} vol(δ, c)  =  |C| · V(δ) .
```

Since the average bounds the maximum from below, that is a **refutation tool
that needs no adversarial construction**. Made quantitative with the exact
weight count `W_r = C(n,r)(|F|−1)^r` and `|F|^k ≤ |RS|` (an information set
injects, via the Lagrange machinery from insight #36), it says: the radius `r/n`
is dead as soon as `ε|F|·|F|^n < |F|^k·C(n,r)·(|F|−1)^r`.

### It contains the capacity refutation

Writing `r = n − k − t`, the condition is `C(n,k+t) > 2^{(Q−128)+Qt}` for
`|F| = 2^Q`. At `t = 0` that is `C(n,k) > ε*·|F|` — *exactly* the failing half of
`capacity_admissible_iff`, which the repo proves from the explicit word
`x ↦ x^k`. So a construction that took a page is reproduced by counting, and the
counting then keeps going for `t ≥ 1`.

### And it ties KKH — because of a quantization the construction cannot avoid

The KKH coset family needs a block count `u = n/c` with `C(u−1,u/2) > ε*|F|`,
i.e. `u ≥ 133` at `|F| = 2^256`. But on a smooth domain `u` is a **power of
two**, so `u ≥ 256`. That is where Tower's constant `1/256` comes from — I
briefly took it for a loose estimate; it is exactly right, and the reason is
2-adic. The first moment has no quantization at all, and the measured
comparison is:

```text
        |F| = 2^192     KKH better          0.67
        |F| = 2^256     IDENTICAL           1.00     (every n from 2^9 to 2^20)
        |F| = 2^384     first moment wins   1.33
        |F| = 2^512     identical           1.00
```

At the prize's own field size, pure counting equals the best construction in the
repository. At `|F| = 2^384` it beats it, purely because the construction has to
round its block count up to a power of two and counting does not.

### What this says about the smooth domain, again

Third time in a row the 2-power structure shows up on the wrong side. It gave
the adversary the KKH families (#37 territory), it defeated the localised
packing bound (#38), and here it *costs* the adversary a factor two whenever
`log₂(ε*|F|)` is not near a power of two. Smoothness is not neutral in this
problem; it is a strong constraint, and so far every place it has bitten, it has
bitten someone's bound rather than helped one.

### The honest boundary

Everything past `w = 0` requires cancellation in
`Σ_{w ∈ C^⊥∖0} χ(−⟨w,f⟩)K_δ(w)`, and `f` is adversarial — it chooses the phases.
That is the real `G-FOURIER`, and nothing here touches it. What is now clear is
the *price of admission*: the free term already gets you to
`(1−ρ) − 1/log₂|F|`, so a character-sum argument only earns its keep past that
line.

---

## 40. The Delsarte test function needs no characters — and its floor is last round's bound

The LP method asks for `g ≥ 1` on the ball with `ĝ ≥ 0`, then uses Poisson
summation to make `Σ_{u ∈ f+C} g(u)` independent of `f`. The positivity is
what the characters are usually for. But `ĝ ≥ 0` is *automatic* for an
autocorrelation `g(u) = Σ_x h(x)h(x+u)`, since `ĝ = |ĥ|²` — and for that class
the whole argument runs with no character theory at all.

Write `H(x) = Σ_{c∈C} h(x+c)` for the periodization. Then

```text
   (Fubini)          Σ_x H(x)·H(x+f)  =  |C| · Σ_{e ∈ C} g(f + e)
   (Cauchy–Schwarz)  Σ_x H(x)·H(x+f)  ≤  Σ_x H(x)²  =  |C| · Σ_{e ∈ C} g(e)
```

the second because `Σ_x (H(x) − H(x+f))² ≥ 0` and `x ↦ x+f` is a bijection.
Divide by `|C|`: `max_f |Λ(C,δ,f)| ≤ Σ_{e∈C} g(e)`. Finite sums of rationals
throughout. Poisson summation, `AddChar`, Krawtchouk polynomials — none of it is
needed once the test function is shaped right.

### The floor is the first moment, exactly

Sum the constraint over the ball: `(Σ_x h)² = Σ_u g(u) ≥ V(δ)`. Chebyshev:
`Σ_x H² ≥ (Σ_x H)²/|F|^n`. Together

```text
        Σ_{e ∈ C} g(e)   ≥   |C| · V(δ) / |F|^n   =   the average list size .
```

So the method **cannot certify below the average** — which is precisely where
insight #39's first moment already refutes, and (at `|F| = 2^256`) precisely
where the KKH coset family refutes. Three routes, three arrivals at
`(1−ρ) − 1/log₂|F|`.

The floor is forced, not a defect: the maximum always exceeds the average. But
it settles the question that was actually asked. **The LP route cannot improve on
what counting already gives.**

### In practice it does not come close

The only test function available without Krawtchouk machinery is a scaled ball
indicator; its `e = 0` term alone overshoots the floor by `|F|^{(n−k)/2}` — at
`n = 2^20`, `2^66911809` against a budget of `2^128`. The useful test functions
are Levenshtein/MRRW, built from Christoffel–Darboux kernels, and those need
exactly the character theory this module was able to avoid.

### What I take from four rounds of this

Each route ended at the same number from a different direction: an explicit
construction (KKH), pure counting (first moment), and now the LP relaxation's
floor. When three independent methods stop at one line, the line is probably not
an artifact of any of them. The remaining work is not another upper-bound
technique — it is the **lower** side, where packing and Johnson are still an
order of magnitude away, and where nothing yet uses the domain at all.

---

## 41. Composing the directory: the answer is an integer in a bracket

Seven modules prove things about `δ*_C` and none of them says what the others
jointly pin down. `Proxigap/Domain/DeltaStar.lean` is that statement.

### Every refutation has one shape

`IsDeltaStarGrid F L k m j` makes the answer an **integer** — the largest
admissible grid index. Every negative result in the directory says "radius `r/n`
is not admissible", and each converts to a bound on `j` by the same two lines: if
`r ≤ j`, admissibility at `j/n` would descend to `r/n`
(`isDeltaStarGrid_lt_of_not`). Four instances plug in unchanged:

```text
  Singleton        j <  n − k + 1
  capacity iff     j <  n − k                 when C(n,k) > ε*·|F|
  KKH coset        j <  n − k − (c−1)         an explicit construction
  first moment     j <  n − k − t             no construction at all
```

Writing the helper first and the instances second is the right order; I had been
re-deriving the descent inline in each module.

### The bracket, and what closes it

With packing from below (`n − a ≤ j`), `isDeltaStarGrid_bracket` gives
`j ∈ [n−a, r)`. The useful corollary is the trivial one:
**`r = (n−a) + 1` forces `j = n−a`.** A resolution of the grand challenge *is* a
proof that the two ends are adjacent — nothing more exotic. And that already
happens once: at `n ≤ 128` packing reaches the capacity radius and the capacity
iff refutes the next one, so `isDeltaStarGrid_eq_capacity` is not a separate
theorem but the degenerate case of the bracket.

Existence comes along for free: `δ = 0` is admissible as soon as `ε·|F| ≥ 1`
(packing at full agreement — the paper's own side condition, now a theorem), and
the first moment supplies a failing radius, so `exists_isDeltaStarGrid_bracket`
gives an answer *and* locates it, for every code in the regime.

### The budget asymmetry was never real

`|Λ| ≤ ε·|F|` and `|Λ|/|F| ≤ ε` are the same condition. [ABF26] Lemma 6.8 writes
a protocol error as `ε_mca(C,δ) + |Λ(C^{≡2},δ)|/|F|`. So the list challenge's
apparently lavish budget `2^128` and the MCA challenge's apparently brutal
`2^{−128}` are **the same budget on the two summands** — the asymmetry is an
artifact of which side of the division each quantity is quoted on. I had been
treating it as a structural difference between the two challenges for several
rounds; it is a difference in notation.

### The methodological note

This round added no new mathematics and is probably the most useful thing built
in a while. Composition is where the over-claims surface: writing the bracket
forced `isDeltaStarGrid_eq_capacity` to reveal itself as a special case, and
forced the budget asymmetry to reveal itself as nothing. Both had been carried as
independent facts.

---

## 42. The lower end is Johnson, and the budget is worth exactly nothing there

Told to close the lower side, I found it was already half-built: Johnson is
proved in this repository (`Proxigap/Johnson.lean`, `Bracket.johnson_RS_listBound`)
but only for the base code and only in the uniform track, so the per-code bracket
had been running on packing — which at `n = 2^20` certifies `δ = 0.0001` against
a capacity of `0.5`. Wiring Johnson in was cheap: `C^{≡m}` has the *same* relative
minimum distance as `C` (two distinct interleaved codewords differ in some slot,
and interleaved distance dominates row distance), so Johnson applies verbatim to
the interleaved code. The bracket goes from `[0.0001, 0.4961)` to
`[0.2929, 0.4961)`.

### The obstruction is in the certificate itself

The method needs `(1 − K) − δ ≤ ε·|F|·((1−δ)² − K)` with `K = (k−1)/n`. Below
the minimum distance the left side is positive and the budget is positive, so the
certificate **forces `(1−δ)² > K` outright**. Whatever `ε` and `|F|` are, the
Johnson route certifies only radii strictly below `1 − √((k−1)/n)`. The budget
cannot reach the Johnson radius, let alone pass it — that is a theorem, not an
observation.

### And quantitatively it buys nothing at all

Measured with exact rationals (`experiments/johnson_budget_insensitive.py` — the
effect is around `2^{−128}` and floats cannot see it): at `ρ = 1/2` and
`ε*·|F| = 2^128`, the certified **grid index** equals the ideal Johnson-radius
index at every `n` from `2^4` to `2^20`. Zero difference. It stays saturated all
the way down to `ε*·|F| = 2^32`, and only starts to bite at `2^16` — a deficit of
2 out of 307121.

### The asymmetry that keeps the gap open

```text
        upper end    budget-determined       worth  1/log₂|F| = 1/256
        lower end    budget-saturated        worth  0
```

I had been thinking of the gap as one quantity to be squeezed from both sides.
It is two quantities that answer to different parameters. Doubling the field, or
loosening `ε*`, moves the top of the bracket and leaves the bottom exactly where
it is. No amount of parameter tuning brings them together.

### What that leaves

Closing the lower side means beating Johnson. `JOHNSON.THREE.CONSTRAINTS` says
that has to be arithmetic rather than metric — GV = Johnson caps every
distance-only argument exactly there — and the two cheapest arithmetic-flavoured
candidates are now formally closed: coset localisation (#38) and the LP test
function (#40). That is a narrower target than it was four rounds ago, and it is
still the whole problem.

---

## 43. Session close: what auditing found that building did not

Four rounds of this session built new technique (BlockPacking, FirstMoment,
Delsarte, Lower). Three rounds audited what was already written. The audit rounds
produced more.

### The literature sweeps

Three adversarial sweeps over everything built after `SABarrier.lean` came back
against almost every novelty claim:

```text
  FOURIER.FIRST.MOMENT     [ABF26] Lemma 3.7 = [Eli57], page 13 of our own source
  LIST.INTERLEAVE.FREE     [ABF26] Lemma 2.10 = [GGR11], four lines after Def 2.9
  LIST.COSET.QUANTIFIER    Huffman–Pless §7.5; listSize_smul is Lemma 7.5.1(i)
  PACKING.CAPACITY.REACH   GHSZ02 Lemma 19 (2002), same proof
  DELSARTE.FLOOR           the "floor" is soundness, not a fact about Delsarte
  GEOMETRY.NOT.PROVER.SIDE the general principle is FALSE (Johnson–Schönheim)
```

**Twice the contradicting citation was already inside this repository.**
`Proxigap/Interleaving.lean:21` cited "GGR11 / Lemma 2.10 of [ABF26]".
`lines_above_johnson.md:103` cited "Eli57 Lem. 3.7–3.8". Both were written by
earlier work in this same project, and both said exactly what my docstrings
denied. The cheapest literature search available was `grep`, and I did not run
it.

Two of the six were substantive errors rather than attribution slips.
`DELSARTE.FLOOR` proved a triviality and drew a conclusion it cannot support.
`GEOMETRY.NOT.PROVER.SIDE` asserted a general principle that classical coding
theory contradicts — and the counterexample, integrality, is the thing my proof
dropped.

### The statement-level reviews

Reading the Lean against the paper — not the proofs, the *statements* — found
three defects in three turns, all closed:

* every theorem in the directory silently covered only the `a = 1` coset, while
  Definition 2.12's object is `a·H` (`Rescale.lean`);
* `G-TRANSCRIPTION` had been closed on the list side only, leaving the MCA target
  with the identical unrepaired pathology (`MCAGrid.lean`);
* the prize target itself had no well-posed form, so two headline bracket
  theorems were conditional on a hypothesis that may hold for nothing
  (`Threshold.lean`).

The third is the one that mattered: `johnson_le_answer` and `answer_le_capacity`
were possibly vacuous, and restating them for the threshold made them
unconditional. A bracket attached to an object not known to exist is not a
bracket.

### The regression pattern

The cleanup round introduced two defects of its own, both "fixed one instance,
missed the adjacent one": deduplicating `RSCode_comp_dilate` while leaving
`relDist_comp_perm` duplicated two declarations away, and moving a lemma between
files without updating the ledger pointer that names its location. The fix for
this class is mechanical, not attentional — after any move or rename, grep the
ledger; after deduplicating, look at the neighbours in both files.

### Where the mathematics actually stands

```text
        0.2929  ─────────  ???  ─────────  0.4961    0.5
        Johnson         98.1% open      proven dead  capacity
```

at `n = 2^20`, `ρ = 1/2`, `|F| = 2^256`. The upper end is settled by three
independent routes that agree — explicit construction (KKH), pure counting
(Elias), and the LP relaxation's floor. The lower end is Johnson, and the budget
buys **exactly nothing** there: measured with exact rationals, the certified grid
index equals the ideal Johnson index at every `n` from `2^4` to `2^20`, and stays
saturated down to `ε*·|F| = 2^32`. So the two ends answer to different
parameters — `1/log₂|F|` at the top, zero at the bottom — and no amount of tuning
`ε*` or `|F|` brings them together. That is why the window has not moved.

One thing I got wrong for several rounds and corrected: the budget asymmetry
between the two grand challenges is **notation**, not structure. `|Λ| ≤ ε·|F|`
and `|Λ|/|F| ≤ ε` are the same condition, and Lemma 6.8 writes the protocol error
as `ε_mca + |Λ(C^{≡2},δ)|/|F|` — the same budget on the two summands.

### The leads I opened and did not walk

* **Integrality.** Johnson–Schönheim beats the counting bound by floors. My
  `BlockPacking` result holds only floor-free, and I generalized from it.
* **`Aut(RS)` is much larger than the rotation subgroup** (Dür 1987). `Coset`
  exploits a group of order `n` where the known automorphism group is far bigger,
  so the quantifier reduction's factor `n` is a floor, not a ceiling.
* **`delsarte_le`'s hypothesis.** `h ≥ 0` pointwise is strictly stronger than the
  proof needs, and it is what confines the module to the ball indicator.

All three are places where I closed a door that was not shut.

### A measurement that refutes is a theorem waiting to be written

The `L = 2` rung run was filed as inconclusive — it *failed*, but so would a
random code at those field sizes, so the failure looked like an artifact of the
parameters rather than a fact. That reading was half right. The rung as stated
carries no field-size hypothesis, so a single parameter set where it fails
**refutes it**, artifact or not; and the reason it fails there is the first
moment, which is already formalized. `Ladder.not_isRung_of_firstMoment` took
about twenty lines on top of `exists_listSize_gt_of_firstMoment`.

The general shape: when a brute force *confirms* a bound, it has told you about
one parameter set and you need a proof. When it *refutes* one, look for the
counting reason first — an existential over `|F|^n` words is discharged by an
average, and averages are cheap to formalize. I ran a search where an inequality
would have done.

The contrapositive is the better half. `card_le_of_isRung` says a rung *forces*
`C(n,r)(|F|−1)^r ≤ Lst·|F|^{n−k}`, which is verbatim the feasibility criterion
that made the measurement undecidable. Two facts I had recorded separately —
"the rung fails at small `q`" and "the rung can only be tested at large `q`" —
are one theorem read in two directions.

### Every bound in this directory throws away the base point

This one was hiding in plain sight for the whole session. `Delsarte.lean` works
through `autocorr h u = Σ_x h(x)h(x+u)`, which depends only on the *difference* —
so it is translation invariant, so it cannot see a distinguished word. And the
challenge is `max_f |Λ(C, δ, f)|`: it has a distinguished word. Every bound here
inherits that blindness, and I never noticed because the collapse is invisible if
you only ever write the collapsed form.

The fix cost almost nothing. `WorstCase`'s disjointness argument bounds each
codeword's contribution below by the *worst* agreement set the radius allows —
but the `k`-subsets it counts are disjoint families of size **exactly**
`C(|agree|, k)`, so the honest statement is a sum, not a product, and the sum
remembers each codeword's own distance. `Terwilliger.lean` is that sum plus one
more base-pointed constraint, and it proves the collapse gives `WorstCase` back.

The discipline this suggests: when a bound is stated as `|Λ| · X ≤ Y`, check
whether the proof actually produced `Σ_c x_c ≤ Y` and the product came from a
uniform lower bound on `x_c`. If so, the graded form is free and strictly more
informative — even when, as here, the LP over it has the same optimum.

Which is the other half of the lesson, and the part I nearly got wrong. The
graded frame **improves nothing numerically**, and I checked that before writing
the docstring rather than after: `C(n−i,k)` decreases in `i`, so the optimum
piles all mass at the largest radius and returns the bound we already had. The
value is that it changes the question from "beat Johnson" to "find a facet
coupling two spheres" — which is a specific, falsifiable object. A frame that
buys no numbers is worth building only if you say so in the frame.

### A sign change is not a magnitude, and additive gains only move magnitudes

I went looking for a facet coupling different spheres and found one — the second
moment of the covering multiplicity, sharpened by integrality, which is a real
strengthening of Johnson and exactly the arithmetic-not-metric kind
`JOHNSON.THREE.CONSTRAINTS` asks for. Then I measured it: **one codeword, zero
grid steps**, at every `n`.

The reason turned out to be worth more than the facet. The certified list size
near the Johnson radius is not creeping toward `ε*|F|` and crossing it — it is
diverging, because the coefficient of `L²` in the constraint,
`(n−e)² − n(k−1)`, crosses zero. The radius is set by a **sign change**. Every
improvement I have tried at the lower end — a bigger budget, a floor correction,
a graded profile — is an *additive* change to the constant term, and no additive
change of any size whatever can move a sign change.

That retroactively explains a measurement I had recorded without an explanation:
`johnson_budget_insensitive.py` found the budget worth exactly zero grid steps
at the lower end, saturated down to `ε*|F| = 2^32`. I had filed that as "the two
ends answer to different parameters." The sharper statement is that the lower end
answers to a *sign*, and budgets do not have signs.

The generalizable habit: when a bound diverges at the boundary of its range,
find out whether the boundary is a zero of a coefficient or a crossing of a
magnitude. If it is a coefficient, stop improving the numerator. Everything that
sits additively is dead on arrival, and knowing that before building it would
have saved me the module — though not the no-go, which is the part worth having.

### A base point that makes your bound possible also makes your structure free

I proposed the cocycle as the successor target one turn after proving the
additive family dead, and it is genuinely real structure: transitivity of
equality on the sets `Z_{cc'} = {x : c(x) = c'(x)}` is not a formal identity, and
the sharp form — all three pairwise intersections of a triple coincide — is a
theorem about the code.

It is also useless where I wanted it, for a reason I should have seen before
building. The bound's coefficient multiplies `|A_c ∩ A_{c'}|`, and every `A_c` is
an agreement with the *same* `f`. At each point, "agrees with `f` here" picks out
one class of an equivalence relation, and transitivity inside a single class is
free. So the cocycle degenerates to `(B₁ ∩ B₂) ∩ (B₂ ∩ B₃) = B₁ ∩ B₂ ∩ B₃`, which
holds for any three sets at all.

The cheap test I now know to run: **state the structural fact for an arbitrary
family and see whether it still holds.** If it does, it cannot constrain your
object, whatever it says about it. Here the axiom check gave the same verdict
mechanically — the base-pointed identity needs `[propext, Quot.sound]` and *not*
`Classical.choice`, while every code-theoretic statement in the module needs all
three. A structural claim that costs strictly fewer axioms than the objects it is
supposed to constrain is not constraining them.

The larger pattern across the last three turns is worth naming, because it is the
same shape each time: the base point is what makes list decoding a different
problem from `A(n,d)`, and it is *also* what trivializes the extra structure I
keep reaching for. Terwilliger gave the frame, the coupling facet gave one
codeword, the cocycle gave nothing — and each no-go was cheaper to obtain than
the module that produced it, because the failure was visible in the statement.

### Read the bound as geometry and its equality case hands you the adversary

Four turns of no-goes at the lower end, and the thing that finally produced a
positive result was translating rather than generalising. Normalise about the
received word: agreement is a cosine, the list is a spherical code in a cone, and
Johnson is Rankin's bound for that cone. Every piece then lines up with something
I had already proved without recognising it — `Σ N(x)² ≥ S²/n` is `‖Σ vᵢ‖² ≥ 0`,
the Gram matrix being PSD; the sign change `m² = nκ` that kills every additive
correction is the cone half-angle `μ² = κ/n`, Rankin's `1 + 1/ε` pole.

And the translation pays where the generalisations did not, because Rankin's
bound is **attained**, by a simplex. Asking what attains mine gave the equality
case for free: `sum_sq_add_le` was proved termwise from `(N−q)(N−q−1) ≥ 0`, so
equality in the sum is equality in every term, and a saturating list must have
covering multiplicity in `{q, q+1}` — it covers the domain as evenly as integers
permit.

Two things fell out that I had not been looking for. The measurement is
explained: the floor gain is `r(1 − r/n)` and vanishes exactly at `r = 0`, which
is the balanced configuration — the sharpening is worth something everywhere
*except* at the extremum. And balance is a divisibility condition, `n ∣ S`, which
is arithmetic rather than metric, which is what `JOHNSON.THREE.CONSTRAINTS` has
been asking for since the beginning.

The habit: when a bound is stuck, ask what makes it **tight**, not what makes it
stronger. The extremal configuration is a description of the adversary, and it
costs nothing when the proof was termwise — the equality case is already sitting
in the proof you wrote.

### Writing in a vocabulary is not the same as building the object

`Extremal.lean` is written entirely in Gram-matrix and cosine language — "the
list is a spherical code in a cone", "Rankin's `‖Σ vᵢ‖² ≥ 0`" — and I never built
the embedding. The vocabulary was doing real work as *analogy* and no work as
*mathematics*. Classical scaling is the construction that closes that gap, and it
took twenty lines: send a word to its indicator, and squared Euclidean distance
is twice Hamming. No analysis, no square roots, everything rational.

Building it changed the accounting. Positive semidefiniteness is **one inequality
per test vector**, and every bound at the lower end of this directory turns out to
be the single instance `u ≡ 1`. That is a much sharper description of where we are
than "Johnson is stuck": we have been standing on one point of an infinite family
without noticing there was a family.

It did not, in the end, break the wall — the nonnegative half of the family is
maximised at constant `u` by Cauchy–Schwarz, so all-ones was already optimal, and
that is the fourth independent route to the same place. But it is the first one
phrased in terms of the *test vector* rather than the bound, and it says what is
left with no hand-waving: the entries are nonnegative too, so the real constraint
set is **doubly nonnegative**, not PSD, and that is not a spectral condition.

The habit: when a docstring leans on a vocabulary, check whether the object in
that vocabulary actually exists in the file. If it does not, building it is
usually cheap and it always changes what you can say.

### The hypothesis was metric, not the problem

Five modules established that metric arguments stop at Johnson, and I read that
as a fact about the *problem*. It is a fact about the *hypotheses*. Every bound
here had been fed the same input — pairwise distances — and `Coupling`,
`Cocycle`, `Extremal` and `Embedding` are four ways of confirming that this input
is exhausted.

The input nobody had used: the list's differences **span a subspace**, and
`c(x) = f(x)` is a linear condition on that subspace — membership in a coset of
`ker(ev_x)`. Once stated that way the covering multiplicity is an
anticoncentration quantity rather than a distance, the Johnson radius simply does
not appear in the algebra, and the resulting bound runs to `δ_min`. Measured:
zero violations in 11 662 brute-force cases, and finite at `δ = 0.5` where Johnson
dies at `0.2929`.

It is not a solution — `h ≤ L − 1` in general, and there the bound is vacuous, so
an adversary with a high-dimensional configuration is untouched. But it is the
first thing here that clears the radius at all, and it moves the open question
from "beat a metric bound" to "bound the hyperplane-coset occupancy of the
differences", which is a Littlewood–Offord question.

The transferable habit: when several independent attacks stall at the same
number, stop asking what is wrong with the attacks and ask what they all take as
input. The wall was in the input, and it had been the same input every time.

### Ask whether the quantity can be bounded before trying to bound it

I isolated `h`, made it `f`-free, and then set out to bound it. The right first
move was the opposite: try to make it large. It took one family —
`c_λ = λ + (β−λ)Q` — to see that wherever `Q(x) = 1` the whole family collapses
to a single value, so `h` is as large as you like. Half an hour of construction
would have saved the search.

The pattern across this session is now unmistakable and I should name it once:
**every route stalls on the same object.** `BlockPacking` (localisation gains
nothing on whole cosets, with equality), `Coupling` (no additive gain moves the
sign change), `Extremal` (the saturating list covers `μ_n` uniformly — which is
what whole-coset families do), `Cocycle` (transitivity is free at a base point),
`Embedding` (all-ones is already the optimal test vector), and now `Concentration`
(the occupancy collapses on a block). Six attacks, one adversary.

And this time the adversary has a name from the other track: the difference
generating my family is `1 − X^j`, the simplest **ghost**. `THREE_NAMES` says
"the blocks are the known ghosts"; I arrived at the same sentence from the `δ*`
side without knowing it, which is the first genuine confirmation between the two
tracks — `G-DICT` having already proved their central *objects* differ.

The transferable habit: when a reduction hands you a single quantity, spend the
first effort on a lower-bound construction, not an upper-bound proof. A witness
is usually cheaper than a theorem, and if the witness exists the theorem was
never there.

### The adversary's own move is the induction step

The block-ghost family collapses an entire agreement class at a point of `μ_j`.
I read that as the construction defeating the occupancy route. It is the opposite:
**a class that collapses has all its differences vanishing at that point**, so the
class lives in a hyperplane of the difference space. The adversary's move costs
him a dimension.

That turns the obstruction into a recursion — occupancy at `x` is bounded by the
list size one dimension down — and unrolling it gives `|Λ|·(n−e−z)^d ≤ (n−z)^d`,
past Johnson, with `d = 1` recovering the line bound I already had. At `ρ = 1/2`,
`δ = 0.4` that is `L ≤ 5^d`, so the challenge budget holds for every configuration
of dimension `≤ 55` at a radius where Johnson says nothing.

It does not close, because `d ≤ |Λ|−1` makes the recursion self-referential at
large `L`. But the residue is no longer vague: **one factor of `(n−z)/(n−e−z)` per
dimension**, and "bound the dimension" is the higher-order MDS question that
`Ladder` and `Cocycle` reach independently.

The habit: when a construction defeats your bound, look at what the construction
*spends*. Here the collapse buys the adversary a large class and costs him a
dimension, and the bound that survives is the one graded by what he spent.

### Two bounds that looked different were the same bound

I chased the occupancy route for four modules — separation, thinness, dimension —
and when I finally bounded the last free parameter (`d + z ≤ k`, sharp, one line:
everything in the difference space vanishes on the common zero set) and fed it
back, the recursion telescoped to `C(n,k)/C(n−e,k)`. That is `WorstCase`, the
packing bound this directory opened with. Same number, `2^{0.61n}` at `ρ = 1/2`,
`δ = 0.4`.

The two derivations look nothing alike: one peels coordinates one at a time and
tracks a growing exceptional set; the other counts `k`-subsets of agreement sets
and uses disjointness. They are the same bound.

That is worth more than another failed improvement, because it says where the
slack *isn't*. Both routes spend exactly `k` units of information — the code's
dimension — and neither can spend less without extra hypotheses. The conditional
version (`L ≤ 5^d` at `δ = 0.4`, past Johnson) is real and survives; what is
refuted is the hope that the occupancy framing was a *different* bound rather
than a different derivation.

The habit: when a new route reproduces an old number exactly, do not treat the
coincidence as a check — treat it as a theorem about the route, and record which
resource both routes are spending. Here it is the dimension `k`, and every
unconditional bound in this directory pays it in full.

### The symmetric configuration is the one carrying the entropy

I answered a thermodynamics question early in this session by pointing at the
third law and stopping. Several proofs later the reading is much tighter, and it
inverts.

`Extremal.covMult_constant_iff` says the covering multiplicity is constant exactly
when `n ∣ S` — commensuration. `card_covMult_succ` says that when it isn't, `r =
S mod n` sites are forced to carry an extra codeword — a defect population you
cannot remove. And `Coupling`'s integral gain over Cauchy–Schwarz is exactly
`r(1 − r/n)`: zero for the commensurate configuration, maximal at half filling.
**The arithmetic gain is the defect energy.** That was sitting in two docstrings
for several commits before I noticed they were the same quantity.

The inversion is the useful part. A perfect crystal has *zero* residual entropy;
our perfectly ordered configuration is the one that **saturates** the bound — the
largest list. Symmetry here creates degeneracy rather than removing it, which is
frustration, and the honest comparison is spin ice rather than diamond. It also
explains, after the fact, why `lit_sweep33` found no transferable technique: ice
counting is local and our constraint is global.

The habit: when a physical analogy inverts, that is information, not a reason to
drop it. The inversion told me which object the adversary is — the commensurate,
defect-free, maximally ordered one — and that is the same object seven modules
have now stalled on.

### Everything that stalls at Johnson is a function of the same statistic

Seven modules stalled at `0.2929`, and the thermodynamic reading finally told me
why in one sentence: the frustrated adversary is described entirely by its
**sphere profile**, and so is every bound I had written. Pair intersections,
covering multiplicity, the balanced extremum, the defect count — all profile.
Bounds computed from a statistic cannot separate configurations the statistic
identifies.

The order-by-disorder move is then forced: find something the profile does not
determine. Triple intersections are the first such thing, and the arithmetic is
encouraging — at `ρ = 1/2` the third moment certifies `δ < 0.370` when triples
behave like independent pairs, against Johnson's `0.2929`, and it degrades to
`0.2063` exactly when the triples are maximal. That degenerate case is the line,
which `Occupancy` and `Thin` already handle to `δ_min`. The crossover sits at
`τ = K^{3/2}`.

I want to be precise about what that is: a **prediction**, not a result. The
identity is proved and the parameter is defined, but neither half of the
dichotomy is closed — I have not shown `t ≤ K^{3/2}n` for any configuration, and
the falling-factorial step linking the moment to the distinct-triple sum is
written down rather than formalized. Recording it as a theorem would be the same
over-claim this session has caught three times.

The habit: when many bounds agree on a number, ask what statistic they all
factor through. The agreement is evidence about the *method*, and the way out is
a quantity the statistic does not see.

### Two families of bounds, two indices, and I had only written one contraction

For a dozen modules I computed `Σ_x N(x)²` and its refinements without noticing
that it is one of *two* traces of the same matrix. The incidence matrix
`M[x,c] = [c(x) = f(x)]` has a position index and a codeword index, and they are
not interchangeable: contracting over positions leaves pairs of codewords (bounded
by the minimum distance — Johnson), contracting over codewords leaves subsets of
positions (bounded by "`k` points determine a codeword" — packing).

That is why the two families coexist without either dominating. At `δ = 0.2`
Johnson is a constant and packing is exponential; at `δ = 0.4` it is the reverse.
I had been treating that as an accident of the parameters. It is a consequence of
contracting different indices, and no refinement of one will ever subsume the
other.

Writing the missing contraction took twenty lines and changed the map: the
position side is **closed** (`Depth` proved peeling telescopes to the packing
bound exactly), so all remaining freedom is on the codeword side, which is exactly
where `Triple` sits. That is a much better statement of where to work than "beat
Johnson".

The habit: when a quantity is a sum over pairs, ask which index the sum is over
and write down the other one. If both exist, they are different bounds, and you
have probably only been using one.

### The decomposition was already inside the proof, as a `have`

`Coupling.sum_covMult_sq` and `Triple.sum_covMult_cube` both begin by proving an
intermediate step: `|A_c ∩ A_{c'}| = Σ_x u_x(c)u_x(c')`, with `u_x(c) = [c(x) =
f(x)]`. I wrote that twice as a nameless `have` on the way to the contracted
identity, and both times it was the stronger statement.

Named, it is a **symmetric nonnegative CP decomposition of length `n`**: the
order-`j` intersection tensor is `Σ_x u_x^{⊗j}`, the *same* `n` vectors at every
order. So every moment tensor in this directory has CP-rank `≤ n`, and the
identities I had been proving are that fact contracted.

It states the method's budget in one line — **the evaluation points are the
rank-one terms** — and it explains a number I had derived without understanding:
`Depth` found the position side closed at `k`, not `n`, because the code cuts the
effective rank, which is exactly `d + z ≤ k`.

The habit: when the same unnamed `have` shows up in two proofs, it is usually the
theorem and the things around it are corollaries. Promote it and see what it says
on its own.

### Being the model space is why comparison has nothing to say

Four frameworks in a row turned out to be exact for this object — scaling,
tensors, variance, thermodynamics-as-vocabulary. Riemannian geometry is where the
chain stops, and the reason is worth stating because it is not "the analogy is
loose."

The geometry is real: `Embedding.sq_dist_emb` proves `√d_H` is Euclidean and puts
the list on a round sphere. But that sphere has **constant** curvature, and every
comparison theorem in the subject compares a variable-curvature manifold *to* a
constant-curvature model. We are the model. There is nothing to compare, so
Bishop–Gromov, Toponogov and the sphere theorem all degenerate to equalities.

What survives is one exact correspondence, and it explains rather than relabels.
A conjugate point is where the index form loses positive definiteness, and beyond
it comparison arguments stop working. `no_additive_gain_moves_johnson` proves our
radius is set by the sign change of the coefficient of `L²` — a quadratic form
losing definiteness. **The Johnson radius is the first conjugate point.** And the
classical cure is to leave the comparison framework, which is what `Occupancy`
did when it swapped the metric hypothesis for a linear one.

The habit: when a framework fails to transfer, check whether the failure is
"analogy too loose" or "we are already the extremal case." The second is
informative — it tells you the obstruction is sharp and names the class of
arguments that cannot pass it.

### Stating it as a prediction is what let me kill it in one step

I recorded the `K^{3/2}` crossover as a prediction rather than a theorem — the
third moment beats Johnson iff the triple parameter `t` is below `K^{3/2}n`. One
turn later it is refuted, and by a family already sitting in the repository.

Take the received word to be a member of `Concentration.spread` itself. Every
other member's agreement set then contains the entire collapse locus
`{x : Q(x) = 1}`, so every triple intersection does too. With `Q = X^j` that is
`μ_j`, of size `j`, and `j` runs up to `k−1`. So `t/n` reaches `K ≈ 0.5`, well
above the `0.354` the third moment needs. The `δ < 0.370` row is unreachable.

`inter3_le_codeword_agree` explains it in one line: `t` is bounded by a pairwise
agreement of two *codewords* — which is exactly `κ`, the quantity nine modules
have failed to move. The third moment was never a new resource; it was `κ` again
with an extra index.

And the witness is a line, for the eighth time.

Two habits, both cheap. **Record speculative numbers as predictions with the
falsifying condition attached** — mine was "`t < K^{3/2}n`", and having it written
down meant testing took one calculation. And **test new parameters against the
constructions already in the repository before looking for new ones**; the
refuting family was three commits old.

### The degenerate case is still the case, and it is worth saying which one

Two frameworks in a row now resolve the same way. Riemannian geometry: we are the
constant-curvature *model*, so comparison has nothing to compare. Nilmanifolds: we
are the **1-step abelian** case, so the theory degenerates to ordinary Fourier
analysis — which this directory already uses, in `Weyl` and `Delsarte`.

That is a more useful answer than "no bridge." It says the framework is not
foreign, it is *already applied*, and the extra structure it offers requires
something our object does not have — variable curvature in one case, a
non-abelian group in the other.

The second half is sharper still. Nilmanifolds reach arithmetic through
higher-order Fourier analysis, and RS codewords genuinely *are* polynomial
phases, so the connection is real. It fails on **regime**: higher-order Fourier is
a bounded-degree theory and our degree is `ρn`. And the repository had already
found the same wall from the other track — at `n ≈ √p`, Weil's cancellation
exactly equals the number of channels, so Weil is trivial and anything above it
inherits that.

The habit: when a framework does not apply, distinguish *foreign*, *degenerate*,
and *wrong regime*. Degenerate means you are already using it. Wrong regime means
there is a number to compute, and computing it is usually cheaper than the search
that prompted the question.

### The quantity I had been calling κ was two quantities

Twelve modules aimed at "improve `κ`". Asked directly, the answer took one line
and it is *no*: `κ = k−1` exactly, witnessed by `∏(X−ζ)` over any `k−1` points of
`μ_n`. As a maximum it cannot move.

But the bounds never used the maximum. They used `κ` as a **coefficient applied to
every pair simultaneously**, and that is a different object with its own
structure. Under triple-freeness the sets `A_c ∩ A_{c'}` for fixed `c` are
pairwise disjoint — their pairwise intersections *are* the triple sets — so a
whole row costs `n` rather than `(L−1)κ`, however large `κ` is. That is a saving
that grows with `L`, and it gives `L ≤ 2/(1−δ)²`: a constant at every radius up to
and beyond capacity, where Johnson has said nothing since `0.2929`.

The lesson is about the shape of the question. "Improve `κ`" was unanswerable
because it named a maximum; "improve the coefficient" was answerable because the
coefficient is a sum. I spent a long time on the first phrasing without noticing
they were different.

And the two extremes now close from opposite sides: triple-saturated configurations
are lines (`spread_triple_ge`) and `Occupancy`/`Thin` handle those to `δ_min`;
triple-free ones get a constant. The adversary has been pushed into the interior.

### The habit worth keeping

Run the literature check — including `grep` over the repository — *before*
writing the docstring, not after. Every over-claim in this session was written
into a docstring first and refuted later, and the refutation was cheap in every
single case.
