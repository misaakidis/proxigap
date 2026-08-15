# THE PRIZE, RIGOROUSLY — ROUND 26: the functors at arbitrary tower level — confirmatory, with two corrections
**2026-08-15.** Registered work: test whether the two-functor classification depends on the domain
being a 2-power group. It does not. **But the round comes with two corrections to its own framing**,
both raised by the user and both upheld on checking.

> **Correction 1 — the cells are not prize domains.** [ABF26] Def 2.12 requires `ℒ` to be a coset
> of a subgroup of **power-of-two order**. Seven of the eight cells used here (`n = 12, 20, 24`)
> are *not* prize domains, and one (`q=13, n=12`) is **degenerate**: `n = q−1`, so `μ_12 = 𝔽_13^×`
> is the whole multiplicative group and the code is full-length. The odd-level results therefore
> say nothing directly about the prize instance, whose tower has only 2-power levels.
> **Correction 2 — this is not new ground.** The corpus already carries `NEG.N20.TYPEI` [THM]:
> *"the coset family at n=20 carries EXACTLY `C(n/d₀,2) = C(5,2) = 10` pairs at every prime … so
> PTE.COSET.FAMILY holds at a **non-2-power n** with the count predicted in advance."* The
> non-2-power case was settled there. This round is **confirmatory**, and was written as if it
> were novel; that framing is withdrawn.

`HANDOFF.md` untouched per instruction.

---

## 1. Cell validity, checked

| `q` | `n` | `k` | `n ∣ q−1` | subgroup | prize domain? |
|---|---|---|---|---|---|
| 13 | 12 | 6 | ✓ | **`n = q−1`: full-length, degenerate** | no |
| 73 | 12 | 6 | ✓ | proper | no |
| 73 / 97 | 24 | 12 | ✓ | proper | no |
| 241 | 20 | 10 | ✓ | proper | no |
| 97 | 16 | 8 | ✓ | proper | **yes** |
| 73 | 24 | 6 | ✓ | proper | no |
| 241 | 20 | 5 | ✓ | proper | no |

All are well-formed (`μ_n ⊂ 𝔽_q^×` exists in every row), so the measurements are valid *as
measurements*; only their relevance was overstated. The `q=13` row should be read as full-length
RS, not as a subgroup domain.

## 2. What the test does establish

For the **quotient functor** at every level `m ∣ gcd(n,k)`, including the odd levels `m = 3` and
`m = 5` that a 2-power domain cannot have:

| `q` | `n` | `k` | `m` | `s=n/m` | `r` | `C(s,r)` | **verified close** | distinct `λ` | collisions | `u₁` agreement `<` `n−t` |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 12 | 6 | 2 | 6 | 4 | 15 | **15** | 11 | 1 | 7 < 8 ✓ |
| 13 | 12 | 6 | **3** | 4 | 3 | 4 | **4** | 4 | 0 | 7 < 9 ✓ |
| 73 | 12 | 6 | **3** | 4 | 3 | 4 | **4** | 4 | 0 | 7 < 9 ✓ |
| 73 | 24 | 12 | **3** | 8 | 5 | 56 | **56** | 47 | 9 | — |
| 97 | 24 | 12 | **3** | 8 | 5 | 56 | **56** | 44 | 12 | — |
| 73/97 | 24 | 12 | 6 | 4 | 3 | 4 | **4** | 4 | 0 | — |
| 241 | 20 | 10 | 2 | 10 | 6 | 210 | **210** | 144 | 66 | 11 < 12 ✓ |
| 241 | 20 | 10 | **5** | 4 | 3 | 4 | **4** | 4 | 0 | 12 < 15 ✓ |
| 97 | 16 | 8 | 4 | 4 | 3 | 4 | **4** | 4 | 0 | 9 < 12 ✓ |

**Every predicted slope is verified close, in every row, at every level** — the `verified close`
column equals `C(s,r)` exactly, including at odd `m`. The partner `u₁` is verified far wherever the
exhaustive check was affordable. So the construction of Round 16 is not 2-adic: it is a statement
about the divisor lattice of `n`, exactly as Rounds 17–21 claimed.

The count `C(s,r)` is reduced by two effects, both already known:
- **saturation at `q`**: `C(12,7) = 792 → 72` at `q=73` and `→ 96` at `q=97` (`= q−1`), the
  Lemma-3 cap of Round 16;
- **sporadic collisions**: `56 → 47/44`, `210 → 144` — the char-`p` collisions of Round 17 §5,
  reappearing at non-2-power `n`.


## 2b. The fibre arm, corrected (added after the run finished)

With the direction normalisation fixed (`(α,β) ∼ (D₂, −D₁)`), the fibre functor verifies at every
level `m ∣ n` with `m ≥ k+σ−1`:

| `q` | `n` | `k` | `m` | `M` | `σ` | `M(M−1)m` | **verified** | distinct dirs | distinct/predicted |
|---|---|---|---|---|---|---|---|---|---|
| 73 | 12 | 3 | 4 | 3 | 2 | 24 | **24** | 20 | 0.83 |
| 73 | 12 | 3 | 6 | 2 | 2,3 | 12 | **12** | 11 | 0.92 |
| 73 | 24 | 6 | 8 | 3 | 2,3 | 48 | **48** | 35 | 0.73 |
| 73 | 24 | 6 | 12 | 2 | 2,3 | 24 | **24** | 20 | 0.83 |
| 97 | 24 | 8 | 12 | 2 | 2,3 | 24 | **24** | 21 | 0.88 |
| 241 | 20 | 5 | 10 | 2 | 2,3 | 20 | **20** | 19 | 0.95 |
| 97 | 16 | 4 | 8 | 2 | 2,3 | 16 | **16** | 15 | 0.94 |

**Every predicted exchange configuration is a genuine bad witness** — close on its exhibited `A`
and not jointly explained — in all 13 rows, at `M = 2` and `M = 3`, on 2-power and non-2-power `n`
alike. The count `M(M−1)m` is therefore exact **as a count of configurations**; the number of
*distinct directions* is `73–95%` of it, because different exchange points can pin the same
direction (the loss grows with `M`: `0.73–0.83` at `M=3`, `0.88–0.95` at `M=2`). This matches
Round 17's `n=16` measurement (predicted 16, measured 14–16; here `16 → 15`).

Consequence for the prize is unchanged and now on firmer ground: `(n/m − 1)·n ≤ 2^{22.8}` is a
**valid upper bound** on the fibre term, tight to within ~30%.

## 3. Two instrument bugs, flagged

1. In the fibre probe the direction was normalised as `(−D₁/D₂, 1)` instead of `(−D₂/D₁, 1)`;
   `αD₁+βD₂` then does not vanish, and the first run reported `0–3` verified directions against
   predictions of `12–48`. Fixed; the corrected fibre arm was still running at the time of writing.
2. The verdict rule in the quotient arm compared `distinct λ` against `C(s,r)` without the `q`-cap,
   printing `MISMATCH` on rows that are simply saturated. Fixed; the structural check (`verified
   close`) is the one that carries the claim, and it passes everywhere.

## 4. What this changes, and what it does not

**Does not change:** the corrected threshold table, the five-term model, the closed method classes,
or the state of the generic sector. Nothing here touches the prize instance.

**Does change:** the *status* of the generality claim. Rounds 17–21 asserted that the two functors
are about the divisor lattice; that is now verified at odd levels — but the corpus had already
established the non-2-power case, so the honest label is **confirmation of a banked result**, not a
new one. The claim in Round 24 §1 that "we have a complete classification of the known mechanisms"
is unaffected; the claim that the classification had not been tested off 2-powers was wrong.

## 5. Round 27 registration

1. **Stop probing generality.** It is settled (here and in `NEG.N20.TYPEI`). The open question is
   completeness at prize *scale*, and no small-`n` domain — 2-power or not — can reach it.
2. **The structure instrument** (`358/424` rows at the time of writing, `0` errors) still owes the
   `image` rows, whose registered prediction is *"no invariant"* (Round 25 §4).
3. **The blocking instrument stands**: settling completeness needs witness enumeration polynomial
   in `n`, not `C(n,k+σ)`. Until then every completeness statement is an extrapolation from
   `n ≤ 32`, and Round 16 is the standing proof that such extrapolations can fail.

## 6. Fences

The cell-validity table is arithmetic. The quotient rows are direct verifications (agreement checked
by solving the interpolation system on the exhibited witness; `u₁`-farness by exhaustive maximum
agreement where `C(n,k) ≤ 2·10^5`, and omitted — shown as `—` — where it was not affordable, so
those rows verify closeness only). Collision counts are `min(C(s,r), q−1) − #distinct λ` and are
descriptive. The fibre arm's corrected numbers are in §2b; `verified` counts configurations, `distinct dirs` counts directions, and only the latter bounds `B`.
**The prize is not proved.** `HANDOFF.md` untouched per instruction.
