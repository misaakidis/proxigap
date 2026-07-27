# Vanishing-sums sweep: the level-1 object **is the additive energy**, `k = 4` is the *worst* case in the literature, and Weil is vacuous by a factor of 2

*2026-07-27. Two sweeps. They confirm the `ℂ`-side reading exactly, correct my empirical framing twice,
and — the thing I had missed — identify the level-1 object as a named, heavily studied quantity. They
also reverse my recommendation: `k = 4` is **not** the easier problem.*

---

## 1. `[THE IDENTIFICATION I MISSED]` Level 1 **is** the additive energy

Since `−1 ∈ G`, writing `y = −x₄`:

```text
      #{ x₁+x₂+x₃ = x₄ : x_i ∈ G }  =  #{4-term vanishing sums in G}  =  E(G)   —  EXACTLY.
```

So the level-1 condition `p₂ ∈ μ_{n/2}` is, on the nose, the **additive energy of a multiplicative
subgroup** — one of the most studied quantities in the area. I had been treating it as a bespoke
object.

- degenerate part `= 3n² − 2n` (inclusion–exclusion over the three pairings) — matches my measured
  `3d(d−1)` exactly; both are right, `3d(d−1) = 3d² − 3d` for the *ordered* count I used.
- random heuristic `n⁴/p ∈ (n²/4, n²]` since `n² < p < 4n²`.
- **so degenerate and "random extra" are the same order** — this is intrinsically a constant-factor
  regime, not an asymptotic one, and no bound in the literature separates them.

| | value |
|---|---|
| truth | `≍ n²` |
| trivial upper bound | `n³` |
| **best known** | **`E(G) ≪ |G|^{49/20}log^{1/5}|G|`** — Murphy–Rudnev–Shkredov–Shteinikov, arXiv:1712.00410 Thm 3, valid `|Γ| ⩽ √p` |
| previous | `E(G) ≪ |G|^{5/2}` — Heath-Brown–Konyagin, Q. J. Math. **51** (2000) 221–235, Lemma 3, valid `|G| < p^{2/3}` |

> **The gap between `n^{49/20}` and the truth `n²` is `n^{0.45}`, and nobody has closed it.**

---

## 2. `[REVERSES MY RECOMMENDATION]` `k = 4` is the **worst** case

**Konyagin (2002)**, quoted as Thm 6 of Shkredov arXiv:1311.5726 — hypothesis **exactly `|Γ| < √p`**,
i.e. exactly our window:

```text
      T_d(Γ) = #{a₁+…+a_d = a′₁+…+a′_d}  ≪_d  |Γ|^{2d−2+2^{1−d}} .
```

With `−1 ∈ G` this counts `2d`-term vanishing sums, and the random truth is `|Γ|^{2d−2}`:

| terms `2d` | Konyagin bound | truth | **gap** |
|---|---|---|---|
| **4** | `n^{5/2}` | `n²` | **`n^{1/2}`** ← worst |
| 6 | `n^{17/4}` | `n⁴` | `n^{1/4}` |
| 8 | `n^{49/8}` | `n⁶` | `n^{1/8}` |
| `2d` | `n^{2d−2+2^{1−d}}` | `n^{2d−2}` | `n^{2^{1−d}}` |

> ### The error shrinks **geometrically in `d`**, and `k = 4` is the single worst case.
> I recommended level 1 as "a strictly smaller problem than Conj:SA". **That is wrong in exponent
> terms** — at `k = 6` the literature is already within `n^{1/4}`, at `k = 4` only within `n^{1/2}`.
> Level 1 is cheaper to *compute*, not closer to *proof*.

---

## 3. `[CONFIRMS MY POINTWISE CEILING, INDEPENDENTLY]` Weil is vacuous by a factor `< 2`

`M(Γ) := max_{ξ≠0}|Σ_{x∈Γ}e_p(ξx)| ⩽ √p`, **independent of `|Γ|`** (each of the `(p−1)/|Γ|` Gauss sums
has modulus `√p`). Stated explicitly by Kowalski ("Exponential sums over small subgroups, revisited"
§1) and Shkredov (arXiv:1311.5726, Lemma 7). Under `n² < p` we have `√p > n`, so the bound is **worse
than trivial** — and since `p < 4n²`, `√p < 2n`: **vacuous by less than a factor of 2.** Feeding it
into the circle method,

```text
      E(G) = n⁴/p + (1/p)Σ_{t≠0}|S(t)|⁴  ⩽  n⁴/p + M(Γ)²n  ⩽  n⁴/p + pn  ≍  n³  =  the trivial bound.
```

This is **exactly the pointwise ceiling I derived for the sixth moment** in
`THE_LARGE_VALUES_REFORMULATION.md` §3b, arrived at independently and now confirmed as the recognised
defining difficulty of this regime. It is why Stepanov's method is used instead of Weil throughout.

Best bounds that *do* bite at `n ≈ √p`: Shkredov arXiv:1311.5726 Thm 1 gives
`M(Γ) ≪ |Γ|^{1/2}p^{1/6}log^{1/6}|Γ| ≈ n·p^{−1/12}`; HBK Thm 1 gives `≈ n·p^{−1/16}`. Both save only a
tiny power.

---

## 4. `[CONFIRMED]` The `ℂ` side, and `[NO]` the `F_p` side

**My reading of Mann is correct**, confirmed verbatim. Mann, *On linear relations between roots of
unity*, Mathematika **12** (1965) 107–117: non-degenerate `a₁ζ₁+…+a_nζ_n = 1` forces `ζ_i^d = 1` with
`d = ∏_{p ⩽ n+1} p`. Homogeneous `k = 4` ⟹ `d | 6` ⟹ for `2^v`-th roots the ratios are `±1` ⟹
degenerate. **Conway–Jones** (Acta Arith. **30** (1976) 229–240) gives the same via squarefreeness of
the common order. **Lam–Leung** (J. Algebra **224** (2000) 91–109) confirms the parity statement
`W(2^v) = 2ℕ`, and in fact gives the result directly: **every vanishing sum of `2^v`-th roots of unity
is a disjoint union of pairs `{ζ,−ζ}`**, the only minimal sum being `1 + (−1) = 0`. One does not even
need Mann for `2^v`.

**And there is no `F_p` analogue — the authors say so in print.** Lam–Leung, *On vanishing sums of
`m`-th roots of unity in finite fields*, arXiv:math/9605216, Finite Fields Appl. **2** (1996):

> *"…we are left with **no viable conjecture on the structure of the weight set `W_p(m)`** in
> characteristic `p`."* and *"the problem of determining the minimal vanishing sums is difficult (both
> in characteristic 0 and in characteristic `p`)."*

Their positive results (Thm 1.3) start only at weight `> (p−1)/|G| ≈ 2√p` — **silent at weight 4**.
Their Thm 2.6 classification needs `Φ_m` irreducible mod `p`; in our setting `2^v | p−1` so `Φ_{2^v}`
splits **completely** — the opposite extreme, maximally inapplicable.

**Dvornicich–Zannier** (*Sums of roots of unity vanishing modulo a prime*, Arch. Math. **79** (2002)
104–108) is the nearest mod-`p` Conway–Jones and **does not reach us**: it works modulo the *rational*
prime `ℓ` in `ℤ[μ]/(ℓ)`, not modulo a prime *ideal*, i.e. not in the residue field. Kedlaya–Kolpakov–
Poonen–Rubinstein (arXiv:2011.14232 §6) say so explicitly. The residue-field version is **false** —
counterexample `1 + ζ + ζ¹⁰ − ζ²⁶ ≡ 0 (mod P)` at `p = 17921`, common order `64`, not squarefree.

**Unit equations transfer not at all.** Evertse–Schlickewei–Schmidt (Annals **155** (2002) 807–836)
needs `Γ` of **finite rank** in characteristic 0; a subgroup of `F_p^*` is torsion, rank `0`, so the
theorem would give an absolute bound on solutions of `x₁+x₂+x₃=x₄` over any `G` — false already for
`G = F_p^*`. Positive-characteristic versions (Voloch 1998; Koymans–Pagano arXiv:1610.08377;
Derksen–Masser PLMS **104** (2012)) all carry exceptional hypotheses that **fire automatically** over
`F_p`.

---

## 5. `[NO PAUCITY THEOREM EXISTS]` and the threshold is open

**Alon–Bourgain**, *Additive patterns in multiplicative subgroups*, GAFA **24** (2014) 721–739 — the
one paper running our exact argument (Conway–Jones ⟹ nonzero cyclotomic norm ⟹ finite bad-prime set
⟹ a subgroup with no additive relations). Verbatim from their concluding remarks:

> *"A natural heuristic argument suggests that the right threshold may be `d = Θ(q^{1/2})`…"* and
> *"…it may be that the tight threshold … is `q^{2/3+o(1)}` and not `q^{1/2+o(1)}`."*

Their Theorem 1.1 produces sum-free subgroups of size `Ω(p^{1/3})`; their method needs `p ≫ |G|³`
(Linnik) and **structurally cannot reach `p ≍ |G|²`, which is our window**.

**Konyagin–Shparlinski–Vyugin** (arXiv:2005.05315) §6 proves `ε₀ ⩽ 1/2`: above `|G| = p^{1/2}` a
pigeonhole forces `≥ p^{2ε₀−1+o(1)} → ∞` solutions, so a bounded-solution Mann theorem is **provably
false just above our range** and can hold at best up to exactly `|G| = p^{1/2}`. ~~**That is the one
genuine `√p` threshold in the literature, and our window sits on the wall.**~~

`[RETRACTED — see notes/ksv_read_in_full.md, read from the PDF]` **Both halves of that sentence are
wrong.** KSV's Conjecture 1.3 is a *Möbius* equation `(α₁,₁u − α₁,₂)/(α₂,₁u − α₂,₂) = v` in **two**
subgroup variables — clearing denominators gives a *weighted* relation in `u, v, uv, 1`, not our
unweighted 4-term sum in three free variables. And running their §6 pigeonhole on *our* equation gives
`≳ t⁴/p ≈ t²` at `t ≍ √p`, which is exactly what we measure: we already sit **at** the pigeonhole floor,
so "boundedly many solutions" was never a possible property of our equation at any size and there is no
wall to violate. What survives is the coincidence itself — at `|G| ≍ √p` the pigeonhole floor `t⁴/p` and
the degenerate count `3t²` are the same order, which is the precise sense in which our regime is
constant-factor rather than asymptotic. **What KSV *does* give us is Theorem 1.2: Corvaja–Zannier
`t^{2/3}` for systems of `h` equations at cost `h^{2/3}`, with explicit constants, valid for
`½p^{3/4}h^{−1/4} ⩾ t ⩾ max{h², c₀}` — which contains our `t ≍ √p`.**

---

## 6. Two corrections to my own empirics, from the sweeps

1. **No threshold in `m`.** Already retracted in
   `vanishing_sums_mann_survives_below_the_critical_size.md` §3: the failure set is the explicit finite
   set of primes dividing `N(1+ζ^a+ζ^b−ζ^c)`, verified against brute force at `m = 16, 32, 64, 128`.
2. **`k = 4` is not the easier problem** (§2 above) — it is the worst case in Konyagin's ladder.

---

## 7. Status

| item | tag |
|---|---|
| **level-1 object `= E(G)`, the additive energy — a named, studied quantity** | **[LIT — I had missed this]** |
| best known `E(G) ≪ |G|^{49/20}log^{1/5}|G|` (MRSS, valid `|Γ| ⩽ √p`); truth `≍ n²`; **gap `n^{0.45}`** | **[LIT]** |
| Konyagin: `T_d ≪ |Γ|^{2d−2+2^{1−d}}` for `|Γ| < √p` — **`k=4` worst, error geometric in `d`** | **[LIT]** |
| ⟹ **level 1 is cheaper to compute, not closer to proof — my recommendation reversed** | **[CORRECTION]** |
| `M(Γ) ⩽ √p` is vacuous at `n² < p` **by a factor `< 2`** ⟹ Weil gives exactly the trivial bound | **[LIT — confirms my §3b independently]** |
| Mann/Conway–Jones/Lam–Leung reading **confirmed verbatim**; for `2^v`, all sums are `{ζ,−ζ}` pairs | **[LIT]** |
| **Lam–Leung 1996 state in print that no structure theorem exists in char `p`** | **[LIT — the authoritative no]** |
| Dvornicich–Zannier is mod the *rational* prime, not the residue field — **does not reach us** | **[LIT]** |
| unit equations (ESS, Voloch, Koymans–Pagano, Derksen–Masser) **transfer not at all** — rank 0 | **[LIT]** |
| **no paucity theorem exists**; Alon–Bourgain need `p ≫ |G|³`; threshold open, maybe `q^{2/3}` | **[LIT]** |
| ~~**KSV prove `ε₀ ⩽ 1/2`** — bounded-solution Mann is false above `p^{1/2}`; we sit on the wall~~ | **[RETRACTED — §5]** |
| KSV Conj. 1.3 is a **Möbius equation in 2 variables**, not our 4-term sum; the wall does not apply | **[LIT — `ksv_read_in_full.md`]** |
| **KSV Thm 1.2 = Corvaja–Zannier `t^{2/3}` for systems, `h^{2/3}` cost, explicit constants, valid at `√p`** | **[LIT — the usable lever]** |
| read in full: **Alon–Bourgain GAFA 24 (2014) 721–739** → `alon_bourgain_read_in_full.md`; **KSV arXiv:2005.05315** → `ksv_read_in_full.md` | **[DONE]** |
