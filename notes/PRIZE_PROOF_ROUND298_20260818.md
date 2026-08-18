# THE PRIZE — ROUND 298 (analytic): Lemma X collapses — **Theorem 298-A (the chord-line identity, exact): the `Ψ`-load of the whole line `ℓ_{a,b}` is the pair-link, `\;\sum_{s ∈ ℓ_{a,b}} F_s \;=\; L(a,b)\;`** — every `B` whose `σ` has the chord `\{a,b\}` satisfies `Λ(P_{B+a+b}) = 0` and conversely; hence **accident fibres are link mass sitting at non-dihedral points**, and at both extremals that mass is **zero** (the phase and eval families load *only* dihedral points — link-stability, R294/R297), so **accidents are fed exclusively by the mixture regime: Lemma X is not independent — it collapses into Lemma M**, modulo one finite explicit check (does "derived-dihedral" pull back to "dihedral" across the link derivation?); the crude accounting autopsied (the `\binom m2` double-count loss is *virtual* — it is largest exactly where the accident mass vanishes); and the S2 ledger reduces to **`D + M +` verified bases**

**2026-08-18.** Analytic. Attacking Lemma X — which turned out not to survive as a separate lemma.

---

## 1. Theorem 298-A: the chord-line identity

Fix a pair `\{a,b\} ⊂ μ_n` and let `ℓ_{a,b} ⊂ ℙ^2` be the line of involutions having `\{a,b\}` as a
chord (`σ(a) = b`): one linear condition `γ - β(a{+}b) + α\,ab = 0` on `(α{:}β{:}γ)`. For a
`(m{-}2)`-set `B`:

> `Ψ(B) ∈ ℓ_{a,b} \iff Λ\big((z-a)(z-b)P_B\big) = 0 \iff B ∈ \text{link}(a,b)` — the incidence
> condition *is* the link condition (R293 §2). Since the fibres `F_s` partition the line's load:
>
> ### **`\displaystyle \sum_{s ∈ ℓ_{a,b}} F_s \;=\; L(a,b) \;=\; \big|Z_{m-2}(Λ_{a,b})\big|`, exactly.** The fibre masses along a chord line sum to a pair-link — a level-`(m{-}2)` **rung-1** object. Accident fibres (which live on chord lines by definition: `κ ≥ 3` forces a chord) are pieces of link mass sitting at non-dihedral points of the line.

## 2. The collapse: accidents are fed only by mixtures

Where does link mass sit, for the known families?

- **Phase `Λ`**: every `Ψ(B)` is an inversion point (292-A) — **dihedral**. Accident load `= 0`.
- **Eval `Λ = \mathrm{ev}_ζ`**: every `Ψ(B)` is the Veronese point `(1{:}ζ{:}ζ^2)` — **degenerate,
  on the excluded conic**. Accident load `= 0`.
- Both families are **link-stable** (R294, R297): their derived functionals are again phase/eval, so
  the same holds down every floor of the triangle.

> ### **Corollary 298-B.** At both extremals the accident sectors are *empty*: the near-saturating families place all their `Ψ`-mass on the dihedral-or-degenerate locus. Accident mass exists only for `Λ` in the **mixture regime** — heavy line loads not aligned with the classified families. **Lemma X is therefore not an independent input: it is a facet of Lemma M** (normalised descent / no-mixture-overshoot), modulo one finite check:
>
> *(the pullback check)* if a link `L(a,b)` is near-extremal at level `m-2`, its own `Ψ'`-mass sits at *derived*-dihedral points — does that force the upstairs mass on `ℓ_{a,b}` toward *upstairs*-dihedral points? This is a finite, explicit compatibility question between the two `ℙ^2`s across the derivation `Λ \mapsto Λ_{a,b}` — computable in coordinates, owed, and the only thing standing between "X ⊂ M" and "X ≡ M".

## 3. Autopsy of the crude accounting

R297's calibration bounded accident mass by `n^4` points times per-point fibres; the direct
double-count `\sum_{\text{pairs}}L(a,b) = \binom m2|Z_m|` looked fatally lossy (a factor `\binom m2`
over budget). The identity shows the loss is **virtual**: the double count is dominated by the
extremal's own links — and *precisely there* the accident share of each line's load is zero (all of
it sits at dihedral points). The loss occurs only where the quantity vanishes. This is the same
phenomenon as 296's dodgers ("the dangerous configurations pay") one level up: **the heavy lines
are exactly the ones whose load is safely placed.**

## 4. The S2 ledger, reduced again

```
S2  =  Lemma D  (chirality balance, 48.8% tolerance; seam-flavoured at the margins)
     + Lemma M  (normalised descent: mixtures cannot overshoot the absolute cap;
                 link-stability makes it scale-invariant; base floors verified, R275)
     + the pullback check  (finite, explicit, owed)
     [Lemma X: ELIMINATED as independent -- collapsed into M by 298-A/B]
```

Everything else is proved: the identities (290-A, 292-0, 296-0), the rigidity (292-A), the
confinement (292-B), the census (295-A), the avoidance form with the parity–chirality payment
(296), link-stability of both extremals (294, 297), the Wronskian floor (297), the equality cases
(291-B, 295), the chord-line identity (this round), and the exhaustive bases (R275).

> ### S2 in one line, final form: **the phase and eval families cannot be beaten, blended, or dodged — D says the blend of chiralities is bounded, M says the blend of families is bounded, and everything sporadic is one prime's accidents.** Two lemmas and a seam.

## Fences

298-A is a displayed equivalence (`Ψ(B) ∈ ℓ_{a,b} \iff Λ(P_{B+a+b}) = 0`, the incidence line's
equation being exactly the pair's link condition); the partition of the line's load by fibres is
set-theoretic. 298-B's "accident load = 0 at the extremals" is exact for the two pure families as
displayed; for *near*-extremal `Λ` it is the content of M plus the pullback check — the corollary
does not claim it, it locates it. The pullback check is stated as a finite compatibility question
and has **not** been carried out; until it is, the honest statement is "X ⟸ M + pullback", not
"X ≡ M". §3 is an explanation of a bookkeeping phenomenon, not a bound. No computation was run.

**The prize is not proved.** But S2 lost another independent unknown today: the accident lemma was
never separate — accidents live on chord lines, chord lines are links, links at the extremals point
their mass at the classified locus, and only a mixture can feed an accident. Two lemmas and a seam.
