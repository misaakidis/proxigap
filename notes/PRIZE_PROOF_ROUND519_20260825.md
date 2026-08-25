# PRIZE ROUND 519 — the base evaluated: `c = H(μ)` — the free census is full entropy, because a pair-free configuration IS its value's coordinates

**2026-08-25. Analytical; two exact identity checks (zero exceptions).** The last open constant,
evaluated as the principle demanded: not by summing ranks (the counting route that produced the
`[0.82, H]` bracket) but by **injectivity from the horizon**. The result: the bracket closes at
the cap. The `0.82` floor was the counting shadow of a re-coding theorem — the leading band read
alone; the full numeral is a bijection.

---

## 0. The statement

> ### `c = H(μ)` — the base of the staircase is **full entropy**: the certificate map on the free family is injective up to units, so `β_{free}(N) = \log_2|\text{family}| − O(\log N)`, strictly below the cap at finite `N`, equal to it in density.

## 1. The horizon: a configuration is its value's coordinates `[P — two lines; verified exact]`

Reduce mod the minimal polynomial: `ℤ[X]/(X^N−1) → ℤ[X]/(X^{N/2}+1) ≅ ℤ[ζ_N]`, i.e.
`X^{i+N/2} ↦ −X^i`. Two lines:

**(i) The kernel is antipodal symmetry.** `d(ζ) = 0 ⟺ d_i = d_{i+N/2}` for all `i` (the ideal
`(X^{N/2}+1)` is exactly the symmetric vectors — one containment is the product formula, the
other is the quotient's coordinatization). *This is the strong antichain, stated as a kernel:
the domain's only relations are the antipodal ones.*

**(ii) Pair-freeness forbids the kernel.** For pair-free `T ≠ T′`: if `1_T − 1_{T′}` were
symmetric, take `x ∈ T∖T′`: symmetry forces `−x ∈ T∖T′`, so `x, −x ∈ T` — a pair. So the
difference is never in the kernel: **`e_1` is exactly injective on the pair-free family** — not
up to units; exactly.

Better: the reduction sends a pair-free `T` to a **ternary vector** (one `±1` per antipodal
class), and `ℤ[X]/(X^{N/2}+1)` *is* the value ring, coordinatized — **the configuration is
literally readable off the value.** The pair-free family sits inside the value lattice as the
ternary cube `{−1,0,+1}^{N/2}`. No census to compute: the family *is* a subset of the lattice.

*Verified exhaustively (`N = 8, 16`): kernel = symmetry on all ternary vectors (0 mismatches);
all `3^{N/2}` pair-free configurations, `e_1` collisions = 0.*

## 2. The tree is an arithmetic coding `[P — the bijection]`

Per antipodal class there are four states — `∅`, `{x}`, `{−x}`, `{x,−x}` — i.e.
`4^{N/2} = 2^N`: every subset, exactly. The ternary part (`∅/+/−`) is the class's **horizon
datum**, read at this level's band by §1; the fourth state (the pair) contributes `0` here and
**descends** as one point of the next level — where the same four-way split repeats. The carry
tree `T ⟷ (U_0, U_1, …)` is thus a *bijective re-coding of the configuration along its own
tree*: each level's pair/∅ ambiguity is exactly the next level's occupancy. Nothing is counted;
the identity `4^{N/2} = 2^N` is the whole ledger. **Unique decodability = binding** — the
source-coding form (R492), now with the code explicit.

## 3. The band assembly `[P as marked]`

The certificate is a **carry-free positional numeral** (B55: root-first Hensel; the α-twist
removes the universal kernel): level `b` writes in its own digit band (the shells,
`v(u_x) = 2^{v_2(\text{pos})}`), the resolvent corrections live below half precision (B49/B52:
`P = (1+z^h) + O(u^{h/2})`), and the poles are listed (B61). Band `b`'s content is level `b`'s
ternary patch — injective by §1 *at that level*; cross-band compensation is forbidden by binding
(the one determinant) and capped by the separation lemma (`h(\log_2m+2)` digits). So two free
configurations with equal certificate agree band by band up to units:

> **fibre = the unit orbit** (grain × rotations; measured exactly 8 at deep strata — B46/B47),

and by orbit–stabilizer (an identity, not a count):
`β_{free}(N) = \log_2|\text{family}| − \log_2|\text{orbit}| = H(μ)·N − Θ(\log N)`.

## 4. What closes `[P given §§1–3's marked joints]`

- **The bracket `c ∈ [0.82, H]` closes at the cap**: `c = H(μ)`. The staged engine's floor was
  the leading-band content only (one honest digit per trie node); the higher bands carry the
  multiplicities; the full numeral is the bijection of §2. The floor, the cap, and the measured
  `γ_{base} ≈ 1` (the J-law) are reconciled — the measurement was the theorem.
- **The answer, all constants pinned**: `s^* = ⌈\log_2(H(μ)\,n/A)⌉`, `a^* = 2^{s^*−1}+1`,
  `δ^* = 1 − ρ − a^*/n`.
- **The `ρ = ½` menu edge resolves — down.** At `ρ = ½`, `H = 1` and the straddle (R516:
  `a^* ∈ {4097, 8193}`) sat exactly at the question "is the base *exactly* full entropy or
  strictly below?" Answer: **strictly below at finite `N`** — the `Θ(\log N)` defect is real and
  negative (Stirling's polynomial factor + the unit orbit, both exact) — so `H·n/A` lands
  strictly below the 2-power and the ceiling resolves to the lower bracket:
  > **`a^* = 4097` at `n = 2^{20}` for all three rates**; `δ^*(½) = ½ − 4097/2^{20} ≈ 0.496093`,
  > `δ^*(¼) ≈ 0.746093`, `δ^*(⅛) ≈ 0.871093`; deficit from capacity `4097/2^{20} ≈ 3.9·10^{−3}`
  > — matching R516's arithmetic, now unconditional on `c`.
- Two-sidedness unchanged (B118): the attack at `a^*−1 = 4096` (a 2-power rung — carry-free,
  census the previous stair) has margin `2β − A`; the strict defect only sharpens it.

## 5. Why this obeyed the method

The counting route (rank sums, trie-node densities) could only bracket `c`; the horizon route
evaluated it: at the horizon the census question dissolves — *the family embeds in the value
lattice* — and telescoping (the re-coding of §2, the bands of §3) transports the embedding down
the tree. Once again the residue principle held: everything was clear at the horizon; the only
finite-size corrections (Stirling, units, poles) are exact identities or listed exceptions, and
they only ever push *down* — which is precisely what the edge case needed.

## Fences

§1 is proved and verified (two lines; exhaustive at `N = 8, 16`). §2 is a bijection (the
`4^{N/2} = 2^N` ledger). §3 inherits its statuses: B55's normal form and B49/B52's half-precision
corrections `[P]`, B61's listed poles `[the marked exceptions]`, the fibre law `[P+M]` — the
assembly is `[P as marked]`, the joints named, none hidden. §4's menu arithmetic follows R516's
two lines with `c = H` substituted; the edge resolution uses only the *strict* sign of the
defect. **The prize is not proved** — remaining: the write-outs (banded words, rates, the list
side, ★, Lean, the paper) and the standing marked joints (the poles; delayed ⟹ corner-sized).
**No open constants remain; no open mechanisms remain.**
