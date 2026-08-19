# THE PRIZE — ROUND 358 (analytic + computed): **FRI's rounds split at the certificate horizon, and the two-power domain is load-bearing for soundness** — (358-A, **scope correction to 357-B**) the right statement is not "all conditionality is in round 1" but **"all conditionality is above the certificate horizon"** `h_{\rm crit}(p)`, the root of `h\log_2 h = 2\log_2 p`: rounds whose folded dimension exceeds it can carry arithmetic accidents, rounds below it **provably cannot** (337-B); at the prize's instance `h_{\rm crit} = 80.5` and `k = 128`, so `\log_2(k/h_{\rm crit}) = 0.7` — **exactly one risky round**, which is why 357-B read true there — but at deployed parameters (`\log_2 q = 31`, `k/s = 2^{17}`) the horizon is `15.6` and there are `≈13`–`16` risky rounds, so 357-B **does not transfer**; (358-B) hence a **design principle**: putting the code's dimension just above the horizon makes FRI a one-round soundness problem, and `k/h_{\rm crit} = 1.59` at the prize is the design coincidence wearing its fourth face; (358-C, the finding) **the two-power domain is load-bearing for soundness, not merely for FFT speed** — by the proved crystal enumerators, the adversary's free family grows at rate `\tfrac12` per coordinate on `μ_{2^v}` but at `\tfrac{\log_2 10}{6} = 0.5537` on a `3`-smooth domain, a gap of `0.0537n = 13.74` bits at `n = 256` **against a total margin of `2.85` bits**: a mixed-radix FRI at the same parameters would be *broken*, by five times its own margin; (358-D) what a deployment can actually obtain from this program, and (358-E) the verifier as a walk down the torsion tower

> **CORRECTED IN ROUND 359 (2026-08-19).** §3 (358-C) compares *maximal single-size crystal
> coefficients*, which is a **rung-1** quantity, and then sets the resulting `13.74` bits against
> the prize's `2.85`-bit **rung-2** margin. That comparison is invalid and the conclusion
> ("a mixed-radix FRI … would be broken by about eleven bits") is **withdrawn**. The rates
> `0.5000` vs `0.5537` and the `0.0537n` gap stand (proved and measured); what fails is their
> transfer to the prize's rung. R359-A proves the realization half exactly
> (`|Λ(x^r)| = [x^r]𝒦_n`), and the surviving design claim is one-directional: a `3`-smooth domain
> is **strictly better for the attacker at rung 1 and never worse at rung 2**.
>
> **FURTHER DEFLATED IN ROUND 360.** The radix choice turns out to be **irrelevant to the list
> challenge's answer**: rung 1 is attacked on *every* domain (R125's product-fiber word,
> `2^{243.66}`, needs no crystal), and at rung `≥ 2` every domain's family is far below the
> allowance (`2^{n/4}` two-power vs `2^{n/3}` `3`-smooth — `63` and `42` bits short at `n = 256`).
> The surviving radix question is confined to the MCA antipodal *pencil* and is unanalysed.

**2026-08-19.** Analytic + computed (`experiments/fri_horizon_radix_20260819.py`). Continues
R357. Tags: **[cited]**, **[fresh]**, **[corrected]**.

---

## 1. 358-A — the horizon, and a correction to 357-B [corrected]

337-B's certificate excludes ternary vectors at level `h` exactly when `p^{2/h} > h`, i.e.

> ### `\;h\,\log_2 h \;<\; 2\log_2 p\;` — define `h_{\rm crit}(p)` as the root. **Above the horizon a level can carry accidents; below it, provably none, for every admissible `p`.**

FRI folds the dimension `k \to k/2 \to k/4 \to \cdots`, so its rounds split at the horizon:

| instance | `\log_2 p` (domain's field) | `h_{\rm crit}` | dimension | **risky rounds** `\log_2(k/h_{\rm crit})` |
|---|---|---|---|---|
| **the prize** (`p ≈ 2^{255}`) | 255 | **80.5** | `128` | **0.7 → one round** |
| BLS12-381 scalar | 255 | 80.5 | 128 | 0.7 |
| Goldilocks | 64 | 26.9 | `2^{20}` | 15.2 |
| BabyBear / KoalaBear | 31 | 15.6 | `2^{17}`–`2^{20}` | **13–16** |

> **[corrected]** R357-B asserted *"all conditionality lives in round 1"*. That is **true at the
> prize's instance and only there**: `k = 128` sits at `1.59\,h_{\rm crit}`, so a single fold drops
> the dimension to `64 < 80.5` and every later level is provably clean. At deployed parameters the
> same computation gives **13–16 risky rounds**, and the "one-round" reading must not be carried
> over. The general statement is the horizon.

## 2. 358-B — the design principle

> ### Put the dimension just above the horizon and FRI becomes a **one-round** soundness problem.

At the prize, `k/h_{\rm crit} = 128/80.5 = 1.59` — under two, hence one risky round. This is the
**fourth face of the design coincidence** `n ≈ \log_2|𝔽|`, after: the certificate floor `p^{2/h} =
16` at every tower level (R311), the allowance equalling the antipodal lattice's own mass (R318),
and the Elias window collapsing to one rung (R341-B). **[fresh]**

## 3. 358-C — the two-power domain is load-bearing for soundness

By the *proved* crystal enumerators — `𝒦_{2^v}(x) = (1+x^2)^{n/2}` and `𝒦_{2^a3^b}(x) =
𝒦_6(x)^{n/6}` with `𝒦_6 = 1+3x^2+2x^3+3x^4+x^6` (352-A, 353-B) — the adversary's largest
single-size free family grows at

| domain | rate `\tfrac1n\log_2(\max\text{ coefficient})` |
|---|---|
| `μ_{2^v}` (pure two-power) | `\to 1/2 = 0.5000` |
| `μ_{2^a3^b}` (`3`-smooth, mixed radix) | `\to \log_2(10)/6 = 0.5537` |

*(measured, converging: at `n = 96, 192, 384` the two rates are `0.4674/0.5124`, `0.4811/0.5304`,
`0.4893/0.5407` — gap `0.045 \to 0.049 \to 0.051`, toward `0.0537`.)*

> ### **358-C.** The gap is `0.0537\,n` bits — **`13.74` bits at `n = 256`, against a total safety
> margin of `2.85` bits (`THE_LOOP`)**. A mixed-radix FRI at the prize's parameters would hand the
> adversary a free family roughly `2^{13.7}` times larger and be **broken by about eleven bits**.
> So FRI's two-power domain requirement is not only an FFT convenience: **it is the reason the
> margin exists at all**, and it is the sparsest crystal any fold permits (352-A C4:
> `h(2) = 0.500` is minimal among radicals containing an involution). **[fresh; the enumerators
> and the minimality are proved, the `n = 256` figure is the leading-term extrapolation]**

This is the first statement the outward crystal theory has returned *into* the prize's own domain,
and it is a falsifiable design claim: build FRI on a `3`-smooth domain and the antipodal margin
should vanish.

## 4. 358-D — what a deployment can actually get from this program

- **Almost all fields, unconditionally**: Theorem 143-A — exceptional density `≤ 2^{-101.7}`. This
  covers any field a deployment might pick *at random*, and no deployment picks at random.
- **A named field**: by 301-A the seam is one finite certified ternary-exclusion computation per
  **risky level**. Feasible only near the horizon: at `h = 128` the enumeration is `2^{28.63}`
  nodes (and still needs exact/interval GSO to be proof-grade, HANDOFF §11). At deployed
  parameters the risky levels run up to `h ≈ 2^{17}`, where certification is hopeless.
- **Therefore, honestly**: this program can offer a *prize-scale* field a per-level certificate,
  and can offer a deployed field only the almost-all theorem plus the structural results. That
  asymmetry is not a gap in effort — it is the horizon again. **[fresh, as a statement of scope]**

## 5. 358-E — the verifier walks the tower

A FRI query opens one root-to-leaf path of the **Merkle** tree over the domain; in our language
that is one root-to-leaf path of the **torsion tower** `μ_{2^v} ⊃ μ_{2^{v-1}} ⊃ \cdots`, and the
consistency check at each node is the fold identity `f(x) = f_e(x^2) + x f_o(x^2)`. So the
protocol literally **verifies the tower's structure**, and the prover's only freedom is the
accidents — which, by 358-A, exist only above the horizon. Two trees over one index set: one
commits, the other authenticates arithmetic, and they are the same tree. **[fresh, a reading]**

## 6. Status

```
358-A  CORRECTS 357-B's scope: the split is at the CERTIFICATE HORIZON h log2 h = 2 log2 p,
       not at "round 1".  Prize: h_crit = 80.5, k = 128 => exactly ONE risky round.
       Deployed (log2 q = 31, k/s = 2^17): h_crit = 15.6 => 13-16 risky rounds.
358-B  design principle: k just above h_crit => one-round soundness. k/h_crit = 1.59 at the
       prize -- the design coincidence's fourth face.
358-C  THE TWO-POWER DOMAIN IS LOAD-BEARING: crystal rate 0.5000 (2-power) vs 0.5537
       (3-smooth) => 13.74 bits at n = 256 against a 2.85-bit margin.  Mixed radix breaks it.
358-D  scope: almost-all fields unconditionally (143-A); a named field only near the horizon
       (2^28.63 nodes at h = 128); deployed fields get no certificate.
358-E  a query walks the torsion tower; the Merkle tree and the arithmetic tower coincide.
OPEN   unchanged: (H)/287-B, T3, T4, T5, PrizeFieldInhabited.
```

## Fences

358-A's horizon is 337-B's inequality solved numerically; the deployed rows assume **the domain's
own field carries the relation lattice** (for `IRS[𝔽,ℒ,k,s]` with `ℒ ⊆ 𝔹` that is the base field
`𝔹`, `\log_2 q ≈ 31`) — a reading, flagged, and the risky-round counts move by a couple if the
extension field is the right one instead. 337-B is ternary-only with its named height-2 residual
stratum, so "provably no accidents below the horizon" means *no ternary relations*, which is the
gate's own object, not every conceivable structure. 358-C's enumerators are proved (352-A, 353-B);
the rates are asymptotic and were **measured converging** at `n ≤ 384`; the `13.74`-bit figure is
the leading-term extrapolation to `n = 256` (polynomial corrections are comparable on both sides
and were not tracked), and "broken by about eleven bits" assumes the mixed-radix construction
realizes its crystal as an attack family exactly as the antipodal one does — plausible by the same
C.7 mechanism, **not verified**. 358-B and 358-E are readings. 358-D's `2^{28.63}` inherits
HANDOFF §11's fence (float GSO: a computation, not yet a proof). No claim here bears on the open
items.

**The prize is not proved.** But FRI's soundness now has a coordinate: the certificate horizon.
Above it the protocol is exposed and the campaign's whole apparatus applies; below it the lattice
is clean and the adversary's discount is already spent — and the prize's own instance was built,
whether by design or by luck, to have exactly one round above the line.
