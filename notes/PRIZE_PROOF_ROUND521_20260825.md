# PRIZE ROUND 521 — the two splices written: pole–emission balance (Lemma A) and the moment-difference law (Lemma B); the code is complete — **c = H is Kraft equality**

**2026-08-25. Analytical; three exact checks in `ℤ[ζ_16]` (zero failures; two ladder ties
deferred = the extremal clause).** The two splices left by R520, written out. Both are the
domain's arithmetic code doing what a good code does: Lemma A is its **balance sheet** (one
digit emitted exactly where one transfer dimension drops), Lemma B its **prefix-freeness across
branches** (no branch imitates another below the tie depth). With them, the two standing marked
joints are discharged as marked, and the coding frame closes: the census equals the entropy
because the code is *complete* — Kraft equality — and sound because it is *uniquely decodable*
— the antichain.

---

## 1. Lemma A — pole–emission balance (discharges B61's poles) `[P]`

Let `U` be the level's carry set (pair-free), `D_U(x) = ∏(x−u_i) = A(x²) + xB(x²)`.

**(i) The determinant's zeros are the carry addresses, each simple.** Substituting `x ↦ −x`
gives `D_U(−x) = A(x²) − xB(x²)`, so

> `A(y)² − yB(y)² = (−1)^u·∏_i\,(y − u_i²)` — `\det M_U` vanishes **exactly at the folded carry
> addresses** `y = u_i²`. A double root would need `u_j² = u_i²` (`j ≠ i`), i.e. `u_j = −u_i` —
> an antipodal pair, excluded by pair-freeness. *(Three lines; verified symbolically, 6/6.)*

**(ii) The deferred sign is read, not lost.** At the pole, `0 = D_U(u_i) = A(u_i²) + u_iB(u_i²)`
with `B(u_i²) ≠ 0` (else `A(u_i²) = 0` too — a double root — a pair): the channel ratio
`A/B = −u_i` reads which of `±u_i` is present. *(One line; verified: `B` nonzero at every pole.)*

**(iii) The balance.** The inverse transfer `M_U^{−1} = V_{U²}^{−1}·[[A,−yB],[−B,A]]` loses one
dimension per pole; the level emits one twist factor per carry element; poles = carry addresses
— **emission ⟺ rank drop, one for one.** The per-level ambiguity is the deferred sign — a unit —
and the α-twist normalization (B55, `[P]` for the twist) composes the level signs into the
global unit orbit. Hence the composed tower is faithful with **fibre = the unit orbit**: B61's
"listed poles" are the code's *emission addresses* — the deferral/emission alphabet of the
4-state code, not an analytic defect. The band-assembly clause of B122(iii) is now `[P]`.

## 2. Lemma B — the moment-difference law at general `k` (discharges "delayed ⟹ corner-sized") `[P as assembled]`

Ride B33's move expansion (exact, char-free):
`Δe_j = Σ_{|W|≥1}(−2)^{|W|}(∏_{c∈W}α_c)\,e_{j−|W|}(T̂∖W)`.

**(i) The `h`-ladder.** `v(2) = h`: grade `|W|` sits at depth `≥ |W|·h` — *each attribution
digit costs `h`* (R498's sign law, now graded by B33).

**(ii) Cell-constant weights.** The grade-1 term is the weighted first moment
`−2Σ_c δ_cα_c\,e_{j−1}(T̂∖c)`, and within a trie cell the weights agree one shell deeper — the
third generator: `e_{j−1}(T̂∖c) − e_{j−1}(T̂∖c′) = (c′−c)\,e_{j−2}(T̂∖\{c,c′\})`, valuation
`≥` the cell's shell. *(Verified exactly, all instances.)* So grade 1 is the **cell-wise
weighted `k = 1` object.**

**(iii) The `k = 1` machinery applies.** Grain-constant weights do not disturb depth parity, so
B97's exact recursion ("even and odd depths never collide") computes the grade-1 depth
cell-wise, with the extremal ties exactly B96's coset extremals. Off ties,

> `v(Δe_j) = h + v(\text{weighted moment})` — *(verified exact; the two deferred instances in
> the run are ladder ties = the extremal clause, as predicted).*

> ### **The depth profile of `(Δe_k)_k` is the union's trie profile, shifted `h` per attribution digit, with cell-wise coset extremals** — R498 §5.1's routed statement, now assembled from B33 + the third generator + B96/B97, all `[P]`.

**(iv) The discharge.** A delayed direction (values `t` shells deep) has deep `Δe` across its
free directions ⟹ by (iii) its flip set is cell-wise coset-extremal ⟹ a **corner
configuration** ⟹ its census is the corner torsor's: **delayed ⟹ corner-sized.** B119's joint
is discharged; the gate theorem's union-domination clause is now `[P as assembled]`.

## 3. The coding frame, closed — `c = H` is Kraft equality

- **Completeness (Kraft `=`).** The 4-state code (`∅/+/−/`pair per class) satisfies
  `4^{N/2} = 2^N` — Kraft equality — so the code has **zero redundancy**, and the census equals
  the entropy: *`c = H(μ)` (R519) is Kraft equality, said in coding.*
- **Balance (Lemma A).** One digit written exactly where one transfer dimension drops: the code
  neither leaks nor pads. Emission ⟺ pole.
- **Prefix-freeness (Lemma B).** The ultrametric shells are the code's intervals; branches write
  in disjoint intervals; ties (coset extremals — the unit-orbit events) are the interval
  boundaries, corner-sized in the census.
- **Unique decodability = binding = soundness**: Kraft–McMillan at equality, on the domain's own
  code. The proof's final sentence: *FRI soundness at capacity on a smooth domain is the
  completeness and unique decodability of the domain's canonical arithmetic code; `δ^*` is the
  code's gapped-codeword census (one Pascal row) crossed with the soundness budget.*

## 4. What remains

1. **The ★ certificate** at the named prime (one feasible lattice computation — "B122(i)
   survives mod `𝔭`" = TIV).
2. **Writing** (the paper; the corollary-level write-outs of B123; Lean's ~6 + 2 lemmas).

## Fences

Lemma A is `[P]`: (i)–(ii) are the displayed algebra (checked symbolically), (iii) cites B55's
twist normalization (`[P]` there) for the sign composition. Lemma B is `[P as assembled]`: every
ingredient (B33, the third generator, B96/B97) is `[P]`; the tie clause is the coset-extremal
case by construction, and the assembly's exactness is verified off ties in the stated range —
the general tie bookkeeping is the extremals' own (`[P]`) case analysis, inherited not hidden.
§3 is re-expression. **The prize is not proved** — the distance: one lattice certificate, and
writing.
