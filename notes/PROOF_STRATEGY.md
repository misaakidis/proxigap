# How the challenge could be proved — a brainstorm, pressure-tested

*2026-07-21. Written after a session that closed six routes and audited the external
literature. The question is not "what have we not tried" but "what could work given what we
have proved is impossible." Every candidate below is tested against the two hard facts we now
own: the object is **counting-generic** (its random model predicts the truth everywhere,
confirmed out-of-sample on circle domains to 1.5%), and **(R) is strictly stronger than the
field's open Conjecture 1.12**. Companion to `THE_RESIDUE.md`, `THE_ROOT.md`,
`SESSION_CLOSURES.md`.*

---

## 1. The reframing: this is a derandomisation problem

The residue `Λ_max ≤ poly(n)` is a statement that a **specific, deterministic** object — the
moment curve over `μ_{2^v}` — behaves like a random one. `THE_ROOT.md` §4.3 named this; the
session made it concrete. Every closed route failed in the same way, and sorting the failures
by *why* gives the map of what remains:

| failure mode | routes it killed | why |
|---|---|---|
| **the question is extremal, the method averages** | moment methods, exponential sums (2nd-moment), large sieve, averaging over `p`, spectral/`ℓ²` | an average reproduces the heuristic *exactly* (that is what counting-generic means), so it can never bound the max above the heuristic |
| **there is no structure to find** | difference-set/Galois, RSR, distinguished/generic split, inverse theorems | the object matches its random model, so structure-extraction (BSG, multiplier, level-set inverse) has nothing to extract |
| **every reduction reproduces the trivial count** | fold/RG descent, and — see §2 — the whole class of induction/recursion/descent | the fibres of any parameter-reducing map are themselves counting-generic |

That third row is the new one, and it is worth proving in general because it retires a whole
class at once.

## 2. New closure: induction/recursion/descent as a class is dead

**[THM] The add-a-point recursion yields exactly the one-constraint Sidon bound and does not
iterate to anything sub-exponential.** In power-sum coordinates `E_w` is additive:
`E_w(S ∪ {x}) = E_w(S) + (x, x², …, x^w)`. Double-counting incidences `(M, x∈M)`,

```
    m · Λ_max(m, w; z)  =  Σ_{|S|=m−1}  #{ x ∉ S : (x,…,x^w) = z − E_w(S) } .
```

The moment map `x ↦ (x,…,x^w)` is injective on `μ_n` for `w ≥ 1` (the Sidon/Vandermonde
fact), so the inner count is `≤ 1`. Hence

```
    Λ_max(m, w)  ≤  C(n, m−1)/m  =  C(n,m)/(n−m+1) ,
```

the trivial bound improved by a single factor `≈ n` — *the same factor the direct Sidon
argument already extracts*, and no better. Crucially it **does not recurse**: bounding the
right side by `Λ_max(m−1)` would require knowing which fibre each `S` lands in, but `S` ranges
over all fibres, so the step re-uses only one degree of Sidon-injectivity and stalls. The
`w`-recursion goes the wrong way (monotonicity, proved); the fold-recursion re-pays the
diagonal each rung (proved); the `m`-recursion re-uses one Sidon constraint and stalls (here).
**All three instances of "relate `Λ` at one parameter to `Λ` at a smaller one" reproduce the
trivial count, because the connecting map's fibres are counting-generic.** This is not three
coincidences; it is one theorem about the class.

## 3. The one surviving technique: the polynomial method

Strip out averaging, structure-finding, and reduction, and exactly one known technique
remains standing — because it does none of the three. **Stepanov's method / the polynomial
method** bounds the points of a *specific* algebraic object directly, by constructing an
auxiliary function that vanishes to high order on the solution set and reading off a degree
bound. It never averages, never seeks structure, never reduces to a smaller instance. It is
*the* derandomiser for algebraic point counts, and it is why the two things we can actually
prove are provable:

- `m = 4` closed unconditionally — a Weil bound (degree method) on the sporadic conic;
- Makarychev–Vyugin `|G|^{2/3}` for subgroup–curve intersections (Stepanov-descended) — the
  only non-vacuous subgroup-grid bound in the literature (`audit_refs_recent.md`).

**Its wall is dimension.** Every working instance is a *plane curve* (`dim 1`), i.e. our fixed
`m = 4`. The sporadic variety `V_{m,w}` has `dim = m − 1 − w`, which exceeds 1 as soon as
`m ≥ 5`, and there the required bound is **[NOT FOUND]** (recorded three times). The
variety-route agent showed that even at *full Weil strength* the plain point count goes
vacuous at `m ≥ 5` (`d² < (m−1)/2` fails) — so a bound that merely counts points is not
enough; **the subgroup structure must be used**, which is precisely what Stepanov-over-
subgroups does and Weil does not.

So the single most promising line is:

> **Extend the polynomial method to subgroup-grid intersections in dimension ≥ 2, uniform in
> the coefficients of the variety.** This is a named open problem in arithmetic geometry
> (higher-dimensional Corvaja–Zannier / García–Voloch / Makarychev–Vyugin), not a dead end,
> and there is live progress on it.

Two concrete, ordered sub-steps:

1. ~~**Achievable increment:** extend M–V Thm 2 from `P(0,0) = 0` to non-zero constant term.~~
   ⚠ **DOWNGRADED (lit sweep #30, `sweep30_consequences.md` §1).** The natural generalisation
   **has already been done**: Konyagin–Shparlinski–Vyugin (arXiv:2005.05315, Thm 1.2) drops
   `P(0,0)=0`, replacing it with "*the lowest-degree homogeneous part `P^♯` has ≥ 2 monomials*" —
   and our conic has `P^♯ ≡ 1`, a single monomial, so it **still fails**. The real ask is
   removing the `P^♯` condition, which is sharper and harder than we thought, and is being asked
   of the field's own experts on their own technique. **Not low-hanging fruit.**
   Worse — see `sweep30_consequences.md` §2 — this is not even a separate obstruction from item 2
   below: the `μ_n`-scaling symmetry *converts* the dimension obstruction into the constant-term
   obstruction, so items 1 and 2 are one wall seen from either side of the quotient.
2. **The prize:** `#(V_{m,w} ∩ μ_n^r) ≤ n^{dim − δ}` for `dim ≥ 2`, uniform in coefficients.
   This gives every fixed `m`; uniformity in `m` is then a *separate* limit (see §5).

## 4. Why there is no shortcut through the field's conjecture

Tempting idea: proving BCIKS Conj 1.12 (or importing a known sumset bound) closes (R). **It
does not**, and the reason is sharper than an earlier draft of this note claimed.

⚠ *That draft asserted "(R) implies Conj 1.12", banked as [THM]. It is **retracted**
(`audit_TR25-169.md` Appendix A.0, and `THE_RESIDUE.md` §0). The inequality
`|E^{(+ℓ)}| ≥ C(|E|,ℓ)/max_z r_ℓ(z)` is correct, but its `max_z r_ℓ` is `Λ_max(ℓ, w=1)` — the
sum alone, one constraint — while (R) lives at `w = γn`. By our own monotonicity theorem
`Λ_max(m,1) ≥ Λ_max(m,γn)`, a bound at `w = γn` gives **no** information at `w = 1`. The
implication ran the wrong way.*

The corrected picture still yields "no shortcut", for a cleaner reason: **Conj 1.12 is the
`w = 1` slice, (R) is the `w = γn` slice, of the same pseudorandomness phenomenon.** They live
at disjoint redundancies (`A ≫ 1` vs `A ≪ 1`) and disjoint subgroup sizes (`b ≤ 10 log q` vs
`n ≈ √q`), so neither implies the other. Worse for the "shortcut" hope: by monotonicity the
`w = 1` quantity is the *larger* one, so Conj 1.12 is bounding something at least as hard, not
easier. The record there — Glibichuk–Konyagin `|G|^{Ω(log ℓ)}` — is on its own `w = 1` turf
and does not transfer. "Work on Conj 1.12" is not a legitimate simplification of (R); it is a
different, and by this measure not-easier, problem.

## 5. Uniformity in `m` — the part no point-count touches

Even a perfect dimension-≥2 subgroup bound gives (R) *at each fixed `m`*. The residue is
uniformity in `m`, hardest at the self-dual `m = n/2` (complement duality). A per-`m` bound of
the form `#(V_{m,w} ∩ μ_n^r) ≤ C(w)·n^{dim−δ}` with `C(w) = w!` (the variety's degree) is
useless at `m = n/2` because `w = γn` makes `w!` super-exponential. So the point-count must be
**uniform in the degree**, not just the dimension — a much stronger demand. The honest
statement: the polynomial method gives a clean theorem for every *fixed* `m` and a *sequence*
of bounds whose constants blow up with `m`; closing the residue needs the blow-up controlled,
which is a real and separate obstacle. This is where a proof would most plausibly stall, and
naming it now prevents another "closed at fixed `m`, therefore nearly done" over-claim.

## 6. Two fallbacks aligned with the standing instruction

The user's standing instruction was to build from a conjecture on prime distribution. The
naive form (exclude bad primes) is **refuted by construction** — Kambiré builds bad primes
`p < n^A`. But two weaker, honest forms survive:

- **(D) Prime-structure conditional, not exclusion.** Measure the factorisation of `p − 1` for
  the primes where the gas is large (Kambiré's construction, and the small primes where
  `N_sp ∼ Poisson(n³/24p²)` is big). If large gas requires a specific `p − 1` structure
  (e.g. an unusually smooth or unusually rough `p − 1`), then a bound *conditional on the
  `p − 1` structure of the deployed prime* is available — and the deployed primes (BabyBear,
  Goldilocks) have known, specific `p − 1` factorisations that may provably avoid it. This is
  cheap to measure and directly actionable, and it yields a **deployable** (if not worst-case)
  guarantee, which is what the security-bits ledger says practitioners actually need.
- **(E) Fixed-prime structural bound.** For one deployed prime, exploit the specific
  factorisation of `p − 1` rather than arguing uniformly. `m = 4` already holds for all `p`;
  the question is whether the specific 2-adic and odd structure of a deployed `p − 1` gives
  uniformity in `m` for *that* prime. Worst-case over `p` is abandoned; per-instance soundness
  is not.

## 7. Recommendation

Ranked by expected value:

1. **Extend M–V to non-zero constant term** (§3 step 1). Achievable, publishable, closes `m=4`
   uniformly, and is the honest test of whether the one surviving technique has any give. Do
   this first — it is the only item that is both new and finishable.
2. **Measure the `p − 1` structure of the large-gas primes** (§6 D). Cheap, directly serves
   the standing instruction, and could convert "worst-case open" into "deployable conditional".
3. **Scope the dimension-≥2 subgroup point-count problem** (§3 step 2): write the precise
   statement needed, uniform in coefficients *and* degree (§5), and hand it out as the external
   arithmetic-geometry question. This is the one whose resolution would actually close the
   residue; it is also the one least likely to yield to us directly.

What NOT to do: any further averaging, structure-finding, or reduction/induction argument.
§§1–2 show the whole of that territory is counting-generic and will reproduce the trivial
bound. Six routes this session confirm it empirically; the class theorem in §2 explains it.
