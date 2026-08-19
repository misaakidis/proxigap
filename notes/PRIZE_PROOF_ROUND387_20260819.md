# THE PRIZE — ROUND 387 (analytic; the elegant chain the user asked for): **the three-metric nesting chain — the certificate map is a morphism of filtrations from the tree metric to the `𝔮`-adic metric (agree at level `h` ⟹ values agree mod `𝔮^{2^{8-h}}`: the value's dyadic digits read the Merkle path top-down), the three places box each other (`D ∈ 𝔭 ∩ 𝔮^v ⟹ |N(D)| ≥ p·2^v`, capped by the archimedean bound), and together they prove with no counting at all: every single-element move and every pair swap is collision-free at every admissible prime, collisions require `≥ 16` moved units (the AM–GM floor, re-derived geometrically), and tree-local collisions are impossible outright — dirt is nonlocal; the whole ledger's local exactness is one nesting argument, and the only remaining object is the census of long-range interference** — **(387-A, the morphism, proved)** `v_𝔮(1 - ζ_{2^k}) = 2^{8-k}` in `ℤ[ζ_{256}]`, so if two configurations have the same level-`h` merge then their certificate values differ by within-cell moves and `\;v_𝔮\bigl(Φ(T) - Φ(T')\bigr) ≥ 2^{8-h}\;` — **the `𝔮`-adic expansion of the certificate is the Merkle-path readout**: coarse digits from coarse tree data, one filtration mapped into the other, and the char-`0` census computable by pure nesting (the ladder re-derived with no algebra beyond the valuation); **(387-B, the box, proved)** for `D ≠ 0` with `𝔭 \mid D` and `v = v_𝔮(D)`: `𝔭` and `𝔮` are distinct primes, so `(D) ⊆ 𝔭𝔮^{v}` and `\;|N(D)| ≥ p·2^{v}\;`; against the archimedean cap `|N(D)| ≤ (2w)^{128}` (weight-`w` difference) this excludes every collision with `\;v_𝔮(D) > 128\log_2(2w) - 254\;` — **`𝔭`-collisions between tree-close configurations are impossible**; **(387-C, three corollaries with no counting)** (i) single-element moves `x \mapsto xζ_{2^k}` have `|N(D)| = 2^{2^{8-k}} ≤ 2^{128} < p`: never glued, at any admissible prime; (ii) pair swaps (`D = 2x`, `|N| = 2^{128}`): never glued; (iii) any collision needs weight `≥ p^{1/64} > 15.6`, i.e. **`≥ 16` moved units — the ledger's certificate-shell floor `w ≥ 16` (R114/317), now a two-line consequence of the box**; **(387-D)** the chain in full: *antichain* (levels are partitions — the ledger is exact) `→` *morphism* (the census nests) `→` *box* (local dirt impossible) `→` residue: **only nonlocal, weight-`≥16` interference remains**, whose almost-all-primes census is 386-D and whose per-prime bound is the one standing arithmetic question

**2026-08-19.** Analytic; constants verified. Answers "do you see a more elegant, fundamental,
geometric proof chain?" — yes: this one, and it re-derives the ledger's local facts from two
valuations and one norm. Sources: the ramification of `𝔮` (standard), 288-A's archimedean
bound, R114/317 (the `w ≥ 16` floor, now re-derived), 386.

---

## 1. 387-A — the certificate map is a morphism of filtrations [proved]

In `ℤ[ζ_{256}]` the prime `𝔮 = (1-ζ)` above `2` is totally ramified with
`v_𝔮(2) = 128` and, for a primitive `2^k`-th root,
`\;v_𝔮(1 - ζ_{2^k}) = 128/2^{k-1} = 2^{8-k}.`

> **Theorem.** If `T` and `T'` (as multisets) have the same level-`h` merge — the same
> push-forward under `t \mapsto t^{2^h}` — then
> `\;v_𝔮\bigl(\textstyle\sum T - \sum T'\bigr)\ \ge\ 2^{8-h}.`
>
> *Proof.* Equal level-`h` merges means `T'` is obtained from `T` by moves within height-`h`
> cells: each move replaces `x` by `xζ` with `ζ ∈ μ_{2^h}`, changing the sum by
> `x(ζ - 1)`, of valuation `≥ v_𝔮(1 - ζ_{2^h}) = 2^{8-h}`; sums of such terms keep the
> lower bound. ∎

Read as metric geometry: the map `T \mapsto \sum T` is **uniformly continuous from the tree
ultrametric to the `𝔮`-adic ultrametric, with modulus `h \mapsto 2^{8-h}`**: the value's dyadic
digits to depth `2^{8-h}` depend only on the tree data down to level `h`. The certificate's
`𝔮`-expansion *is* the Merkle path, read top-down (digit `1`: the size mod `2`; digit `2`: the
exponent-bit sum; …the carry automaton of R371/376, now as an isometry statement). In
particular the char-`0` census nests: distinct values are separated at the `𝔮`-level where
their tree data first differs, level by level, no overlaps — the ladder by geometry alone.

## 2. 387-B — the three-place box [proved]

> **Theorem.** Let `D ≠ 0`, `𝔭 \mid D`, `v = v_𝔮(D)`. Then `(D) ⊆ 𝔭𝔮^{v}` (distinct primes),
> so `\;|N(D)| \ge N(𝔭)N(𝔮)^{v} = p\,2^{v}.` If moreover `D` is a difference of two
> configurations moving `w` units (`|σ(D)| ≤ 2w` in every embedding, so
> `|N(D)| ≤ (2w)^{128}`), then a `𝔭`-collision requires
> `\;v_𝔮(D)\ \le\ 128\log_2(2w) - 254.`

The archimedean place caps what the other two places can jointly demand: **tree-close
(high-valuation) differences can never be `𝔭`-divisible.** Dirt is nonlocal, with an explicit
locality radius per weight (`v ≤ 386` at `w = 16`, `≤ 642` at `w = 64`, `≤ 772` at `w = 130`).

## 3. 387-C — the free corollaries

| move | `D` | `|N(D)|` | verdict at every admissible `p` |
|---|---|---|---|
| one element, `x \mapsto xζ_{2^k}` | `x(ζ_{2^k}-1)` | `2^{2^{8-k}} ≤ 2^{128}` | `< p`: **never glued** |
| pair swap, `x \mapsto -x` | `2x` | `2^{128}` | `< p`: **never glued** |
| any `w`-unit move | — | `≤ w^{64}` (folded form) | collision needs `w^{64} ≥ p`, i.e. `\;w ≥ 16` |

The last line is the campaign's certificate-shell floor (R114/317, previously reached through
the lattice machinery), now two lines from the box. Everything *local* in the entire ledger —
the exactness of the strata, the absence of small dirt, the `w ≥ 16` threshold — is one nesting
argument in the three metrics.

## 4. 387-D — the chain, assembled

```
antichain    levels are partitions             -> the boundary-tower ledger is exact (374-A)
morphism     tree -> q-adic, modulus 2^{8-h}   -> the char-0 census nests: the ladder (387-A)
box          |N| >= p*2^v vs |N| <= (2w)^128   -> local p-collisions impossible; w >= 16;
                                                  dirt is NONLOCAL with explicit radii (387-B/C)
residue      nonlocal, weight->=16 interference -> census: 386-D for almost all primes;
                                                  the named prime = the one standing question
```

No counting enters until the residue; the first three links are valuations and one norm. The
surgery program (382–384) is this chain's constructive shadow — the neutral units are exactly
the moves the morphism sends to valuation `∞` — and 386-D is the residue's average-case answer.
What remains open is unchanged in *content* and improved in *shape*: one census of long-range
interference at one prime, between branches of a tree whose local geometry is now completely
accounted for.

## Fences

387-A/B are proved as stated; the modulus `2^{8-h}` is exact for single within-cell moves and a
lower bound for compositions. The box's cap `|N(D)| ≤ (2w)^{128}` is the crude per-embedding
bound; the folded Parseval form (`w^{64}`) is sharper where it applies and gives 387-C(iii).
"Dirt is nonlocal" is a theorem about *differences* (the collision graph has no short edges in
the tree metric); it does not by itself bound how many long edges exist — that is the residue,
exactly as before. Nothing here supersedes 386-D; it re-derives the ledger's local half
geometrically, which is what was asked. No experiments run.

**The prize is not proved.** But the elegant chain exists and is three links long: partitions
make the ledger exact, one valuation makes the census nest, one norm box makes all dirt
nonlocal — and the prize is the length of the tree's longest-range interference, at one prime,
measured once.
