# READING THE BAND — what is actually going on between Johnson and capacity
**2026-08-16.** Asked to reason and guess about the prize band, with abelian groups and Pontryagin
duality as the pointer. They are the right pointer: **the attack ladder is the subgroup lattice of
`ℤ/n`, and Pontryagin duality is what makes each rung's conditions free.** That gives the ladder in
closed form, explains the `2.85`-bit deficit as a single Gaussian factor, and produces a guess for
the band that agrees with the community's repaired conjecture to five decimal places.

> **A. THE PONTRYAGIN LEMMA (this is the whole mechanism).** For `S ⊆ μ_n` and `H = μ_d ≤ μ_n`:
>
> > **`S` is a union of `H`-cosets ⟺ `\hat{1_S}` is supported on `H^⊥ = {χ_j : d ∣ j}` ⟺
> > `p_j(S) = 0` for every `j` with `d ∤ j`.**
>
> So a `μ_d`-periodic set satisfies the first `d−1` pinning conditions `p_1,…,p_{d−1}`
> **identically**. R83's "rung `t` costs one more pinned symmetric function" is therefore
> *paid for by periodicity*, and the rungs of the attack ladder are exactly the **subgroups of
> `ℤ/n`**. R82's "Bohr condition" is this lemma.
>
> **B. THE LADDER, IN CLOSED FORM.** Rung `t` needs `q = t−2` pinnings and a family of
> `r = ρn − 1 + t` subsets; a subgroup `d` works iff `d ≥ t−1`, `d ∣ n`, `d ∣ r`. Taking
> `d = t−1` makes `r = ρn + d`, so `d ∣ r` automatically. **The ladder is `t = d+1`, `d ∣ n`:**
>
> | `d` | `t` | `δ = 1−ρ−t/n` | family `C(n/d, r/d)` | `log₂` | `≥ 2^{127}`? |
> |---|---|---|---|---|---|
> | **1** | **2** | **0.4921875** | `C(256,129)` | **251.66** | **yes** |
> | 2 | 3 | 0.4882812 | `C(128,65)` | 124.15 | no — **short 2.85 bits** |
> | 4 | 5 | 0.4804688 | `C(64,33)` | 60.62 | no |
> | 8 | 9 | 0.4648438 | `C(32,17)` | 29.08 | no |
> | 16 | 17 | 0.4335938 | `C(16,9)` | 13.48 | no |
> | 32 | 33 | 0.3710938 | `C(8,5)` | 5.81 | no |
> | 64 | 65 | 0.2460938 | `C(4,3)` | 2.00 | no |
> | 128 | 129 | −0.0039062 | `C(2,2)` | 0.00 | no |
>
> **and the even rungs do not exist at all**: `t` even makes `r = 127+t` odd, so `gcd(n,r) = 1`
> and no subgroup is available. *(This reproduces R83 §4's four-row table and extends it to all
> nine rungs.)*
>
> **C. THE AVAILABILITY LAW.** The family at subgroup `d` has size `≈ 2^{n/d}/√(πn/4d)`, and it
> must reach `ε*|𝔽| = 2^{λ}`… precisely `2^{log₂|𝔽| − λ}`. So
>
> > **`d ≤ n / log₂(ε*|𝔽|)`** — at the prize `256/127 = 2.016`, so `d = 1` and *barely* `d = 2`.
>
> And `d = 2` fails **only by the Gaussian normalisation of the central binomial coefficient**:
> `n/2 − ½log₂(πn/4) = 124.17` against `127`. In `n` the threshold is
> > **`n ≥ 2(log₂|𝔽| − λ) + log₂(πn/4) = 261.65`, and the prize has `n = 256` — short by `5.65`.**
> The next power of two is `512`, where the `d = 2` rung opens to `2^{251.7}`.
> **`n = 256` is the last power of two at which `δ* = 1−ρ−2/n`.**

---

## 1. The coherence check that convinced me

[CS25]'s repaired **Conjecture 3** — the one LANDING §7.2 says the prize lives under — is
`0 < H_q(δ) < 1 − 1/n − ρ − η`. Evaluate it at the two rungs:

| `δ` | what it is | `H_q(δ)` | `1−1/n−ρ` | verdict |
|---|---|---|---|---|
| `0.4921875` | the rung-2 **attack** | `0.4961084` | `0.4960938` | **outside** the safe region by `1.46×10^{−5}` |
| `0.4882812` | the rung-3 rung | `0.4922013` | `0.4960938` | inside by `3.9×10^{−3}` |

> **The community's conjectured threshold and this programme's attack ladder agree to five decimal
> places.** They do so because `H_q(δ) ≈ δ + 1/log₂|𝔽|` near `δ = ½`, so the conjecture reads
> `δ < 1−ρ−1/n−1/log₂|𝔽|`, and the ladder reads `δ ≤ 1−ρ−2/n`. **These coincide exactly when
> `log₂|𝔽| = n` — and the prize has `255` against `256`.**

That is not a coincidence about the mathematics; it is a fact about how the prize was parameterised.

## 2. The guess

Everything below is **inference, not proof**, and is labelled as such.

**(i) `δ* = 0.4921757…`, the entropy-form threshold**, i.e. the root of `H_q(δ) = 1−1/n−ρ`. The
rung-2 attack at `0.4921875` is the matching upper bound; the two differ by `1.2×10^{−5} ≈ 0.003/n`.
So the prize's number is `1−ρ−2/n` to five decimals, and the residual `1.2×10^{−5}` is the
entropy correction, not a rung.

**(ii) The whole open window `(1−√ρ, 1−ρ−2/n) = (0.29289, 0.49218)` is SAFE.** Not "unknown" —
safe. Every rung below the top is short by between `2.85` and `127` bits, the even rungs do not
exist, and no non-periodic family is known that gets within `2^{124}` of the requirement. **The
window is a gap in proof technique, not a gap in the truth.**

**(iii) The obstruction is exactly Open 111-A, and it is arithmetic, not combinatorial.** The one
place a non-periodic family could come from is an over-populated syndrome class,
`max_λ #{S : |S| = 130, Σ_{v∈S}v = λ} ≥ 2^{127}`. R111 turned that into
`Σ_{r ∈ 𝔭∖0}q^{‖r‖²} ≤ 6.215` in `ℤ[ζ_{256}]`. So:

> **Below Johnson the answer is combinatorics; above capacity it is counting; in the band it is the
> arithmetic of the field.** That is why fifteen rounds of moment methods, LP duality, Fourier
> domination and entropy ledgers all closed with reasons, and why every result that survived
> scrutiny in this session was proved in `ℂ` or in `ℤ[ζ_n]`.

**(iv) Prime-order domains would be far safer.** The ladder *is* the subgroup lattice: for `n`
prime there are no proper subgroups, no pinning is ever free, and only the `t = 2` rung exists.
`ℤ/2^a` has the longest possible subgroup chain, so it is the **worst abelian group** for this
problem — and FRI forces exactly that choice. The deployed setting is worst-case by construction,
and worst by **exactly one usable rung**.

## 3. Why every method in this session stopped at the same place

| method | its edge | margin |
|---|---|---|
| R83 resolution ceiling | resolution 128 blocked | **0.11 bits** |
| this note's availability law | `d ≤ 2.016`, `d=2` short | **2.83 bits** = `√(πn/4)` |
| R111 §4 theta-method domain | `n=256` is the last doubling | crystal `2^{124.15}` vs `2^{127}` |
| R113 §3 orthogonal counterexample | blocked by `4^{128} = 2^{256} > p` | **1 bit** |
| R114 §3 height-argument domain | needs `log₂p ≥ 254.55` | **0.45 bits** |
| R114 §A Leech block | `ρ = 4.979` vs `6.215` | **0.32 bits** |

> **Six independent methods, six edges, all within a few bits at `n = 256`, `|𝔽| ≈ 2^{255}`,
> `λ = 128`.** Reading them together: `λ = n/2` and `log₂|𝔽| ≈ n`, so `ε*|𝔽| = 2^{n/2}` and the
> `d = 2` family is `2^{n/2}/√(πn/4)`. **Every one of these margins is the same `√(πn/4) = 14.2`
> seen through a different lens.** The prize is parameterised exactly at the point where the
> central binomial coefficient's polynomial factor decides the answer.

## 4. What this says to do next

- **The attack side is finished modulo Open 111-A**, and Open 111-A is now a statement about the
  theta series of a prime ideal in `ℤ[ζ_{256}]` with `114` bits of heuristic margin, `2^{−107.5}`
  proved density (R111-C), `≤ 512` minimal vectors (R114-A) and `λ_1² ≥ 18` off a `2^{−60.4}`
  density (R115-A).
- **The safety side needs the conjectured list-decoding bound**, and this reading says what it must
  look like: **a list bound that is tight exactly on `H`-periodic words.** Every safety proof past
  Johnson must have the subgroup lattice in its statement, or it is proving something false.
- **A falsifiable test**: at `n = 512`, same `|𝔽|` and `λ`, the `d=2` rung opens and `δ*` should
  drop to `1−ρ−3/n`. If a measurement of `δ*` versus `n` does **not** show that step, this whole
  reading is wrong.

## 5. Fences

§A is a standard fact about finite abelian groups (periodicity ⟺ Fourier support in the
annihilator), applied here; the identification with R82's Bohr condition is mine and not
independently checked. §B reproduces R83 §4's table exactly at the rows R83 computed and extends
it by the same rule; **R83 itself flags a one-index ambiguity in `r`** (`r = 127+t` versus
`128+t`), which moves the `d=2` family between `C(128,65) = 2^{124.15}` and
`C(127,64) = 2^{123.17}` and the deficit between `2.85` and `3.83` bits — the conclusion is
unchanged either way, but the exact constant is not pinned. §C's availability law is the Stirling
form of §B and is exact to the stated precision. §1's `H_q` numbers are computed with the standard
`q`-ary entropy; whether [CS25]'s intended `η` is `o(1)` or a fixed slack changes the fifth
decimal, which is the whole margin, so **that comparison is suggestive and not decisive**. **§2 is
a guess throughout — items (i)–(iv) are inference from the ladder and from this session's negative
results, and none of them is proved.** In particular (ii) asserts safety across a window where
*no* safety theorem exists past Johnson, and it would be refuted by any non-periodic family
reaching `2^{127}`. §3's table collects margins computed under six different sets of assumptions
and the claim that they are "the same factor" is a reading, not a derivation. **The prize is not
proved, and the safety side still has no theorem above `1−√ρ`.**
