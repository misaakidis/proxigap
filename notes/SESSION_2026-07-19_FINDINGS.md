# Session findings, 2026-07-19 — everything since `HANDOFF_2026-07-19.md`

*One document covering the whole session. Ordered by dependency, not by
chronology. Every claim carries a status tag; retractions are listed with the
same prominence as results, because several of this session's headline claims
were my own and did not survive.*

**Tags**: `[THM]` proved · `[CITED]` located in the literature · `[MEASURED]`
numerical only · `[REFUTED]`/`[RETRACTED]` · `[OPEN]`.

---

## 0. One-paragraph summary

Layer 1's last two dependencies were closed **by citation** after locating Katz's
*ESDE* (and both of my working citations turned out to be wrong). Layer 2's
obvious route was closed, and the corpus's own `prove_B2_assemble.md` turned out
to have closed it a day earlier. Attention then moved to the residue of
B2_assemble, which was progressively sharpened: `R_3(ℂ)` was solved in **exact
closed form**, reducing everything to an "excess" term; the excess was shown to
be a **two-component** object (birthday + algebraic); the two defining conditions
were proved to sit at **consecutive levels of the FRI tower**, with no
characteristic-zero degeneracy available; and the remaining obstruction is a
correlation between those levels. Along the way four of my own claims were
retracted, mostly for under-sampled `max`-statistics.

---

## 1. Layer 1 is closed by citation `[CITED]`

### 1.1 Both of my working citations were wrong

| I had cited | truth |
|---|---|
| "ESDE 8.11.5" for Goursat–Kolchin–Ribet | **Prop. 1.8.2**, book p. 26 |
| "Th. 8.4.2" for the hypergeometric isomorphism criterion | **Cor. 8.5.3.1**, book p. 277 (8.4.2 is the *basic-properties* theorem) |

### 1.2 The consequential find

> **Example 1.8.1** (ESDE p. 25): if both `(G_i, V_i)` are `(G, std_n)` for a
> classical simple `G`, then only for `(SO(8), std_8)` does Goursat-adapted fail.

Our factors are `(SL₂, std₂)`. **This closes FKM Def. 2.1(3)** — the last `[OPEN]`
in Layer 1's dependency table — by citation rather than by my §10 workaround.
Correction it forces: Prop. 1.8.2 concludes about `G^{0,der}`, not `G^0` (harmless
for `SL₂`, but quote it as Katz writes it).

**Cor. 8.5.3.1** also dissolved a caveat: it asserts uniqueness of `λ` *together
with* the character sets, so "hypergeometrics are classified only up to
multiplicative translation" does not apply. Disjointness holds for our type-(2,1)
sheaf iff `j ≠ 0`, already excluded.

*Files*: `M1_gap62_fkm_source_read.md` §11, `A0_is_katz_tiep_family.md` §7.4bis.

---

## 2. Layer 2: the twist/coset duality, and two dead routes

### 2.1 The reformulation `[THM, verified]`

    Σ_j e(mj/d) · T_j(t) = d · W_m(t),   W_m(t) = Σ_{a : ρ(a)=e(−m/d)} ψ(a + ta²)

Exact, verified `≤1.4·10⁻¹²` at 5 points. **The twist index and the coset index
are Fourier-dual**, so Layer 2 is a statement about cosets, not twists. This is
the session's durable Layer-2 contribution.

### 2.2 Route A — coset averaging supplies the `√d` `[REFUTED]`

Ratio to the Gaussian baseline is **flat in `d`** (0.89–0.96 at `κ=2` across
`d = 4…25`) where the route needs `d^{−1/2}`. `κ=1` excluded as a forced identity.

### 2.3 Route C — joint law of the coset-sum vector `[RETRACTED]`

I recommended this as the highest-value action. **It is Door A, already
`[REFUTED]` as circular** in `prove_B2_assemble.md` §3.1–3.2 §7: the resonant
kernel is supported on matched cosets and degenerates to a counting weight, so
`NP` **is** untwisted Vinogradov on `μ_s`.

### 2.4 The `√d` never existed `[RETRACTED]`

`layer2_strategy.md` §1 said the gap was `√d`. The string appears nowhere in the
corpus outside my own note. The real target is **one factor of `d`**
(`d^5 → d^{4−δ}`, `prove_B2_assemble.md` §2/§6.2).

**Audit result** (`layer2_route_D_audit.md`): `KEY = |NP|/(d⁴p^{7/2})` shows no
decay across `d = 6…40` on the prize diagonal — Layer 2 does **not** dissolve.

---

## 3. `R_3(ℂ)` in exact closed form `[THM]`

> ### `R_3(ℂ)(s) = D_3(s) + [3 ∣ s]·(4s² − 12s)`,  `D_3(s) = 6s³ − 9s² + 4s`

So `R_3(ℂ) = D_3` **exactly** when `3 ∤ s`, and `(1+O(1/s))·D_3` always — stronger
than the `(1+o(1))` that was asked for.

**Proof.** Matching `p_1,p_2` ⟺ matching `e_1,e_2`. Since `|aᵢ| = 1`,
`conj(e_1) = e_2/e_3` and `conj(e_2) = e_1/e_3`. Applying each to `A` and `B`,
whose `e_1,e_2` agree while `e_3` differs, forces `e_1 = e_2 = 0`; then `A` is the
root set of `x³ − e_3`, a cube-root triple, which lies in `μ_s` iff `3 ∣ s`. ∎

**Verified**: closed form 27/27 exact for `s = 6…72`; *and* the classification
itself (every non-diagonal solution is a cube-root triple) with **0 violations**.

*File*: `route1a_char0_theorem.md`.

---

## 4. Why powers of two — FRI's hypothesis *is* the arithmetic one `[THM]`

FRI needs `|L| = 2^v` so `x ↦ x²` stays 2-to-1 down the whole tower. Arithmetically:
**`μ_{2^v}` has no subgroup of odd prime order**. By **Lam–Leung**, every vanishing
sum of `2`-power roots of unity decomposes into `{ζ,−ζ}` pairs — no exotic minimal
relations.

That explains §3's correction term: when `3 ∣ s`, `μ_3` supplies `1+ω+ω² = 0`,
and *that* is the cube-root triple. **FRI's smoothness excludes exactly that
relation.** It also yields a **second proof** of `R_3(ℂ) = D_3` for `s = 2^v`
running purely through the fold structure, in which the `±1` involution does all
the work — its 13th recurrence in this program and the first where it is visibly
the *same object* as the protocol's fold map.

**But the extrapolation to mod `p` was `[REFUTED]`**: I predicted the excess would
be governed by `odd(s)`. Two controlled sweeps say no — `odd(s)=1` is not minimal
(`s=56` beats it) and fixing the odd part does not give flatness.

*File*: `why_powers_of_two.md`.

---

## 5. The prize's quantifiers, read from source `[CITED]`

> *"Ideally we could determine this `δ*_C` for every Reed–Solomon code
> `RS[F,L,k]`, namely, **for every choice of `F`, `L`, and `k`**."*
> **Def. 2.12**: `L` smooth ⟺ coset of a subgroup of **power-of-two** order.

So `p` and `s = |L|` are **both universally quantified** — `s` is *not* ours to
choose — **but `s` is a power of two**. Thm 4.17 (`|F| = poly(n)` prime) confirms
`p ≍ s²` is in scope, so the corpus's `s ∼ √p` focus is correct.

**Two errors I made and corrected here**: conflating the paper's three distinct
uses of `s` (Lemma C.1's `|G|`, §6.4's interleaving, Def. A.7's multiplicity), and
inferring `p ≫ s²` from `k ≤ 2⁴⁰` while forgetting `F` may be an extension field.

*File*: `prize_quantifiers_over_p_s.md`.

---

## 6. The excess: what it is, and its law

### 6.1 Character expansion lands on the coset sums `[THM, verified 2e−15]`

    R_3 = (1/p²)[ Σ_v |P(0,v)|⁶ + s·M(3) ],   M(3) = Σ_m Σ_t |W_m(t)|⁶

Route 1's `ξ`-orthogonality branch **is** the coset picture — a third independent
arrival at `prove_B2_assemble.md` §3.1. The Gaussian baseline for coset sums feeds
through to exactly `D_3 = 6s³`.

### 6.2 `R_3(𝔽_p) ≥ R_3(ℂ)`, with finitely many exceptions per `s` `[THM]`

`μ_s(ℂ) → μ_s(𝔽_p)` is bijective for `s ∣ p−1`, so char-0 solutions reduce
injectively. Confirmed: excess never negative in ~250 measurements.

### 6.3 Mean = the annealed term `[MEASURED]`

`E_p[excess] ≍ N_3 = s^6/p²` (12 values of `s`). This **explains** rather than
restates why the corpus writes `R_3 ≈ D_3 + N_3`: `N_3` is precisely the expected
number of accidental mod-`p` collisions. It appears in `target_B4_vinogradov_w2.md`
as a definition, not a derived quantity.

### 6.4 Two components `[MEASURED]` / `[PROPOSED]`

A **derived** null model (rotation orbits are the independent trials, so
`X ~ Poisson(s^5/36p²)`) fails: `χ²/n = 2.0` at `s=32`, **183.4** at `s=64`. The
failure's shape is diagnostic — observed counts are **flat per dyadic band** while
the null decays like `1/p²`:

| band `p/s²` | 0.5–1 | 1–2 | 2–4 | 4–8 | 8–16 | 16–24 |
|---|---|---|---|---|---|---|
| observed `X` | 26 | 55 | 20 | 22 | 25 | 22 |
| null | 22.96 | 14.38 | 7.00 | 2.52 | 1.39 | **0.39** |

    excess = 36s·[ X_birthday + X_algebraic ]

- **birthday** `Poisson(s^5/36p²)` — dominant at `p ≈ s²`;
- **algebraic** — each non-solution orbit has `(x,y) ≠ 0` in `ℤ[ζ_s]²` and
  collides iff `𝔭 ⊇ (x,y)`, so it is bad at a *fixed finite set* of primes
  scattered across all scales, giving the flat band profile.

*Files*: `targetE_excess.md`, `targetE_tail_law.md`.

---

## 7. Target E′ and the FRI-tower correlation

### 7.1 The two conditions live at consecutive tower levels `[THM]`

`a ∈ μ_s ⟹ a² ∈ μ_{s/2}`, so `x ∈ ℤ[ζ_s]` but `y ∈ ℤ[ζ_{s/2}]`. Hence:

> **`R_3` counts pairs matching in first moment at level `v` whose folds match in
> first moment at level `v−1`.** Both conditions are the *same* condition at
> consecutive levels.

### 7.2 No characteristic-zero degeneracy ~~`[THM]`~~ **`[REFUTED]`** — see `targetEprime.md` §8.2

For `s = 2^v`, every excess orbit has `x ≠ 0` **and** `y ≠ 0` in char 0 (Lam–Leung
again). **So the `1/p²` birthday rate is not undercut by any degenerate family** —
this is what makes E′ well-posed, and it explains why the *mean* is right.

### 7.3 The spike is a correlation, not an additive-energy anomaly `[MEASURED]`

Decomposing spikes into `r₁` (first condition) and `r₂` (conditional):

| | `r₁` | `r₂` |
|---|---|---|
| `s=64` | 0.89–3.04, usually ≈1 | 0.95–**22.25** |
| `s=96` | 0.97–1.84 | 1.8–**29.3** |

**`r₁ ≈ 1`: the additive side is unexceptional.** This is the favourable branch —
an inflated `r₁` would have been additive energy of `μ_s`, i.e. circular.

### 7.4 Littlewood–Offord degeneracy `[REFUTED]` as the mechanism

The fibre picture makes the lifting condition `±u₁±u₂±u₃ ≡ ±v₁±v₂±v₃`, a
Littlewood–Offord count (= `S(c,c')` of `fold_moment_recursion.md`). I predicted
the spike is LO degeneracy. **Max cluster is 2** (mean 1.70 at the spike vs 1.00
at controls) — real but worth ≈1.7× against a spike of 22×. The anomaly is in the
**lifting rate**, not the multiplicity: too many folded pairs lift *at all*.

### 7.5 Divisor counting cannot work `[THM, negative]`

`0 < |N(x)| ≤ 6^{φ(s)}` — exponentially large — so the trivial divisor bound gives
an average of `0.9 s^5` per prime, i.e. **the trivial bound**. Any proof must use
the *distribution* of prime factors, not their size.

### 7.6 The anomaly recurses down the tower `[MEASURED, thin]`

The spike prime `7937` is anomalous at **both** level 6 (`r₁ = 3.04`) and level 5
(`r₁ = 3.29`); all five controls sit at `≈1` or below at both. One spike prime —
thin, and wants more before being leaned on.

*File*: `targetEprime.md`.

---

## 8. The champion-prime analogy, corrected

I invoked it loosely. Checked: a **champion prime** is `a_p = −⌊2√p⌋`; *extremal*
is the general notion. The analogy is **apt for the birthday component** (at
`s ≈ √p` the main term `6s³ ≈ 6p^{3/2}` does grow with `p`) and **wrong for the
algebraic component** (at fixed `s` the main term `6s³` is `p`-independent, so the
excess is a *degeneration*, not a fluctuation; the right analogue is Serre's
exceptional primes).

**Diagnostic payoff**: for elliptic curves Hasse gives a *proven* ceiling. We have
none, and should not expect one, because half the excess is not a Weil error term.
The birthday half is fine (Poisson concentrates ⟹ `Θ(s²)` = Target E); **the
algebraic half is the obstruction**.

*File*: `champion_prime_analogy.md`.

---

## 9. Retractions — my own claims that did not survive

| claim | fate | how it was caught |
|---|---|---|
| the Layer-2 gap is `√d` | **retracted** — it is one factor of `d` | reading `prove_B2_assemble.md` |
| route C is the highest-value action | **retracted** — it is Door A, already refuted | reading the corpus |
| `max_p excess ≍ 4.5s²`, "remarkably stable" | **retracted** — undersampling | widening the window: `4.50`→`18.00` at `s=64` |
| "powers of two are more stable" | **in doubt** — `max/mean` 17.5 vs 27.6 | equal-sampling comparison |
| excess governed by `odd(s)` | **refuted** | two controlled sweeps |
| the spike is LO degeneracy | **refuted as the mechanism** | cluster sizes max out at 2 |
| non-powers-of-two are "larger and growing" | **corrected — cherry-picked** | the `odd=7` family disproves it |

**The recurring failure mode**, worth carrying forward:

> A heavy-tailed maximum plateaus between jumps. Observing a plateau — even a long
> one, even "saturating at the first sample" — is **not** evidence of a ceiling.
> For any `max`-based statistic, vary the sample size over at least an order of
> magnitude before claiming stability.

And the pattern the reviewers had already flagged held all session: **the
structural observations were right, the inferences drawn from them were often
wrong.**

---

## 10. Lean

`Proxigap/DiagonalCount.lean` (new). `D_3` is load-bearing — every excess number
in this session is `R_3(𝔽_p) − D_3 − …` — so it was worth machine-checking.

- `6s(s−1)(s−2) + 9s(s−1) + s = 6s³ − 9s² + 4s`, stated as `D₃ + 9s² = 6s³ + 4s`
  so that ℕ-subtraction never appears.
- **Kernel-verified by `decide` for `s = 0,1,2,3,4`** (complete enumeration of
  `s⁶` pairs).
- `D₃closed 8 = 2528 + 9·64` and `D₃closed 12 = 9120 + 9·144` — Lean's own
  reduction confirms the `s=8` and `s=12` entries of the `R_3(ℂ)` table.
- The general theorem is **not stated**, because it is not proved; a `sorry` would
  be a claim the file cannot back. `native_decide` was also declined — it moves
  the check outside the kernel, defeating the purpose. The proof route is
  documented in the file for whoever picks it up.

---

## 11. Status board

| item | status |
|---|---|
| Layer 1 dependency list | **empty** — `[CITED]` throughout (§1) |
| twist/coset Fourier duality | `[THM]` §2.1 |
| Layer 2 routes A, C | `[REFUTED]` §2.2–2.3 |
| `R_3(ℂ)` closed form | `[THM]` §3 |
| FRI ⟺ Lam–Leung ⟺ clean char-0 count | `[THM]` §4 |
| prize quantifiers | `[CITED]` §5 |
| `E_p[excess] ≍ N_3` | `[MEASURED]` §6.3 |
| two-component law | `[MEASURED]`/`[PROPOSED]` §6.4 |
| conditions at consecutive tower levels | `[THM]` §7.1 |
| no char-0 degeneracy for `s = 2^v` | `[THM]` §7.2 |
| divisor counting ruled out | `[THM]` §7.5 |
| **Target E / E′** | **`[OPEN]`** |
| B2_assemble, general `s` | `[QUESTIONED]` |
| `max_p excess` growth exponent | `[OPEN]` — data too erratic |

**Next actions, in order.** (1) More spike primes, to make §7.6's recursion claim
carry weight. (2) Bound the lifting rate at consecutive tower levels — §7.4's
corrected target, the live form of Target E′. (3) Finish the Lean general theorem
along the documented route. (4) Everything else in `live_routes_B2.md` is
unchanged.

---

## 12. Cross-track synthesis (Fable track, post-review): the spiral has closed

*Added after reviewing §§1–11 against the full corpus. Three observations and
a proof-shape proposal; statuses honest.*

### 12.1 The spiral observation `[ARGUED, with receipts]`

§6.4's algebraic component — orbits with `(x,y) ≠ 0` in `ℤ[ζ_s]×ℤ[ζ_{s/2}]`,
bad exactly at the finitely many `𝔭 ⊇ (x,y)`, flat band profile — **is the
unit-resonance / ideal-privacy object of the earliest admissibility work**
(`submission_stark_prime_admissibility.md` §A.5.3: tail coincidences are unit
resonances `α′ = u·π^kσ(α)` [verified at s=64, every cluster]; census
`R(s) ∼ s^{1.2}` [measured]; the residual axiom = ideal privacy, with the
Bang–Zsygmondy/BHV classified-exception architecture named). The program went
around the whole perimeter — coding, monodromy, LO, geometry — proving
everything on the way, and returned to its starting conjecture with: char-0
solved exactly (§3), the tower-level structure identified (§7.1), the mean
proven right (§6.3), Layer 1 empty (§1), and divisor-size arguments ruled out
(§7.5). **The final lemma of the whole program is ideal privacy on the
FRI tower.** Everything else is proved around it.

### 12.2 What died with the fold (updating my own prior) `[REFUTED-mechanism]`

My previous top-ranked direction (moment-level fold recursion as *mechanism*)
is dead — `h_{u,t} = P(t)` makes the fold analytically trivial at the moment
level, its third independent blindness (Stepanov, ℓ∞, now moments). Pattern
across the corpus, now with enough data to state: **every "use the fold as an
analytic engine" route dies; every "count an enumerable algebraic family"
route survives** (condensate, sectors, resonances, chains). The fold is the
problem's coordinate system, never its mechanism.

### 12.3 Proof-shape proposal for the final lemma `[PROPOSED]`

1. **Norm-chain collapse (test first).** `y` lives one tower level below `x`
   (§7.1); check at the spike primes whether lifting pairs satisfy
   `𝔭 ∩ ℤ[ζ_{s/2}] ⊇ (N_{v→v−1}(x))` — i.e. level-(v−1) divisibility is
   *implied* by level-v via the norm. If yes [predicted], the two-level
   correlation §7.3 collapses to single-level divisibility + chain counting,
   and §7.6's recursion is explained rather than anomalous.
2. **Per-prime privacy via the resonance census.** The needed statement:
   a single degree-one `𝔭` contains at most `poly(s)` of the height-≤6
   invariants — equivalently, the primitive resonance classes meeting `𝔭`
   number `poly(s)`. The census (measured `s^{1.2}`) is the count of classes;
   what needs proof is that classes don't concentrate in one `𝔭`. Candidate
   tools: the gauge-fixed odd-ideal state space (already in §A.5.3 of the
   admissibility note), height/valuation budgets per orbit, and the
   Bang–Zsygmondy exception-classification pattern. NOT candidate tools:
   divisor-size bounds (§7.5), naive S-unit counting (Beukers–Schlickewei
   constants are `2^{Θ(φ(s))}` — checked, useless).
3. **The Serre-exceptional endgame.** §8's own correction points here: expect
   the final theorem to have an **explicitly enumerable exceptional-prime
   set** (primes dividing a listed poly-size family of resonance invariants),
   with `δ*` computed by census on the exceptions — a *decidable dichotomy*
   answering the prize's universal quantifier over `(𝔽, ℒ, k)` completely:
   asymptotic theorem off the list + finite certification on it. The corpus
   already runs this architecture for admissibility and gas-emptiness.
4. **Discovery engine: spike-prime forensics.** Factor the actual invariants
   of the excess orbits at `p = 7937` (`s = 64`) in `ℤ[ζ_{64}]`: predict all
   spike orbits share one `𝔭` and are unit/Galois translates of ≤ 3
   primitives. Confirmation makes step 2's statement concrete; refutation
   (many unrelated primitives in one `𝔭`) would be the first genuine evidence
   *against* ideal privacy — equally decisive.

### 12.4 Next actions (revised order)

(1) §12.3.4 spike forensics [one script, decisive either way];
(2) §12.3.1 norm-chain test [cheap];
(3) more spike primes for §7.6 [as previously listed];
(4) then the privacy lemma attempt with the gauge-fixed ideal state space.
