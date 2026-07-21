# The conditional chain: divisibility conjecture → ABF 2026/680 list challenge, and exactly where it breaks

*2026-07-21. Attempts the conditional proof end-to-end. **Outcome (ii)**, as expected: the chain does
NOT close on the conjecture alone; below is the exact list of additional statements needed, each
stated as a mathematical claim. Two findings beyond the anticipated breaks: the provisional
conjecture is **false as stated** at list-face parameters (§3.1, numerically confirmed), and the
endpoint **does** land in the interior band and beat Johnson (§5), so the target is worth the effort.
Numerics: inline (`lgamma` arithmetic, reproduced in §3.1/§5). Adversarial standard: every step
assumed broken until shown otherwise. Do not touch `tex/`.*

**Coordination note.** `notes/master_divisibility_conjecture.md` **does not yet exist**. I use the
coordinator's provisional form and, in §3.1, prove it must be restated. The sibling should adopt
**(N1)** and **(N3)** below; the rest of this note is stable under that restatement.

> **Provisional conjecture (as given).** For every rung parameter `w` and every admissible `p≈n²`,
> the count of tuples with `w` specified nonzero cyclotomic integers simultaneously divisible by
> `𝔭` is `≪ n^{o(1)}` times its expected value `n^{2κ}/p^w`, uniformly.

---

## 1. The chain, step by step

Notation: domain `μ_n ⊂ 𝔽_p^×`, `n=2^v`, `p≈n²`; code `RS[μ_n,k]`, rate `ρ=k/n`; agreement
`m=(1−δ)n`; `w=m−k=n(1−ρ−δ)`; `X_z=#{M⊆μ_n : |M|=m, E_w(M)=z}`; `A := C(n,m)/p^w` (mean fibre size).

| # | step | what is needed | does the conjecture supply it? |
|---|---|---|---|
| 1 | **Locator correspondence.** `Λ_max(m)=max_z X_z`, and `X_z=|Λ(f_z,δ)|` exactly | bijection agreement-list ↔ fibre of `E_w` | **not needed — [THEOREM, Lean]** (`Proxigap/Locator.lean`), domain-agnostic ✓ |
| 2 | **Newton.** `E_w ↔` first `w` power sums | `char p > w` | **holds**: `p≈n² > w≈n` ✓ (checked, not a break) |
| 3 | **Fibre second moment.** `Q_w(m)=Σ_z X_z² = #{(M,M') : power sums 1..w agree}` | the conjecture at `(κ,w)=(m,w)` | **only after (N1)+(N2)**; the given form is false here (§3.1) and is stated for tuples, not `m`-sets |
| 4 | **ℓ²→ℓ^∞.** `Σ_z X_z² ⟹ max_z X_z` | a maximum, not a second moment | **NO — fundamental break** (§3.2). Needs (N3)+(N4) |
| 5 | **Interleaving, rung by rung.** `agr_n = 2·agr^{(2)} + S` | a bound on the boundary term `S` | **NO — separate object** (§3.3). Needs (N5) |
| 6 | **Agreement `m=Θ(n)`, degree `Θ(n)`** | conjecture applicable at `w≈n`, degree `⌊w/2⌋≈n/2` | **assumed, but un-approached**: all subgroup-sum technology is absent there (§3.4). Needs (N6) |
| 7 | **Endpoint.** `Λ_max ≤ ε*·|𝔽|` (ABF680 form) | `Λ_max ≤ n^{o(1)}` vs `ε*p` | **would follow** with room, if 1–6 closed (§5) ✓ |

Steps 1, 2, 7 are sound. Steps 3–6 each require an additional statement.

---

## 2. What the conjecture *does* give (step 3, granting the restatement)

With (N1)+(N2), the conjecture yields the **second moment at its random value**:
```
Q_w(m) = Σ_z X_z²  ≤  n^{o(1)} · ( C(n,m) + C(n,m)²/p^w )  =  n^{o(1)} · C(n,m) · max(1, A).
```
(The two terms are the diagonal `M=M'` and the annealed count; `Σ_z X_z = C(n,m)`, and there are
`≤p^w` fibres, so `A` is the mean fibre size and Cauchy–Schwarz forces `Q ≥ C(n,m)·A`.)

This is a genuine and useful statement. It is **not** `Λ_max`.

---

## 3. The break points

### 3.1 (c) Degree growth — and the provisional conjecture is FALSE as stated

The count includes the multiset **diagonal**, `D_{κ,w} ≈ κ!·n^κ`. The provisional bound would force
```
κ! · n^κ ≤ n^{o(1)}·n^{2κ}/p^w   ⟺   κ! ≤ n^{κ−2w+o(1)}   (using p≈n²)   ⟺   log_n(κ!) ≤ κ−2w.
```
At list-face parameters (`κ=m=(1−δ)n`, `w=m−ρn`) this fails, and not marginally:

| `n` | `ρ` | `δ` | `κ` | `w` | `log_n(κ!)` | `κ−2w` | verdict |
|---|---|---|---|---|---|---|---|
| 1024 | 0.25 | 0.10 | 921 | 665 | 775 | −409 | **FALSE** |
| 1024 | 0.50 | 0.10 | 921 | 409 | 775 | 103 | **FALSE** |
| 4096 | 0.25 | 0.05 | 3891 | 2867 | 3400 | −1843 | **FALSE** |
| 4096 | 0.75 | 0.05 | 3891 | 819 | 3400 | 2253 | **FALSE** |

So the diagonal *alone* violates the provisional conjecture at every list-face parameter tested
(including high rate). The expected-value normalisation does not merely "degenerate" — it is wrong.
**The conjecture must be restated in Vinogradov form (N1).** This is not a defect of the chain; it
is a defect of the provisional statement, and the sibling must fix it.

### 3.2 (b) ℓ²→ℓ^∞ — the fundamental break

The conjecture is a statement about **counts** (= second moments / divisibility-event counts).
`Λ_max` is a **maximum**. The only generic implication is
```
max_z X_z ≤ (Σ_z X_z²)^{1/2} ≤ n^{o(1)}·( C(n,m)·max(1,A) )^{1/2},
```
and `C(n,m) ≈ 2^{nH(δ)}` is **exponential in `n`**, so this bound is `≈2^{nH(δ)/2}` — exponentially
far from the required `poly(n)`. The sibling's `m=3` datum is the same phenomenon at the small end:
`Σ_z X_z² ≍ n³` while `max_z X_z = 2`; the second moment is a poor proxy in *both* directions, and
nothing in the anatomy of the count constrains the max.

**The conjecture does not give the maximum. If nothing further is assumed, the chain stops here and
never reaches `Λ_max`.** Two continuations exist, both requiring more (N4a/N4b below); note that the
corpus's only *proved* ℓ²→ℓ^∞ passage — the tilted-Halász fixed-`w` closure, `Λ_max ≤
C_{w,ρ}(p^w/n^{3/2})max(1,A)` — is a genuine max bound but carries a `p^w = n^{2w}` prefactor, which
at `w=Θ(n)` is `n^{Θ(n)}` and fatal.

### 3.3 (a) The interleaving boundary term — a separate unproved object

The reduction is *not* qualitative-only: the rung identity `agr_n = 2·agr^{(2)} + S` is
**[THEOREM, member-verified]** (`core_object.md` rung 4). But it is quantitative only with a bound
on the boundary term `S`, and bounding `S` is precisely `core_object.md` **rung 5** — the open
kernel, in its "word-uniform subcritical `S`-bound (`g`-scale twisted collisions on fibre words)"
form, which the kernel-equivalence lemma identifies as the *minimal usable* form and which is
**confined to the window `[g+2, g+2+2(m₁−1)]` where no degree/dimension argument applies.**

`S` is a **signed collision count on fibre words**, not a count of tuples with `w` cyclotomic
integers divisible by `𝔭`. The conjecture does not supply it, and `objects.md` fork #2 records that
the rung window and the cluster window "are NOT formally related." **Confirmed break.**

### 3.4 (c′) Applicability at degree `Θ(n)`

At `w=Θ(n)` the per-rung forced factor is `Σ_{c∈μ_{n/2}} e_p(η_1c+⋯+η_{⌊w/2⌋}c^{⌊w/2⌋})`, of degree
`⌊w/2⌋≈n/2` (`tower_kappa_audit.md §8`). OSV's saving decays super-exponentially in the degree
(`η_2≈5.6·10⁻², η_4≈8.6·10⁻⁵, η_8≈2.3·10⁻¹²`), so **the entire `w≥6` bulk is uncovered by any
subgroup-sum method at any density.** This is not a logical break (we are *assuming* the
conjecture), but it means the conjecture is being assumed exactly where no technology exists — it is
**un-approached, not merely unproven** — and §3.1 shows its naive form is *false* there, so the
restatement must be carried out with care at these degrees.

---

## 4. The exact list of additional statements needed (Verdict: outcome (ii))

Each is a mathematical claim, not a gesture.

> **(N1) Vinogradov restatement (mandatory — the provisional form is false).** For all `κ>w≥1` and
> admissible `p≈n²`, with `D_{κ,w}(n)` the multiset-diagonal count and `N_{κ,w}=n^{2κ}/p^w`:
> `R_{κ,w}(μ_n) ≤ n^{o(1)}·( D_{κ,w}(n) + N_{κ,w} )`.

> **(N2) Distinct-entry (set) normalisation.** The same bound for `m`-subsets:
> `#{(M,M') : M,M'⊆μ_n, |M|=|M'|=m, Σ_{a∈M}a^j=Σ_{b∈M'}b^j (1≤j≤w)} ≤ n^{o(1)}(C(n,m)+C(n,m)²/p^w)`.
> The tuple→set translation costs `(m!)²` at `m=Θ(n)` and does **not** follow from (N1).

> **(N3) Uniformity in the moment order.** The factor `n^{o(1)}` in (N1)/(N2) is uniform in `κ` up
> to `κ ≳ n²/log n`; equivalently, for the `2r`-fold count the factor is `n^{o(r)}`. Without this,
> (N4a) cannot run.

> **(N4) An ℓ^∞ statement. Either:**
> **(N4a)** for `r ≳ n/log n`, `Σ_z X_z^{2r} ≤ n^{o(r)}·C(n,m)·max(1,A)^{2r−1}` — whence
> `Λ_max ≤ n^{o(1)}·max(1,A)`. *(This is a `2r`-fold matching at `κ=2rm ≈ n²/log n` variables — it
> IS `core_object` rung 5, the open kernel.)*
> **or (N4b)** a tilted-Halász-type max bound with prefactor `n^{o(1)}` **uniformly in `w`**,
> replacing the known `p^w` prefactor of the fixed-`w` closure.
> *(The second moment alone provably does not suffice: §3.2.)*

> **(N5) Word-uniform subcritical `S`-bound.** In the rung identity `agr_n = 2·agr^{(2)}+S`, the
> boundary term satisfies `|S| ≤ n^{o(1)}·(main term)` uniformly over fibre words on the window
> `[g+2, g+2+2(m₁−1)]`. *(Not implied by (N1)–(N4); a distinct statement about signed collisions.)*

> **(N6) Degree-uniform applicability.** (N1) holds at degree `⌊w/2⌋ = Θ(n)` — i.e. the assumed
> bound is not vacuous or false at the degrees the list face requires, per the §3.1 correction.

**Conditional theorem, honestly stated:** *(N1)+(N2)+(N3)+(N4)+(N5)+(N6) ⟹ `Λ_max(m) ≤ n^{o(1)}`
for `1−√ρ < δ < 1−ρ−C/log n`, hence the ABF680 list challenge in the interior band.* The
divisibility conjecture supplies **only step 3** of that list. (N4) and (N5) are the substance, and
both are `core_object` rung 5 in its two known formulations — i.e. **the conjecture does not
subsume the kernel; it sits beside it.**

---

## 5. Endpoint sanity check (Job 4) — the target is worth it

If the chain closed it would give `Λ_max ≤ n^{o(1)}·max(1,A)` with `A = C(n,m)/p^w`,
`w = n(1−ρ−δ)`. Computed (`n=4096, ρ=0.25`; Johnson `δ_J=1−√ρ=0.500`, capacity `1−ρ=0.750`):

| `δ` | regime | `w` | `log₂A` |
|---|---|---|---|
| 0.48 | below Johnson | 1105 | −22435 |
| 0.52 | **interior** | 942 | −18523 |
| 0.60 | **interior** | 614 | −10766 |
| 0.70 | **interior** | 204 | −1293 |
| 0.7333 (`=cap−0.2/log₂n`) | **interior, near boundary** | 68 | **+1788** |

So `A ≪ 1` throughout the interior band and crosses `A=1` at `1−ρ−δ ≈ 0.35/log₂ n` — i.e. **exactly
the KKH strip `δ = 1−ρ−Θ(1/log n)`**, where the bound degrades. Three consequences:

1. **The endpoint is not below Johnson.** The chain covers `δ` up to `≈0.73` while Johnson is
   `0.50` — it strictly beats Johnson for every fixed `ρ∈(0,1)` (since `√ρ−ρ > C/log n` eventually).
   A conditional result here would be genuinely new, not worthless.
2. **It does not contradict KKH.** The bound blows up precisely where KKH's counterexamples live;
   the two are consistent, and the chain's natural ceiling *is* the KKH ceiling. This is a
   non-trivial consistency check that the chain passes.
3. **The ABF680 form is cleared with room**: `Λ_max ≤ n^{o(1)}` against a budget `ε*·|𝔽| ≈ ε*·n²`.

---

## 6. Status

| item | verdict |
|---|---|
| Step 1 locator correspondence | **[THEOREM, Lean]** — not a break |
| Step 2 Newton (`char p>w`) | **holds** (`p≈n²>w≈n`) — not a break |
| Step 3 fibre second moment | **supplied by the conjecture**, after (N1)+(N2) |
| Provisional conjecture as stated | **FALSE at list-face parameters** (§3.1, 4/4 tested) — must be restated |
| Step 4 ℓ²→ℓ^∞ | **BREAK (fundamental)** — second moment gives `2^{nH(δ)/2}`, not `poly(n)`; needs (N3)+(N4) |
| Step 5 interleaving boundary `S` | **BREAK** — separate object; rung identity is [THM] but `S`-bound is rung 5 (N5) |
| Step 6 degree `Θ(n)` applicability | assumed; **un-approached** by all subgroup-sum methods (N6) |
| Step 7 endpoint / ABF680 form | **sound**; interior band, beats Johnson, consistent with KKH |
| Overall | **outcome (ii)** — conditional theorem requires (N1)–(N6); the conjecture supplies step 3 only |
