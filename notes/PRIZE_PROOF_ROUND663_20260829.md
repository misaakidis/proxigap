# THE PRIZE — ROUND 663 (2026-08-29): **THE ANCHOR LAW** — the complete classification of ⟨3⟩-invariant Boolean collisions at every conductor, and the census resolved into that law plus three rigid cherry families

**Script:** `experiments/r663_orbitlaw.py` (assert-driven; law verified **exhaustively over all
orbit unions at h = 32, 64, 128, 256**; census cross-check at h = 32). Executes the first half of
the merge handoff's route 2 (*prove the classification*) on the stratum where it is now closed.

---

## 0. THE REFRAME — the strong anti-chain is the ⟨3⟩-orbit lattice

The handoff's classification target was "every collision contains a subgroup coset." The right
statement is finer. Cosets of `2^iℤ/h` are the **balls** of the 2-adic ultrametric on positions;
every `S` decomposes canonically into an anti-chain of maximal balls; and the census's maximal-ball
profiles (measured, all 656 at h=32) turn out to be shadows of a sharper object: the
**⟨3⟩-orbit lattice**. With `c(f) = σ₃(f) + f` (𝔽₂-linear; kernel = span of orbit sums = `Fix(σ₃)`,
R660), Newton mod 2 turns the Boolean phase into

> ### `c(f) = f·(1 + f² + e₂)` — **coboundary = carry defect.**

Measured: **every** collision at `h ≤ 16` is a translate of a ⟨3⟩-invariant set; at `h = 32`,
336 of 656 are, and the 320 others miss invariance by one bounded broken-orbit piece (§4).

## 1. THE ORBIT LATTICE `[P]`

Mod `h = 2^κ` the ⟨3⟩-orbits are: `z = {0}`, `g = {h/2}`, the **core** `s = {h/4, 3h/4}`, and per
shell level `j ≤ κ−3` exactly two **half-shells** `A_j = 2^j·({1 mod 8} ∪ {3 mod 8})`,
`B_j = 2^j·({5 mod 8} ∪ {7 mod 8})` — each a union of **two balls** (⟨3⟩ mod `2^m` is the
`{1,3 mod 8}` classes). Hence the monomial forms `e₁(A_j) = x^{2^j}·w^{h−6·2^j}`,
`e₁(B_j) = x^{5·2^j}w^{h−6·2^j}`, `e₁(A_j)+e₁(B_j) = x^{2^j}w^{h−2^{j+1}}` (full shell)
`[P + verified]`. Total: `2κ−1` orbits. Every invariant `T` is a selection vector over this lattice.

## 2. THE DIGIT TOWER

`e₃(⊔ Oᵢ) = Σe₃(Oᵢ) + Σᵢ≠ⱼ e₂(Oᵢ)e₁(Oⱼ) + Σ e₁e₁e₁` is **multilinear of degree ≤ 3** in the
selection bits, so each `w`-digit of `e₃(T)` is a cubic form over 𝔽₂. Extracted (machine ANF over
the orbit lattice): only `~2κ−1` distinct equations, at digit positions `0, h/4, 3h/8, h/2, …`,
socle — and the systems at κ = 5, 6 are **index-shifts of each other** (one extra rung per κ):
a uniform tower. With `λ = z+g`, `μ = zg`, `Σⱼ = Aⱼ+Bⱼ`:

- digit 0: `λ(s + Σ_{κ−3}) = 0` — exactly the proved `|S| ≡ 1,2 mod 4` law;
- digit `h/4`: `λΣ_{κ−4} + (s+μ)Σ_{κ−3} = 0`;
- the recurring factor `Θ = 1 + s + Σ_{κ−3} + μ`: mid-tower equations `ΣⱼΘ + λΣ_{j−1} = 0`,
  bottom `Σ₀Θ = 0`, socle `B₀Θ = 0`; plus chirality equations at even deep digits pinning `A_j` vs `B_j`.

Solutions live on `Θ = 0`: **exactly one deep anchor**.

## 3. THE ANCHOR LAW `[M — verified exhaustively at κ = 5,6,7,8; zero mismatches]`

> ### A centered ⟨3⟩-invariant `T` (`|T| ≥ 3`) has `e₃(T) ≡ 0 (mod 2)` **iff**
> ### (i) `z = g` — the fixed points come as a pair or not at all;
> ### (ii) exactly **one anchor**: the core `s`; **or** both fixed points (`μ=1`); **or** exactly one half-shell at the deepest level `κ−3`;
> ### (iii) the **two levels directly below the anchor are unanimous** — each full shell or empty;
> ### (iv) **every shallower level is completely free** — empty, half-A, half-B, or full, independently.
>
> ### Count: `2·4^{κ−3} + 2·4^{κ−4} = 10·4^{κ−4}`, minus 4 trivial small sets = **`10·4^{κ−4} − 4`**
> ### = 36, 156, 636, 2556 at h = 32, 64, 128, 256 — exact at all four conductors.

This subsumes the shell-union grammar (the census's no-singleton profiles = anchor `s` with full
levels), explains why no odd-mass collision exists (`λ = 1` forces the tower empty), places R661's
family as anchor-`s` + one full shell, and produces at `h = 64,128,256` complete invariant-collision
lists **at conductors where no 2^h census is possible** — the stratum is enumerable in `2^{2κ−1}`.

## 4. THE CHERRY STRATA `[M at h = 32]` — the 320 non-invariant members are three rigid families

| family | structure | count |
|---|---|---|
| **half-run** | one level-1 orbit present as a ⟨3⟩-run `{a, 3a}` (half its cycle), over base `A₀⊔B₀` (full shell₀, no anchor) | 40 |
| **deep-point** | one point of a deep 2-orbit, over base `A₀⊔B₀ ⊔ one fixed point` (`λ = 1`!) | 24 |
| **twin-singleton** | one point in `A₀` **and** one in `B₀`, gap `≡ 2 mod 4`, over the **double-anchor** base `z+g+shell₁+one of A₂/B₂` | 256 |

336 + 40 + 24 + 256 = 656. The cherries are **repair mechanisms**: the twin cherry rides a base
with *two* anchors (itself illegal), the half-run substitutes for a missing anchor, the deep point
compensates a lone fixed point. "Invariant up to one cherry" (the old realization-theorem target)
is now exact — with the twin type showing the defect bound is 4, not 2.

## 5. STATUS AND WHAT THIS DOES NOT DO

- The anchor law is **measured-exact at four conductors, not yet proved**. The proof is mechanical
  in outline: assemble §2's digit tower symbolically from the §1 monomial calculus (Lucas on
  `w`-binomials), solve as in §3. The uniformity of the tower across κ is the one lemma needed.
- The cherry laws are measured at `h = 32` only. Both cherry strata are **enumerable at h = 64, 128**
  (base = orbit union × small placement set) — the immediate next measurement; then the same
  digit-tower treatment.
- **Completeness** — *no collision beyond invariant ∪ one cherry* — remains the hard open half.
  It is now a precise statement with an exact target grammar, and the even/odd (node-injective)
  split preserves the orbit lattice, so it has an inductive route.
- Safety(3) still needs the mod-4 **kill** on every family; the anchor-law families are exactly the
  shapes R661's support argument handles (fold kills the anchor, rows confined to a subgroup).

**Safety(3) is not proved; the prize is not proved.** New: the invariant stratum is classified with
an exact law and count at every conductor tested, the census is fully resolved into law + three
rigid families, and the classification problem has become finite-dimensional (`2^{2κ−1}` per
conductor instead of `2^h`).
