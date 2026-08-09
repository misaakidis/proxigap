# The fundamental problem, what is left to prove, and a registered prediction for δ*

*My own synthesis. The prediction in §4 is registered so it can be scored later.*

## 1. The fundamental problem: three difficulties, each solved, and their intersection

Each of these, alone, is routine. The prize is where all three hold at once.

**(a) The two structures do not share an operation.** The configuration set is a group under
symmetric difference — exponent 2. The syndrome map is a homomorphism for addition mod `p` —
exponent `p` odd. `Hom((Z/2)^n, F_p^q) = 0`. **There is no structure-preserving map at all**, so
every technique must break one side, and breaking either costs *per coordinate*.

**(b) The bound must be worst-case, not average.** If the domain were a group the fibres would be
cosets, hence all equal, and the annealed count would be the answer. It is not a group, and this
is not a gap in imagination: a compatible group law would force flatness, and flatness is measured
false (`Λ_max = 160` against a mean of `96.3` at `(32,6,97)`).

**(c) The parameters sit exactly at critical density.** `q·log₂|F| = 4096 × 256 = 1,048,576 = n`,
identically — that equation *defines* `q`. Measured this session: below that line the lattice is
indistinguishable from random to 4%; above it, arithmetic dominates, up to 150×. The prize is
sited on the boundary, so there is no slack to be lossy with.

> **(a) makes the problem structural, (b) makes it worst-case, (c) removes the room to be
> approximate. Any two of the three are manageable. The prize is the intersection.**

And the budget makes this quantitative: 138.3 bits total, `1.3 × 10⁻⁴` bits per coordinate.
Reconciling (a) always costs per coordinate; (c) forbids paying per coordinate. That is the whole
obstruction in two lines.

## 2. What is left to prove — one direction of one equality

`δ* = max{δ : |Λ(C^{=m}, δ)| ≤ ε*|F| = 2^128}`.

> **CORRECTION (2026-08-09, by me, on running `experiments/orch_coset_staircase.py`).** What this
> section said was wrong, and the error was 2048 grid points wide. I wrote: *"The upper side is
> settled. At `j = 520193` the corpus exhibits `2^250.67` codewords in one ball, so
> `δ* ≤ 520192/2^20`."* **`2^250.67` at `j = 520193` is a class CEILING, not an exhibited family.**
> The attaining witness — the `u = 512` coset family, `C(255,128)` codewords — sits at
> **`j = 522240`**, as `Proxigap/Domain/GDCeiling.lean` and the ATLAS row both say in terms
> (*"the two families were conflated"*; ROUTES.md §3420: *"Sharpness strictly between 520193 and
> 522240 is not established"*). I re-conflated them.
>
> **The correct bracket is `δ* ∈ [0.29289…, 0.498046875)`**, and the interval
> `(520192/2^20, 522240/2^20]` — **2048 grid points** — contains no exhibited family and no proof.
> The conjecture `δ* = 520192/2^20` is a claim about where in that window the answer sits, not a
> claim about one grid step.

**The upper side is settled only at `u = 512`:** `δ ≥ 522240/2^20 = 0.498046875` is refuted, by
`C(255,128) = 2^250.67` codewords — over budget by 122.67 bits.

**The lower side is the entire remaining prize:** show that at `j = 520192` the list stays at most
`2^128`. **And the middle 2047 grid points are untouched by either side.**

Note what `520192/2^20` is: `½ − 0.49609375 = 1/256 = 1/log₂|F|` **exactly**. So the conjecture
δ* = 520192/2^20 is precisely the statement that **the `Θ(1/log|F|)` phenomenon the paper calls
"interesting" is entirely the q-ary capacity gap and nothing further.**

## 3. A numerical coincidence that is not one

My char-0 dimension law from `ORCH_property_audit.md` — a vector constant on cosets of `μ_{2^v}`
kills `p_k` for all `k` not divisible by `2^v`, giving kernel dimension `n / 2^⌈log₂(q+1)⌉` —
evaluated at the prize:

  **`2^20 / 2^13 = 128`.**

Against the banked ladder: the genericity ceiling is `gd(V) ≤ 127 = 128 − 1`, machine-checked; the
refuting family sits at `j = n − q·129 = 1,048,576 − 4096×129 = 520,192` — **exactly the prize grid
point**; and there are exactly 128 cosets of `μ_{8192}`, which is the char-0 span, while the killer
uses 129 of the 256 cosets of `μ_{4096}`.

> **The 128 in the ladder and the 128 in the char-0 kernel are the same 128.** The obstruction
> capping the genericity depth *is* the characteristic-zero coset sector, and the `−1` is the
> normalisation. This was derived here from an `n = 16` measurement and lands on the banked
> prize-scale constant with nothing fitted.

## 4. What I expect — REGISTERED

> **I expect `δ* = 520192/2^20 = 0.49609375` exactly, the q-ary capacity grid point, with the list
> size there of order `10²`, not `2^128`.**

Grounds, in order of weight:

1. **The upper bound is proven and the conjecture is the adjacent grid point.** There is nowhere
   else for the answer to be unless an unknown obstruction exists strictly below capacity.
2. **It is not a marginal call.** If the list at `j = 520192` is `≈ 127`, the prize's `ε*` is
   generous by `2^121`. A conjecture with 121 bits of headroom is a different kind of bet from one
   that is tight.
3. **Every obstruction ever found is a coset family** — coset families, antipodal tails, the
   rung-128 refutation — and the coset sector's dimension is exactly 128, which is exactly where
   the ladder caps. The obstruction class looks closed.
4. **The measured phase diagram supports it**: below criticality the object is generic; above it,
   what survives is precisely the char-0 coset floor, which is small and structured.

**What would falsify it:** any family at `j ≤ 520192` with more than `2^128` codewords that is
*not* derived from cosets. That is the single thing to look for, and finding it would move `δ*`
strictly below capacity.

**Confidence: moderate, and asymmetric.** I would bet on the *value* well above even odds. I would
not bet on a proof appearing, and I want the distinction on the record: **I believe the answer and
I have no route to it.** The route that would deliver it — the ST20 genericity ladder — is banked
as refuted at rung 2 by explicit construction.

## 5. Standing

**BIT-GAIN 0.0000.** §1 and §2 are restatements of banked results; §3 is a derived identification
with nothing fitted; §4 is a prediction, not a theorem. Nothing here proves anything about `Λ_max`
and `δ*` is not moved.
