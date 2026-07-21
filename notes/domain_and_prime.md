# Is the structure "domain + primes"? Yes — and precisely so

*2026-07-21. Answer to that question, worked out from `THE_FORMULA.md`. The two terms' boundaries
are **exactly** the field and the domain; the object is measured against each in turn; and the two
are **coupled** by `n | p−1`, which is `THE_ROOT`. This also says what a third term would have to
be measured against — and there is nothing left.*

---

## 1. The attribution is exact

```
    log₂ Λ_max  ≈  max ( nH(μ) − γn·log₂p ,  H(μ)/(2γ) )
```

| term | poly ⟺ | boundary set by |
|---|---|---|
| **capacity** `nH(μ) − γn·log₂p` | `γ ≥ H(μ)/log₂p` — **the `n` cancels** | `log₂p` = **THE FIELD (prime)** |
| **blindness** `H(μ)/(2γ)` | `γ ≥ H(μ)/(2C·log₂n)` — **no `p` appears at all** | `log₂n` = **THE DOMAIN** |

**[VERIFIED]** at `ρ = 1/2`:

| `n` | `log₂p` | `γ_c` (domain) | `γ_sat` (field) | binds |
|---|---|---|---|---|
| `2^16` | 31 | 0.0312 | **0.0323** | **FIELD** |
| `2^20` | 31 | 0.0250 | **0.0323** | **FIELD** |
| `2^20` | 64 | **0.0250** | 0.0156 | **DOMAIN** |
| `2^24` | 64 | **0.0208** | 0.0156 | **DOMAIN** |

So: **32-bit fields are field-limited, 64-bit are domain-limited** — the crossover at `p = n^{2C}`
is exactly where the two structures trade places.

## 2. The reading: one object, measured against two things

Three ingredients, and only three:

```
    the OBJECT :  nH(μ)          — which m-subset was chosen
    the FIELD  :  γn·log₂p       — how much the syndrome can record
    the DOMAIN :  B·H(μ)         — what the block structure makes invisible
```

> **The object is measured against the field (can it be recorded?) and against the domain (can it
> be seen?). It leaks whichever comparison it loses.** `Λ_max` is the larger deficit.

That is the whole of the known structure, and it is why "domain + primes" is the right answer:
those are precisely the two things the object is weighed against.

## 3. They are not independent — the coupling is the root

`μ_n ≤ 𝔽_p^×` forces `n | p−1`, hence **`p > n`**. So the field and the domain cannot be chosen
freely against each other. That coupling is exactly `THE_ROOT.md`'s thesis, and it has two visible
consequences already recorded:

- **It fixes which boundary can bind.** `γ_sat > γ_c` iff `p < n^{2C}`; both deployed families sit
  on opposite sides, and the window is widest at the balance point `p ≈ n²`.
- **It kills the global route.** The Fourier/character-sum argument needs `γ < 1/√p`, and `p > n`
  forces `1/√p < 1/√n ≪ 1/log n`. The route fails *because* the domain must live inside the field
  (`global_fourier_pincer.md`).

So the coupling is not a technicality — it is simultaneously why the two boundaries interact and
why the one globally-acting method is unavailable.

## 4. What this says about the missing third term

If `Λ_max` leaks for a third reason, that reason must be a *third thing the object is measured
against*. The formula's structure says what the candidates are, and both are taken:

- against the **field's capacity** → term 1;
- against the **domain's blindness** → term 2.

There is no third structure in the problem. `μ_n` is specified by exactly two data — the domain
`n = 2^v` and the field `p ≡ 1 (mod n)` — and each already has a term.

> **So "(R★) ⟺ there is no third term" becomes: the domain and the field exhaust the structure.**
> Any additional leakage would have to arise from an interaction between them not captured by the
> two comparisons — i.e. from the coupling `n | p−1` itself.

That is the sharpest form of the question I can state, and it is a genuinely different thing to
look for than "a new bound": it asks whether the *coupling* contributes leakage of its own, beyond
what each side contributes separately.

## 5. Net

- **Yes: the structure is domain + primes**, exactly — the two terms' boundaries are `log₂n` and
  `log₂p`, verified, with the field binding for 32-bit and the domain for 64-bit.
- The object is weighed against the field (recordable?) and the domain (visible?), and leaks the
  larger deficit.
- The two are **coupled by `n | p−1`** — which is `THE_ROOT`, sets which boundary binds, and is
  precisely why the global method cannot fire.
- **The residue restated:** do the domain and the field *exhaust* the structure, or does their
  coupling leak something on its own?
