# One object, three names: what the session's findings mean in physics, in crystallography, and in coding

*2026-07-27. A synthesis, not a new result. Everything below is a restatement of things already
proved or measured in this corpus; the value is that the three readings are **the same theorems**,
and each one makes a different part obvious. Marked throughout: `[EXACT]` where the translation is
an identity, `[ANALOGY]` where it is a resemblance and could mislead.*

---

## 0. The dictionary

| | **physics** | **crystallography** | **coding** |
|---|---|---|---|
| `μ_n` | aperture / mode set | a 1-D crystal, `n` sites (`Z/n`) | the RS evaluation domain |
| `P(ξ₁,ξ₂)` | Fresnel amplitude: tilt `ξ₁`, **lens** `ξ₂` | the **structure factor** | syndrome generating function |
| the blocks `g^jμ_{d₀}` | phase-locked channel groups | a **superlattice** of index `B` | the binomial factors of `X^n−1` |
| `p_r(block) = 0`, `d₀ ∤ r` | destructive interference | a **systematic absence** | core-invisibility |
| `Λ₀` (condensate) | the trivial caustic at `ξ = 0` | superlattice reflections | the condensate list |
| the gas | **speckle** | **diffuse scattering** | the list beyond the condensate |
| `(V)` | random-wave / CLT over channels | no ghosts beyond the superlattice | list `=` condensate |
| the `n = √p` wall | #modes `=` coherence budget | resolution `=` cell count | Weil is exactly trivial |

---

## 1. Physics

**`[EXACT]` `P` is a discrete Fresnel diffraction integral.** `P(ξ) = Σ_{x∈μ_n} e^{i(ξ₁x + ξ₂x²)}`
— an aperture `μ_n` under a tilt `ξ₁` and a **quadratic phase `ξ₂`, which is a lens**. `ξ₂` is
defocus, not "like" defocus.

**`[EXACT]` `(V)` is the central limit theorem for `d` channels.** `P = (1/d)Σ_j T_j` with each
`|T_j| ≤ 2√p` and the channels **exactly orthogonal** in `L²(ξ)`
(`Σ_ξ T_j \bar T_{j'} = p²(p−1)δ_{jj'}`, verified). Independent phases ⟹ `|P| ≈ √p/√d = √n`:
**speckle**, Rayleigh statistics. Locked phases ⟹ `|P| ≈ n`: a **caustic**. `|P(0,0)| = n` exactly
is the trivial caustic. `(V)` says it is the only one.

**`[ANALOGY, but a sharp one]` Talbot.** For a *periodic* aperture, secondary refocusing under
defocus is the Talbot effect, whose carpet is governed by quadratic Gauss sums. For the *interval*
`{1,…,n}` those revivals are precisely the classical **major arcs**. `(V)` says `μ_n` has none —
the interval self-images because it is an arithmetic progression, `μ_n` is multiplicatively closed
and therefore additively generic. **`(V)` is the sum–product principle stated optically.**

**`[EXACT]` The anomaly is a tail, not a resonance.** The other lane's `|S|`-band measurement puts
the excess in the `[3,5)√n` shoulder, at the Gaussian maximum `√(2n ln p) ≈ 4.4√n`, while
`max|S| = n` is identical at hot and cold primes. That is the **Rayleigh large-deviation tail of a
speckle field** — exactly what the speckle picture predicts, and it is why their retracted
revival-localisation test came out the way it did. Their negative result is this picture's positive
prediction.

**`[EXACT]` The `n = √p` wall is a critical point.** The number of channels is `d = (p−1)/n`; each
supplies `√p` of cancellation. Equidistribution needs `d ≪ √p`. At `n = √p` these are equal:
**the mode count exactly exhausts the coherence budget.** This is why monodromy (channel count) and
Weil (per-channel cancellation) expire at the same place — one critical point, not two obstacles.

**`[CITED — the cautionary one]`** This is **arithmetic quantum chaos**: `R₂ = 2n²−n` is
Kurlberg–Rudnick 2001, and the Gaussian-moment claim is **Berry's random-wave hypothesis** for this
system. For the quantised cat map, Kurlberg and Rudnick showed matrix elements do **not** always
obey random-wave statistics — extra Hecke symmetry produces non-Gaussian limits. Our blocks are
exactly such a symmetry. So the question is never "is it chaotic"; it is **"is the symmetry list
complete"**.

## 2. Crystallography — where the sharpest translation is

**`[EXACT]` `μ_n` is a 1-D crystal and the blocks are a superlattice.** In exponent coordinates
`μ_n ≅ Z/n`, and `X^n − 1 = ∏_{j<B}(X^{d₀} − c_j)` is exactly the decomposition into cosets of the
index-`B` subgroup: **block `j` = the residue class `j mod B`**, an arithmetic progression of step
`B`. `P(ξ)` is the structure factor.

**`[EXACT]` Core-invisibility is a systematic absence.** `p_r(g^jμ_{d₀}) = 0` for every `r` not
divisible by `d₀`. In crystallographic language a full block contributes **nothing** to any
reflection except those of the superlattice — a systematic absence, of exactly the kind a screw
axis or a centred cell produces. The condensate `Λ₀` is the superlattice reflection; the gas is
**diffuse scattering**.

**`[EXACT — and this is the one to keep]` `Λ_max` is a phase problem with truncated data.** Two
`m`-subsets share a syndrome iff `φ = 1_A − 1_B` has `\hat φ(r) = 0` for `r = 0…w`. That is a
**band-limited ghost**: a difference of structures **invisible to a diffractometer that measures
only the first `w` orders**.

> ### `Λ_max` = the number of structures a truncated diffraction pattern cannot tell apart.
> The blocks are the **known ghosts**. The milestone is: *there are no others.*

*(Precision note: classical homometry — Patterson 1944 — asks for equal `|structure factor|` at
**all** orders; ours asks for equal, **phased**, structure factors on a **band**. Related, not
identical. `[FLAGGED]` so this is not over-read.)*

**What the census says, in these words.** At `n = 32` throughout the strip interior, **every ghost
at every size is generated by the six superlattice ghosts** — the counts `6, 96, 720` are exactly
`6·C(16,j)`, a known ghost plus `j` shared atoms. The first genuinely new ghost appears only at
`γ = 1/8`, the strip edge.

**And the refuted end reads naturally too.** `CAP.FALSE` — lists blow up for `γ = o(1/log n)` — is
"if you measure too few orders, the superlattice reflections alone already leave exponentially many
structures". The crystal is *too ordered* to be solved from too little data.

## 3. Coding

**`[EXACT]` The ghost is a codeword.** `Φ = Σ_A X^i − Σ_B X^i ∈ {−1,0,1}[X]/(X^n−1)` with
`Φ(h^r) = 0` for `r = 0…w`: a **balanced ternary codeword of the cyclic Reed–Solomon code with
`w+1` consecutive roots**, which is MDS with minimum distance `w+2`.

> ### `[THM]` The arithmetic doubles the coding bound.
> `wt(Φ) = 2a`, so BCH gives `2a ≥ w+2`. Newton on `μ_n` gives `2a ≥ 2w+2`. **That factor of two is
> the entire contribution of the group structure**, and the gap between the coding minimum distance
> `w+2` and the arithmetic one `2d₀` is precisely where the milestone lives — the code has light
> codewords, but none of them is balanced ternary.

**`[EXACT]` `t`-block elimination is a decoder with advice.** Knowing *which* `t` blocks are least
occupied (`log₂C(B,t)` bits) plus the contents of the other `B−t` determines the word, because the
`t` least-occupied blocks hold `≤ w` elements and Newton reconstructs them. Hence
`Λ_max ≤ C(B,t)2^{(B−t)d₀}` — up to 352 bits better than the standing bound at `n = 1024`, and
still exponential.

**`[EXACT]` And what it did *not* do.** The unconditional frontier is still Johnson. Nothing in this
session changes a FRI/STARK soundness parameter; the `104 → 74` query number is pre-existing
(`DEPLOY.INVERSION`), is the fixed-word case, and the general fold line remains gated on `C1`.

## 4. What each reading makes obvious that the others hide

- **Physics** makes the *mechanism* obvious: it is a CLT, the failure mode is phase locking, and
  the `n = √p` wall is a critical point where mode count meets coherence budget — not two separate
  technical obstacles.
- **Crystallography** makes the *target* obvious: it is a phase problem with truncated data, the
  known ambiguities are superlattice ghosts, and "the blocks are the only structured family" is the
  completely standard question *"are the systematic absences exhausted by the known symmetry?"*
- **Coding** makes the *accounting* obvious: exactly one factor of two separates what the code gives
  from what `μ_n` gives, and the milestone lives in the gap between `w+2` and `2d₀`.

> ### The single sentence all three agree on
> **The domain is as ordered as it is known to be, and no more.** Physics: no caustic but the
> trivial one. Crystals: no ghost but the superlattice. Codes: no light balanced codeword but the
> block difference. Every measurement this session says yes; nothing proves it; and the counting
> that would normally decide such a question is both `2^{−74n}` slack **and** refuted by the one
> family that does exist.

| claim | tag |
|---|---|
| `P` is a discrete Fresnel integral; channels exactly orthogonal | **[THM]** verified |
| the `n=√p` wall is mode-count `=` coherence budget, one critical point | **[DERIV]** |
| blocks are a superlattice; core-invisibility is a systematic absence | **[THM]** |
| `Λ_max` = structures indistinguishable to a band-limited diffractometer | **[THM]** |
| classical homometry is the *unphased, untruncated* cousin, not the same | **[FLAGGED]** |
| the balanced-ternary constraint doubles the BCH bound | **[THM]** |
| any of these readings supplies a proof | **[NO]** — they are translations, and they translate an open problem |
