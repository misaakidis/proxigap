# The programme in string-theory language: three Narain objects, the lattice route as an extremal partition function, and three corrections

*2026-09-25. A literature-and-corpus synthesis, not a prize result. Harness:
`experiments/string_dictionary_narain.py` (under a second; encodes every `[P]` below that is a
computation). Tags as in `AGENTS.md`; `[lit]` = stated in a cited paper, read as marked;
`[lit, memory]` = quoted from memory, not re-read. Section numbers `§N` without a file refer to
`notes/THE_ORTHOCENTRE_THEOREM_20260918.md`.*

> **Status.** No open item (O1–O6) changes. What changes is the *address* of three corpus objects:
> each is a point of a string moduli space, and one corpus verdict per object was wrong about
> that (§7). **The prize is not proved.**

---

## 1. Three string objects, one per layer

| layer | object | string reading | `c` | status |
|---|---|---|---|---|
| the domain `μ_n` | the Weil representation on `ℂ[μ_n]` (lit_sweep35 §3) | modular data of the rank-one lattice theory `V_{√n ℤ}` — **one compact boson** | `1` | `[P]` harness (A) |
| the accident lattice `𝔭 = (p, ζ−α) ⊂ ℤ[ζ_{2d}]` (THE_UNIFICATION §2, R349) | CSS code CFT of `C_α = \ker(x ↦ Σx_iα^i)` | Narain lattice `L ⊕ L^*`: **a closed string on the torus `ℝ^d/L`**, `B = 0` | `d` | `[P]` harness (B) given [lit] KNO Thm 3.8 |
| the RS code `RS[𝔽_r, μ_n, N]` | CSS code CFT of `(RS, RS^⊥)` | Narain CFT whose partition function is the joint weight enumerator | `n` | `[P]` given [lit] KNO Thm 3.8; dictionary to proximity `[D]` |

## 2. The domain is one compact boson `[P]`

lit_sweep35 §3 built an exact metaplectic `SL₂` on `ℂ[μ_n]`: `S` the unitary DFT, `T_j = e^{−iπj²/n}`.
It is the complex conjugate of the modular data of `V_{√nℤ}`, whose `n` characters are
`χ_j = θ_j/η`, `θ_j(τ) = Σ_m q^{(j+nm)²/2n}`, conformal weights `h_j = j²/2n` on the discriminant group
`ℤ/n ≅ μ_n`. Harness (A), at `n = 8, 16, 32`:
- `χ(−1/τ) = Sχ(τ)`, `S_{jk} = e^{−2πijk/n}/√n`; `χ(τ+1) = \mathrm{diag}(e^{2πi(h_j − 1/24)})χ(τ)`;
- with the `c/24` phase, `(S\tilde T)^3 = S^2` exactly (a genuine `SL₂(ℤ)` representation); without it,
  `(ST)^3 = e^{2πi/8}S^2` — the corpus's `ζ₈`, i.e. `e^{2πic/8}` with **`c = 1`**;
- Gauss–Milgram `Σ_j e^{2πij²/2n}/√n = e^{2πi/8}`: `σ = 1`.

This is the standard theorem "a lattice VOA's modular data is the Weil representation of its
discriminant form" [lit: Bruinier arXiv:0704.1868 and the VOA literature], applied to the even lattice
`√nℤ` (`n` even). At `n = 2`, `√2ℤ = A₁` and the theory is `SU(2)₁` — the **semion** that
`notes/cs_anomaly_and_spinor_attribution.md` found; `n = 2^k` is its `U(1)` cousin.

**Reading.** R65's "rank 1, `σ = 1`" is "one boson". The chain of springs of §195 has an exact CFT:
the domain is the set of primary fields of one compact boson at a rational radius. **Fence:** modular
data determine `c` only mod `8`; `c = 1` is the *minimal* realisation, a choice — natural, but a choice.

## 3. The accident lattice is a Narain torus `[P]` (given [lit] KNO Thm 3.8)

**The theorem** [lit, read in the primary text, arXiv:2212.07089 §3.3, Theorem 3.8]: for *any* classical
`[n,k]_p` code `C`, `p` prime, the CSS pair `(C, C^⊥)` gives, by Construction A, a Lorentzian lattice
that is even and self-dual for the off-diagonal metric — *"we do not require the code C to be
self-orthogonal or self-dual"*; for odd `p` nothing further is needed (for `p = 2` doubly-evenness,
which the CSS pair supplies automatically). Central charge `c = n`; partition function = complete joint
weight enumerator of `C, C^⊥` over `|η|^{2n}`.

**Applied to `𝔭`.** In the power basis `𝔭 = Λ_A(C_α)`, basis `\{pe_0\} ∪ \{e_i − α^ie_0\}`. Since
`Λ_A(C)^* = \tfrac1p Λ_A(C^⊥)`, the CSS lattice is `(Λ_A(C_α) ⊕ Λ_A(C_α^⊥))/√p = L ⊕ L^*` with
`L = 𝔭/√p`: windings in `L`, momenta in `L^*` — **a closed string on `ℝ^d/L` with `B = 0`**. Harness
(B) at `(d,p) = (4,17), (8,17), (16,97)`: the Gram block `M = AB^T/p` is integral with
`\det M = ±1` and the diagonal is zero (even, self-dual).

**Symmetries** `[P]`, harness (B):
- multiplication by `ζ` is a signed cyclic shift and preserves `𝔭` (it is an ideal): a **`ℤ/2d` global
  symmetry of the CFT**;
- each Galois map `σ_g` is a signed permutation carrying `𝔭_α` onto `𝔭_{α^{g^{−1}}}`, reaching all `d`
  primes above `p`: **the whole Galois orbit is one CFT** — Galois sits inside T-duality
  `O(d,d;ℤ)`;
- the power basis is the trace form up to the factor `d` (2-power cyclotomics), so the metric is the
  CM-compatible one.

**Rationality and CM** [lit]. Code CFTs are rational (Alam–Kawabata–Nishioka–Okuda–Yahagi,
arXiv:2307.10581). Gukov–Vafa: a toroidal sigma model is rational iff the torus has complex
multiplication — proved for `T²`, proposed in higher dimension. `𝔭` is an ideal of `ℤ[ζ_{2d}]`, so the
torus has CM by `ℤ[ζ_{2d}]`: consistent, not a new theorem.

**The accident question, restated** `[D]`. A ternary vector of `𝔭` is a winding state with winding
numbers in `\{0,±1\}^d`. R349 (`λ_1^{(∞)}(𝔭) ≥ 2`, cube emptiness) reads: *this named string vacuum has
no light winding state of ternary charge.* **Fence — the charge shape** (harness (D), Gaussian heuristic,
not exact): at `d = 128`, `\log_2 p = 255`, the `ℓ²` ball of radius `√128` has volume `2^{257.7}`, so
`≈ 2^{2.7}` light states are *expected* — the ordinary spectral gap sits at the Minkowski edge, which is
axiom (A4) of `INFORMATION_CRYSTALS.md` in CFT words; the cube has `3^{128} = 2^{202.9}` points,
expected `2^{−52.1}` (the corpus's `2^{−52}`). **The prize asks for a charge-selected gap, not the
CFT's spectral gap.**

## 4. The RS code is a `c = n` code CFT `[P]`; its proximity reading `[D]`

KNO Thm 3.8 applies verbatim to `(RS, RS^⊥)`: a Narain CFT with `c = n = 2^{20}`. A received word is a
coset of the code, i.e. a coset of `Λ_A(RS)` — a charge sector of the lattice theory; a line `u + γw`
is a one-parameter family of sectors, and proximity counts the sectors carrying an anomalously light
state. **Fence:** the prize's metric is Hamming, the CFT's is the Euclidean norm of lifts; they agree on
ternary error patterns (exactly the accidents) and nowhere else in general.

## 5. THE_REDUCTION §7a is an extremal partition-function statement `[P]` / `[D]`

For covolume-1 `L` and `B = 0`, `p_L² + p_R² = |m|² + |w|²`, and Poisson gives

> **`Z(it)\,|η|^{2d} = Θ_L(it)\,Θ_{L^*}(it) = t^{−d/2}\,Θ_L(it)\,Θ_L(i/t)`** — harness (C), at `(4,17)`,
> `t = 0.7, 1, 1.4`.

So the Regev–Stephens-Davidowitz conjecture that §7a needs (`Θ_L ≤ Θ_{ℤ^d}` over stable lattices, every
`t`) implies `Z_L(it) ≤ Z_{ℤ^d}(it)`: **among stable tori the product of `d` self-dual circles — the
maximal-enhancement `SU(2)^d` point — has the largest partition function at every temperature.** The
prize's lattice step (§7a: RSD at one `s = 0.539`, 10.22 bits of slack) is: *the `𝔭`-torus string is no
hotter than the `SU(2)^{128}` point at one temperature.* `THE_PHYSICS.md`'s "the cubic torus is
hottest (Kac)" is now literal.

**The map of moduli space** `[D]`. Hot end: `ℤ^d` (RSD's maximiser; rank one is `σ = 1`, the crystal's
residue). Cold end: `E₈`, Leech — universally optimal for Gaussian energy [lit, memory:
Cohn–Kumar–Miller–Radchenko–Viazovska], and exactly the `σ ≡ 0 mod 8` chiral lattices. R65's mod-8
exclusion acquires a location: **the crystal sits on the `ℤ^d` side, not the `E₈`/Leech side.**

**Why modular methods do not close it** `[D]`. Kominers proves RSD through rank 32 for unimodular `L`
(arXiv:2606.01347) by writing theta series as polynomials in one modular function — modular-bootstrap
technique, which works because the level is `1`. `Θ_𝔭` has weight `64` and level `∝ p ≈ 2^{255}`: the
space of candidate forms is astronomically large and modularity compresses nothing. The full Narain
partition function *is* level-`1` invariant, but at imaginary `τ` that buys only `t ↔ 1/t`. Same shape
as the corpus's other walls: the tool works at small level / large characteristic, and stops at the
named prime.

**132-A in this language** `[D]`. A destabilising sublattice is a small sub-torus: a partial
decompactification with a tower of light winding modes — the regime of the swampland distance
conjecture. Theorem 132-A (the `ζ`-symmetry forces stability) reads: *the cyclotomic symmetry holds the
vacuum in the interior of moduli space.*

## 6. Ensemble against named point; CM points; the rest of the literature

- **Ensemble holography** [lit, abstract read: Aharony–Dymarsky–Shapere arXiv:2310.06012]: one Narain CFT
  is dual to Chern–Simons on one handlebody; the *average* over codes over `ℤ_k` (`k` prime) is dual to
  Chern–Simons summed over topologies, and at large `k` to "U(1) gravity". With `p ≈ 2^{255}` we are in
  that limit. **Semiclassical gravity describes the average; the prize is about one member** — the
  corpus's wall (143-A density, frozen REM, `THE_UNIFICATION.md` §6) in holographic form.
- **The landscape, literally** `[D]`. The admissible primes index a discrete set of rational CM points
  of `O(d,d;ℤ)\backslash O(d,d)/O(d)×O(d)`; 143-A's `2^{−101.7}` is the fraction of these vacua carrying
  a light ternary winding. §6's "cosmological prime" is no longer a metaphor: each prime *is* a toroidal
  string vacuum. (R46's kill of "`τ = i`" stands; its premise "no moduli" does not — §7.)
- **CM points attract degeneracies** [lit]: Moore's attractor points are CM (hep-th/9807087; established
  for `T²`, `K3×E`, false in general); Ahmed–Ruehle find Laplacian level crossings at CM points
  (arXiv:2304.00027). `THE_PHYSICS.md` §6 named the prize's genre as named-sample accidental
  degeneracy; string theory's evidence is that degeneracies *concentrate* at arithmetic points, and ours
  are arithmetic. A warning for the safety side, consistent with the attack side. `[D]`
- **p-adic strings** [lit]: Zabrodin's p-adic worldsheet is the Bruhat–Tits tree, as is Gubser et al.'s
  p-adic AdS bulk; the fold tower is its 2-adic branch. Fence: Gubser's boundary is *unramified*, our
  place `2` is *totally ramified*. And the p-adic string lives at our place `2`, which is closed, not at
  the prize prime, where (K) sits.
- **Freund–Witten** [lit]: `A_∞ ∏_p A_p = 1` for the Veneziano amplitude; §195.7 (archimedean energy
  summed over windings `=` the `2`-adic energy `Ω`) is a product formula of the same kind. `[D]`
- **String bits** [lit: Thorn and successors]: a closed chain of bits with harmonic potential is the
  discretised light-cone string — §195.1's ring of springs. The same models have **Galilean, not
  Poincaré**, invariance; Lorentz appears only in the continuum limit, which erases the `2`-adic content
  (`v_π(1−ζ^k) = 2^{v_2(k)}`). A standing contradiction with any "layer beneath strings" reading.
- **Global symmetries** [lit: Harlow–Ooguri]: none in quantum gravity; a boundary global symmetry is a
  bulk gauge symmetry. §3's `ℤ/2d` and Galois symmetries are therefore consistent with quantum gravity
  **as boundary data** — the crystal is a boundary theory, not a bulk vacuum.
- **Bosonisation** [lit]: in Miwa variables `t_n = p_n/n`, `E_T = \exp Σ(−1)^{k−1}p_kz^k/k` is the
  vertex-operator form of the boson–fermion correspondence; on one circle (§2) bosons and fermions are
  the same data. Candidate for partly discharging `G7` (the fermion debt); R50's fermions are
  sign-carrying amplitudes, these are exclusion fermions. `[C]`

## 7. Corrections

1. `[X]` **R65, "NOT AVAILABLE — Construction A needs a doubly-even self-dual binary code; blocked at the
   functor's domain".** False for the non-chiral route: KNO Thm 3.8 takes any code over `𝔽_p`
   (§3). Only the chiral route (`c ≡ 0 mod 8`) is blocked, and R65's residue finding (`σ = 1`) stands.
   lit_sweep34, written the same day, already had Yahagi's `𝔽_p` construction; the two were not
   reconciled.
2. `[X]` **lit_sweep34, "our object never leaves the finite field — no lattice lift involved".** The
   accident lattice `𝔭` of THE_UNIFICATION §2 / R349 *is* a Construction-A lift (§3), and §7a's primary
   route is a statement about its theta series (§5). The lattice route is the programme's route.
3. `[X]` **R46, the premise "this object has no moduli".** The verdict (our object is not *at* `τ = i`)
   stands. The premise does not: every layer is a point of a moduli space — the Narain space of §3–§4,
   with the prime as the coordinate that moves it (§6).
4. **Refinement of cs_anomaly (not a retraction).** "c mod 24 deliberately unclaimed" can be sharpened
   to "`c = 1` in the minimal realisation `V_{√nℤ}`" (§2), with the fence that modular data alone fix
   only `c mod 8`.

## Fences

§2–§3's `[P]` items are checked exactly (integers) or to `10^{−9}` (theta and characters) by the
harness; the theorems they instantiate are cited, KNO Thm 3.8 read in the primary text. §3's CM and
rationality remarks are consistency with the literature, not new results. §3's and §5's physical
readings, §4's proximity dictionary, and all of §6 are `[D]` unless tagged `[lit]`; nothing in them
bounds `δ^*`, closes (O2Z), (K) or Step B, or transfers a technique. The heuristic numbers of §3 are
Gaussian-heuristic, not counts. **The prize is not proved.**

## Sources

- Kawabata–Nishioka–Okuda, *Narain CFTs from qudit stabilizer codes*, arXiv:2212.07089 (Thm 3.8 read in full text).
- Alam–Kawabata–Nishioka–Okuda–Yahagi, *Narain CFTs from nonbinary stabilizer codes*, arXiv:2307.10581.
- Yahagi, *Narain CFTs and error-correcting codes on finite fields*, arXiv:2203.10848.
- Kawabata–Yahagi et al., *Unifying code/Narain CFT correspondences via lattices over cyclotomic integers*, arXiv:2410.12488.
- Aharony–Dymarsky–Shapere, *Holographic description of Narain CFTs and their code-based ensembles*, arXiv:2310.06012.
- Regev–Stephens-Davidowitz, *A reverse Minkowski theorem*, arXiv:1611.05979; Kominers, arXiv:2606.01347.
- Gukov–Vafa, *Rational CFTs and complex multiplication*, CMP 246 (2004); Moore, *Arithmetic and attractors*, hep-th/9807087; Ahmed–Ruehle, arXiv:2304.00027.
- Bruinier, *The Weil representation and Hecke operators for vector valued modular forms*, arXiv:0704.1868.
- Zabrodin, *Non-archimedean strings and Bruhat–Tits trees*, CMP; Gubser et al., *p-adic AdS/CFT*, arXiv:1605.01061.
- Freund–Witten adelic formula (see Vladimirov, LMP 27 (1993) 123); Thorn string bits (PRD 52, 5980); Harlow–Ooguri (reviewed in arXiv:2304.08512).
