# Audit: what depended on `G(0) = Λ₀ + n·N_sp`, and what survives

*2026-07-21. Triggered by the correction in `Nsp_prime_dependence.md` §8.2. New experiment:
`experiments/stabiliser_structure.py`.*

---

## 0. Headline, and a correction to my own framing

**Nothing downstream breaks. And the corpus already knew.**

Two findings, in order of importance:

1. **⚠ The refutation was already banked, THREE times, before this session — once in Lean.**
   `zero_fiber_recursion.md` pre-registered the exact claim as conjecture **P1** ("accidental
   subsets have trivial stabiliser, hence orbit size exactly `s`"), **killed it with 80,736
   counterexamples**, and proved the correct replacement `(s/e) | T_e` (free-orbit divisibility)
   **[LEAN, `Proxigap/FreeOrbit.lean`, `card_dvd_of_free`, 0 sorry]**. Its falsification table
   includes `n = 64, p = 193, e = 2` — *the very parameters of the counterexample I reported as
   new*. `rem_extreme_value.md`
   §"STEP 1(1) — ⚠ QUANTIZATION REFUTED" (lines 1023–1052) states the *identical* result: the
   same mechanism (`cM = M` iff `M` is a union of `μ_d`-cosets; `d ≥ d₀` ⟹ char-0,
   `2 ≤ d < d₀` ⟹ sporadic with nontrivial stabiliser), an overlapping set of counterexamples
   (including `n=32, p=97, m=8 → 38.50`, which I rediscovered independently), **and** the
   general-`w` degradation `2n/d₀ ≈ 2/γ = O(1)`. `RESULTS.md` L227 records the equality as
   `[REFUTED / MEASURED false in general]` with counterexample `(s,j,w)=(32,6,2)`, and L228
   banks the correct general form — the stabiliser recursion
   `X(0) = Σ_{e | gcd(j,s)} T(s/e, j/e, ⌊w/e⌋)` — as `[PROVED + verified]`.

   **So the premise of this task is not right: a false statement did not propagate into banked
   results.** What happened is the reverse — the *correct* statement was banked, and the false
   one was left standing in sections of `rem_extreme_value.md` (§§10.2, 12, 14, 15) that were
   never updated when STEP 1(1) was written ~180 lines later in the same file. This is a
   stale-text problem in one note, not a corrupted result.

   **I must also correct my own framing.** `Nsp_prime_dependence.md` §8.2 presents this as a
   fresh correction to the corpus and cites only `THE_RESIDUE.md` §3. That was an incomplete
   literature check on my part: I did not read to the end of `rem_extreme_value.md`, where the
   refutation already sat. §8.2 should be relabelled as *independent confirmation* of STEP 1(1),
   not as a new correction. Same for `SESSION_CLOSURES.md` correction #1.

2. **The residual quantitative question was open, and I have now closed it.** STEP 1(1) proved
   short orbits occur and bounded the quantum below by `2n/d₀`; it did not measure *how much*
   the two forms differ in practice. Answer: at `w = 2`, by at most a factor 2 [THM], and
   empirically by at most 6% (§2.2). That is the part of this audit that is new.

---

## 1. Classification of every dependent claim

Audited: `rem_extreme_value.md`, `RESULTS.md`, `objects.md`, `CORPUS.md`, `delsarte_lp.md`,
`gas_large_s.md`, `gas_window_vanishing.md`, `lambda0_growth.md`, `zero_fiber_recursion.md`,
`sporadic_variety_m5_m6.md`, `gas_at_large_w.md`.

**Files with no dependence at all** (verified by grep + read): `objects.md`, `CORPUS.md`,
`RESULTS.md`, `delsarte_lp.md`. `RESULTS.md` already carries the refutation and the correct
replacement. `delsarte_lp.md` uses `N_sp` only by name, always as an *orbit count*, which is
the surviving notion; its L98–102 independently observes the `μ₂`-stabilised sporadics in the
LP spectrum — positive corroboration of the truth.

### 1.1 BROKEN (4 items, all in `rem_extreme_value.md`, all stale text)

| line | claim | corrected statement |
|---|---|---|
| 576–578 | "The *extra* solutions come in **complete `μ_n`-orbits of size `n`** — as they must, since `M ↦ cM` fixes `z = 0`" | The "as they must" is a non-sequitur — fixing the fibre does not make the action free. Correct: orbits have size `n/d`, `d = \|Stab\|`, and `2 ≤ d < d₀` occurs. Replace with a pointer to STEP 1(1). |
| 591–592 | "**The fixed point is therefore fully accounted for**: `G(0) = Λ₀ + n·N_sp`, an exact decomposition" | `G(0) = Λ₀ + Σ_{sporadic O} \|O\|`, with `\|O\| = n/d`, `d < d₀`. |
| 699 | "`G(0) = Λ₀ + n · N_sp` [fixed point; EXACT decomposition, all cases]" | as above; delete "all cases". |
| 842–843 | "the second an **identity** (`G(0) = Λ₀ + n·N_sp` by definition of `N_sp`, an integer in every case measured)" | **This is the "integer in every case measured" phrasing.** False for `m ≥ 6`; contradicted by this note's own L1036–1041 table. Delete "identity" and the parenthetical; the surrounding bound survives as an inequality. |

Also **BROKEN as a definition**: L866, "`N_sp(n, m, p) = (G(0,0) − Λ₀)/n`". Must become
`N_sp := #{sporadic μ_n-orbits}`. The *target* (bound it by poly(n) uniformly in `m`) is
unaffected — and note the target was always stated in terms of the orbit count.

### 1.2 NEEDS RESTATEMENT (survives with `Σ|O|`, or as an inequality)

- **L582–584**, crossover constant: `C ≈ 1 + (Σ|O|)/Λ₀ ≤ 1 + n·N_orb/Λ₀`. Upper bound survives.
- **L588–589**, the `m=8` worked example: arithmetic is coincidentally right at that prime
  (`188−28 = 160 = 5·32`, all orbits full), but must be relabelled "5 full orbits occurred
  here", not "`N_sp = 5` by the identity". The same `(n,m)` at `p=97` gives `38.50`.
- **L631–634**, `C ≈ 1 + 32·N_sp/n`: survives as an inequality; qualitative conclusion intact.
- **L702**, `Λ_max ≤ poly(n)·max(1,A)` **iff** `N_sp = poly(n)`: `⟸` survives verbatim with
  `N_sp` = orbit count; `⟹` survives up to a factor `d₀/2` (= 2 at `w=2`).
- **L806–819**, the `m=8` and `m=4…20` measured tables: each tabulated integer was obtained by
  dividing by `n` and must be recomputed as a genuine orbit count. **The qualitative
  conclusion — `N_sp` grows with `m`, peaking near `m ≈ n/2` — is robust**, and is independently
  corroborated. (Separately, `Nsp_prime_dependence.md` §11.1 shows this growth is just `C(n,m)`
  and carries no arithmetic content.)
- **L840**, `Λ_max ≤ max(3max(A,Λ₀), Λ₀ + n·N_sp)`: survives as an *upper* bound since
  `Σ|O| ≤ n·N_orb`.
- **L852**, `Λ_max = poly(n) ⟺ F = poly(n)`: survives up to the factor `d₀/2`.
- **L868–870**, the circularity caveat: first clause needs restating; the caveat's substance is
  untouched and in fact becomes *stronger*.
- **`sporadic_variety_m5_m6.md` L149**, "`N_sp = #sets/n − #char0-orbits`": the false form, used
  in exactly the failure regime (`m = 5, 6`). Its *data* survives — I recomputed every row:
  `n=32,m=6,p=449` and `p=353` have zero short orbits, so the tabulated `N_sp = 1` is correct.
  The *formula* must be restated. Its `N_sp ≤ 2 measured at m=5,6, n ≤ 64` tagged
  `[MEASURED, exact]` needs a `p`-caveat for an unrelated reason (below).

### 1.2b BROKEN elsewhere — two items the identity-hunt turned up

Both are in files that never use `n·N_sp`, but fail from the *same underlying misconception*:
that everything at `z = 0` beyond `Λ₀` is generic/free.

**`gas_large_s.md` L124–125:** *"The `z=0` enhancement (`2–5 %`) is real and structured; it is
bounded by `Λ₀` and does not affect the poly verdict, but a complete theorem must absorb it into
the char-0 count, not the gas."* — **BROKEN, twice over.**

- *Falsified by its own table.* Row `n=32, m=10, w=2`: `Λ_max = 7344`, Poisson-EV `7256`,
  top generic fibre `7190`. Enhancement `7344 − 7190 = 154`, against the tabulated `Λ₀ = 21` —
  exceeds it by `7.3×`. **I confirmed this independently** with the exact full-fibre DP
  (`fibre_distribution_exact.py`): `n=32, m=10, p=97` gives `z0 = 7344`, `max_off = 7190`, and
  the *true* `Λ₀ = C(8, 2.5) = 0` (since `4 ∤ 10`) — so the enhancement is not bounded by `Λ₀`
  by any factor at all. (The table's "`Λ₀ = 21`" column is a different quantity, `Λ₀^max`.)
- *Falsified in mechanism.* The excess is dominated by short-stabiliser sporadic orbits, which
  are **gas**, not condensate. My `stabiliser_structure.py` run on this exact cell gives 1 short
  orbit + 229 full = 230 sporadic orbits. The prescription "absorb it into the char-0 count, not
  the gas" is **exactly backwards**.

Corrected: *"The `z=0` enhancement is real, is dominated by short-stabiliser sporadic orbits
(i.e. gas, not condensate), is not bounded by `Λ₀`, and does not affect the poly verdict."*

**`gas_large_s.md` L41–44, L108–114:** *"Peeling `Λ₀` … leaves a residual that is structureless
independent-Poisson accidents … There is **no recursive coset-exchange structure left**"* —
**NEEDS RESTATEMENT.** In direct conflict with `zero_fiber_recursion.md` L125, which proves the
residual at `z = 0` is `Σ_{e | gcd(m,n), e ≤ w} T(n/e, m/e, ⌊w/e⌋)` — *literally* a sum of
smaller copies of the same problem. The measured support was generic `z` only. Correct form:
**"structureless Poisson noise for `z ≠ 0`; at `z = 0` the residual is genuinely self-similar."**
This matches my §11 finding in `Nsp_prime_dependence.md` (generic stratum sub-Poisson, Fano
`≤ 1.33`; all anomalous structure at `z = 0`), reached independently.

**`lambda0_growth.md` L26–28, L110:** *"the gas is a lower-order correction throughout the
provable region"* — **NEEDS RESTATEMENT.** An assumption presented as a consequence: `Λ₀`
saturating a *lower* bound says nothing about the gas being smaller. It also conflicts with
`sup_p N_sp = Θ(n)` while `Λ₀ = O(1)` at constant gap — **at the worst prime the gas dominates
`Λ₀`.** Retag as conjecture/heuristic. (The file's actual theorems, L115–119 and L131, use only
`gas ≥ 0` and **SURVIVE**.)

### 1.2c `sporadic_variety_m5_m6.md` — the one genuinely damaged file

- **L149**, *"`N_sp = #sets/n − #char0-orbits`"*, stated as "the identity used throughout":
  **BROKEN**. Clean repair, and it never divides by `n`: double-counting incidences gives
  `Σ_orbits |O| = (n/m)·#(sets containing 1) = (n/m)·T/(m−1)!`. The variety→count pipeline
  survives intact.
- **L523**, *"`N_sp ≤ 2` measured at `m=5,6`, `n ≤ 64`"* tagged **[MEASURED, exact]**:
  **NEEDS RESTATEMENT**, and the `[exact]` tag must go. What was measured is `G(0)/n`, a
  *weighted* count; as a bound on the **number** of orbits it is an **under-count** (a short
  orbit of size `n/e` contributes `1/e < 1`). Survives only as "`G(0) ≤ 2n` at the sampled
  `(m,n,p)`". **Why it was never caught:** the measurement used five primes straddling
  `p* = (C(n,m)/n)^{1/w} ≈ 1082` at `n=64,m=6`; the counterexample `p = 193` is `5.6×` below
  that band. **It is not contradicted — it was never tested where it breaks.** Same sampling
  artefact as everywhere else in this session.
- **L143–146** verification table: **NEEDS RESTATEMENT** — the `m=4` row only closes if
  "`#char0-orbits`" is read as the *fraction* `Λ₀/n = 0.25`, which is the tell that the formula
  is `(G−Λ₀)/n`. *(I recomputed every row: the tabulated values are all correct, because those
  cells happen to have zero short orbits.)*
- **L332**, *"no growth in `n`"*: **BROKEN** — already retracted in `THE_RESIDUE.md` L145–151 as
  a large-`p` sampling artefact.
- **L299–304**, `N_sp → Λ_max = O(n³), O(n⁴)`: **SURVIVES** — routing through
  `Σ|O| ≤ (n/m)·T/(m−1)!` gives the **same exponents**.
- **L410–412**, complement duality `N_sp(n,m) = N_sp(n,n−m)`: **SURVIVES and strengthens** —
  `M ↦ M^c` is `μ_n`-equivariant, hence preserves stabilisers and orbit sizes, so the duality
  holds orbit-by-orbit for `Σ|O|` *and* for the true orbit count.
- **L519–521** (the file's main negative output, route vacuous for `m ≥ 5`): **SURVIVES**.

### 1.3 SURVIVES (no change needed)

- **The char-0 Lemma `#{p₁=p₂=0} = C(n/4,m/4)`** — see §3.
- **All `m = 4` material**: §10.2's `C = 5` prediction, §13's conic `N_sp = (T−6)/24`, §13.2,
  §13.3, §13.4(a), §15's "`m=4` is CLOSED". At `m = 4` the `μ₂`-stable solutions are exactly the
  `μ₄`-cosets, i.e. the condensate, so **no short sporadic orbit exists and the old identity is a
  theorem there.**
- **§14's refutation of the multiplicative form** (L834–835). It needs only the inequality: a
  short orbit of size `n/2` still gives `C₀ = 16/0.87 = 18.4 → ∞`. The conclusion "the sporadic
  term is additive, not multiplicative" stands.
- **L859–860**, fixed-`m` triviality `N_orb ≤ 2C(n,m)/n = O(n^{m−1})`: survives with a constant.
- **`RESULTS.md` L223 (`X(0) ≥ Λ₀`, THEOREM), L226 (char-0 fibre), L228 (stabiliser recursion)**.
- **`lambda0_growth.md`** (commit `c205bf3`): about `Λ₀ = C(n/d₀,m/d₀)` only, a char-0 binomial.
  No dependence.

---

## 2. The stabiliser effect, quantified

### 2.1 The theorem (restating STEP 1(1) in the form needed here)

> Let `n = 2^v`, `d₀` = least power of two exceeding `w`, `M` an `m`-subset of `μ_n` with
> `p₁ = … = p_w = 0`, `Stab(M) = μ_d`. Then `M` is a union of `μ_d`-cosets; if `d ≥ d₀` then
> `p_j(M) = 0` for `j ≤ w` automatically and `M ∈ Λ₀`; hence **sporadic ⟹ `d ≤ d₀/2`**, so
> `|O| = n/d ≥ 2n/d₀`.

At `w = 2`: `d₀ = 4`, `d ∈ {1,2}`, `|O| ∈ {n, n/2}`, so **`Σ|O|` and `n·N_sp` differ by at most
a factor 2.** Corollaries, which explain exactly where failures were and were not seen:
`m` odd ⟹ no `μ₂`-stable sets ⟹ old identity **holds**; `m = 4` ⟹ `μ₂`-stable ⇒ `μ₄`-coset
⇒ char-0 ⟹ old identity **holds**; `m` even `≥ 6` ⟹ **fails**.

**New: an exact, cheap short-orbit count.** A `μ₂`-stable `M` is a union of `m/2` antipodal
pairs; `{a,−a} ↦ a²` is a bijection onto `μ_{n/2}` and `p₂(M) = 2Σa_i²`, so

```
   #{μ₂-stable solutions} = #{(m/2)-subsets B ⊆ μ_{n/2} with Σ B = 0}      [one condition, O(mp) DP]
```

of which `C(n/4, m/4)` are `μ₄`-stable. This is the mod-`p` analogue of the corpus's own char-0
Lemma (§3) — the machinery existed but had only been used in characteristic zero.

### 2.2 Measured: the correction is `1 + o(1)`

`experiments/stabiliser_structure.py`, exact, 41 cases (`n = 32, 64`; `m = 4…16`; `p = 97…449`).
Divisibility checks (`short % (n/2) == 0`, `full % n == 0`): **41/41 OK**.

```
      Σ|O| / (n · N_sp) :   min 0.9375,  max 1.0000,  mean 0.9953
                            [theorem guarantees [0.5, 1.0]]
      short orbits as a share of all sporadic orbits:  max 0.125
      m odd : 0 short orbits in every case      m = 4 : 0 short orbits in every case
```

The short/full ratio tracks the predicted `2p·C(n/2,m/2)/C(n,m)` and **decays** in both `m` and
`n` (`n=32`: 0.0263 at `m=8` → 0.0040 at `m=16`; `n=64,m=8,p=193`: 0.0021).

> **Answer to the coordinator's question.** At `w = 2` the stabiliser order on sporadic orbits
> is bounded by the absolute constant **2**; the two forms differ by a bounded factor which is
> empirically `≥ 0.94` and tends to 1. **Only constants change. No asymptotic anywhere in the
> corpus is affected.**

### 2.3 ⚠ At general `w` it is NOT an absolute constant

`d ≤ d₀/2 ≤ w`, so the correction factor is bounded by `w`, not 2 — at `w = Θ(n)` that is
`Θ(n)`. STEP 1(1) already states this (`quantum ≈ 2/γ = O(1)`, "the quantization buys nothing
at all" at `w = Θ(n)`). STEP 1(1)'s counterexamples are all `d = 2`, so I verified the bound is
**attained** and not merely permitted: at `w = 4` (`d₀ = 8`, predicted max `d = 4`),
`n = 64, m = 20, p = 193` has **16 sporadic solutions with stabiliser order exactly 4**
(orbits of length 16), against `C(n/8,m/8) = 0` char-0 solutions. Every use of the identity in
the corpus is at `w = 2` and is therefore safe.

---

## 3. `d93f6bd` — `G(0,0) = C(n/4, m/4)`: independent, SURVIVES

`rem_extreme_value.md` §7.1 lines 322–339. It is a **characteristic-zero Lemma**, stated as "the
number of `M` with `p₁(M) = p₂(M) = 0` *identically* (not merely mod `p`)", proved from
Lam–Leung (vanishing sums of `2^v`-th roots of unity are `N`-combinations of `x + (−x)`) plus
the bijection `{x,−x} ↦ x²` and one level of recursion. Independently verified by explicit
cyclotomic reduction (count vector mod `x^{n/2}+1`) over all `m` for `n = 8, 16`: 26/26.

**The `μ_n`-action, orbit sizes, stabilisers and `N_sp` never appear.** Chain: Newton →
Lam–Leung → antipodal bijection → recursion → binomial. **Fully independent. It stands.**

⚠ The commit *headline* overstates scope. What is proved is the char-0 count. The separate
mod-`p` claim (§7.2 L353–355, "`G(0,0) = C(n/4,m/4)` **on the nose**, 17 of 17 cases") is a
**measurement**, and is exactly the statement `N_sp = 0`. `RESULTS.md` L227 **already records it
as REFUTED** with an `m=6` counterexample. Corrected form:

> `G(0,0) = Λ₀` **iff** `N_sp(n,m,p) = 0`, which holds for all but `O(n^{3/2}/X)` of the primes
> `p ≤ X` and fails for `p` small relative to `n^{3/2}` (`Nsp_prime_dependence.md` §3).

Classification: **NEEDS RESTATEMENT** — for `p`-dependence, not for the orbit correction, and
already refuted in `RESULTS.md`.

---

## 4. `9c3013b` — "bad primes are bounded": CONSISTENT, and it anticipated my result

**Identity dependency: NONE.** The file never uses `G(0)`, `N_sp`, orbit counts, or divisibility
by `n`. All its claims survive the correction. The issues below are of a different kind.

*(a) What "bad prime" means there.* A **window gas element** is `δ = 1_A − 1_B` with `A,B`
disjoint `s`-subsets, `w < s < d₀`, equal top-`w` power sums mod `p`, not a `μ_{d₀}`-coset
exchange (L10–12). A **window-bad prime** is one admitting such a `δ`. This is a statement about
**collision pairs in the narrow window `s ≤ 2w−1`** — not about `G(0)`, not about `N_sp`, not
about the `s ≥ d₀` bulk. The note says so itself: L138 *"The remaining open object is the `s≥d₀`
gas"*, L162 *"Nothing here bounds the `s≥d₀` gas."*

*(b) The claims.* L28: any window-bad `p` divides a syndrome norm `≤ (2s)^{φ(n)}`, so the bad set
is **finite per `n`** — rigorous. L33–37: measured, "exactly one bad prime, the minimal
`p ≡ 1 (n)` below the `γ`-threshold" — `17` at `n=16`, `97` at `n=32` — and the threshold is
claimed to be *"a constant depending only on the gap `γ`, independent of `n`"*, whence "the
window gas is empty at (and near) critical density for large `n`". Correctly hedged at L153:
`[MEASURED + heuristic; NOT a per-p theorem]`.

*(c) Reconciliation — CONSISTENT, and it anticipated my result.* `p_min(16) = 17` and
`p_min(32) = 97`: **the unique window-bad prime is exactly the `N_sp`-maximising prime, in both
measured cases.** Two different statistics, same phenomenon: the danger is at the smallest
admissible prime. No contradiction — "bad primes are **bounded**" says *which* primes are bad
(the set is confined below a threshold); `sup_p N_sp = Θ(n)` says *how bad* they are.

⚠ **But one sub-claim is SUPERSEDED.** The threshold being *"independent of `n`"* is **not
supported by its own data**: the two thresholds are `≈36` and `≈184` and the two bad primes are
`17 ≈ n` and `97 ≈ 3n` — both growing with `n`. The note attributes the growth to `γ` changing
(`0.25 → 0.156`), but **two points at two different `γ` cannot separate `n`- from
`γ`-dependence.** The same first-moment heuristic applied to the `m=4` object gives threshold
`p ≲ n^{3/2}`, which grows. Defensible restatement:

> *Bad primes lie below a threshold that is `o(n²)` (measured at `Θ(n)`), hence critical density
> `p ≈ n²` is above it.*

The conclusion survives; the mechanism claim does not.

⚠ **Also: the density parameter `ρ` is never defined in the file.** I reconstructed it as
`ρ = n/√p` (checks on all four occurrences: `16/√17 = 3.88`, `32/√97 = 3.25`, `32/√1153 = 0.94`,
`32/√2113 = 0.70`). An undefined parameter inside the load-bearing claim is a real defect and
should be written down.

*Was it ever challenge-relevant?* **Essentially no — and more sharply than `THE_RESIDUE.md` §7
alone would suggest.** §7's degenerate corner is the `w=2` one, which does not literally cover
this note (`w = Θ(n)` here). The decisive statement is
`density_regime_of_the_challenge.md` L61–64: the challenge lives in the **dense** regime
`n = q^α`, `α ∈ [0.77, 0.97]`, i.e. `p ≪ n²`, i.e. `ρ = n/√p ≫ 1` — for the deployed field
`3·2^30+1`, `ρ ≈ 23000`. **So this note proves the window is clean at `ρ ≈ 1` while the challenge
sits at `ρ ≈ 10⁴`, and its own bad primes (`ρ = 3.25–3.88`) lie on the challenge side of the
divide.** It establishes emptiness precisely where the challenge is not, and finds gas precisely
in the direction the challenge lies.

**Verdict:** rigorous outputs (syndrome-ideal invariant; window gas `= 0` for `p > (2s)^{φ(n)}`;
refutation of clean-vanishing) **SURVIVE** and are identity-independent. Headline reclassified:
**SURVIVES but NOT challenge-relevant**; the "bounded / `n`-independent" sub-claim **NEEDS
RESTATEMENT**; `ρ` must be defined.

---

## 5. Actions

**DONE this session:**
1. `rem_extreme_value.md` — all 4 BROKEN lines and the L866 definition fixed; scope box added at
   §10.2 pointing to STEP 1(1). ✅
2. `Nsp_prime_dependence.md` §8.2 and `SESSION_CLOSURES.md` correction #1 — relabelled from "new
   correction" to "independent confirmation", with the three prior sources cited. ✅

**REMAINING (not done — flagged for whoever owns these files):**
3. `sporadic_variety_m5_m6.md`: L149 formula → `Σ|O| = (n/m)·T/(m−1)!`; L523 drop `[exact]` and
   record the `p*`-band sampling scope; L332 delete the withdrawn "no growth in `n`".
   **Data unaffected — I recomputed every row.**
4. `gas_large_s.md`: L124–125 (**BROKEN**, its own table refutes it) and L41–44/L108–114
   (self-similarity at `z=0`) — corrected text in §1.2b.
5. `lambda0_growth.md` L26–28, L110: retag "gas is a lower-order correction" as heuristic.
6. `gas_window_vanishing.md`: define `ρ = n/√p`; downgrade the "`n`-independent threshold"
   sub-claim; add the not-challenge-relevant scope note.
7. `THE_RESIDUE.md` L107–112: cite `zero_fiber_recursion.md` — the correction currently reads as
   new when the mechanism was Lean-formalised on 2026-07-20.
8. **Corpus hygiene, surfaced by this audit:** the symbol `s` means *group order* in
   `zero_fiber_recursion.md` (`= n`) and *disjoint-pair size* in `gas_at_large_w.md` /
   `gas_window_vanishing.md`; `e` means *stabiliser order* in the former and something else in
   `gas_large_s.md` L29. Any merged statement will silently mis-read.

**No banked theorem, no Lean result, and no headline conclusion changes anywhere.**

## 6. The recurring failure mode this audit actually exposes

The orbit correction is minor. What the audit repeatedly surfaced is a *different* and much more
consequential pattern, hit **five independent times**:

> Measurements were taken only at primes near `p*` (the crossover), and the resulting "no growth"
> / "gas is empty" / "`N_sp ≤ 2`" conclusions are artefacts of never sampling `p ≈ p_min`.

Instances: `sporadic_variety_m5_m6.md` L523 (five primes straddling `p*`, never `p=193`);
L332 ("no growth in `n`", already retracted); `gas_at_large_w.md` L32–34 ("gas `= 0` at every
`p ≥ 97`" at `n=16` — but the density null predicts sporadics only for `p ≲ n^{3/2} = 64`, so
this measurement has **no arithmetic content** and the one informative column, `p = 17`, is
dismissed as "degenerate"); `rem_extreme_value.md` §10 ("`N_sp ≤ 1`", retracted at L798); and the
whole `p`-dependence question that `Nsp_prime_dependence.md` was written to answer.

**Recommendation: any future measurement over primes must include `p_min(n)` explicitly, and any
"X is empty/bounded" claim must state the sampled `p`-range.** This is a bigger lesson than the
orbit correction that triggered the audit.
