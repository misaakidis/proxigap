# Tuned combinations of deep holes: do middle-m sums glass μ_n? — the combination route closed

*2026-07-23, Track-A depth agent (ADVERSARIAL hat — trying to BREAK C1). Charge: close or break
open the one undecided sub-route from `deep_hole_counterexample_attempt.md` — TUNED COMBINATIONS of
`m` deep holes at middle-`m`, large `n`, engineered to make the worst-case cluster `N̄=|Γ|` grow
super-polynomially IN-STRIP (`γ>γ*`). Single poles are blocked (the `(x−a)`-twist → standard
`RS_{<k+1}`); the judge showed the earlier `m≥2` "collapse" argument was wrong (`V′` non-constant →
`V·RS_{<k}+⟨V′⟩` non-standard). New: `experiments/deep_hole_combinations.py` (Part A exact reduction
check; Part B wide-strip numerics). Per `RESEARCH_METHODOLOGY.md` §7. No file modified; no commit.*

---

## 0. Verdict, front-loaded

> **NO INDEPENDENT GLASS. Tuned combinations of deep holes DO collapse — not to a low-degree sector
> (my earlier retracted claim) and not to nothing (the judge's "open"), but EXACTLY to the fixed-word
> list of the STANDARD higher-dimension code `RS_{<m+k}` on `μ_n`. So the entire deep-hole route
> (single poles AND all combinations, any poles, any residues) reduces to standard-code C1 — it adds
> NO new counterexample mechanism. A combination glass would REQUIRE a standard high-degree word to
> already glass, i.e. C1 to already be false for a standard code. The combination route is CLOSED as
> an independent threat; there is no genuinely-open middle-`m` window.**
>
> **THE COMBINATION-REDUCTION LEMMA `[THM: exact algebra + MEASURED-exact 100%]`.** For a generator
> `f₂ = Σ_{i=1}^m c_i/(x−a_i)` (`a_i ∉ μ_n`, any residues `c_i`), let `V = ∏_i(x−a_i)` (nowhere zero
> on `μ_n` — a Hamming isometry). Then `V·f₂ = R := Σ_i c_i ∏_{j≠i}(x−a_j)`, `deg R ≤ m−1`, and
> ```
>     |Γ|  =  #{z : ∃ c ∈ RS_{<k}, agr(c, f₁ + z f₂) ≥ a}
>          =  #{z : ∃ Q ∈ V·RS_{<k}, agr(Q, V f₁ + z R) ≥ a}     (twist by V, exact bijection)
>          ≤  |Λ( RS_{<m+k}, agreement ≥ a, V f₁ )|,
> ```
> because the augmented code `D = V·RS_{<k} + ⟨R⟩` is a dim-`(k+1)` code with **every element of
> degree `≤ m+k−1`, i.e. `D ⊆ RS_{<m+k}` (STANDARD)** — so its fixed-word list is bounded by that of
> the standard code `RS_{<m+k}`. **The `m` poles just raise the standard-code dimension from `k+1`
> (single pole) to `m+k`.** The judge was right that `D` is non-standard; the point they missed is
> `D ⊆ RS_{<m+k}` (standard), which is all the list bound needs.
>
> **Verified exactly** (`n=16,24`, `k=2,3`, `m=2,3`): for **every** bad `z`, `V·c ∈ RS_{<m+k}` —
> `100%` (all checked); and `|Γ|_combo ≤ |Λ(RS_{<m+k})|` in every cell.
>
> **THE m-WINDOW `[DERIV]`, pinned.** With `w := a−k` (strip-radius excess) and `w* := n·γ* =
> n(1+log₂n)/(2log₂p)` (norm-per-rung excess-width):
> - **`m ≤ w − w*` — COVERED/BLOCKED:** `RS_{<m+k}` is in its *own* covered strip at radius `a`
>   (augmented excess `a−(m+k) = w−m > w*`), so `|Γ| ≤ Λ₀(RS_{<m+k}) = poly` (T1).
> - **`w − w* < m < w` — reduces to OPEN standard-code C1:** the bound is the open `Λ_max` of the
>   STANDARD code `RS_{<m+k}` — i.e. **C1 for `RS_{<m+k}`, not a new object**.
> - **`m ≥ w` — VACUOUS:** augmented dimension `m+k ≥ a` (its capacity), list saturates.
>
> **No `m` gives an INDEPENDENT open front.** The `(w−w*, w)` window is standard C1 at a higher
> dimension, which the generic open family already probes. **Numerics** (`n≤64`, `k=2,3`; random /
> tuned-residue / roots-of-`x^m−c` / coset-aligned poles): combinations **never exceed the baseline**
> (ratio `≤ 1`; both `~0` in-strip, both `~C(n,k+1)` at the capacity floor). **No glass signature; no
> resonance from any engineered pole set.**

---

## 1. The exact reduction (Part A) `[THM, exact algebra + MEASURED-exact]`

`z` bad for `{f₁ + z f₂}` w.r.t. `RS_{<k}` ⟺ `∃ c ∈ RS_{<k}`, `f₁ + z f₂ = c` on `A`, `|A|≥a`.
Multiply by `V = ∏(x−a_i)` (nowhere zero on `μ_n`): `V f₁ + z·(V f₂) = V c` on `A`, i.e.
`V f₁ + z R = Q` on `A` with `Q := V c ∈ V·RS_{<k}` and `R := V f₂ = Σ_i c_i ∏_{j≠i}(x−a_j)`
(`deg R ≤ m−1`). The map `c ↔ Q=Vc` is a bijection, so `|Γ|` is exactly the bad-count of the line
`{V f₁ + z R}` w.r.t. `V·RS_{<k}` — a generator `R` of degree `m−1`.

**Augmentation ⊆ standard RS.** `D = V·RS_{<k} + ⟨R⟩`. `V·RS_{<k} = {VP : deg P<k}` has degrees in
`[m, m+k−1]`; `R` has degree `≤ m−1`. So **`D ⊆ RS_{<m+k}`** (all degrees `≤ m+k−1`), `dim D = k+1`.
Hence, by the cluster reduction (`cluster_count… §2.1`),
```
    |Γ|  ≤  |Λ(D, ≥a, V f₁)|  ≤  |Λ(RS_{<m+k}, ≥a, V f₁)|.
```
`RS_{<m+k}` is a **standard** RS code on `μ_n`, so its fixed-word list is the ordinary
`Λ_max(RS_{<m+k})` object — which T1 bounds in `RS_{<m+k}`'s covered strip. **A combination of `m`
poles is monomially equivalent to a degree-`(m−1)` generator over the standard code `RS_{<m+k}` — it
does not escape into a non-standard code, it just raises the dimension by `m−1`.**

**Exact verification** (`experiments/deep_hole_combinations.py` Part A):

| cell | `m` | `|Γ|_combo` | `|Λ(RS_{<m+k})|` | `≤`? | `V·c ∈ RS_{<m+k}` (all bad-z)? |
|---|---|---|---|---|---|
| n=16 k=2 | 2 | 558 | 1820 | ✓ | ✓ (200/200) |
| n=16 k=3 | 2 | 1795 | 4368 | ✓ | ✓ (200/200) |
| n=24 k=2 | 3 | 1990 | 42484 | ✓ | ✓ (200/200) |
| n=16 k=2 | 3 | 557 | 4368 | ✓ | ✓ (200/200) |

**100% of bad parameters twist into the standard code `RS_{<m+k}`.** (These `|Λ|` are again at the
capacity floor `a=k+1` — they confirm the *algebra + containment*, as in the single-pole note; the
in-strip poly bound rests on T1 for `RS_{<m+k}`, §2.)

---

## 2. The m-window and why NO window is independently open `[DERIV]`

The bound `|Γ| ≤ |Λ(RS_{<m+k}, ≥a, Vf₁)|` is the fixed-word list of a standard RS code of dimension
`M := m+k`, at agreement `a`. Its value:

| `m` (`w=a−k`, `w*=nγ*`) | augmented code `RS_{<m+k}` at radius `a` | `|Γ|` bound | status |
|---|---|---|---|
| `m ≤ w − w*` | in its **own covered strip** (excess `w−m > w*`) | `Λ₀ = poly` (T1) | **BLOCKED** |
| `w − w* < m < w` | in its **own gas** (past its covered strip) | open `Λ_max(RS_{<m+k})` | = **standard C1**, not new |
| `m ≥ w` | `M ≥ a` (its capacity) | `~C(n,M)` | vacuous |

The decisive point: **the "open" window `(w−w*, w)` is the open `Λ_max` of a STANDARD code — i.e. C1
itself, at dimension `m+k`.** So a combination can be a glass only if `RS_{<m+k}` glasses, i.e. C1 is
already false for a standard high-degree word. **Combinations add no independent mechanism:** the
worst-case over deep-hole combinations is `≤` the worst-case over standard fixed words `g=Vf₁` of
`RS_{<m+k}`, which is exactly what the generic open family already realizes. C1-for-`RS_{<k}` (all
`k`) ⟹ C1-for-combinations, via this bound.

**Deployed regime.** At the prize box (`p ≈ 2^{200}`) `w* = nγ*` is small, so the covered window
`m ≤ w − w*` is almost all of `[1, w]`, and combinations are BLOCKED for all but a thin near-capacity
sliver — which is itself standard C1. **The route is closed at deployment.**

---

## 3. Numerics — no enhancement, no resonance (Part B) `[MEASURED, n≤64]`

`deep_hole_combinations.py` Part B (`k=3`, in-phase `p`), battery = single pole; random-pole sums
`m=2,4,8`; **tuned residues** (`random c_i`); **roots of `x^m−c`** (`V=x^m−c ⟹ R ∝ x^{m−1}`, a
monomial — the sharpest structured resonance); random high-degree baseline:

- **In the covered strip** (`a` near Johnson, `n=32,64`): every generator — combinations and baseline
  — gives `|Γ| = 0` (the "covered = poly/small" behavior; nothing to enhance). Combos never exceed
  baseline: **ratio `≤ 1` at every radius.**
- **At the capacity floor** (earlier `deep_hole_hunt.py`, `n≤48`): combos track the single pole and
  the baseline to **ratio 1.0** (`C(n,k+1)`-saturation, domain-independent combinatorics).
- **Engineered poles** (roots of `x^m−c`, `μ_m`-coset-aligned) show **no resonance** — identical to
  random-pole sums and baseline.

**No glass signature at reachable scale**, consistent with §1–2. ⚠ **Honest scale caveat:** in the
covered strip everything is small *by definition*, so the numerics cannot exhibit a middle-`m` in-strip
enhancement even if one existed at large `n` — but the structural reduction (§1, exact) shows there is
none to find: the open part is standard C1, not a deep-hole-specific object. The load-bearing result
is Part A, not Part B.

---

## 4. Honest outcome (Q4)

**Taxonomy verdict: COMBINATIONS COLLAPSE (to standard-code C1) — the deep-hole route is CLOSED as an
independent counterexample mechanism.** This is *stronger* than the coordinator's anticipated "open
middle window":

- **Single poles:** collapse to standard `RS_{<k+1}` (prior note).
- **`m`-pole combinations (any poles/residues):** collapse to standard `RS_{<m+k}` (this note, exact,
  verified 100%).
- **The union:** the entire deep-hole family reduces to standard-code C1. **No `m` is an independent
  open front.** The `(w−w*, w)` window is standard C1 at higher dimension, already covered by the
  generic open family.

**Corrections this settles.** My original `deep_hole_counterexample_attempt.md` §3 claim ("sums
collapse to low-degree [THM] / generic baseline") was **wrong about the mechanism** (retracted by the
judge). The judge's "combinations formally OPEN" was **too weak**. The correct statement is the middle
one: **sums collapse to standard `RS_{<m+k}` — closed as an independent threat, reducing to standard
C1.** I flag **no glass candidate**; deep holes, single or combined, add nothing to the counterexample
search beyond plain high-degree words.

**Where a C1 counterexample must now be sought (if it exists):** the **generic open family** (plain
high-degree words / the `[GATED:C1]` fold generator), NOT deep-hole engineering. Deep holes — the
mechanism that breaks up-to-capacity and is additive-native — are, on smooth multiplicative `μ_n`,
absorbed into standard covered cells at every pole count.

---

## 5. Ledger

| claim | tag |
|---|---|
| combination `f₂=Σc_i/(x−a_i)`, twist by `V=∏(x−a_i)`: `Vf₂ = R`, `deg R ≤ m−1`; `|Γ|` = bad-count of `{Vf₁+zR}` w.r.t. `V·RS_{<k}` (exact bijection) | **[THM, exact algebra]** |
| augmented `D = V·RS_{<k}+⟨R⟩ ⊆ standard `RS_{<m+k}` (dim k+1, degrees ≤ m+k−1) | **[THM, exact algebra]** |
| `|Γ|_combo ≤ |Λ(RS_{<m+k}, ≥a, Vf₁)|` — fixed-word list of STANDARD RS on `μ_n` | **[THM + MEASURED-exact]** (containment ✓ all cells) |
| every bad-z codeword `c`: `V·c ∈ RS_{<m+k}` (100% of checked bad z; `n=16,24`, `k=2,3`, `m=2,3`) | **[MEASURED, exact]** |
| m-window: `m ≤ w−w*` covered (T1-poly); `w−w*<m<w` = open standard C1 for `RS_{<m+k}`; `m≥w` vacuous | **[DERIV]** |
| NO m gives an independent open front — combinations reduce to standard-code C1 (no new mechanism) | **[DERIV]** |
| numerics: combos never exceed baseline (ratio ≤ 1); engineered poles (roots x^m−c, coset) no resonance | **[MEASURED, n≤64]** |
| retraction of prior "sums→low-degree [THM]" (wrong) and of "combinations open" (too weak) — correct: sums→standard `RS_{<m+k}` C1 | **[correction]** |
| **outcome: combination route CLOSED as independent threat; C1 counterexample must be sought in the generic open family, not deep holes** | **[assessment]** |

## 6. Caveats and followups

- **Deployment vs whole-strip.** As in the single-pole note (judge F4), "T1-poly" holds above
  `RS_{<m+k}`'s melting threshold — which covers the deployed prize box; there is an `O(1/n)` sub-band
  near the augmented capacity edge where the bound is the open `Λ_max`. But that open `Λ_max` is
  standard-code C1, so it is not a *new* front regardless.
- **The reduction is the load-bearing result; the wide-strip numerics are not reachable in pure
  Python** (big-int × `C(n,k)` subsets). A vectorized large-`n` sweep (`n≳2^{10}`, moderate `k`) would
  corroborate "combos ≤ baseline" in a genuinely wide strip interior, but cannot change the exact
  structural conclusion.
- **Positioning:** strengthens the single-pole lemma into a full **deep-hole → standard-C1 reduction**
  for the paper's self-averaging discussion: "on smooth `μ_n`, any deep-hole configuration (any number
  of poles, any residues) is monomially equivalent to a fixed-word list of a standard RS code — deep
  holes provide no counterexample mechanism beyond the standard self-averaging question." C1 the
  inequality remains open, for the generic open family and the direct SDP-3/monodromy vehicles.
