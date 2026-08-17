# THE PRIZE — ROUND 267 (analytic): the Green-function / character-bound literature, priced against the 3.2 bits — **zero leverage, for a nameable reason (the companion slice is a conjugation transversal: character averaging gets no purchase — Law 9 again)**; Katz/family-Chebotarev degenerates too (types, not locations); Bézout gives a valid-but-loose `2^{112}`; and the round's sharpest finding: **the landing count is arithmetically constant — `Z(F̄_p) = Z(F_p)`, a geometric degree — so point-counting variation is unavailable *in principle*.** The toolbox census is now complete: fourteen literatures, each dead at a named joint

**2026-08-18.** Instruction: price the finite-reductive-group literature against the 3.2 bits.
Priced — definitively, and negatively, with the reason recorded at each door.

---

## 1. The pricing, door by door

**(a) Frobenius formula / Deligne–Lusztig / Green functions: dead — the transversal
obstruction.** The order-locus indicator expands over irreducible characters, so
`\#(𝒞 ∩ V) = Σ_χ a_χ Σ_{g∈V} χ(g)` needs character sums over the slice. But companion
matrices meet each conjugacy class **exactly once** — `V` is a transversal of conjugation, and
`χ` restricted to companion matrices is just a function of the characteristic polynomial: the
expansion lands verbatim back on char-poly counting. Character theory's power is conjugation
averaging; a transversal has none to give. (This is Law 9 — the detector sees conjugation, the
slice sees coefficients; severed — wearing its fourth costume after mean-one, place
separation, and the Musin decoupling.)

**(b) Gluck / Larsen–Shalev character ratios: inapplicable** — they bound `χ(g)/χ(1)` for
mixing/products, not transversal-slice sums.

**(c) Katz monodromy / family Chebotarev: dead — types, not locations.** Big-monodromy
equidistribution controls *factorization types* (Frobenius classes) along families; the
landing condition is a *root-location* condition (roots in a fixed 128-set), which no Galois
class function expresses.

**(d) Bézout / degree theory: valid, 78 bits loose.** The remainder equations
(`x^{128} \bmod P`) have coefficient-degrees `≤ 96`; seventeen of them give
`N_{33} ≤ 96^{17} ≈ 2^{112}` — unconditional, and the only *new* unconditional bound the
toolbox produced.

## 2. Theorem 267-A (proved, small and sharp) — arithmetic constancy

Every `F̄_p`-point of the landing scheme `Z = \{(c,k₁) : P_{c,k₁} \mid x^{128}−1\}` is
`F_p`-rational (its roots lie in `μ_{128} ⊂ 𝔽_p` and the bijection determines the parameters
rationally):

> ### `Z(F̄_p) = Z(𝔽_p)`: the landing count **is a geometric degree** — zero-dimensional always (`≤ C(128,33)` subsets), with no arithmetic variation whatsoever. Consequence: Lang–Weil, point-counting fluctuation, and every "average over `p`"-style discount are unavailable **in principle** for the given-fiber count — the problem is exactly as hard as computing one degree of one explicit scheme, which is what "given-instance" has meant all along. ∎

## 3. The toolbox census — complete

Fourteen literatures priced across the campaign, each dead at a named joint: Delsarte LP and
SDP (one loop short — the τ₅ class); function-field abc/Ailon–Rudnick (support ≥ degree);
Moosa–Scanlon F-sets (Frobenius trivial at split primes); hypergraph containers
(supersaturation = the wall in contrapositive); Subspace/BCZ (no growing parameter at fixed
level; honest on the tower); Baker/S-unit (effective — *alive* for the sporadic certification,
R260–261); BMZ/Laurent (structure — *alive* for char 0, spent); ESS (constants beyond reach,
superseded by Baker at our scope); Ritt/Pakovich (classifies the exceptions — spent); Green/DL
+ character ratios (transversal obstruction — today); Katz monodromy (types vs locations —
today); Bézout (loose but real — today). **Alive and spent: three. Dead at a joint: eleven.
The joints are four costumes of one severance.**

## 4. Status — the honest terminus of the pricing program

```
Downstairs residual:  ≈ 3.2 bits (grade ±1.5 across the summed ledger — an exact-arithmetic
                      pass could move it either way), at ς ∈ [35,45], per resonant word,
                      general nodes; = the geometric degree of one explicit 0-dim scheme.
Paths remaining:      (i) the given-instance finite computation (the count IS a degree —
                      computable; it merges with the campaign's one shared residual);
                      (ii) the pinned-model measurement (computation-day: verify the
                      3.2-bit ledger at small levels);
                      (iii) a fifteenth toolbox.
Everything else:      as R264–266 + the session synthesis.
```

## Fences

(a)–(c) are structural verdicts about proof shapes, argued from the displayed obstructions —
not impossibility theorems; (d) and 267-A are proved. The `±1.5`-bit grade caveat on the
residual is itself part of the pricing: at this width, the ledger's Stirling noise is
comparable to the claim, and the *first* consumer of any future effort should be the exact
ledger pass, not a new bound. **The prize is not proved. The pricing program is finished:
fourteen doors, eleven closed with their reasons engraved, three opened and emptied — and
behind the last wall, three bits that are, provably now, not a counting problem at all but
one number: the degree of one scheme at one prime, waiting to be computed or out-thought.**
