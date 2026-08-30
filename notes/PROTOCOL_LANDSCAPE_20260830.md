# The protocol landscape — how FRI, AIR, DEEP, WHIR, STIR, SNARKs and STARKs argue safety; how we differ; what transfers

**2026-08-30, S lane.** Companion to `THE_PROTOCOL.md` and `LANDING.md`. Reference prose for
the paper's related-work section.

---

## 1. How the deployed stack argues safety

**FRI** (BBHR18). Commit to `f`; the verifier sends a random `β`; fold
`f = f_e(x²) + x·f_o(x²) ↦ f_e + β·f_o`; recurse `log n` rounds; spot-check consistency at `t`
random positions. Soundness has two halves: **distortion** — if `f` is δ-far, the folded
function stays δ-far *for all but an ε-fraction of β* — which is exactly the proximity-gap /
correlated-agreement theorem (BCIKS20; proved to the Johnson radius `1−√ρ`, error
`O_ρ(n/(η⁵|𝔽|))` per BCHKS25/Hab25); and **queries** — `(1−δ)^t`. Everything probabilistic;
the challenge's entropy is what converts a worst-case word into an average-case round.

**AIR** (STARK arithmetization). The execution trace lives on a smooth coset; transition
constraints compose into quotients by the domain's vanishing polynomial; an invalid trace makes
the quotient a non-polynomial, hence far from low-degree — caught by FRI. Safety =
divisibility algebra + FRI proximity.

**DEEP** (BGKS20). Within the list-decoding radius many codewords may explain the oracle. Sample
an **out-of-domain** point `z`; the quotient `(f − v)/(x − z)` is near the code iff `v` matches
a nearby codeword's value at `z`; a random `z` **disambiguates the list** (distinct low-degree
polynomials agree rarely). DEEP quotienting is the same algebraic linking the attack literature
uses (KKH Appendix A) — it cuts both ways.

**WHIR** (ACFY 2024/1586) and **STIR**: folding + out-of-domain samples + constrained/re-encoded
codes for better query complexity; their analyses need **mutual** correlated agreement (the
combined function's agreement set must be *the* set the members use) — proved to Johnson,
refuted-as-stated at capacity, repaired conjecturally by CS25's entropy forms. **Basefold**
extends foldable-code proximity to multilinear PCS; **Ligero/Ligerito/Brakedown** use tensor and
interleaved-code proximity (row/column spot checks); **Circle STARKs** move the smooth domain to
the circle group over M31; **FRI-Binius** to binary towers; **Fractal/Aurora** build R1CS IOPs
on univariate sumcheck + RS proximity. **Nova-style folding schemes** fold *instances*
(accumulation), a cousin of random-linear-combination soundness at the statement level;
**BCFW25** treats accumulation soundness with the same CA machinery.

**zk-SNARKs vs STARKs.** Pairing-based SNARKs (Groth16, PLONK/KZG, Marlin) get soundness from
algebraic hardness assumptions (q-DLOG, AGM, knowledge assumptions) — no proximity anywhere.
Transparent/hash-based systems (STARKs, Plonky2/3, RISC0, SP1) have soundness =
`ε_IOP + ε_FiatShamir + ε_Merkle`: the Merkle layer is computational (ROM), Fiat–Shamir is
generic, and `ε_IOP` is where proximity gaps, mutual CA, and list sizes live — the prize's
subject, via the master formula `ε_mca + |Λ(C^{≡2},δ)|/|𝔽| + (1−δ)^t` (LANDING §3).

## 2. How we differ

1. **Deterministic vs probabilistic.** Their safety is a statement about *most challenges*;
   randomness converts adversarial words into average-case rounds. Our protocol has **no
   sampling**: the trace decodes by unit division; binding is the *non-existence* of silent
   branches. Correspondingly our sampler (⟨3⟩) has **zero entropy** — banked — which is *why*
   our proof must be structural/classificatory rather than probabilistic.
2. **Values vs counts.** They fold evaluations of a committed oracle; we fold the word's own
   count structure (the cloud, the record's digits). Their objects live in 𝔽_p; ours are
   integral (ℤ/4 at the ramified place) until the last step.
3. **Where the difficulty lives.** Their frontier is analytic — Johnson vs capacity, list
   sizes, distortion errors. Ours is localized by the splitting of the prime: at odd `p` the
   ring splits completely (NTT) and everything is finite per-slot divisibility (Theorem B =
   TIV, the compression/hash regime); the entire structural difficulty sits at the **totally
   ramified prime 2** (Theorem A, the encoding regime) — "the protocol never becomes a hash at
   the ramified place."
4. **The Merkle layer.** In STARKs the Merkle tree is a black-box hash: binding is
   computational, assumed. In our frame **the hash is the fold**: binding is the theorem
   (the exit), not an assumption — the commitment is algebraic all the way down.
5. **DEEP's job is pre-done at 2.** Out-of-domain disambiguation exists because mod `p` the
   record is lossy. At the 2-adic place the record is injective outright (the `e₁` basis — the
   vacuity fence): no pretender ever needs eliminating over ℤ; pretenders are a mod-`p`
   phenomenon, and DEEP-style quotienting belongs to Theorem B's world.
6. **Batching.** Their batching works because the batch challenge has entropy (weighted CA
   theorems). Our kill layer provably cannot batch — another face of the zero-entropy sampler.

## 3. What transfers

**Into our program:** DEEP quotienting as a certificate-transport tool at the mod-`p` face (the
attack already uses it; the safety side can use it to move slot questions); STIR/WHIR's
out-of-domain philosophy = our per-slot (NTT) analysis of Theorem B; mutual-CA's "same
agreement set" discipline = our coherence and the set-vs-multiset scope lessons (the alternating
lemma's exact scope); the ideal-lattice hash literature's worst-case-vs-structured caveats =
THE_PROOF's [LO85]/BKZ fence, now with its home named (TIV = the vanishing-slot problem);
WOTS-style one-time-key accounting = the mechanism dictionary for "the phase spends the sign
word".

**From our program outward:** the census-is-the-error identity (`Bad(L)` = the certificate
value census — THE_PROOF §2¾) gives the exact `ε_mca` rather than a bound; the two-regime
(splitting) decomposition tells protocol designers *which* soundness terms are structural vs
arithmetic on smooth domains; the deterministic trace-decode suggests an encoding-regime
commitment layer (unit-division openings replacing query sampling) for the 2-adic component;
and the unique-decoding vacuity fence identifies which parts of the soundness budget are
information-theoretically free. The Grand Challenges' resolution shape — a mechanism theorem at
2 plus per-prime divisibility — is itself the transferable claim: deployed soundness at
capacity is a statement about the prime's splitting behavior, not only about distances.

## 4. One-line map

> FRI trusts entropy; AIR trusts divisibility; DEEP trusts a fresh point; WHIR/STIR trust
> mutual agreement; SNARKs trust hardness; STARK Merkle trees trust hashes. **We trust the
> ring**: the fold is the hash, the digits are the trace, the encoding is injective at the
> ramified prime — and the one open statement is that its second digit stays injective on
> pair-free words.
