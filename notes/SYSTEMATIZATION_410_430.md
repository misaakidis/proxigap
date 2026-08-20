# Systematization of the window `ea3f9735 → HEAD`

**Method: backwards.** The window is walked newest-first, and **a later statement always wins**.
Where an older claim survives, it is restated in its current form; where it does not, it is filed
in the supersession ledger (§3) and never quoted forward again. The boundary commit `ea3f9735`
(the 66-item skeleton) is therefore the **baseline being corrected**, not a source.

Rationale: the window's own audit found a corrected constant still living in six paper-facing
files. That happens when supersession is recorded only in prose. Here it is a table.

---

## 1. The window

22 commits, `ea3f9735` (exclusive) → `2a3e4058`, plus uncommitted `CHAIN_PARAMETRIC.md`.

| commit | contributed | fate |
|---|---|---|
| `9738b502` R410 | Johnson = our own double count; Spread Lemma | 410-D withdrawn next round |
| `b22c3564` R411 | scheduled mean overlap `= s²/n` **identically**; Johnson radius is a *crossing* | **stands**; ancestor of the blindness lemma |
| `6835764a` R412 | vote dichotomy (gap repair); rate scope | repair stands; its census superseded |
| `85af366d` R413 | TIV named; dichotomy theorem modulo Keystone | **stands** |
| `9081877f` AUDIT | D1–D30, P1–P19, F1–F10, S1–S13 | **F1 is the window's hinge** |
| `bbac1f04` `5f6725f8` | handoff, synthesis | record only |
| `c3d7995a` LANDING | re-founding; `e_j(T) ≡ C(m,j) (mod 𝔮)` | **stands** |
| `5d11286d` R417 | smoothness = total ramification at 2; **F1 confirmed** | **the most consequential item in the window** |
| `bfc20210` R418 | closed form; address calculus `v(x^c − 1) = c & −c`; trichotomy | closed form = prior art (M1); address law stands |
| `d56ea833` R419 | reciprocity `ℱ_j = ℱ_{m−j}` | stands (from R377-A) |
| `e7b8671d` R420 | Johnson/Elias placed at the archimedean place | prior art R341 |
| `bb31175e` R421 | char-0 rigidity; `a = 0,2,4` closed | stands |
| `a14df528` R422 | the bound is a domain invariant; the prime owes one thing | form superseded by 429-F |
| `a1a8503c` R423 | FRI as equations; cleanness is single-level | stands |
| `36d27bc7` R424 | the parametric system; `X(n,δ)` | **stands — it is VI.1** |
| `d98f1006` R425 | dirt demand corrected | superseded by 429-F |
| `919279f2` SYNTH | record | — |
| `dc98856e` R426 | **blindness lemma**; Lam–Leung identification; ladder theorem; Kummer subcube | stands, minus 426-E and 426-L |
| `769537b0` R427 | half-adder / convolution law; carry formula; Toeplitz system | stands; 427-D = prior art (M1/M2) |
| `5940b46d` R429 | dyadic layers; Newton valley; **dictionary pinned**; **census is tight**; `P ⊎ U` | **stands — the window's terminus** |
| `2a3e4058` CIRCUIT | the certificate as ~3k gates; the problem is *positional* | artifact, not a claim |
| *uncommitted* | `CHAIN_PARAMETRIC.md`, 52 items | the systematized form |

---

## 2. The current claim set

Newest form only. Ids are the parametric chain's; `home` is where the current form lives.

### Domain
| id | statement | home |
|---|---|---|
| `DOM.RAMIFY` | `n = 2^k ⟺ 2` totally ramified; `v_𝔮(2) = h`, residue field `𝔽₂` | LANDING, R417 |
| `DOM.LOWBIT` | `v_𝔮(x^c − 1) = c & −c` | R418-E, confirmed at rung 3 in R426-O |
| `DOM.FROB` | fold `= x ↦ x²  ≡` Frobenius `(mod 𝔮)`; on addresses `c ↦ 2c` | LANDING |

### Pencil calculus
| id | statement | home |
|---|---|---|
| `PEN.CLOSED` | `E_T(z) = (1+z)^m ∏(1 + θφ_c)`, `θ = z/(1+z)` | R418-A (**= Part 2 chain M1**) |
| `PEN.KUMMER` | live index set is a subcube: `d = j−ν` ranges over submasks of `¬(m−j)` | R426-P |
| `PEN.DIGITAL` | `e_j(T) ≡ C(m,j) (mod 𝔮)` for every `T` ⟹ `C(m,j)` odd ⟹ `ℱ_j = ∅` | LANDING; **= Lam–Leung at a prime power**, R426-I |
| `PEN.RECIP` | `ℱ_j = ℱ_{m−j}`; `V(T)` symmetric, odd-only, `mod 4`-preserving | R419-A |
| `PEN.EXACT` | `e_j = 0 ⟺ Φ_n \|` level-`j` mask `⟺ N_σ = N_{σ+h} ∀σ` | R426-I |

### Ladder
| id | statement | home |
|---|---|---|
| `LAD.LEVEL` | `e_j(π^t T) ≡ 0 (mod 2)` at every tower level | R426-J |
| `LAD.CHAIN` | `e_j^{(b)} ≡ (e_j^{(b+1)})² (mod 2)` ⟹ rungs are **nested** | R428-A |
| `LAD.LOOKAHEAD` | `bit_i(G_b(r)) ≡ e_{2^i}(1_T \| c ≡ r)`; layer 0 linear | R428-B |
| `LAD.FLOOR` | `v_𝔮(h_ν) ≥ Λ_T(ν)` (greedy over lowbits) | R428-C |

### Layers
| id | statement | home |
|---|---|---|
| `LAY.DYADIC` | `v₂(C(m−ν, j−ν)) = ℓ − v₂(j−ν)`; `2^{r−1}` terms in layer `r` | R429-A |
| `LAY.FOLD` | layer `r`'s minimal index `= 2^{ℓ−r} − 1`; the layer stack **is** the fold tower | R429-B |
| `LAY.NEWTON` | `f(r) = r·v_𝔮(2) + Λ_T(2^{ℓ−r}−1)`; strict min + unit leading coeff ⟹ `e_j ≠ 0` | R429-C |

### Carry grading
| id | statement | home |
|---|---|---|
| `STR.CARRY` | `T = P ⊎ U`, `t := \|U\|/2`; `E_T(z) = G(z²)·D(z)` | R427-A, R429-G |
| `STR.EVEN` | `t = 0 ⟺ E_T ∈ 𝔽[z²] ⟺ e_j = 0 ∀ odd j`; count `C(n/2, m/2)` | R429-E (**= chain M3 + G4**) |
| `STR.SELECT` | `j` odd ⟹ `e_j = Σ_{i<t} ± d_{2i+1}(U)·g_{(j−2i−1)/2}(P)`, `t` terms | R430-A |
| `STR.DESCENT` | `t = 1 ⟹ e_j(T) = 0 ⟺ e_{(j−1)/2}(P) = 0` — the same problem at `n/2` | R430-C (**= chain M2**) |
| `STR.FIXPOINT` | `a′ − 2 = (a−2)/2`, rate-independent, unique attracting fixed point `a = 2` | R430 (V.6) — **new** |
| `STR.HYPER` | `t ≥ 2`: one linear relation on `t` consecutive `G`-coefficients, normal `= (d₁, −d₃, …)` | R430-E; **names R408's `V_S`** |
| `STR.IDENT` | TIV `=` carry word `=` Theorem A's ternary vector — one object | R429-G |

### Scope
| id | statement | home |
|---|---|---|
| `SCO.BLIND` | every `ε ≥ 1/\|𝔽\|` and `𝔮` carries no `p` ⟹ **no purely digital `ε` bound exists** | R426-A |
| `SCO.PIGEON` | two good `z` sharing an agreement set ⟹ CA, no size condition | R426-B (**= Part 1 chain D**) |
| `SCO.JOHNSON` | the Johnson radius is a *crossing*; at capacity the second moment is blind | R411-B/D |
| `SCO.NORTH` | `v_𝔮(α) ≤ [K:ℚ]·log₂‖α‖_∞` — does not bind | R429-H (**prior art R305, sharper**) |

### Accounting
| id | statement | home | status |
|---|---|---|---|
| `ACC.X` | `X = log₂ C(n/2, m/2) = (n/2)H(δ) − ½log₂(πnδ(1−δ))` | R424 | **derived** |
| `ACC.RATIO` | `X + log₂(1 + Θ) ≤ A`, `Θ = Σ_{t≥1} Ξ_t/Ξ₀` — a **ratio**, not a difference | R429-F | proved |
| `ACC.T1` | `log₂(Ξ₁/Ξ₀) = −(n/4)H(ρ) + 2log₂(ρn) − ½ + o(1)` | R430 (V.8) | proved |
| `ACC.EXCESS` | `Θ` small | — | **EMP** — the only measured load-bearing item |

---

## 3. Supersession ledger

| # | superseded | by | when |
|---|---|---|---|
| 1 | census `2^{109.47}` (R400) → `2^{111.1}` (R412) | the **crystal**, i.e. stratum zero | R417 F1 |
| 2 | available conditions `Σ_b 2^{b−1} = n/2 − 1` (426-L) | rungs are **nested**; content = top rung only | R428-A |
| 3 | dirt demand `N₀ ≤ 2^{26.5}` (R386/398/400/422) → `N₀ ≤ 6` (R425) | `1 + Θ ≤ 2^{A−X}` — **no `N₀` at all** | R429-F |
| 4 | budget as a **difference** (`X + slack ≤ A`) | budget as a **ratio** | R429-F |
| 5 | census as a bound to be improved | census is **tight** (stratum zero exactly realised) | R429-E/F |
| 6 | "crystal" as an object name | the **carry grading** `t = \|U\|/2` | this session |
| 7 | 426-Q "exactly one surviving term" | layer 0 of a **dyadic stack** of `ℓ+1` layers | R429-A |
| 8 | Johnson as an available tool at capacity | a *crossing*; blind at capacity | R411-B → R426-A |
| 9 | `W(k)` as a separate notion | `Ξ_t` — the carry-graded stratum | R429-G |

## 4. Retractions inside the window

| claim | withdrawn by | reason |
|---|---|---|
| 410-D forced clustering | 411-C | 410-C's margin was a dropped term; scheduled mean overlap `= s²/n` identically |
| 426-E orbit halving of the census | 426-H | `ℱ_j = ℱ_{m−j}` identifies two *levels*, it is not a group action on configurations |
| 426-L's rung independence | 426-T, then 428-A | the rungs are a nested chain |
| 429-C's first `f(r)` table | 429-D | computed with the wrong `v_𝔮(2)` and a wrong `Λ_T`, from an unpinned dictionary |

Also recorded: the audit's **F2** — R412-B's census silently re-imported the **retracted** R399
flip lemma through `525 = 1 + N₀`. A retraction that did not propagate is how #1 survived
three rounds.

## 5. What the 66-item skeleton needs

| item | action |
|---|---|
| 18 answer point | **gains a second derivation**: `STR.FIXPOINT` — the fold's fixed point, rate- and field-free |
| 20–21 vacuity | **gains a third**: `SCO.BLIND` |
| 39–45 norm identity → rung halving | **absorbed** into `STR.CARRY`/`STR.EVEN`/`STR.DESCENT` |
| 41 pair-free automatics | sharpened to `STR.EVEN` (exact, not merely field-value-free) |
| 51 Keystone | slack is `2^{A−X}` and **multiplicative**, not "twenty bits" |
| 60 the number | ladder-era; restate as stratum zero (tight) + `Θ` |
| 64 dirt | `2^{26.5}` → the `Θ` bound |
| — new | `PEN.DIGITAL`, `PEN.KUMMER`, `LAD.CHAIN`, `LAY.*`, `STR.*` |

## 6. Open, after the backwards pass

```
K1   Σ_{t ≥ 2} Ξ_t / Ξ₀        exact form in STR.HYPER; measure unbounded
K2   the ACC.EXCESS weight law  measured, not proved            [EMP]
K3   the lattice input          [RSD]-conditional, or direct
```

Everything else in §2 is unconditional and instance-free.

## Fences

This is a systematization, not new mathematics: every entry in §2 is restated from a commit in
the window. Three entries are **prior art re-derived inside the window** and are marked as such
(`PEN.CLOSED` = M1, `STR.EVEN` = M3+G4, `STR.DESCENT` = M2, `SCO.PIGEON` = chain D,
`SCO.NORTH` = R305); their homes are given as the *earlier* source where one exists. The
supersession ledger is the operative output — nothing in §3 may be quoted forward.
**The prize is not proved.**
