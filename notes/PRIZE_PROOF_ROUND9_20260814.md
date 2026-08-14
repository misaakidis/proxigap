# THE PRIZE, RIGOROUSLY — ROUND 9: syzygy accounting, the cokernel law, and the length spectrum
**2026-08-14.** Round 9, same discipline. The pencil form (Round 8) is turned into arithmetic:
bad slopes are paid for in **syzygies** — two-level vanishing sums over the divisor arrangement —
and the sectors of the season separate cleanly by *syzygy length*. One unplanned law fell out,
and one Round-8 registered prediction is corrected.

> **Theorem P-I1 (syzygy accounting).** For any line, stack the twisted rows
> `[λ | γ_i λ]`, `λ ∈ M_{T_i}`, over its bad slopes; call the span `U ⊆ 𝔽^{2(n−k)}`. Then:
> **(a) (cokernel law)** `(Φ,Ψ) ⊥ U` always — the line is a cokernel vector of its own bad
> data, so `rank U ≤ 2(n−k)−1`; at saturation the bad set **determines the line up to scalar**.
> **(b) (the price of badness)** `deficiency := B·s − rank U ≥ B·s − 2(n−k) + 1`: every bad
> slope beyond `~2(n−k)/s` costs `s` syzygies — relations `Σλ_i = 0 ∧ Σγ_iλ_i = 0` with
> `λ_i ∈ Λ_{T_i}·𝔽[X]_{<s}`. At the prize, `B = 2^{127}` forces **`≈ 2^{139}` syzygies**.
> **(c) (support laws)** No 2-term syzygy exists with distinct slopes (Vandermonde). The 3-term
> syzygy space on a triple is isomorphic to `M_{T_1} ∩ M_{T_2} ∩ M_{T_3}`, hence has dimension
> **`max(0, n−k−|T_1∪T_2∪T_3|)`** — the season's covering dichotomy (Lemma 6), reborn as the
> shortest law of a syzygy tower.

Verified (`experiments/prize_round9_20260814.py` → `data_prize_round9.txt`): the 3-term law
exact on 19/19 triples across both adversaries; rank saturation `2(n−k)−1` measured on both
(59/60 and 15/16). **The prize is not proved.** HANDOFF untouched.

---

## 1. The accounting, measured on both adversaries

| | descended (32,2,h=8) | entropy (16,8,t=6, above GV) |
|---|---|---|
| B | 70 | 59 |
| rank U (ambient − 1) | **59** of 60 | **15** of 16 |
| deficiency (syzygies) | 361 | 103 |
| short (3-term-capable) triples | 8/9 sampled carry them | **5 of 32,509** (≤ 5 of 103 dims) |

**The length spectrum separates the sectors.** The structured adversary's deficiency is carried
by abundant short syzygies — its coset clusters give triples with `|∪| = 25` and 3-term spaces of
dimension 5 each, exactly as the law predicts. The entropy adversary is the opposite pole: its
103 syzygies are ≥ 95% **long** (support ≥ 4); short relations are nearly absent (minimum triple
union exactly at the threshold `n−k−1`, five times in thirty-two thousand). This is the master
charge (P-H2) in spectral form: *short syzygies are chargeable structure; long syzygies are
entropy.* The open sector's final shape: **can the divisor arrangement supply `2^{139}` long
syzygies with consistent, self-determined slopes?**

## 2. The cokernel law — badness is rigid

`⟨[λ|γλ], (Φ,Ψ)⟩ = (Φ+γΨ)(λ) = 0` for every twisted row — one line of algebra, and it says
something the season had not noticed: **the adversary's pair is orthogonal to its entire bad
system**, so the system never fills the ambient space, and when it saturates (`rank = 2(n−k)−1`,
measured on both adversaries) the bad data *reconstructs the line up to a scalar*. Badness at
scale is rigid: a saturating configuration `{(γ_i, T_i)}` is realizable by essentially **one**
line. This converts the adversarial search from "all lines" to "all self-consistent bad
configurations" — a counting object, and the natural partner of the syzygy price in (b): the
configuration must simultaneously carry `2^{139}` syzygies *and* pin its own realizing line.

## 3. Correction: the boundary count is a ceiling, not a constant

Round 8 registered "prove `B = M(M−1)h` at the boundary level `h = k+s`" after measuring 16/16/16.
Fresh seeds give **12, 16, 14** (spine `M` always): the crossing slopes `γ(w_0,x)` can collide,
so the correct statement is **`B ≤ M(M−1)h`, attained iff the `M(M−1)h` crossing slopes are
distinct** — generic but not certain. The Round-8 phrasing ("attained exactly, three trials") was
a sampling artifact; registered prediction corrected, bound proved in place of the equality.

## 4. Synthesis: where the proof now stands

Rounds 1–9 in one chain: the unsafe half is proved (P-A); all structured badness is charged to
`≤ 2^{25}` (P-D, P-G2, master charge); the game is two functionals against a fixed divisor
arrangement (P-H1); and B beyond `~2(n−k)/s ≈ 2^{8.6}` is paid in syzygies whose short end is
fully classified (P-I1c) and whose realizing line is pinned by its own data (P-I1a). What is not
proved is one statement: *the arrangement cannot support `2^{127}` slopes' worth of long
syzygies.* The entropy adversary above threshold shows such support DOES exist past GV (measured:
103 long syzygies at `μ = 0.85`); the safe half claims it fails below GV by exactly the ledger's
margin. The GV radius, in this language, is the syzygy-capacity threshold of the divisor
arrangement — which is the season's sharpest and most economical statement of what remains.

## 5. Round 10 registration

(i) **The r-term laws**: extend (c) beyond triples — the 4-term syzygy space's dimension in terms
of the divisor lattice (inclusion–exclusion over sub-unions), aiming at a capacity bound for
support-bounded syzygies. (ii) **Rigidity counting**: use the cokernel law to count realizable
saturated configurations — each pins its line, so configurations, not lines, are the right
objects to enumerate; combine with the syzygy price to squeeze the incompressible sector from
both sides. (iii) **The packing polynomial** `P_m = Σ_{tuples} q^{−dim ΣM_{T_i}}` (Round-8
derivation): compute it from the divisor lattice at small instances and test the
moment-vs-adversarial-count comparison it encodes.

## 6. Fences

P-I1(a) and (b) are one-line proofs on top of P-H1 (verified at two instances); (c)'s 3-term
isomorphism is proved (Vandermonde elimination + the lcm law) and verified 19/19; the r ≥ 4 tower
is open. The length-spectrum table is two lines' measurements, one per sector, not an asymptotic
statement; "≥ 95% long" counts dimensions attributable to qualifying triples against total
deficiency. Prize-scale numbers use banked `s*`. The entropy instance sits above ITS GV radius by
construction; nothing in this round bounds the below-threshold adversarial maximum. **The safe
half of the prize remains open: the long-syzygy capacity of the divisor arrangement below GV.**
**The prize is not proved.** HANDOFF untouched per instruction.
