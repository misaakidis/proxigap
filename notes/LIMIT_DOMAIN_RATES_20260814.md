# THE THEORETICAL LIMIT: MCA-up-to-capacity is DISPROVED, the smooth domain is the reason, and our δ* was right
**2026-08-14.** Instruction: target directly what happens at the theoretical limit, on the domain
and the rates; search allowed. The search changed the picture, and one of the changes is a
**correction to this program's target**. Three papers, fetched today:

| ref | content | effect here |
|---|---|---|
| **[CS25]** Crites–Stewart, *On Reed–Solomon Proximity Gaps Conjectures*, eprint 2025/2046 | **disproves** BCIKS correlated-agreement-up-to-capacity, **the WHIR mutual-CA-up-to-capacity conjecture — our exact object** — and DEEP-FRI list-decodability-up-to-capacity. Proposes replacements up to the **list-decoding capacity bound `1−H_q(ρ)`** | **`δ*` is strictly below capacity, as a theorem.** And their replacement bound **coincides with our independently derived `δ*`** |
| **[Kam26]** Kambiré, arXiv 2604.09724 / eprint 2026/782, *Failure of proximity gaps close to capacity* | for RS over a **multiplicative subgroup of a prime field** — exactly the prize's smooth domain — gaps fail at radii `O(1/log n)` below capacity; `2^{Ω_ρ(1/η)}` close points on one line; proof by an additive-combinatorics lemma on **sums of roots of unity** | **the domain is the mechanism**, and it is named |
| [Oka25] Okamoto, eprint 2025/1712, *The Syndrome-Space Lens* | recasts proximity testing as "a single affine line of syndromes traversing a family of low-dimensional subspaces" | **same framing this program derived independently**; treat with caution (§4) |

HANDOFF untouched per instruction. **The prize is not proved.**

---

## 1. The correction: stop aiming at capacity

[CS25] disproves the mutual-correlated-agreement up-to-capacity conjecture outright. Several notes
in this program spoke of "reaching capacity" as the goal — including the previous two rounds, which
adjudicated threads by whether they could reach `δ → 1−ρ`. **That target was never attainable, and
now demonstrably so.** The adjudications stand (those routes were capped anyway, and for reasons
internal to them), but the framing was wrong: capacity was never the answer.

The replacement [CS25] propose is the **list-decoding capacity bound `1 − H_q(ρ)`**. Expanding the
`q`-ary entropy, `H_q(x) = x·log_q(q−1) + H₂(x)/log₂q`, gives

> `1 − H_q(ρ) ≈ 1 − ρ − H₂(ρ)/log₂q`

which is **exactly the formula this program derived from the budget identity**, and identified in
`DELTA_STAR_SANDWICH` as the `q`-ary Gilbert–Varshamov radius (matched there to `10⁻⁶`, the size of
the security shift plus the integer grid). Two independent derivations — ours from a first moment on
the flat arrangement, theirs from list-decoding — land on the same threshold. That is the strongest
external corroboration the program has received, and it converts our `δ*` from a house formula into
the community's proposed answer:

| `ρ` | `δ*_A = 1 − H_q(ρ)` |
|---|---|
| 1/2 | 0.496078 |
| 1/4 | 0.746819 |
| 1/8 | 0.872868 |
| 1/16 | 0.936177 |

## 2. The domain: sums of roots of unity are the mechanism

[Kam26] answers "what is happening on the domain" in one phrase. The failure is constructed **for
multiplicative subgroups of prime fields** — the prize's smooth `ℒ = μ_n`, not a generic evaluation
set — and the engine is an additive-combinatorics lemma on **sums of roots of unity**.

That is precisely the structure this program has been measuring from the other side and could not
name: the `q`-flat defect of `FLAT_INTERSECTION` (identical at `q = 17…257`, so a property of `ℒ`
and not of `|𝔽|`), the torsion-aligned pencils being extremal, the `q`-uniformity of the census.
**All of it is the same phenomenon, and it now has a source and a mechanism.** The smooth domain is
not incidental to the prize; it is the whole difficulty, and picking a generic domain would remove
it.

## 3. Which mechanism fixes `δ*` — the quantitative crux

Two effects compete, and the prize is decided by whichever first pushes `ε_mca` past `2^{−128}`:

- **(A) entropy / GV.** Unsafe once the surplus cannot pay the entropy of the erasure pattern; gap
  below capacity `η_A = H₂(ρ)/255` — the table above.
- **(B) roots of unity.** `n^{c_ρ}` close points on a line at `η = Θ(1/log n)`. This breaches
  `ε* = 2^{−128}` iff `n^{c_ρ} > q·2^{−128} = 2^{127}`, i.e.

  > **`c_ρ > c_crit := 127 / log₂ n`.**

At the prize instance `n = 2²⁰` that is **`c_crit = 6.35`**. So (B) kills the *conjecture* — a
polynomial number of close points where the conjecture predicted none — **without breaching the
prize**, unless its exponent exceeds 6.35. Written as a competition of gaps, the two mechanisms
coincide when the construction's constant `a_ρ` reaches `127·H₂(ρ)/255 = 0.498·H₂(ρ)`, i.e.
`0.498 / 0.404 / 0.271 / 0.168` at the four rates. **(B) determines `δ*` iff `a_ρ > H₂(ρ)/2`.**

**And the margin shrinks with block length**, since `c_crit = 127/log₂n`:

| `log₂ n` | 20 | 24 | 28 | 32 | 36 | 40 |
|---|---|---|---|---|---|---|
| `c_crit` | **6.35** | 5.29 | 4.54 | 3.97 | 3.53 | **3.18** |

The prize's regime allows `k ≤ 2⁴⁰`, so at the top of the range the roots-of-unity exponent needs
only to exceed **≈ 3.1** to decide the prize. **The largest admissible instances are the dangerous
ones** — the opposite of the usual intuition that asymptotics are friendlier — because the security
parameter is fixed at 128 bits while `log n` grows.

> **The two-sided determination the prize asks for is now a comparison of two explicit numbers:
> `c_ρ` from the roots-of-unity construction against `127/log₂n`.** That is the sharpest statement
> of the target this program has produced, and it is checkable rather than atmospheric.

## 4. On the syndrome-space paper

[Oka25] uses the same reformulation this program reached independently — an affine line meeting a
family of low-dimensional subspaces, in syndrome (dual) coordinates, which is exactly
`V_T^⊥ = Z_T·P_{<s}` and the arrangement picture of `FLAT_LATTICE`. Its title claims a *complete
resolution up to capacity*. Two reasons to hold it at arm's length, recorded rather than acted on:
its own regime table states **no rigidity conclusion at `Δ=0` (capacity) without extra structural
assumptions**, and conditional rigidity at `Δ=1` — which is not a resolution at capacity; and
[CS25] proves the up-to-capacity statement **false**, so any claim to establish it needs
reconciling. It is unrefereed. **Registered as a read-and-referee item, not as a source.**

## 5. What this changes for the program

**Retargeted.** The goal is `δ* = 1 − H_q(ρ)`, not capacity. Everything already computed for that
threshold — the sandwich, `s*` per rate, the 255-bit quantization, the overshoot table showing rate
1/16 tightest at +11.1 bits — is aimed correctly and is now corroborated externally.

**Reinterpreted.** The `q`-flat defect, the torsion extremizers and the census's `q`-uniformity are
the smooth-domain failure mechanism seen from inside. The program measured it repeatedly without a
name; it has one.

**Next.** The live quantity is `c_ρ`. Two concrete follow-ups: read [Kam26] properly and extract the
exponent's rate dependence (the abstract fetch gave only `O(1/log n)`); and test the roots-of-unity
mechanism directly at small `n` — build the construction's analogue on `μ_n` and count close points
against `n^{c}`, which would give an empirical `c_ρ` to compare with `6.35`.

## 6. Fences

The three papers were located by search and read at abstract/summary level today; **the PDF of
[CS25] and of [Kam26] did not parse, so no theorem statement here is quoted from the body** — the
`2^{Ω_ρ(1/η)}` form and the `Θ(1/log n)` gap come from the search summary and the arXiv abstract
respectively, and both are **flagged for source verification before any external use**. §3's
arithmetic is exact given those forms, but the forms themselves are second-hand, and the constants
`c_ρ`, `a_ρ` are unknown — §3 is a framework for the comparison, not a determination. The
identification `1 − H_q(ρ) ≈ 1 − ρ − H₂(ρ)/log₂q` is our own expansion and is exact to
`O(1/(q ln q))`. **WEAK-BC and the prize remain open.** HANDOFF untouched per instruction.
