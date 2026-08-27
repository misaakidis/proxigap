# SYNTHESIS — THE ODD TOWER (R544–R572): what is proved, what one law remains, and the exact state of its proof

**2026-08-27. The operative consolidation of the horizon-route campaign** — supersedes the open
lists of `HANDOFF_THE_HORIZON_ROUTE_20260826.md` and the roadmap of R560; `CHAIN.md` (B147–B174)
remains the ledger of record. Everything here is banked; citations are CHAIN items.

---

## I. The state in one paragraph

The safety half of the prize reduced to the **eigenline residue** — one two-equation system on
pairs of pair-free configurations — and the campaign has (a) **closed it outright at every
conductor ≤ 64, all masses** (B166, B167: theorems with finite certificates), (b) **classified
its solution space completely** at every conductor (sheets must be *circular* — sine-monomials —
by the proved 3-only law, B168), and (c) discovered and localized the **mod-3 incompatibility
law** (B172): the residue's two congruences are individually satisfiable mod 3 but *never
jointly* — measured exhaustively at two scales, cross-validated by two implementations. One
statement stands between here and the unconditional closure of the odd program's char-0 side:
**prove that law.** Its proof is in progress and fully reduced to explicit sine identities on
finitely-generated families (B173, B174). Everything else — the per-prime dichotomy, the
certificate architecture, the paper spine — is derived and waiting on bookkeeping.

## II. The theorem ledger of the arc

| result | item |
|---|---|
| Offset-1 windows forced-pinned; census = pure `2^s`-staircase, zero dust; answer rung is interior-only | B147 |
| Syzygy calculus (complete decision procedure, gl.dim 1); mass-6 middle closed; **total rigidity `m ≤ 7`, every conductor** | B148, B151(i) |
| Descent = Berlekamp–Massey (carry = connection polynomial); copy/pinch/free trichotomy; `Res(A_e,A_o) = ±∏(t_i+t_j)` | B149(i), B150(ii) |
| **Good reduction away from 2** (discriminants have 2-power norms) ⟹ the dichotomy exact for every split prime; TIV = the entire prime-dependence | B150 |
| Terminal spectrum: all remaining char-0 content at **conductor 256, mass ≤ 128** — the TIV's arena | B151 |
| **The teleport** (sheet split): `j = 2` closed at every mass and conductor in five lines | B152 |
| `j = 3` reductions: Newton descent, mass sieve (`m ≡ 2 (4)` only), ambiguity propagation, norm-difference identity (odd masses dead) | B153, B154 |
| The odd machine for all `j` (partition parity, orbit recurrences, norm ladder) | B155 |
| Ambiguity classification: circular ∪ small-`𝔟`; Sierpiński→Hilbert dictionary | B156 |
| The elementary mechanism: exact ×2/×3 dynamics; primes `−1, 2, 3`; ternary = orbit space; margin = `3 < 4` | B157 |
| Odd = new part; the theta line (`χ² =` tautological twist); (φ,Γ)-identification | B158 |
| Moore/TIV/injectivity = min ternary weight of cyclotomic codes | B159 |
| κ-ladder = digit stream of the **Fermat quotient** `Ψ_3`; sub-`h` rungs sign-blind | B160 |
| Pell/Proth: `η` = the floor's unit group; ladder-prime law; certificate dictionary (order + Fermat-quotient nondegeneracy) | B161 |
| Base camp: norms telescope as iterated Pell forms; floor coordinates `(±ζ_8^a, η^m, w_8^e)`; certificate = finite Pell box | B162 |
| **The sine calculus** (one function, three laws) — the whole apparatus compiles into it | B163 |
| Eigenline residue = the circularity criterion (two quadratic moments circular); floor endgame solved; sign channel closed-form | B164 |
| Mod-3 collapse (`C_A ≡ −x²`): residue sheets 3-clean; archimedean face = signed additive energies | B165 |
| **`j = 3` closed at conductor 32, all masses** (356K-pair certificate) | B166 |
| **`j = 3` closed at conductor 64, all masses**; 3-only law confirmed on 43M encodings | B167 |
| **THE 3-ONLY LAW PROVED** (two-line coefficient argument; `π_3` realizes) ⟹ residue sheets circular everywhere | B168 |
| Circular family = a tower of **Pell conics** (torus orbits over the base camp) | B169 |
| The terminal system in closed form: two equations in two ternary vectors (`D`, `σ_3`, `ζ`) | B170 |
| Route B products: Ψ-ratio theorem (one shared `R`), Fermat-quotient logarithm `L` | B171 |
| **THE MOD-3 INCOMPATIBILITY LAW** (measured, two scales, two implementations; correction owned) | B172 |
| Arcsine identity `Λ(s(c)) = −ζ^c` exact; Eisenstein kernel; Witt-2; **pure products die on the mass sieve** | B173 |
| Dirichlet-kernel calculus: `Λ(D_α) = ζ^{2j+c}s((α−1)c)s((α+1)c)/s(c)^4`; the `Δ`-invariant | B174 |

## III. The mechanism stack (bottom to top)

1. **The sine calculus** (B163): `s(a) = 1 − ζ^a` under L1 (lowbit valuation), L2 (distribution:
   sines norm to sines), L3 (odds act by index multiplication).
2. **The machines** (B152–B155): sheet split + Newton ⟹ every odd cell becomes a semilinear
   eigenline equation on the theta line.
3. **The classification** (B156, B165, B168): ambiguity ⟹ circular — proved via Parseval, the
   mod-3 collapse, and the two-monomial form of `√−2`.
4. **The parametrization** (B162, B169): circular = Pell-conic tower over `η`'s ladder.
5. **The law** (B172–B174): the residue dies mod 3 — the ×2/×3 core visible at the tower's own
   prime, in the equations' *joint* refusal.

## IV. The one remaining char-0 object: the mod-3 incompatibility law

**Statement.** For circular sheets at residue masses (`α, β ≥ 3`, `α+β ≡ 2 (4)`, `≥ 10`), the
congruences `e_3(A) ≡ −ζe_1(A)e_2(B)` and `e_3(B) ≡ −ζ^{−1}e_2(A)e_1(B)` (mod 3) never hold
simultaneously. **Evidence**: exhaustive at conductors 16 and 32 (E-matches 128/9,728; joint 0);
re-derives the closed theorems. **If proved**: Route B is unconditional — terminal `j = 3` and,
via B155, the odd residues close at every conductor with no computation.

**Proof state** (B173–B174): the system per `𝔽_q`-component is fully explicit — `Λ`-values are
sine-rationals via the **arcsine identity** and the **collapse identity**; torsion is
`L`-invisible; `Ψ_3` is Witt-2. Strata: pure products **dead** (2-power masses fail the sieve);
odd-mass sheets are **ratio words** led by Dirichlet kernels (explicit `Λ`, `Δ`); remaining work:
(1) the odd-mass classification (kernel-generated — conjectural), (2) kernel-pair insolvability
(the `(3,7)`/`(5,5)` templates, by the same collapse manipulations), (3) the even-mass
merge/cancel calculus. Unspent levers: mirror-parity across the two components; Kummer/Bernoulli
identification of the `κ`-sums.

## V. The per-prime side (quarantined, derived)

The dichotomy is exact for every split prime with the TIV as the entire prime-dependence (B150);
the certificate architecture is Pell-rank + finite Pell box + small-prime checks +
Fermat-quotient nondegeneracy (B162) — and B172 shows the *same* Fermat-quotient layer carries
the char-0 rigidity. The named prime's check remains a finite computation, per R537's honest
final form.

## VI. Bookkeeping (independent of everything above)

The **assembly write-up** (values + staircase on the completed descent, B151 item 2) is the
program's longest pole and blocks nothing mathematical; the paper spine is fixed (B149): bridge →
regular base → resolution-by-fold with one discriminant → staircase → dichotomy.

## VII. Corrections ledger of the arc (all owned in their rounds)

Weight floor refuted (B156, counterexample `(1−ζ)(1+ζ²)`); the incomplete K3 in the syzygy
calculus (B148); the Pell-twist slip in the conic verification (B169); the `gcdex` unpacking bug
whose artifact briefly claimed the wrong mod-3 law (B172 — caught by the value-set diagnostic,
corrected, cross-validated); R569's earlier uncommitted claim superseded by the true law.

## VIII. The roadmap, in order

1. **Prove the mod-3 law** (§IV's three steps) — closes Route B, hence terminal `j = 3`, hence
   the odd program's char-0 residues.
2. **The `j = 5, 7` factoring verifications** (B155's program) — routes the higher odd cells
   into the same law.
3. **The assembly write-up**, then the paper.
4. **The named prime's certificate** (finite; independent).

**The prize is not proved.** The distance, as of R572: one mod-3 law (in explicit reduction),
one bookkeeping document, one finite per-prime computation, and writing.
