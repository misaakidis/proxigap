# THE PRIZE — ROUND 234 (analytic): the independence-count round becomes a **place-separation audit** — the `𝔮`-adic ladder proves the **char-0** gcd gate and cannot touch mod-`p`-only coincidences (233's machinery re-scoped); the general-node mod-`p` width corrects **37 → 48 bits** (avoidance is vacuous off torsion); in the plus column: **234-A, the fold proof of Lam–Leung** (±-free branch sums never vanish — the electrostatics is nondegenerate) and **234-B, the depth-pricing principle** (breaching the linear regime costs its own depth in conditions)

**2026-08-17.** Attempting R233 §4's independence count forced two prior questions — *which place
does the ladder constrain?* and *what exactly is the mod-`p` width?* — and both answers correct
the record before any count can be trusted. The corrections lead; the theorems follow.

---

## 0. Correction 234-0 — two scope repairs

**(a) 37 → 48.** R231 §3 quoted the general-node width from the `2^{105.2}` packing figure —
but that figure spends node-root avoidance (226-A), which is **vacuous when the nodes are not
torsion** (`K ⊂ μ_256` avoids non-torsion points automatically and no universe pairs are
removed). The honest general-node bound is the `±`-free packing `2^{116.2}` (R226-C step 1
only), so the mod-`p` general-node gate is **48 bits wide**, not 37. (Whenever all 16 node
roots are torsion the tangent chain closes the fiber outright — the 105.2 figure belongs to a
stratum that no longer needs it.)

**(b) The ladder's place.** R232–233's congruence ladder lives at the ramified prime `𝔮` of the
*coefficient field* — it constrains **characteristic-0** root coincidences of the `G_K`. A
mod-`p` co-planting forces `p`-divisibility of subresultants — an event at the *split* prime
`p`, orthogonal to the `𝔮`-adic tree. **The two places do not speak**: no `𝔮`-adic condition is
implied for pairs whose gcd exists only mod `p`. R233's machinery therefore targets — and, when
its count is finished, will prove — **the char-0 gcd gate (R215 §4)**, not the mod-`p` gate.
R233 §4's "37 bits = an independence count" claim is re-scoped accordingly: the independence
count closes the *char-0* gate; the mod-`p` general-node gate is untouched by it.

## 1. Theorem 234-A (proved) — the fold proof of Lam–Leung, and nondegeneracy

**Claim.** A vanishing sum of `2^k`-th roots of unity is a `ℤ`-combination of antipodal pairs
`ζ^a + ζ^{a+2^{k−1}}`. *Proof by the fold*: split the sum by exponent parity,
`Σ = E(ζ²) + ζ·O(ζ²)`; since `[ℚ(ζ):ℚ(ζ²)] = 2` with basis `{1, ζ}`, both halves vanish
separately; induct down the tower; at the base a vanishing `Σ±1` pairs up. ∎

> ### Corollary (nondegeneracy of the electrostatics): a `±`-free configuration has **no
> vanishing branch sum** — every residue `r_b` of 233-B is nonzero, every sinking depth is
> finite, and the root tree of `S_K` is completely determined at finite depth. The crystal's
> antipodal pairs are *exactly* the Lam–Leung kernel: the unique way to make branch sums
> vanish is the known attack.

(The distribution relation, the pairing kernel, and Lam–Leung are now visibly one lemma — the
fold — seen in the unit group, the subset algebra, and the vanishing-sum problem.)

## 2. Theorem 234-B (proved) — depth pricing

A configuration whose branch sum reaches `𝔮`-depth `D` satisfies, level by level in the
chain-ring filtration `𝔽₂[u]/(u^{2^k})`, at least `D`-grade independent `𝔽₂`-linear conditions
(each depth level is one more vanishing of an explicit partial-sum reduction). Hence
configurations that *breach* the linear regime of 233-A (`D ≳ 128`) pay `≥ 128`-grade
conditions — far beyond any budget's needs:

> ### the linear-regime boundary is **priced, not feared**: in any counting application, depth-`D` structure costs `D` bits whether or not the electrostatic approximation still resolves it. ∎

## 3. The mod-`p` general-node gate, stated plainly (the standing wall)

What it is: for every `p` and every 16-point `S ⊂ 𝔽_p` off the torsion locus, at most
`2^{68}`-grade `±`-free split `K` have `S ⊆ roots(Ḡ_K)` — equivalently, split points of
`p`-dependent linear families: **N4′, the terminal species, as always (Law 6).** Proved:
`2^{116.2}` (packing). Surviving routes, priced:

1. **`p`-uniform counting** — 48 bits of per-element/per-pair structure valid at every `p`;
   after this round's audit, no unspent structure of this kind is identified (avoidance was the
   last, and it was torsion-bound).
2. **Torsion-forcing** — prove budget-critical fibers *must* have torsion nodes; would hand the
   whole gate to the tangent chain. No mechanism identified; nothing in `Λ = ℓ∘G` constrains
   the apolar roots' arithmetic. The one asymmetry: the marked point `y₀` *is* forced torsion —
   a possible seed for a future forcing argument, recorded.
3. **The `p`-uniform fold recursion** (192-A holds mod every `p`) with *joint* multiplicity
   control — R201's no-go says per-term fails; the joint structure (two fibrations) remains
   the only compliant shape.

## 4. What the char-0 gcd gate is worth (so the R233 count stays funded)

With the char-0 gate (pairwise `deg gcd ≤ 15`): char-0 `N₁₆ ≤ 1 +` (`g₁₇`-branch); the
given-field mod-`p` statement acquires a witness format (finite, astronomically large — the
R216 pricing stands as the reason this does not yield almost-all); and every torsion-node fiber
is already closed without it. The count of R233 §4 remains the right next analytic task *for
the char-0 half*, now with 234-A guaranteeing its conditions are nondegenerate and 234-B
capping its regime bookkeeping.

## 5. Status

```
TORSION-NODE fibers (all known attacks):  CLOSED (tangent chain, char 0 + almost all p).
CHAR-0 gcd gate:                          electrostatic machinery complete (233 + 234-A/B);
                                          independence count = the open task; nondegenerate.
MOD-p GENERAL-NODE gate:                  48 bits (corrected), p-uniform; = N4′; three routes,
                                          none currently armed. THE standing wall.
UPSTAIRS:                                 unchanged.
```

## Fences

234-0(a) is arithmetic on R226-C's own steps; (b) is a scope statement — it retracts one claim
of R233 §4 ("the 37 bits are now an independence count": true only of the char-0 gate) and
nothing else of R233, whose theorems are char-0 statements and stand. 234-A's induction is
complete (the basis step `{1, ζ}` over `ℚ(ζ²)` is the standard degree-2 freeness); the
corollary uses `±`-freeness exactly at the pairing kernel. 234-B's per-level independence is
the chain-ring filtration's freeness — grade-stated, one tabulation owed. §3's route pricing is
assessment, not theorem. **No bound moved. The prize is not proved. The wall, named without
decoration: split points of `p`-dependent pencils — 48 bits, at every prime, with the fold
recursion and its joint multiplicity structure as the only compliant tool left standing.**
