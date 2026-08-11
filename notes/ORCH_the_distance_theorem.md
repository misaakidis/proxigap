# THE DISTANCE THEOREM: the distance-4 hypothesis is PROVED — and the same proof shows exactly why
# proving it does not win. **Theorem 39 (elementary, one line): any two distinct list elements have
# agreement sets meeting in `≤ k−1` points, so the list, in agreement/error-support coordinates, is a
# constant-weight code of minimum distance `2(t−k+1)` — exactly 4 when `t = k+1`, the shell.** So the
# distance-4 hypothesis of `ORCH_the_binary_reading.md` §3 is unconditionally true; Lemma 9's guard on
# that specific step is removed. **But the honest consequence is a confirmation, not a conquest: at
# BOTH the shell rung and the flagship, `t < √(nk)` — the SUPER-JOHNSON regime — so the packing bound
# this distance yields is vacuous (flagship) or `2^{244.6}`, 116 bits over budget (shell). Distance-4
# is real and does not close maximality, and now we know precisely why: at `δ*` every distance-based
# bound (Johnson, second-moment, packing) is in the regime where it dies.** What the theorem DOES buy
# is a certificate: **the tower theorem's exact arithmetic count `2^{243.66}` beats the best possible
# distance-4 packing `2^{244.64}` by exactly `log₂(u/(u−b+1)) = 0.978` bits — so the arithmetic bound
# is essentially optimal among distance-4 arguments, and the entire 116-bit gap to budget is ARITHMETIC,
# not combinatorial.** The pin's `Σ_{i∈B} i (mod u)` checksum is a **perfect hash** in the exact
# information sense: `I(B; h) = log₂ u` bits, no more. This note also consolidates the machinery the
# binary reading supplies, as a map.
#
# **BIT-GAIN 0.0000.** No bound moves. One hypothesis becomes a theorem; the reason it does not help
# is located and named.

*Round output. **[P]** proved, **[M]** measured this round (`experiments/distance_theorem.py`).
§5 lists what is not claimed. This note **retracts nothing** but **downgrades a hope**: the
one-bit packing collapse of the previous round is real only in a regime where the bound is already
vacuous.*

---

## 1. Theorem 39 — the distance is `2(t−k+1)` **[P] [M]**

**Theorem 39.** Let `w` be a received word and `Λ = Λ(w, δ)` its list at agreement `≥ t`. For distinct
`f, g ∈ Λ` with agreement sets `S_f, S_g` (`|S| ≥ t`), and error supports `E = [n] ∖ S`:

> `|S_f ∩ S_g| ≤ k − 1`, hence `|E_f Δ E_g| = |S_f Δ S_g| ≥ 2(t − k + 1)`.

*Proof.* On `S_f ∩ S_g` both `f` and `g` equal `w`, so `f = g` there. `f − g` is a nonzero polynomial
of degree `≤ k − 1`, hence has at most `k − 1` roots, so `|S_f ∩ S_g| ≤ k − 1`. Then
`|S_f Δ S_g| = |S_f| + |S_g| − 2|S_f ∩ S_g| ≥ 2t − 2(k−1)`, and complementation preserves symmetric
difference. □

**So the list, in error-support coordinates, is a constant-weight-`e` code (`e = n − t`) of minimum
distance `≥ 2(t − k + 1)`.** At `t = k + 1` — the shell, where the pin family lives — this is exactly
**4**, and the pin family attains it (Theorem 38). Verified [M]: on 4000 random distinct RS
codeword pairs at `n = 16, k = 8`, the maximum agreement was 5 `≤ k − 1 = 7`, and at a real `t = k+1`
instance the agreement sets have minimum symmetric difference exactly 4.

**This discharges the hypothesis.** `ORCH_the_binary_reading.md` §3 needed "every word's shell-list is
a distance-4 `B`-family" to make the Graham–Sloane packing bound apply. Theorem 39 proves it
unconditionally — and more, gives the exact distance `2(t−k+1)`, which is the classical Johnson
pairwise-intersection bound in support coordinates. Lemma 9 (supports ≠ words) no longer guards this
step: the distance statement is about supports and is true for them.

## 2. Why it does not win — the super-Johnson wall, from a clean angle **[M]**

A constant-weight code of distance `d` and weight `w` in `[n]` has size at most the packing bound, and
below the Johnson radius that bound is polynomial. **Both our rungs are above it.**

| rung | `n` | `k` | `t` | Johnson agreement `√(nk)` | regime |
|---|---|---|---|---|---|
| flagship | `2^{20}` | `2^{19}` | 528385 | 741455 | `t < √(nk)` — **super-Johnson** |
| shell | 256 | 128 | 129 | 181 | `t < √(nk)` — **super-Johnson** |

At the flagship the Johnson denominator `t² − nk < 0`: the bound is **vacuous** (this is banked
dead-end #1, second-moment saturation, re-derived). The raw combinatorial packing (each
`(I+1)`-subset in ≤ 1 member, `I = n − 2t + k − 1`) gives `2^{1013869}` — banked dead-end #2, off by
six orders of magnitude. At the shell rung the packing gives `C(256,126)/127 = 2^{244.64}`, **116 bits
over the `2^{128}` budget.**

> **So the distance-4 theorem is true and cannot close maximality, because `δ*` sits in the regime
> where distance / Johnson / second-moment / packing bounds are all either vacuous or hopelessly
> loose. Proving the hypothesis confirms the wall rather than breaching it.** This is the third
> independent arrival at that wall (after the second-moment and packing dead-ends) — now with the
> exact reason: `t < √(nk)`.

## 3. What it does buy — a certificate of arithmetic optimality **[P] [M]**

The one genuinely positive consequence. At the shell rung, compare the best distance-4 packing to the
exact arithmetic count:

| quantity | value |
|---|---|
| best distance-4 packing `A(256,4,127) ≤ C(256,126)/127` | `2^{244.639}` |
| tower-theorem exact count `C(256,127)/256` | `2^{243.662}` |
| **arithmetic advantage** | **`log₂(u/(u−b+1)) = 0.978` bits** |

> **The tower theorem beats the best possible distance-4 argument by 0.978 bits — so no
> combinatorial (distance-4 / Johnson / packing) argument can match the arithmetic count, and the
> arithmetic bound is optimal to within one bit among all such.** The entire 116-bit gap from
> `2^{243.66}` to budget `2^{128}` is therefore **arithmetic**, carried by the `1/n` lattice step
> that defines `δ*` — not combinatorial slack. This is why the program's whole apparatus (the pin,
> the `σ`-structure, the fold) was necessary: combinatorics alone provably tops out `0.978` bits
> above where the arithmetic lands, and both are `116` bits over budget.

## 4. The perfect hash, and the machinery the binary reading supplies

**The checksum is a perfect hash, exactly [P] [M].** `h : B ↦ Σ_{i∈B} i (mod u)` partitions the
weight-`b` words `C(u,b)` into `u` classes, each a pin family = a distance-4 code of size **exactly**
`C(u,b)/u`. In information terms, with `B` uniform on weight-`b` words:

> `H(B) = log₂ C(u,b)`, `H(B ∣ h) = log₂ C(u,b) − log₂ u`, `I(B; h) = log₂ u` — exact, no defect.

The hash extracts exactly `log₂ u = 8` bits and loses nothing — the operational meaning of the tower
theorem's exact equidistribution. A perfect hash on a constant-weight code whose buckets are all
optimal distance-4 codes: that is what the extremal family *is*.

**The consolidated machinery** (this round's requested map — each entry proved elsewhere, cited):

| lens | what the binary reading gives | where |
|---|---|---|
| **vectors** | support indicator `1_S ∈ 𝔽₂^u`; `σ_1` depth = first odd submask-moment | Thm 35 |
| **matrices** | the submask transform is the zeta matrix `[m ⊆ q]`, unitriangular over `𝔽₂` | Thm 34 |
| **tensors** | the `κ`-fold tensor `𝔽₂^{⊗κ}`; the RM/ANF transform is `κ` rank-1 XOR updates (butterfly) | binary rd §5 |
| **entropy** | checksum = perfect hash, `I(B;h)=log₂u` exactly; strata entropies 251.6 / 243.7 / 124.2 | §4 here |
| **angular** | which prime `𝔭 ∣ p` / which primitive root — a *gauge*, count-invariant | radial rd Thm 23 |
| **radial** | shell `v₂(i)` = trailing zeros = λ-depth `2^{v₂}`; the working window is pre-carry | radial Thm 24, binary §2 |
| **geometry** | Newton polygon over the λ-adic valuation; roots of unity on the slope-0 face | Newton rd §3 |
| **symmetry** | translation `ζ^{jc}`, Galois `⟨3⟩ ≅` pro-2 unit group, antipode = top-bit flip | sep rd §1 |
| **perfect hash** | `Σi mod u`, buckets = optimal distance-4 codes | §4 here |
| **combinatorics** | Graham–Sloane code; distance `2(t−k+1)`; carry-free = Boolean lattice | Thm 38, 39 |
| **antipodals** | closure ⟺ square word `w\|w` ⟺ ideal `(x^{u/2}+1)` over `𝔽₂` | binary rd §4 |
| **cosets** | `ℒ` representative = gauge; the `u` checksum classes = cosets of the pin | radial Thm 22, §4 |
| **fields** | odd char forced (`2^m−1` odd); one ramified prime; residue field `𝔽₂` makes units `≡1` | sep §4, bitmask §3 |

The through-line: **every one of these is a statement about the `κ` bits of the index register**, and
the three group laws on those bits — carry-addition (`ℤ/2^κ`), XOR (`𝔽₂^κ`), lattice (`∧`) — are the
three faces the program keeps rotating between. The distance theorem is the combinatorics face; the
carry principle is the bridge to the arithmetic face; the perfect hash is the entropy face.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** Theorem 39 (distance `2(t−k+1)`, exactly 4 at the shell); the arithmetic-optimality
certificate (`0.978`-bit advantage of the tower count over any distance-4 packing); the perfect-hash
identity `I(B;h) = log₂ u`.

**Measured [M]:** `|S_f ∩ S_g| ≤ k−1` on 4000 codeword pairs; the min-distance-4 census; the
super-Johnson check at both rungs; the packing and entropy figures.

**Not claimed / honestly downgraded:**
- **that proving distance-4 closes or advances maximality — it does not.** `δ*` is super-Johnson at
  every rung, so the packing bound is vacuous or 116 bits loose. The previous round's "within one bit"
  reading is correct *arithmetically* (§3) but useless *as a bound* (§2), and I am marking that
  distinction rather than letting the one-bit figure read as progress toward budget;
- that any combinatorial argument can reach `2^{128}` — §3 proves the opposite: distance-4 tops out
  `0.978` bits above the arithmetic, which is itself `116` bits over budget;
- any char-2 field result; any change to `ω_m`, the MCA count, or the non-aligned sector;
- that the `2(t−k+1)` distance helps in the sub-Johnson regime relevant to other RS problems — it is
  the classical Johnson bound and adds nothing new there.

**Method note.** The request was to prove a hypothesis, and the proof took one line — but the honest
work was computing what the proof *buys*, which is a confirmation of a wall and a certificate of
arithmetic optimality, not a bound. Proving the thing you were asked to prove and then reporting that
it does not help is worth more than a proof that quietly overstates its consequence. The one-bit gap
is real; it is one bit above a number that is itself hopeless, and saying so is the result.
