# Dimension above: where `f` can govern magic (reopening after the `f≡1` fence)

*2026-07-24. User: the refuted `f=1` is interesting — maybe we need to think dimension
above. Companion: `f_vs_transversal_T_probe.md` (closed the vacuous on-domain question);
`incomplete_splitting_delineation.md` (the real `f`-axis); `circle_ecfft_domains.md`
(twisted crystal at `f=2`); `polarization_processing.md` §3 (extension = birefringence).*

## 0. What the user is pointing at

The previous OPEN asked whether `f = ord_n(p)` governs transversal non-Clifford
availability on CSS codes over **`μ_n ⊂ F_p^×`**. That model forces `n | p−1`, hence
`f ≡ 1` — so `f` cannot vary. The fence was correct **and** diagnostic: it means the
interesting question lives one alphabet dimension up, where the corpus already has an
`f`-axis.

## 1. The three "above" objects (already named)

| object | ambient | residue degree | status in corpus |
|---|---|---|---|
| **Prize multiplicative** | `μ_n ⊂ F_p^×`, `n\|p−1` | `f=1` | deployed STARK domain; magic measured YES at hydrogen; no `f` lever |
| **Incomplete splitting** | `μ_n ⊂ F_{p^f}^×`, `n\|p^f−1` | `f=ord_n(p)≥2` | delineation THM: Frobenius closes defining sets; `|Ū|~f·w`; prize is hard *because* `f=1` |
| **Circle / twisted** | `μ_n ⊂ F_{p²}^×` with `n\|p+1`, read `F_p`-rational | `f=2` (over `F_p`); `f=1` over `F_{p²}` | twisted crystal; Kyber-class incomplete NTT; birefringence reading |

So "dimension above" = **evaluate (or store syndromes) in `F_{p^f}`**, not in `F_p`.
That is exactly where Frobenius orbits have length `f`, McEliece/Stickelberger data
become nontrivial, and the Camps-Moreno Minkowski-sum CSS-T criteria can see orbit
structure.

## 2. The reopened question (precise)

Not: "does `f` govern magic on prime-field `μ_n`?" — vacuous.

But:

> **Q↑.** Fix a *specified* construction of CSS / triorthogonal codes whose coordinates
> live in `F_{p^f}` (or as an `F_p`-rational image of an `F_{p^f}` evaluation), with
> evaluation domain `μ_n ⊂ F_{p^f}^×`. As `f` varies (same `n`, different `p`, or same
> `p`, different embedding degree), do the Schur-product / Minkowski-sum / Krishna–Tillich
> cubic conditions track Frobenius-orbit closure size — i.e. the same `|Ū(f)|` that
> governs list-decoding delineation?

Subcases worth separating:

1. **Extension-qudit RS** — physical alphabet `F_{p^f}`; full perfect-tensor / MDS side.
2. **Subfield-subcode** — evaluate over `F_{p^f}`, take `F_p`-trace or rational
   restriction (circle Frame B); magic on the *deployed* alphabet.
3. **Circle at `f=2`** — the corpus's cleanest nontrivial residue degree; ask whether
   the twisted crystal admits transversal `U_{1,3}` (or CSS-T after rationalization)
   differently from the `f=1` multiplicative prize.

## 3. Why this is not a pun

Delineation already proves: **the same arithmetic invariant `f` multiplies the
effective defining-set size**. Magic criteria (Camps-Moreno: `0 ∉ I₁+I₁+I₂`;
Krishna–Tillich: star-product inclusions) are also statements about **which exponents
appear in defining sets / Schur powers**. So asking whether Frobenius enlargement of
those sets helps or kills the magic inclusion is a *same-toolkit* question — the
rhyme that `heterogeneous_holographic_vs_our_crystals.md` §3 named — now asked where
the toolkit can fire.

Pun-guard still applies: `μ_{d₀}` cosets ≠ p-Frobenius cyclotomic cosets; list-gain ≠
gate availability until a theorem connects them.

## 4. Immediate experimental atoms

- Hydrogen stays the `f=1` control: `(n,p)=(8,17)`, magic YES.
- Extension atom: `(n,p,f)=(16,3,4)` over `F_{81}` — the delineation note's verified
  closure example; ask Krishna–Tillich-style power sums in `F_{81}`.
- Circle atom: `n | p+1`, `f=2` — e.g. small Mersenne-like or any `p≡−1 (mod n)`.

## 5. Disposition

- Keep `f_vs_transversal_T_probe.md` closed for the vacuous model.
- **Probe landed (`magic_above_f_probe.md`, 2026-07-24):** algebraic monomial
  triorthogonality PASSES at `f=1` (hydrogen), `f=2` (circle `(8,7)`/`F_49`), and
  `f=4` (`(16,3)`/`F_81`); no correlation with `f` or `|Ū|`. Exponent sums mod `n`
  decide the check. So going dimension-above was the right *place* to ask, and the
  answer is still: **`f` does not govern magic** — defining-set / Schur structure does.
  (Krishna–Tillich gate theorem remains prime-dimensional; extension results are
  algebraic witnesses, not automatic FT theorems.)
- Residual sequel: specified cyclic/subfield CSS-T families where Minkowski/Schur
  constraints vary with Frobenius closure — ask about defining sets, not “does `f`
  govern.”
