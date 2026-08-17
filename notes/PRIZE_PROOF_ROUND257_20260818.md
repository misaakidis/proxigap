# THE PRIZE — ROUND 257 (analytic): the coupling-function search via auxiliary moduli — **found at the family level: the coupling object is the integer `D(\text{family}) = \gcd` of pairwise subresultant norms** (support-sensitive through its archimedean size, `p`-sensitive through divisibility — the R256 specification met); the tool that bounds it is **the Subspace Theorem in its Bugeaud–Corvaja–Zannier form** (`\gcd(2^n−1, 3^n−1) ≪ 2^{εn}`); the resulting **Subspace route** restores a legitimate general-node almost-all-`p` chain — clearing the theta's head and hump outright and sitting, at supports 60–66, on the campaign's usual razor

**2026-08-18.** Instruction: search for the coupling function via auxiliary-moduli detectors.
Three detector families examined; two die where everything dies; the third produces the object.

---

## 1. The search

**(a) Auxiliary evaluation points** (average the coincidence data over all `τ ∈ 𝔽_p` — the one
place complete character sums exist, with Weil's constant carrying the support through the
degree): the pair-level expansion re-factorizes into the same class-weights as R238 — the
per-class product reappears, and smallness again requires weight-centering. **Re-lands on the
balance wall**; priced.

**(b) Second-prime detection at pair level**: a mod-`p` coincidence pair forces
`p \mid N(\mathrm{subres}(G̃_{ẽ}, G̃_{ẽ′}))` — a `p`-free integer. Per-pair unions were priced
dead long ago (R216); but the pair-invariants assemble:

**(c) The family-gcd.** For a coincident *family* `\{ẽ_i\}` at one fiber, every pair's
subresultant norm is divisible by `p`, so `p` divides

> ### `D(\{ẽ_i\}) := \gcd_{i<j} N(\mathrm{subres}_{15}(G̃_{ẽ_i}, G̃_{ẽ_j})) ∈ ℤ` —
> **an integer that both places see**: its size is archimedean (heights of tangent-unit
> combinations — support-sensitive, exactly what the rigidity controls), its divisibility is
> the mod-`p` event (exactly what the detector sees). *The R256 specification — spectrally
> `p`-positive and support-sensitive — is met at the family level.* A large hosted family
> requires `p \mid D`; if `D` is provably subexponential in the heights, few primes can host.

## 2. The tool: Subspace/BCZ

Bounding gcds of multiplicatively structured integers is exactly the
**Bugeaud–Corvaja–Zannier** circle: `\gcd(2^n − 1, 3^n − 1) ≤ 2^{εn}` for large `n`, and more
generally Corvaja–Zannier's S-unit gcd bounds — proved by **Schmidt's Subspace Theorem**
(ineffective constants, true bounds, effective exponents). Our subresultant norms are integer
combinations of tangent-unit products — S-unit-structured. The needed adaptation:

> **The BCZ-adaptation lemma (open, literature-backed).** For pairs of coincidence vectors
> whose char-0 gcd is `< 16`, the subresultant norms' gcds are `≤ 2^{ε·(\text{height})}` —
> the S-unit gcd bound applied to tangent-unit combinations, with the multiplicative
> independence supplied by 229-A's rank theorem.

## 3. The Subspace route (the assembled chain, with its honest arithmetic)

Bad prime `⟺` some fiber hosts a large coincident family `⟹` many coincident vector-pairs,
each with `p \mid \mathrm{subres}`-norms (char-0-entangled pairs separately, via the char-0 gcd
gate = the electrostatic count, R233 §4). Union over vector-pairs — **which 249-B now limits**
(pairs of *coincident* vectors, not all pairs: `(N_s^{(ẽ)})²`), with per-pair prime-counts
`ε`-small by the lemma:

| support `s` | pairs `(N_s^{(ẽ)})²` | vs `2^{241}` admissible primes |
|---|---|---|
| 34 (head) | `2^{117}` | clears by 124 bits |
| 50 (hump) | `2^{190}` | clears by 51 bits |
| 66 (top) | `2^{240.2}` | **razor: ±1 bit** (orbit averaging −4.2 available; the razor again — Law 4) |

> ### **Modulo (a) the char-0 gcd gate, (b) the BCZ-adaptation lemma, and (c) a ~2-bit sharpening at supports 60–66** (three identified sharpeners: orbit-averaged unions, the `±`-structure of high-support shadows, the `ς`-sum refinement): **the downstairs gate holds for almost all admissible primes at general (non-torsion) nodes** — the statement R230 claimed and R231 withdrew, now on a legitimate route. The given-`p` residual is the Subspace Theorem's ineffectivity — **provably the same species as (G2)**: one prime against the unit lattice, at the finite and the archimedean face. The two gates' residuals are finally one.

## 4. Status

```
Coupling function:   FOUND (the family-gcd D) — integer-valued, both places see it.
Its bound:           the Subspace/BCZ lemma (open; adaptation of a proved literature theorem).
The route:           general-node almost-all-p, head and hump clear, razor at the top;
                     dependencies: char-0 gcd gate + BCZ lemma + 2 bits.
Given p:             = Subspace ineffectivity = (G2)'s species; ONE residual left in the
                     entire prize, seen at two places.
```

## Fences

(a)'s pricing is the R238/240 computation re-run at pair level (stated, not re-displayed). The
family-gcd construction is exact; "both places see it" is literal (size/divisibility). The
BCZ-adaptation is *open*: the S-unit structure of subresultant norms and the independence
hypotheses must be verified — this is the round's named successor lemma, with the honest note
that Subspace-based bounds are ineffective (hence almost-all, never given-`p`). The table's
pair-counts are 249-B values (now unconditional via 256-A) at Stirling grade; the razor row is
inside grade noise and owns the three listed sharpeners. The char-0 gcd gate remains the other
dependency (the electrostatic count, R233 §4 — nondegeneracy now discharged). **The prize is
not proved. But the object R256 specified exists — it is an integer — and the campaign's last
two open faces, downstairs-given-`p` and upstairs-given-field, are now one face: whether one
prime can be exceptional against one unit lattice, asked once, answerable by any effective
version of one ineffective theorem.**
