# PATTERNS AND DIRECTIONS — what rounds 83–95 actually showed
**2026-08-16.** Written in answer to a direct question, after thirteen rounds. Includes the
pattern I least want to report.

---

## The pattern that matters most: the session did not move the safety side

R83–R95 produced five theorems, four route closures, three exact prize-parameter measurements, and
a staircase for `δ*`. **None of it bounds `ε_mca` above at any `δ` past Johnson.** Every result is
attack-side or barrier-mapping. The open window `[0.2929, 0.4922]` is exactly where it was at the
start of the session. That is the honest headline, and the directions below should be weighted
against it.

## Pattern 1 — everything terminates at `ζ^{n/2} = −1`

Four independent routes — unweighted moments (P-M1), weighted moments (R88), the transposition
(R86), duality/characters (R89–R91) — all end at the ternary count, and R90 says why: the conjugate
pairing `z_{i+n/2} = \bar z_i` supplies a **phase-free term** that cannot cancel, and that term *is*
the crystal `C(n/2, s/2)`. R91 §4 then showed the law **requires** `n/2 = φ(n)`, i.e. `n` a power
of two — at `n=12` it fails outright (39 and 72 measured against crystals of 15 and 20).

> **The smooth-domain hypothesis is not a convenience of FRI. It is the difficulty.** A proof must
> engage `−1 ∈ ℒ` directly; anything that treats `ℒ` as a generic `n`-set is proving a different
> theorem (and [GG25] already proved that one).

## Pattern 2 — the barriers are four *different* mechanisms, which is why none reaches another

| barrier | `ρ=1/2` | mechanism |
|---|---|---|
| unique decoding | 0.2500 | **degree** — the Hankel pencil runs out of terms (R95) |
| 1.5 Johnson | 0.2063 | **triple-intersection rigidity** (R86 §2) |
| Johnson | 0.2929 | **pairwise convexity** — Jensen on `Σ_x C(d_x,K)` (R86 §2) |
| the attack ladder | 0.4922 | **divisibility** — `d₀ ∣ r`, `w ∣ k` (R87, R94) |

Four causes, not one obstacle with a constant. **Sharpening any of them cannot reach the others** —
that is a structural reason the window has stood, and it predicts that incremental improvements to
existing theorems will not close it.

## Pattern 3 — the prize's own parameters sit at a critical point

The recurring numbers are not coincidences of my choosing; they follow from
`(ε*, |𝔽|, ρ, n) = (2^{−128}, <2^{256}, 1/2, 2^{20})`:

| quantity | margin |
|---|---|
| crystal `C(128,65)` vs `ε*\|𝔽\|` — at **six** resolution-equivalent rungs | **2.85 bits** |
| R83's resolution-128 block at `\|𝔽\|=2^{255}` | **0.11 bits** |
| square-root cancellation vs the threshold (R90) | **1.18 bits** |
| Heath-Brown–Konyagin vs the `b=2` allowance (R92) | **factor 1.4** |
| width of the `\|𝔽\|` window where `δ* ≤ 0.4921875` holds | **3.85 of 256 bits** |

> **The problem is hard partly because its parameters are tuned to the boundary.** R94's staircase
> makes this concrete: `δ*` steps with `|𝔽|`, and the prize's stated range straddles a step.

## Pattern 4 — my own errors have one shape

Eight self-corrections in thirteen rounds. Nearly every one was **assuming a structure was forced
when it was only typical**:

- the crystal hole forcing fibre-closed agreement sets (R93 — false; agreement sets are polynomial
  zero sets);
- the dual of `RS[μ_n,k]` being `RS[μ_n,n−k]` (R89 — it is degrees `1..n−k`), *and* a sanity check
  that passed vacuously because `itertools.product` varies the last coordinate first;
- the band recursion halving `q` by one rather than by two (R87 — `d₀`, not `2^q`);
- six "counterexamples" produced by running a criterion outside its own validity regime (R88).

> **The failure mode to watch is "typical ⟹ forced".** It also names where to be suspicious next:
> any claim in this corpus of the form "structure X makes the configuration Y-closed".

## Pattern 5 — provable is always ~40× weaker than true, and the gap is not closing

At the one row where a theorem exists, HBK gives 40.3 and the truth is 1. The Delsarte LP overshoots
by `0.9669·n` bits. P-M1 fails by `4×10³`. The annealed count is wrong by `10^6` bits. **The
difficulty is not a missing clever argument; it is that the truth is governed by the *absence of
coincidences* over a fixed prime** — a Diophantine statement, and those are hard by nature.

---

## Directions, ranked by what this session actually supports

**1. Write the conditional theorem. (highest value per effort, and it is already earned.)**
Every route terminates at one statement. So state and prove:

> *If `L_p = {d ∈ ℤ^{128} : Σ d_i α^i ≡ 0 mod p}` contains no ternary vector concentrating
> `2^{126.8}` of weight, then no coset-structured attack beats `δ = 0.4921875` at `ρ=1/2`,
> `|𝔽| ∈ (2^{252.15}, 2^{256})`.*

The chain R83 → R85 → R87 → R94 proves it; nobody has written it as one theorem. The hypothesis is
**finite, checkable, and about one specific `p`**, and R92 verified it exactly for weight `≤ 6`.
This is the session's actual deliverable and it is not yet stated.

**2. Attempt the safety side at `ρ = 1/8` first, not `ρ = 1/2`.**
R94: the crystal consumes **97.8 %** of the budget at `ρ=1/2` but only **54.4 %** at `ρ=1/8`
(margins `2^{2.85}` vs `2^{57.94}`). The prize asks for all four rates. **A proof that must lose
less has more chance of existing**, and every round this session ran at `ρ=1/2` — the hardest rate —
because it is the deployed one. *Heuristic, not a theorem: the crystal is an attack object, so a
larger margin need not make safety easier. But nothing was tried at the easier rates.*

**3. The degenerate branch of the pencil — the one thing this session never touched.**
R95's dichotomy has two alternatives: `≤ t+1` bad `γ`, **or the pencil degenerate and the whole line
close**. I analysed only the first. The second is exactly where CA and **MCA** differ ([ABF26]
Remark 6.7: plain CA does not suffice), so **the MCA-specific content lives in the branch I
skipped.** That is a gap in my own coverage, not a closed route.

**4. Inverse Littlewood–Offord at the binding row.**
R92 located the risk at `b = 64` (`2^{188.2}` vectors, margin `2^{133.2}`), where **no theorem
exists at all** — HBK only speaks to `b = 2`. This is where a genuine analytic advance would come
from, and it is a hard open area (`𝔽_p` inverse theorems are stated for concentration `≫ p^{−1+δ}`,
likely not reaching this regime).

**5. Exploit that the challenge is stated for a *range* of `|𝔽|`.**
[ABF26] fixes `|𝔽| < 2^{256}` with no lower bound and says only "assuming `|𝔽|` is sufficiently
large that `δ*` exists". R94 shows the answer differs across that range. **Resolving the easiest
instance in the stated regime is legitimate progress**, and it has not been attempted.

---

**Fences.** Patterns 1, 2 and 4 are supported by the rounds cited. Pattern 3 is an observation
about the stated parameters, not a claim about intent. Pattern 5 generalises from four data points.
Direction 2 is explicitly heuristic. Direction 1 is the only item that can be executed from what
already exists; 3–5 are research problems. **The prize is not proved, and nothing here changes
that.**
