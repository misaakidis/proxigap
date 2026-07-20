# Prize-face attempt: R₃ as n-torsion on a fixed 4-fold — effective Laurent closes char 0 at uniform order

*2026-07-20, coordinator's own attempt. Tags honest; no closure claimed. One candidate new
banked-able lemma (Thm L below), one sharp identification of the residual's depth.*

## 1. The reformulation [THM, elementary]

Let V ⊂ 𝔾_m^6 be the 4-fold {Σaᵢ = Σbᵢ, Σaᵢ² = Σbᵢ²} (fixed, defined over ℚ, degrees (1,2)).
Then μ_n^6 = V's ambient torus n-TORSION, and

    R₃(μ_n) = #(V ∩ tors_n),   excess = #(V° ∩ tors_n),

V° = V minus its torsion-coset special locus. The special locus is exactly the paired
(bᵢ = a_{σ(i)}) subtori plus antipodal cosets — this is the Lean-banked
`ConverseBase.vanishing_iff` classification, i.e. the char-0 locus is ALREADY fully
determined in the corpus. So: **the prize face is effective toric Manin–Mumford
(Laurent's theorem) mod p for one explicit 4-fold, at torsion order n ≍ √p.**

## 2. [Candidate THM L — new to the corpus, cite-able] Uniform order bound in char 0

By effective Laurent (Beukers–Smyth 2002; Aliev–Smyth 2012, "Solving algebraic equations
in roots of unity": the number of maximal torsion cosets on V ⊂ 𝔾_m^k is bounded by an
explicit function of deg V and k alone), there is an ABSOLUTE constant N₀ = N₀(V) — computable,
independent of n and p — such that every char-0 torsion point of V° has order ≤ N₀. Hence

    **for all n > N₀:  char-0 excess = 0 EXACTLY.**

This is strictly stronger than the banked per-n finiteness (`deltaN_finiteness.md`): not
"finitely many bad p per n" but "the exceptional torsion has absolutely bounded order."
It cleans the accident-prime picture: for n > N₀, EVERY excess solution mod p is a genuine
mod-p accident (both forms nonzero in ℤ[ζ_n], both ≡ 0 mod 𝔭) — there is no char-0
contamination at any prize-relevant n. TODO next session: verify the Aliev–Smyth statement
applies verbatim (V is not a hypersurface — apply to each form / use their subvariety
version), compute/bound N₀ for V, and Lean the n > N₀ vacuity if feasible.

**Lit verification (Sweep #23):** Aliev–Smyth Thm 1.2 applies directly to general
subvarieties with max degree \(d=2\), \(n=6\) — **[FOUND]**. Order bound \(N_0\) is
**algorithmically effective** (cyclotomic factors from resultants) but not packaged as a
small explicit integer; \(N_{\mathrm{tor}}(6,2)\) is astronomical (\(c_1(6)=6^{187500}\cdots\)).
See [lit_sweep23_Laurent_GCD.md](lit_sweep23_Laurent_GCD.md). Mod-\(p\) two-form GCD
analogue of Levin/CZ: **[NOT FOUND]**; Silverman NYJM 2004 shows FF char-\(p\) GCD is
*large* — blocks naive FF→mod-\(p\) transfer.

## 3. Why the residual is deep [assessment]

For n > N₀ the excess counts ζ ∈ tors_n with 𝔭 | F₁(ζ) AND 𝔭 | F₂(ζ), both nonzero in
ℤ[ζ_n]. Two independent divisibilities would give excess ≲ n⁵/p² ≍ √p ≪ n³ — the truth
mechanism. Exploiting BOTH conditions unconditionally is a **mod-p two-form GCD problem**:
the number-field/function-field analogue is the Corvaja–Zannier/Levin GCD theorem
(gcd(F₁(ζ),F₂(ζ)) small), whose proofs need Schmidt subspace / Vojta-type inputs with NO
mod-p analogue. This explains, in a fourth language (after pointwise/signed/moment/lag),
why the face resists: it is a torsion-point instance of Vojta-adjacent GCD arithmetic.
CZ's s^{11/3} record IS the pairwise-resultant shadow of this; the corpus's "resultant
circular for fixed p" verdict is the same wall.

## 4. Net

No closure. Delivered: (i) the Manin–Mumford reformulation with the special locus already
Lean-banked; (ii) Thm L candidate — uniform-order char-0 vacuity via effective Laurent,
one literature verification away from banking; (iii) the residual identified as mod-p
two-form GCD (Vojta-adjacent), unifying the CZ record and the accident-prime picture.
Follow-ups: verify+bank Thm L; recompute the average-over-p direction (brainstorm G) with
Thm L's uniform N₀ replacing the lossy per-n set S_n; FF-model version of the GCD statement
(Levin's GCD theorem IS proved over function fields — direction I sharpened).
