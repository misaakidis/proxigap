# WHAT WILL PROVE THE PRIZE
**2026-08-16.** A direct answer, assembled from R83–R92's closures. Written to be read against
`LANDING.md` §1.1 (the Grand MCA Challenge) and §11 (the frontier).

---

## 0. The answer in one paragraph

At `ρ = 1/2`, `n = 2^20`, `|𝔽| ≈ 2^{255}`, `ε* = 2^{−128}`, the **upper** half is essentially
settled: `δ* ≤ 63/128 = 0.4921875`, and no coset-structured attack improves it. The **lower**
half — a safety proof for every `δ < 0.4921875` — has not moved past Johnson `= 0.2929`, and
**everything rounds 83–92 established was attack-side**. What will prove the prize is a safety
theorem, and by [BCHKS25] Thm 1.9 that theorem **formally contains a new list-decoding bound for
smooth-domain Reed–Solomon codes**, which is an open problem of independent standing. The prize
is not one step away; it has been *isolated*, not approached.

## 1. The two halves, and where each actually stands

| | statement to prove | status |
|---|---|---|
| **upper** | `ε_mca(𝒞,δ) > ε*` for all `δ > δ*` | **done at `δ* = 0.4921875`** (KKH `s=256`, corpus); and R83's resolution ceiling + R85/R87's ladder show **no coset-structured attack goes lower**, modulo the ternary criterion |
| **lower** | `ε_mca(𝒞,δ) ≤ ε*` for all `δ ≤ δ*` | **Johnson `0.2929` only.** The open window is `[0.2929, 0.4922]` — unchanged since [Hab25] |

**The honest accounting of R83–R92**: the fold filtration, the resolution ceiling, the ternary
reduction, the max-class law, the allowance table, the duality identity — all of it constrains or
explains **attacks**. None of it bounds `ε_mca` from above at any `δ` past Johnson. R83's Lemma
83.1 gives `#bad γ ≤ #{admissible S}`, and at `n = 2^20` that count is `2^{H₂(δ)n}` — vacuous by
`10^6` bits. The programme's real product is a very sharp picture of *why* the safety side is hard,
plus a nearly complete resolution of the attack side.

## 2. The formal prerequisite: the MCA half needs the list half

> **[BCHKS25] Thm 1.9** (LANDING §9, Thm 5.2): if `ε_ca(𝒞, δ+2/n, 1−ρ−1/n) < 1/(2n)` then
> `|Λ(𝒞,δ)| < |𝔽|`. Its authors' own gloss: *"improved bounds on the list-decoding radius of
> Reed–Solomon codes is a prerequisite for any new proximity gaps results beyond the Johnson
> radius."*

`ε* = 2^{−128} ≪ 1/(2n) = 2^{−21}`, so **any safety proof at `δ` immediately yields
`|Λ(RS[μ_n,ρn], δ)| < 2^{255}`** — a list bound for a *smooth* domain strictly beyond Johnson.
No such bound is known. Random domains reach capacity ([AGL24], [GG25] Thm 4.15); smooth domains
have nothing past `1−√ρ`.

> **So the first thing that will prove the prize is a list-decoding bound for smooth-domain RS
> above the Johnson radius.** Everything else is downstream. This is not a technicality — it is
> why the two grand challenges are "almost one problem" ([ABF26] §5).

## 3. What the proof cannot be — six closures, with reasons

| technique | closed by | why |
|---|---|---|
| union bound / first moment over lines | **P-M1** | fails by `4×10³`–`4×10⁴` per rate; the criterion is exact |
| weighted / conditioned second moment | **R88** | the conditioning collapses to R87's recursion — it re-derives, it does not extend |
| list `⟹` MCA ([GCXK25]) | **R86 §1** | output radius `1−√(1−δ_L)` with `δ_L ≤ δ_min` gives **exactly** `1−√ρ` = Johnson, at every rate |
| `K`-body set intersections | **R86 §2** | Jensen gives mean `K`-wise intersection `n(1−δ)^K`; MDS rigidity needs `ρn`; radius `1−ρ^{1/K}` is **decreasing** in `K` |
| metric relaxations (LP, SDP, tensegrity) | **R-T**, `EXPT_the_two_sided_lp_collapses` | two-sided LP `=` packing bound, overshoot `0.9669·n` bits; the complete metric SDP's dual value **is** Johnson |
| entropy / alphabet arguments | **R-A**, **R-I** | `ε_mca` is exactly alphabet-invariant; Shannon entropy carries no information about min-entropy |
| MacWilliams/Krawtchouk duality as *independent* leverage | **R91** | the character sum **evaluates** to the ternary count — same statement, Fourier clothing |

## 4. What the proof must be — four properties, each derived

1. **Not a count.** At `δ = 0.4921875` the annealed value is `2^{−1040561}` and the truth is
   `≥ 2^{−20}`: any bound tight for random instances is vacuous for the adversarial one (R83 §5,
   `MILE.NO.COUNTING`).
2. **One-body.** Every two-body step costs a factor two in the radius; at
   `δ = capacity − 2/256` the pairwise intersection has density `1−2δ = 1/64`, short of `ρ = 1/2`
   by a factor 32 (R86 §4). A proof must bound each bad `γ`'s witness **alone**.
3. **Group-structural.** The fold filtration is the only tool that is exactly lossless (R83), and
   R91 §4 shows the crystal law holds **precisely because `n/2 = φ(n)` for `n` a power of two** —
   at `n=12` it fails outright. Smoothness is the hypothesis, not a convenience.
4. **Non-metric.** Anything that sees only distances returns Johnson (R-T).

## 5. The four surviving candidates, ranked

**(a) Line decoding — the strongest.** [GG25] Thm 4.22: if `𝒞` is `(δ,α,(n+1)/|𝔽|)`-line-decodable
then `ε_mca(𝒞,δ) ≤ α`. It is one-body by construction (a single function `γ ↦ U(γ)` must be
affine), non-metric, and **closed by none of §3**. [ABF26] names it as a concrete route. Needed:
a collinearity theorem for smooth-domain RS past Johnson.

**(b) Deep-hole classification — the most concrete.** Every known attack is *a chord of the packing
with one endpoint in a hole*; kill the hole and the mutual half survives. The corpus has a
**proved** single-pole collapse lemma (`notes/deep_hole_counterexample_attempt.md`), with `m ≥ 2`
open. And the untested bridge: **KKH's hole `1/(x^m−z^m)` has its poles on a `μ_m`-coset — it is a
*crystal* hole**, so R85's ternary reduction may apply to the pole set. Cheap to test at `n ≤ 64`.

**(c) Derandomising the random-domain result.** [GG25] Thm 4.15 gives MCA to capacity for random
domains; [ABF26] §7.6 names derandomisation as open. **One endpoint of the interpolation is already
solved**, which is unusual and is exactly what Guerra-style interpolation needs.

**(d) The syndrome/hole reformulation.** R86 §5: `γ` is good iff its syndrome coset is **deep**, so
safety says *almost every point of every line in syndrome space is a hole*. A covering-radius
statement about lines. Nobody has pushed it.

## 6. The concrete target, four equivalent ways

Prove, for `𝒞 = RS[𝔽,μ_{2^{20}},2^{19}]`, `|𝔽| < 2^{256}`, and every `δ < 63/128`:

- **`ε_mca(𝒞,δ) ≤ 2^{−128}`** — at most `2^{127}` bad `γ`; **or**
- **`|Λ(𝒞,δ)| < |𝔽|`** — the prerequisite list bound (§2); **or**
- at most `2^{127}` codewords of the GRS code `𝒞/f₂` lie within `δ` of a line (R86 §3, zero
  proximity loss); **or**
- all but `2^{127}` points of every line in `𝔽^{n−k}` are cosets of minimum weight `> δn` (R86 §5).

## 7. And what would finish the attack side

One statement, in its three equivalent forms (R91 §2): **`L_p = {d ∈ ℤ^{128} : Σd_iα^i ≡ 0 mod p}`
has no ternary vector concentrating `2^{126.8}` of weight**. Known: certificate `p > 2^{448}`
(193 bits short); first moment `2^{−52.1}`; weighted background `2^{−3.37}`; **measured exactly at
the prize's own parameters for weight `≤ 6`** (R92), which is the *loosest* part — the binding row
is `b = 64` with `2^{188.2}` vectors and `2^{133.2}` of margin.

---

**Bottom line.** The prize will be proved by a **safety theorem**, and that theorem must first
supply a list-decoding bound for smooth-domain Reed–Solomon codes above the Johnson radius. Rounds
83–92 did not approach it; they *isolated* it, closed six general routes with reasons, and reduced
the attack side to one lattice statement. **The prize is not proved.**
