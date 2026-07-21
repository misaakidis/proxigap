> ⚠ **CORRECTION 22 (2026-07-21, `sidon_is_newton.md`).** The positive by-product recorded
> here — *`P_w` is `B_2[1]` for every odd `p` and every `w ≥ 2`* — is **universal**: it holds
> for **any** evaluation set, being the `k=2` case of Newton's identities (`k` elements are
> determined by their first `k` power sums). It therefore carries **no arithmetic information
> about `μ_{2^v}`** and must not be cited as a domain property. ⚠ **UNIVERSAL, NOT ARITHMETIC**.
> The main result of this note — `B_2[1] ⇏ B_m[f(m)]` with matching bounds — is unaffected.

# Does `B_2[1]` propagate to `B_m[f(m)]`? — NO, refuted maximally; plus `w`-monotonicity

*2026-07-21. Answers the three-part question on formulation (R3) of `THE_RESIDUE.md`:
`P_w = {(x,x²,…,x^w) : x ∈ μ_n} ⊆ 𝔽_p^w`, `Λ_max(m,w)` = the `B_m` representation constant of `P_w`.
Companion to `sidon_B3_reformulation.md` (the `w=2` dictionary) and `restricted_sumsets.md`.
Adversarial standard: every claim tagged, proofs exhibited or the claim is not made.*

---

## 0. Verdict, in three lines

1. **The implication `B_2[1] ⟹ B_m[f(m)]` is FALSE**, and maximally so: the truth is
   `B_2[1] ⟹ B_m[Θ(k^{m-2}/m!)]` with **matching upper and lower bounds within a factor 2**, both
   elementary. Explicit counterexamples: **Bose–Chowla / Singer sets** and the **full parabola over
   `𝔽_q`** — verified computationally. The separating property is **saturation** (`A ≥ 1`), which the
   corpus already knows (`density_regime_of_the_challenge.md`) is *necessary but not sufficient*.
2. **`Λ_max(m,w)` is monotone non-increasing in `w`** — **[THM]**, two lines. Consequence: the open
   window `1/log n ≲ γ ≲ 1/8` **collapses to its single lowest point**, and the Delsarte-LP region
   `γ ≳ 1/8` is *implied by* any result at smaller `γ` — it is the weakest point of the window.
3. **Literature: nothing in the corpus, nothing recalled externally.** Search prompt at §5.
4. **(Added mid-task.) The deep-hole route is closed, and was already swept four times.** Our object
   is **not** a deep-hole question: the covering radius `n−k` is exactly `w = 0`, where
   `Λ_max(m,0) = C(n,m)` is an **identity** and the quantity is trivially maximal. Deep-hole theory is
   stationed at the one endpoint of the monotone family (THM 5) where our count is combinatorially
   forced. §3.3.

Two by-products worth banking (§1.4, §1.1): `P_w` is `B_2[1]` **as a theorem for every odd `p` and
every `w ≥ 2`** (corpus had it only as `[MEASURED]` at `w=2`), and the Sidon property yields an
**unconditional, arithmetic-free** bound `Λ_max(m,w) ≤ 2·C(n,m)/((n−m+1)(n−m+2))` for all `w ≥ 2`.

---

## 1. Part (1) — the counterexample hunt

### 1.1 The general upper bound `B_2[1] ⟹ B_m[·]` — and it is the *only* thing Sidon buys

**[THM 1]** Let `S` be a `B_2[1]` subset of an abelian group `G`, `|S| = k`. For `m ≥ 2` let
`r_m(z) = #{M ⊆ S : |M| = m, Σ M = z}`. Then for every `z`,

```
        r_m(z) · C(m,2)  ≤  C(k, m−2) ,      i.e.   r_m(z) ≤ C(k,m−2)/C(m,2).
```

*Proof.* Fix `z`. For an `m`-set `M` with `Σ M = z` and any `(m−2)`-subset `T ⊆ M`, the remaining two
elements `{a,b} = M \ T` are distinct elements of `S` with `a + b = z − Σ T`. Since `S` is `B_2[1]`,
that value has **at most one** representation as a sum of two distinct elements of `S`. Hence `T`
determines `M`. So the map `(M, T) ↦ T` from `{(M,T) : Σ M = z, T ⊆ M, |T| = m−2}` to `(m−2)`-subsets
of `S` is injective, and each `M` contributes `C(m, m−2) = C(m,2)` pairs. ∎

Special cases and the honest accounting:

- `m = 3`: **`r_3(z) ≤ k/3`.** (Equivalently: the triples achieving a given `z` are pairwise
  **disjoint** — two triples sharing an element have the same complementary pair-sum, hence are
  equal.)
- Asymptotically `r_m(z) ≤ (2 + o(1))·k^{m−2}/m!`.
- **Exact comparison to the trivial bound.** `C(k,m−2)/C(m,2) = 2·C(k,m)/((k−m+1)(k−m+2))`. So Sidon
  buys **exactly a factor `(k−m)²/2` over `C(k,m)`** — nontrivial, but for `m = Θ(n)` it is
  `2^{Θ(n)}/n²`, i.e. **nowhere near `poly(n)`**. Sidon is worth two elements, no more.

**[THM 1′] (the `j`-step ladder, same proof).** If `S` is `B_j[g_j]` then
`r_m(z) ≤ g_j · C(k, m−j)/C(m,j)`. Applied to `P_w` with `g_j = Λ_max(j,w)`:
`Λ_max(m,w) ≤ Λ_max(j,w) · C(n,m−j)/C(m,j)`; the `j = m−1` case is the step-down recursion
`Λ_max(m,w) ≤ (n/m)·Λ_max(m−1,w)`, whose iterate from `m` down to `2` is exactly THM 1.
**Consequence (negative):** proving `Λ_max(m₀,w) ≤ poly(n)` at one `m₀` propagates upward only at cost
`n^{m−m₀}`. **There is no free uniformity in `m` from the ladder.** `[DERIV]`

### 1.2 The matching lower bound — the implication is refuted

**[THM 2] (pigeonhole).** For any `S ⊆ G`, `max_z r_m(z) ≥ C(k,m)/|Σ^∧_m(S)| ≥ C(k,m)/|⟨S⟩|`, where
`Σ^∧_m(S)` is the `m`-fold restricted sumset and `⟨S⟩` the subgroup generated. *(Averaging; all
`C(k,m)` sums land in `Σ^∧_m(S) ⊆ ⟨S⟩`.)*

**[THM 3] (refutation).** Extremal Sidon sets have `k ≍ |⟨S⟩|^{1/2}`. **Bose–Chowla:** for a prime
power `q`, `B = {a ∈ [1,q²−1] : θ^a − θ ∈ 𝔽_q}` (`θ` primitive in `𝔽_{q²}`) is a `B_2[1]` set of size
`q` in `ℤ_{q²−1}`, and generates it. **Singer:** a planar difference set of size `q+1` in
`ℤ_{q²+q+1}`. For either,

```
        max_z r_m(z)  ≥  C(q, m)/(q²−1)  =  (1+o(1))·q^{m−2}/m!  =  Θ_m(k^{m−2}).
```

Together with THM 1 (`≤ 2k^{m−2}/m!`) this pins the constant to `Θ(k^{m−2}/m!)` **within a factor 2**.
Hence:

> **There is no function `f(m)` of `m` alone with `B_2[1] ⟹ B_m[f(m)]`.** Already at `m = 3` the
> constant is `Θ(k)`, and `k/3` is attained (§1.3). The failure is not marginal; it is extremal.

**[MEASURED]** Bose–Chowla `B ⊂ ℤ_{q²−1}`, `|B| = q`, Sidon verified exhaustively over all `C(q,2)`
pairs at every row:

| `q` | `N=q²−1` | `B_2[1]`? | `max r_3` | `C(q,3)/N ≈ q/6` | `max r_4` | `C(q,4)/N ≈ q²/24` | THM 1 cap `C(q,2)/6` |
|---|---|---|---|---|---|---|---|
| 11 | 120 | ✓ | 3 | 1.83 | 5 | 5.04 | 9.2 |
| 17 | 288 | ✓ | 4 | 2.83 | 12 | 12.04 | 22.7 |
| 23 | 528 | ✓ | 5 | 3.83 | 21 | 22.04 | 42.2 |
| 29 | 840 | ✓ | 6 | 4.83 | 33 | 35.04 | 67.7 |
| 31 | 960 | ✓ | 7 | 5.17 | 38 | 40.04 | 77.5 |
| 37 | 1368 | ✓ | 8 | 6.17 | 56 | 57.04 | 111.0 |

`max r_3` grows **linearly in `k = q`**; `max r_4` tracks the pigeonhole average `q²/24` to within a
few percent (`56` vs `57.04`, `38` vs `40.04`). Both are sandwiched exactly as THM 1 + THM 2 predict.

### 1.3 The sharpest counterexample: the *full* parabola over `𝔽_q`

This one is the most instructive because it is **the same curve as ours, with the parameter set
enlarged from `μ_n` to all of `𝔽_q`**.

**[THM 4]** `S = {(x, x²) : x ∈ 𝔽_q} ⊆ 𝔽_q²`, `q` odd, `|S| = q`. Then `S` is `B_2[1]`, and
`max_z r_3(z) = Θ(q) = Θ(|S|)`.

*Proof of Sidon.* `x+y = u+v` and `x²+y² = u²+v²` give `e_1` and `e_2 = (e_1²−p_2)/2` equal, so
`{x,y}` and `{u,v}` are the root sets of the same quadratic. ∎

*Why `r_3` is huge.* A triple `{x,y,z}` sums to `(a,b)` iff `e_1 = a` and `e_2 = (a²−b)/2`. That fixes
**two** of the three coefficients of the monic cubic `X³ − e_1X² + e_2X − e_3`, leaving `e_3` **free
over all of `𝔽_q`**. By the `S_3`-Chebotarev/Dirichlet statistics for cubics, `≈ 1/6` of the `q`
choices of `e_3` split into three distinct roots of `𝔽_q`. Hence `r_3(a,b) ≈ q/6`, and it is capped at
`q/3` by THM 1. `[THM for the framing; the 1/6 density is [DERIV] from standard cubic-splitting
statistics — the measurement below is the load-bearing evidence.]`

**[MEASURED]** (Sidon verified exhaustively each row.)

| `q` | `B_2[1]`? | `max r_3` | `q/6` | THM 1 cap `q/3` | `max r_4` | `q²/24` |
|---|---|---|---|---|---|---|
| 17 | ✓ | 3 | 2.8 | 5.7 | 9 | 12.0 |
| 31 | ✓ | 10 | 5.2 | 10.3 | 40 | 40.0 |
| 61 | ✓ | 20 | 10.2 | 20.3 | 155 | 155.0 |
| 101 | ✓ | 17 | 16.8 | 33.7 | — | 425.0 |
| 151 | ✓ | **50** | 25.2 | **50.3** | — | 950.0 |

At `q = 31, 61, 151` the max **attains the THM 1 ceiling `⌊q/3⌋` exactly**. `max r_4` matches `q²/24`
to the unit (`40` vs `40.0`, `155` vs `155.0`). So THM 1 is tight and the parabola is an extremal
witness.

### 1.4 What the counterexamples have that `μ_n`'s moment curve does not

**The separating property is SATURATION, not Sidon-ness, not spanning, not "curve structure".**
Define `A_m(S) = C(k,m)/|Σ^∧_m(S)|`. THM 2 says `max r_m ≥ A_m`.

| set | `k` | ambient / `⟨S⟩` | `A_3` |
|---|---|---|---|
| Bose–Chowla / Singer | `q` | `≈ q²` | `≈ q/6 ≫ 1` |
| full parabola in `𝔽_q²` | `q` | `q²` | `≈ q/6 ≫ 1` |
| `P_w` over `μ_n`, `w = γn` | `n` | `p^w` | `C(n,m)/p^w = A ≪ 1` |

Every counterexample is **saturated**: it is an extremal Sidon set, size `≍ √|⟨S⟩|`, and the
`m`-fold sums have nowhere to go. `P_w` is **unsaturated** in the open window. Quantitatively:

```
    log₂ A  =  log₂ C(n,m) − w·log₂ p  ≤  n − γ n log₂ p ,
    so   A < 1   ⟸   γ > 1/log₂ p   ( = 1/(2 log₂ n) at the critical density p ≈ n² ).
```

> **[DERIV] The counterexample mechanism is exactly the KKH strip.** The pigeonhole obstruction
> bites precisely for `γ ≲ 1/log₂ p ≍ 1/log₂ n`, which is exactly the region where `THE_RESIDUE.md`
> records (R) as **FALSE** (KKH `2026/782`), and exactly where `lambda0_growth.md` finds `Λ₀` goes
> super-poly. **This is a consistency check, not a discovery** — `density_regime_of_the_challenge.md`
> §3 already records `A` crossing `1` only within `Θ(1/log n)` of capacity. The new content is the
> *identification*: the thing an extremal Sidon set violates, and the thing KKH exploits, are the
> same functional `A`.

**Two anti-refinements that must be recorded, because they are the traps:**

- **Global sparsity is NOT the separating property.** Embed a Bose–Chowla set `B ⊂ ℤ_{q²−1}` into
  `G = ℤ_{q²−1} × ℤ_M` as `(b,0)`. It is still `B_2[1]`, it is now arbitrarily sparse in `G`
  (`k/|G|^{1/2} → 0`), and `max r_3 = Θ(k)` is unchanged. The invariant must be computed in `⟨S⟩` (or
  in the restricted sumset), never in the ambient. `[THM, trivial]`
- **`P_w` genuinely passes this test.** `⟨P_w⟩ = 𝔽_p^w` for `n ≥ w`: additive subgroups of `𝔽_p^w` are
  `𝔽_p`-subspaces, and the Vandermonde on any `w` distinct nodes of `μ_n` is invertible. `[THM]`
  (Corpus already verified the `w=2` non-degeneracy differently: `≤2` points of `P_2` on any affine
  line, `restricted_sumsets.md` §3.2.)

**Therefore, the thing a proof must consume, stated exactly.** THM 2 gives
`Λ_max ≥ C(n,m)/|Σ^∧_m(P_w)|`, so `Λ_max ≤ poly(n)` **forces** `|Σ^∧_m(P_w)| ≥ C(n,m)/poly(n)` — the
`m`-fold restricted sumset must be nearly as large as the number of `m`-subsets. This is a *necessary*
condition and it is **essentially equivalent to (R)**, so it is not a new handle; it is a restatement.
Being adversarial: this is the same wall as `restricted_sumsets.md` §0 (support-vs-max direction
mismatch), reached from the other side.

**Honest bottom line for part (1).** The counterexample hunt succeeded completely — the implication is
false and I can exhibit tight witnesses — but the property it isolates (`A < 1`) is already banked in
the corpus and is already known to be insufficient (the open window is entirely inside `A ≪ 1`). So
part (1) **closes a route rather than opening one**: it proves that no argument using only
"`P_w` is a Sidon set" can reach the target, and it quantifies exactly how much such an argument can
ever give (THM 1: a factor `(n−m)²/2`).

### 1.5 The one positive by-product

**[THM] `P_w` is `B_2[1]` for every odd `p`, every `n`, and every `w ≥ 2`.** Proof: a `P_w`
collision projects (drop coordinates `3..w`) to a `P_2` collision, and `P_2` is `B_2[1]` by the
`e_1,e_2` argument of THM 4, which needs only `2 ∈ 𝔽_p^×`. This **upgrades the corpus's
`[MEASURED]` (`sidon_B3_reformulation.md` §1, `restricted_sumsets.md` §3.3) to `[THM]`**, uniformly
in `w`.

Combining with THM 1: **`Λ_max(m,w) ≤ 2·C(n,m)/((n−m+1)(n−m+2))` unconditionally, for all `w ≥ 2`,
all `n`, all odd `p`.** Arithmetic-free, no `p`-dependence, no Weil. For fixed `m` this is
`O(n^{m−2})` — e.g. `Λ_max(4,w) = O(n²)`, weaker than the corpus's `O(n^{3/4})` conic bound at `m=4`
but obtained with no algebraic geometry. It is **not** uniform in `m` and does **not** bear on the
residue.

---

## 2. Part (2) — monotonicity in `w`

**[THM 5] `Λ_max(m,w+1) ≤ Λ_max(m,w)` for every `m, n, p, w ≥ 1`.**

*Proof.* Let `π : 𝔽_p^{w+1} → 𝔽_p^w` drop the last coordinate; `π` is a group homomorphism and
`E_w = π ∘ E_{w+1}` (the first `w` elementary symmetric functions are the first `w` coordinates of
the first `w+1`). Hence for every `z ∈ 𝔽_p^{w+1}`,
`E_{w+1}^{-1}(z) ⊆ E_w^{-1}(π(z))`, so `|E_{w+1}^{-1}(z)| ≤ |E_w^{-1}(π(z))| ≤ Λ_max(m,w)`. Take the
max over `z`. ∎

Identically in the (R3) language: `π` maps `P_{w+1}` bijectively onto `P_w` and commutes with
addition, so each `B_m`-fibre of `P_{w+1}` injects into a `B_m`-fibre of `P_w`. The fibres only
shrink. (It is as immediate as expected.)

**[MEASURED] sanity check.** `Λ_max(m,w)` for `w = 1,2,…`:

| `n` | `p` | `m` | `Λ_max` by `w = 1,2,3,…` | non-increasing? |
|---|---|---|---|---|
| 16 | 97 | 4 | 44, 4, 4, 1 | ✓ |
| 16 | 97 | 6 | 136, 5, 3, 1, 1, 1 | ✓ |
| 16 | 97 | 8 | 198, 8, 6, 2, 2, 2, 2, 1 | ✓ |
| 16 | 257 | 4 | 28, 4, 4, 1 | ✓ |
| 16 | 257 | 6 | 56, 4, 3, 1, 1, 1 | ✓ |
| 16 | 257 | 8 | 70, 6, 6, 2, 2, 2, 2, 1 | ✓ |

(Exhaustive over all `C(16,m)` subsets. `Λ_max(m,m) = 1` always, as it must be.)

### 2.1 Exact consequence for the open window `1/log n ≲ γ ≲ 1/8`

**(a) The window collapses to its low endpoint.** `[THM, from THM 5]` Fix any `n, p, m, C`. If
`Λ_max(m, w₀) ≤ n^C` then `Λ_max(m, w) ≤ n^C` for **every** `w ≥ w₀`. Therefore:

> Proving (R) at the single value `w₀ = ⌈γ₀ n⌉` with `γ₀ = c/log₂ n` (the KKH boundary) proves it
> **throughout the open window and everywhere above it**, uniformly in `m`. The window is not a
> family of problems; it is one problem, at its lower edge.

**(b) The proved upper region is the *weakest* point, and gives nothing downward.** The Delsarte-LP
result at `γ ≳ 1/8` is **implied by** any result at any smaller `γ`. Conversely a bound at `γ = 1/8`
carries **zero** information about `γ = 1/16`. `[THM]` Being adversarial: this means the LP work,
though certified and sharp at `2n−2`, sits at the easiest end of the window in the monotone order —
it cannot be extended downward by refinement, only replaced.

**(c) Falsity propagates downward, truth upward; hence a single threshold.** `Λ_max(m, γn)` is
non-increasing in `γ`. KKH gives super-poly for `γ = o(1/log₂ n)`; LP gives poly for `γ ≳ 1/8`
(conditional on `ε = poly(n)`). So for each `(n,m,C)` there is a well-defined threshold
`w*(n,m,C) = min{w : Λ_max(m,w) ≤ n^C}`, and with `γ*(n,C) = max_m w*(n,m,C)/n`:

```
        c/log₂ n  ≲  γ*(n,C)  ≲  1/8 ,
```

and **(R) ⟺ `γ*(n,C) = O(1/log n)` for some constant `C`.** The residue is therefore a
**threshold-location problem in one real parameter**, not a two-parameter region. `[DERIV]`

**(d) What monotonicity does NOT give.** It is monotonicity in `w` at fixed `(n,p,m)` only. The
uniformity in `m` — which `THE_RESIDUE.md` §3 identifies as the actual content of the residue
(`N_sp` grows with `m`, peaking near `m ≈ n/2`) — is **completely untouched**. THM 1′ §1.1 shows the
Sidon ladder cannot supply it either. So (a)–(c) are a genuine simplification of the *statement*, and
no progress at all on the *difficulty*: the hardest point of the window is `(w, m) = (n/log₂ n, ~n/2)`,
which is exactly the computationally unreachable corner.

---

## 3. Part (3) — literature

### 3.1 Corpus search (done first, as instructed)

Searched all 29 `lit_sweep*.md`, plus `notes/*.md` and `tex/` for `Sidon`, `B_h[`, `B_2[1]`,
`Bose–Chowla`, `Singer`, `perfect difference set`, `Erdős–Turán`, `Veronese`, `moment curve`.

| corpus source | what it holds | relation to this note |
|---|---|---|
| `sidon_B3_reformulation.md` | the `w=2` dictionary; `P_2` is `B_2[1]`; verdict "**vocabulary**, not leverage" for the mod-`p` part; **`[NONE FOUND]`** for any `B_3[g]` *upper* technique beating energy | direct predecessor; this note **proves** its unproved assertion "does not propagate" (§1.3 of that note) and quantifies it |
| `restricted_sumsets.md` | DdSH / Károlyi / Combinatorial-Nullstellensatz all **wrong direction**; support measured maximal; `P_2` Sidon `[MEASURED]` | §1.4 here reaches the same wall from the lower-bound side |
| `lit_sweep4` §"Sum-product / Sidon / dissociated" | **`[INSPIRE]` only, `[NOT FOUND]` as a list theorem** | confirms absence |
| `lit_sweep28` (BCH ternary near-min weight) | **`[NOT FOUND]`** | (R5) face, still empty |
| `density_regime_of_the_challenge.md` §3 | `A ≪ 1` throughout the interior band, crossing `A=1` only in the KKH strip | **is** the saturation functional of §1.4; the coincidence is banked, not new |
| `lambda0_growth.md` | `Λ₀` poly ⟺ `γ ≳ 1/log₂ n`, matching KKH `2^{Ω(1/η)}` exactly | fixes the constant used in §1.4 and §2.1 |

**Routes on the do-not-rerun list** (`handoff_2026-07-20_layer2_frontier.md`): none of the eight
tried routes is touched here — this note is elementary combinatorics on the (R3) face, and it
**closes** the Sidon-propagation route rather than re-running any listed one.

### 3.2 `B_h[g]` of the Veronese over a multiplicative subgroup — status

**`[NOT FOUND]` in the corpus, and I do not recall it externally.** What is standard and adjacent:

- **Bose–Chowla (1962)** — `B_h` sets of size `q` in `ℤ_{q^h−1}` from `𝔽_{q^h}`; these are `B_h[1]`
  *by construction for one specific `h`*, and (by THM 3 applied with that `h`) have `B_{h+1}`
  constant `Θ(k^{h−1})`. So the Bose–Chowla family is a **counterexample generator at every level**,
  not a source of propagation. `[THM, from §1]`
- **Singer (1938) / planar difference sets** — same, `h = 2`.
- **Cilleruelo, Ruzsa, Green (`B_h[g]` extremal sizes)** — bound `|S|` given `(h,g,N)`; per
  `sidon_B3_reformulation.md` §0 these bound `g` *from below* given size, i.e. **the wrong
  direction**, which §1.4 here re-derives as THM 2.
- What is **absent**: any worst-case `B_h[g]` upper bound for a *specific algebraic set* that does not
  route through energy / Cauchy–Schwarz. That absence is exactly the residue.

I did not fetch external sources (per instruction). Search prompt below.

### 3.3 The deep-hole question, assessed (coordinator's mid-task request)

**Two answers, both negative, and the first is a correction.**

**(i) The deep-hole literature IS already in the corpus — in four independent places.** The
coordinator's premise that it "does not appear in our corpus" is incorrect; recording this so the
sweep is not run a fifth time:

| corpus location | coverage | verdict |
|---|---|---|
| `cluster_count_Nt.md` **Q1** ("Coset weights / deep holes / MDS cosets") | Cheng–Murray conjecture **+ successors Wu–Hong, Li–Wan, Liao, Zhuang–Cheng–Li, Kaipa, Zhang–Wan–Kaipa**; Li–Wan distance distribution (TIT 2020, arXiv:1806.00152) and its improvement (arXiv:2205.02277); Bonneau / Davydov–Marcugini–Pambianco MDS coset weight distributions; Davydov et al. GDRS weight-2 cosets | **all [BREAKS]** |
| `lit_sweep4` **Q3** | Cheng–Murray / Li–Wan / deep-hole classification line; Guruswami–Vardy | **[VERIFIED] weights, [NOT FOUND] for our functional** |
| `lit_sweep12` **§7** | Helleseth coset weight distributions; Cohen–Honkala–Litsyn–Lobstein *Covering Codes*; deep holes for GRS (incl. arXiv:1309.3546) | **"partial (covering radius known); not applicable to max ternary coset fibers"** |
| `rs-list-decoding-smooth-domains-notes.md` **§2.4** | "Deep-hole connection (Li–Wan / Cheng–Murray mechanism)" | worked out explicitly |

`lit_sweep4` and `lit_sweep5` both carry "deep-hole / Li–Wan full-field coset tech" on their
**explicit do-not-re-report dead-end lists**. Guruswami–Vardy (deep-hole decision is coNP-complete)
is `[VERIFIED]` with *negative* usefulness: it is a computational hardness result and does not
obstruct **existence**, which is what the prize needs.

**(ii) Our object is NOT a deep-hole question — and monotonicity (§2) says exactly why.**

Deep holes are the words `u` with `d(u,C) = ρ(C) = n−k`. Two structural mismatches, the second
decisive:

- **Different functional.** A deep hole is an extremal-**minimum** statement about a coset (it has
  *no* word below weight `n−k`). `Λ_max` is an extremal-**count** statement (some coset has *many*
  words at weight `n−m`). These point in opposite directions on the same object: the deep-hole
  certificate is emptiness, ours is crowding. No classification of leader weights upper-bounds a
  count. This is `cluster_count_Nt.md` Q1's "wrong end of the distribution", and `lit_sweep12` §7's
  verdict, independently reached.

- **Decisive: the deep-hole radius is the `w = 0` endpoint of our monotone family, where our
  quantity is *trivially maximal*.** `[THM]` Agreement `m` and redundancy `w` satisfy `w = m − k`, so
  the covering radius `n−k` is exactly `m = k`, i.e. `w = 0`. At `w = 0` there are no symmetric-function
  constraints at all, so

  ```
        Λ_max(m, 0) = C(n, m) ,     and at m = k :  Λ_max(k,0) = C(n,k).
  ```

  This is not a bound that happens to be weak — it is an identity, and it reproduces the standard
  covering-radius fact already in the corpus (`rs-list-decoding-smooth-domains-notes.md` §2.4:
  `eval(x^k)` is a deep hole with **exactly `C(n,k)`** codewords at distance `n−k`, because for a
  deep hole every one of the `C(n,k)` `k`-subsets interpolates to a distinct codeword of agreement
  exactly `k`).

  By **THM 5**, `Λ_max(m,w)` is non-increasing in `w`, and the entire content of the residue is the
  **collapse from `C(n,k)` at `w = 0` to `poly(n)` at `w = γn`**. Deep-hole theory is stationed at
  the one endpoint of that trajectory where the value is combinatorially forced and maximal, and it
  is strictly inside the covering radius that our counting happens (`n−m < n−k` since `m > k`).

  > **Conclusion.** Deep-hole results cannot carry information about the regime where `Λ_max` must be
  > small, because they are theorems at the exact parameter where `Λ_max` is trivially largest. This
  > is an impossibility of the same kind as the MacWilliams-blindness result (`PHYSICS_REALITIES.md`
  > §4), not a shortfall in strength: it is not that the deep-hole bounds are weak at `w = γn`, it is
  > that their defining parameter is `w = 0`. `[DERIV, from THM 5 + the identity Λ_max(m,0)=C(n,m)]`

**(iii) On the "uniform bounds for multiplicative-subgroup evaluation sets" hope.** The deep-hole
line is overwhelmingly stated for `D = 𝔽_q` or `|D| ∈ {q, q−1}` (full field / punctured field);
`cluster_count_Nt.md` Q1 records this as one of three independent `[BREAKS]` reasons, alongside
`√q` Weil errors being vacuous past the annealed cutoff and the received word needing to be a
low-degree evaluation rather than an arbitrary word. Our `μ_n` has **huge index** in `𝔽_p^×`. So even
setting aside (ii), the domain hypothesis fails. `[VERIFIED from corpus]`

**What does survive from the coordinator's framing.** The complaint "our methods average, the
question is extremal" is confirmed by an *independent fourth* route in this note: THM 2 (pigeonhole)
is the averaging bound, and it is a **lower** bound on `Λ_max`; §1.4 shows every averaging functional
(`A`, the partition function, the MacWilliams enumerator) is one-directional in the same way. The
counterexamples of §1 are precisely sets where the average equals the max — which is why averaging
methods cannot distinguish them from `P_w`, and is the sharpest form of the complaint I can offer.

---

## 4. Ledger

| claim | tag |
|---|---|
| `B_2[1] ⟹ r_m(z) ≤ C(k,m−2)/C(m,2) = 2C(k,m)/((k−m+1)(k−m+2))` | **[THM]** (§1.1, proof given) |
| `j`-ladder `Λ_max(m,w) ≤ Λ_max(j,w)·C(n,m−j)/C(m,j)`; no free `m`-uniformity | **[THM]** / **[DERIV]** (§1.1) |
| `max_z r_m ≥ C(k,m)/|Σ^∧_m(S)|` | **[THM]** (§1.2, pigeonhole) |
| **`B_2[1] ⇏ B_m[f(m)]`**; truth is `Θ(k^{m−2}/m!)`, tight within factor 2 | **[THM]** (§1.2) |
| Bose–Chowla `B_2[1]`, `max r_3 = Θ(k)`, `max r_4 ≈ k²/24` | **[MEASURED]**, `q ≤ 37`, exhaustive |
| Full parabola over `𝔽_q` is `B_2[1]` with `max r_3 = ⌊q/3⌋` attained | **[THM]** (Sidon) + **[MEASURED]** (`q ≤ 151`) |
| Separating property = **saturation `A ≥ 1`**, computed in `⟨S⟩` not the ambient | **[DERIV]** (§1.4) |
| Saturation threshold `γ ≍ 1/log₂ p` = the KKH strip | **[DERIV]**; underlying fact already banked in `density_regime_of_the_challenge.md` §3 |
| `⟨P_w⟩ = 𝔽_p^w` for `n ≥ w` | **[THM]** (Vandermonde) |
| `P_w` is `B_2[1]` for all odd `p`, all `w ≥ 2` | **[THM]** — upgrades corpus `[MEASURED]` |
| `Λ_max(m,w) ≤ 2C(n,m)/((n−m+1)(n−m+2))` unconditional, all `w ≥ 2` | **[THM]** — arithmetic-free; **not** poly, **not** `m`-uniform |
| **`Λ_max(m,w+1) ≤ Λ_max(m,w)`** | **[THM]** (§2, proof given) + **[MEASURED]** (6 parameter sets) |
| Open window collapses to `w₀ = ⌈cn/log₂ n⌉`; LP region is implied by it | **[THM]** (§2.1a,b) |
| Residue ⟺ single threshold `γ*(n,C) = O(1/log n)` | **[DERIV]** (§2.1c) |
| Monotonicity says nothing about `m`-uniformity | **[THM, negative]** (§2.1d) |
| `B_h[g]` for Veronese over a multiplicative subgroup | **[NOT FOUND]** — corpus + recall |
| `Λ_max(m,0) = C(n,m)`; covering radius `n−k` ⟺ `w = 0` | **[THM]** (§3.3) |
| Deep-hole literature cannot apply (it is stationed at `w = 0`) | **[DERIV]** — impossibility, not shortfall |
| Deep-hole line already swept 4× in corpus, all `[BREAKS]` | **[VERIFIED]** — corrects the mid-task premise |

**Honest scope.** Part (1) is a complete success as a *refutation* and a complete failure as a
*lead*: it proves the Sidon route is capped at a `(n−m)²/2` saving and identifies the separating
property as one the corpus already knew was insufficient. Part (2) is correct and immediate, and it
genuinely simplifies the statement of the residue (one parameter, one endpoint) while providing zero
leverage on the binding difficulty (uniformity in `m`). Nothing here bounds the gas. The only
transferable gains are the two banked facts of §1.5 and the reframing of §2.1.

*Artifacts:* verification scripts run inline this session (Bose–Chowla construction + exhaustive
Sidon/`r_3`/`r_4` counts; full-parabola counts; `Λ_max(m,w)` monotonicity by exhaustive subset
enumeration over `μ_n`). All tables above are exact enumeration, not sampling.

---

## 5. External search prompt (for a human to hand to an external agent)

> **Target 1 — worst-case higher representation constants of Sidon sets.** Is the following known,
> and to whom is it attributed? *For `S` a `B_2[1]` (Sidon) set of size `k` in an abelian group, the
> maximum number of `m`-subsets with a common sum is at most `C(k,m−2)/C(m,2)`, and this is attained
> up to a factor 2 by Singer/Bose–Chowla perfect difference sets and by the full parabola
> `{(x,x²) : x ∈ 𝔽_q} ⊆ 𝔽_q²`.* Look for: Erdős–Freud on "`B_2` sets that are not `B_3`"; Erdős–Turán
> and Erdős' problem lists (the `erdosproblems.com` entries on Sidon sets and `B_h` sets); Cilleruelo,
> Ruzsa, Trujillo, Vinuesa on `B_h[g]` sets; Graham–Sloane; O'Bryant's dynamic survey *A complete
> annotated bibliography of work related to Sidon sequences*. **Specifically wanted:** any statement
> of the form "a Sidon set is automatically `B_3[g]` for `g` bounded independently of `|S|`" (which
> we believe is false) or any published counterexample predating ours.
>
> **Target 2 — `B_h[g]` constants of the Veronese / moment curve over a multiplicative subgroup.**
> Let `p` be prime, `n | p−1`, `μ_n ≤ 𝔽_p^×` the subgroup of order `n`, and
> `P_w = {(x, x², …, x^w) : x ∈ μ_n} ⊆ 𝔽_p^w`. Is there **any** literature bounding
> `max_z #{m-subsets of P_w summing to z}` — equivalently, the number of `m`-subsets of `μ_n` with
> prescribed first `w` power sums (or elementary symmetric functions) — for `w` growing linearly in
> `n`? Adjacent phrasings to search: *Vandermonde varieties over finite fields*; *fibres of the
> symmetric-function / Chow map restricted to a multiplicative subgroup*; *number of monic divisors of
> `X^n − 1` in a prescribed affine flat of coefficient space*; *sparse-polynomial / lacunary root
> counting over `𝔽_p` with roots constrained to a subgroup*; *Vandermonde varieties* (Vaccarino,
> Riener) intersected with subgroup grids. **Explicitly NOT wanted:** Weil/Deligne character-sum
> bounds (degree `Θ(n)`, known vacuous here), Guruswami–Sudan / Johnson-type list bounds (capped at
> `1−√ρ`), and energy/Cauchy–Schwarz bounds on `Σ_z r(z)²` (known to give only `n^{3/2}`).
>
> **Target 3 — coset weight distributions of split BCH codes, at INTERMEDIATE weight.** Equivalent
> face: bound the number of ternary balanced vectors of weight `2m` whose mod-`p` DFT vanishes on
> `w+1` consecutive frequencies, where the defining roots lie in the **base field** `𝔽_p` (split BCH,
> `n | p−1`), rate `→ 1`, designed distance `Θ(n)`. Search Charpin's coset-weight-distribution work
> (and Charpin–Helleseth–Zinoviev), Assmus–Mattson, Helleseth, and any literature on
> **non-primitive, base-field-rooted** BCH codes. The corpus has recorded `[NOT FOUND]` for the
> extension-field literature; the question is whether the **split** case has been treated separately.
> **Crucial qualifier learned this session (§3.3):** we need the coset distribution at an
> **intermediate** weight, strictly inside the covering radius, maximised over cosets — *not* coset
> leader weights, *not* the covering radius, *not* the sphere at radius `ρ`. Results of the form
> "which cosets achieve covering radius" are provably useless here (they live at our `w = 0`, where
> the count is the identity `C(n,k)`).
>
> **Target 4 — deep holes: DO NOT RE-SEARCH.** The Reed–Solomon deep-hole line (Cheng–Murray and the
> successors Wu–Hong, Li–Wan, Liao, Zhuang–Cheng–Li, Kaipa, Zhang–Wan–Kaipa; Guruswami–Vardy; Li–Wan
> distance distribution arXiv:1806.00152 and arXiv:2205.02277; Bonneau / Davydov–Marcugini–Pambianco
> MDS coset weight distributions; Cohen–Honkala–Litsyn–Lobstein *Covering Codes*) is **already swept
> four times** in this corpus (`cluster_count_Nt.md` Q1, `lit_sweep4` Q3, `lit_sweep12` §7,
> `rs-list-decoding-smooth-domains-notes.md` §2.4) and is on the standing dead-end list. §3.3 above
> adds the structural reason it can never apply. If an external agent is nonetheless pointed at it,
> the *only* useful question is the narrow one in Target 3: **does anyone bound the number of words
> at a weight strictly between the minimum distance and the covering radius, in a worst-case coset,
> for an evaluation set of large index in `𝔽_p^×`?**
