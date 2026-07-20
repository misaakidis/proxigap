# Anchored ladder + provable-domain field design (2026-07-20)

*Direction C of `layer2_brainstorm_2026-07-20.md`, executed adversarially. Four jobs:
(1) bank the free lemmas, (2) measure the rung, (3) field design, (4) this note.
Numerics: `experiments/ladder_rung_census.py` (verified against brute force at
`s=8,p=17`). Tags per repo discipline; ~50% retraction culture assumed.*

Definitions: `s | p−1`, `s=2^v`, `d=(p−1)/s`, `μ_s ⊂ 𝔽_p^×`,
`P(t,u)=Σ_{a∈μ_s} e_p(ta+ua²)`, `R_3 = (1/p²)Σ_{t,u}|P|^6 =
#{(a,b)∈μ_s^6: Σa=Σb, Σa²=Σb²}`, `D_3=6s³−9s²+4s` (exact multiset-diagonal, `[Lean]`),
`N_3 = s^6/p²` (annealed), `excess := R_3 − D_3 = #{non-diagonal solutions} ≥ 0`.

**B2_weak `[THM]` (`prove_B2_assemble.md §2`, `theorem_G_tame.md`):** for
`d ≤ p^{1/4−ε}` (i.e. `s ≥ p^{3/4+ε'}`), `R_3 = (1+o(1))(D_3+N_3)`.
*Corpus inconsistency flagged:* `live_routes_B2.md` writes the threshold as
`s≥p^{3/4−ε}`; `target_B4_vinogradov_w2.md` and `prove_B2_assemble.md` write
`d≤p^{1/4−ε}` (⟺ `s≥p^{3/4+ε}`). The strict-inside version `s≥p^{3/4+ε}` is the
safe reading (the `o(1)` needs `ε>0`); this note uses it.

---

## JOB 1 — the free lemmas

### 1(a) B2_weak ⟹ subtrivial pointwise `P`-bound in the dense regime. VERDICT: TRUE, but the brainstorm's justification is WRONG.

**Claim (as banked).** Fix `θ∈(0,1)`, `ε>0`. For `s=p^{3/4+ε}` (`s|p−1`, 2-power) and
`p ≥ p_0(θ,ε)`, `max_{(t,u)≠(0,0)}|P(t,u)| < θs`.

**The brainstorm's stated reason is false.** Brainstorm C writes
"`Σ_{t,u}|P|^6 = p²R_3 ≤ Cp²s³`". This is FALSE for `s≥p^{3/4}`: there `R_3 ≈ N_3 =
s^6/p² ≫ s³` (indeed `N_3 ≥ s³ ⟺ s≥p^{2/3}`), so `p²R_3 ≈ s^6`, not `p²s³`.
The bound `R_3≤Cs³` only holds for `s≤p^{2/3}` — disjoint from B2_weak's range.
[Numerically: `p=257,s=64` (`s≈p^{3/4}`), `R_3=2.47·10^6`, `Cs³` would need `C≈9.4`
just for the measured value while `N_3=1.04·10^6`; `R_3/N_3=2.38→1` as `p→∞`.]

**Correct proof.** The 6th-moment identity puts the ENTIRE `p²R_3` mass, to leading
order, on the single spike `(0,0)`, where `P(0,0)=s` contributes `s^6`. Off `(0,0)`:
```
Σ_{(t,u)≠(0,0)} |P|^6 = p²R_3 − s^6
     = p²(1+o(1))(D_3+N_3) − s^6            [B2_weak]
     = (1+o(1))(6p²s³ + s^6) − s^6
     = 6p²s³ + o(s^6).
```
The annealed term `p²N_3 = s^6` is EXACTLY the `(0,0)` spike; B2_weak says everything
else is `6p²s³ + o(s^6)`. Chebyshev/pigeonhole:
```
#{(t,u)≠(0,0): |P|≥θs} ≤ [6p²s³ + o(s^6)] / (θs)^6
     = (6/θ^6)·(p²/s³) + o(θ^{−6}) → 0.
```
At `s=p^{3/4+ε}`: `p²/s³ = p^{−1/4−3ε}`, so the leading term is `(6/θ^6)p^{−1/4−3ε}`.

**Exact ε/constant tradeoff.** The count is `<1` (hence the max is `<θs`) once
```
p^{1/4+3ε} > 6/θ^6 + (B2_weak error),   i.e.   p_0(θ,ε) ≈ (6/θ^6)^{4/(1+12ε)}
```
modulo the `o(θ^{−6})` term coming from B2_weak's error exponent. At `θ=1/2, ε→0`:
`p_0 ≈ 384^4 ≈ 2.2·10^{10}`; deeper in the dense zone (`ε` up to `1/4`, `s≈p`)
`p_0` shrinks toward `(6/θ^6)^{2}`. **The lemma is real but the crossover prime is
large** — this is an asymptotic pointwise bound, not a per-prime certificate.
*Caveat:* the second term needs B2_weak's explicit error exponent `γ` (i.e.
`excess = N_3(1+O(p^{−γ}))`); the clean effective constant above assumes
`γ > 1/4+3ε`, which should be confirmed from the G_tame triangle bound before this
is quoted with an explicit `p_0`. **[THM conditional on B2_weak; DERIV on the
effective `p_0`.]**

### 1(b) Excess monotonicity. VERDICT: TRUE, clean [THM].

`μ_{s/2} ⊂ μ_s` (index-2 subgroup = squares). A non-diagonal solution over `μ_{s/2}`
is a 6-tuple in `μ_{s/2}^6 ⊂ μ_s^6` meeting both equations with `{a}≠{b}` as
multisets — hence a non-diagonal solution over `μ_s`. So
`{non-diag sols / μ_{s/2}} ⊆ {non-diag sols / μ_s}` **as sets**, giving
```
excess(μ_{s/2}) ≤ excess(μ_s).
```
Bookkeeping check: `D_3(s)=6s³−9s²+4s` is *exactly* the count of multiset-diagonal
ordered solutions (all-distinct `6·s(s−1)(s−2)` + one-pair `9·s(s−1)` + all-equal `s`
= `6s³−9s²+4s` ✓, `[Lean]`), an intrinsic property preserved under inclusion, so
`excess = R_3 − D_3` isolates exactly the non-diagonal count at each level and the
inclusion is clean. Verified numerically: `shrink = excess(μ_{s/2})/excess(μ_s) ≤ 1`
in every measured row (§Job 2). **[THM.]**

### 1(c) The ladder. VERDICT: the uniform `(1/8)`-rung DOES NOT reach `s³`. It reaches `s^{7/2}`. A corrected two-speed rung is needed, and its hard half is still the open δ_N ask.

Anchor `s_0 = 2`-part of `p−1` (when `s_0≥p^{3/4}`, B2_weak applies at the top),
ladder down `R = log_2(s_0/√p)` rungs to `√p`. With the brainstorm's rung
`excess(s/2) ≤ (1+ε_r)(1/8)excess(s)`, `Σε_r=O(1)`, and B2_weak at the top giving
`excess(s_0)=(1+o(1))N_3(s_0)=(1+o(1))s_0^6/p²`:
```
excess(√p) ≤ Π(1+ε_r)·8^{−R}·excess(s_0)
          = O(1)·(√p/s_0)³·(s_0^6/p²) = O(1)·s_0³·p^{−1/2}.
```
At `s_0=p^{3/4}` this is `O(p^{7/4}) = O(s^{7/2})` at `s=√p` — **NOT `O(s³)=O(p^{3/2})`.**
(It does marginally beat the `s^{18/5}=s^{3.6}` CZ record with `s^{7/2}=s^{3.5}`, but
that is not the prize.)

**Why the design is off.** `excess = R_3−D_3` is a TWO-FLUID quantity:
`excess = N_3 + E_arith`, `N_3=s^6/p²` (annealed, shrinks `×1/64` per halving) and
`E_arith` (arithmetic surplus, measured `≤0.3s³`, shrinks `~×1/8` conjecturally).
The single uniform `(1/8)` rung is the wrong constant in the `N_3`-dominated part.
The two fluids cross at `s=p^{2/3}` (`N_3=s³` there). Corrected ladder:

| sub-range | dominant fluid | needed rung factor | status |
|---|---|---|---|
| `[p^{2/3}, s_0]` (`s_0≥p^{3/4}`) | `N_3` (`ρ_exc=excess/s³` drops `p^{1/4}→1`) | `(1+ε)/64` | needs B2_weak *continued through the annulus* `(p^{1/2},p^{3/4})` — **[OPEN]** (this is exactly `live_routes_B2.md`'s "annulus open even for power saving") |
| `[√p, p^{2/3}]` | `E_arith` (`ρ_exc=O(1)`) | `(1+ε)/8` | the δ_N / excess-equidistribution ask — **[OPEN]** |

With BOTH sub-rungs, `ρ_exc(√p)=O(1)`, i.e. `R_3(√p) ≤ Cs³` follows. So direction C
**reduces the prize to two rung families** across the annulus, anchored by B2_weak,
with `~(1/12)log₂p` dense rungs and `~(1/6)log₂p` critical rungs. It supplies: a
proved base camp (B2_weak), a proved monotonicity (1b), and the free pointwise lemma
(1a) — but **it does not eliminate the hard rung; it relocates and splits it**, and
the dense half is *also* open because the annulus is uncovered. **[DERIV — this is a
correction to brainstorm C, not a closure.]**

---

## JOB 2 — measuring the rung (`experiments/ladder_rung_census.py`)

Method: `1_{a∈μ_{s/2}}=(1+λ(a))/2` (λ = order-2 char), expand →
`R_3(μ_{s/2}) = 2^{−6}Σ_{S⊆[6]} R_3^{λ_S}(μ_s)`. Twisted counts `R_3^{λ_S}` and their
diagonal parts `D_3^{λ_S}` computed exactly in one pass over `μ_s^3` (bucket by
`(Σa,Σa²)` for `R`, by sorted-multiset for `D`). Reconstruction verified against
brute force: `s=8,p=17` → `R_3(μ_8)=2888`, recon `R_3(μ_4)=256`, `D_3=2528` all exact.

**Two regimes, sharply different (`s=64,128,256`, all coefficients `C(3,i)C(3,j)>0`,
so equidistribution = signed cancellation, not per-twist smallness):**

| regime | `excess/s³` | rung shrink `excess(s/2)/excess(s)` | max twisted-excess `/excess` |
|---|---|---|---|
| dense `s≥p^{2/3}` (`ρ≳3`) | `1–28` (= `N_3/s³`, huge) | **`≈0.015 = 1/64`** (clean) | **`≤0.02`** (tiny — clean equidist.) |
| critical `s≈√p` (`0.9<ρ<1.3`) | `0.01–0.07` (sporadic, often `0`) | **erratic `{0, 0.125, 0.25, 0.5}`** | **`0.33–1.0`** (NOT small) |

Representative critical rows (`s=64,128`, only primes with `excess>0`):
```
 s=64  p=2689 ρ=1.23 exc/s3=0.070 shrink=0.125 maxTwist/exc=0.500
 s=64  p=3137 ρ=1.14 exc/s3=0.035 shrink=0.250 maxTwist/exc=0.667
 s=64  p=3329 ρ=1.11 exc/s3=0.053 shrink=0.000 maxTwist/exc=0.333
 s=128 p=11393 ρ=1.20 exc/s3=0.029 shrink=0.000 maxTwist/exc=0.231
 s=256 p=65537 ρ=1.00 exc/s3=0.028 shrink=0.383 maxTwist/exc=0.792   (Fermat, exactly critical)
```

**Verdict on the rung.**
- **Dense anchor regime:** the census is clean — twisted counts are `≤2%` of the
  excess and the shrink is exactly `1/64` (the `N_3` fluid). This half of the ladder
  is well-behaved and consistent with the corrected `(1/64)`-rung; it is provable
  *where B2_weak holds* (`s≥p^{3/4}`), and open in the annulus below.
- **Critical regime (the open rungs):** the arithmetic excess is small and SPORADIC
  (`0` at most primes; `≤0.07s³` when nonzero — consistent with the corpus
  `≤0.3s³`), the twisted-excess counts are `Θ(excess)` (relative size `0.33–1.0`,
  **not small**), and the shrink is erratic, hitting the target `1/8` only occasionally
  and `0` (excess fully collapses) often. **The `(1+O(1/log p))·(1/8)` rung is NOT
  empirically supported at accessible scales** — the excess is too discrete to
  exhibit an equidistribution law until `p` is large enough that `0.3s³` is a big
  integer that can spread across `2³` classes. Trend in `p`: not extractable from
  exact enumeration (excess vanishes at most primes; the nonzero ones are erratic).

**Honest reading:** near-equidistribution as *"the 63 twists are small"* is FALSE at
the critical rung; the true statement is a signed cancellation `Σ_{S≠∅}R_3^{λ_S}≈0`
to relative accuracy `1/log p`, and it is neither proved nor cleanly measurable here.

---

## JOB 3 — field design

### Deployed-STARK proved-zone map (`s` = FFT domain size vs `p`)

| field | `p` | 2-part | `p^{3/4}` | B2_weak (dense) domains | MM (sparse) | OPEN window |
|---|---|---|---|---|---|---|
| **BabyBear** `15·2^27+1` | `2^{30.9}` | `2^{27}` | `2^{23.2}` | `2^{24}–2^{27}` ✓ | `≤2^{14}` | `2^{15}–2^{23}` |
| **KoalaBear** `2^{31}−2^{24}+1` | `2^{31.0}` | `2^{24}` | `2^{23.2}` | `2^{24}` only | `≤2^{14}` | `2^{15}–2^{23}` |
| **Goldilocks** `2^{64}−2^{32}+1` | `2^{64}` | `2^{32}` | `2^{48}` | **none** (top = `√p` exactly) | `≤2^{30}` | `2^{31}–2^{47}` |
| **M31 (circle)** `2^{31}−1` | `2^{31}` | `2^{1}` | `2^{23.2}` | **none** (no smooth mult. domain; uses `|T|=p+1` torus) | `≤2^{14}` | — |

So the *provably-clean* deployed configurations are: BabyBear with domain `≥2^{24}`,
KoalaBear at exactly `2^{24}`. Every deployed large FFT domain of interest
(`2^{15}–2^{23}` on the 31-bit fields; ALL of Goldilocks' domains) sits in the OPEN
window and rests on the measured-true-but-unproven interior-band conjecture.

### Provable-domain fields (new design)

Design rule: `p = c·2^k + 1` prime with `2^k ≥ p^{3/4}` (⟺ `p ≤ 2^{4k/3}`, i.e. `c`
small so `p≈2^k`), low-Hamming `c`, **and the deployment commits to using only FFT
domains `s ≥ p^{3/4}`** (large domains relative to the field). Then every supported
domain lands in the B2_weak zone; the LIST/(V) object is provable-clean. Search
(`experiments`, primes `2^{26}–2^{40}`):

| candidate `p` | bits | `2^k` | `c` (ham) | provable octaves `[p^{3/4}, 2^k]` |
|---|---|---|---|---|
| **`3·2^{30}+1 = 3221225473`** | `31.6` | `2^{30}` | `3` (2) | `2^{24}–2^{30}` (**6.3 oct**) — drop-in BabyBear-size replacement |
| **`3·2^{36}+1 = 206158430209`** | `37.6` | `2^{36}` | `3` (2) | `2^{29}–2^{36}` (**7.8 oct**) — widest window found |
| **`9·2^{33}+1 = 77309411329`** | `36.2` | `2^{33}` | `9` (2) | `2^{28}–2^{33}` (5.9 oct) |
| `5·2^{25}+1 = 167772161` | `27.3` | `2^{25}` | `5` (2) | `2^{21}–2^{25}` (4.5 oct) — small 27-bit |

Name: **"provable-domain fields"**. All are Proth primes (Hamming-2 multiplier),
FFT-friendly. `3·2^{30}+1` is the headline: 32-bit, same size class as BabyBear, but
its *entire usable domain band* `2^{24}–2^{30}` is inside B2_weak — a field where the
worst-case LIST challenge is a theorem (given B2_weak), not a conjecture, for every
domain a deployment would pick.

**Dual design (MM zone):** tiny 2-part, `s ≤ p^{1/2−δ}` always — e.g. any prime with
2-part `≤ p^{2/5}`. Cost: FFT domain capped at `p^{2/5}`, so a `k`-bit field supports
only `≤2^{0.4k}`-point NTTs — a `~2.5×` shorter transform than a same-size Proth field.
Only sensible when domains are intrinsically small (small circuits); pays with field
width. (M31 is the extreme: 2-part `= 2`, no NTT domain at all.)

### Trade-offs (honest)

**(i) Small `p` ⟹ extension sampling; does the LIST object live over the base field?**
YES. The locator correspondence `X_z = |L(f_z,δ)|` is domain-agnostic and needs only
`|D|=s` distinct base-field points (`objects.md` list-track, `Proxigap/Locator.lean`);
`Λ_max` is a count of base-field `m`-subsets of `μ_s ⊂ 𝔽_p`. `R_3` is entirely a
base-field quantity. Challenges drawn from an extension enter only the *soundness
budget* `ε*·|𝔽|` — and per field-bookkeeping fork #3 (`objects.md`), lines live in
`𝒞_𝔽` and the B-lemmas apply to `𝒞_𝔽` verbatim (it is `𝔽`-linear); populations
stratify by subfield; **Lemma 2.21 converts the budget between base and extension**.
So a small base field is FINE for the list object: `Λ_max = poly(s)` must beat
`ε*·|extension|`, which is easy (extension is huge). Small `p` costs soundness
`~1/p` per query and forces (e.g. quartic, as BabyBear) extension challenges — but
does NOT move the LIST object off the base field. **Small base + big extension is a
strictly good trade for this program.**

**(ii) What `R_3` buys for `Λ_max/ε*`.** Via the locator correspondence + fixed-`w`
closure (`objects.md`, `notes/halasz_w2_proof.md`): `Λ_max ≤ C_{w,ρ}·(p^w/s^{3/2})·
max(1,A)` at FIXED `w`, and this closure needs only `R_2 = 2s²−s` (`[Lean]`) — it is
ALREADY proved and does not consume `R_3`. So B2_weak's `R_3` bound is *not* the input
to the fixed-`w` list bound; it is the next moment rung (`k=3`) toward *growing* `w`.
The resulting list bound at fixed `w` is `poly(s)` (`s^{−3/2}` gain over the `p^w`
prefactor), cryptographically meaningful only because `p^w` is dwarfed by
`ε*·|extension|` at fixed `w`. **[THM at fixed `w`.]**

**(iii) Is `R_3` (w=2, κ=3) enough for the prize face?** **NO.** From `core_object.md`
(rungs 5–6): fixed-`w` closure is proved *at every fixed `w`* (Halász + `R_2`), but the
prize is `w=Θ(s)` (`δ*=1−ρ−c/log n` regime), which the `p^w` prefactor kills. Reaching
`w=Θ(s)` needs a `w`-uniform kernel = higher `R_k` for `k→∞` (the A3 tower), not just
`R_3`. Even B2_assemble (`R_3` sharp at `√p`) is only ONE sub-goal of B4; the list prize
additionally needs A3 (all `k`, `d~√p`). **`R_3` is necessary, not sufficient; the
residual is the uniform-in-`k` kernel (`core_object` rung 5, OPEN).**

---

## JOB 4 — what remains open, exact quantitative form

> **UPDATE (2026-07-20, `annulus_R3_extension.md`).** Rung-dense below may be
> *eliminated*: Shkredov's `E_3` operator method (FFA 30, 2014) covers the additive
> sixth moment down to `p^{2/3}`, and transfers structurally to `R_3` with the exact
> input `R_2=2s²−s` (Lean) — modulo ONE checkable lemma, a mixed-quadratic pointwise
> bound `max_{(t,w)≠0}|Σ_{a∈μ_s}e_p(ta+wa²)| ≪ s·p^{−η}` on `(p^{2/3+ε},p^{3/4})` (OSV
> τ≥p^{3/7+ε} is a candidate). If it holds, the anchor moves `p^{3/4}→p^{2/3+ε}`, and
> the SINGLE uniform `(1/8)`-rung then reaches `R_3(√p) ≤ C_ε s^{3+6ε}` — the two-speed
> split dissolves and only Rung-critical remains. See that note for the budget and the
> updated field table (`2^{21}–2^{23}` deployed bands become conditionally provable;
> Goldilocks still gains nothing).

The prize (`R_3(μ_s) ≤ Cs³` at `s≈√p`) is NOT closed by direction C. The anchored
ladder reduces it to **two open rung families across the annulus** `(p^{1/2},p^{3/4})`
(the first now potentially closed by the extension above):

> **(Rung-dense) [OPEN].** Continue B2_weak's `R_3=(1+o(1))(D_3+N_3)` (i.e.
> `excess=(1+o(1))N_3`) from `s≥p^{3/4}` down through `s∈[p^{2/3},p^{3/4}]` — the
> annulus that is currently open "even for power saving" (`live_routes_B2.md`).
> Equivalent per-rung form: `excess(μ_{s/2}) = (1+O(1/log p))·(1/64)·excess(μ_s)` in
> the `N_3`-dominated range.

> **(Rung-critical) [OPEN, = δ_N].** For `s∈[√p, p^{2/3}]`:
> `excess(μ_{s/2}) ≤ (1+ε_r)·(1/8)·excess(μ_s)`, `Σ_r ε_r = O(1)` — equivalently the
> signed twist sum `Σ_{S≠∅} R_3^{λ_S}(μ_s) = O(excess/log p)` (near-equidistribution
> of the arithmetic excess among the `2³` sign-classes, relative accuracy `1/log p`).

Measurement status: Rung-dense is clean and matches (`shrink=1/64`, twists `≤2%`);
Rung-critical is unsupported at accessible scales (excess sporadic, twists
`Θ(excess)`, shrink erratic). Both remain the same critical-density `√p` wall the
handoff documents; direction C provides base camp + monotonicity + a free pointwise
lemma but crosses neither rung.

### External statements needing literature search
1. **B2_weak explicit error exponent `γ`** (`excess=N_3(1+O(p^{−γ}))`), from the
   G_tame triangle `|NP|≤B d^5 p^{7/2}` — needed to make Lemma 1(a)'s `p_0(θ,ε)`
   effective rather than merely asymptotic. (Check `theorem_G_tame.md` for the
   constant `B` and the exact units of the `d^5 p^{7/2}` bound.)
2. **The annulus `(p^{1/2},p^{3/4})`** (Rung-dense): is there ANY power-saving `R_3`
   bound between MM (`s≪√p`) and B2_weak (`s≥p^{3/4}`)? Corpus says no
   (`live_routes_B2.md`); worth a targeted external sweep (subgroup Vinogradov at
   `p^{1/2}≪s≪p^{3/4}`).
