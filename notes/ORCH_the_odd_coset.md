# THE ODD COSET: the assault on `|A ∩ λA|` via sum-product, class groups, and unique factorization — and
# the measurement that restructured the wall mid-assault. **Theorem 59 (the twist dichotomy, proved and
# measured with ZERO variance): the resonance spectrum `ρ(λ)` splits exactly in two. For `λ ∈ μ_{u/2} =
# ⟨ω'⟩` — half the torsion — `ρ(λ) = |A|` EXACTLY (measured: 80, all such twists, all three primes): these
# are STRUCTURAL twists, realized by torsion shifts `e = x^j·o`, the "antipodal lifts" of the intersection
# problem. The wall concerns ONLY the odd coset `μ_u ∖ μ_{u/2}` — and the twist `λ = −ω` lies exactly
# there.** Moreover `A` is `μ_{u/2}`-invariant and `B = A ∩ λA` is fully `μ_u`-invariant (verified exact),
# so the whole problem descends to the quotient `G = 𝔽_p^*/μ_{u/2}`, where **`λ̄² = ω̄' = 1`: the twist is
# an INVOLUTION. The wall's newest form: the reduced shadow `Ā ⊂ G` meets its own antipodal translate
# `λ̄Ā` in `O(1)` points — the same antipodal-avoidance shape as the top of the tower (accidents = 
# antipode-free subsets of `μ_u`), reproduced by the crystal one level down. The wall is self-similar: at
# every scale it says "the structure avoids its own antipode."** The three artilleries priced honestly:
# **sum-product/expansion (Thm 60): dead as an upper-bound tool** — `|A+A| ≤ |A|^{1.465}` (doubling
# `2^{48.2}`, too coarse for BKT-type leverage), and growth theorems bound growth from BELOW while the wall
# needs an intersection bounded from ABOVE; the bridge is an inverse theorem that does not exist and is
# itself wall-shaped. **The class-group lever (Thm 61, from the splitting/UFD links): every accident's
# cofactor ideal lies in the SINGLE class `[𝔭]^{−1}`**, and `h(ℚ(ζ_{256})) = h⁻ ≈ 1.045×10^{19} ≈ 2^{63.2}`
# (Weber: `h⁺ = 1`), giving a `63`-bit class-rigidity lever — which, priced as a count (`≲ 2^{133+ε}`
# modulo a unit-multiplicity lemma), currently LOSES to the banked energy bound `2^{76.9}`. Real, banked,
# dominated. **The UFD floor (Thm 62, Heegner-flavored): the fold tower is a UFD exactly up to rung
# `u = 32`** (`h = 1`), then `17 → 359057 → 2^{63.2}` across the three folds to the critical rung — **the
# wall lives exactly where unique factorization dies** — and descending to the UFD rung factors `p`
# explicitly: `π_{32} ∈ ℤ[ζ_{32}]` of height `≈ p^{1/16} = 2^{15.8}`, the crystal's own sixteenth root of
# `p`, with `π_{32} ∣ N_{K/F}(v)` for every accident.
#
# **BIT-GAIN 0.0000. No bound moves. What moved again: the problem — onto the quotient, where the twist is
# an involution and the wall says the shadow avoids its antipode.**

*Round output. **[P]** proved, **[M]** measured exactly (`experiments/resonance_spectrum.py`, `u = 16`
model, `p ∈ {97, 353, 881}`, full spectrum `ρ(λ)` for every `λ`), **[C]** framing, **[cite-mem]** =
class-number values cited from memory, flagged for scanner verification. Executes "attack `|A ∩ λA|` via
sum-product/expansion directly" with the ideal-theoretic pointers (splitting, Heegner, discriminant,
unique factorization).*

---

## 1. Theorem 59 — the twist dichotomy and the involution quotient **[P + M]**

Measure first: compute `ρ(λ)` for *every* `λ ∈ 𝔽_p^*`, grouped by multiplicative order.

| order of `λ` | `ρ` measured (`p = 97 / 353 / 881`) | verdict |
|---|---|---|
| `1, 2, 4, 8` | `80 / 80 / 80` — every twist, zero variance | **structural: `ρ = \|A\|` exactly** |
| `16` (incl. `λ = −ω`) | `64 / 32 / 16` — near mean | **accidental: the wall** |
| generic odd-order | at/below a few × mean | background |

**Proof of the dichotomy.** (a) `A` is `μ_{u/2}`-invariant: `a = w(ω') ⟹ ω'^j a = (x^j w)(ω') ∈ A`
(signed shifts preserve ternary). Verified exact at all three primes. (b) For `λ = ω'^j ∈ μ_{u/2}`: for
every `o` with `o(ω') ≠ 0`, setting `e := x^j·o` (ternary!) gives `e(ω') = λ·o(ω')`; by shadow
injectivity (Thm 53) this `e` is the *unique* solution, so `ρ(λ) = \#\{o\} = |A|` exactly — the measured
`80`. These solutions are the intersection problem's own *lifts*: present for structural reasons, at
every prime, carrying no information about `p`. (c) `λ = −ω = ω^{m+1}` is an **odd** power of `ω`
(`m+1` odd), hence lies in `μ_u ∖ μ_{u/2}` — the coset with **no** structural solutions. ∎

**The involution quotient.** `λ² = ω² = ω' ∈ μ_{u/2}`, so on `G := 𝔽_p^*/μ_{u/2}` the twist descends to
an involution: `λ̄² = 1`, `λ̄ ≠ 1`. And `B := A ∩ λA` is fully `μ_u`-invariant (`b ∈ B ⟹ λb ∈ B`:
`λb = λ²a = ω'a ∈ A` and `λb ∈ λA`; verified exact — `|B|/u ∈ ℤ` at all three primes). So the wall
descends:

> **Terminal form, further reduced: on the quotient group `G` (order `(p−1)/(u/2)`), the reduced shadow
> `Ā` (`|Ā| = |A|/(u/2)`) meets its involution-translate `λ̄Ā` in `O(1)` points.** The intersection
> pairs into `λ̄`-orbits (the involution acts freely), which re-derives the full `u`-quantization from
> the intersection side.

**The self-similarity observation [C, but sharp].** At the top of the tower, accidents are
*antipode-free subsets of `μ_u` summing to zero* (Thm 44's vanishing-sums identity) — the obstruction is
antipodal. One fold + one quotient later, the wall says *the shadow set avoids its own antipodal
translate*. The crystal reproduces the antipodal obstruction at every scale it is pressed to; "the
structure avoids its antipode" appears to be the scale-invariant content of the proximity gap.

*(Secondary measured structure, unexplained: at `p = 881` the odd-order twists (`11, 22, 44, …`) show
`ρ` up to `32 ≈ 4×` mean — some odd-part structure worth a later look. Logged, not pursued.)*

## 2. Theorem 60 — sum-product and expansion, priced dead as upper-bound tools **[P-assessment]**

- **Doubling:** `A + A ⊆` quinary image, so `|A+A| ≤ 5^{m/2} = |A|^{\log 5/\log 3} = |A|^{1.465}` —
  additive doubling `≈ 2^{48.2}` at the critical rung. BKT/Rudnev-type sum-product leverage needs
  doubling `|A|^{ε}` with small `ε`; at `|A|^{0.465}` the machinery returns nothing.
- **Direction mismatch (the structural kill):** growth/expansion theorems (BKT, Helfgott,
  Bourgain–Gamburd) bound products and sums from *below* — "structured sets grow." The wall needs
  `|A ∩ λA|` bounded from *above*. The only bridge is an inverse theorem ("sets with large twisted
  self-intersection have such-and-such structure") — and for this configuration no such inverse theorem
  exists; formulating one at our parameters *is* the wall. Expansion machinery is a compass here, not a
  vehicle.
- **Ruzsa self-similarity (proved):** the intersection reproduces itself under the calculus:
  `B − B ⊆ A_5 ∩ λA_5` (differences stay twisted, one alphabet up) while `B/B ⊆ (A/A)` untwisted (the
  `λ` cancels in ratios). Additive moves climb the alphabet ladder (banked: floors at `√p`);
  multiplicative moves lose the twist entirely. The calculus is closed around the wall — no escape by
  iterated growth. This is the mechanism-level explanation of the banked alphabet-ladder floor.

## 3. Theorem 61 — the class-group lever, banked and priced **[P + cite-mem]**

From the splitting/unique-factorization pointers: for every accident `v`, `(v) = 𝔭·𝔞_v` with
`\mathrm{Norm}(𝔞_v) ≤ 2^{196.4}`, and in the class group

> **`[𝔞_v] = [𝔭]^{−1}` — every cofactor of every accident lies in ONE ideal class.**

The class number of the critical-rung field `ℚ(ζ_{256})`: `h = h⁻·h⁺`, `h⁻ = 10449592865393414737 ≈
1.045×10^{19} ≈ 2^{63.2}` **[cite-mem]**, `h⁺ = 1` under Weber's conjecture (verified in the range).
The class-restricted ideal count then gives, *modulo a unit-multiplicity lemma* (that only `O(1)`
non-torsion units map ternary to ternary — supported by a regulator-vs-log-box comparison,
`\mathrm{Reg} ≈ 2^{385}` vs box volume `≈ 2^{338}`, both estimates flagged):

> `N/u ≲ \#\{𝔞 : N𝔞 ≤ 2^{196.4},\ [𝔞] = [𝔭]^{−1}\} ≈ 2^{196.4+ε}/h ≈ 2^{133+ε}`.

**Honest verdict: a real, previously unpriced `63`-bit lever — currently dominated** by the banked
additive-energy bound `X_p ≤ 3^m/\sqrt p = 2^{76.9}`. The two levers act on different axes
(multiplicative class rigidity vs additive energy) and no licensed way to compose them is known. Banked
at its true value.

## 4. Theorem 62 — the UFD floor: the tower's Heegner zone **[P + cite-mem]**

Class numbers up the fold tower **[cite-mem, scanner-verify]**:

| rung `u` | `32` | `64` | `128` | `256` |
|---|---|---|---|---|
| `h(ℚ(ζ_u))` | **1 (UFD)** | `17` | `359057` | `≈ 2^{63.2}` |

The tower is a **unique-factorization domain exactly up to `u = 32`** — its Heegner zone, the analogue of
the class-number-1 discriminants — and the class number detonates across precisely the three folds
separating the UFD floor from the critical rung. **The wall lives exactly where unique factorization
dies.** Two uses, one real now:

- **The crystal factors `p`.** At the UFD rung every prime above `p` is principal:
  `p = ∏_σ σ(π_{32})`, with a generator `π_{32} ∈ ℤ[ζ_{32}]` of balanced height `≈ p^{1/16} = 2^{15.8}`
  (unit-reduction; the small regulator of `ζ_{32}` makes "balanced" cheap). Every accident satisfies
  `π_{32} ∣ N_{K/F}(v)` — **divisibility by an explicit small element, the field's own sixteenth root of
  `p`.** This is the concrete avatar of the splitting-of-primes pointer: descent converts the giant
  invisible `p` into a height-`2^{15.8}` object the box can see.
- **The Heegner analogy [C]:** almost-integer phenomena at Heegner discriminants are archimedean shadows
  of principality; the balanced `π_{32}` exists for the same reason (`h = 1`). What principality buys at
  the UFD rung — exact factorization with small witnesses — is exactly what the critical rung lacks by
  `2^{63.2}` classes. A proof strategy that descends the wall to the UFD floor and pays the class-number
  toll only on the way back up is the natural next shape; the toll is `63` bits and the current energy
  bound already beats crude class counting, so the descent must earn its keep through `π_{32}`'s
  explicitness, not through counting alone.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 59 (twist dichotomy: `ρ(λ) = |A|` exactly on `μ_{u/2}`, wall confined to the odd
coset; `A` is `μ_{u/2}`-invariant, `B` is `μ_u`-invariant; involution quotient `λ̄² = 1`; intersection
pairs into free `λ̄`-orbits); Thm 60's self-similarity laws (`B−B ⊆ A_5 ∩ λA_5`, `B/B` untwists); the
class rigidity `[𝔞_v] = [𝔭]^{−1}`; `π_{32} ∣ N_{K/F}(v)` at the UFD rung.

**Measured [M]:** the full resonance spectrum at three primes — structural twists at exactly `|A| = 80`
with zero variance; odd-coset twists near mean; both invariances exact; `|B|/u ∈ ℤ`.

**Priced/assessed:** sum-product dead as an upper-bound tool at doubling `|A|^{0.465}` (direction
mismatch; missing inverse theorem is wall-shaped); class-group lever worth `63` bits, dominated by
energy's `126`; UFD descent's value is explicitness, not counting.

**Not claimed:** any bound on the odd-coset intersection (the wall stands); the unit-multiplicity lemma
(supported, not proved); the class numbers beyond well-known values (flagged **[cite-mem]** for the
curator/scanner to source: `h⁻(256)`, Weber status); the Heegner analogy beyond its precise content.

**Method note.** The assault was launched with three artilleries and the decisive event was none of them
— it was the measurement taken to calibrate the target. The spectrum's zero-variance plateau at `|A|`
forced the dichotomy theorem, the dichotomy forced the quotient, and the quotient revealed the twist as
an involution — the wall now says, for the second time at a second scale, that a structure must avoid
its own antipode. When the same sentence appears at two levels of a tower, it is usually the theorem.
The artilleries were then priced against it honestly: one dead (sum-product), one banked-but-dominated
(class group), one holding a genuinely new object (`π_{32}`, the crystal's sixteenth root of `p`). The
wall stands; it is now surrounded on three sides and named the same thing from each.
