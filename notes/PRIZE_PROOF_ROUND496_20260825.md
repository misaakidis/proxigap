# PRIZE ROUND 496 — the Pascal column law closes the β = 0 gap (no stage is ever silent), and the pending list compresses to three items

**2026-08-25. Analytical only.** Rethinking what is pending in the elementary understanding. Two
results: the `β = 0` residue — the last *mechanism* gap in the engine — closes with a one-line
generating-function identity (**every stage writes within `m−d` Hasse digits; silence is a bounded
delay, not a gap**); and with it the whole pending list compresses to a three-item simple chain.

---

## 1. The Pascal column law `[P — one line of generating functions]`

The stage increment's Hasse digits at `Y = 1` have leading bits
`\mathrm{bit}_t = Σ_{j≥1}\binom jt\binom m{d+j} \bmod 2`. Using `\binom m{d+j} = [Z^{m−d−j}](1+Z)^m`
(self-reciprocity) and `Σ_{j≥t}\binom jtZ^j = Z^t/(1+Z)^{t+1}` mod 2 (with the `t = 0` case
`Σ_{j≥1}Z^j = Z/(1+Z)`):

> ### `\mathrm{bit}_0 = \binom{m−1}{d}`,  and for `t ≥ 1`:  `\mathrm{bit}_t = \binom{m−1−t}{\,d−1\,} \pmod 2`

— the delayed bits **walk up one Pascal column** (`\binom{m−2}{d−1}, \binom{m−3}{d−1}, …`). Spot
checks (`m = 6`: `d = 3`: bits even, even, **odd** — `t^* = 2`; `d = 4`: `\mathrm{bit}_0` odd —
`t^* = 0`) agree with R491's measured on/off pattern.

**Termination, always:** at `t = m−d` the bit is `\binom{d−1}{d−1} = 1`. Hence

> ### `t^*(m,d) = \min\{t : \mathrm{bit}_t = 1\} ≤ m − d` — **no stage is ever silent**; when the leading bit is off, the stage writes after an explicit, Kummer-computable delay (`t^*` = the first `m−1−t` containing `d−1` as a submask).

**Consequence.** The engine's `β = 0` cases are not gaps but **bounded delays**: the stage's digits
shift `t^*` Hasse steps deeper. Combined with R495's wiring (deficits = strata, `D = 0` on generic
strata), the engine now has **no open mechanism** — only *bookkeeping*: delays shift bands, and
band collisions among delayed stages must be tallied (delays are `≤ t^*`, uniformly explicit).

*(The sign stage's delayed bits are the same computation with odd-`j` weights — same shape, same
termination; the constant is the parallel column. Detail owed with the bookkeeping.)*

## 2. The pending list, rethought — the simple chain

With the engine mechanism-complete, the proof chain is five proved-or-bookkeeping steps and the
pending list is three items:

> **(i)** Everything telescopes to the free base: `\text{census}(a,n) ⊇ (\text{unit})·J(n/2^{⌈\log_2a⌉})`, exact copies. `[P — B85]`
> **(ii)** The base is decided by the engine: `J(N) ≥ 2^{\text{trie-node count} − \text{delays}}` (attack floor); `Q` at `0` through the same telescope bounds families (safety), with the stratum union affordable and every degenerate step a re-booking. `[P modulo the delay bookkeeping]`
> **(iii)** `δ^* = 1 − ρ − a^*/n` with `a^*` off the bracket ladder; rate = readout depth; field via (★). `[P modulo (ii)]`

**Pending, all of it:**

| # | item | nature |
|---|---|---|
| **P1** | **delay-collision bookkeeping**: tally the band shifts of `t^*`-delayed stages (and the sign column's constant) into the rank sums | mechanical; this round removed its only unknown |
| **P2** | **the quantitative base**: `J(N)` determined (not just bracketed) — the count-digit ranks on the `h`-ladder; equivalently the arch theorem made quantitative at the free level | the one remaining *mathematical* item; all mechanisms in place, the digits are band-disjoint by construction |
| **P3** | **write-outs**: the banded/general-word quantifier, base-`2^τ` alive-pencil maps, the list/interleaved side, the within-bracket factor for non-edge parameters, (★), Lean, paper | writing |

Compare the kernel inventory of R485 (two kernels), R489 (profile digits), R490–91 (per-stage
bits, coarse nondegeneracy, movability), R487 (`β = 0`, `D`): **every named residue is now either
proved, discharged as structure, or reduced to P1/P2.** The chain that remains is short enough to
say in one breath:

> *A lie is its trie; the challenge writes the trie one digit per node, parity first, with
> Pascal-column delays; deep coincidences are the fold's own cells and re-book with rung gain;
> so the census telescopes to the free base, where the same digits decide it; and the answer
> point reads off the bracket ladder.*

## 3. Why this is the simple chain (and what it dropped)

Dropped from the critical path, permanently: the collision law (R485), separate image machinery
(R486), statistical `D`-counts (R495), per-stratum kill taxonomies (absorbed as transitions),
anticoncentration as an axiom (it is the engine read at `0`). Each drop was forced by an
*elementary mechanism* replacing a *bound*: exact copies for inclusion, exact recursion for depth,
exact bits for occupancy, exact parity for cancellation. The proof style the domain demands —
identities, never estimates — turned out to be the proof style that simplifies.

## 4. Owed

1. **P1**: write the delayed-band rank tally (finite; the delays and columns are explicit).
2. **P2**: run the engine over the full digit line (parities + count digits + delays) at the free
   base and extract `J(N)` to within `\mathrm{poly}(N)` — the arch, quantitative.
3. **P3** as listed; then capstone v2 and the status refresh.

## Fences

§1 is proved (the GF identity is one line; the `t = 0` case handled separately; termination is the
diagonal's endpoint). Its numeric spot checks are in-note arithmetic. §2's table is the honest
compression; P1 is claimed mechanical *because its inputs are now all explicit*, not because it is
done. **The prize is not proved.**
