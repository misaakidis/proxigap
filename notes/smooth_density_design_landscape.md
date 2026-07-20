# Smooth / density: the definitions, and how deployed designs handle it

*2026-07-20. Connecting the Target-E density analysis to the real design landscape.
"See the definition of smooth/density; how do other designs handle this?" **The
short answer: deployed systems handle the density by *field choice* — a big field
(Goldilocks) keeps the domain sparse (`n≪√p`, provably safe); a small field
(BabyBear/KoalaBear) at production domains (`n=2^{21}`) sits in the *open annulus*
`√p≪n<p^{3/4}` where the sharp list bound is exactly what my Target-E work gives
(`R_3≤s^{18/5}`, past the wall) and where the corpus's audit finds unsafe floors;
M31 sidesteps `2`-power subgroups entirely via the circle group. And the deployed
"pure `2`-power domain" hygiene rule is *precisely* my `3∤s` cube-triple finding.***

## Definitions

- **Smooth domain** (680 Def 2.12): `ℒ = μ_{2^v} ⊂ 𝔽_p^×`, `|ℒ|=n=2^v` — an
  FFT/FRI-native evaluation set (a `2`-power multiplicative subgroup).
- **Density** (Target-E sense): `n^2/p`, equivalently the co-index `d=(p-1)/n`. The
  moment/list difficulty is governed by where `n` sits relative to `√p`:

| regime | `d=(p-1)/n` | list bound `R_3` | status |
|---|---|---|---|
| `n ≪ √p` (sparse) | `d ≫ √p` | Mansfield–Mudgal `s^{4-1/9}` | **proved** |
| `√p ≪ n < p^{3/4}` (annulus) | `p^{1/4}<d<√p` | `s^{11/3}` (mine) / `s^{18/5}` (record) | **past the wall; sharp open** |
| `n ≥ p^{3/4}` | `d ≤ p^{1/4}` | `(1+o(1))(D_3+N_3)` (B2_weak, triangle) | **proved** |
| `n ≈ √p` (critical) | `d ≈ √p` | the prize point | **open**, `O(1)`/`s^3` |

## Where the deployed fields land

| field | `p` | `2`-adicity | at `n=2^{21}`: `d=(p-1)/n` | regime |
|---|---|---|---|---|
| **KoalaBear** | `2^{31}-2^{24}+1` | 24 | `1016` (`>p^{1/4}=218`), `n≈2^{5.5}√p` | **open annulus** `√p≪n<p^{3/4}` |
| **BabyBear** | `2^{31}-2^{27}+1` | 27 | `≈1024`, `n≈2^{5.5}√p` | **open annulus** |
| **Goldilocks** | `2^{64}-2^{32}+1` | 32 | `2^{43}`, `n=2^{21}≪√p=2^{32}` | **sparse** (MM-safe) |
| **M31 / Mersenne31** | `2^{31}-1` | **1** | — no `2`-power subgroup | **circle group** (Circle STARK) |

So the design regime is decided by `√p` vs the domain:
- **Goldilocks (`64`-bit)**: `√p=2^{32}` is *above* the whole usable domain range
  (`≤2^{32}` by `2`-adicity), so every deployed domain is `n≪√p` — the **sparse,
  MM-proved** side. Cost: `64`-bit arithmetic (slower).
- **BabyBear/KoalaBear (`31`-bit)**: `√p=2^{15.5}` is *below* production domains
  (`2^{20}–2^{24}`), so they sit in the **open annulus** `√p≪n<p^{3/4}`. Cost: the
  sharp list bound is *not* proved by the safe (B2_weak) tools — this is exactly the
  regime the audit prices and where `audit_rsmca_unsafe.md` finds the **unsafe floor**
  (KoalaBear `n=2^{21}`, list budget fails at `m=1116047`, `w=67471`).

## How each design "handles" the density

1. **Big field (Goldilocks).** `√p` exceeds the domain, so stay sparse (`n≪√p`),
   MM-proved. The `64`-bit field *is* the density handling — it buys `√p ≥ n`.
2. **Extension fields (Fenzi–Sanso 2025/2197).** For a small base field, work in a
   degree-`k` extension: the effective field is `p^k`, raising `√{p^k}` above the
   domain and moving toward the safe side (their small-field extension lists cut
   `~10` soundness bits — the extension buys density room).
3. **Circle group (M31 Circle STARK).** `p=2^{31}-1` has `2`-adicity `1` — *no* large
   `2`-power subgroup, so it uses the **circle** `x^2+y^2=1` group as the smooth
   domain. This sidesteps the `2`-power-subgroup density problem by changing the
   group; its list/soundness analysis is a separate (circle) computation.
4. **Rate / staying in Johnson.** Deployed soundness lives in the Johnson band
   (`δ<1−√ρ`), proved unconditionally, *regardless* of the density regime. The prize
   is about pushing *past* Johnson toward capacity — which is where the annulus/critical
   density matters and the query count could drop.
5. **Pure `2`-power domains (the hygiene rule) = my `3∤s` finding.** The corpus's
   deployed rule "pure `2`-power domains; mixed radix has provably larger list floors"
   (`ethereum_fri_pcs.md §6.4`) is *exactly* the Target-E mechanism: a mixed-radix
   domain `s=2^a3^b…` has `3∣s`, which admits the **char-0 cube-triple** collisions
   (`{c,cω,cω^2}`, `ω` a cube root), giving `max N=Θ(s)` — a genuine, unavoidable
   list-floor. A pure `2`-power domain has `3∤s`, no cube-triples, hence the smaller
   floor. **The math insight and the design rule are one statement.**

## The bridge to Target E

The reason BabyBear/KoalaBear at production domains are the interesting case is that
they live in the **open annulus**, and that is exactly the range my Target-E work
addresses: the collision-conic + Corvaja–Zannier bound `R_3 ≤ s^{11/3}` (and the
parallel track's record `R_3 = 6s^3 + O(s^{18/5})`) is the **first list bound past
the wall at `√p≪n<p^{3/4}`** — precisely where deployed `31`-bit systems push their
domains and where B2_weak/MM both fail. Proving the sharp `O(1)` (`R_3≍s^3`) would
turn those AMBER/unsafe rows GREEN and let `31`-bit STARKs push domains/rate further
at the same `2^{-128}` — the prize's practical payoff. The critical density `n≈√p`
(the hardest point, `d≈√p`) is the endpoint; deployed systems currently keep `d`
larger (annulus) or use a big field (`d≤p^{1/4}`, safe) rather than sit exactly at
it.

## One-line answer

> **Deployed designs handle the smooth-domain density by keeping the domain out of
> the critical band — Goldilocks via a `64`-bit field (domain `≪√p`), M31 via the
> circle group (no `2`-power subgroup), small fields via extensions — and by using
> *pure* `2`-power domains (which, by the cube-triple mechanism, have the smallest
> list floor). The one place they can't fully escape — `31`-bit fields at production
> domains `2^{21}` — is the open annulus, exactly where Target E's `s^{11/3}/s^{18/5}`
> bound is the state of the art and the sharp bound is the prize.**

## Pointers

`ethereum_fri_pcs.md` (deployed scope, the excess dictionary), `audit_rsmca_unsafe.md`
(KoalaBear/M31 floors at `n=2^{21}`), `targetE_corvaja_zannier.md` /
`targetE_irreducible_core.md` (the annulus/critical bounds),
`targetE_O1_meaning.md` (the `2`-power = no-cube-triple gem). Fields: BabyBear,
KoalaBear, Goldilocks, Mersenne-31 / Circle STARK.
