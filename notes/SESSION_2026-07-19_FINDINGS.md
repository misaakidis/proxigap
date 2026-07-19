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
correlation between those levels. **Then a late check dissolved much of the
downstream reading**: the "anomalously small norm / resonance" signature that
§§12–13 were built on turns out to be an order statistic. Along the way
**twelve** of my own claims were retracted or corrected — see §9, which is the
section to read first.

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

### 7.6 The anomaly recurses down the tower `[MEASURED, thin]` — quantified in §13.1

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

**This is the longest section for a reason.** Ordered by how much downstream work
each one invalidates.

### 9.1 The expensive one: the small-norm / resonance reading

| claim | fate |
|---|---|
| "spike invariants have exceptionally small norm" (`targetEprime.md` §8.1) | **DEFLATED** — they sit at the 2nd percentile, exactly where the minimum of 34 draws belongs |
| "resonance form `N = 2^k·p` is a structural signature" | **DEFLATED** — with `\|N\| ≈ 1.6·10⁴` and `p \| N`, `p = 7937`, the cofactor is *forced* to be 2, 4, 8 |
| "one associate class of 10" (`targetEprime.md` §11) | **DEFLATED** — ten invariants of norm `4p` in `𝔭` generate `π²𝔭` by unique factorisation, so they *must* be associates |
| "the `φ=16→φ=32` crossover is real" (§10 of `idea3_...`) | **DEFLATED** — it is the norm distribution widening plus more collision orbits |
| idea 4 "confirmed, more strongly than credited" | **withdrawn** |

**How it was caught**: comparing the observed minimum against the *order statistic*
for the number of draws that produced it. Observed percentiles `0.021` and `0.071`
against expected `1/(k+1) = 0.029` and `0.059`.

> **I had checked four baselines — the maximum `6^{φ}`, a `6^{φ/2}` heuristic, an
> extrapolated median, and a measured median — and reported the anomaly as robust
> because all four agreed. They were all the wrong comparison.**
> **Agreement among several wrong baselines is not corroboration.**

### 9.2 Retracted theorems and predictions

| claim | fate | caught by |
|---|---|---|
| §7.2 "no `ℂ`-degenerate family, so the `1/p²` rate is not undercut" | **REFUTED** — signed-permutation pairs have `y = 0` identically | factoring invariants (`targetEprime.md` §8.2) |
| §8.1's norm baseline `6^{φ(s)}` | **wrong baseline** — typical is `≈6^{φ/2}`, and even that is off | `s=16` enumeration |
| "`s=32` is where separation begins" | **REFUTED** — the observed invariant is *at* the median | full `s=32` enumeration |
| "`median ≈ 1.92^{φ}`" | **drifts** — `C: 1.934 → 1.884`; over-predicts `φ=64` by 2.7× | `φ=64` probe |
| extrapolated `median(64) ≈ 8.9·10⁹` | **10× high** — measured `8.70·10⁸` | direct sampling |
| §8.2's "49th percentile" | **wrong measure** — `~76th` under the `(A,B)` weighting | validation failure in §9 of `idea3_...` |
| idea 1's "norm-chain collapse" | **prediction failed** — the implication is automatic and vacuous | §13.1 |
| the spike is Littlewood–Offord degeneracy | **refuted as the mechanism** | max cluster size is 2 |

### 9.3 Earlier retractions (Layer 2 and sampling)

| claim | fate | caught by |
|---|---|---|
| the Layer-2 gap is `√d` | **retracted** — it is one factor of `d` | reading `prove_B2_assemble.md` |
| route C is the highest-value action | **retracted** — it is Door A, already refuted | reading the corpus |
| `max_p excess ≍ 4.5s²`, "remarkably stable" | **retracted** — undersampling (`4.50 → 18.00` at `s=64`) | widening the window |
| "powers of two are more stable" | **in doubt** | equal-sampling comparison |
| excess governed by `odd(s)` | **refuted** | two controlled sweeps |
| non-powers-of-two are "larger and growing" | **corrected — cherry-picked** | the `odd=7` family |

### 9.4 The two failure modes, stated for reuse

> **(i) A heavy-tailed maximum plateaus between jumps.** A plateau — even a long
> one, even "saturating at the first sample" — is not evidence of a ceiling. Vary
> sample size by an order of magnitude before claiming stability.
>
> **(ii) The null for "is this anomalously small?" is the order statistic** for
> the number of draws that produced it — not the maximum, not a heuristic scale,
> not the median.

And the reviewers' pattern held throughout, now including my proofs: **the
structural observations survived; the inferences drawn from them mostly did not.**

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
| no char-0 degeneracy for `s = 2^v` | **`[REFUTED]`** §7.2, §9.2 |
| divisor counting ruled out | `[THM]` §7.5 |
| norm distribution depends on `φ(s)` only | `[MEASURED]` §13.2 |
| small-norm / resonance signature | **`[DEFLATED]`** §9.1 — order statistics |
| **Target E / E′** | **`[OPEN]`** |
| B2_assemble, general `s` | `[QUESTIONED]` |
| `max_p excess` growth exponent | `[OPEN]` — data too erratic |
| ideal privacy as the final lemma (§12) | **`[ARGUED, evidence weakened]`** — see §13.4 |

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


---

## 13. The four handoff ideas: outcomes

*Added after executing all four of the handoff's proposed probes. §12's synthesis
is left as written; this section records what the probes actually returned,
including where they undercut §12.*

### 13.1 Idea 1 — norm-chain collapse: **prediction failed, factorisation gained**

`𝔭 | x ⟹ 𝔭 | x·σ(x) = N(x) ∈ ℤ[ω]`, so `𝔭′ | N(x)` — **automatic**, hence vacuous
as an explanation, and at weight 36 rather than 6. Measured 12/12 as forced.

Test B: level-`v` collisions inject into the level-`(v−1)` excess, but account for
only **8.8%** of it (34 orbits against ≈387). The lower level is the reservoir,
not the consequence.

**What it bought instead** — the spike factors cleanly:

    3.29 (level-(v−1) excess) × 6.4 (enhanced lifting rate) = 21.1 ≈ r₂ = 22.25

and the `3.29` reproduces the independently measured `r₁(s=32)` exactly. **§7.6's
"the anomaly recurses" now has a magnitude**: ~⅓ of the spike (log scale) sits at
level `v−1` and is *not* inherited from level `v`.

### 13.2 Idea 2 — per-prime privacy: **measured, then reinterpreted**

Raw-tuple version is vacuous (`≈ s⁴`, automatically `poly(s)`). Class version:
`1, 1, 11` classes at the worst prime for `s = 16, 32, 64`, against a census of
order `10²`. The associate test **verified** the `s=16, 32` "single unit orbit"
readings, and **explicit union–find enumeration** confirmed the `s=64` split into
`[2,2,2,2]` (total 11 classes, correcting the norm-proxy count of 8).

**But §9.1 reinterprets this**: few classes share `𝔭` because *small norms force
determined ideals*, not because of a privacy mechanism. The measurement stands;
the mechanism reading does not.

### 13.3 Idea 3 — Serre-exceptional endgame: **viable only under one reading**

- `excess > 0` as "exceptional" is **refuted** — a rising fraction, `0.25 → 0.73`.
- `excess ≫ N_3` is sparse (`0.00–0.05`), and is the reading the theorem needs.
- **New constraint**: the off-list theorem must be `O(N_3)`, not `excess = 0`.
- **Forward test BLOCKED**: at `s=16` there is no norm separation to exploit
  (58% of the family has `\|N\| ≤ 2000`); at `s=64` enumeration means `~10¹⁰`
  elements. *Uninformative where feasible, infeasible where informative.*

### 13.4 Idea 4 — discovery engine: **confirmed, then deflated**

Initially the strongest result: invariants of norm `2^k·p` exactly, matching
`u·π^k·σ_t(α)` verbatim, with the corpus's weight-4 census as precedent (weight
mismatch noted). **§9.1 removes it**: at the 2nd percentile with `p | N`, the
`2^k` cofactor is forced. **Galois never contributed** (0 twisted matches) — the
`σ_t` in the resonance form appears inert for this weight-6 family.

### 13.5 Net effect on §12

| §12 claim | after the probes |
|---|---|
| the algebraic component **is** the unit-resonance object | **weakened** — the resonance signature is an order statistic; the *objects* still coincide in type, but the evidence offered was not evidence |
| convergence from two directions is strong evidence | **unaffected as an observation**, but §12.1's "receipts" (the resonance form at `p=7937`) are now deflated |
| the fold is coordinate system, never mechanism | **unaffected** — and idea 1's vacuous norm-chain is another instance |
| §12.3.1–4 proof shape | 1 failed, 2 reinterpreted, 3 blocked, 4 deflated |

**One correction to §12.1's framing**: the corpus family
(`lit_verify_resonance_privacy.md`) is **weight 4** (house ≤ 4); ours is **weight
6**. Same object *type*, not the identical family — "verbatim" is too strong.

> **Honest net**: §12's convergence observation may still be right, but this
> session did not supply evidence for it. What it did supply — Layer 1 closed,
> `R_3(ℂ)` exact, the FRI⟺Lam–Leung identification, the tower-level structure,
> and divisor counting ruled out — is in §§1–7 and is unaffected.

---

## 14. Post-retraction reassessment (Fable track) `[PROPOSED, thin-data caveats marked]`

*Response to §§9/13. First: §12.3.4's "predict ≤3 primitives" was built on the
resonance reading and fell with it — I supplied the prediction that failure
mode (ii) then caught. Owned.*

### 14.1 The meta-law is now the strongest empirical fact of the program

Four waves of "mechanism found" have deflated (fold-engine, LO-degeneracy,
mixing-shape, resonance-signature), while **no exact identity, closed form,
citation, or reduction has ever fallen** (~30 of them). At accessible scales
the numerics are dominated by order statistics and small samples — the
informative regime costs `p^{Θ(n)}`. Consequence for method: **stop proposing
mechanisms from measured anomalies; build only from structure.** The
discovery engine has hit its wall ("uninformative where feasible, infeasible
where informative" — §13.3); the next progress must come from proof attempts
on structural ground.

### 14.2 What §13 actually bought (structure, not mechanism)

1. **The spike is a product of per-level constants**: `3.29 × 6.4 ≈ 21.1`,
   with the `3.29` reproducing `r₁(s=32)` independently. The enhancements are
   **O(1) constants, not powers of `s`** *(caveat: one spike prime)*.
2. **The reservoir structure**: level-`(v−1)` excess is ~91% native, not
   inherited — each level is its own instance of the same problem, coupled by
   a lifting rate.
3. **Galois inertness at weight 6** (0 twisted matches): the acting group is
   units × π-powers only — *simpler* than the weight-4 family.
4. **The off-list theorem must be `excess = O(N_3)`, not `0`** (§13.3) — a
   sharpened, better-calibrated form of the dichotomy endgame.

### 14.3 The revised proof shape: tower induction with O(1) per-level lifting

Combining §7.1 (same condition at consecutive levels), the reservoir
structure, and the constancy of the measured enhancements:

> **Shape.** Formulate privacy per level; induct on `v` (`s = 2^v`). The
> inductive step needs ONE lemma: *the lifting rate of excess pairs from
> level `v−1` to level `v` exceeds its expected value by at most an absolute
> constant `C`, for every prime.* Then the total excess is
> `≤ C^{log_2 s} · (\text{base}) = \mathrm{poly}(s)` — spikes compound
> multiplicatively down the tower but only polynomially in total, which is
> **exactly what the conjecture's poly slack permits**. The spikes never
> threatened `poly·max(1,A)`; they only ever threatened sharp constants.

Why the step lemma looks attackable: it is a **relative degree-2 question**
(`ℚ(ζ_s)/ℚ(ζ_{s/2})` is quadratic; lifting = splitting/inertia bookkeeping of
`𝔭` in one quadratic extension, with the relative norm a binary form) — not a
global cyclotomic statement. The base case is a finite check at small `s`.
This is *not* the dead fold-as-engine: the fold supplies the induction
scaffold and exact bookkeeping (its proven role), while the analytic content
sits in one bounded relative lemma.

### 14.4 Falsifiable next test (before any proof attempt)

Measure the lifting enhancement across many primes and several levels (not
just 7937/level 6): if it is uniformly `O(1)` — including at every spike —
the induction shape is supported and the step lemma is the program's new
sharpest target. If enhancements grow with `s` at fixed prime-band, the shape
dies and §14.1 says so cheaply. *(Order-statistics discipline: report full
distributions, not maxima; nulls from order statistics.)*

---

## 15. §14.4 was run, and it retired §14.3's program

§14.4 set the falsifiable test for §14.3's tower-induction shape: measure the
per-level lifting enhancement, and *"if enhancements grow with `s` at fixed
prime-band, the shape dies"*. It was run. The shape died — but not by that
route, and the actual cause is more basic than the test anticipated.

Full detail in `notes/tower_induction_lemma.md` §§10–14 and
`notes/char0_E_exact.md`. Outcomes in dependency order:

### 15.1 The measured coefficients, and their two retractions `[RETRACTED ×2]`

| statistic | claim | fate |
|---|---|---|
| `ENH2 ≈ 1` across levels | supports `C ≤ 1` | **artifact of lumping** two channels; `Cexc` alone is 3–30 (§10.2) |
| `K` growth `≍ s^0.7` (`s ≤ 128`) | no constant `K` exists | **artifact of stopping at 128**; `s=256` decayed the exponent |
| `K` growth logarithmic (`≈ ½log₂ s`) | polylog is affordable | **artifact of a contaminated `E_ℂ`**; flips to power under a 10% correction |

Three successive readings of the same statistic, each overturned by the next.
The pattern is §9.4's second failure mode, and the common cause is that every
one of them was a fitted null on ≤ 5 points.

### 15.2 The tower recursion is EMPTY `[MEASURED, decisive]`

The step lemma §14.3 asks for does not fail — it is vacuous. Measuring the
homogeneous channel's share `(64/p)·excess_v(s/2) / excess_v(s)` on primes with
`excess_v > 0`, prize band:

| `s` | `#p` | median share | q90 | max |
|---|---|---|---|---|
| 32 | 5 | **0.00000** | 0.00000 | 0.00000 |
| 64 | 16 | **0.00000** | 0.00507 | 0.00641 |
| 128 | 33 | **0.00000** | 0.00057 | 0.00139 |

A median of exactly zero, never above 0.6%. **The level-`v` excess is native,
not inherited**, so the induction transports nothing and reduces "bound the
excess at level `v`" to itself. §14.3's *"total excess `≤ C^{log₂ s}·(base)`"*
never had a base to compound from.

This is a **direct count with no null in it** — which is why it, unlike §15.1,
is expected to hold.

### 15.3 `E_ℂ` is exact `[THM-shaped, verified + pre-registered]`

    E_ℂ(s) = 15s³ − 45s² + 40s = 5s(3s² − 9s + 8)     (s = 2^v)

The `min`-over-6-primes estimator every enhancement number divides by fails the
`p`-independence test a structural count must pass (7.7% spread at `s=32,64`).
Replacing it with the exact antipodal criterion for `s = 2^v`
(`Σc[k]ζ^k = 0 ⟺ c[k] = c[k+s/2]`, i.e. §4's Lam–Leung specialisation) gives a
prime-free collision count. Exact at `s = 4..128`, then **pre-registered and
confirmed at `s = 256`** (`248719360`). The estimator overstates with error
growing in `s` (`0, 0, 0, 3.1%, 10.7%`) — the direction that masks growth.

Exponent exactly `3`, not the `3.1` fitted from contaminated values.

### 15.4 Lean: `D₃` closed unconditionally `[THM]`

`Proxigap/FibreCount.lean` + `Proxigap/D3Assembly.lean`, zero `sorry`:

    D₃ α + 9·s² = 6s³ + 4s      for every finite α,  s = |α|

`DiagonalCount` had this by `decide` for `s ≤ 4` only. All three fibre values
(`6`/`3`/`1`) are now proved, and `sum_fibre_eq` assembles them over a
three-way partition (`Two3` defined as the complement, so the partition holds
by construction). Also added, and correct though currently inapplicable:
`tower_excess_affine_var`, `geom_sum_le_inv_one_sub`, `sum_le_of_geom_decay`,
`tower_excess_top_dominated`, `sum_le_of_linear_growth`.

### 15.5 Convergence with the condensate line

`condensate_measurement.md` (parallel track) reached the same terminus
independently: at `w = Θ(s)`, *"(K) holds"* and *"the gas is annealed"* are the
same statement, so measurement is circular and evidence must come from
structure (monodromy / (V)). Two lines, different objects, same verdict —
**the measurement phase on this branch is over**.

Its §8 lesson is the one to carry: *every* error there came from an
analytically-derived null, and the surviving results were direct counts. §15.1
and §15.2 reproduce that split exactly.

### 15.6 Status board delta

| item | status |
|---|---|
| §14.3 tower-induction program | **`[RETIRED]`** §15.2 — recursion carries no information |
| `ENH2`/`Cexc`/`K` measurement line | **`[RETIRED]`** §15.1 — coefficients of an empty recursion |
| `K ≍ ½log₂ s` | **`[RETRACTED]`** §15.3 — flips under the `E_ℂ` correction |
| `E_ℂ(s) = 15s³−45s²+40s` | **`[VERIFIED + PRE-REGISTERED]`** §15.3 — Lean target |
| `D₃` general `s` | **`[THM]`** §15.4 — was `[QUESTIONED]` |
| homogeneous channel share `= 0` | **`[MEASURED, direct]`** §15.2 |
| next binding target | single-level native excess; (V)/monodromy per §15.5 |

---

## 16. Post-§15 position (Fable track) — scorecard and terminal reading

*Brief, after §15 retired §14.3 and `condensate_findings.md` consolidated the
line. No new mechanism is proposed here, deliberately.*

**Scorecard, owned.** Both of my proposed proof shapes are now dead: fold-as-
mechanism (§14.2's own law) and tower induction (§15.2: the recursion is
EMPTY — median inherited share 0.00000; the reservoir warning in §13.1 was
already the answer and I under-weighted it). Meanwhile both of my structural
predictions — (a) hybrid vertical-theorem + per-field certificate, (c)
MCA-first — have survived every subsequent test. The asymmetry matches the
program-wide meta-law exactly: **structural predictions survive; mechanism
predictions die.** I stop proposing mechanisms.

**The terminal reading `[ARGUED]`.** Every probe ever aimed at the gas found
it *less* structured than the null: native per level (§15.2), Galois-inert
(§13.4), under-dispersed (third-moment retraction), annealed at fixed `w`
(ledger row 6). The empirical situation is that (K)/(V) is over-determined
true, and the difficulty is that **all available proof technologies certify
the presence or count of structure — none certify its absence at a fixed
prime**. That is the classical hard shape (least nonresidue, Linnik-type
statements: fixed-modulus versions lag their averaged versions by decades).
Consequence: the averaged/hybrid resolution — theorem for almost all `p` +
finite certification at the named production fields — is not a concession
but the historically normal endpoint for a statement of this type. The three
standing routes are unchanged: (i) `w`-uniform joint monodromy (pure-math
long game, circulation-ready), (ii) the hybrid (averaged theorem exists in
embryo: `E_p[T_acc] = O(s^{m+1}/p)` is proved; needs variance/almost-all
upgrade), (iii) MCA-first for the protocol (needs strictly less than (K)).

**Recommended terminal actions for this line**: no further gas statistics
(ledger §9 method rule); the almost-all-`p` upgrade of the proven average is
the one remaining *theorem-shaped* target this side of the experts; the
consolidated ledgers + negative map are themselves the outreach asset — no
expert will re-walk a dead end this program has documented.

---

## 17. The Lean line: both cubics closed, and the condensate machine-checked

*Added after §16. Where §15 was retractions, this is the part that survived —
and it is the part that came from direct counts rather than fitted nulls, which
is §15.5's lesson landing again.*

Full detail: `notes/char0_E_exact.md`. Full build clean throughout — 3054 jobs,
**no declaration uses `sorry`**.

### 17.1 `D₃` and `E_ℂ` are now theorems `[THM]`

| | closed form | module | previously |
|---|---|---|---|
| `D₃(s)` | `6s³ − 9s² + 4s` | `Proxigap/D3Assembly.lean` | `decide` for `s ≤ 4` only |
| `E_ℂ(s)` | `15s³ − 45s² + 40s` | `Proxigap/Char0Assembly.lean` | a numerical fit + one pre-registration |

Both count on the *same* triples — `D₃` multiset equality, `E_ℂ` antipodal-profile
equality — which is why they share the `Inj3 / Two3 / Const3` partition, and why
the second went much faster than the first once the first was done.

`E_ℂ(s) = 5s(3s² − 9s + 8)` for `s = 2^v`. This closes the thread opened when the
parallel line's `p`-independence test killed the `min`-over-6-primes estimator
(§15.3): the quantity every `ENH`/`Cexc`/`K` number divides by is no longer a
heuristic.

### 17.2 How the `E_ℂ` proof went, since none of it was obvious in advance

* **Deriving the formula was a by-product of stating it.** A 6-tuple is balanced
  iff its multiset is three antipodal pairs; grouping by pair-type multiset and
  counting orderings gives `720·C(h,3) + 180·h(h−1) + 20h`, which *is*
  `15s³ − 45s² + 40s`. So the formula stopped being fitted before any Lean ran.
* **The `180` and `20` are multinomial, not factorial**, and Mathlib has
  `Nat.multinomial` but no "orderings of a multiset" theorem. Proving that
  theorem was avoidable: the fibre size depends only on the **multiplicity
  profile**, so `card_fibreOver_map` (invariance under an embedding of the value
  type) lets both counts be `decide`d once on the smallest type carrying the
  profile — `Bool` (`2⁶ = 64`) and `Bool × Bool` (`4⁶ = 4096`) — and transported
  to every `h`. Feasibility of both `decide`s was checked before committing to
  the approach.
* **The `y`-side needed no new fibre argument.** `pairMultiset y` depends on `y`
  only through `triN y` (`pairMultiset_eq_map`; `recover_pairMultiset` is the
  retraction giving the converse), so those fibres *are* `FibreCount`'s, already
  `6 / 3 / 1`.
* **No `ℕ`-division anywhere.** The assembly must divide out the `6 / 3 / 1`
  many `y` naming the same multiset — this is why `720 / 180 / 20` enter as
  `120 / 60 / 20`. The double count `∑_{y∈T}|F y| = ∑_x |{y ∈ T : x ∈ F y}|`
  turns each overcount into a cancellation instead.
* **Disjointness came free** once the type of `y` is invariant along its
  multiset (`injective_iff_nodup_triN`, `mem_Const3_congr`).

### 17.3 The condensate: what is machine-checked, and what is *not* `[THM / OPEN]`

> **Corrected 2026-07-20.** This subsection and §17.5 originally read
> "condensate formula `X(0) = C(s/d₀,j/d₀)` — `[THM, both halves]`". That is an
> **overclaim**; see `condensate_measurement.md` §8 #8. The two halves give the
> **lower bound**. The reverse inclusion is a *characteristic-zero* theorem, and
> the 𝔽_p equality is open and false in general.

`condensate_measurement.md` §7.2 named a Lean target with two halves. The two
sessions took one each, without coordinating:

| half | module | content |
|---|---|---|
| vanishing | `Proxigap/CosetVanishing.lean` | `μ_d`-coset unions have `p_i = 0` for `1 ≤ i ≤ w < d` |
| vanishing (dup.) | `Proxigap/Condensate.lean` | same fact via rescaling-invariance: `S = gⁱS ⟹ S = 0` |
| counting | `Proxigap/CondensateCount.lean` | exactly `C(#G/d, j/d)` invariant `j`-subsets |
| converse | `Proxigap/{ConverseBase,Converse}.lean` | **char 0**, `s = 2^v`: `p_1..p_w = 0 ⟹ μ_d`-invariant |

**Duplication, recorded so it does not happen a third time.** `CosetVanishing`
and `Condensate` prove the same fact by different routes — per-coset geometric
series vs. rescaling-invariance (the latter needs no roots-of-unity machinery).
Both are sound; neither is wrong to keep, but a third session should reuse rather
than re-derive.

**What the stack actually gives:**

| statement | status |
|---|---|
| `X(0) ≥ C(s/d₀,j/d₀)` over 𝔽_p | `[THM]` — vanishing + counting, any characteristic |
| condensate `= C(s/d₀,j/d₀)` in char 0, `s = 2^v` | `[THM]` — + converse |
| `X(0) = C(s/d₀,j/d₀)` over 𝔽_p | **`[OPEN]`**, and *false in general* |

The last row fails at `(s,j,w) = (32,6,2)`: condensate `0`, but `X(0) = 64` at
`p = 193` and `32` at `p = 449` — p-dependent gas sitting at `z = 0`. The
equality is a **measured small-λ** statement (expected strays `≈ λ/s`), not a
theorem. The converse is also 2-power-specific: it holds iff `s` is a prime power
or squarefree-2-prime, and fails at `s = 30`.

The vanishing half is one geometric-series identity per coset — `∑_{j<d}
(c·ζ^j)^i = c^i·∑(ζ^i)^j = 0` since `ζ^i ≠ 1` while `(ζ^i)^d = 1` — with the
`d > w` hypothesis doing its work through `i ≤ w < d ⟹ d ∤ i`. With
Newton–Girard (`PowerSumRigidity`) this is the Lam–Leung/Sivek structural
vanishing that fixes the condensate count with no free parameter.

### 17.4 Reusable infrastructure added

`FibreCount` gained the arity-general form of the fibre argument —
`triN / fibreN / exists_perm_of_triN_eq / card_fibreN_injective : Injective a →
(fibreN a).card = n!`. Nothing in the `Fin 3` proof used `n = 3`; phrased via
`Multiset.map` over `univ`, membership is `Multiset.mem_map` and it generalises
verbatim. `TowerInduction` also gained `tower_excess_affine_var`,
`geom_sum_le_inv_one_sub`, `sum_le_of_geom_decay`, `tower_excess_top_dominated`,
`sum_le_of_linear_growth` — correct and general, but **currently inapplicable**
(§15.2), and labelled as such in the file.

### 17.5 Status board delta

| item | status |
|---|---|
| `E_ℂ(s) = 15s³−45s²+40s` | **`[THM]`** §17.1 — was `[VERIFIED + PRE-REGISTERED]` (§15.6) |
| `D₃` general `s` | **`[THM]`** §17.1 |
| condensate lower bound `X(0) ≥ C(s/d₀, j/d₀)` (𝔽_p) | **`[THM]`** §17.3 |
| condensate `= C(s/d₀, j/d₀)` (char 0, `s=2^v`) | **`[THM]`** §17.3 |
| `X(0) = C(s/d₀, j/d₀)` over 𝔽_p | **`[OPEN]`**, false in general — §17.3 (was wrongly `[THM]`) |
| arity-general fibre count | **`[THM]`** §17.4 |
| tower affine theorems | `[THM, INAPPLICABLE]` §17.4 |

### 17.6 Not established

- Nothing here revives the tower (§15.2) or bears on (K)/(V). These are exact
  counts of char-0 objects; the open problem is char-`p` behaviour at a fixed
  prime, and §16's reading of that is unchanged.
- `E_ℂ`'s closed form is proved **for `s = 2^v` only** — the antipodal criterion
  is specific to powers of two. For general `s`, Lam–Leung admits longer
  vanishing sums and the count differs.
- `E_first` is the *first-moment* count (`Σa = Σb` only). The two-moment object
  `R₃` is larger and is not touched by this.
