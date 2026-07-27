# The collision residue is **not** relation-free — it carries a *syndrome* condition the relation search could not see

*2026-07-27. The five relation-generators cover `69.2 / 64.6 / 51.0 %` at `n = 64/128/256`, leaving a
residue that **grows**. Characterising it shows the residue is not structureless: it is enriched
`20–27×` on `e₁ ∈ μ_n`, a condition on the **syndrome** rather than on the four pair-variables — which
is exactly the class of structure a search over relations in `(x,y,z,w)` is blind to by construction.
(Unrelated to `notes/THE_RESIDUE.md`, which is the 2026-07-21 canonical statement of `(R)`.)*

---

## 1. Coverage and residue `[MEASURED — full windows]`

| `n` | primes | collisions | product | ratio | signed ratio | negation | quadrature | **union** | **residue** |
|---|---|---|---|---|---|---|---|---|---|
| 64 | 49 | 2496 | 1280 | 1088 | 832 | 512 | 768 | **1728 (69.2 %)** | 768 (30.8 %) |
| 128 | 68 | 8320 | 2944 | 4608 | 2176 | 2176 | 1792 | **5376 (64.6 %)** | 2944 (35.4 %) |
| 256 | 133 | 53248 | 15360 | 19712 | 9856 | 10752 | 9344 | **27136 (51.0 %)** | 26112 (49.0 %) |

Union decays `≈ n^{−0.22}` — slower than the two-family `n^{−0.34}`, but still losing ground. **The
residue is half the collision set at `n = 256` and growing.**

---

## 2. `[FINDING]` quadrature `⟺` `p₂ ∈ μ_{n/2}` — an equivalence, not an implication

The algebra gives one direction: a quadrature pair (`x² + y² = 0`) forces `p₂(A) = α² ∈ μ_{n/2}`.
Over **full windows** the two counts are **equal**:

```text
      n = 64 :   quadrature 768  =  768  with p₂ ∈ μ_{n/2}
      n = 128:   quadrature 1792 = 1792  with p₂ ∈ μ_{n/2}
```

So among collisions the converse holds too. `[The single-prime check at (256, 65537) gave 2688 against
3200, i.e. the converse failing there — so this is an equivalence over the window, not prime-by-prime.]`

**The mechanism, and its limit.** `p₂ = e₁(A²)` is a sum of three elements of `μ_{n/2}`, so
`p₂ ∈ μ_{n/2}` is the 4-term vanishing sum `s₁+s₂+s₃ − s₄ = 0` in `μ_m`, `m = n/2` — the `F_p` analogue
of the setting of **Mann's theorem / Conway–Jones** over `ℂ`, where every vanishing sum of roots of
unity decomposes into primitive subsums. Its *degenerate* solutions (a proper subsum vanishing,
`s_i + s_j = 0`, possible since `−1 ∈ μ_m`) number `≈ 3m²`, against a random count `≈ m⁴/p ≈ m²/4`.

`[MEASURED — and paucity FAILS]`

| `n` | `m` | `p` | total | degenerate | deg % | **non-degenerate** | `3m²` | random `m⁴/p` |
|---|---|---|---|---|---|---|---|---|
| 32 | 16 | 1153 | 720 | 720 | **100 %** | **0** | 768 | 57 |
| 64 | 32 | 4289 | 2976 | 2976 | **100 %** | **0** | 3072 | 244 |
| 128 | 64 | 17921 | 13632 | 12096 | 88.7 % | **1536** | 12288 | 936 |
| 128 | 64 | 18049 | 12096 | 12096 | 100 % | 0 | 12288 | 930 |
| 256 | 128 | 65537 | 73344 | 48768 | 66.5 % | **24576** | 49152 | 4096 |
| 256 | 128 | 67073 | 51840 | 48768 | 94.1 % | 3072 | 49152 | 4002 |

> **The `F_p` analogue of Mann's theorem holds exactly for `m ⩽ 32` and FAILS from `m = 64` on.** The
> degenerate count tracks `3m²` throughout (`720/768`, `2976/3072`, `12096/12288`, `48768/49152` — the
> shortfall is inclusion–exclusion). What grows is the non-degenerate part: `0, 0, 1536, 24576`. At a
> *typical* prime it sits at the random value `m⁴/p` (`3072` vs `4002` at `p = 67073`); at the **hot**
> prime `65537 = n²+1` it reaches `24576 = 1.5m²`, half the degenerate count and `6×` random.

**So level 1 is the same problem, not a solved one** — bulk plus a hot-prime excess, at `k = 4` instead
of `k = 6`. What it *is* is far more tractable: `m³` work instead of `n⁶`, exactly solvable at scales
where Conj:SA is not.

`[AND IT EXPLAINS THE ONE FAILURE OF §2's EQUIVALENCE]` The quadrature `⟺ p₂ ∈ μ_{n/2}` equivalence
held over full windows at `n = 64` and `n = 128` and **failed at the single prime `(256, 65537)`**
(`2688` against `3200`). That is exactly where the level-1 non-degenerate solutions appear — `m = 128`,
`p = 65537`, the same hot prime. The two measurements were taken independently and agree.

---

## 3. `[THE POINT]` the residue is enriched on a **syndrome** condition

| | `n = 64` | `n = 128` | `n = 256` |
|---|---|---|---|
| residue collisions | 768 | 2944 | 26112 |
| residue **rotation orbits** | **12** | **23** | **102** |
| residue with `p₂ ∈ μ_{n/2}` | **0 (0.0 %)** | **0 (0.0 %)** | **0 (0.0 %)** |
| residue with **`e₁ ∈ μ_n`** | **256 (33.3 %)** | **640 (21.7 %)** | **3840 (14.7 %)** |
| random rate `≈ 1/(2n)` | 0.78 % | 0.39 % | 0.195 % |
| **enrichment** | **43×** | **56×** | **75×** |

**The residue's enrichment on `e₁ ∈ μ_n` GROWS across three scales — `43× → 56× → 75×` — on `12`, `23`
and `102` orbits.** That is the strongest and best-supported signal in this note.

> ### The residue is **not** relation-free. It concentrates on `e₁ ∈ μ_n` — the *first* syndrome
> coordinate landing back in `μ_n`, exactly as the quadrature family is the *second* coordinate
> landing back in `μ_{n/2}`.

**Over ALL collisions, both syndrome conditions are strongly and stably enriched:**

| `n` | collisions | `e₁ ∈ μ_n` | `p₂ ∈ μ_{n/2}` | either |
|---|---|---|---|---|
| 64 | 2496 | 384 (15.4 %) ×19.7 | 768 (30.8 %) ×78.8 | 1152 (46.2 %) |
| 128 | 8320 | 640 (7.7 %) ×19.7 | 1792 (21.5 %) ×110.3 | 2432 (29.2 %) |
| 256 | 53248 | 4096 (7.7 %) **×39.4** | 9856 (18.5 %) ×189.5 | 13952 (26.2 %) |

`[CORRECTED — I claimed the wrong thing here]` I wrote that `e₁ ∈ μ_n` is "enriched `19.7×` at both
scales, identical to three digits", and called that stability "stronger evidence than any single-scale
excess in this note". **`n = 256` breaks it: `×39.4`.** The rate went `15.4 → 7.7 → 7.7 %` while the
random rate halved at each step, so the two equal `19.7`s were an artifact of the rate happening to
halve once and then not. **The enrichment does not plateau — it grows**, which agrees with the residue
ladder (`43 → 56 → 75×`) and is the honest form of the claim. This is the **seventh** two-scale
coincidence this session to break at the third scale.

And the condition is
*largely disjoint from the relation families*: two thirds of the `e₁ ∈ μ_n` collisions (`256` of `384`
at `n = 64`; `640` of `640` at `n = 128`) lie in the residue.

**Adding it to the relation families lifts coverage substantially:**

```text
      n = 64 :   69.2 %  →  79.5 %      (residue 768 → 512)
      n = 128:   64.6 %  →  72.3 %      (residue 2944 → 2304)
```

**This is why the relation classification missed it.** Every relation classified — product, ratio,
signed ratio, negation, quadrature — is a multiplicative condition on the four pair-variables
`(x,y,z,w)`. `e₁ ∈ μ_n` is a condition on `α + σ_P`, i.e. on the **syndrome**, and no monomial in
`x,y,z,w` expresses it. A search over `Πx^{m_i} = c` is structurally blind to it. **So the "residue"
was never the generic stratum I called it — it is the part of the structure my coordinates could not
represent.**

`[RESOLVED — and in the usual direction]` `λ ∈ μ_n` and `e₁ ∈ μ_n` returned **identical counts** at two
scales (`256/256` at `n = 64`, `640/640` at `n = 128`), which looked like a hidden equivalence. **`n = 256`
breaks it: `3840` against `5120`.** They are *not* equivalent, and `e₁ + λ = α + β` never implied they
should be. **That is the sixth two-scale coincidence this session to break at the third scale** — the
rule earns its keep again.

`[SAMPLE-SIZE CAVEAT, and it is severe]` The residue comprises **12 and 23 rotation orbits**. The
`33.3 %` and `21.7 %` are `4/12` and `5/23` orbits. The enrichment is large enough that 4 orbits is
significant against a `1/n` rate (expected `0.19` orbits), but the *percentages* carry no precision and
I would not read a trend from them. This is the same effective-sample trap that made the first two
versions of the relation search vacuous.

---

## 4. What this changes

1. **The classification is incomplete by construction, not by exhaustion.** The proof that only new
   primitive patterns `m` can contribute, and that `|m_i| ⩽ 3` exhausts them, still stands — but it is
   now revealed as a statement about a *proper subclass*. There is at least one more axis: conditions
   on the syndrome.
2. **The two known syndrome conditions form a tower.** `e₁ ∈ μ_n` (level 0) and `p₂ ∈ μ_{n/2}`
   (level 1). The fold `Σ(A) = (e₁(A), e₁(A²))` says these are **the same condition applied at two
   consecutive levels of the 2-tower** — which is the corpus's oldest structural observation,
   reappearing as the organising principle of the collision set.
3. **The level-1 mechanism is paucity** (§2). At level 0 the analogous object is the 3-term equation
   `a₁+a₂+a₃ = e₁` with everything in `μ_n`, whose count is the `k = 3` case — one below `R₂` and two
   below Conj:SA. Whether *its* solutions are dominated by a degenerate family is the direct next
   question, and it is a smaller problem than Conj:SA.

---

## 5. Status

| item | tag |
|---|---|
| coverage of five generators: `69.2 / 64.6 / 51.0 %`, decaying `n^{−0.22}` | **[MEASURED]** |
| residue is `49 %` at `n = 256` and **growing** | **[MEASURED]** |
| **quadrature `⟺` `p₂ ∈ μ_{n/2}`** over full windows (`768=768`, `1792=1792`) | **[THM one way + MEASURED converse]** |
| degenerate solutions of `s₁+s₂+s₃ = s₄` in `μ_{n/2}` outnumber random `≈12×` | **[DERIV]** |
| **residue has `p₂ ∈ μ_{n/2}` exactly `0 %`** | **[MEASURED]** |
| **residue is `≈21–27×` enriched on `e₁ ∈ μ_n` — a SYNDROME condition** | **[MEASURED]** |
| ⟹ **the relation search was blind to this class by construction** | **[DERIV — the point]** |
| `e₁ ∈ μ_n` and `p₂ ∈ μ_{n/2}` are the same condition at two levels of the fold | **[DERIV]** |
| `λ ∈ μ_n` and `e₁ ∈ μ_n` gave identical counts — unexplained | **[OBSERVED — not claimed]** |
| residue = **12 and 23 orbits**; percentages carry no precision | **[CAVEAT]** |
