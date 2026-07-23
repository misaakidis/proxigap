# JUDGE: deep-hole counterexample attempt — is the no-glass conclusion sound?

*2026-07-23, adversarial JUDGE (independent of the author). Charge: test the claim
"the deep-hole route to a C1 counterexample is structurally BLOCKED on smooth μ_n"
in BOTH directions — a wrong "it's blocked" would falsely dismiss the biggest live
counterexample route. Targets: `notes/deep_hole_counterexample_attempt.md`,
`experiments/deep_hole_hunt.py`. Reran `deep_hole_hunt.py`; wrote independent exact
probes (scratchpad `judge_probe.py`, `judge_sum.py`). No file edited; no commit.*

---

## 0. VERDICT (front-loaded)

> **PARTIALLY SOUND, WITH SCOPE OVERSTATED. The single-simple-pole result is CORRECT and
> genuinely scale-independent; the broader "deep holes cannot glass" is OVER-CLAIMED — the
> sums-of-deep-holes argument (§3) rests on a BROKEN mechanism, and the headline numerical
> "verification" is measured at the capacity floor where the bound it confirms is VACUOUS.**
>
> **What is SOUND (and I verified exactly):** For a *single* deep hole `1/(x−a)`, `a ∉ μ_n`,
> the `(x−a)`-twist is a genuine Hamming isometry (verified: the construction takes `a`
> outside `μ_n`, so `x−a` is nowhere zero) and the collapse
> `|Γ_deephole| ≤ |Λ(RS_{<k+1}, ≥a, g)|`, `g=(x−a)f₁`, is an EXACT, correct bound. Every
> bad-`z` witness `c` has `(x−a)c ∈ RS_{<k+1}` — I reproduced 100% across all cells I tested
> (`n=8,16`, `k=2,3`). A high-degree single deep hole is monomially equivalent to a
> **constant-generator** (degree-0) line over the *standard* code `RS_{<k+1}`. That reduces
> deep-hole-C1 to the ordinary fixed-word `Λ_max(RS_{<k+1})` question — which T1 closes above
> the injectivity threshold (incl. the deployed prize box). **So single deep holes add NO new
> counterexample mechanism. This part SUPPORTS C1 and is a real, correct lemma.**
>
> **What is OVER-CLAIMED (the load-bearing gaps I was asked to attack):**
> 1. **The "exact verification" table (556≤560, 1797≤1820, 4784≤4960) is measured at `a=k+1`
>    = the CAPACITY of the augmented code `RS_{<k+1}`, where the RHS `|Λ(RS_{<k+1})| = C(n,k+1)`
>    is the fully-saturated VACUOUS list** (I confirmed 560=C(16,3), 1820=C(16,4), 4960=C(32,3)
>    exactly). The containment column verifies the *algebra*, but as evidence of *poly-control*
>    it is empty: `|Γ| ≤ C(n,k+1)` at capacity is information-free. No cell in the note or in
>    `deep_hole_hunt.py` tests a radius where T1 is actually ACTIVE.
> 2. **The sums-of-deep-holes collapse (§3) is WRONG for `m ≥ 2`.** The `m=1` magic works only
>    because `V′ = 1` is a *constant*, making `(x−a)RS_{<k}+⟨1⟩ = RS_{<k+1}` a *standard* RS
>    code. For `m ≥ 2`, `V′` has degree `m−1 ≥ 1` (non-constant), and `V·RS_{<k}+⟨V′⟩` is a
>    dimension-`(k+1)` code that is **NOT any standard `RS_{<d}`** (un-scaling by `V` returns
>    `RS_{<k}+⟨f₂⟩` with `deg f₂ = n−1`, i.e. the original HIGH-degree `[GATED:C1]` object —
>    circular). The note's step "degree-`(m−1)` generator ⟹ low-degree `[THM]`-poly sector"
>    mis-applies T4 (whose low-degree theorem assumes a *standard* base code) to a non-standard
>    base. **The engineered-combination route is left formally OPEN by a broken argument.**
> 3. **"T1 confines the list to `Λ₀=poly` in the covered strip" is not unconditional across the
>    whole strip.** It holds above the augmented code's melting/injectivity threshold; the note
>    conflates that with the whole strip.
>
> **Is there a surviving in-strip escape?** For single simple poles: **no** — correctly reduced
> to the standard fixed-word question (blocked at deployment, no new front). For sums `m ≥ 2`:
> the note does **not** block them; they stay in the high-degree `[GATED:C1]` sector. I found
> **no positive glass evidence** (sums track the single hole to ratio 1.0 at every tested
> radius), but that is at `n≤16` where the strip interior is 0–1 integers wide — the note's
> "few/many dichotomy" genuinely misses the middle-`m` range, and its own numerics cannot see
> it. So: **no demonstrated counterexample, but the claim of a complete structural block is not
> established for engineered sums.**

**Net for the campaign:** keep the single-pole lemma (it is correct, scale-independent, and
positive-for-C1). **Downgrade** the note from "deep holes CANNOT glass — no-glass THM" to
"**single deep holes reduce (exactly) to the already-classified standard fixed-word question;
sums remain open but show no enhancement at accessible scale**." The headline "(b) CONSTRUCTION
FAILS, structurally blocked" over-reaches on the sums and on the vacuous-floor numerics.

---

## 1. Findings (numbered, severity-tagged)

### F1 — [SEV: MEDIUM-HIGH] The "exact verification" table is at the vacuous capacity floor
The note's decisive-looking table (§0, §2) reports `|Γ| ≤ |Λ(RS_{<k+1})|` as `556≤560`,
`1797≤1820`, `4784≤4960`. I confirmed **`560=C(16,3)`, `1820=C(16,4)`, `4960=C(32,3)` exactly**
(scratchpad). So the RHS is `C(n,k+1)` = the fully saturated list, which is the value of
`|Λ(RS_{<k+1}, ≥a, g)|` **only at `a = k+1` = the capacity of `RS_{<k+1}`**. My exhaustive probe
(`judge_probe.py A`, `n=16,k=2,p=97`) shows exactly this radius structure:

```
  a    G_dh   Laug   C(n,k+1)  region                twist100%
  3      97    509     560     CAPFLOOR(RS_<k+1)      True     <- the note's cell (saturated)
  4      14     17     560     in-strip(RS_<k)        True
  5       0      0     560     >=Johnson(RS_<k+1)     True
```

At `a=3` (`=k+1`) the deep-hole count *saturates to `p`* (every `z` bad) and `Laug≈C(n,k+1)` is
vacuous; the containment `97 ≤ 509 ≤ 560` is true but content-free. The T1-active radii (`a≥4`)
already show `G_dh` collapsing to `~0`. **The table verifies the twist ALGEBRA (the `twist100%`
column, which I independently reproduce — genuinely correct), not poly-control.** The note
presents it as the latter (`[THM-adjacent + MEASURED-exact]`, "the containment holds in every
cell"). Severity raised because this is the note's primary "we measured it" evidence.

### F2 — [SEV: HIGH] The sums-of-deep-holes collapse (§3) mechanism is broken for m≥2
`f₂ = Σ_{i=1}^m 1/(x−a_i)`, `V=∏(x−a_i)`, gives `V·f₂ = V′` (verified: `V·f₂ = Σ_i ∏_{j≠i}(x−a_j)
= V′`), degree `m−1`. The note concludes "few deep holes ⟹ low-degree generator ⟹ `[THM]`-poly."
This is a category error:
- `m=1`: `V′=1` (**constant**). `(x−a)RS_{<k}+⟨1⟩ = RS_{<k+1}` **exactly** — a *standard* RS
  code. T1 applies. ✓ (the note's real lemma).
- `m≥2`: `V′` is non-constant (deg `m−1≥1`). `V·RS_{<k}` contains degree-`(k+m−1)` elements, so
  `V·RS_{<k}+⟨V′⟩ ⊄ RS_{<k+1}`; it is a dimension-`(k+1)` **non-standard** code. Un-scaling by
  `V` (nowhere-zero) gives `RS_{<k}+⟨f₂⟩`, `deg f₂=n−1` — **the original high-degree `[GATED:C1]`
  object**. The twist just moves between isometric copies; it does not produce a standard RS code.

T4's "low-degree generator ⟹ standard-RS augmented-code superset ⟹ poly" theorem is a statement
about generators over the **standard** base `RS_{<k}`. Applying it to `V′` over the **non-standard**
base `V·RS_{<k}` is invalid. The note's "few ⟹ [THM]-poly / many ⟹ generic baseline" dichotomy
therefore has no support in the dangerous middle range, and the note's own §9 concedes "`m∈[t,n−k]`
… not exhaustively swept … argued structurally" — but the structural argument is the broken one.
**This is the engineered-combination escape the charge flagged; the note does not close it.**

### F3 — [SEV: LOW-MEDIUM, no positive evidence] Sums show no enhancement at accessible scale
Countervailing (in the note's favor): my exhaustive `judge_sum.py` (`n=8,16`, `k=2`) shows
`dh2`, `dh3` |Γ| tracking the single `dh1` to within ±1 at every radius:
```
  n=16 k=2 p=97:  a=3: dh1=97 dh2=97 dh3=96   a=4: dh1=14 dh2=13 dh3=12   a>=5: all 0
```
So there is **no measured glass from sums** — consistent with the note's conclusion, but NOT with
its stated mechanism (F2). And the resolution is the same scale wall as F1: the strip interior at
`n=16,k=2` is the single radius `a=4` (with `a=3` the capacity floor), so a middle-`m` in-strip
enhancement simply cannot appear here. Honest status: **conclusion unrefuted, argument unsound,
scale too small to decide.**

### F4 — [SEV: MEDIUM] "T1-poly across the covered strip" ignores the below-melting sub-band
The correct statement of the single-pole lemma is: `|Γ_deephole| ≤ Λ_max(RS_{<k+1}, radius a)`,
which is `Λ₀=poly` **iff `a` is in `RS_{<k+1}`'s frozen strip** (above its melting/injectivity
threshold). The note writes "T1 confines that fixed-word list to `Λ₀=poly` in the covered strip"
as if unconditional. Near the low (capacity) edge of the strip the augmented code is melted and the
bound is `Λ_max`, not `Λ₀` — i.e. the deep hole reduces to the *same open C1-type question* for
`RS_{<k+1}`, not to a closed `[THM]`. The note's §5 defense ("large count only at capacity, which
`γ>γ*` excludes") is valid for the *vacuous* floor `a=k+1`, but it papers over the `O(1/n)` sliver
`(γ*_{k}, γ*_{k+1})` where the parent code is frozen and the augmented code is not. At the deployed
prize box (`p≈2^{200}`, above both thresholds) this sliver closes and single deep holes ARE blocked
— so the *deployment* conclusion survives, but the general "no-glass in the covered strip" statement
is over-strong. This is a scoping fix, not a refutation.

### F5 — [SEV: LOW] Additive contrast (§6) is right in spirit, slightly over-tagged
The additive/multiplicative dichotomy (BKR subspace polynomials are additive-native; `μ_n` hosts
only the classified condensate) is corpus-established and `[VERIFIED at source]` (`it_lens` §3.2).
The note's *specific* claim — "the multiplicative `(x−a)`-twist has no additive counterpart, so the
additive twist does not land back in a bounded RS code" — is a reasonable `[DERIV]` leaning on that
dichotomy, but it is asserted, not exhibited, and is tagged `[DERIV + VERIFIED corpus]` (over-strong
on the "verified" half). Also note the twist that "absorbs the deep hole" is clean **only for
`m=1`** (F2), so "multiplicative structure genuinely blocks the glass" is demonstrated for the
single simple pole, not for deep holes in general.

### F6 — [SEV: reproduced] Reran deep_hole_hunt.py — numbers reproduce; scale caveat confirmed
`experiments/deep_hole_hunt.py` reruns clean (rerun log §2). DEEP/BASE ratio ~1.0 at every radius,
growth signature `n=16→48`: DEEP |Γ| at `a=a_J−1` = 560, 2, 0. The note's §4 caveat is honest: the
large values sit at the `a=k+1` combinatorial floor (where DEEP=BASE by pure counting); the strip
interior shows `≤2`. The growth-signature table (560,2,0) is if anything *evidence of nothing* — the
counts vanish because the strip is empty at this scale, not because deep holes are shown to be
controlled there. The note correctly says "numerics corroborate, they do not carry."

---

## 2. Rerun log

`python3 experiments/deep_hole_hunt.py` — reproduces the note's §4 numerics exactly:
- `n=16,k=2`: WORST DEEP `a=3`→560, `a=4`→0; BASE 559/1; ratio 1.0 (deep≈base at the `a=k+1` floor).
- `n=32,k=2`: `a=3`→4834(deep)/4798(base), `a=4`→2/2, `a=5`→0/0.
- `n=48,k=2`: `a=3`→15399/15284, `a=4`→7/8, `a≥5`→0.
- Growth signature at `a=a_J−1`: DEEP |Γ| = 560, 2, 0 (n=16,32,48). Interpreted by the note as
  "no enhancement"; my reading: the strip interior is unresolved (F1/F6).

`judge_probe.py A` (exhaustive brute-z + brute-codeword, `p` smallest `≡1 mod n`):
- `twist100% = True` in EVERY cell/radius (n=8,16; k=2,3) — the `(x−a)c ∈ RS_{<k+1}` algebra is
  exactly correct, single-pole lemma verified.
- Large `G_dh` sits at `a=k+1` (= cap of `RS_{<k+1}`); `Laug≈C(n,k+1)` vacuous there; both collapse
  to ~0 at the first in-strip radius above it (F1).

`C(n,k+1)` identity check: `560=C(16,3)`, `1820=C(16,4)`, `4960=C(32,3)` — the note's `|Λ|` column
is exactly the saturated full count (F1).

`judge_sum.py` (exhaustive, n=8,16 k=2): sums `m=2,3` track the single hole to ±1 at every radius;
no enhancement, no in-strip resolution (F3).

---

## 3. What would settle the open part
- **Sums (F2/F3):** a correct treatment of `V·RS_{<k}+⟨V′⟩` as a dimension-`(k+1)` non-standard code
  — either prove its fixed-word list is poly (it plausibly is, but T1/norm-rigidity does NOT cover it
  because it is not a cyclotomic RS code), or exhibit a middle-`m` sum with super-poly in-strip |Γ|.
  Needs the vectorized large-`n` machinery (`n≳2^{10}`, moderate `k`) to get a strip interior wider
  than 1 integer — the same deciding scale flagged in `jo_degree_count_route.md`.
- **F1:** rerun the containment at a radius strictly inside the frozen strip (above the melting
  curve, not at `a=k+1`) to give the "T1-controlled" claim actual measured content.
