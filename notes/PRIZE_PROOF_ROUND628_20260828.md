# PRIZE ROUND 628 — **THE PROTOCOL DICTIONARY, COMPLETED**: the safety proof read against FRI / AIR / DEEP / Merkle, with the three missing entries supplied — **the carry IS the DEEP-ALI quotient** (`K = Ẽ₃ div v_Ω`, proved), **the DEEP query is a node of the DUAL ball tree** (and the `⟨3⟩` sampler has ZERO entropy — R599's filter in protocol coordinates), and **THE CERTIFIER LAW**: the kill class is the ternary shadow of the half-ball the defect *avoids*, `ρ ≡ 3·H̄ (mod 2^{a+1})` — one law replacing the four regime-specific value laws, with the root corollary "the root certificate fires ⟺ the defect pair is maximally separated ⟺ `ord_{y=1}(Ẽ₃) = h`", verified at `h = 16/32/64/128` with zero exceptions

**2026-08-28. The requested comparison, carried to a deliverable.** The safety side (R586–R627) was
already written in fused protocol language — "FRI = register halving, AIR = carry transition, the
valuation is a Merkle tree with TieMin as the hash" (R586, R608). This round *audits* that
dictionary against the literature, finds **three entries missing** (the ALI quotient, the DEEP
query, the batching layer), supplies two of them as theorems, records the third as a proved
**impossibility**, and cashes the DEEP entry for the campaign's open **value unification**.
Verification: `experiments/r628_ring.py`, `r628_deepali.py`, `r628_cert.py`, `r628_root.py`,
`r628_wrap.py`, `r628_certlaw.py`. Everything is digital/ultrametric — no masses, no counting
against an archimedean place, no residues at other primes.

---

## 1. The dictionary, audited `[P where marked; terminology otherwise]`

The campaign's objects, against [BBHR18a] (FRI), [Hab22] §5 (DEEP-ALI, AIR), [BGKS20] (DEEP),
[BCS16] (the Merkle/commitment layer), [BCIKS20] (batching / proximity gaps).

| protocol component | the campaign's object | status |
|---|---|---|
| evaluation domain `D` | `μ_{2h}` — the positions; the ball tree `ℤ/h` | exact |
| the FFT/FRI fold `p(X) = A(X²) + X·B(X²)` | the merge split `F_U(t) = F_A(t)F_B(ζt)`; `X = F_A·A_B(ζ't²)`, `Y = t F_A B_B(ζ't²)` (R586 §3) | **exact** (`[P]`, R586) |
| AIR: one local algebraic relation per row | the three-input adder's carry transition `c_{d+1} = ⌊(b_d + c_d)/2⌋` (R608 §2) | **exact** (`[P]`, R608) |
| Merkle commitment | the valuation tower: `v = TieMin(a,b) = 2min(a,b) + [a=b]` over the integer coordinates (R586 §2) | **exact — and unconditional** (§6) |
| **vanishing polynomial `v_Ω`** | *(was missing)* `v_Ω(y) = y^h − 1 = (y+1)^h = w^h` | **supplied, §3** |
| **the ALI quotient `h = P/v_Ω`** | *(was missing)* **the wrap vector `K`** (§3b; *not* the node carry `κ₂`) | **supplied, §3 `[P]`** |
| **the DEEP out-of-domain query `z ∉ D`** | *(was missing)* a **node `(g, ρ)` of the dual ball tree** | **supplied, §4–§5** |
| batching / random linear combination | *(absent, and provably so)* | **impossibility, §6** |
| soundness error, query count | *(no analogue: the statement is `∀`, not a protocol)* | terminology only |

The fence of R608 §4 stands and is repeated: **the STARK reading is exact terminology, not an
analogy, and no soundness theorem is imported by it.** What §3–§5 add are identities and measured
laws that are true in the campaign's own ring; the protocol names are the coordinates that found
them.

## 2. What the literature has that the campaign did not: DEEP `[survey]`

[BGKS20] introduced **DEEP — Domain Extending for Eliminating Pretenders**: the verifier samples
one point `z` *outside* the domain `D`, the prover supplies the value there, and the check runs on
the **point-evaluation quotient** `(f(x) − v)/(x − z)`. The effect is stated in the paper's own
words: the answer "forces it to choose one codeword from a list of pretenders". Formally it turns
a *list*-decoding obligation into a *unique*-decoding one. [Hab22] §5.1 gives the shape the
campaign needs — **algebraic linking**: functions satisfy a constraint on `Ω` **iff** the
composition polynomial is divisible by the vanishing polynomial `v_Ω(X) = ∏_{x∈Ω}(X−x)`, and the
protocol then works with the **quotient** `h(X) = P(X)/v_Ω(X)` (or, [Hab22]'s preference,
Plonk-style with a **selector**: `s(X)·P(X) ≡ 0 mod v_Ω(X)`, no division).

That is exactly the campaign's situation. Layer 3 produces a **list** — the co-ball habitat, plus
R627's spurious monomial solutions — and layer 4 eliminates the members **one stratum at a time**,
with a different value law per regime (`3c` at the bottom, `3μ` in the middle, R614's `u + 2ε` at
scale 1, the accounting ladder at the top). *List, then eliminate pretenders, one by one.* The
question this round asks is what the DEEP move is here, and whether it collapses that case
analysis. §3 supplies the algebraic-linking form; §4 identifies the out-of-domain direction; §5
collapses the case analysis.

## 3. THE UNWRAPPING — the safety statement in ALI form `[P; verified exhaustively at h = 8, 16]`

Let `S ⊆ ℤ/h` (`h = 2^κ`) and define the **unwrapped record**, an honest polynomial with *integer*
exponents — no cyclic reduction:

> ### `Ẽ_j(S)(y) := Σ_{T ⊆ S, |T| = j} y^{Σ T} ∈ ℤ[y]`, `deg Ẽ_j ≤ j(h−1)`.

`e_j(S) ∈ 𝔽₂[ℤ/h]` is its image mod `(y^h − 1, 2)`. Since `y^h − 1 = (y+1)^h` in `𝔽₂[y]`:

> ### **(3a) The collision condition is a divisibility by the vanishing polynomial.** `e₃(S) = 0` in `𝔽₂[ℤ/h]` ⟺ `v_Ω | Ẽ₃(S)` mod 2 ⟺ `ord_{y=1}(Ẽ₃(S) mod 2) ≥ h`. *(Verified on all 219 supports at `h = 8` and all 65,399 at `h = 16`: zero exceptions.)*

This is [Hab22] §5.1's algebraic linking, verbatim, with `Ω = μ_h` and the composition polynomial
`Ẽ₃`. It is worth one sentence why the *quotient* has content here: `deg Ẽ₃ < 3h` while the
divisor has degree `h`, so the "rate" of the linked problem is `1/j`; `j = 1, 2` are the
degenerate rates (a degree-`< h` polynomial divisible by `(y+1)^h` is zero), and **`j = 3` is the
first rate at which the question is not vacuous** — the campaign's terminal `j` is the ALI rate.

> ### **(3b) THE CARRY IS THE ALI QUOTIENT `[P]`.** Divide with remainder over `ℤ`: `Ẽ₃ = v_Ω·Q + δ`, `deg δ < h`. Then the campaign's **wrap vector** — `K_r = #\{T : Σ T ≡ r (h), ⌊Σ T/h⌋ odd\} mod 2`, the quantity `Kr` of every kill computation since R610 (a *different* element from the node carry `κ₂ = f² + e₂`, which both go by "carry" in the arc's vocabulary) — **is the image of `Q` in `𝔽₂[ℤ/h]`**: `K_r = Σ_j Q_{r+jh} mod 2`.

*Proof.* Write `Ẽ₃ = Σ_{r,q} c_{r,q} y^{r+qh}`. Matching coefficients in `(y^h−1)Q = Ẽ₃ − δ` gives
`Q_{r+qh} = −Σ_{q'>q} c_{r,q'}`, so `Σ_q Q_{r+qh} = −Σ_{q'} q'·c_{r,q'}`, whose parity is exactly
`K_r`. ∎ *(Verified: 1,200 random supports at `h = 8,16,32` and the full habitat at `h = 16, 32`;
zero mismatches — `r628_deepali.py`.)*

So the object the campaign has been carrying since R608 under the name *carry*, and reading in
every second-digit computation, **is** the object [Hab22] §5.1 calls `h(X)`, the quotient the DEEP
method commits to. Two immediate consequences, both simplifications:

- **The socle identity `[P]`.** `Z = 1 + x + … + x^{h−1} = (x^h+1)/(x+1) = w^{h−1}`: the "deep-line
  defect" `λ·Z` of the universal node equation is **not a separate object — it is the top digit of
  the filtration**, and `σ₃(f) = f·κ₂ + λZ` reads `σ₃(f) ≡ f·κ₂ (mod w^{h−1})`. *(Verified `h = 4…128`.)*
- **`λ` is a coordinate artefact `[P]`.** In *support* coordinates the node equation is exact with
  no defect at all: Newton mod 2 gives the identity `e₃ = σ₃(f) + f³ + f·e₂` for every `S`, so
  `e₃ = 0 ⟺ σ₃(f) = f·κ₂` with the **node carry** `κ₂ := f² + e₂`, `λ = 0`. *(Verified: 900 random supports at
  `h = 8,16,32`; whole habitat at `h = 16/32/64`.)* The `λZ` of R619–620's **co-form** is the
  complementation constant `1 + |M| + C(|M|,2)`, not a feature of the node.
- **The selector form `[P]`.** [Hab22]'s division-free preference transfers: with `f = w^v u`,
  `u·κ₂(f) = τ^v·σ₃(u)` in `R/w^{h−v}` — R627's unit equation with the division removed.
  *(Verified on the whole habitat at `h = 16/32/64`.)*

## 4. WHERE "OUTSIDE THE BOX" IS, IN A TOTALLY RAMIFIED DOMAIN `[P] + [measured]`

DEEP needs a point outside `D`. **In this domain there is none, in the field direction.** In
characteristic 2 with `h = 2^κ`, `v_Ω = (y+1)^h`: the evaluation domain `μ_h` is not `h` points
but **one point of multiplicity `h`**. That is the whole reason the campaign's ring is a chain ring
`𝔽₂[w]/w^h` and not a product of fields, and it converts the protocol's geometry into arithmetic
exactly:

> ### **FRI's `h` queries at `h` domain points become the `h` digits of one `w`-adic filtration.** Sampling is replaced by digit-matching; this is why the safety proof is a filtration argument and not a probabilistic one, and why "FRI = register halving" (R608) is an identity rather than a metaphor.

Two candidate out-of-domain directions exist, and they behave oppositely.

**(4a) The scalar/unramified direction is empty `[P]`.** The node equation `σ₃(f) = fK` is defined
over the prime field and its solutions are `𝔽₂`-rational; extending scalars to `𝔽_{2^m}` adds no
constraint. There is no big field to sample from — which is the same fact as §6's
no-batching impossibility.

**(4b) The out-of-domain direction is the DUAL tree, and the sampler is `×3`.** The second-digit
system `[LIN]` is indexed by `r ∈ ℤ/h` — the *output* addresses, not the support. A kill
certificate is a subset of those equations whose word-columns cancel and whose constants sum to
`1`; every certificate found in the campaign (R610's ladder, R612, R614's gap class, R621/624's
fibers, R625's window) is a **coset** `\{r ≡ ρ (mod g)\}`, `g = 2^t`. So:

> ### a kill certificate is a **node `(g, ρ)` of the DUAL ball tree**, and evaluating it is the DEEP query — one out-of-domain position `ρ`, read at scale `g`.

And the sampler that produces `ρ` is `×3` — the map that defines the equation. Every measured value
law is a **ternary shadow** (R624 `3c`, R625 `3μ`, and §5's law). But the entropy of that sampler
is zero:

> ### **(4c) ZERO SAMPLING ENTROPY `[measured, zero exceptions]`.** The habitat is `⟨3⟩`-stable and the certificate set is `⟨3⟩`-equivariant: `CERT(3S) = 3·CERT(S)`, node by node. *(32/32 at `h = 16`, 176/176 at `h = 32`.)*

That is **R599's Galois-equivariance filter restated in protocol coordinates**: *sampling at `ρ` and
at `3ρ` carry the same information.* DEEP therefore **cannot** be imported here as a soundness
amplifier — repeating the query buys nothing. What it can be imported as, and is, is a **normal
form**: there is one canonical out-of-domain position per member, and §5 says what it is.

## 5. THE CERTIFIER LAW — the value unification `[measured: h = 16, 32, 64 exhaustive; h = 128 sampled; zero exceptions]`

Fix a habitat member `S = ℤ/h \ (B \ P)`: `B = β + 2^aℤ` a ball of scale `a`, `P = \{p, p'\}` a pair
inside **one** half-ball `H` of `B`, `H̄ = B \ H` the other half-ball, `t = v₂(p'−p) ≥ a+1`.

> ### **THE CERTIFIER LAW.** At dual scale `2^t`:
> 1. the **kernel classes** are exactly the `2^{t−a}` classes of the window `ρ ≡ 3β (mod 2^a)` *(R625's kernel window theorem, re-verified)*;
> 2. the class `ρ = 3β + 2^a·j` has **value `j + hb (mod 2)`**, `hb` the half-ball index — so exactly **half** the window certifies;
> 3. hence the **certifiers are exactly `ρ ≡ 3x (mod 2^{a+1})`, `x ∈ H̄`** — the **ternary shadow of the half-ball the defect avoids**.

*(Verified 32/32, 176/176, 832/832 at `h = 16, 32, 64` and 80/80 sampled at `h = 128`, on each of
the three clauses independently — `r628_certlaw.py`.* **Clause 1 is R625's theorem; clauses 2 and 3
were proved in R629** — `notes/PRIZE_PROOF_ROUND629_20260828.md`, `experiments/r629_lemmas.py`.)

This is the campaign's open **value unification** (handoff §IV items 2 and part of 1), as one
statement with no regimes. Its corollary is a second one:

> ### **THE ROOT COROLLARY `[P; proved in R629 §7]`.** Summing the whole window gives `2^{t−a−1} mod 2`, so the **root** certificate (`g = 1`: the sum of all `h` equations — R610's accounting ladder) fires **exactly when `t = a + 1`**, i.e. exactly when the defect pair is *maximally separated inside its half-ball*.

In closed form the root certificate is two bits and nothing else:

> ### `columns cancel ⟺ C(m−1,2) even` (automatic: R616's mass sieve `m ≡ 1,2 mod 4`); `value = C(m,3)/2 + Q(1)`, where **`Q(1)` is the augmentation of the ALI quotient** — the wrap parity `W = #\{T ⊆ S : ⌊ΣT/h⌋ odd\} mod 2`.
> On the habitat `C(m,3)/2` is even at every conductor `[measured]`, so **the root kill is the single bit `W`, and `W = [t = a+1]`** `[proved in R629 §7; measured at four conductors here]`.

And the same dichotomy is visible in the ALI quotient's *depth*, which gives a third equivalent
form and a new invariant:

> ### **`ord_{y=1}(Ẽ₃) = h` ⟺ the root certificate fires ⟺ `t = a+1`** `[measured member-wise, 40/40, 192/192, 864/864]`. Off that case the excess `ord_{y=1}(Ẽ₃) − h` takes only the values `\{2, 4, 5\}`, at every conductor.

**What this supersedes.** One law now covers what four did: R610/R612's accounting ladder *is* the
root case; R614's gap-class certificate `g = 2^{v₂(v−u)}` *is* clause 3 at scale `2^t`; R621/R624's
complement-class fibers over `3c` and R625's middle-scale `3μ` *are* clause 3 at their scales. In
particular:

- **The complement class no longer needs R624's machinery.** `S = ℤ/h \ \{c, c+h/2\}` is killed by
  the **root** certificate: `C(h−3,2)` is even for every `h = 2^κ ≥ 8` (`(h−4)/2` is even) `[P]`,
  `C(h−2,3)/2` is even (R615, `v₂ = 2` exactly) `[P]`, and `W = 1` `[measured: 8/8, 16/16, 32/32,
  64/64 at `h = 16…128`]`. **Handoff open item 3 — the flagged partition count
  `δ_{h/2}(e₃(I)) = −(h²−4)/12` — is therefore off the critical path**: it belongs to R624's finer
  certificate, which is no longer the cheapest one available.
- **A search rule falls out**: *always take the coarsest certificate first.* The coarsest scale is
  `g₀ = 1` when `t = a+1` (and for the degenerate two-element ball), and `g₀ = 2^t` otherwise —
  verified 40/40, 192/192, 864/864 over the habitat including its degenerate class.

**The DEEP reading, stated with its fence.** Clause 3 says the kill position is determined by the
defect and lies in the shadow of the half-ball the defect *does not occupy*; clause 2 says a
uniformly random window class certifies with probability exactly `1/2`. Both are the *shape* of a
DEEP query and its soundness — one out-of-box position, constant success probability. **They are
statements about this proof's certificate search, not about a protocol, and no soundness theorem is
imported.** The value of the reading is that it *found* the law: the regimes disappeared once the
certificate was recognized as a dual-tree node rather than four unrelated congruences.

## 6. What the campaign has that the literature does not — and what it provably cannot have

**(6a) The Merkle layer is arithmetic, not cryptographic.** In [BCS16] the commitment is a Merkle
tree in the random-oracle model and binding is *computational* — it is the one component of the
whole stack whose soundness is an assumption (see the transform layer's L1). Here the tree is
`TieMin(a,b) = 2min(a,b) + [a=b]` and it computes the valuation **exactly** (R586 §2, verified
355k + 20k, zero violations). Binding is a lemma: a basis tie costs exactly one step, cancellation
never cascades, all depth is created at the leaves. **The safety tower is a Merkle tree whose hash
is a theorem.** This is the sharpest contrast in the dictionary and it belongs in the paper.

**(6b) The AIR is exact.** [Hab22] §5.2's AIR is a constraint system checked probabilistically; the
campaign's AIR is the carry transition of a three-input adder, imposed at every level with no
error term (R608).

**(6c) There is no batching layer, and there cannot be `[P]`.** [BCIKS20]'s proximity gaps — the
tool that lets a protocol replace `L` separate proximity claims by *one* random linear combination
— needs a large field to draw the combination from. The node equation is `𝔽₂`-rational (§4a) and
`⟨3⟩`-equivariant with zero sampling entropy (§4c). **So the field's own theorem — the one that
would collapse a stratum-by-stratum kill into a single random check — is unavailable here for a
structural reason, not for want of effort.** That is the honest answer to "why is layer 4 a case
analysis?", and §5 is the compensation: the cases are not batched away, they are *unified* by a
formula.

## 7. Simplifications, banked `[the deliverable's second half]`

1. **Unwrap.** Work in `ℤ[y]` with `v_Ω = y^h − 1`, not in `𝔽₂[ℤ/h]`. The wrap is the carry; making
   it a quotient makes it an object with a name and a degree (§3).
2. **The carry is the quotient** (§3b) — one identification retires "carry bookkeeping" as a
   separate technology.
3. **`Z = w^{h−1}`** — the deep line is the top digit; `λ` disappears in support coordinates (§3).
4. **The selector form** `u·κ₂ = τ^v σ₃(u)` — no division, [Hab22]-style (§3).
5. **One certifier law** replacing four value laws (§5), with the accounting ladder as its root
   case and an explicit "coarsest first" search rule.
6. **Two layers, not four.** Layers 1–2 (machine, equation) are the *commit* side; layers 3–4
   (classification, kill) are *primal tree* and *dual tree* — the same tree twice. The kill layer's
   descent is indexed by the defect's own depth: **primal defect gap `2^t` ⟼ dual certificate
   scale `2^t`**. That duality is the compact form of R621's matched-depth web.

## 8. Transfer — what to do next in the digital ultrametric domain

1. **Prove the certifier law.** Clause 1 is R625's theorem. Clause 2 (`val(j) = j + hb`) is the new
   content and is the shape R624's source principle predicts — the defect's second record pays,
   the flat bulk pays nothing — now against a *linear-in-`j`* target instead of three separate
   values. Template: R624 §2, with the folding homomorphism `π: ℤ[ζ] → 𝔽₂[ℤ/(h/2)]` (R622).
2. **Prove `W = [t = a+1]`.** One wrap-parity count. The complement-class case (`W = 1`) has a
   visible route: `S = ℤ/h \ \{c, c+h/2\}` is stable under `x ↦ −x`, which sends `ΣT ↦ 3h − ΣT` and
   so acts on the wrap window `[h, 2h−1]`; the parity is carried by the involution's fixed triples.
3. **Re-attack the realization theorem (R627) in ALI coordinates.** R627's open half is
   digit-matching between a `σ₃`-coboundary and a carry. In §3's coordinates the carry side is
   `Q = Ẽ₃ div v_Ω` — an explicit polynomial of degree `< 2h`, not an implicit "carry". The
   matching becomes: *which `Q` are realized as `τ^v σ₃(u)/u`-coboundaries?* The graded fibers of
   R627 §2 meet an object with a degree bound; degree bounds are what the ALI form buys.
4. **`ord_{y=1}(Ẽ₃) ∈ \{h, h+2, h+4, h+5\}` on the habitat.** A four-valued invariant with no
   explanation yet; it separates tight from loose defects, so it is presumably the depth form of
   clause 2. Cheap to extend to `h = 128, 256`.
5. **Odd records `j = 5, 7`** (handoff item 4) inherit §3 verbatim: `Ẽ_j` has degree `< jh`, the
   ALI rate is `1/j`, and the carry is again the quotient.

## 9. Fences, and one correction owned

- `[P]`: §3's identities (3a), (3b), the socle identity, `λ = 0` in support coordinates, the
  selector form, §4a, §4b's framing, §6a–6c, and the two closed-form parities cited for the
  complement class.
- `[measured, zero exceptions]` **at the time of writing**: §4c (equivariance), §5's three clauses,
  `W = [t = a+1]`, `C(m,3)/2` even on the habitat, the order equivalence and the `\{2,4,5\}` excess
  profile. Four conductors; `h = 128` sampled (80 members) rather than exhaustive. **R629 upgraded
  clauses 2 and 3, `W = [t=a+1]` and the two binomial parities to `[P]`**; the equivariance and the
  excess profile remain measured.
- **Correction owned.** This round's first pass reported a spurious "`ord ≥ h` for the full circle"
  from a divisibility test on the wrong root (`c[0]` — divisibility by `y` — instead of the
  coefficient sum — divisibility by `y+1`). Caught by the census cross-check (219 vs 218) before any
  claim was built on it; all numbers above are post-fix. The habit that caught it is the arc's:
  *verify hand algebra numerically at the first opportunity.*
- Not claimed: that any protocol soundness theorem transfers (§1's fence, R608 §4); that the
  certifier law is proved (it is measured); that §5 closes layer 4 as a *theorem* — it closes it as
  **one statement to prove instead of four**.
- Nothing here touches the per-prime side or the assembly.

**The prize is not proved.** Distance after this round: the realization theorem (R627, now with ALI
coordinates), the certifier law and `W`'s parity as proofs rather than measurements, then assembly
and the per-prime computation.
