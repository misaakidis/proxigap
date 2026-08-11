# THE ANTI-CLINGING ATTACK: the direct assault, executed. The wall is not crossed — but it is stormed to
# its foundation, and the foundation is now visible. **Theorem 44 (the ideal reformulation): the accident
# set at `(p, ω)` is the ternary slice of the degree-1 split PRIME IDEAL `𝔭_ω = (p, x−ω)` of
# `R = ℤ[x]/(x^{u/2}+1) = ℤ[ζ_u]` — because `ω` has order exactly `u`, it is a root of `x^{u/2}+1 mod p`.
# Anti-clinging = "split-prime ideals of the 2-power cyclotomic ring obey the Gaussian heuristic for
# ternary points, uniformly in `p`."** Four consequences proved and all VERIFIED EXACTLY at `u = 16`:
# **Theorem 45 (orbit quantization):** ideals absorb `±x^j`, so accidents come in negacyclic orbits of
# size dividing `u` — measured: every orbit at every tested prime has size exactly `16 = u`, and every
# banked count (`384, 64, 32, 16`) is a multiple of `u`, explained. **Theorem 46 (conjugate disjointness
# = de-fielding):** for `p² > max Norm` the `u/2` conjugate accident sets are pairwise disjoint and
# `(u/2)·N(p) = #{v : p ∣ Norm(v)}` — the wall becomes a statement about ONE fixed integer list, no field
# in it; the threshold is SHARP in the data (overlaps exist at `p = 17 < 49 = √2401`, `M = 2560 < 3072`;
# equality ten-for-ten above). **Theorem 47 (all-minima balance + strict floor):** every `v ∈ 𝔭` has
# `‖v‖₂ ≥ p^{1/m}` — ALL successive minima are `≥ p^{1/m}`, and the accident weight floor `w ≥ p^{2/m}`
# is STRICT. **Theorem 48 (no perfect accidents / spectral roughness):** a flat-spectrum (perfect
# negacyclic autocorrelation) ternary accident forces `p ∣ w^{m/2}`, hence `p ≤ w ≤ m` — impossible; so
# every accident has `Σ_i(s_i − w)² ≥ m` (autocorrelation Parseval + integrality) — measured min `2.00`,
# always `≥ 1`. **And the decisive negative — Theorem 49 (the three counterexamples): anti-clinging is
# FALSE one structural step away in every direction.** Arbitrary linear form: `R ∼ p/3`
# (`w = e_0`). Order-1 (`ω = 1`): `R ∼ p/√m` (zero-sum ternary words). Sub-maximal even order `d < u`:
# `R ≳ p·3^{−m/2}` (ternary multiples of `x^{d/2}+1` — `2^{151}`-sized clinging at prize scale). **Only
# at maximal order — where the minimal polynomial is `x^m + 1`, height 1, and no sparser relation exists
# — does the counterexample factory shut down. The prize's smooth 2-power domain is not a convenience:
# it is the UNIQUE configuration where anti-clinging can be true, and it is true by the thinnest possible
# margin of structure.**
#
# **BIT-GAIN 0.0000. The `O(1)` is not proved — the honest outcome of a direct assault on a named open
# problem. What the assault produced: the exact algebraic object the bound lives on (split-prime ideal
# lattices), the proof that every layer of structure is load-bearing (generic → `p`, subgroup → `√p`,
# ideal → `O(1)` true-but-unproved), the de-fielded form (one integer list), and the sharp verified
# structure theorems 44–49.**

*Round output. **[P]** proved here, **[M]** verified exactly (`experiments/anticlinging_attack.py`,
`u = 16`, all `3^8` vectors, exact norms, ten primes). Executes "prove the loop never clings — attack the
anti-clinging bound directly" on `ORCH_the_anticoncentration_wall.md` / `ORCH_the_information_reading.md`.*

---

## 0. What "directly" honestly yields

The target is `R(p, ω) = N·p/3^{m} = O(1)` uniformly over admissible `(p, ω)` (`m := u/2`). This is the
program's named Katz-level wall; a complete proof was not expected from one round and did not happen. The
direct assault instead did what a direct assault can do: force the problem to reveal *which* structure the
truth rests on, prove the reachable structure theorems, and convert the statement into its final algebraic
form. Everything below is proved or measured; §5 states what remains.

## 1. Theorem 44 — the ideal reformulation **[P]**

`ω` has order exactly `u = 2m` in `𝔽_p^*`, so `ω^m = −1`: `ω` is a root of `x^m + 1 mod p`. Hence the
evaluation map `v(x) ↦ v(ω) mod p` factors through the ring `R = ℤ[x]/(x^m+1) ≅ ℤ[ζ_u]`, and

> **`v` is an accident at `(p, ω)` ⟺ `v ∈ 𝔭_ω := (p, x−ω)`, the degree-1 prime of `R` above the
> (completely split) `p`. So `N(p, ω) = #(𝔭_ω ∩ T)`, `T` = nonzero ternary vectors, and anti-clinging
> reads: *a split-prime ideal lattice of the 2-power cyclotomic ring contains at most
> `O(max(1, 3^m/p))` ternary points.***

(The power basis `1, x, …, x^{m−1}` is a ℤ-basis, so nonzero ternary `v` is nonzero in `R`; there are no
char-0 kernel vectors — every mod-`p` vanishing is an accident.) As a lattice, `𝔭_ω` has determinant `p`
and `𝔭_ω = p·Λ_w^*` for the rank-one lattice `Λ_w = ℤw + pℤ^m`, `w = (1, ω, …, ω^{m−1})` — the winding
lattice of the film. The film/net incidence problem and the ideal ternary-point problem are the same
object viewed from the two ends of the transference duality.

**The Gaussian envelope [P+M].** `|φ(θ)| = |1+2\cos 2πθ|/3 ≤ e^{−3‖θ‖²}` (verified on a grid, 0
violations), so `|R − 1| ≤ Σ_{t≠0} e^{−3D(t)}` with `D(t) = Σ_j ‖tω^j/p‖²` = squared distance from the
film point to the net. Anti-clinging follows from the metric entropy bound `#\{t : D(t) ≤ L\} ≪ e^{cL}`,
`c < 3` — the geometry-of-numbers form of the wall. The toolbox officially switches: from Weil/Deligne
(blocked — the ternary box is not algebraic over `𝔽_p`; completing it costs the `√p`) to lattice point
counting in ideal lattices.

## 2. Theorem 45 — orbit quantization **[P + M]**

`𝔭_ω` is an ideal: `v ∈ 𝔭_ω ⟹ ±x^j v ∈ 𝔭_ω`, and `±x^j` acts on coefficients by signed negacyclic
shifts — **ternary-preserving**. So the accident set is a union of `⟨x⟩`-orbits, each of size dividing
`|⟨x⟩| = 2m = u`.

> **Measured:** at all ten primes, every orbit has size exactly `u = 16`; the counts `N = 384, 64, 64,
> 32, 32, 16, …` are `24, 4, 4, 2, 2, 1` full orbits. The banked quantization `N ∈ u·ℤ` (noticed as raw
> data in the wall round) is now a theorem with its mechanism: `ω_m` (the orbit count) `= N/u`, and the
> anti-clinging constant is `C = u·(\text{orbit count})·p/3^m` — the honest unknown is the orbit count.

## 3. Theorem 46 — conjugate disjointness: the wall de-fielded **[P + M]**

The `m` primes above `p` are `𝔭_{ω_1}, …, 𝔭_{ω_m}` (one per order-`u` root). If a ternary `v` lies in
two of them, `p² ∣ Norm(v)`. But `|Norm(v)| ≤ (‖v‖₂²)^{m/2} ≤ m^{m/2}` (AM–GM on the conjugate
magnitudes + Parseval). So for **`p > m^{m/4}`** the conjugate accident sets are pairwise disjoint and

> **`m·N(p) = M(p) := #\{v ∈ T : p ∣ \mathrm{Norm}(v)\}`.**

**Measured, sharply:** at `u = 16` the ceiling is `\max|Norm| = 2401` (attained; below `m^{m/2} = 4096`),
threshold `√2401 = 49`. At `p = 17 < 49`: overlaps exist — `M = 2560 < 3072 = m·N`. At all ten primes
`> 49`: `m·N = M(p)` **exactly** (512 = 512, 256 = 256, 128 = 128, …). The theorem's threshold is not
loose bookkeeping; the data saturates it.

**Consequence.** At prize scale (`p ≥ 2^{252} > m^{m/4} = 2^{224}` at `m = 128`), the wall has **no field
left in it**: it is the statement that no single large prime divides unusually many members of the *fixed*
integer list `\{\mathrm{Norm}(v) : v ∈ T\}` — `3^{128}` integers, each `≤ 2^{448}`, list written down once
and for all. First moment (Thm 43): the *average* multiplicity over admissible `p` is `2^{−26.5}`. The
wall: the *max* multiplicity is `≤ C·u·\max(1, 3^m/p)`. Mean vs max on one explicit list of integers —
the quantifier barrier in its terminal costume.

## 4. Theorems 47–49 — what the truth rests on **[P]**

**Theorem 47 (all-minima balance; strict floor).** Every nonzero `v ∈ 𝔭` has `\mathrm{Norm}(v) ≥
N(𝔭) = p`, so by AM–GM `‖v‖₂ ≥ p^{1/m}` — **all** successive minima of `𝔭` are `≥ p^{1/m}`. For ternary
`v` this is the weight floor `w = ‖v‖₂² ≥ p^{2/m}` (the banked window's lower edge, now an ideal-norm
inequality), and by Theorem 48 the floor is strict.

**Theorem 48 (no perfect accidents; spectral roughness).** Let `s_i := |σ_i(v)|²` (negacyclic spectrum),
`w = \mathrm{wt}(v)`. If the spectrum is flat (`s_i ≡ w`: perfect negacyclic autocorrelation), then
`\mathrm{Norm}(v) = w^{m/2}`, and `v ∈ 𝔭 ⟹ p ∣ w^{m/2} ⟹ p ∣ w ⟹ p ≤ w ≤ m` — impossible for
`p > m`. So no accident is perfect; and since the autocorrelations `A_k` are integers with
`Σ_i (s_i − w)² = m·Σ_{k≠0} A_k²` (Parseval on `v·v^*`), every accident obeys

> **`Σ_i (s_i − w)² ≥ m`** — the spectrum of an accident is quantifiably rough. **Measured min: `2.00`**
> (primes 97, 577), always `≥ 1` per-coordinate-average, confirming with slack. Via quantitative AM–GM
> this makes the weight floor strict: `w > p^{2/m}` (the correction is explicit and tiny — structural,
> not bit-moving, and reported as such).

**Theorem 49 (the three counterexamples — every layer is load-bearing).** Anti-clinging **fails** one
structural step away, in all three directions:

| structure retained | adversary | clinging ratio `R` |
|---|---|---|
| arbitrary linear form `w` | `w = e_0` (`v_0 ≡ 0 \bmod p`) | `∼ p/3` |
| all-nonzero `w`, order 1 | `ω = 1` (zero-sum ternary words, central trinomial) | `∼ p/\sqrt{m}` |
| subgroup of sub-maximal even order `d < u` | ternary multiples of `x^{d/2}+1` (exact kernel: `ω^{d/2} = −1`) | `≳ p·3^{−m/2}` — `≈ 2^{151}` at accident-rung scale |
| **maximal order `u = 2m` (the prize domain)** | minimal polynomial is `x^m+1`: height 1, degree `m` — **no sparser relation exists**; the factory shuts | `O(1)` **[M]**, unproved |

The generic det-`p` lattice can hold `3^{m−1}` ternary points (`R ∼ p/3`); the subgroup structure buys
the additive-energy `√p`; only full ideality — equivalently, maximal multiplicative order, equivalently
the irreducibility of `x^m+1` — leaves no sparse-relation adversary standing. **Each provable rung of the
banked history consumed exactly one layer: trivial → `p`, subgroup → `√p`, ideal → `O(1)` (true,
measured, open).** This also re-derives, from the code side, why the paper's domain is smooth 2-power:
one order-drop and the list bound is false by `2^{151}`.

## 5. The frontier, stated exactly

What remains is single and explicit: **bound the number of full negacyclic orbits of ternary vectors in a
split-prime ideal `𝔭 ⊂ ℤ[ζ_u]`, uniformly in `p`** — equivalently, the max multiplicity of a large prime
in the fixed norm list. Three honest observations about its difficulty:

- **It sits adjacent to standing cryptographic assumptions.** "Ideal lattices of prime norm behave like
  the Gaussian heuristic for short vectors" is the (heuristic) basis of Ring-LWE/NTRU parameter setting —
  *assumed*, not proved, in a literature that has attacked it for two decades. Our statement is
  existence-counting rather than algorithmic, so no formal implication either way — but the
  neighborhood is a calibrated warning.
- **Completion costs exactly the wall.** The ternary box is defined over `ℤ`, not `𝔽_p`; every route
  that completes the sum (Weil, Deligne, GRH-effective analogues) pays `√p` at the door. Burgess-style
  amplification, the classical way past incomplete sums, needs one long interval to shift
  multiplicatively; our box is `3^m` points spread as `m` microscopic per-coordinate intervals of size
  `3` — the amplifier has no room to act coordinate-wise. A "Burgess for negacyclic boxes" is the
  missing technique, named.
- **The provable rungs end at `√p` for a reason** (Theorem 49): every tool that sees only the subgroup
  layer is *correctly* stuck at `√p`, because at that layer the statement is as false as `√p` allows one
  step down. A proof of `O(1)` must consume the irreducibility of `x^m + 1` in a way no current per-`p`
  tool does.

## 6. Standing

**BIT-GAIN 0.0000.** The `O(1)` remains open; nothing above moves `δ*` or the list bound.

**Proved [P]:** Theorem 44 (ideal reformulation + Gaussian-envelope/metric form); Theorem 45 (orbit
quantization, `N ∈ u·ℤ`, `ω_m = N/u`); Theorem 46 (conjugate disjointness above `p = m^{m/4}`,
de-fielding `m·N = M(p)`); Theorem 47 (all-minima `≥ p^{1/m}`, strict weight floor); Theorem 48 (no
perfect accidents; `Σ(s_i−w)² ≥ m`); Theorem 49 (the three counterexamples; each structural layer
load-bearing).

**Measured [M]:** all of Thms 45–48 verified exactly at `u = 16` over ten primes — orbit sizes all `16`,
disjointness threshold sharp (fails at 17, exact equality at all ten above 49), roughness min `2.00`,
envelope 0 violations.

**Not claimed:** the anti-clinging bound itself, in any form; that the crypto adjacency transfers any
result; that the strict-floor correction has quantitative bite; any bound on the orbit count beyond first
moment. The direct attack's deliverable is the terminal form of the problem, not its solution.

**Method note.** "Attack directly" on a wall this old cannot honestly promise a breach; what it can do is
what happened: the problem, pressed hard, collapsed through three equivalent costumes (character sum →
lattice count → ideal ternary points → prime multiplicity in one integer list) and surrendered six
structure theorems, a sharp threshold, and a proof that its own domain hypothesis is the unique one under
which it can be true. The wall now has one face, one name, and a measured truth value. That is what
storming a wall and not taking it looks like, recorded without decoration.
