# LECTURES ON THE PROXIMITY PRIZE
### Five lectures for CS undergraduates, from "what is a polynomial code" to an open million-dollar problem

**2026-08-18.** A teaching document. Audience: second- or third-year CS undergraduates.
Assumed: arithmetic mod a prime, elementary probability, the notion of a vector space over a
field, big-O. **Not assumed: any coding theory whatsoever.** Terminology and notation follow the
prize paper, [ABF26] *Open Problems in List Decoding and Correlated Agreement*, ePrint 2026/680,
so that a student who finishes these notes can open that paper at page 1 and read it.

Provenance, stated up front because students should learn to ask: **Lectures 1–4 are standard
material plus the prize's own statement** — everything there is in `LANDING.md` with citations.
**Lecture 5 is this research program's own picture** and is labelled as such; the parts of it that
are conjectural say so.

---

## Notation panel (keep this on the board all term)

| symbol | meaning |
|---|---|
| `𝔽` , `𝔽_p` | a finite field; for us, the integers mod a prime `p` |
| `ℒ ⊆ 𝔽` | the **evaluation domain**, `n := \|ℒ\|` |
| `k` | the **dimension**: we use polynomials of degree `< k` |
| `ρ := k/n` | the **rate** |
| `𝒞 = RS[𝔽, ℒ, k]` | the **Reed–Solomon code** |
| `Δ(f,g)` | **relative Hamming distance**: fraction of positions where `f,g` differ |
| `δ_min(𝒞)` | the code's **minimum distance** |
| `Λ(𝒞, δ, f)` | the **list**: all codewords within relative distance `δ` of `f` |
| `𝒞^{≡m}` | the **interleaved** code: `m` codewords read as one word over `Σ^m` |
| `ε_pg, ε_ca, ε_mca` | proximity-gap, correlated-agreement, **mutual** correlated-agreement errors |
| `J(δ) = 1−√(1−δ)` | the **Johnson function** |

Three running instances, small to large:

| | `p` | `ℒ` | `n` | `k` | `ρ` | role |
|---|---|---|---|---|---|---|
| **the toy** | 17 | `μ_8 = ⟨2⟩ = {1,2,4,8,16,15,13,9}` | 8 | 4 | 1/2 | do it by hand |
| **the lab** | 97 (or 1153) | `μ_16` | 16 | 8 | 1/2 | do it on a laptop |
| **the prize** | `p ≈ 2^255`, `p ≡ 1 (mod 256)` | `μ_256` | 256 | 128 | 1/2 | do it for $1,000,000 |

*(`μ_n` denotes the `n`-th roots of unity in `𝔽_p`, i.e. `{x : x^n = 1}` — a multiplicative
subgroup of size `n`, which exists exactly when `n \| p−1`. Check by hand that `2` has order `8`
mod `17`.)*

---

# Lecture 0 — The hook (10 minutes)

Modern blockchains verify computations they never perform. A *prover* claims "I ran this program
correctly"; a *verifier* checks a short proof in milliseconds. The proof systems that do this
(STARKs, FRI, WHIR, Plonky, …) all rest on one primitive:

> The prover commits to a gigantic table of field elements and claims it is the evaluation table
> of a low-degree polynomial. The verifier opens **128 random entries** and decides.

The security analysis of that step is where the money is. At today's deployed parameters, the best
*provable* analysis delivers **64 bits of security where 128 are wanted** — so implementers either
double their proof sizes or rely on an unproved conjecture. The Ethereum Foundation's
**Proximity Prize** ($1M, `proximityprize.org`) asks for the missing analysis.

And the entire question, stripped of cryptography, is this:

> ### Given one table of `n` numbers, how many different low-degree polynomials can come *close* to it?

That is a combinatorics question about polynomials. It is completely elementary to *state*. It has
been open, in the regime that matters, since 2020.

---

# Lecture 1 — Reed–Solomon codes, from a single fact

## 1.1 The one fact

> **Fact.** A nonzero polynomial of degree `< k` over a field has at most `k−1` roots.

Everything in this lecture is a corollary. Equivalently: **any `k` points determine at most one
polynomial of degree `< k`** — and, by Lagrange interpolation, exactly one.

## 1.2 The code

Fix `ℒ = {x_1,…,x_n} ⊆ 𝔽`. Encode a polynomial by its evaluation table:

> **Definition (RS code, [ABF26] Def 2.11).**
> `RS[𝔽, ℒ, k] := { f : ℒ → 𝔽 \| ∃ f̂ ∈ 𝔽^{<k}[X], f̂\|_ℒ = f }`, with `n = |ℒ|`, `ρ = k/n`.

A **word** is any function `w : ℒ → 𝔽` — an arbitrary table, `|𝔽|^n` of them. A **codeword** is one
that happens to come from a low-degree polynomial — `|𝔽|^k` of them. The code is a
`k`-dimensional linear subspace of `𝔽^n`.

*Toy instance.* `𝔽_17`, `ℒ = μ_8`, `k = 4`: messages are `1 + 3X + 0X² + 5X³` and the like;
codewords are their tables of 8 values. There are `17^4 = 83521` codewords among `17^8 ≈ 7·10^9`
words.

## 1.3 Distance, and why RS is the best possible code

**Definition ([ABF26] Def 2.3, 2.5).** `Δ(f,g) := Pr_{i←ℒ}[f(i) ≠ g(i)]`, and
`δ_min(𝒞) := min_{f≠g ∈ 𝒞} Δ(f,g)`.

Two distinct codewords come from two distinct polynomials of degree `< k`; their difference is
nonzero of degree `< k`, so it vanishes at `≤ k−1` points. Therefore:

> **Two distinct codewords agree on at most `k−1` positions**, i.e.
> `δ_min = (n−k+1)/n = 1 − ρ + 1/n`.

Compare the **Singleton bound** (Lemma 2.6): every code has `ρ ≤ 1 − δ_min + 1/n`, with equality
iff the code is **MDS** (maximum distance separable). RS meets it. *RS codes are optimal for their
rate, and the sentence in bold is why.* Remember that sentence: in Lecture 5 it becomes the
hypothesis of a sphere-packing theorem.

## 1.4 Smooth domains, and why the prize insists on them

**Definition ([ABF26] Def 2.12).** `ℒ` is **smooth** if it is a multiplicative coset of a subgroup
of `𝔽^×` **whose order is a power of two**.

Why: encoding is then a **radix-2 FFT** — `O(n log n)` instead of `O(n²)`. Every deployed system
uses smooth domains, so the prize is stated for them. Two consequences a student should hold onto:

- `ℒ = μ_n` is a **group**: products of elements of `ℒ` stay in `ℒ`. (Lecture 5 turns this into
  the attacker's main weapon.)
- `n` even ⟹ `−1 ∈ μ_n` ⟹ `ℒ` is closed under `x ↦ −x`: the domain comes in **antipodal pairs**.
  In the toy instance: `(1,16), (2,15), (4,13), (8,9)`.

## 1.5 Exercises

1. List all 8 elements of `μ_8 ⊂ 𝔽_17` and verify closure under multiplication and negation.
2. Show `δ_min = 5/8` for the toy instance and exhibit two codewords at exactly that distance.
3. Prove the Singleton bound in three lines (hint: puncture the code to `k−1` coordinates).
4. Why must `n | p − 1` for `μ_n` to exist? What does that force about `p` for `n = 256`?

---

# Lecture 2 — Decoding, and the three radii

## 2.1 Balls, and the unique-decoding radius

The **Hamming ball** of relative radius `δ` around a word `f` is `{g : Δ(f,g) ≤ δ}`; its size is
the **volume** (`[ABF26]` Def 2.4)

> `Vol_q(δ,n) = Σ_{i ≤ ⌊δn⌋} C(n,i)(q−1)^i`, `q := |𝔽|`.

If `δ < δ_min/2`, balls of radius `δ` around distinct codewords are **disjoint** (triangle
inequality). So a received word has at most one codeword within `δ_min/2`: *unique decoding*. For
RS this is `≈ (1−ρ)/2` — at rate `1/2`, a quarter of the positions may be corrupted.

## 2.2 List decoding

Past `δ_min/2` the balls overlap and "the nearest codeword" is no longer well defined. Instead:

> **Definition ([ABF26] Def 2.8).** `Λ(𝒞, δ, f) := {g ∈ 𝒞 : Δ(f,g) ≤ δ}` and
> `|Λ(𝒞,δ)| := max_f |Λ(𝒞,δ,f)|`.

The right question is no longer "can we decode?" but **"how large can the list get?"** — and for
the prize this is the *only* question: no decoding algorithm is required, the challenges are
purely combinatorial.

## 2.3 How far can lists stay small? Three answers

**(a) Johnson — the provable frontier.** ([Joh62]; [ABF26] Thm 3.2 / Cor 3.3.) For every MDS code
of rate `ρ` and every `η > 0`,

> `|Λ(𝒞, 1−√ρ − η)| ≤ 1/(2ηρ)` — **constant** list size up to the Johnson radius `1−√ρ`.

Guruswami–Sudan [GS99] even *finds* the list in polynomial time up to the same radius. Below
Johnson, combinatorial and algorithmic list decoding of RS coincide.

**(b) Capacity — the absolute ceiling.** At `δ = δ_min ≈ 1−ρ` everything breaks: any `k` positions
already determine a codeword, so lists become astronomically large. Careful — the literature calls
`δ_min` "capacity" here; that is **not** the same as list-decoding capacity. (See the convention
warning in `LANDING.md` §12.)

**(c) Elias — the counting bound, and the one you should really internalise.** Average the list
size over *all* words:

> `Σ_f |Λ(𝒞,δ,f)| = |𝒞| · Vol_q(δ,n)` (each codeword is counted once per word in its ball), hence
> the **average list size is `Vol_q(δ,n) / q^{n−k}`**, and the maximum is at least the average.

This is [Eli57] / [ABF26] Cor 3.8 in one line, and it is the whole sphere-packing intuition:
`|𝒞|` balls of volume `Vol` sitting in a space of `q^n` points. Set the average to 1 and solve:
the **Elias radius** `r_E(ρ)` is where the balls stop being a packing and start being a covering.
Above it, lists are `q^{Ω(n)}` **for every code**, structured or not.

## 2.4 The ladder, at rate 1/2

For the prize instance (`n = 256`, `ρ = 1/2`, `log₂|𝔽| = 255`), in units of `1/256` — i.e. counting
*positions out of 256*:

| radius | formula | positions |
|---|---|---|
| unique decoding | `(1−ρ)/2` | 64 |
| **Johnson** | `1−√ρ` | **74.98** |
| **Elias** | `max{θ : ρ + H_q(θ) ≤ 1}` | **126.996** |
| capacity | `1−ρ` | 128 |
| `δ_min` | `1−ρ+1/n` | 129 |

And here is the same statement as raw counting — the average list size (equivalently, the mean
number of codewords covering a random word):

| errors | 125 | 126 | **127** | 128 |
|---|---|---|---|---|
| average list size | `2^{−513.4}` | `2^{−258.4}` | **`2^{−3.3}`** | `2^{251.7}` |

> ### One extra error multiplies the ball volume by about `2^{255}` — a whole field element. So the packing-to-covering transition is one position wide and 255 bits tall, and it lands exactly on 127 out of 256.

**The open window is `[75, 127]`.** Everything below 75 is a theorem; everything above 127 is
impossible for any code. Between them: nothing is proved and nothing is known to fail.

## 2.5 Exercises

5. Verify the "average list size" identity by double counting, carefully.
6. In the toy instance (`n=8`, `k=4`, `𝔽_17`), compute the average list size at `δ = 3/8` and at
   `δ = 4/8`. Which regime is each in?
7. Show that at `δ = k/n` **every** word has list size up to `C(n,k)` and explain why. (This is
   the trivial explosion at "rung 0" in Lecture 5.)
8. Why is `1−√ρ ≤ 1−ρ` always, with equality only at `ρ ∈ {0,1}`? Draw both curves.

---

# Lecture 3 — Why a protocol cares: batching, and the three notions

## 3.1 The toy protocol ([ABF26] §6)

A prover has committed to two words `f₁, f₂ : ℒ → 𝔽` and claims both are codewords satisfying some
public linear relation. Checking two words costs twice as much as checking one, so every real
system does this instead:

```
Verifier:  sample γ ← 𝔽,  ask for the word  f₁ + γ f₂,
           spot-check it at t random positions against a claimed codeword.
```

The hope: if `f₁ + γf₂` looks like a codeword for a random `γ`, then `f₁` and `f₂` were both
codewords. **Is that true?**

## 3.2 The line, and the dichotomy

The set `L = {f₁ + γ f₂ : γ ∈ 𝔽}` is an **affine line** in word-space — `|𝔽|` words. Write
`p(L)` for the fraction of them that are `δ`-close to `𝒞`. What can `p(L)` be? Astonishingly, for
`δ` below Johnson, essentially only `0`-ish or `1`:

> **Definition (proximity gap, [BCIKS20] Def 1.1; `ε_pg`).** Either `p(L) = 1` or `p(L) ≤ ε_pg`.
> There is nothing in between — hence "**gap**".

That is already enough to make batching sound in principle. But a protocol needs more.

**Correlated agreement (`ε_ca`).** Knowing each `f₁+γf₂` is *near some* codeword is weak: the
agreement positions could differ for every `γ`. `ε_ca` demands **one common set `S`,
`|S| ≥ (1−δ)n`, on which the whole line matches codewords**.

**Mutual correlated agreement (`ε_mca`).** Stronger still, and it is what real systems need. Call
`γ` **bad** if `f₁+γf₂` matches a codeword on some `S` for which the *pair* `(f₁,f₂)` does **not**
match `𝒞^{≡2}` on that same `S`. Then

> `ε_mca(𝒞,δ) := max_{f₁,f₂} Pr_{γ←𝔽}[ γ is bad ]`   ([ABF26] Def 4.3).

Why the difference matters (Remark 6.7): plain CA proves the committed words are *close to some*
codewords, but a proof system must reason about the *messages* those codewords encode — and for
that the agreement set must be pinned to the one the verifier is already using. This subtlety
sank several published analyses; it is worth a full ten minutes at the board.

> **Fact 4.5.** `ε_pg(𝒞,δ) ≤ ε_ca(𝒞,δ) ≤ ε_mca(𝒞,δ)`. **The converse directions are unknown.**

## 3.3 The soundness formula — where the money is

> **Lemma 6.6 ([ABF26]).** The toy protocol has knowledge-soundness error
> ### `ε_mca(𝒞, δ) + |Λ(𝒞^{≡2}, δ)| / |𝔽| + (1−δ)^t`.

Read the three terms out loud, because they *are* the prize:

- `ε_mca(𝒞,δ)` — the batching step might lie. **This is Grand Challenge 1.**
- `|Λ(𝒞^{≡2},δ)|/|𝔽|` — once `γ` is public the prover picks whichever nearby codeword suits it,
  so the list size enters directly. **This is Grand Challenge 2.**
- `(1−δ)^t` — the `t` spot-checks miss a corrupted position. This term *rewards large `δ`*.

The tension is now visible: you want `δ` as large as possible to make `(1−δ)^t` tiny, but the
other two terms are only controlled for `δ` small.

**The concrete stake** ([ABF26] §6.4). At deployed parameters (`ρ = 1/2`, `t = 128` queries), the
best provable analysis stops at Johnson, `δ = 1−√(1/2)`, so the third term is
`(1/√2)^{128} = 2^{−64}` — **64 bits where 128 are wanted.** Getting `δ` to capacity would halve
proof sizes across the entire deployed stack. That factor of two is what the prize buys.

## 3.4 Interleaving

**Definition 2.9.** `𝒞^{≡m} := {(u_1,…,u_m) : u_i ∈ 𝒞}`, read as a length-`n` word over `Σ^m`,
where **a position counts as an error if any row disagrees**. Trivially
`|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡m},δ)| ≤ |Λ(𝒞,δ)|^m`, and Lemma 2.10 ([GGR11]) bounds the blow-up
independently of `m` as long as `δ` stays away from `δ_min`.

## 3.5 Exercises

9. Construct `f₁, f₂` (any small instance) that are both far from `𝒞` while `f₁ + γ f₂` is a
   codeword for at least one `γ`. Why does this not contradict a proximity gap?
10. Show `ε_pg ≤ ε_ca` directly from the definitions.
11. Suppose `|Λ(𝒞^{≡2},δ)| = 2^{127}` and `|𝔽| = 2^{255}`. With `t = 128` queries at
    `δ = 1/2 − 3/256`, compute all three terms of Lemma 6.6. Which dominates?
12. Explain in two sentences, to a systems engineer, why proving MCA at a larger `δ` shrinks
    proofs.

---

# Lecture 4 — The two Grand Challenges

## 4.1 The statements ([ABF26] §1)

Throughout, `𝒞 = RS[𝔽,ℒ,k]` with `ℒ` **smooth**, `ρ ∈ {1/2, 1/4, 1/8, 1/16}`, `ε* = 2^{−128}`,
`k ≤ 2^{40}`, `|𝔽| < 2^{256}`.

> **Grand Challenge I (MCA).** Determine the largest `δ*_𝒞` such that `ε_mca(𝒞, δ*_𝒞) ≤ ε*`.
>
> **Grand Challenge II (list decoding).** For a constant `m`, determine the largest `δ*_𝒞` such
> that `|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε*·|𝔽|`.

**Both are two-sided.** You must (i) prove safety for all `δ ≤ δ*`, **and** (ii) prove an attack
for all `δ > δ*`. An upper bound alone does not resolve the challenge; neither does an attack.
This is unusual and worth emphasising to students: *the answer is a number, and both inequalities
are part of the deliverable.*

At the prize instance, `ε*·|𝔽| = 2^{−128}·2^{255} = 2^{127}` — call it **the allowance**. Note
`2^{127} ≈ √|𝔽|`.

## 4.2 What is known (the frontier picture)

```
0 ────────── 64 ──────── 75 ═════════════════════════ 127 ── 128 ── 129
   safe, error   unique    Johnson    THE OPEN WINDOW   Elias  1−ρ   δ_min
   ≤ n/|𝔽|       decoding  ε_mca ≤ O_ρ(n/(η⁵|𝔽|))       │
                           [Hab25; BCHKS25]              │ lists explode
                                                          for every code
```

- **Below Johnson: safe**, with essentially optimal error — `n/|𝔽|` below unique decoding, sharp;
  `O_ρ(n/(η⁵|𝔽|))` up to Johnson ([BCHKS25] Thm 4.6; [Hab25] gives *mutual* CA up to Johnson).
- **Above Johnson: nothing.** No safety theorem for any fixed smooth domain, and — by
  [BCHKS25] Thm 1.9 — *no such theorem can be proved without first improving RS list-decoding
  bounds*, which nobody knows how to do for structured domains.
- **Near capacity: attacks exist.** [KKH26] (2026) constructs prime-field, smooth-domain RS codes
  and words with polynomially large lists at distance `capacity − Θ(1/log n)`.
- **The old conjectures are dead.** [BCIKS20] Conjecture 8.4 (proximity gaps up to capacity with
  polynomial error) is **false as stated** — refuted by [CS25], [BCHKS25] and [KKH26]. [CS25]
  proposes six "minimally modified" replacements in `q`-ary-entropy form; all six are open, and
  **"Conjecture 3" of that list is the one the prize lives under.**

## 4.3 The two challenges are almost one problem ([ABF26] §5)

- **List decoding ⟹ MCA** ([GCXK25] Thm 3), but with a square-root proximity loss.
- **CA ⟹ list decoding** ([BCHKS25] Thm 1.9): small CA error forces small lists.
- So small CA error requires list bounds of roughly field size, and large lists force large CA
  error. Whether the two challenges *collapse into one* is itself open.

## 4.4 Exercises

13. Explain why the allowance `ε*·|𝔽|` does not depend on the rate at all, and compute it for
    `|𝔽| ≈ 2^{255}`. How does it compare with `√|𝔽|`?
14. Using Lemma 6.6, explain why an answer `δ*` slightly below capacity is worth roughly a factor
    2 in proof size compared to `δ* = 1−√ρ`.
15. Read [ABF26] Table 1 and place each of its four rows on the frontier picture above.
16. *(Discussion.)* Why does the prize insist that no decoding **algorithm** is required?

---

# Lecture 5 — The picture: the prize is one sphere packing

*This lecture presents this research program's own framing (`SHAPES_OF_THE_PRIZE.md`). The
combinatorial statements here are proved and hand-checkable; the numerical answers at the end are
this program's conjectural answers, not established results.*

## 5.1 Change coordinates: from errors to rungs

Stop counting errors; count **agreement**, and subtract the dimension:

> **the rung** `a := (agreement) − k = (n − δn) − k`.

At the prize instance `n − k = 128`, so `a = 128 − δn`: the rung is simply "how many errors below
half". Then:

| `a` | errors | agreement `w = k+a` | what lives here |
|---|---|---|---|
| 0 | 128 | 128 | every `k`-subset interpolates — the trivial explosion |
| 1 | 127 | 129 | the known attack |
| 2 | 126 | 130 | Challenge II's answer must hold here |
| 3 | 125 | 131 | Challenge I's answer must hold here |

**The entire prize is four rungs deep** — the first four linear conditions above the dimension of
one 256-point code. Not an asymptotic regime; four conditions.

## 5.2 The list is a packing (this is the whole idea)

Fix a word `w`. For each codeword `u` in the list, record its **agreement set**
`S_u := {x ∈ ℒ : u(x) = w(x)}`, of size `≥ k + a`. Two observations, both immediate from
Lecture 1's bold sentence:

1. `u ↦ S_u` is **injective** — two codewords sharing `k` positions are equal.
2. `|S_u ∩ S_v| ≤ k − 1` for `u ≠ v` — same reason.

Therefore:

> ### The list at rung `a` is a family of `(k+a)`-subsets of `ℒ` pairwise meeting in at most `k−1` points — a **binary constant-weight code** with `n = 256`, weight `128+a`, minimum distance `2(a+1)`.

Now apply the oldest bound in the book. Call a `k`-subset a **core**; each list element contains
`C(k+a, k)` cores, and **no core is shared** (a shared core forces two codewords to agree on `k`
positions). Counting cores:

> **The packing bound.** `|Λ| ≤ C(n, k) / C(k+a, k)`.

| instance | rung 1 | rung 2 | rung 3 | rung 4 |
|---|---|---|---|---|
| toy (`n=8, k=4`) | `70/5 = 14` | `70/15 = 4.6` | — | — |
| lab (`n=16, k=8`) | `12870/9 = 1430` | `12870/45 = 286` | `12870/165 = 78` | `12870/495 = 26` |
| prize (`n=256, k=128`) | `2^{244.66}` | `2^{238.64}` | `2^{233.19}` | `2^{228.15}` |

This is a genuine sphere packing: the *points* are the `k`-subsets of `ℒ`, a *sphere* is the set
of cores inside one agreement set, and a *list* is a set of non-overlapping spheres.

## 5.3 The attacker's move: the domain is a group

Here is the construction that makes rung 1 dangerous. Because `ℒ = μ_n` is a **group**, the
product of any subset of `ℒ` lies back in `ℒ`:

> Partition the `(k+1)`-subsets of `μ_n` by their product `∏_{x∈S} x`. There are only **`n`
> classes**, not `|𝔽|` — and (since `gcd(k+1,n) = 1` for our parameters) they all have the same
> size `C(n, k+1)/n`.

Each class is automatically a legal packing: if two `(k+1)`-sets share `k` points, `S = A∪{x}` and
`S' = A∪{y}`, then equal products force `x = y`. And now compute the ratio to the packing bound,
using `C(n,k+a)·C(k+a,k) = C(n,k)·C(n−k,a)`:

> ### `[ C(n,k+a)/n ] ÷ [ C(n,k)/C(k+a,k) ] = C(n−k, a)/n`.
> At `a = 1` this is `(n−k)/n = 1−ρ`. **At rate 1/2 the product-pinned family is exactly half the packing bound** — and it is a legal packing precisely when `C(n−k,a) ≤ n`, i.e. **only at `a = 1`.**

Check it by hand in the toy: `C(8,5)/8 = 7`, packing bound `14`. Check it on a laptop in the lab:
`C(16,9)/16 = 715`, packing bound `1430` — and `715` is exactly the list size this program
measured for the explicit word `w = x^{15} + x^{8}` at `n = 16`. At the prize instance:
`C(256,129)/256 = 2^{243.66}` against a bound of `2^{244.66}`.

At rung 2 the same family has `C(n−k,2) = C(128,2) = 8128 > 256 = n` — it **violates the packing
bound by a factor 32**, which is a two-line proof that most of its members are not distinct list
elements any more. *The attacker's free ride ends after exactly one rung, and combinatorics alone
proves it.*

## 5.4 The cliff — the prize in one picture

Line up the packing bound and the truth, rung by rung, at the prize instance:

```
                rung 1        rung 2        rung 3
packing bound   2^244.66  →   2^238.64  →   2^233.19     (falls  6.0, then 5.4 bits)
the truth       2^243.66  →   ≤ 2^127   →   ≤ 2^127      (must fall ≥ 116.7 bits)
the allowance   ───────────── 2^127 ─────────────────────
```

> ### Every combinatorial bound loses about six bits per rung. The truth has to lose one hundred and seventeen. **That single cliff, between rung 1 and rung 2, is the Proximity Prize.**

And the cliff is not a mystery in kind, only in size: the free condition (`∏S ∈ μ_n`, costing
`log₂ n = 8` bits where a generic condition costs `log₂|𝔽| = 255`) is **one-shot**. One free
condition buys exactly one rung — which is why this program's two conjectural answers differ by
exactly one:

> `δ*_mca = 125/256`  and  `δ*_list = 126/256` **(this program's answers; conjectural).**

*Why one rung apart, structurally?* Challenge II's objects are the agreement sets **of one word**,
so MDS hands you the packing bound for free. Challenge I's objects are sets sharing a **syndrome
class**, which may overlap arbitrarily — no packing bound applies at all. **The list challenge is
given the packing; the MCA challenge has to earn it. That is the extra rung.**

## 5.5 The best known family, and the margin

Is there a *second* free condition? Almost. Use the antipodal symmetry `x ↦ −x` of `μ_n`
(Lecture 1.4): if a set is a union of antipodal pairs, its elements **cancel in pairs**, so its sum
is pinned for free too. The price is that you may only choose *which pairs*, so the family sits on
one layer of a Boolean lattice of `n/2` pairs — and, at rate `1/2`, on the **middle layer**:

| instance | this family's size | as a formula |
|---|---|---|
| toy `n=8` | **3** | `C(3,1)` |
| lab `n=16` | **35** | `C(7,3)` — measured exactly, all antipodal |
| prize `n=256` | `2^{123.17}` | `C(127,63)` |

Students will recognise the shape: it is **Sperner's middle layer**, the largest antichain of the
Boolean lattice, and simultaneously the **Erdős–Littlewood–Offord extremal** (the largest fiber of
a subset-sum map). Its size is `2^{d}/√(πd/2)` — full entropy, minus one half-log fluctuation term.
And that term is the whole margin of the prize:

> `allowance / best-known-family = 2^{127} / 2^{123.17} = √(πn/4) = 2^{3.83}`.

> ### `ε* = 2^{−128}` was not chosen for roundness. It is the value that places the allowance **exactly one Gaussian prefactor above the best known attack** — under four bits, in a problem whose natural steps are 255 bits.

## 5.6 What a solution has to do — and the honest status

To resolve Challenge II you must show that at rung 2 no word achieves more than `2^{127}`
agreement sets, and that at rung 1 some word exceeds it (the latter is done — §5.3). The first
half is open, and this program's measurements say why it is hard:

- The packing bound is **106–116 bits too weak**, and no refinement of it does better than a tenth
  of a bit at model scale: the full Delsarte linear program on the exact association scheme gives
  `40.95` where the packing bound gives `44` and the measured truth is `12`. (Students who have
  seen kissing numbers will recognise the pattern: this is the classical LP-versus-lattice gap, in
  dimension 5 phenomenology.)
- The remaining gap is **arithmetic, not combinatorial**: it is about which subsets of a specific
  multiplicative group have which symmetric functions, not about how sets can intersect.

**The prize is not proved** — by this program or by anyone. What Lecture 5 delivers is a picture in
which every quantity is finite, computable, and small enough to put on one slide.

## 5.7 Exercises

17. Prove `C(n,k+a)·C(k+a,k) = C(n,k)·C(n−k,a)` by double counting, and re-derive §5.3's ratio.
18. In the toy instance, list the 3 antipodal agreement sets at rung 1 explicitly.
19. In the lab instance, verify `C(16,9)/16 = 715` and `C(16,8)/C(9,8) = 1430` and explain the
    factor 2 without computing either number.
20. Show that the product-pinned family is a legal packing **iff** `C(n−k,a) ≤ n`, and find the
    largest rung at which it survives for `ρ = 1/4` (`n = 256, k = 64`).
21. *(Programming — the whole prize in one afternoon.)* In the lab instance (`𝔽_{1153}`, `μ_16`,
    `k = 8`), take `w = x^{15} + x^{8}`, enumerate all `C(16,9) = 11440` nine-subsets, keep those
    on which `w` interpolates a degree-`<8` polynomial, and count the **distinct polynomials**.
    You should get **`715`** — exactly `C(16,9)/16`, exactly half the packing bound `1430`, and
    exactly one codeword per surviving subset. Then re-run with `p = 97`: the answer is `715`
    again, because the count is `C(n,k+1)/n` and does not depend on the prime at all. *(Reference
    solution: `experiments/teaching_lab_n16_20260818.py`; runs in seconds.)* Finally, repeat at
    agreement `10` and watch the list collapse — that is the cliff of §5.4, on a laptop.
22. *(Discussion.)* The average list size at 125 errors is `2^{−513}`, yet one word achieves
    `2^{243}` at 127 errors. Why does no averaging argument settle this problem?

---

# Appendix A — The 60-minute talk

18 slides; the numbers in bold are the ones to say out loud.

| # | slide | the line to land |
|---|---|---|
| 1 | A verifier opens **128** random cells of a huge table | the whole of SNARK verification, in one picture |
| 2 | The provable security is **64 bits**, the target is **128** | this gap is worth $1M |
| 3 | One fact: degree `< k` ⟹ `< k` roots | everything follows from this |
| 4 | RS codes; `n=256, k=128, ρ=1/2` | evaluation tables of polynomials |
| 5 | Two codewords agree in `≤ 127` places | MDS — remember this line |
| 6 | Hamming balls; unique decoding at 64 errors | the classical picture |
| 7 | List decoding: the question is list **size** | no algorithm needed |
| 8 | Counting: `\|𝒞\| × Vol` vs `\|𝔽\|^n` | the packing-covering transition |
| 9 | **The ruler**: 64 / 75 / 127 / 128 / 129 | the open window is `[75,127]` |
| 10 | One extra error = **`2^{255}`× the volume** | the teeth are a field element wide |
| 11 | Batching: `f₁ + γf₂`; the line `L` | why protocols need proximity gaps |
| 12 | `ε_pg ≤ ε_ca ≤ ε_mca`; the "same `S`" subtlety | this is where papers went wrong |
| 13 | The soundness formula, three terms | the two challenges, side by side |
| 14 | The two Grand Challenges; allowance **`2^{127}`** | two-sided: bound **and** attack |
| 15 | Rungs; **the list is a packing** | `A(256, 2a+2, 128+a)` |
| 16 | Product-pinning: **exactly half** the bound at rung 1 | the group is the weapon |
| 17 | **The cliff**: 6 bits per rung vs 117 | *the* slide |
| 18 | The middle layer, and **`2^{3.83}`** of margin | `ε*` sits one Gaussian above the attack |

A good 20-minute version is slides 1, 3, 5, 9, 13, 15, 16, 17, 18.

# Appendix B — Hints

- **6.** `Vol_17(3/8,8) = 236673` and `17^4 = 83521`, so the average list is already `2.8`; at
  `4/8` it is `57.8`. **Both are past the transition** — which is the point of the exercise: `n=8`
  is too small to exhibit the packing regime at all (one needs `n > 2/(√ρ−ρ) ≈ 9.7`). This is why
  the lab instance is `n = 16` and the prize is `n = 256`.
- **9.** Take `f₁` random and `f₂ = c − f₁` for a codeword `c`; the line hits `𝒞` at `γ = 1`.
- **17.** Both sides count pairs (a `k`-set inside a `(k+a)`-set inside `ℒ`).
- **19.** By the identity in 17 with `a = 1`, the ratio is `(n−k)/n`.
- **20.** `C(192,a) ≤ 256` fails already at `a = 2`; but check `a = 1` at every prize rate.
- **22.** Averages control the *typical* word; the prize is about the single worst one, and the
  ratio between them here is `2^{757}`.

# Appendix C — Glossary in one page

**alphabet** `𝔽` · **word** any `ℒ → 𝔽` · **codeword** a word coming from a degree-`<k` polynomial ·
**rate** `ρ = k/n` · **relative distance** fraction of disagreeing positions · **minimum distance**
`δ_min` · **MDS** meets the Singleton bound (RS does) · **smooth domain** a power-of-two
multiplicative coset (FFT-friendly) · **ball / volume** `Vol_q(δ,n)` · **unique decoding radius**
`δ_min/2` · **list** `Λ(𝒞,δ,f)` · **Johnson radius** `1−√ρ`, where lists provably stay constant ·
**Elias radius** where the ball packing becomes a covering · **capacity** in *this* literature,
`δ_min` (not list-decoding capacity — watch out) · **interleaved code** `𝒞^{≡m}` ·
**proximity gap** `ε_pg` · **correlated agreement** `ε_ca` (one common `S` for the whole line) ·
**mutual correlated agreement** `ε_mca` (`S` pinned to the one already in use) ·
**agreement set** the positions where a codeword matches the word · **rung** agreement minus `k`.

# Appendix D — What to read next

1. `LANDING.md` (this repository) — the complete community picture with every citation.
2. [ABF26] ePrint 2026/680, §§1–2, 4, 6 — the challenges, the definitions, the soundness formula.
3. [BCIKS20] ePrint 2020/654, §1 — where the whole toolbox comes from.
4. [CS25] ePrint 2025/2046 — why the original conjectures are false and what replaces them.
5. [KKH26] ePrint 2026/782 — 16 pages, the state of the art on the attack side.
6. `SHAPES_OF_THE_PRIZE.md` (this repository) — Lecture 5 in full, with the figures listed.

---

## Fences (for the instructor)

Lectures 1–4 contain no claims of this program's own: every theorem is attributed and appears in
`LANDING.md` with its source. Lecture 5's combinatorial content — the constant-weight-code
reformulation, the packing bound per rung, the identity `C(n,k+a)C(k+a,k) = C(n,k)C(n−k,a)`, the
`C(n−k,a)/n` ratio and the `a = 1` legality criterion — is elementary and fully proved here; the
`n = 16` measurements (`715`, `35`) are this program's experiments and reproducible by Exercise 21.
The two numerical answers `δ*_mca = 125/256`, `δ*_list = 126/256` are **this program's conjectural
answers**, whose safety halves rest on a named lattice conjecture for structured families and are
open in full generality. The identification of the residual margin with a kissing-number-style LP
gap is an identification, not a theorem. **The prize is not proved**, and a course that says
otherwise does its students a disservice: the honest and much more interesting statement is that a
complete, elementary, computable picture exists, and the last four bits of it are open.
