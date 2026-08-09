# Adjudicating the anticoncentration scan: a banked closure has partially expired,
# and "bounds the max" hides two different sums

*My own adjudication of the sonnet literature scan. Both leads verified by me directly, because
the scan flagged one of them as unread.*

## 1. Verification, done first

**Costa, "Anticoncentration of Random Sums in `Z_p`", arXiv:2602.16595 — REAL, and the scan
quoted it accurately.** I fetched the abstract. Verbatim:

> "…if the distributions of the `Y_i` are uniformly bounded by `λ < 1` and `p > 2/λ`, then there
> exists a constant `C_{3,λ} < 1` such that `max_{x ∈ Z_p} P[Y = x] ≤ C_{3,λ}λ`. … By iterating
> this argument, we obtain effective anticoncentration bounds for larger values of `ℓ`, yielding
> nontrivial estimates already in small and moderate regimes **where asymptotic results do not
> apply**."

**Kwan–Sah–Sauermann–Sawhney, arXiv:2208.02874 — the `Z_p` Halász claim is NOT supported at the
abstract level.** The scan could not read the body and said so; I fetched the abstract and it
describes "small-ball probabilities for low-degree polynomials of independent random variables"
with **no finite-field content**. This does not refute the claim — the body may still contain such
a lemma — but the secondary snippet the scan found is uncorroborated and must not be cited.
**Status: unverified, and the one source I could check does not support it.**

## 2. A banked closure has partially expired

`notes/littlewood_offord_sweep_closed.md` closes Littlewood–Offord with two reasons declared
independent and decisive. Verbatim, Reason One:

> "Our `k` is **6**, and it is 6 forever … The inverse theory's hypothesis '`ρ` is large' is not
> even expressible: with `k = 6` there is no asymptotic regime. **The theory is vacuous here, not
> merely inapplicable.**" … "it does not hold over `F_p` anyway".

Costa's paper is precisely a **small-`ℓ`, `F_p`-native, max-bounding** anticoncentration theory —
it exists to cover the regime "where asymptotic results do not apply", and it is dated February
2026, after the closure was written.

> **Reason One of the closure is no longer true as stated.** A small-support `F_p`
> anticoncentration theory now exists. The closure was correct when written and its first reason
> has since expired.

**Reason Two has not expired and it was independently decisive.** It says the bound LO would
deliver, `Exc ≤ 64·A(n/2)`, *is* the trivial `n⁴` bound: "the fold-descent route recovers the
trivial bound and nothing more". That is a statement about the **shape of the resulting estimate**,
not about which anticoncentration tool supplies it, so no new tool repairs it.

**And Costa does not apply as stated even now.** Its hypothesis is that the `Y_i` are
**independent and identically distributed**. In the `k = 6` setting the summands are `ε_i v_i` with
the `v_i` fixed and distinct — independent, but *not* identically distributed. In the `n = 2^20`
setting the summands `d_j ζ^{kj}` are likewise not identically distributed, and `ℓ = 2^20` is the
asymptotic regime the paper explicitly does not target. **The closure survives; one of its two
legs does not.** Recorded so the row is not cited with an expired reason.

## 3. The structural point the scan could not make: there are two sums, not one

`THE_RESIDUE.md` §5's standing defect is that every route reaches the max only via

  `max_z c_z ≤ (Σ_z c_z²)^{1/2}` — **a sum over TARGETS.**

Every Halász-type theorem, including Costa's and the classical one, is proved through Fourier
inversion and Esseen's inequality:

  `max_x P[X = x] = max_x (1/p)|Σ_t φ(t) e(−tx/p)| ≤ (1/p) Σ_t |φ(t)|` — **a sum over FREQUENCIES.**

> **So "bounds the max directly" is true and misleading at the same time.** Anticoncentration
> theory does not eliminate the sum; it **moves the sum from the target side to the dual side**.
> It escapes §5's defect exactly and only because §5's defect is stated over targets.

That is a real distinction and it is the right way to read the scan's central column. But the dual
sum has a name here: `(1/p)Σ_t ∏_j |cos(π t v_j / p)|` **is the circle-method organisation**, with
`t = 0` contributing the annealed count and everything else requiring cancellation — i.e.
requiring equidistribution of `{ζ^{kj}}`. That is the banked hard part, unchanged. The trade is
therefore **defect-for-defect, not defect-for-proof**: §5's ℓ² loss over targets is exchanged for
the ℓ¹ loss over frequencies that the circle-method row already prices.

## 4. Why a single-form theorem cannot be the tool, whatever its quality

Even a perfect bound on `max_x P[σ_k(d) = x]` for one `k` is worth nothing here. For a single form
the fibre has size `≈ |box|/p`, which is astronomically large; the entire content of the prize is
the **joint** fibre over all `q = 4096` forms. If the forms were independent, the joint count would
be `|box|/p^q` — the annealed answer, which is exactly what cannot be proved. **So the difficulty
is precisely the dependence across `k`, and no single-form theorem addresses it.** Every result
the scan located, Costa's included, is single-form. That is the gap, and it is the same gap in
every framing this program has tried.

## 5. Standing

**BIT-GAIN 0.0000.** No theorem is imported and no bound improves.

What the round owns: two literature claims verified at source (one confirmed, one unsupported);
a **banked closure corrected** — Reason One expired, Reason Two intact, so the row stands but must
be cited on its second leg only; and the **targets-versus-frequencies distinction**, which says
what "bounds a max" is actually worth and routes anticoncentration into the already-priced
circle-method row rather than into a new one.

Unrun: reading the body of arXiv:2208.02874 to settle whether a `Z_p^n` vector Halász lemma exists
there. If it does, the question that matters is not whether it bounds a max — it will — but whether
its non-degeneracy hypothesis is satisfiable by a Vandermonde system `{ζ^{kj}}`, and whether any
version is **joint over `q` forms**. On present evidence, no.
