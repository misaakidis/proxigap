# THE PRIZE — ROUND 384 (analytic; the program executed one step): **fitting monotonicity proved in its correct (restricted) form — with the guard that shows why the naive form is false; the rung-1 dictionary proved: every rung-1 functional is the pairing of the word's out-of-band spectrum with the complement's elementary vector; the pigeonhole floor: every answer-rung window carries at least two full pairs; and the two-class architecture quantified at the split `q_0 = 40` — structured windows (`≥ 40` full pairs) are surgery-compressed onto the ternary transversal ledger, unstructured windows (`< 40`) number `2^{248.8}` raw and need only `2^{-122.8}` flatness of one subset-sum against a flat value of `2^{-255}`: the tilted-Halász target has `132` bits of slack** — **(384-A, fitting monotonicity, proved + guarded)** if a functional factors through merges, its census on any subfamily is bounded by the leaf-level collision count on that subfamily: *if the crystal fits the configuration at the leaves, it fits every coarsening* — with the necessary guard: the rung-`2` problem is **not** a coarsening of the *same line's* rung-`1` problem (rung `1` overflows by design — that is T2), it is a rung-`1` problem of a **modified word restricted to a vanishing locus**, so what must be proved at rung `1` is the *restricted, uniform* statement — exactly the intersection bookkeeping the user named; **(384-B, the rung-1 dictionary, proved)** for every word `w` (any function on `μ_n`, extended to degree `< n`), the rung-1 syndrome is `\;Λ_w(S) = \sum_{r ≥ 0} (-1)^r\, w_{s-1+r}\; e_r(T)`, `T = S^c` — **a fixed linear form in the complement's elementary vector whose coefficients are the word's out-of-band spectrum**: proximity gap/CA at rung `1`, for all lines, is a statement about ratios of two such forms, and the paper's uncertainty reading becomes literal (in-band spectrum = the code, out-of-band spectrum = the certificate's coefficients); **(384-C, the floor, proved)** every window of size `s` has at least `s - n/2` full level-1 pairs — at the answer rung, **at least `2`**: no window is fully rigid; **(384-D, the split, quantified)** at `s = 130`: windows with `≥ 40` full pairs are moved by pair-relocation surgeries into orbits whose transversal ledger (for the dyadic pencil) is the proved ternary count `2^{100.4} ≤ 2^{126}`; windows with `< 40` full pairs number at most `2^{248.8}` **before** the family condition, so membership (`p_1(S) ≡ 0` at the named prime) needs only max-fibre flatness `\;\max_v \#\{S \text{ scattered} : p_1(S) = v\}/\#\{S \text{ scattered}\} ≤ 2^{-122.8}\;` to leave `≤ 2^{126}` rigid family members — **`132` bits above perfectly flat**: the tilted-Halász target, stated with its constants for the first time

**2026-08-19.** Analytic; the only computation is the split-point arithmetic. Executes 383-D's
program one step per the user's directive: monotonicity carried, S2 path not taken, compression
+ Halász wired with explicit constants. Sources: 383, 382, 375-B, the paper §§10, 14,
`cover_note.md` (the tilted-Halász instrument).

---

## 1. 384-A — fitting monotonicity [proved, with the guard that shapes the program]

> **Theorem (fitting propagates).** Let `Φ = ψ ∘ μ_h ∘ ⋯ ∘ μ_1` factor through merges and let
> `𝒢` be any subfamily of windows. Then
> `\;\#Φ(𝒢) ≤ \#\{\text{leaf-level collision classes meeting } 𝒢\}`: a census that fits at the
> leaves fits after every fold. ∎ *(383-A applied to a subfamily.)*

**The guard.** The naive reading — "prove the allowance at rung 1 and push forward" — is false,
and provably: the rung-1 census of the monomial line is `2^{201.87} > 2^{127}` (that overflow
*is* the attack half, 372). The theorem is saved by the restriction: the answer-rung problem is
the rung-1 problem of a **modified word** on the **vanishing locus** of the other coordinate
(383-D), and on that locus the leaf-level collision classes are far coarser (the members carry
more neutral units). So the correct target — the one the rest of this round works at — is:

> ### **(rung-1 uniform restricted lemma)** for every pair of rung-1 forms `(L_0; L)`: the number of leaf-level collision classes of `L` on `\{L_0 = 0\}` is `≤ 2^{126}`.

## 2. 384-B — the rung-1 dictionary [proved]

By the interpolant lemma and the complement identity (paper §10):
`[x^{s-1}](x^m \bmod V_S) = h_{m-s+1}(S)` and `h_r(S) = (-1)^r e_r(T)`, so for any word `w`
with coefficients `(w_m)_{m<n}`:

> `\;Λ_w(S) \;=\; \sum_{r ≥ 0}\,(-1)^r\, w_{s-1+r}\, e_r(T),\qquad T = S^c.`

**Every rung-1 functional is a fixed linear form in `e(T)`, with coefficient vector the word's
out-of-band spectrum.** Consequences: (i) proximity gap/CA at rung 1 for all lines = images of
ratios `L_1/L_2` of two such forms — the whole universal question in one normalized shape;
(ii) monomial words are the forms of singleton support (the proved cases); (iii) the
uncertainty reading is now literal — the code is the in-band spectrum, and the certificate
pairs the *out-of-band* spectrum against the complement's configuration.

## 3. 384-C — the pigeonhole floor [proved]

`s = 2q + (\#\text{singletons})` and singletons occupy distinct pairs, so
`q ≥ s - n/2`: **every** window of size `130` contains at least `2` full level-1 pairs. No
window is entirely rigid; rigidity is a matter of degree, which the split below quantifies.

## 4. 384-D — the two-class architecture, with constants

Split the answer-rung windows (`s = 130`, `P = 128` pairs) at `q_0 = 40` full pairs:

**Structured class (`q ≥ 40`).** Pair-relocation surgeries (382-B) move each window in an
orbit of size `≥ \binom{\text{free slots}}{40} ≫ 2^{126}`… more precisely the orbit transversal
forgets pair placement entirely; for the dyadic pencil the transversal ledger is the ternary
count — `2^{100.4} ≤ 2^{126}` with `25.6` bits spare (proved, ternary-generic). *For general
forms the structured obligation is the transversal census of the form's neutral lattice — the
head-spectrum analogue of the ternary ledger; open, and named.*

**Unstructured class (`q < 40`).** Counting raw windows:
`\;\max_{q < 40} \binom{128}{q}\binom{128-q}{130-2q}2^{130-2q} = 2^{248.8}.` These windows are
in the family only if they satisfy its condition at the named prime (`p_1(S) ≡ 0`, and the
certificate value fixed adds a second); so the rigid contribution to the census is at most

> `\;2^{248.8} \cdot \delta_{\max},\qquad \delta_{\max} := \max_v \Pr_{S\ \text{scattered}}\bigl[p_1(S) = v\bigr],`

and the target `≤ 2^{126}` needs only `\;\delta_{\max} ≤ 2^{-122.8}\;` — against the perfectly
flat `2^{-255}`, a target with **`132` bits of slack**. This is the tilted-Halász lemma of the
program, now with its constants:

> ### **(the Halász target)** for `130`-subsets of `μ_{256}` with fewer than `40` full antipodal pairs, the subset sum `p_1(S) ∈ 𝔽_p` has max-fibre probability `≤ 2^{-122.8}`. *(Scattered windows have `≥ 50` free singleton directions; each contributes an independent-flavour `± t` increment; the corpus's tilted Littlewood–Offord/Halász theorem — built for the fixed-`w` interior regime — is the instrument to adapt. Slack budget: `132` bits.)*

**Assembly.** `\#\text{bad }γ ≤ \underbrace{2^{100.4}}_{\text{transversals}} +
\underbrace{2^{248.8}\,\delta_{\max}}_{\text{rigid}} ≤ 2^{127}` once the Halász target holds —
for the dyadic pencil, unconditionally-modulo-that-one-lemma. The general-form case
substitutes its transversal census in the first term; the second term's shape is unchanged.

## 5. Status

```
384-A  PROVED + guard: fitting propagates through folds on subfamilies; the naive rung-1
       push-forward is false (rung 1 overflows: that IS T2); the correct target is the
       restricted uniform rung-1 lemma.
384-B  PROVED: rung-1 dictionary -- every rung-1 functional = <out-of-band spectrum, e(T)>;
       pg/CA at rung 1 = images of ratios of two such forms.
384-C  PROVED: every answer-rung window has >= 2 full pairs; rigidity is graded, not binary.
384-D  QUANTIFIED: split at q0 = 40; structured -> ternary transversals (2^100.4, proved for
       the dyadic pencil); unstructured -> 2^248.8 raw, needing delta_max <= 2^-122.8 --
       the tilted-Halasz target, 132 bits above flat.
OPEN   (i) the Halasz target (named, constant-explicit); (ii) the transversal census for
       general forms (the head-spectrum ledger); (iii) uniformity across the modified-word
       family; the w~64 shell and K5 unchanged.
```

## Fences

384-A's theorem is elementary; its content is the guard, which fixes *what* must be proved at
rung 1 (the restricted uniform lemma), not merely *where*. 384-B is exact for every word; it
normalizes the problem, it does not bound it. 384-D's structured term is proved only for the
dyadic pencil (the ternary ledger); for general forms the transversal census is open and is
listed as such. The Halász target is a *stated* lemma with explicit constants and a named
instrument — the `132`-bit slack is the reason to believe it is provable, not a proof. The
split point `40` is chosen for the arithmetic, not optimized; any `q_0` with
`\binom{\cdot}{q_0}`-orbit `≥ 2^{126}` and raw count `≤ 2^{249}` works. No experiments run.

**The prize is not proved.** But the user's direction now has the shape of a proof: fitting
propagates (proved), the base is rung 1 in one normalized form (proved), no window is fully
rigid (proved), and what remains is two counts with names and constants — a transversal ledger
and a `132`-bits-of-slack flatness lemma.
