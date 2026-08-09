# AT MOST ONE PRIME: every agent is claimed by at most ONE field. The sporadic structure is a partial
# FUNCTION `d ↦ 𝔭(d)`, not a relation — and this gives the first UNCONDITIONAL density statement in
# the program: at least a `1 − 2^{−25.6}` fraction of admissible fields carry no agent at all, hence
# no fibre inflation whatsoever, by height and Parseval alone.

*My own round, prompted by the roots-of-unity links. They are elementary — `μ_n` cyclic,
`ζ^{n/2} = −1`, the power basis — and that is the point: the lemma uses nothing else, plus the
Parseval Gate we already have. §4 was rewritten after the experimentalist's report landed: its
measurement of the agent alphabet turned my stated scope failure into a scope success. Numbers marked
**[verify]** are hand-derived and delegated.*

---

## 1. What the elementary structure actually gives us

Our reduced instance lives in `ℤ[ζ]`, `ζ = ζ_{256}`, `Φ_{256}(x) = x^{128} + 1`, `φ = 128`. Three
facts from the links, in our coordinates:

- **`ζ^{128} = −1`.** The negacyclic relation. This is why the twisted cyclic shift has order `2m`
  and why the orbit verdict's group is `2m`, not `m` — multiplication by `ζ` is a *unit*, so it
  preserves norms and every statement below is automatically orbit-invariant.
- **`1, ζ, …, ζ^{127}` is a ℤ-basis.** Hence `σ_d := Σ d_i ζ^i ≠ 0` for any nonzero integer vector of
  length `128`. **There are no characteristic-zero relations at all** — not "few", *none*. Every
  relation in this program is purely a mod-`𝔭` phenomenon. (Consistent with Lam–Leung: for `n = 2^k`
  the only prime dividing `n` is `2`, so every vanishing sum of `n`-th roots of unity is a disjoint
  union of antipodal pairs `{ζ^j, −ζ^j}` — already killed by restricting exponents to `< 128`.)
- **Galois `(ℤ/256)^×` acts by `ζ ↦ ζ^u`, `u` odd**, permuting the `128` embeddings, with
  `N(σ_d) = Π_{u odd} σ_u(σ_d)`.

## 2. THE LEMMA

The tightened Parseval Gate is `|N(σ_d)| ≤ (Σ d_i²)^{φ/2}` — and the experimentalist's report insists,
correctly, that the gate is on `S := Σ d_i²`, **not** on support. So

  `1 ≤ |N(σ_d)| ≤ S^{64}`.

The primes of the prize family split completely (`p ≡ 1 mod 2^{20}`), so each `𝔭 | p` has norm `p`.
If two distinct primes of the family both divided `(σ_d)`, then `p_1 p_2` would divide `|N(σ_d)|`.

> **AT-MOST-ONE-PRIME LEMMA.** Let `d ≠ 0` have `Σ d_i² = S`. The number of prime ideals of norm
> `> B` dividing `(σ_d)` is at most `64 log S / log B`. In particular **for `p > S^{32}` there is at
> most ONE.** **[verify]**

Unconditional. No heuristic, no averaging, no lattice model — the height bound and the trace form,
nothing else.

**The reframing this forces.** `d ↦ 𝔭(d)` — *the* prime at which `d` is a relation — is a well-defined
**partial function**, and `X_𝔭 = |fibre over 𝔭|`. The sporadic sector is not a many-to-many incidence
structure; it is the fibre structure of one explicit map. **Every moment question in the architecture
is a fibre-concentration question about that single map.** That is why the correlation framing of two
rounds ago was the wrong language.

Two structural corollaries, free:
- `𝔭(d)` is **constant on the `2m`-orbit** (multiplication by the unit `ζ` fixes the ideal) — the
  orbit verdict's `2m | X_𝔭` re-derived from the norm rather than from the count.
- Galois sends `𝔭(d^{(u)})` to a *conjugate* prime above the **same rational `p`**, so `d ↦ p(d)` is
  invariant under a larger group. (Its size is not claimed — orbits can collide and I have not
  counted them.)

## 3. THE CONSEQUENCE: an unconditional density theorem

Because each `d` is claimed by at most one prime, the total incidence count is bounded by the number
of agents — no cancellation, just counting.

**What the agents actually are, per the experimentalist's `20/20` end-to-end confirmation:** the
extremal class `c₀` has weight `1`, the fibre excess is `Σ_agents f_{c₀+d}`, and the agents are
`d = c − c₀` for ternary classes `c`. So `d` is **ternary at all but one coordinate**, and at that one
coordinate `d_0 ∈ {−2,−1,0}` — the three near-equally-populated branches it measured
(`35.7% / 33.7% / 30.6%`), with `S = wt+3 / wt+1 / wt−1`. Therefore there are **exactly `3^{128}`
candidate agents, one per ternary class** — not `5^{128}` — and

  `Σ_p (#agents at p) ≤ 3^{128} − 1 = 2^{202.87}`, over **all** primes above threshold at once.

The admissible family has `≈ 2^{228.5}` members (`p < 2^{256}` with `2^{20} | p − 1`:
`π(2^{256})/φ(2^{20}) ≈ 2^{248.5}/2^{20}`). Hence

> **DENSITY COROLLARY. At most `2^{202.9}` admissible primes carry *any* agent — a fraction
> `2^{−25.6}` of the family. At least a `1 − 2^{−25.6}` fraction of admissible fields have zero
> agents, so their extremal fibre is *exactly* its characteristic-zero value `f_{c₀}`, with no
> inflation term.** **[verify]**

This is the first statement in the program that reaches the prize's second open statement —
`Λ_max(520192) ≤ 2^{128}` — **without a heuristic**, for an explicit density of fields.

It is weaker than the banked heuristic (`λ_rel = 2^{−52.6}` per prime) by `27` bits, and that gap is
exactly the price of refusing equidistribution: the heuristic says each `σ_d` hits a *random* residue;
the lemma says only that it hits *at most one* prime. **27 bits is what equidistribution is worth
here** — worth knowing, since it prices the assumption we cannot prove.

## 4. Scope — and the experimentalist's measurement closes it rather than opening it

I had written this section as a scope *failure*: bounding `S` by its quinary worst case `4m = 512`
gives threshold `512^{32} = 2^{288} > p`, and the lemma dies. That bound was gratuitously pessimistic,
and the report supplies the right one.

- **Hard maximum.** `d = c − c₀` with `c₀` of weight `1` gives `S ≤ 4 + 127 = 131`, so the threshold is
  `131^{32} = 2^{225.1}` — and the prize's `p ≈ 2^{255.5}` clears it by **30 bits**. The lemma holds
  for **every** agent at the prize, with no genericity assumption. **[verify]**
- **Typical value, and it is far below the maximum.** The report's new law — mean agent `S` over gate
  floor `= 1.7671` against `e^γ = 1.78107`, a `0.8%` match with nothing fitted — gives typical
  `S ≈ e^γ · p^{2/φ} = 1.781 × 15.914 = 28.3` at the prize, threshold `2^{154.3}`. The lemma is not
  merely satisfied; it is satisfied with `101` bits to spare on typical agents. **[verify]**

**So §3 covers the full confirmed mechanism, not a sub-channel.** My earlier note treated the quinary
component as an uncovered `1.4%` correction; the `20/20` exact reproduction (`20.574204` vs
`20.574204`) says the mechanism is the *whole* fibre excess once agents are read as
ternary-plus-one-coordinate — and that alphabet is exactly what keeps the count at `3^{128}` and `S`
under `131`.

**Where it still does not reach:** the `2^{−25.6}` fraction that *does* carry an agent. Markov on
`Σ_p X_p ≤ 2^{202.9}` gives only `#{p : X_p ≥ 2^{18.7}} ≤ 2^{184.2}`, which is not zero. **The lemma
buys the bulk, not the tail.**

## 5. What it does to the open lemma (R206)

The `r ≥ 3` obligation, re-posed last round as an ideal-gcd incidence count, sharpens again:

> `Σ_p X_p^{(r)} = Σ_p (fibre size)^{(r)}` — an **equal-values count for an explicit map**, whose
> total mass `Σ_p X_p ≤ 3^{128}` is now bounded unconditionally.

The remaining input is *concentration*. `Σ_p X_p^{(r)} ≤ X_max^{r−1} · 3^{128}` makes the moment and
max problems formally equivalent — honest but circular; content must come from the fibres' internal
structure. The closure defect and the weight gate say what that structure is: **a fibre is a set of
agents closed under differences, every difference having `S ≥ 16`.** Equivalently no two members may
differ in fewer than `16` coordinates *at coordinates where at least one is zero* (a `±1` against a
`∓1` produces a `±2`, costing `4` not `1` — the report's own correction, and the reason its minimum
weight is `13` rather than `15`). That is a packing condition in an **asymmetric, cost-weighted
metric**, and a crude sphere-packing count over it gives `X_max ≤ 2^{134.9}` **[verify]** —
unconditional, far above the truth, but the first bound on `X_max` with *no* probabilistic input.
Tightening it from `2^{134.9}` toward the falsifier bracket is a self-contained coding problem with no
equidistribution in it. **That is the most attackable form of the open lemma I have.**

## 6. Standing

**BIT-GAIN 0.0000.** `δ*` does not move; §3 is a density statement, not a bound on `Λ`.

Owned: the **At-Most-One-Prime Lemma** (`≤ 64 log S / log B`; exactly one above `S^{32}`), proved from
the ℤ-basis plus the tightened Parseval Gate; the **partial-function reframing** `d ↦ 𝔭(d)`, with
`2m | X_𝔭` re-derived from the norm; the **unconditional density corollary** — at least
`1 − 2^{−25.6}` of admissible fields carry no agent, so their extremal fibre is exactly the
characteristic-zero value, the program's first non-heuristic contact with prize statement (ii); the
**pricing of equidistribution at 27 bits**; the demonstration that the agent alphabet keeps `S ≤ 131`
so the lemma covers the mechanism **in full**; and the **reduction of R206 to an asymmetric packing
problem** with a first unconditional `X_max ≤ 2^{134.9}`.

**Not claimed:** the packing bound's strength (crude, and useless as it stands — a starting point);
anything about the `2^{−25.6}` exceptional set, where the entire falsifier bracket lives; and the
`[verify]` arithmetic. **Untestable at toy scale, by construction:** at `m = 16` the threshold `S^{32}`
exceeds any prime the experiments use, so the lemma is *vacuous* below the prize — it is a
large-`|F|` statement and cannot be confirmed by the small-`m` census.
