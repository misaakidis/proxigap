# THE PRIZE — ROUND 691 (2026-08-29): **THE CERTIFICATE IS THE CARRY-OUT PARITY** — the cell arithmetic vanishes identically, and safety is a statement about ternary binary addition

**Symbolic round — no computations run.** Redoes R690's assembly with the wrap sign carried, as
that round's diagnosis required.

---

## 1. THE SPLIT `[P]`

With `q = ⌊(a+b+c)/h⌋ ∈ {0,1,2}` the wrap index, `Σ_{s∈C}(E₃)_s = N_C − 2W_C`, where `N_C` counts
triples landing in the class `C` and `W_C` those with `q = 1`. The left side is even (the phase),
so `N_C` is even and

> `λ_C(F) = N_C/2 + W_C  (mod 2)`.

## 2. THE CELL ARITHMETIC IS IDENTICALLY ZERO `[P]`

Each triple-type contributes `0 (mod 4)` to `N_C`:

- **all three in one cell**: `C(n,3) ≡ 0 (mod 4)` for every even `n` — writing `n = 2m`,
  `C(n,3) = 2m(m−1)(2m−1)/3` and `m(m−1)` is even;
- **all in distinct cells**: `n_t n_{t'} n_{t''}`, a product of three evens, divisible by `8`;
- **two in `t`, one in `t' ≠ t`**: contributes `m_t·m_{t'}` to `N_C/2`, and `m_t` is odd **only at
  the anchor** (R690 §1), so it needs `t = t' = t₀`, which the type excludes.

> ### `N_C ≡ 0 (mod 4)` for **every** class, hence `λ_C(F) = W_C (mod 2)`.

R690's failed computation was therefore right about the magnitude and wrong only in omitting the
wrap: the cell arithmetic contributes nothing at all.

## 3. THE WRAP IS A CARRY `[P]`

`h = 2^κ`, so `q = ⌊(a+b+c)/h⌋` is exactly the **carry-out of the `κ`-bit addition `a+b+c`**. No
ordering and no archimedean content enters — the wrap index is a digit of binary addition.

> ### **Safety(3) ⟸ every phase member has some class `C` with an odd number of triples whose binary sum carries out exactly once (into `h + C`).**

Family-free, conductor-free, and stated entirely in binary addition.

## 4. WHY `ε` IS THE WEAK CASE `[P]`

`ε` is the single-class instance (`C` = everything), so it sees only *how many* triples carry out,
never *where the carried sum lands*. The finer classes are exactly the refinement that sees the
position — which is the content the coarsest functional cannot reach (R689 §4, now with the
mechanism identified rather than described).

## 5. THE NATURAL NEXT TOOL `[C]`

`W_C mod 2` is the parity of a count of triples with a prescribed carry pattern. **Kummer's theorem
is the dictionary for exactly that** — the number of carries in adding `a+b` in base `p` is
`v_p\binom{a+b}{a}`, and the three-summand version reads off the multinomial. So the criterion
should be expressible as a statement about `v₂` of multinomials over the configuration — the
program's oldest instrument (Lucas/Kummer) applied to its newest formulation.

## 6. STATUS

`[P]` §§1–4; `[C]` §5. Asserts owed: `N_C ≡ 0 (mod 4)` on the censuses; `λ_C(F) = W_C mod 2`; and
the carry-out reading of the wrap index — the last being the convention that has failed twice, so
it is checked first.

**Safety(3) is not proved; the prize is not proved.**
