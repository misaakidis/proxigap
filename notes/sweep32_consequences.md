# Sweep #32 consequences: the accident-depth inequality, a DZ misreading caught, and an SOS warning

*2026-07-21. Follow-up to `lit_sweep32_toric_MM_vanishing_modp_bridge.md`. Three items: one new
[DERIV] inequality, one source-verification catch with a hand counterexample, one negative signal
for the SOS route. PDFs banked this round: `refs/9605216.pdf` (Lam–Leung finite fields),
`refs/mfcs2022_vanishing_sos.pdf` (Bonacina–Galesi–Lauria). Dvornicich–Zannier 2002 is paywalled —
**fetch request outstanding**.*

---

## 1. The accident-depth inequality [DERIV]

Setting: a **minimal accident** is a signed sum `α = Σ_{i=1}^k a_i ζ^{e_i}` (`ζ` primitive n-th
root, `n = 2^v`, `Σ|a_i| = k`) with `α ≢ 0` in char 0, `α ≡ 0 mod 𝔭` for `𝔭 | p` completely split,
and no proper subsum `≡ 0 mod 𝔭`. Let `Q` = lcm of the orders of the ratios `ζ^{e_i−e_1}` (the
**2-adic depth** of the accident; `Q | n`).

Since `α ∈ ℤ[ζ_Q]`, `α ≠ 0`, and `p` splits completely in `ℚ(ζ_Q)` (residue degree `f = 1`):
`p | N_{ℚ(ζ_Q)/ℚ}(α)` and `|N(α)| ≤ k^{φ(Q)}`, hence

> **`p ≤ k^{φ(Q)}`, i.e. `φ(Q) ≥ log p / log k`. For 2-power `Q`: `Q ≥ 2·log p / log k`.**

Consequences:

- **Bounded-size accidents must be 2-adically deep.** `k = O(1)` forces `Q = Ω(log p)`: a small
  accident cannot live in a shallow subgroup `μ_Q`. (Sanity vs the only measured `m > 4` arithmetic
  signal: `n = 64, m = 6, p = 7937` gives `k ≤ 12`, needs `φ(Q) ≥ 3.6`, i.e. `Q ≥ 8` — consistent,
  `n = 64` has depth to spare. That outlier remains UNVERIFIED per handoff §7.5.)
- This is the per-accident, structural form of the norm bound already derived at configuration
  level (each config accidental for `≤ O(n log m / log p)` primes). It coheres with
  **non-localisation**: accidents, like the constraints, refuse to localise — now in the 2-adic
  direction too.
- Model input: in the two-factor accident model (bounded size × `O(log n)` disjointness,
  `ess_shadow_framing.md` §4.1), size and depth trade off against `p`. Measurable now:
  **Experiment 4 should record `Q` (ratio-order lcm) per irreducible accident** alongside size.

## 2. Dvornicich–Zannier — READ AT SOURCE (`refs/dvornicich2002.pdf`). The sweep's rendition was
## accurate; MY "counterexample" was the misreading. Corrected here, and the paper is a gift.

**⚠ CORRECTION (mine).** I previously claimed here that the sweep's rendition was provably lossy,
exhibiting `3·1 + 2·i ≡ 0 mod (3+2i)` in `μ_4 ⊂ 𝔽_13`. **That was a misreading of "modulo a
prime": DZ's congruence (3) is `Σ a_iζ_i ≡ 0 (mod ℓ)` for the RATIONAL prime `ℓ`, in the ring of
algebraic integers** — i.e. `ℓ | α`, vanishing at **every** prime ideal above `ℓ` simultaneously
— not vanishing mod one prime ideal `𝔭`. My example vanishes mod `(3+2i)` but not mod the
conjugate `(3−2i)`, so it never satisfied their hypothesis. `[VERIFIED at source]` — statement of
the Theorem, p. 105; pages are 104–108 (the 366–370 citation was wrong).

**What the paper actually proves and says [VERIFIED at source]:**

- **Theorem (p. 105).** If `Σ_{i<k} a_iζ_i ≡ 0 (mod ℓ)`, `a_i ∈ ℤ`, normalized (`ζ_0 = 1`, no
  proper subsum `≡ 0 mod ℓ`), then the least common order `Q` of the `ζ_i` is **squarefree** and
  `Σ_{p|Q}(p−2) ≤ k−2` — the full Conway–Jones rigidity, at every `ℓ`, mod-`ℓ`.
- **Intro (pp. 104–105): the char-`p` analogue is FALSE, with their own counterexample:**
  `1 + ξ − ξ^a = 0` with `ξ` a generator of `𝔽_{ℓ^b}^×` — a `k = 3` normalized relation of order
  `Q = ℓ^b − 1`, unbounded. Residue-field relations (= mod one prime ideal) admit **no order
  bound at all**.
- The `Φ_105 mod 2` example (p. 105): normalized mod-`ℓ` congruences are strictly richer than
  reduced char-0 relations — yet still obey the same `Q`-inequality.

**The dichotomy is exactly THE_ROOT, published, in our exact object:** mod-`ℓ` = the full
rank-`φ(Q)` condition (all Galois coordinates of `ℤ[ζ]/(ℓ) ≅ 𝔽_p^{φ(n)}` in our split case) keeps
characteristic-zero rigidity; mod-`𝔭` = one coordinate (rank 1) has none. Our accidents are the
rank-1 objects; DZ is the citable theorem-level anchor for why they are unconstrained by order.

**Two usable corollaries [DERIV — for the theory agent to verify and bank]:**

1. **Scaling-orbit rigidity.** `p` is unramified in `ℚ(ζ_n)` and Galois is transitive on the
   `𝔭 | p`, so `α ≡ 0 (mod p)` ⟺ every Galois conjugate `σα ≡ 0 (mod 𝔭_0)` for one fixed `𝔭_0`.
   Conjugation acts on exponents by `(ℤ/n)^×`-scaling. Hence by DZ's theorem: **an accident whose
   entire exponent-scaling orbit is accidental at the same `𝔭` must be exact** (for 2-power `n`:
   `Q ≤ 2`, antipodal). Accidents are never scaling-invariant; each accident's `(ℤ/n)^×`-orbit
   contains non-accidents.
2. **The accident-size ladder = the Target A ladder.** A minimal accident of size `k` inside
   `μ_n ⊂ 𝔽_p` is a point of a `(k−2)`-dimensional subgroup-grid variety (after the two-fold
   normalization). DZ's own `k = 3` example restricted to `μ_n` is `1 + x = y`, `x, y ∈ μ_n` —
   the García–Voloch curve count, `O(n^{2/3})`.
   > **⚠ CORRECTED (theory agent, `ess_shadow_framing.md` §4.4): two ladders were conflated
   > here.** A size-4 SINGLE relation (one vanishing sum) lives on a dim-2 surface — **open**,
   > not closed by KSV. What KSV closed at `O(n^{2/3})` is the `(m, w) = (4, 3)` SYSTEM instance
   > (the conic, all three window constraints imposed). System accidents of size `k` live on
   > fixed coefficient-free varieties of expected dim `k − 1 − w` (BCH floor at dim 0); the
   > single-relation ladder starts being open already at `k = 4`. The corrected statement of the
   > wall: **system pieces are poly-counted while `k − 1 − w ≤ 1`; the [NOT FOUND] dim ≥ 2 wall
   > is `k ≥ w + 3`.**

**Emerging program shape:** if Experiment 4 finds accident sizes bounded (or slowly growing),
(R★) factors into (i) per-size accident counts = Target A at small fixed dimension (sharp,
concrete, KSV-extendable?), (ii) depth-forcing (§1) shrinking the candidate pool, and (iii) the
combinatorics of composing `≤ O(log n)` disjoint accidents. That is a much sharper decomposition
than "uniform in `m`" — though (iii) naively gives `n^{O(log n)}`, so it needs its own idea.

## 3. SOS/PC warning (Bonacina–Galesi–Lauria, MFCS 2022 — paper in hand)

For `SRU` (sum of `n` variables ranging over `κ`-th roots of unity equal to `r`): SoS_ℂ
refutations need degree `Ω(n/κ)` (Thm 1) and size `2^{o(n)}`-hardness for `n ≫ κ` prime (Thm 2).
Their slogan: **PC and SoS cannot capture divisibility arguments** over Fourier-encoded
variables.

Bearing on us: the Lasserre/SOS candidate (the one route partially passing non-localisation)
would, in the natural Fourier encoding over `μ_n`-valued variables, have to reason about exactly
such divisibility structure (binomial factors, block cosets). This does not kill the route — our
question is counting/feasibility at a *satisfiable* system, theirs is refutation of an
*unsatisfiable* one, and their `κ` is an odd prime while ours is 2-power (deferred to their
journal version!) — but it is a second independent signal (after the certified-dual LP-degree
caveat) that **SOS degree requirements grow linearly at challenge shape**. Treat the SOS lead as
double-flagged. Their 2-power case "left to the journal version" is worth one external check.

## 4. Remaining sweep #32 net

- **Toric MM**: isolated-torsion counts are `O_{r,deg}(1)` independent of torsion order — but
  constants are `2^{Θ(r²)}`-ish (Martínez) and our `r = Θ(n)`; also char-0 count on the block-free
  stratum is literally zero (scout item (d)), so nothing to transfer. Closed.
- **DM/automata**: decidability, not counting. Closed as a counting source.
- **Kalev–Ta-Shma**: engine is iterated derivatives + differential equations (Ritt separants),
  not a PV power relation; squaring on `μ_{2^v}` induces neither. The "third encoding via
  multiplicity codes through the fold" shortcut is closed. **Do-not-cite trap recorded**: FRI's
  fold ≠ PV relation ≠ Kalev derivatives — three different engines.
- **The bridge is ours**: no published connection RS-fibres ↔ unit equations / Manin–Mumford.
  Packaging (R★) as "quantitative split-prime toric MM, uniform in ambient dimension" is novel
  framing — relevant for the eventual paper regardless of proof progress.
