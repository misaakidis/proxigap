# THE PRIZE — ROUND 297 (analytic): the S2 specification — the rung-1 classification reduced to **two named lemmas and one residual**, each stated with quantifiers and constants: **Lemma D (chirality balance, tolerance `\frac{m-2}{n} ≈ 48.8\%`)**, **Lemma X (no mega-fibres: every non-dihedral point of the `σ`-plane has `Ψ`-fibre `≤ \binom{n}{m-2}/n^6` — a demand sitting `≈ 80` bits above every known structure)**, and **the mixture residual** — can a `Λ` blend the phase and eval sectors to overshoot the absolute cap? — with the two facts that frame it proved this round: **both extremal families are link-stable** (the link of `\mathrm{ev}_ζ` at any pair is `(ζ{-}y)(ζ{-}y')\,\mathrm{ev}_ζ` — the *same* evaluation; the phase's link is phase, R294), so **the mixture question is scale-invariant down the triangular tower and its base floors are R275's exhaustive verifications**; plus the two-condition engine one floor down: **`P'_2` is controlled by a Wronskian determinant condition** (the double determination is consistent only on `\det\begin{psmallmatrix}u(P_A)&u(zP_A)\\ v(P_A)&v(zP_A)\end{psmallmatrix} = 0` — R204's fold Wronskian, rediscovered as the rung-2 floor of the triangle)

**2026-08-18.** Analytic. The assembly round: state exactly what remains of S2, prove what the
assembly needs, and name what it does not yet close.

---

## 1. The two lemmas, stated precisely

Fix `Λ ≠ 0` on `V_m`, `n = 2^v`, `m` odd, `\gcd(m,n) = \gcd(m-2,n) = 1`. `Ψ = Ψ_Λ : B \mapsto (α{:}β{:}γ)`,
`F_s := |Ψ^{-1}(s)|`.

> **Lemma D (chirality balance).** For the inversion-line sector `\{β = 0\}`, with `S, N` the fibre
> masses over square and nonsquare centres `c(B) = -γ/α`:
> `\;\dfrac{N-S}{N+S} \;≤\; \dfrac{m-2}{n} \;+\; \varepsilon_D`, with `\varepsilon_D` absorbing the
> root-in-`B` bookkeeping (291-B's half-correction) and any seam error. *(293-A showed this
> tolerance suffices; 292-A showed full loading forces the phase family, where the balance is exact
> by equidistribution of `\prod B`.)*
>
> **Lemma X (no mega-fibres).** For every `s ∈ ℙ^2` **not** on the dihedral list
> (`(0{:}1{:}0)`, `(1{:}0{:}{-}ζ)`, and the Veronese conic of degenerate points):
> `\;F_s ≤ \binom{n}{m-2}\big/n^6.`
>
> *Calibration:* the accident points number `≤ n^4` and carry `κ ≤ n` each, so under X their total
> `κ`-mass is `≤ \binom{n}{m-2}/n` — one full bit below the cap's scale: absorbed. And the demand is
> **soft**: known structured fibres (crystal-type two-pinned families) are `2^{123}`-grade against a
> threshold of `\binom{256}{125}/2^{48} ≈ 2^{203.5}` — **eighty bits of headroom**. X is implied by
> any rung-2 classification at level `m-2` with 80 bits to spare (`J(m{-}2,2)` in its softest form).

## 2. The assembly, proved modulo D, X, and the mixture residual

> **Theorem 297-A (conditional).** Assume D and X, and assume the sector decomposition is *exclusive*
> (each `B` weighted by the sector of `Ψ(B)`). Then
> `\sum_B κ^*(B) ≤ \binom{n}{m-2}\frac{(n-m+2)(n-m+1)}{n}\,(1+o(1))`, i.e. **279-B′ holds up to the
> stated error**, hence (288-B) the rung-1 codeword classification.
>
> *Proof shape (each step previously established):* the Veronese/eval sector dodges at exactly the
> uniform rate (296 §2) — saturates but never exceeds; the dihedral-inversion sector is paid by the
> parity–chirality mechanism under D (296 §2, 293-A), with the both-roots-in-`B` residue thinner by
> `\frac mn` and absorbed into the dodgers' `2\times` change; the half-turn point is empty at odd
> `|B|` (parity, 296); accident points are crushed by X; the diffuse remainder is constant-grade
> (295 §3). ∎ *(modulo the exclusivity assumption — see §3.)*

## 3. The honest residual: mixtures

The assembly assumes sectors don't conspire. The remaining gap in S2's **logic** (as opposed to its
arithmetic) is:

> **The mixture residual.** Can a single `Λ` distribute `Ψ`-mass across the phase point *and* an
> eval structure so that the two near-saturating sectors **sum** past the absolute cap
> `m\binom nm/n`? Full loading of either sector is rigid (292-A; the eval case symmetrically); what
> is unproved is that the cap is *concave* under blending.

Two facts, proved this round, that frame it:

- **Both extremal families are link-stable.** The phase family's links are phase (R294). And for
  `Λ = \mathrm{ev}_ζ`: `Λ_{y,y'}(f) = \mathrm{ev}_ζ\big((z-y)(z-y')f\big) = (ζ-y)(ζ-y')\,\mathrm{ev}_ζ(f)` —
  **the link of an evaluation is the same evaluation**, rescaled. So a blended `Λ`'s links carry the
  *same blend* to level `m-2`: **the mixture question is scale-invariant down the triangular
  tower**, and its base floors are exactly R275's exhaustively verified instances (`n-k = 4`: every
  word, every rung, seven primes — where no mixture beat the extremals).
- **The rung-2 floor has its own engine.** By 290-A at rung 2, `m|Z_2| = P'_2 + (n{-}m{+}1)|Z_3|`,
  and the double determination is consistent only when two affine forms are proportional:
  > `P'_2 \;≤\; \#\Big\{A : \det\begin{pmatrix}u(P_A) & u(zP_A)\\ v(P_A) & v(zP_A)\end{pmatrix} = 0\Big\}`
  — a **Wronskian determinant condition**, one *quadratic* condition at level `m-1`. This is R204's
  fold Wronskian (the merging constraint), rediscovered as the natural floor-2 engine of the
  triangle: rung 1 runs on affine determination, rung 2 on Wronskian proportionality, each floor one
  degree more determinantal.

So the proposed closure of the mixture residual, in one line: *link-stability transports any
overshoot down the tower unchanged; the base floors are measured overshoot-free; what is needed is
that the transport loses less than the overshoot* — a quantitative descent statement whose crude
form (294-A, 2 bits/step) is too lossy and whose exact form is the normalised, per-link version of
294-A. Named: **Lemma M (normalised descent)**, the last unnamed piece of S2.

## 4. S2, final ledger

```
proved      identities (290-A, 292-0, 296-0); rigidity at full loading (292-A); confinement
            (292-B); census (295-A); avoidance form + parity-chirality payment (296);
            link-stability of BOTH extremals (this round); the Wronskian floor (this round);
            equality cases exact (291-B, 295); base floors exhaustive (R275)
named open  Lemma D  - chirality balance to 48.8% tolerance   [soft; seam-flavoured]
            Lemma X  - no mega-fibres, 80 bits of headroom    [soft form of J(m-2,2)]
            Lemma M  - normalised descent (mixtures)          [new name; the real logic gap]
seam        the sporadic escapes inside D and X               [the campaign's one wall]
```

Three lemmas, two of them soft, one structural — and every one of them lives at level `m-2` or in
the descent itself, exactly as the triangular tower predicted.

## Fences

Lemma D and X are *statements*, calibrated but unproven; `\varepsilon_D` is deliberately left as a
named error absorbing 291-B's correction and the seam terms — an exact `\varepsilon_D`-free form
would require the root-membership joint distribution, which is written nowhere yet. 297-A is
conditional **and** carries the exclusivity assumption; §3 is explicit that removing it is Lemma M,
not bookkeeping. The eval link-stability is a two-line displayed computation; "the mixture question
is scale-invariant" is exact for pure blends of link-stable families and heuristic for general `Λ`
(a general `Λ` is not a blend; the statement is about where its `Ψ`-mass sits, and links transport
mass with weights `(ζ-y)(ζ-y')` — nonvanishing, but not norm-preserving: the transport is faithful
in support, not yet in measure — this is precisely why Lemma M is open). The Wronskian bound on
`P'_2` uses consistency-of-two-affine-equations and is displayed; `u, v` are the two Hankel window
functionals. The 80-bit headroom compares the largest *known* structured fibre to the threshold; X
could still fail at an unknown structure — that is what proving it means. No computation was run.

**The prize is not proved.** But S2 is now a specification: three lemmas with stated constants —
two soft, one structural — a conditional assembly theorem, and a tower whose every floor runs on a
determinant one degree deeper than the last, standing on floors that were measured before they were
named.
