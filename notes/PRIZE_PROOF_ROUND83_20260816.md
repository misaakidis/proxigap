# THE PRIZE — ROUND 83: the MCA recursion run set-to-set, and the resolution ceiling
**2026-08-16.** Synthesis direction (1) executed: *"run the MCA recursion set-to-set, never
through a distance."* Script `experiments/prize_round83_resolution_20260816.py`; all four
structural claims verified before use.

> **A. THE WHOLE OF `ε_mca` IS A COUNT OF SUBSETS.** For a linear `𝒞` and any `S` with
> `|S| > k`, let `σ_i(S)` be the syndrome of `f_i|_S` in `𝔽^S/𝒞|_S`. Then
>
> > **`γ` is bad via `S` ⟺ `σ₁(S) ∥ σ₂(S)` and not both zero — and then `γ = −σ₁/σ₂` is
> > *unique*.**
>
> So **`ε_mca(𝒞,δ)·|𝔽| ≤ #{S : |S| ≥ (1−δ)n, σ₁(S) ∥ σ₂(S)}`**, with no distance anywhere.
> Verified against LANDING Def 4.3 literally: 120/120 pairs, **0 sets witnessing two `γ`**.
>
> **B. THE FOLD FILTRATION IS EXACT — ZERO RADIUS LOSS.** `RS[μ_n,k] ≅ RS[μ_{n/2},k/2]^{≡2}`
> as codes, and a `μ_2`-closed `S` has the *same* density as its fold. With [Jo26] Thm 4.7
> (interleaving is free for MCA):
>
> > **`ε_mca(RS[μ_n,ρn], δ)` restricted to `μ_{2^j}`-closed agreement sets
> > `= ε_mca(RS[μ_{n/2^j}, ρn/2^j], δ)` — same `δ`, same `ρ`, shorter code.**
>
> **The factor two never appears.** It appears only when a *general* `S` is pushed down, which
> this filtration never does. Verified 400/400 both ways.
>
> **C. MONOTONICITY.** Hence `ε_mca(𝒞_n,δ) ≥ ε_mca(𝒞_{n/2},δ)`: **`δ*` is non-increasing in the
> code length along the 2-power tower, at fixed rate and fixed `δ`.** Verified 40/40 per instance.
> At the bottom (`j = log k`) the code is the constant code on `1/ρ` points and
> `ε_mca ≤ 2^{1/ρ}/|𝔽|` — safe at every `δ`. **The entire prize is the difference between
> level 0 and level `log k`.**
>
> **D. THE RESOLUTION CEILING, AND KKH IS OPTIMAL AT `ρ = 1/2`.** An attack of *resolution `s`*
> (every bad `γ` has a `μ_{n/s}`-closed witness) has at most `N(s,δ) = Σ_{i≥⌈(1−δ)s⌉} C(s,i)`
> bad `γ`. At `ρ = 1/2`, `δ < 1/2`, this is `2^{126.89}` for `s = 128` against a required
> `2^{127}` — **resolution 128 is blocked, by 0.11 bits.** And the least resolution the ceiling
> *permits* equals the least resolution KKH *reaches*, at both field sizes:
>
> | `\|𝔽\|` | `s_min` (ceiling) | `s_KKH` (achieved) | `1−ρ−2/s` |
> |---|---|---|---|
> | `2^255` | **256** | **256** | **0.4921875** |
> | KoalaBear⁶ `≈2^185.93` | **64** | **64** | **0.4687500** |
>
> **So the corpus's `δ* ≤ 0.4921875` is not improvable by *any* coset-structured attack at the
> next rung down — KKH's "misses by 1.00 bit" at `s=128` sits 0.11 bits under a hard ceiling.**

---

## 1. Lemma 83.1 — one bad `γ` per agreement set

Fix `f₁,f₂ : ℒ → 𝔽` and `S ⊆ ℒ`. Write `q_S : 𝔽^S → 𝔽^S/𝒞|_S` for the syndrome map and
`σ_i := q_S(f_i|_S)`.

> `γ` is bad via `S` ⟺ `σ₁ + γσ₂ = 0` and `¬(σ₁ = σ₂ = 0)`.

If `σ₂ = 0` the first condition forces `σ₁ = 0`, excluded; so `σ₂ ≠ 0`, `σ₁ ∈ 𝔽σ₂`, and
`γ = −σ₁/σ₂` is determined. Two consequences, both used below:

- **distinct bad `γ` have distinct witnesses**, so `#bad γ ≤ #{admissible S}`;
- badness is a **parallelism of two syndromes**, a statement about `S` alone. No distance, no
  line geometry, no decoder.

The same argument gives `ε_ca(𝒞,δ)·|𝔽| ≤ #{S : |S| ≥ (1−δ)n}` verbatim (joint agreement on the
witness kills badness in that definition too).

**Verified** (`test_A`, `p=13, n=4, k=2, δ=1/2`): the set-walk reproduces LANDING Def 4.3 exactly
on **120/120** random pairs, with **0** sets witnessing more than one `γ`, and 118 of the 120
pairs had a nonempty bad set (so the test was not vacuous).

**Scope.** At `n = 2^20` the crude form `Σ_{i≥(1−δ)n}C(n,i)/|𝔽| = 2^{H₂(δ)n}/|𝔽|` is vacuous.
The lemma earns its keep only once the family of admissible `S` is cut down — which is §3.

## 2. Theorem 83.2 — the fold filtration, and Corollary 83.3

For `n` even, `k` even and `ℒ` smooth, `f(x) = f₀(x²) + x f₁(x²)` is an `𝔽`-linear **bijection**
`RS[𝔽,ℒ,k] → RS[𝔽,ℒ²,k/2]^{≡2}` (verified 400/400 forward, 400/400 back at `p=17, n=8, k=4`).
It sends `μ_2`-closed sets to sets of the *same relative size*: `|S|/n = |T|/(n/2)`.

> **Theorem 83.2.** `ε_mca(RS[ℒ,k],δ)` computed over `μ_{2^j}`-closed agreement sets equals
> `ε_mca(RS[ℒ^{2^j}, k/2^j], δ)` — **the same `δ`, the same rate, `2^j` times shorter.**

The proof is the fold bijection plus [Jo26] Thm 4.7 (`ε_mca(𝒞^{≡t},δ) = ε_mca(𝒞,δ)`), which is
exactly why the interleaving that the fold produces costs nothing.

> **Corollary 83.3 (monotonicity).** `ε_mca(RS[μ_n,ρn],δ) ≥ ε_mca(RS[μ_{n/2},ρn/2],δ)`, and
> likewise `|Λ(RS[μ_n,ρn],δ)| ≥ |Λ(RS[μ_{n/2},ρn/2],δ)|`. Hence **`δ*_n ≤ δ*_{n/2}`: both grand
> challenges' answers are non-increasing in the code length.**

**Verified** per-instance (`test_C`, `p=17, n=8, k=4, δ=1/4`): every `γ` bad downstairs is bad
upstairs on **40/40** pairs (9 had a nonempty downstairs bad set; 30 were strictly larger
upstairs, so the containment is not trivially an equality of empty sets).

**The bottom of the tower.** At `j = log k` the code is `RS[μ_{1/ρ},1]` — the constant code on
`1/ρ ∈ {2,4,8,16}` points — and Lemma 83.1 gives `ε_mca ≤ 2^{1/ρ}/|𝔽| ≤ 2^{16}/|𝔽|`, safe at
every `δ` below capacity, by a margin of 200+ bits. **So the difficulty is not in the code, the
rate, or the field: it is entirely in how far a general agreement set is from being closed.**

## 3. Theorem 83.4 — the resolution ceiling

> **Definition.** An MCA (or CA) attack has **resolution `s`** if every bad `γ` admits a witness
> set that is a union of cosets of `μ_{n/s}`. (KKH's is: its witnesses are `ψ^{-1}(S)` with
> `ψ : x ↦ x^{n/s}`, and `u₁` is a deep hole, so joint agreement fails on every set of that size.)

> **Theorem 83.4.** A resolution-`s` attack at radius `δ` has
> **`#bad γ ≤ N(s,δ) := Σ_{i ≥ ⌈(1−δ)s⌉} C(s,i)`**, hence `ε ≤ N(s,δ)/|𝔽|`.

Immediate from Lemma 83.1 applied inside Theorem 83.2's filtration: closed witnesses are subsets
of `μ_s`, and there are only `2^s` of them. For `δ` below capacity, `⌈(1−δ)s⌉ ≥ ρs+1`.

**At the flagship (`ρ = 1/2`, exact integers):**

| `s` | `N(s,δ<1/2) = Σ_{i≥s/2+1}C(s,i)` | `C(s, s/2+1)` (what KKH's family has) |
|---|---|---|
| 128 | `2^{126.8947}` | `2^{124.1491}` |
| 256 | `2^{254.9263}` | `2^{251.6616}` |

and `ε* |𝔽| = 2^{127}` at `|𝔽| = 2^{255}`:

> **`2^{126.8947} < 2^{127}` — resolution 128 is blocked by 0.1053 bits (by 1.1053 bits if
> `|𝔽|` is taken at the prize's ceiling `2^{256}`).**

**This is what `ORCH_the_kkh_correction.md`'s "`s = 128` misses `ε*` by 1.00 bit" actually is.**
Not a near-miss to be repaired by a sharper family: the whole universe of resolution-128
agreement sets is 0.11 bits too small. KKH's family sits 2.75 bits under that universe, i.e. it
is already within 2.75 bits of *everything there is* at that resolution.

### The rung ladder, per rate and field size

`s_min` = least power of two the ceiling permits; `s_KKH` = least KKH reaches:

| `\|𝔽\|` | `ρ` | `s_min` | `s_KKH` | `1−ρ−2/s_min` | `1−ρ−2/s_KKH` | |
|---|---|---|---|---|---|---|
| `2^255` | **1/2** | **256** | **256** | **0.4921875** | **0.4921875** | **resolution pinned** |
| `2^255` | 1/4 | 128 | 256 | 0.7343750 | 0.7421875 | 1 rung open |
| `2^255` | 1/8 | 128 | 256 | 0.8593750 | 0.8671875 | 1 rung open |
| `2^255` | 1/16 | 128 | 512 | 0.9218750 | 0.9335938 | 2 rungs open |
| KoalaBear⁶ | **1/2** | **64** | **64** | **0.4687500** | **0.4687500** | **resolution pinned** |
| KoalaBear⁶ | 1/4 | 64 | 128 | 0.7187500 | 0.7343750 | 1 rung open |
| KoalaBear⁶ | 1/8 | 64 | 128 | 0.8437500 | 0.8593750 | 1 rung open |
| KoalaBear⁶ | 1/16 | 64 | 256 | 0.9062500 | 0.9296875 | 2 rungs open |

Two readings, both new:

1. **At `ρ = 1/2` the KKH construction is optimal within the resolution class**, at *both* field
   sizes. Its resolution is the least the counting ceiling allows. Nothing coset-structured
   improves the upper bound by descending a rung.
2. **At `ρ ∈ {1/4, 1/8, 1/16}` there is a one- or two-rung gap** between what the ceiling permits
   and what KKH reaches (26, 58 and 83 bits of family size respectively). That is where a better
   *attack* could exist, and it is a finite, concrete search.

**And the answer moves with the field.** At [ABF26] §6.4's deployed field
(`(2^31−2^24+1)^6 ≈ 2^{185.93}`), `s_min = s_KKH = 64` and the bound is
**`δ* ≤ 0.46875`** — 2.3 percentage points below the `2^{255}` figure. `s = 32` is blocked
(`2^{31} < 2^{57.93}`). **`δ*` is quantized by `log₂|𝔽|`**: `s_min ≈` least power of two above
`log₂|𝔽| − 127`, and `δ* ≤ 1−ρ−2/s_min`.

## 4. The next rung is 2.85 bits away — and it is the corpus's own band problem

What would push `ρ=1/2, |𝔽|=2^{255}` from `0.4921875` to `0.48828125 = 1/2 − 3/256`? By LANDING
C.5, **one more rung below capacity costs one more pinned symmetric function of the `r`-subset —
i.e. one more band condition** (`q` pinned elementary symmetric functions ⟺ `p₁,…,p_q` pinned, by
Newton). And the family must still have `≥ ε*|𝔽| = 2^{127}` members.

At `s = 256`, `r ≈ 130`: there are `C(256,130) = 2^{251.63}` subsets and the condition takes
values in `𝔽_p` with `p ≈ 2^{255}`, so

> the **average** class has `2^{−3.37}` members, and a rung-3 family must be a class
> **over-populated by `2^{130.37}`**.

The only mechanism the programme knows for such over-population is the **crystal** — unions of
`μ_d`-cosets, which pin `p_1,…,p_{d−1}` identically to zero (R82 §3's Bohr condition: `d ∣ n`
closes, `d > w` darkens, and here also `d ∣ r`):

| `q = w` | rung `t` | `δ = 1−ρ−t/s` | family | best crystal class | short by |
|---|---|---|---|---|---|
| 0 | 2 | **0.4921875** | all `129`-subsets, `2^{251.66}` | — (none needed) | **breaks** |
| 1 | 3 | 0.4882812 | `130`-subsets, one pinned | `d=2`: `C(128,65) = 2^{124.15}` | **2.85 bits** |
| 2 | 4 | 0.4843750 | `131`-subsets, two pinned | `131` odd — **no crystal at all** | ∞ |
| 3 | 5 | 0.4804688 | `132`-subsets, three pinned | `d=4`: `C(64,33) = 2^{60.62}` | 66.38 bits |

*(The exact index depends on the quotient step's off-by-one; taking `r=129` instead gives the
`d=2` class `C(127,64) = 2^{123.17}` — the same number R58 §5 hit — and the gap widens to 3.83
bits. Either way the conclusion is the same, and either way the gap is small.)*

> **So the entire distance between the certified `δ* ≤ 0.4921875` and the next rung down is
> 2.85 bits of family size, and the question is exactly:**
>
> > **is `max_λ #{S ⊆ μ_{256} ⊂ 𝔽_p : |S| = 130, Σ_{α∈S} α = λ} ≥ 2^{127}`?**
>
> The antipodal class gives `2^{124.15}` at `λ = 0`. Over `ℚ`, Lam–Leung for `μ_{2^a}` says the
> only vanishing `0/1` sums are unions of antipodal pairs, so `λ = 0` is *the* class — **but that
> argument is characteristic zero**, and KKH's own resultant certificate needs `p > s^{s/2} =
> 2^{1024}`, which `p ≈ 2^{255}` does not satisfy. **Extra collisions mod `p` are not excluded**,
> and whether they can concentrate `2^{127}` subsets on one residue is open.

**This is the corpus's `UMIN.NOGO.COSET.CLASS` / rounding-gap question, at concrete parameters
`(s,p,w) = (256, ≈2^{255}, 1)`.** R81 measured the analogous count exhaustively and found the gap
populated at 2 of 226 cells, both at `p = p_min` — i.e. the gas is empty once `p` is large. If
that measurement is upgraded to a theorem at `s = 256`, **the upper bound `δ* ≤ 0.4921875` is
pinned exactly against every coset-structured attack.** That is the first time the band programme
has had a stated consequence for the prize's own number.

## 5. A correction I owe on my own reasoning

While setting up §1 I computed the *annealed* count `Σ_e C(n,k+e)|𝔽|^{1−e}` and noted it crosses
`2^{-128}` at `δ = 0.4960781`, within `4.7×10⁻⁷` of the Elias radius — reproducing the synthesis's
figure. **That number is not an upper bound on `ε_mca` and must not be read as one.** `ε_mca` is a
*maximum over the pair `(f₁,f₂)`*, and the annealed calculation averages over a random pair. At
`δ = 0.4921875` the annealed value is `2^{−1040569}` while the true value is `≥ 2^{−20}` (KKH) —
wrong by a million bits. The correct general bound is the plain set count of Lemma 83.1;
`MILE.NO.COUNTING` is the corpus's name for exactly this trap, and I walked into it before
catching it.

## 6. Fences

Lemma 83.1 is elementary and is very likely folklore; I found no entry for it in the corpus's
ledger, and the round's weight rests on combining it with §2, not on its novelty. Theorem 83.2
uses [Jo26] Thm 4.7 as LANDING §2.2 states it — an equality — and the fold bijection needs `k`
even and `char ≠ 2`; both hold throughout the prize's regime. Corollary 83.3 is verified only at
`(p,n,k) = (17,8,4)` and only on the lift direction (which is what the proof uses). **Theorem 83.4
constrains only resolution-`s` attacks** — attacks with arbitrary agreement sets are entirely
unconstrained by it, and at `n = 2^20` the unrestricted count is vacuous; the claim that all known
smooth-domain attacks below Elias are resolution-`s` is a *survey* claim about [KKH26], [CS25],
[BCHKS25], not a theorem. §3's `s_KKH` column is read off `ORCH_the_kkh_correction.md`'s
instantiation, whose own fences carry over (`ε_ca ⟹ ε_mca` via Fact 4.5). §4's rung bookkeeping
inherits a one-index ambiguity from the quotient step, stated in place; the crystal counts are
exact. **Nothing here proves any safety statement: the lower half of the prize is untouched, and
`δ*` is bounded above, not determined. The prize is not proved.**
