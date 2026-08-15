# THE PRIZE, RIGOROUSLY — ROUND 29: the barrier studied — a convergence, a kill, and evidence against completeness
**2026-08-15.** Registered work: study the PTE barrier — the one live theoretical thread after
eleven method classes closed.

> **The prize is not proved.** Studying the barrier yields three things.
> 1. **A convergence.** The corpus's PTE programme and this thread reached the *same* barrier and
>    the *same* negative results independently: `MILE.NO.COUNTING` ("no counting, entropy or
>    union-bound argument can decide the open window … structure is invisible to counting") is
>    Rounds 19 and 24 in the other thread's vocabulary, derived from the other side.
> 2. **A kill.** The registered bridge — *do MCA witness collisions carry PTE structure?* — is
>    **negative**: same-slope witness pairs share their first power sum at `0.7%` and `0.14%`
>    against nulls of `1.03%` and `0.52%`, with no pair reaching depth ≥ 2. **The bridge is
>    decorative for MCA**, exactly as Round 25's alignment null predicted.
> 3. **Evidence against completeness — the payload.** The corpus's own census
>    (`MILE.PTE.CENSUS`) already exhibits **32 non-block PTE pairs at `n=32`, `a = d₀+2`**, having
>    found *only* block pairs at every smaller size. On the list side the structured family is
>    provably **not** just the tower — and it first becomes visible exactly one step past where the
>    smaller cells could see it.

`HANDOFF.md` untouched per instruction.

---

## 1. The barrier, stated on both sides

**Complexity side** (Round 27). NP-hardness of RS bounded-distance decoding is known for
`σ ≲ log n/log log n` via **Moments Subset Sum**, and the **Prouhet–Tarry–Escott** problem is named
as the barrier to pushing it further.

**Corpus side.** `MILE.PTE` [THM]: *two distinct `m`-subsets share an `E_w`-syndrome iff
`A = M∖M'`, `B = M'∖M` are disjoint equal-size sets with `p_r(A) = p_r(B)` for `r = 1..w`.*
`MILE.PTE.FOURIER` [THM]: with `φ = 1_A − 1_B`, that is exactly `φ̂(r) = 0` for `r = 0..w` — **`φ`
is a balanced `{−1,0,1}` codeword of the cyclic code with `w+1` consecutive roots**, an MDS code of
minimum distance `w+2`; the balanced constraint **doubles the BCH bound** to `2a ≥ 2w+2`.

**This thread.** Badness is `σ` moment conditions on a subset (Round 24 Y1, residue form), and the
`{−1,0,1}` "signed relations" are the objects whose census the corpus-synthesis round measured
(`3^{n'}/p` annealed, `0.97` measured at `n'=16`).

So all three are the same family of objects: **balanced signed relations among roots of unity,
constrained on a band of Fourier modes.** The barrier is genuinely shared.

## 2. The convergence, and why it matters

`MILE.NO.COUNTING` [THM]: *"No counting, entropy or union-bound argument can decide the open
window. The expected number of non-block PTE pairs at deployed parameters is `2^{−74n}` … and the
count is REFUTED by the one family that does exist — the blocks beat their own gas index by a
factor `4×10⁹` … Structure is invisible to counting. Hence the milestone is exactly the statement
that THE BLOCKS ARE THE ONLY STRUCTURED FAMILY."*

Line by line this is Rounds 19 and 24 of this thread: no estimate can work (R19), the structured
family beats every counting model by an astronomic factor (R16: `2^{172}` vs a floor of
`2^{−160619}`), and what remains is a completeness statement about the structured families
(R24 §1). **Two programmes, opposite entry points, same conclusion.** The agreement is worth more
than either statement alone: it is independent replication of the negative half.

## 3. The bridge test — and the kill

Registered question (R27 §5.2): when two witnesses serve the *same* slope, is their difference a
PTE pair? Measured over random pairs, grouping agreement sets by the direction they witness:

| cell | same-slope witness pairs | share `p₁` | rate | null `1/q` | max PTE depth |
|---|---|---|---|---|---|
| `q=97, n=16, k=4, σ=2` | 3633 | 24 | **0.66%** | 1.03% | 1 |
| `q=193, n=16, k=8, σ=2` | 719 | 1 | **0.14%** | 0.52% | 1 |
| `q=97, n=16, k=4, σ=3` | 0 | — | — | — | — |

**At or below the random null in both cells, and no pair reaches depth ≥ 2.** The MCA witness
collisions carry no PTE structure.

*Why, structurally:* the corpus's PTE condition is `f`-independent — it is a collision of the
**moment map itself**, `p_r(A) = p_r(B)`. Ours is a collision of a **`f`-twisted** functional:
two locators in the same kernel `K_γ` differ by an element of `K_γ`, which is `σ` conditions
*depending on the pair*. The corpus studies the `f`-independent core; MCA needs it for arbitrary
`f`, and the structure does not survive the twist. **Kill criterion fires: the bridge is
decorative for MCA and is recorded as such.**

## 4. The payload: evidence against completeness

`MILE.PTE.CENSUS` [MEASURED]: *"At `n=16, p=257, w=3` the only ones at `a = d₀ = 4` are the
`C(4,2)=6` pairs of distinct blocks, none at `a=5,6`. **At `n=32, p=1153, w=4` the only ones up to
`a=9` are the same six block pairs, but at `a=10 = d₀+2` there are 32 NON-block pairs.** So the
correct statement is 'only blocks up to size `d₀+1`', not 'only blocks'."*

This is the most important thing in the corpus for this thread's open question:

> **On the list side, the tower (blocks) is provably *not* the complete structured family — and the
> first non-tower family appears at `n = 32`, one step beyond where `n = 16` could see it.**

That is precisely the failure mode Round 24 flagged as unresolved and Round 16 demonstrated once
(the quotient mechanism: invisible at `n=16`, dominant at `n=2^20`). It does not transfer
automatically to MCA — §3 shows the objects differ — but it is direct, measured evidence that
**"the two functors are all there is" should be expected to fail**, and that the failure is of the
kind small cells systematically hide.

`MILE.PTE.RIGID` sharpens what "non-block" costs: every colliding pair decomposes uniquely as a
disjoint PTE pair plus a common set, `#colliding(a) = Σ_{a'≤a} #disjointPTE(a')·C(n−2a', a−a')`,
verified exactly on all 13 census rows. So the non-block pairs are genuinely new generators, not
recombinations of blocks.

## 5. State

**Closed this round:** the PTE bridge for MCA (kill criterion, §3).
**Standing:** the safe half is proved on the structured sector; the generic sector is open; twelve
method classes closed or unsupported; completeness is now **doubted on measured evidence** rather
than merely unproved.

## 6. Round 30 registration

1. **Re-examine the five-term model at `n = 32` specifically**, where the corpus found its first
   non-block family. The MCA analogue of `a = d₀+2` is a witness that is a union of cosets **plus
   two loose points** — the partial-pullback stratum of Round 17 P-P3 with `e = 2`. Measure whether
   that stratum beats its predicted `q`-suppressed count. *Kill criterion:* if `e = 2` matches
   P-P3, the corpus's non-block family has no MCA analogue and completeness survives at `n=32`.
2. **The `image` rows** remain outstanding (prediction: no invariant).
3. **Do not attempt:** the twelve closed classes; a poly-in-`n` engine; generality probes.

## 7. Fences

§1–§2 quote corpus claims at their ledger statements; none was re-verified here, and
`MILE.PTE.CENSUS` is tagged MEASURED in the corpus, not proved. §3 is a measurement over random
pairs at three cells: the counts of coincidences are small (24 and 1), so "at or below the null" is
the honest reading and no anti-correlation is claimed. §4's transfer to MCA is explicitly **not**
established — §3 shows the two objects differ; the inference drawn is about *expectations*, not
about the prize. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
