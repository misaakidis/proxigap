# The answer point is a Nyquist rate (2026-12-02)

A short note in the register of harmonic analysis. It restates proved material from PINHOLE_DIRECTION §2a–2b and the
working note `FOLD_KERNEL_HORIZON_20261123.md` §96(l), (o), with one new reading: the step at `a = 2M + 1` is the passage
from critical sampling to undersampling. Tags as in `AGENTS.md`. The prize is not proved.

## Setting

`RS[F, μ_N, k]`, syndrome `s_j = Σ_x w(x) x^j`. A locator `Λ` certifies an error set when the `a` window rows
`(Λ ∗ s)_m = Σ_i Λ_i s_{m+i}`, `m = 0, …, a − 1`, vanish. A **comb locator** at spacing `M` is `Λ(X) = R(X)·Q(X^M)`:
a residual `R` (the pinhole) times a polynomial in `X^M` (a union of cosets of `μ_M`). Put `t_m = Σ_l R_l s_{m+l}`.

## Poisson summation on the window `[P]`

`Q(X^M)` has its coefficients on the multiples of `M`: in coefficient space it is a Dirac comb of spacing `M`. Convolving
`t` with it mixes only indices in one residue class:

> `(Λ ∗ s)_m = Σ_k Q_k · t_{m + Mk}`.

So the `a` rows split into the `M` residue classes mod `M`. Class `r` contains `n_r = #{m < a : m ≡ r (mod M)}` rows, and
each class sees only its own subsequence `t_{r + M·}`. This is aliasing. A comb hears the window one residue class at a time.

## The Nyquist lemma `[P]`

For a pencil `s_u + λ s_v` and a comb pattern `Q`, each class contributes `n_r` linear conditions in `λ` on the
`(q+1)`-vector of `Q`.

1. **Sub-Nyquist, `a ≤ 2M − 1`.** Some residue class contains exactly one row. A line whose filtered sequences
   `t^{(u)}, t^{(v)}` vanish off that row hears one condition per pattern, `ℓ_u·Q + λ ℓ_v·Q = 0`. **Every comb pattern is
   bad**, at the challenge `λ(Q) = −ℓ_u·Q/ℓ_v·Q`. The family is the full binomial `C(N/M − #cosets(R), q)`.
2. **Critical, `a = 2M`.** Every class contains exactly two rows. Each pattern pays one determinant condition. What passes
   for free is a one-parameter class (captures and a fixed-product coset, density about `1/n`). This is the analogue of
   critical sampling, where a one-parameter family of signals shares the same samples.
3. **Undersampled, `a ≥ 2M + 1`.** Some class carries three or more rows. No comb family survives at spacing `M`.

The converse in (1), that a full family *needs* a single heard row, is the shared-index argument of §96(l): `t_{j + Mk}`
depends only on `j + Mk`, so a rank-one window matrix with varying challenge forces every row but one to vanish.

## The answer point `[P]` for the staircase, `[D]` for the reading

The census is largest at the smallest spacing that still carries a family. Coarser combs have fewer coset images. In `a`
the census is a staircase with a step at every `a = 2M + 1`. With `M = 2^{s−1}`:

- at `a = 2^s` the spacing `2^{s−1}` is **critical**, and its one-parameter class still carries a family over `N/2^{s−1}`
  coset images;
- at `a = 2^s + 1` the spacing `2^{s−1}` is **undersampled** and drops out. The binding spacing becomes `2^s`, and that
  family is sub-Nyquist (`a ≤ 2·2^s − 1`).

At the prize, `a* = 8193 = 2^{13} + 1`. The `+1` in `a* = 2^{s*} + 1` is the step from critical sampling to
undersampling at spacing `4096`. The binding spacing `8192` is the Nyquist scale of the window. Which `s*` binds is set by
the field: the census at spacing `2^{s*}`, about `C(128, 63)`, fits under `ε*|F|`, and the one at `2^{s*−1}` does not.

## What this note does and does not do

- It explains the location of the answer point by aliasing alone, with no arithmetic of the prime.
- It does not bound lines that are not combs. That is the birth lemma (round note §313(e)–(f)). It is open, and it lives in
  the pair-free layer, where no comb structure exists at spacing 2.

The prize is not proved.

## Correction `[X]` (2026-12-03)

The reading "the answer point `a* = 2^{s*} + 1` is a Nyquist rate" is retracted. The lemma itself stands: it is
about **full** comb families. Round note §349 gives a partial comb family (fixed product of labels) on a line with a
free pole `α ∉ μ_n`. It survives to `a = 3M − 1`, beyond `2M + 1`, because the product condition and the challenge
each pay one block. At BLS12-381 it attacks rung 12287 at spacing 4096.
