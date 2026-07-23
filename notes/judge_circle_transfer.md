# JUDGE VERDICT — circle covered-strip transfer (the "62-bit reading")

*2026-07-23, adversarial judge agent (NOT the author). Charge: REFUTE the highest-stakes new claim of
`notes/circle_covered_strip_transfer.md` + `experiments/circle_strip_check.py` — that the covered-strip
field budget for the M31 circle domain reads `log₂ p² = 62` bits (not 31), flipping Stwo from an empty
covered strip to a Goldilocks-class strip `(0.169, 0.207)`. Method per `RESEARCH_METHODOLOGY.md` §2–§6
(adversarial refutation, pun guard §5, retraction discipline §6). Re-ran the script (exit 0, all rows
reproduced); re-derived the crux height argument from `audit_norm_per_rung_PROMOTED.md` and
`incomplete_splitting_delineation.md`; read both prior circle notes, the delineation, G1–G4, and the
deployment benchmark at source. Write-only, no commit.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

> **The 62-bit NUMBER survives. The NOVELTY and the DEPLOYMENT FRAMING do not.**
>
> **The mathematics is correct.** The crux — that the circle's degenerate Frobenius (`p ≡ −1 mod n`,
> conjugation) doubles `v_p(N)` from `⌈w/2⌉` to `2⌈w/2⌉` while the archimedean ceiling
> `|N| ≤ (2k)^{n/4}` is unchanged — is **NOT a double-count and NOT a sign error** (Finding 0 / the
> re-derivation log §A). The factor 2 is the residue degree `f = ord_n(p) = 2`, and it is derivable two
> independent ways (fixed-`𝔭` product-count and the ideal-norm `Σ f·v_𝔭`) that agree exactly. The
> archimedean side genuinely does not change — same number field `ℚ(ζ_n)`, same integer
> `N = Res(Φ_n, f_D)`, same degree `φ(n) = n/2`. So `γ*_circle = (1+log₂n)/(2 log₂ p²)` and the
> `(0.169, 0.207)` strip arithmetic are right. The note also correctly avoids the one trap a careless
> version would hit: it does **not** double-count Frame A (`q=p²`) against Frame B (`v_p` doubling) into
> a spurious 124 bits (§2.3 is explicit; credit given).
>
> **But the "62-bit reading" is already in the corpus, and the note's headline presents it as a
> discovery.** The budget `2 log₂ p` per step, and the melting threshold `2 log₂ p > (·)/γ` (i.e.
> `γ*` halved), are stated verbatim in `circle_ecfft_domains.md` §1.3 as **[THM corpus]**; the
> `f=2` height halving `death ∝ 1/(fγ)` is `incomplete_splitting_delineation.md` §3. The note re-derives
> and re-measures these and titles the result "the field budget reads 62 bits." What is genuinely new is
> narrow: the numerical Stwo strip table, the `F_p`-subcode "safe-direction" argument, and the
> height-vs-rank framing that reconciles "buys nothing" (rank) with `2 log p` (height). That framing is
> the note's real and useful contribution — but it is a reconciliation of existing theorems, not a new
> budget.
>
> **The "flips from EMPTY to Goldilocks-class" claim rests on a strawman baseline.** No corpus note ever
> endorsed a 31-bit budget for the circle; `circle_ecfft_domains.md` said 62 (`= 2 log p`) all along, and
> `fri_deployment_benchmark.md`'s considered position for M31-circle is **`N/A(circle)`** / "does not
> literally apply" / "the covered-strip transfer to the circle domain is not written" (§7, §8, the table
> cell), **not** an analyzed "31-bit empty" verdict. The note attributes "empty, the
> fri_deployment_benchmark.md verdict" to the benchmark; that is the benchmark's loose *placeholder*
> headline, which the benchmark's own detail disclaims.
>
> **The deployed-Stwo consequence is weaker than the VERDICT states.** The strip numbers assume the
> deployed HLP code is the conjugation-fixed subcode of `RS[F_{p²}, μ_n, k]` at the same `k`. It is not —
> the circle code is the `F_p`-rational x-line / real-subfield code (a symmetric Laurent / Chebyshev
> code), whose degree↔one-sided-RS dictionary is the unaudited transport the note itself fences in §6.4.
> The 62-bit **list-size bound over `RS[F_{p²}, μ_n, k]` is solid**; its transfer to the *deployed* code
> (and hence the "Goldilocks-class Stwo strip") is `[DERIV]` on an unaudited dictionary, and even the
> *rate* bookkeeping is not pinned.
>
> **Net:** does the 62-bit reading survive? **Yes as arithmetic; no as novelty; conditionally as a Stwo
> deployment statement.** The note should be retitled and rescoped from "the field budget reads 62 bits"
> (a discovery framing) to "the 62-bit circle budget, carried to `γ*` and the Stwo strip" (a
> deployment-corollary + framing note), with the benchmark's `N/A` (not "empty") stated honestly and the
> subcode transport promoted from a §6.4 footnote to the VERDICT.

No finding is FATAL. The height argument is genuinely correct; the corrections are to novelty, attribution,
and the strength of the deployed-code claim.

---

## Findings (severity · exact fix)

### Finding 0 — the crux is SOUND (no double-count). [confirming, not a defect]
Charge route 1a asked whether the `j`/`−j` contributions are the same prime counted twice. They are not.
The full re-derivation is §A below. In one line: `v_p(N) = Σ_{𝔭|p} f(𝔭|p)·v_𝔭(α)`; the circle has
`f=2` and the window hits `⌈w/2⌉` distinct top-level primes, giving `2⌈w/2⌉`; the multiplicative case has
`f=1` and hits `⌈w/2⌉` primes, giving `⌈w/2⌉`. The `−j` zero is absorbed into the residue degree (one
prime, `f=2`), equivalently is a distinct factor `c=−j` in `∏_{c} f_D(ζ^c)` at a fixed `𝔭`; the two
bookkeepings agree exactly at `2⌈w/2⌉`. The archimedean ceiling is frame-free (same `ℚ(ζ_n)`, same `N`).
**The doubling is real.** No fix needed; this is the part that survives.

### Finding 1 — NOVELTY OVERSTATEMENT: the 62-bit budget is already [THM corpus]. **MAJOR**
The note's central formula `γ*_circle = (1+log₂n)/(2 log₂ p²)` is `circle_ecfft_domains.md` §1.3 restated:
that note states "each decimation step contributes `log(p²) = 2 log p`" and "the melting curve threshold
`log₂ q > (·)/γ` reads `2 log₂ p > (·)/γ`" — which *is* the halved `γ*`. The `f=2` height halving
`death ∝ 1/(fγ)` is `incomplete_splitting_delineation.md` §3. So the "62-bit reading" as a height/budget
statement is not discovered here; it is assembled from two existing corpus theorems. The note's §5 and its
tags ([THM corpus] on the closure doubling and `2 log p` step) partially disclose this, but the **title**
("the field budget reads 62 bits") and **VERDICT §0** ("the height side is where the twist pays, and it
pays exactly one octave") present it as a finding.
**Fix:** retitle to a deployment-corollary framing (e.g. "the 62-bit circle budget carried to `γ*`: Stwo's
covered strip"); in §0 state plainly that the `2 log p`/step budget is `circle_ecfft` §1.3 [THM corpus] and
the `1/(fγ)` halving is delineation §3, and scope the new content to (a) the Stwo strip table, (b) the
subcode safe-direction, (c) the height-vs-rank reconciliation.

### Finding 2 — BENCHMARK MISATTRIBUTION: the benchmark said `N/A`, not "31-bit empty." **MAJOR**
VERDICT §0 and §7 pin an "empty (31-bit) verdict" for M31 to `fri_deployment_benchmark.md` and cast the
contribution as flipping it. The benchmark's **considered** position is otherwise: the central-table cell
reads **`N/A(circle) f=2 twisted`** (line 179); the honesty column (line 217) says the multiplicative strip
"does **not literally apply**" and "the covered-strip transfer to the circle domain is not written"; the
fence (§6.5) and followup (§8) say the same. The benchmark *does* have a loose headline (lines 76–77,
§6.2 "EMPTY at ... M31 (31-bit)"), but that is a placeholder it explicitly disclaims — precisely because it
knew the multiplicative `log₂ p = 31` formula does not apply to a domain living in `F_{p²}`. So no analyst
ever held the "31-bit reading" for the circle; it is a strawman constructed to dramatize the flip. The true
situation is: the benchmark left this **`N/A` / unwritten**, and the note fills it — with the value
`circle_ecfft` §1.3 already implied.
**Fix:** replace "empty, the fri_deployment_benchmark.md verdict" with "the benchmark left this `N/A`
(multiplicative formula does not literally apply); the naive `log₂ p = 31` substitution *would* give
`γ*=0.339` (empty), but no corpus note endorsed it." Change the benchmark-update line (§7) from "the cell
`N/A(circle)` becomes strip …" to reflect that this writes a flagged-open task, not overturns a verdict.

### Finding 3 — DEPLOYED-CODE IDENTIFICATION rests on unaudited transport; VERDICT exceeds the §6.4 fence. **MAJOR**
The Stwo strip claim needs the deployed HLP code `⊆ RS[F_{p²}, μ_n, k]` (so its list `⊆` the `F_{p²}` list,
so the 62-bit list bound is a safe upper bound). But `circle_ecfft_domains.md` §1.1/`fri_deployment_benchmark.md`
line 115 record that the deployed code is **`F_p`-rational, evaluations pushed to the x-line / real
subfield** — i.e. the conjugation-*symmetric* Chebyshev/Laurent code `span{T_j(x)} ↔ span{z^j + z^{−j}}`.
That is **not** a subset of the one-sided `RS[F_{p²}, μ_n, k]` at the same `k`: a symmetric Laurent
polynomial of degree `<k` occupies `{z^0..z^{k−1}} ∪ {z^{n−k+1}..z^{n−1}}`, i.e. it lives in a *two-sided*
RS code of one-sided dimension `≈2k`, not `k`. So the subcode inclusion — and with it the **rate** `ρ`
that sets the strip endpoints — is exactly the "HLP AG-code ↔ power-sum-fibre dictionary" the note fences
as **not performed** (§6.4) and `circle_ecfft` lists as open (gap v). The 62-bit **list-size bound over
`RS[F_{p²}, μ_n, k]` is solid**; its transfer to the *deployed* code and the specific `(0.169, 0.207)`
numbers are `[DERIV]` on an unaudited degree/rate dictionary.
**Fix:** promote the §6.4 caveat into VERDICT §0 and §7: state that the deployed-code result is a *fenced
upper bound conditional on the x-line↔RS degree/rate dictionary*, not established at the stated `(ρ, k)`;
and qualify "Goldilocks-class" as "Goldilocks-*budget*, deployed-transfer-conditional" (Goldilocks' strip is
[THM] directly on its `RS[F_p, μ_n, k]`; the circle's is a transport-conditional upper bound — different
epistemic status).

### Finding 4 — Experiment B's "ratio 2.00" is a tautology, not a measurement. **MINOR**
`expB` computes `die_mult = med/w`, `die_circ = med/(2w)`, `ratio = die_mult/die_circ`. This is
`(med/w)/(med/2w) = 2` **identically**, independent of any data — the only empirical input is
`med log₂|R'|` (archimedean, shared by both) and the *assumed* `|Ū|_circle = 2w`. So B corroborates nothing
beyond A0's closure count; "ratio exactly 2.00 [MEASURED, deterministic]" (§4B, ledger) presents an
algebraic identity as evidence.
**Fix:** relabel B as a *consistency identity* ("given `|Ū|_circle = 2w` from A0, the death exponent halves
by construction"), not a measurement; let A0 (frame-free) + §A (theory) carry the doubling.

### Finding 5 — Experiment A confounds prime with domain; the char-0 NORM doubling is measured at one cell. **MINOR**
`expA` runs mult at `p=17/97` and circle at `p=31` — different primes *and* different `δ`-populations
(mult `δ`s collide mod 97; circle `δ`s collide mod 31), so the headline "`v_p(N_top)`: 1 vs 2" is a
median over disjoint populations at unequal primes, not a controlled `same-δ` comparison. Worse, three of
four circle cells return "0 (none)"; the char-0 **norm** doubling (`v_p(N_top)=2`, `|Ū|_ff=4`) is directly
exhibited at exactly **one** cell, `(n,m,w)=(32,4,2)`. The effect is nonetheless real (A0's frame-free
closure and the §A ideal-norm derivation are prime-independent), so this is a presentation weakness, not a
wrong result.
**Fix:** add a matched-`δ` column — take one block-free `δ`, compute `v_p(Res(Φ_n, f_D))` at a mult prime
`≡1` and a circle prime `≡−1 (mod n)`, and show the ratio ~2 on the *same* `δ`; or state explicitly that A0
+ §A (not A) is the load-bearing evidence and A is illustrative.

### Finding 6 — the soundness fold-line transfer is not merely "open," it is resolved-NEGATIVE. **MINOR**
§6.1 / the ledger call the list→proximity-gap fold-line transfer "OPEN, inherited." Since then
`descent_e2_dial_attempt.md` (cited in the benchmark §8, dated 2026-07-23) **resolved it negative**: the
`e₂`-dial is not turnable (low-degree/low-weight duality), so the fold sector is *irreducibly* gated on
arithmetic self-averaging "with no FRI-native shortcut." The circle inherits this, so its soundness
conversion is not "pending an open lemma" but "known to have no FRI-specific discharge."
**Fix:** update §6.1 and §9(2) to cite the negative resolution; the honest status is "soundness conversion
gated on self-averaging, and the FRI-native route is closed (`descent_e2_dial_attempt.md`)."

---

## §A. Re-derivation log — the crux (route 1a) in full

**Objects.** `n = 2^v`; `δ = 1_M − 1_{M'} ∈ {−1,0,1}^n` a block-free collision difference;
`f_D(X) = Σ_i δ_i X^i`; `ζ = ζ_n`; `N := Res(Φ_n, f_D) = N_{ℚ(ζ_n)/ℚ}(f_D(ζ)) = ∏_{c∈(ℤ/n)^×} f_D(ζ^c) ∈ ℤ`.
`p` prime, `p∤n`, so `p` is **unramified** in `ℤ[ζ_n]` (`e=1`); `f := ord_n(p)` is the residue degree;
there are `g = φ(n)/f` primes `𝔭|p`, each with residue field `F_{p^f}`. A collision forces the syndrome
zeros `f̄_D(ω^j) = 0` (`ω` = image of `ζ` in the residue field) for `j = 1..w`.

**The one identity that governs everything (from `audit_norm_per_rung_PROMOTED.md` §1, restated
frame-neutrally).** For `α = f_D(ζ)`,
```
    v_p(N) = v_p( N_{ℚ(ζ_n)/ℚ}(α) ) = Σ_{𝔭|p} f(𝔭|p) · v_𝔭(α) ,
```
because the ideal norm sends `𝔭 ↦ p^{f(𝔭|p)}`. This is the *only* place `p`'s splitting type enters; the
archimedean size of `N` does not see it.

**Multiplicative baseline (`n|p−1`, `f=1`).** `g = φ(n)` primes, each `F_p`. Frobenius `ω↦ω^p=ω` is trivial,
so the forced-zero set is `Ū = {1..w}` with no enlargement. A prime `𝔭_c ↔ ω^c` (`c∈(ℤ/n)^×`) has
`v_{𝔭_c}(α) ≥ 1 ⟺ f̄_D(ω^c)=0`. The window's *units* are the odd `j∈{1..w}` (for a 2-power `n`), count
`⌈w/2⌉`, each a distinct prime. Hence
```
    v_p(N) = Σ_𝔭 1·v_𝔭(α) ≥ ⌈w/2⌉ .            (matches audit §1: v_p(N) ≥ ⌈w/2⌉)
```

**Circle (`n|p+1`, `f=2`).** `p ≡ −1 (mod n)` ⟹ `f = ord_n(p) = 2`; `g = φ(n)/2` primes, each `F_{p²}`.
Frobenius is `ω ↦ ω^p = ω^{−1}` (= complex conjugation = the circle antipode), so each prime `𝔭` corresponds
to a size-2 orbit `{ω^c, ω^{−c}}`. Two equivalent counts:

- *Ideal-norm view.* `v_{𝔭}(α) ≥ 1 ⟺ f̄_D(ω^c) = 0` in `F_{p²}`. The window's odd `j∈{1..w}` give
  `⌈w/2⌉` orbits `{j,−j}`, i.e. `⌈w/2⌉` **distinct** top-level primes (distinct because `j' ≢ ±j` for
  distinct odd `j,j' < n/2`). Each contributes `f·v_𝔭 = 2·1`:
  ```
      v_p(N) = Σ_𝔭 2·v_𝔭(α) ≥ 2·⌈w/2⌉ .
  ```
- *Fixed-`𝔭` product view (the note's §2.2).* Since `N∈ℚ` and `e=1`, `v_p(N) = v_𝔭(N)` at any single
  `𝔭|p`, and `v_𝔭(N) = Σ_{c∈(ℤ/n)^×} v_𝔭(f_D(ζ^c))`. At a fixed `𝔭`, `f_D(ζ^c) ≡ 0 (𝔭) ⟺ f̄_D(ω^c)=0`,
  which holds for `c ∈ Ū∩(ℤ/n)^× = {±j : j odd ≤ w}`, of size `2⌈w/2⌉` (both `+j` and `−j`). Hence
  `v_𝔭(N) ≥ 2⌈w/2⌉`.

**The two views agree exactly (`2⌈w/2⌉`), and this settles the double-count question.** The `−j` zero is
**not** the same prime counted twice: in the ideal-norm view it is absorbed into the residue degree `f=2`
of a *single* prime (`N(𝔭)=p²`); in the fixed-`𝔭` view it is a genuinely distinct factor `c=−j` in the
product `∏_c f_D(ζ^c)` — the product does not know the factors are conjugate and multiplies both. Both are
the *same* factor 2 (`= f`). It is neither a double-count nor a coincidence: it is the residue degree, the
identical mechanism `incomplete_splitting_delineation.md` §3 books as "`v_p` jumps cost `f` at a time,"
here at the maximal `f=2` closure `|Ū| = 2w` (because `−1` has order 2 modulo every `2^s`, so *every*
window frequency gets a distinct Frobenius partner — the `p ≡ 3 mod 4` case of delineation §2, which is why
the circle reaches the full `2w`, above the generic-`f=2` band `(2/3)wf`).

**The archimedean side does NOT move (route 1b).** `N = Res(Φ_n, f_D)` depends only on `(δ, n)`: it is the
same rational integer for the circle and the multiplicative case, computed over the same field `ℚ(ζ_n)`
(degree `φ(n)=n/2`). The bound `|N| ≤ (2k)^{n/4}` (audit §1: `Σ_{c}|f_D(ζ^c)|² ≤ n k`, AM–GM over the
`n/2` conjugates) is purely about the complex sizes of `f_D` at roots of unity — no `p`, no residue field.
So the number field does **not** double; only `v_p(N)` does. Charge route 1b (does the degree double and
cancel the gain?) — **no**.

**The threshold.** A nonzero `N` with `p^{v_p(N)} | N` and `|N| ≤ (2k)^{n/4}` forces
`v_p(N)·log₂p ≤ (n/4)log₂(2k)`. With `v_p(N) ≈ w` (circle) vs `w/2` (mult) and `log₂(2k) ≈ 1+log₂n`:
```
    circle:  w·log₂p     ≤ (n/4)log₂(2k)  ⟹  γ*_circle = (1+log₂n)/(4 log₂p) = (1+log₂n)/(2 log₂ p²)
    mult:   (w/2)·log₂p  ≤ (n/4)log₂(2k)  ⟹  γ*_mult   = (1+log₂n)/(2 log₂p) .
```
`γ*_circle = γ*_mult/2`, the "62-bit reading." **This is arithmetically correct** — and it is exactly
`circle_ecfft_domains.md` §1.3 ("`2 log p` per step; melting threshold reads `2 log₂ p > (·)/γ`") carried to
the strip table. **No 124-bit slip:** the note identifies Frame A's `q=p²` with Frame B's `v_p`-doubling as
the *same* factor 2 (§2.3 "both frames give 62 bits"), which is the correct reconciliation — the factor
appears once. Credit.

**Conclusion of §A.** The height doubling is sound; the archimedean ceiling is invariant; the 62-bit
budget for `RS[F_{p²}, μ_n, k]` is correct and is a re-derivation of established corpus theorems, not a new
result. The refutation therefore lands on Findings 1–3 (novelty, attribution, deployed-code transport),
not on the arithmetic.

---

## §B. Route-by-route disposition

| route | target | verdict |
|---|---|---|
| **1a** height crux (double-count?) | `v_p(N)` doubling | **SOUND** — `2⌈w/2⌉` two ways; `−j` = residue degree `f=2`, not a double-count (§A). |
| **1b** archimedean ceiling | does the field degree double? | **SOUND** — same `ℚ(ζ_n)`, same `N`, ceiling invariant; only `v_p` moves (§A). |
| **2** measurement rigging | closure 2.00 / `v_p` / death 2.00 | **PARTLY REFUTED** — A0 (frame-free) is clean; **B is a tautology** (F4); **A confounds prime with domain, char-0 norm doubling at one cell** (F5). Effect real, presentation weak. |
| **3** consistency w/ prior notes | "completes not contradicts" | **REFRAME** — the matched-code/matched-`W` reconciliation (Exp C) is **sound** and reproduces `circle_domain_frobenius.md` §4 exactly (no contradiction). BUT the 62-bit budget is **already** `circle_ecfft` §1.3 + delineation §3 (F1); the benchmark said **`N/A`, not "31-bit empty"** (F2). Novelty shrinks to the strip table + subcode + framing. |
| **4** deployment overclaim | Stwo deployable at `δ*`? | **ADEQUATELY FENCED, but** — the note correctly restricts to a **list-size** strip, soundness conditional (§6.1, §9). Two gaps: the fold-line transfer is resolved-**negative** not "open" (F6); the deployed-code identification is an **unaudited x-line↔RS transport** (F3), so the Stwo numbers are conditional on more than the note's VERDICT admits. The list-size strip attaches to the abstract `F_{p²}` code / G4 fold fibres; its attachment to the deployed HLP code is the fenced-but-load-bearing transport. |

---

## §C. What is SOUND and should be kept (fairness ledger)

- The **height-vs-rank reconciliation** is the note's genuine and valuable contribution: it correctly
  explains why `circle_domain_frobenius.md`'s "the conjugate buys nothing" (rank: the `−j` constraint is
  free for rational `δ`) and the `2 log p` budget (height: the `−j` is a distinct factor of `N`) are both
  true and about different objects. This is a real clarification and passes the pun guard (§8).
- The **matched-code vs matched-`W`** distinction (Exp C) is correct and genuinely resolves the apparent
  tension with `circle_domain_frobenius.md` §4's "`Λ₀` squared / circle worse": that is a matched-`F_p`-
  codimension artifact; at matched code `Λ₀` is field-free and equal. Reproduces the `11.7×/184×/46704×`
  table exactly.
- **No 124-bit double-count** (§2.3) — the one trap avoided.
- The **fences** in §6.1, §6.2 (`A=A^{−1}` stratum), §6.3 (constant-factor not asymptotic), §9 are honest
  and mostly correct; §6.3 agrees with delineation §4's "constant `f` dies at F1."

## §D. One-line recommendation

Keep the arithmetic and the height-vs-rank framing; **retitle** away from "the field budget reads 62 bits"
to a deployment-corollary; state that the 62-bit budget is `circle_ecfft` §1.3 [THM corpus] and the
benchmark left M31-circle **`N/A`** (not "31-bit empty"); and **move the x-line↔RS transport caveat (F3)
into the VERDICT**, qualifying the Stwo strip as budget-Goldilocks-class but deployed-transfer-conditional.
With those four corrections the note is a sound, honestly-scoped deployment note. Without them its headline
overclaims novelty and misattributes a strawman baseline.
