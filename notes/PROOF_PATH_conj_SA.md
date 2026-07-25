# The proof path for Conj:SA — one map, all lenses

*2026-07-26. Step-back synthesis of the `c1_pi_newton_identity.md` thread against the standing
corpus. No new results here; this is the map. Every claim carries its tag and its home.
Companions: `c1_pi_newton_identity.md` (the working note), `c1_fold_sieve.md`,
`c1_chebotarev_exc.md`, `c1_automatic_norms.md`, `general_crystal_theorems_G1-G4.md`.*

---

## 0. The target, correctly stated

**Conj:SA.** `Exc(p) ≤ C·n³` for `p ≡ 1 (mod n)`, `p ∈ [n², 4n²]`.

Full-window censuses (`c1_exc_full_window.py`), *complete* windows, not sampled:

| `n` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| primes | 15 | 23 | 49 | 68 | 133 |
| **max `Exc/n³`** | 0.141 | 0.141 | **0.281** | 0.0396 | 0.0282 |
| at `p` | 337 | 1217 | 7937 | 33409 | **65537** |

> **`Exc = Θ(n³)`, not `o(n³)`.** `K ≍ n²/4` is *one full Aut-orbit*
> (`c1_chebotarev_exc.md:169`). The conjecture is about a **constant**, and every `≪` target in
> the campaign — `W(n) ≪ n`, `P(q|Nβ) ≪ 1/q`, `K ≪ n²` — was the wrong *shape* of claim.

Extremes sit on structurally special primes: `257 = F₃`, `65537 = F₄`, and `7937`
(`p7937_reexamined.md`). That is C1's sparse-exceptional clause showing up, not drift.

---

## 1. The reduction chain

```text
Exc(p) = n · K_orb(p)                                    [THM banked, c1_chebotarev_exc.md:45]
K(p)   ≤ (#v₂ values at p) × (max Aut-orbit ≤ n²/4)      [THM, ideal factorization]
⟹ Conj:SA  ⟸  #v₂ values at a hot prime = O(1)
```

and `#v₂ = O(1)` follows from three inputs:

| | input | status |
|---|---|---|
| **1** | `v₂ = k₀`, an explicit combinatorial statistic | **`[THM]`** |
| **2** | the law of `k₀`: exact rationals, `n`-independent | **`[THM]`** exactly computable |
| **3** | `T = O(1)` window-ready orbits per hot prime | **`[OPEN]` — Lemma E (E5′)** |

**One open input.** Everything else is closed.

---

## 2. The factorization that made it tractable

A window-ready `α` has `N(α) = ±2^{v₂}·p`: a **pair of coordinates**, and the thread's central move
was separating them.

| coordinate | governed by | status |
|---|---|---|
| **`v₂`** (2-adic) | Theorem N′ — `𝔽₂` polynomial arithmetic | **CLOSED**, five equivalent lenses |
| **odd** (the prime) | shared primitive divisor / fibre count | **OPEN** = Lemma E |

Measured consequence (§2m): the odd coordinate **saturates at `O(1)` primes** (3 at `n=64`, two
independent seeds identical), while `v₂` spreads over `O(log n)` values. **The hard coordinate is
the finite one; the growing one is exactly computable.** That is the most favourable split
available.

---

## 3. Coordinate 1 — `v₂`. Closed, five ways.

All five are the same theorem seen from different sides:

| lens | statement | home |
|---|---|---|
| **`𝔽₂` root multiplicity** | `v₂ = v_{(x+1)}(f mod 2)` — multiplicity of `x=1` | §2s **the source form** |
| π-adic Newton polygon | `v₂ = min_k(k + φ(n)v₂(S_k))`, `S_k` binomial moments | §0 Theorem N |
| submask / Lucas | `v₂ = min{k : Σ_{e ⊇₂ k} f_e odd}` | §0 Cor N′ |
| bit-automaton | synthetic division by `x+1`; `≤2^{\|E\|}` states, `n`-independent | §2r |
| Reed–Müller / decreasing monomial | `v₂ ≥ a ⟺ f mod 2` in a downset code | §3 |

Why it collapses: over `𝔽₂`, `Σ_k C(e,k)x^k = (1+x)^e`, so the superset transform *is* `x ↦ 1+x`;
and `n = 2^v` makes `x^n−1 = (x+1)^n`, so `𝒪/(2) = 𝔽₂[x]/(x+1)^n` with `𝔭₂ ↔ (x+1)`.

**Corollaries that came free:**

- **Lemma D = Frobenius.** `f(x²) = f(x)²` in char 2, so folding doubles `v₂` (§2s). One line.
- **`base(m) + R_m`** is a *consequence*, not a route (§2b) — recovered exactly on the corpus's own
  `Fold_33` locus, `n=16` exhaustive.
- **`★' = NC + L` needs no hypothesis.** Theorem N covers the `4+4` escapes and all four named
  counterexamples where unconditional `★'` is false (§1).
- **`R_2(n) = {2^j : 0 ≤ j ≤ v₂(n)−4}`** falls out (§1).
- The `k₀` law is **exact rationals** — `1/2, 1/4, 15/128, 17/256, 15/512, 15/1024, 0, …` — with a
  structural zero at `j=7` (§2r).

---

## 4. Coordinate 2 — the odd part. Open, and precisely located.

**Observation B `[THM]`.** `β = f(ζ²)`, so `N_n(β) = N_{n/2}(f)²` — Thm H in one line — and the
`both` fold-OK condition becomes

```text
q | Res(Φ_{2^v}, f)   and   q | Res(Φ_{2^{v−1}}, f)
```

i.e. **one prime dividing two consecutive cyclotomic factors of the same `f`**; equivalently, `f`
vanishes mod `q` at both `ω` and `ω²`. That is the corpus's "ideal privacy" / Zsygmondy-mirror
axiom (`submission_stark_prime_admissibility.md` §806), now in minimal form.

**Lemma E, corrected (E5′) `[OPEN]`.** *Restricted to the window-monoprime stratum, the only units
`u` with `α, uα ∈ S` are torsion.* Equivalently `S → {ideals}` is injective up to translation ×
scaling, **on that stratum**.

The window restriction is load-bearing: without it (E5) is **false**, by the translate family
`f_t = 1_A − 1_{A+t} = (1−ζ^t)γ_A`, whose `φ(n)/2` odd-`t` members share one ideal
(verified: `|N| = 34` for all 8 odd `t` at `n=16`; `898` for all 16 at `n=32`).

**What must be proved:** classify

```text
Σ_{A'} ζ^{a'} − Σ_{B'} ζ^{b'}  =  u·( Σ_A ζ^a − Σ_B ζ^b ),   |A|=|B|=|A'|=|B'|=3,  u a unit.
```

At `u = 1` this is a vanishing sum of 12 roots of unity, which **G1 settles** for `n = 2^k` (lattice
generated by antipodal pairs; Rédei–de Bruijn–Schoenberg, Lam–Leung). So the gap is exactly a
**unit-twisted RdBS for 2-power `n`** — one level up in machinery the corpus already owns.

---

## 5. The lens table — what each reaches, and what it cannot

| lens | reaches | verdict |
|---|---|---|
| `𝔽₂` polynomial / root multiplicity | `v₂`, completely | **works** — the source form |
| automaton / BDD | `v₂` + its exact law + `O(2^{\|E\|}\log n)` algorithm | **works** |
| Reed–Müller / decreasing monomial | `v₂ ≥ a` as code membership | **works**, structural |
| Newton polygon (π-adic) | `v₂` | **works** |
| Frobenius (char 2) | fold doubling (Lemma D) | **works** |
| norm tower | `β = f(ζ²)`, Thm H | **works** |
| G1 / RdBS vanishing sums | untwisted Lemma E | **works** (classical) |
| condensate + gas | root set `= μ_d ∪` isolated; fold OK ⟺ gas at order `n/2` | **works** (measured) |
| Chebotarev / `Exc` ensemble | the constant, `n = 16…256` | **works** (measured) |
| **`𝔽₂` on Lemma E** | — | **provably powerless** (§2s): mod 2, `f' = ūf` says only that valuations agree |
| **Amoroso–Dvornicich / Lehmer** | — | **fails**, quantified: gives `2^a p ≤ 5.24^{n/2}`, no contradiction; the AD threshold `0.134 ≪ log 6` |
| **ESS / S-unit equations** | — | **fails**: field-independent in the *field*, not the *rank*; ranging over all units forces rank `n/4−1` |
| **per-rep rate statistics** | — | **fails at `n≥64`**: stratum dominated by `O(1)` Norm types, so rates measure resampling (§2k) |

---

## 6. Dead ends closed this thread (the negative ledger)

Worth as much as the positives — each is effort no one needs to spend again.

1. `n=16`'s `0/5408` "exact rejection" is a **finite-size artifact** — one slot below the ceiling
   `6^{n/4}`; 1.5% of reps even clear `|Res| ≥ q` (§2f).
2. The `7×` excess **understates** by `1/φ ≈ 7`; conditioned on eligibility it is `≈45×` (§2h).
3. `1/q` fails in **opposite directions** at `n=16` and `n=32` — not a null that brackets (§2g).
4. `W(n) ≪ n` is **not** "empirically dead" — `Θ(n)` scaling is fine, the constant is ≈16–19; I
   asserted otherwise twice and was wrong twice (§2l).
5. Per-rep rates are the wrong statistic at `n=64` (§2k).
6. (E5) unrestricted is **false** — translate family (§2s).
7. `𝔽₂` methods cannot touch Lemma E (§2s).
8. AD/Lehmer and ESS both fail, for stated reasons (§2q).

---

## 7. Status ledger

| item | tag |
|---|---|
| Theorem N / N′ (`v₂` = root multiplicity) | **[THM]**, 6162 cases, 0 false |
| Lemma D (fold doubling = Frobenius) | **[THM]** |
| Observation B (`β = f(ζ²)`, Thm H) | **[THM]**, 1856/1856 |
| Ideal factorization `(α) = 𝔭₂^a𝔭_i` | **[THM]** |
| `k₀` exact law, `n`-independent | **[THM]** exact rationals; measured to 3–4 dp |
| odd coordinate saturates at `O(1)` primes | **[MEASURED]** 2 seeds, `n=64` |
| `Exc/n³ ≤ 0.29`, `n = 16…256` | **[MEASURED]** full windows |
| fold OK ⟺ gas element at order `n/2` | **[MEASURED]** 5408/5408 + 1490/1490 |
| **Lemma E (E5′)** | **[OPEN] — the only remaining input** |
| Conj:SA | **[COND on E5′]** |

---

## 8. If you want one sentence

*`Exc` is `Θ(n³)` with a constant, the constant is governed by a pair `(v₂, p)`, the `v₂`
coordinate is completely settled by an elementary `𝔽₂` fact — `v₂` is the multiplicity of `x=1` in
`f mod 2` — and everything that remains is one classification in characteristic zero: a
unit-twisted Rédei–de Bruijn–Schoenberg on the window-monoprime stratum.*
