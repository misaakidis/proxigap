# THE PRIZE — ROUND 281 (analytic; cancellation, not averaging): **the crystal is classified unconditionally, in two lines** — over `ℂ` the reciprocal identity `e_1e_{m−1} = e_m` reads `|e_1| = 1`, and since `\{1,ζ,…,ζ^{n/2−1}\}` is a `ℤ`-basis with `ζ^{n/2} = −1`, a non-negative vanishing sum of `2^v`-th roots of unity is **antipodally symmetric, period** (Theorem 281-A) — hence **`T` has centre of gravity in `μ_n ∪ \{0\}` iff `T` is a crystal** (Cor. 281-B). The char-`p` transfer is then *exactly* the sparse-relation problem `𝔭 \mid D(ζ)` with `D` of height 1 (Cor. 281-C), which is the campaign's oldest object — so the downstairs classification closes into the upstairs certificate and the two gates become one. Plus: **the exceptional/odd point is the unmatched leaf of the dyadic tree and simultaneously the unit-modulus centre of gravity on the circle** — that is where angular and radial meet; **inverse Littlewood–Offord for prime-power `n` is not existential but explicit** (the only GAP is the pairing), which is strictly stronger than Tao–Vu and available only because `n = 2^v`; the certificate is a **Ring-SIS** instance over `ℤ[ζ_{2^v}]`, the deployed post-quantum ring; and **cellular automata / Sierpiński explain the radial face completely and the open problem not at all**

**2026-08-18.** Instruction: averaging has failed; move to the complex and cancel. Done — and the
cancellation settles unconditionally what every moment method could not.

---

## 1. Complex conjugation *is* the reciprocal identity

On the unit circle `\bar t = t^{-1}`, so for `T ⊂ μ_n` of size `m`,

> `\overline{e_1(T)} = \sum_{t∈T}\bar t = \sum_{t∈T}t^{-1} = \dfrac{e_{m−1}(T)}{e_m(T)}`, and `|e_m| = 1`.

Substituting into R280's crystal identity `e_1e_{m−1} = e_m` gives `|e_1|^2e_m = e_m`, i.e.

> ### `|e_1(T)| = 1`. **The crystal is the locus where the centre of gravity of `T` lies *on* the unit circle.** For a generic `m`-subset, `e_1` is a sum of `m` unit vectors and has modulus `≈\sqrt m` (a random walk). The crystal forces modulus exactly `1` — every vector cancelled but one.

## 2. Theorem 281-A, and the classification

> **Theorem 281-A.** Let `n = 2^v ≥ 4`, `ζ` a primitive `n`-th root of unity, and `a : ℤ/n → ℤ_{≥0}`.
> Then `\sum_i a_i ζ^i = 0` **iff** `a_i = a_{i+n/2}` for every `i`.
>
> *Proof.* `[ℚ(ζ):ℚ] = φ(2^v) = n/2`, so `\{1,ζ,…,ζ^{n/2−1}\}` is a `ℤ`-basis of `ℤ[ζ]`, and
> `ζ^{n/2} = −1`. Hence `\sum_i a_iζ^i = \sum_{i<n/2}(a_i − a_{i+n/2})\,ζ^i`, which vanishes iff every
> coefficient does. ∎

*(This is the `p = 2` case of the classical structure of vanishing sums of roots of unity —
Conway–Jones, Lam–Leung — where for prime-power order the only minimal relation is the `p`-fold
rotation. At `p = 2` that relation is `1 + ζ^{n/2} = 0`: an antipodal pair. The general theorem is
not needed; the two lines above suffice.)*

> **Corollary 281-B (the crystal, classified — unconditional).** For `T ⊆ μ_{2^v}`:
> `\sum_{t∈T}t \;∈\; μ_n ∪ \{0\}` **iff** `T` is a crystal, i.e.
> `T = −T` (sum `0`, `|T|` even) or `T = \{y_0\} ⊔ (\text{antipodal pairs})` with `y_0 = \sum_{t∈T}t`
> (`|T|` odd).
>
> *Proof.* Sum `0`: apply 281-A to `a = 1_T`. Sum `y_0 ∈ μ_n`: since `−y_0 = ζ^{n/2}y_0` is again a
> root of unity, `1_T + 1_{\{−y_0\}}` is a **non-negative** vanishing coefficient function; 281-A
> makes it antipodally symmetric. Evaluating at `y_0` gives `1_T(y_0) = 1_T(−y_0) + 1`, so `y_0 ∈ T`
> and `−y_0 ∉ T`; off `\{±y_0\}` symmetry is exactly antipodal closure. ∎

> ### **This settles, unconditionally and in six lines, the "pure and large ⟹ pullback" statement (Open 174-A′) at the archimedean place.** No averaging, no moment, no theta: pure cancellation. The user's instinct is confirmed by the result — *the reason every moment method failed is that the true statement is a vanishing-sum classification, and vanishing sums are invisible to any bound that only sees magnitudes.*

## 3. The transfer, named exactly

Downstairs we work in `𝔽_p` with `e_1(T) ∈ 𝔽_p`, and "free" means `e_1(T) ∈ μ_n`. Lifting `T` and
`y_0` to `ℤ[ζ]`:

> **Corollary 281-C (the only gap).** For `T ⊂ μ_n ⊂ 𝔽_p`, `e_1(T) ∈ μ_n` holds **either** because the
> char-`0` identity holds — i.e. `T` is a crystal (281-B) — **or** because
> `𝔭 \;\big|\; D(ζ) := \sum_{t∈T}ζ^{i_t} − ζ^{j}` , a **nonzero** element of `ℤ[ζ]` with coefficients
> in `\{0,\pm1\}` and support `≤ |T|+1`.

So the entire downstairs classification reduces to: **can `𝔭` divide a nonzero height-1 element of
`ℤ[ζ_{2^v}]`?** That is the campaign's oldest object — R111's relation lattice
`L = \{r : \sum r_iα^i ≡ 0\} = 𝔭`, R170's `\mathrm{Res}/p = 1`, R173's proof that
`\max_λ N_m = 1` for `m ≤ 40` outside density `2^{−9.3}`, R169-A's `ℓ^1` threshold.

> ### **The two gates were never two.** The downstairs (all-words) gate has now been reduced to the upstairs (certificate) gate: the classification is a theorem of char `0`, and the only way for the adversary to escape it is a sparse `𝔭`-divisibility — which is precisely what the upstairs certificate forbids. **Prove the sparse-relation statement and both halves close together.**

## 4. The exceptional / odd point — where angular meets radial

`|T| = n−k−a`, and with `n−k` even the parity of `|T|` is the parity of the rung. So **odd rungs
carry an exceptional point and even rungs do not** — the alternation the campaign kept meeting
(rung 1 crystal, rung 2 parity death, rung 3 crystal again).

For an odd crystal `T = \{y_0\} ⊔ \{\text{pairs}\}`:

| | the pairs | the exceptional `y_0` |
|---|---|---|
| **angular (archimedean)** | cancel exactly: contribute `0` to `e_1` | carries the **entire** phase: `e_1 = y_0` |
| **radial (2-adic)** | contribute `∏(t)(−t) = ∏(−t^2)` — a **square**, i.e. in the image of the fold | contributes one unpaired factor |
| **polynomially** | `Q(z^2)` — the fold's image | `(z − y_0)` — the angular linear factor |
| **ultrametric (the tree)** | matched sibling pairs at level 1 | **the unique unmatched leaf** |

> ### `P_T = (z − y_0)\,Q(z^2)`: the exceptional factor is angular, the squared factor is radial. **The odd point is the unmatched leaf of the dyadic tree and, at the same time, the unit-modulus centre of gravity on the circle — the two topologies meet at exactly one point of `T`, and that point is the defect of a perfect matching.**

And the one-loop split falls out: the **angular** freedom is `\log_2 n` bits (which leaf is unmatched, i.e. which phase `y_0`), spent once; the **radial** freedom is the Boolean lattice on `n/2` pairs, whose extremal layer costs the Gaussian `\sqrt{πn/4}`. *The margin of the prize is one angular degree of freedom weighed against a Gaussian of radial ones.*

## 5. Littlewood–Offord, and its inverse

**LO (forward).** Given `a_1,…,a_N` and random signs, bound the concentration
`ρ(a) = \max_x\Pr[\sum ξ_ia_i = x]`. Erdős: `ρ ≤ \binom{N}{⌊N/2⌋}2^{−N} ≍ N^{−1/2}`, extremal when
all `a_i` are equal — **Sperner's middle layer**. This is exactly the campaign's max-fibre problem
with `a_i = t ∈ μ_n`, and the `N^{−1/2}` is the one-loop constant.

**Inverse LO (Tao–Vu; Nguyen–Vu).** If `ρ(a)` is *large*, `a` must be almost entirely contained in a
**generalized arithmetic progression** of bounded rank and size. It is an existence statement: "there
is *some* GAP".

> ### **For `n = 2^v`, inverse LO is not existential — it is explicit.** Theorem 281-A says the *only* vanishing sums are antipodal pairs, so the only additive structure available in `μ_{2^v}` is the pairing. **The inverse Littlewood–Offord theorem for `2`-power roots of unity has a closed form: the GAP is the antipodal pairing, of rank 1, and there is nothing else.** That is strictly stronger than the general inverse theorems provide, and it is available *only* because `n` is a prime power — for `n` with two prime factors, Conway–Jones already gives other minimal relations.

This retro-explains a campaign observation: the crystal kept arriving independently from Sperner, from `b = 0` interference, from Lam–Leung, from the level-1 dyadic `σ`-algebra (R185, R186). **It is over-determined because there is literally no other structure to find.**

## 6. Cryptography and lattice hard problems

Write the certificate problem in its native form: `\;\sum_i r_i α^i ≡ 0 \pmod p` with `r` short and
sparse, `α` of order `n`. That is:

> ### an **SIS** instance — *Short Integer Solution* — with a **negacyclic/cyclotomic** matrix, i.e. **Ring-SIS over `ℤ[ζ_{2^v}] = ℤ[x]/(x^{n/2}+1)`**: the exact ring family on which NTRU, Kyber and Dilithium are built.

Three honest distinctions:

- Cryptography asks that short solutions be **hard to find**; the prize asks that sparse ones **not
  exist** (or be `𝔭`-avoidant). Existence versus findability — the prize needs the *stronger*, and
  unconditional, side.
- The relevant norm differs: crypto bounds `ℓ_2` (SIS/LWE), while R169-A proved the operative norm
  here is `ℓ_1`/`ℓ_0` — **sparsity, not shortness**. Sparse-SIS is a different and less-studied
  quantity, which is precisely why R170's `ℓ^2` route capped at `e^γ` (R279 §5: the Ridge–Lasso
  mismatch).
- What the prize would *give* cryptography, if proved: an unconditional statement that
  `ℤ[ζ_{2^v}]`-Ring-SIS has no sparse height-1 solutions below an explicit support — a structural
  fact about the deployed ring, not a hardness assumption.

> **So the prize's residue and post-quantum cryptography's foundation are the same lattice, examined with different norms and opposite intentions.** The campaign's `λ_1^2(\tilde{𝔭}) ≈ e^γ` and `\mathrm{Res}/p = 1` are measurements of that lattice.

## 7. Do cellular automata, Sierpiński and computation explain the open problem?

**What they explain — the radial face, completely.**

- `𝔽_2[ℤ/2^v] = 𝔽_2[u]/(u^{2^v})` is a chain ring (R186); the fold is an **additive cellular
  automaton** on it, and additive CA on such rings are **nilpotent** (Martin–Odlyzko–Wolfram) — which
  is *why* the fold recursion terminates exactly and loses nothing. R170's "power maps have smooth
  Julia sets" is the same fact at the archimedean place.
- **Pascal mod 2 = Sierpiński** (Lucas/Kummer: `\binom{a}{b}` is odd iff `b ⊆ a` bitwise), so the
  gasket is a *picture of the Boolean containment order* — the crystal's counting geometry. It fixes
  the `2`-adic valuations (`v_2\binom{128}{64} = 1`, so the list margin is odd) and nothing else.
- **Computation**: Gottesman–Knill (R276) plus linearity of the CA explain why *every attack ever
  found is enumerable in closed form*. The free objects are simulable because the free operations
  are linear.

**What they do not explain — and cannot.**

> ### The open problem is not in characteristic 2. Theorem 281-A settles char `0`; the CA/Sierpiński picture settles char `2`; **the residue is char `p`** — whether a coincidence modulo `𝔭` can imitate a structure that both other reductions forbid. R186 said it already: *"in char `p` the flag shatters into `2^v` character lines; the adversary's freedom and the certificate's rigidity are the two reductions of one `ℤ`-algebra."* The CA is one of those two reductions. **The open problem is the third fibre, and no amount of automaton theory reaches it.**

Verdict: **CA, Sierpiński and computability are the correct description of the radial face and a
complete explanation of why the free objects are what they are — and they are not, and cannot be, an
explanation of the remaining gap.** The gap is Corollary 281-C, and it is arithmetic.

## 8. Status

```
281-A   sum_i a_i zeta^i = 0 with a_i >= 0 and n = 2^v  <=>  a_i = a_{i+n/2}.  Two lines.
281-B   T subset mu_n has centre of gravity in mu_n u {0}  <=>  T is a crystal.  UNCONDITIONAL.
        => Open 174-A' ("pure and large => pullback") is PROVED at the archimedean place.
281-C   in F_p the only escape is  p-ideal | D(zeta),  D nonzero of height 1, support <= |T|+1
        => the downstairs gate reduces to the upstairs certificate. THE TWO GATES ARE ONE.
odd/exceptional  the unmatched leaf of the dyadic tree = the unit-modulus centre of gravity on
        the circle; P_T = (z-y_0) Q(z^2) splits angular from radial; the margin is one angular
        degree of freedom against a Gaussian of radial ones.
inverse LO  for prime-power n it is EXPLICIT, not existential: the only GAP is the pairing.
        Strictly stronger than Tao-Vu, and available only because n = 2^v.
crypto  the certificate is Ring-SIS over Z[zeta_{2^v}] -- the deployed post-quantum ring --
        but in the l^0/l^1 norm and asking non-existence rather than hardness.
CA/Sierpinski  explain the radial face completely (nilpotent additive CA => exact fold; Pascal
        mod 2 => the Boolean geometry and the 2-adic valuations; Gottesman-Knill => every attack
        enumerable). They do NOT explain the open problem, which lives in char p.
```

## Fences

281-A and 281-B are complete proofs as displayed, using only `[ℚ(ζ_{2^v}):ℚ] = 2^{v−1}` and
`ζ^{n/2} = −1`; the Conway–Jones/Lam–Leung citation is context for general `n`, not an input.
**281-B is a char-`0` statement**; the campaign's problem is in `𝔽_p`, and 281-C states the gap
exactly rather than closing it — nothing here proves the sparse-relation statement, and R173's
partial result (`m ≤ 40` outside density `2^{−9.3}`) remains the best on it. The claim that "the two
gates are one" is a *reduction*, not a proof of either. §5's inverse-LO statement is a corollary of
281-A for subset sums with `\{0,\pm1\}` coefficients; the general inverse-LO theorems concern
arbitrary real/complex coefficients and are not superseded — only the special case is. §6's
identification of the certificate with Ring-SIS is structural; the norm mismatch (`ℓ_2` versus
`ℓ_0/ℓ_1`) is stated because it is the whole reason the crypto literature does not already answer
this. §7's nilpotency and Lucas/Kummer citations are standard and flagged as recalled.

**The prize is not proved.** But the downstairs classification is now a theorem in characteristic
zero with a two-line proof, and everything that remains of it is a single arithmetic question about
whether one prime of `ℤ[ζ_{2^v}]` can divide a sparse polynomial of height one — the same question
the campaign has been carrying, from the other side, since round 111.
