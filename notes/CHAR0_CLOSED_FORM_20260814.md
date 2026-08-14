# THE CLOSED FORM OF char0(M): the floor is the fold — derivation, verification, consequences
**2026-08-14.** Requested: derive the closed form of `char0(M)`, verify `char0(48) = 10⁸`, and
say what knowing `char0` buys for the problem, the prize, and FRI. Done, done, and answered.

> **Theorem.** Let `M = 2^a·m`, `m` odd, `a ≥ 1`, and
> `char0(M) := #{η ∈ {±1}^M : Σ_c η_c ζ_M^c = 0}`. Then
>
> **`char0(M) = T(m)^{2^{a−1}}`**, where
> `T(m) = #{(β,β′) ∈ ({±1}^m)² : Σ β_v ζ_m^v = Σ β′_v ζ_m^v}`
>
> is the **second moment (replica pair-count)** of the odd part's `±1` value distribution.
> `T(1) = 2`; for an odd prime `p`, **`T(p) = 2^p + 2`**. In particular
> `char0(2^a) = 2^{2^{a−1}}` (the comb) and `char0(2^a·p) = (2^p+2)^{2^{a−1}}`.

Verified exactly (integer meet-in-the-middle in `ℤ[ζ_M]`, no floats,
`experiments/char0_closed_form_20260814.py`, data `notes/data_char0_closed_form.txt`):
**`char0(48) = T(3)^8 = 10^8 = 100,000,000`** — matching the laptop's `W(48,1,b=28)` to the last
digit — plus five more cells and both moment-refinement predictions. HANDOFF untouched.

---

## 1. The derivation

CRT: `c ↔ (u,v) ∈ ℤ/2^a × ℤ/m` with `ζ_M^c = ζ_{2^a}^u·ζ_m^v`. Pair `u` with `u + 2^{a−1}`,
where `ζ_{2^a}` flips sign:

`S = Σ_{u<2^{a−1}} ζ_{2^a}^u·(B_u − B_{u+2^{a−1}})`, with `B_u = Σ_v η(u,v)ζ_m^v ∈ ℤ[ζ_m]`.

Since `gcd(2^a, m) = 1`, `ℚ(ζ_{2^a}) ∩ ℚ(ζ_m) = ℚ`, so `[ℚ(ζ_M):ℚ(ζ_m)] = 2^{a−1}` and
`{ζ_{2^a}^u : u < 2^{a−1}}` is a `ℚ(ζ_m)`-basis of `ℚ(ζ_M)`. Hence `S = 0` **iff**
`B_u = B_{u+2^{a−1}}` for every `u` — `2^{a−1}` *independent* pair conditions, each counted by
`T(m)`. That gives the product form, and explains the perfect squares (`2^{a−1}` is even for
`a ≥ 2`): `c(M) = T(m)^{2^{a−2}}`.

For `T(p)`: `(β−β′)/2 = d ∈ {−1,0,1}^p` must satisfy `Σ d_vζ_p^v = 0`; in the basis
`1,…,ζ^{p−2}` with `ζ^{p−1} = −Σ`, this forces `d` constant, so `d ∈ {0, ±(1,…,1)}`:
`T(p) = 2^p` (from `d = 0`, `β` free) `+ 2`. ∎

## 2. The verification table (all exact)

| `M` | `2^a·m` | closed form | direct count | match |
|---|---|---|---|---|
| 16 | `2⁴·1` | `T(1)⁸ = 256` | 256 | ✓ |
| 24 | `2³·3` | `T(3)⁴ = 10,000` | 10,000 | ✓ |
| 30 | `2·15` | `T(15)¹ = 146,854` | 146,854 | ✓ |
| 32 | `2⁵·1` | `T(1)¹⁶ = 65,536` | 65,536 | ✓ |
| 40 | `2³·5` | `T(5)⁴ = 1,336,336` | 1,336,336 | ✓ |
| **48** | `2⁴·3` | **`T(3)⁸ = 100,000,000`** | **100,000,000** | ✓ |

`T` computed independently for `m = 1,3,5,7,15`: `2, 10, 34, 130, 146,854` — the prime formula
`2^p+2` exact at 3, 5, 7, and `T(15) = 146,854 ≫ 2^{15}+2` (composite odd parts carry `R₃×R₅`
cross-relations; `T` is wildly super-multiplicative: `T(3)·T(5) = 340`). The `M = 30` row tests
exactly this composite case and lands.

**Moment refinement, verified.** For `D` odd moments `k = 1,3,…,2D−1`: `k` coprime to `M` is a
Galois conjugate of the first moment (automatic); `k` sharing an odd prime `p | m` folds the
domain onto `μ_{M/p}` and kills that prime's extras. Verified: `char0(24; k=1,3) = 4,096 =`
comb (the laptop's `(24,2)` plateau, explained); `char0(40; k=1,3,5) = 1,048,576 =` comb
(pre-registered, confirmed). On 2-power domains the floor is the comb **for every `D`**.

**Registered laptop-checkable predictions:** `char0(56) = T(7)⁴ = 130⁴ = 285,610,000` (EXP3
`(56,1)` at any `b > 28`); `char0(48; k=1,3) = 2^{24}`.

## 3. What knowing char0 buys

**For the problem (the two-population law closes at char-0).** The structure term of the
candidate theorem — max-line incidence = generic background + structure — now has its
characteristic-zero part in **closed form for every domain shape**, and it is
**field-independent**: char-0 solutions reduce mod every `p`, so one certificate covers all
`~2^229` admissible prize fields at once. It also finishes the `W3` story: the moment-method
floor `2^{M/2}` was not a weakness of the method but the exact count, and the exact count is now
a formula. And the form itself is telling: `char0 = (replica pair-count of the odd part)^{2-part}`
— the second-moment/replica object the program studied for months *is* the floor, factorized
across the 2-adic tower.

**For the prize (smoothness is extremal, and δ_comb's attack side is a theorem).** The floor
rate is `log₂char0/M = 1/2` bit/point for 2-power `M`, and `1/2 + log₂(1+2^{1−p})/(2p)` when
`p | M`: **+0.0537** bits/point for a factor 3, **+0.0088** for 5, **+0.0016** for 7. So
[ABF26] Def 2.12's 2-power condition is not merely FFT convenience — **2-power domains uniquely
minimize the deterministic near-codeword floor**; the prize is posed at the structurally hardest
domain for an attacker's deterministic population. The attack side of the crossover marker
`δ_comb = 1−ρ−1/log₂p` is now carried by an explicit, closed-form, all-fields certificate; the
open mass of the model is exactly the two measured residues (sporadic accident primes above the
crossover, and the O(1) harvest).

**For FRI (the floor is the fold).** The comb is precisely the set of sign patterns **constant
on the fibres of `x ↦ x²`** — pullbacks through one FRI fold — and such patterns kill every odd
moment by parity (`ζ + (−ζ) = 0`). The `T(p)` extras for `p | M` are the same phenomenon for a
radix-`p` fold (`±(1,…,1)` on `μ_p`-fibres). So the theorem's content in protocol language:

> **The deterministic attack floor of a domain is exactly its fold-descendable population** —
> generated by fibre-pullbacks along whichever subgroup quotients the domain admits. The
> self-similarity FRI exploits for efficiency is the very structure that manufactures the floor
> that sets `δ_comb`.

Consequences: every FRI level domain is again 2-power, so the 2-adic fold tower is
**floor-minimal at every level simultaneously**; the moment refinement says exactly what a fold
does to the floor (moments with `gcd(k,M) = p` fold out the `p`-extras); and any mixed-radix
domain proposal (radix-3 FFT layers and their relatives) now carries a priced deterministic
penalty of +0.054 bits/point. The bicrystal finding (coset unions at 48/48) sits in the same
frame — fold levels see coset unions — and its ledger is the next computable object.

**Fences.** The theorem and `T(p) = 2^p+2` are proved above and verified exactly at six `M` and
five `m`, including one composite odd part; the moment refinement is proved for coprime `k`
(Galois) and verified at the two non-coprime cells, not proved in general. All of this is the
`W(S,D)` model's char-0 layer; the transfer to the prize's `(j,h,level)` bookkeeping remains the
standing caveat, and the two open residues (accidents, harvest) are what still separates
`δ_comb` from a bound on `ε_mca`. Nothing here closes the strip; it closes the floor beneath it.
HANDOFF untouched per instruction.
