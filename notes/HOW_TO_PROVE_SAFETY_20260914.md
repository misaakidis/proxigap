# How to prove safety — for Crystalline, and for the prize

*2026-09-14, on `main`. Harness `experiments/ns1003ea_duality.py` (`PASS E1–E7`, 0.4 s). Written
analytically: every claim below is either a proof, a citation to a proved ledger row, or explicitly
marked as measured. Four new lemmas are proved in §3.4. One guess of mine is corrected in §3.5.*

The two questions are **not the same statement**, and conflating them is the first mistake to avoid.
Crystalline safety is already a theorem; the prize's safety half is not.

---

## 1. Crystalline — already proved; what is open is efficiency

| statement | status |
|---|---|
| **ℤ-safety(3)**: no pair-free `T` with `\|T\| ≥ 3` has `e_3(T) = 0` | **proved** (O026 §79) |
| **Binding in `3log₂h` digits** | **proved** (O026 §81(c)) |
| **(2D)** binding in *two* digits | census at `h ≤ 32`; the parametric route is refuted |
| **(NP)** the named-prime count | quantitative; it is the prize's `S2` row, not Crystalline's |

The `3log₂h`-digit theorem is the one that matters and its proof is two lines: the coefficients of
`e_3(T)` in the power basis are each a signed count of `3`-subsets, so `|e_3|_∞ ≤ \binom{m}{3}`;
hence a zero mod `2^K` with `2^K > \binom{m}{3}` **is** an exact zero; and the exact branch is empty
by ℤ-safety(3). One machine word per coefficient and the commitment is bound today.

**So there is no open security question in Crystalline.** `(2D)` buys the two-digit protocol and
nothing else. Saying otherwise overstates the gap.

### 1.1 What `(2D)` needs, symbolically

Over `𝔽_2[y]/(y^h−1)` with `h = 2^k`, put `w = y+1`; since the characteristic is 2,
`y^h−1 = (y+1)^h`, so the ring is the **local** ring `𝔽_2[w]/(w^h)` with a single filtration by
`w`-adic order. Newton in characteristic 2 gives

> `e_3(V) = σ_3(f) + f³ + f·e_2`, `f = e_1(V) = χ_V(y)`, `σ_3` the automorphism `y ↦ y³`,

and `(2D)` is `C ∉ \operatorname{im}Ψ` for `Ψ(d) = σ_3(d) + e_1d² + e_2d`. `SAFETY.md` §5's three
certificates — **augmentation** `ε` (the value at `w = 0`), **depth** (`\operatorname{im}Ψ ⊆ (w^ν)`),
**support** (fold-and-confine) — are the graded pieces of exactly that one filtration. That is the
shape a parametric `(2D)` should take: a `w`-adic order argument, level by level, on the wall-pair
orbit. It is the only sub-target of the 2026-09-11 plan still standing; the decimation induction is
`[X]` refuted (`L_{32}` has 656 members in 16 affine orbits, 11 of them new, and the orbit count
grows `4^{k−3}`).

---

## 2. The prize — two open inputs, and only one of them is a structure theorem

`THE_COMPLETE_CHAIN.md` isolates exactly two:

> **(K1)** `T ⊂ ℤ/2^m` fold-injective (no two elements antipodal) `⟹ e_j(T) ≠ 0` for every `j`.
>
> **(K2)** for the `h = n/2M` antipodal-pair representatives of `μ_{n/M} ⊂ 𝔽_p`, the relation
> lattice `L` satisfies `\#(L ∩ [−2,2]^h) ≤ ε^{-1}`.

The **attack half is unconditional** over `\barℚ` and needs only `(K2)`; the **safety half** needs
`(K1)`. They are different kinds of problem and want different methods: `(K2)` is a lattice-point
count, `(K1)` is a non-vanishing theorem.

---

## 3. `(K1)` — what a proof has to be

### 3.1 Five equivalent forms

1. `e_j(T) ≠ 0`.
2. **`v(e_j(T)) < ∞`** — a *ceiling* on the 2-adic valuation at the ramified prime.
3. `N_0 > N_h`, where `N_c = \#\{(A,B) : |A|=|B|=j,\ σA − σB ≡ c\}` and `h = 2^{m−1}` — **diagonal
   dominance of the subset-sum autocorrelation**.
4. `Φ_{2^m} ∤ A_j(x)`, `A_j(x) = Σ_{|S|=j}x^{σ(S)}` — cyclotomic non-divisibility, the
   Coven–Meyerowitz dictionary (`L.coven_meyerowitz_tiling`).
5. Every DFT minor of `ℤ/2^m` with fold-injective rows and interval-with-one-gap columns is nonzero
   — **Chebotarev's theorem moved to prime-power order**.

Form 2 is the one that says what kind of theorem is needed, and it is the reason this is hard.

### 3.2 The decisive asymmetry: lower bounds are abundant, upper bounds are scarce

The literature ledger's verdict on `L.aubry_langevin_stickelberger_p2` is unambiguous and is the
single most important fact for planning:

> every theorem in this family — Stickelberger, Gross–Koblitz at `p=2`, Ax–Katz, McEliece,
> Moreno–Moreno, Adolphson–Sperber — is a **lower** bound on the valuation, i.e. an obstruction.
> `(K1)` needs an **upper** bound, so this family cannot supply it.

There is no published upper-bound machinery for `v` of a sum of `2`-power roots of unity. It has to
come from the object's own symmetry. The repository contains **exactly three** engines that produce
one:

| | engine | reach |
|---|---|---|
| **(U1)** | **an odd count at the ultrametric minimum** — `M.parity_dichotomy`: `v = \min_i(h\,v_2(N_i)+i)` iff the number of minimisers is odd | general, proved, the master one |
| **(U2)** | the archimedean coefficient bound `|e_j|_∞ ≤ \binom{t}{j}` | gives the *digit count* once non-vanishing is known; cannot prove non-vanishing |
| **(U3)** | an exact law on a family (ground-state laws, the wall-pair theorem) | one family at a time |

The ledger says the same thing in its own words — *"every case ever proved is `μ = 1`; every open
case is `μ` even"* (`M.assignment_lemma`, kin to `M.parity_dichotomy`). **(U1) is the whole
inventory**, and (U3) is (U1) applied family by family.

### 3.3 Where (U1) breaks — and that *is* the corner

The corner is precisely *"every `N_i` with `i < h` is even"*, i.e. `e_j(V) ≡ 0` in `𝔽_2[y]/(y^h−1)`.
Below it, (U1) fires immediately: if some `N_i` is odd then `v = \min\{i : N_i \text{ odd}\}` and
non-vanishing is free. Above it the minimum moves past the octave and ties appear, and
`ns1003dz_conjugation.py` showed those ties are **forced, not accidental**: at the wall pair's
middle layer, complementation is an involution on the convolution terms whose unique fixed point is
the descent index `j'`, so the minimiser count is even unless `τ_{j'}` is minimal — and measurement
says it never is. **(U1) is systematically disabled exactly at the self-dual layer.** That is the
honest reason `(K1)` is hard, and it should be stated that way rather than as "no mechanism".

### 3.4 What this note adds: four general lemmas

All four are elementary, hold for **arbitrary** `T`, every layer and every section — no wall pair,
no fold-injectivity — and are verified in `ns1003ea_duality.py` (E1–E4, E6).

> **(DUAL)** `\overline{e_j(T)} = E·ζ^{−σ(T)}·e_{t−j}(T)`, `σ(T) = Σ_{c∈T}c`, `E = ∏_c ε_c`.
>
> *Proof.* `\overline{e_j(T)} = Σ_{|S|=j}ε_Sζ^{−σ(S)}`; substitute `S' = T∖S`, so `−σ(S) =
> σ(S') − σ(T)` and `ε_S = E·ε_{S'}`. ∎

> **(PAL)** `v(e_j(T)) = v(e_{t−j}(T))` — **the valuation profile of a record polynomial is a
> palindrome**, for free, under no hypothesis. (Conjugation preserves `v`; `E` and `ζ^{−σ}` are
> units.)

> **(CPG)** If `t` is even, then for every section `v(e_{t/2}(T)) ≡ σ(T) \pmod 2`.
>
> *Proof.* `j = t/2` is its own dual, so (DUAL) makes `e_{t/2}` self-conjugate of type
> `m = σ(T) + h[E=−1]`; apply the conjugation-parity rule of `ns1003dz` — `\bar x = ζ^{−m}x ⟹
> v(x) ≡ m \pmod 2`, because `K/K^+` is totally ramified of degree 2 at the prime over 2 — and note
> `h` is even. ∎

> **(TIE)** Splitting by the ramification, `e_{t/2} = β + ζα` with `α,β ∈ ℤ[ζ_h]`, the merge law
> `v(e_{t/2}) = 2\min(v_hα, v_hβ) + [v_hα = v_hβ]` has its bracket fire **iff `σ(T)` is odd**.
>
> *Proof.* The bracket fires iff `v` is odd; combine with (CPG). ∎

`ns1003dz` proved (CPG) only for the wall pair at its middle layer. It needs neither the wall pair
nor fold-injectivity.

**What these are worth, stated honestly: they do not bound `v`.** They are constraints of a fourth
kind, orthogonal to (U1)–(U3): they pin a parity and they remove the crystalline merge's only
ambiguity, turning it into a rule decided in advance by one combinatorial bit. That is real for any
descent argument — every such argument has to branch at the merge, and now it does not — but it is
not by itself an upper bound, and it does not close `(K1)`.

### 3.5 The free gate, its involution proof, and a correction

`e_j(T) = 0` forces `N_c = N_{c+h}` for every `c`. Swapping `(A,B) ↦ (B,A)` is an involution; on
`c = h` it is fixed-point free (`A = B` would need `h ≡ 0`), so `N_h` is **even**; on `c = 0` its
fixed points are the `\binom{t}{j}` diagonal pairs, so `N_0 ≡ \binom{t}{j} \pmod 2`. Hence

> **`\binom{t}{j}` odd `⟹ e_j(T) ≠ 0`** — free, no hypothesis on `T` at all.

This is the `r = 1` case of the banked Coven–Meyerowitz corollary (`ns1003aa_tiling_corollary.py`:
vanishing at `r` fold levels forces `2^r \mid \binom{t}{j}`), re-proved by the involution rather
than by cyclotomic divisibility.

`[X]` **I guessed its coverage vanishes with `t`. That is wrong.** Coverage is
`2^{\operatorname{popcount}(t)}/(t+1)` by Kummer, so it is governed by the *popcount*, not the size:
**total** on `t = 2^r − 1`, worth `1/t` on `t = 2^r`, and at the prize instance
`t = n − k − a^* = 2^{20} − 2^{19} − 8193 = 516095`, popcount `18`, it decides **50.8 %** of the
layers. Coverage is not the obstruction. The obstruction is *which* layers it misses — exactly those
with `\binom{t}{j}` highly even, which is the corner of §3.3.

### 3.6 Three candidate proof shapes, ranked

**(A) Extend the exact law (U3).** Current frontier: the wall-pair theorem closes `(K1)` on that
family at every conductor except `b = k−1`, `a ≥ 4`, and that stratum reduces to the single
inequality **(D)**. `(D)` is now the two-sided alternative `v_h(α) < v_h(T')` **or**
`v_h(β) ≤ v_h(T')`, each branch failing on its own. *Cost:* every family is separate work, and there
is no evidence of one formula covering all fold-injective sets. *This is the route with a live
frontier.*

**(B) Make (U1) fire inside the corner.** Find a level of the digit ladder where the minimiser count
is odd. Blocked structurally by §3.3's involution at the self-dual layer; it would need a level
whose involution has a fixed point that **is** minimal. `ns1003dz` measured that the wall pair's
does not, in every cell tested. *This is the route that is structurally obstructed, and knowing that
is worth more than trying it again.*

**(C) A new upper-bound engine.** The only structural candidate visible: `L.coleman_norm_operator`
confirms letter-for-letter that the fold identity `E_T(−Y²) = E_{\tilde T}(Y)E_{\tilde T}(−Y)` is
Coleman's norm operator for `\hat{𝔾}_m` at `p = 2` — with the recorded caveat that the norm is taken
in the evaluation variable, not the tower parameter, so Coleman's interpolation theorem does not
transfer as posed. An upper bound would have to come from a rigidity statement for norm-coherent
families up the tower. The ledger marks that question **open and newly askable**; nobody has tried
it. *This is the only route that would prove `(K1)` outright rather than family by family.*

---

## 4. `(K2)` — a count, not a structure theorem

`\#(L ∩ [−2,2]^h) ≤ ε^{-1}` with `h = 128`, `\det L = p ≈ 2^{254.857}`, budget `2^{68}`, expected
`5^{128}/p ≈ 2^{42.4}` — about `26` bits of headroom. The proved instance is §71/§72's certificate
`λ_1(L_{[0,83)}) > 14` in dimension `83` (18 899 s), giving `≥ 2^{126.967} > 2^{126.857}` distinct
certificates. Two shapes are available and both are ordinary work rather than new theory: certify
`λ_1` in higher dimension, or find a counting bound that does not go through `λ_1` at all
(a transference or a determinant/Minkowski-type estimate on the `[−2,2]^h` box). `(K2)` is **not**
where the conceptual difficulty is.

---

## 5. The one-paragraph answer

Crystalline needs nothing: its binding is a theorem in `3log₂h` digits, and `(2D)` is an efficiency
target whose only surviving parametric route is a `w`-adic order argument on the wall-pair orbit.
The prize needs `(K1)`, and `(K1)` is a **ceiling on a 2-adic valuation** — a direction in which the
entire classical literature is silent, because Stickelberger and its descendants all bound the wrong
way. The campaign's only general upper-bound engine is "an odd count at the ultrametric minimum",
and it is disabled at the self-dual layer by a forced involution. So a proof of `(K1)` must either
keep computing exact laws family by family (route A, live, frontier = `(D)`), or supply a genuinely
new upper-bound mechanism — for which the one unexplored structural lead is norm-coherence up the
Coleman tower (route C).

---

## Fence

§1's statuses are cited from O026 §79 and §81(c) and from `notes/CRYSTALLINE_SAFETY_PLAN_20260911.md`,
not re-proved here. §3.2's inventory is a reading of the ledger, and its completeness claim is a
claim about *this repository*, not about mathematics. (DUAL), (PAL), (CPG), (TIE) and the
`\binom{t}{j}` gate are proved above and verified in `ns1003ea_duality.py` at `h = 16, 32`,
`t ≤ 12`, on arbitrary and on fold-injective class sets. The coverage correction in §3.5 is
arithmetic. §3.6's ranking is a judgement, not a result. Nothing here proves `(K1)`, `(K2)`, `(D)`
or `(2D)`, and nothing here touches `δ^*`.

**The prize is not proved.**
