# (V) via the fold: critical density reduces to the PROVED sparse regime, obstruction = arity growth

*2026-07-20. Combining the session's exact results toward (V)/monodromy, per the intuition.
**Synthesis: the fold `a↦a²` HALVES the density `ρ=s/√p` (at fixed `p`, `μ_s→μ_{s/2}`), and the
density triangulation shows the excess is an increasing function of `ρ` — so folding a FIXED
prime moves it from the critical/open point `ρ=1` toward the sparse regime `ρ→0`, where
Mansfield–Mudgal PROVES the bound (and the diagonal dominates, `R_3~6s³`). The exact relative-norm
identity `α↦N(α)` is the per-rung map. So (V) at critical density `⟸` [sparse (V), PROVED] +
[loss-free fold]. The SOLE obstruction is the arity growth `6→18→…` in the relative norm — which
is exactly the fold descent's per-rung `δ_N`, now seen as an explicit, exact map. The whole open
core = controlling arity growth in ONE exact isogeny-norm map. This is the sharpest actionable
reformulation the program has, and it points squarely at the monodromy: arity growth = rank growth
of the `[2]`-pushforward.** Scratch verified: fold halves `ρ`, excess drops (`p=12289`: `s=64`
excess `4608`, `s=32` excess `0`).*

## The three facts that combine

1. **Fold halves density** [VERIFIED]. At fixed `p`, `a↦a²` sends `μ_s→μ_{s/2}`, so
   `ρ=s/√p ↦ ρ/2`. After `k` folds `ρ→ρ/2^k`.
2. **Excess is an increasing function of `ρ`** [MEASURED, density triangulation]. `max_p excess`
   collapses onto `ρ=s/√p` alone (not `d`, not arithmetic invariants), growing with `ρ`. So
   **folding reduces the excess.** Verified per-prime: `p=12289` has excess `4608` at `s=64`
   (`ρ=0.58`) but excess `0` at `s=32` (`ρ=0.29`).
3. **Sparse regime is PROVED** [CITED]. For `ρ→0` (`s≪√p`), Mansfield–Mudgal give
   `R_3≤s^{4−1/9}`, and the annealed `N_3~s^6/p²` is `≪ D_3~6s³` (since `s<p^{2/3}`), so
   `R_3~6s³` — the diagonal, `≍`-bound holds. (Also `B2_weak` proved for `d≤p^{1/4}`.)

## The chain

> **critical `(ρ=1`, OPEN`)` `—fold→` `—fold→ …` `—fold→` sparse `(ρ→0`, PROVED`)`.**

The fold connects the open critical point to the proved sparse regime by *reducing density*. If
each rung is loss-free, `ρ=1` inherits the sparse bound. The **exact per-rung map is the relative
norm** (`targetE_relative_norm_exact.md`): `excess(s,p) = #{α : N(α)≡0 mod 𝔭}`,
`N(α)=α_0²−ηα_1²` a level-`s/2` signed sum. So the fold recursion is not a heuristic — it is the
exact map `α↦N(α)`, the norm along the `[2]`-isogeny `μ_s→μ_{s/2}`.

## The sole obstruction: arity growth = `[2]`-pushforward rank growth

The per-rung map `α↦N(α)` is EXACT but **increases arity**: `α` (6 terms) `↦` `N(α)` (`≤18`
terms), because `N(α)=α_0²−ηα_1²` squares the `κ+κ` parts. So level-`s` excess (arity 6) maps to
a level-`s/2` vanishing of arity 18 — a *higher* moment at the smaller level, not the same object.
**This arity growth is the fold descent's per-rung `δ_N`** (`fold_moment_recursion.md`), now
pinned as an explicit, exact phenomenon rather than an aggregate slack:

- measured per-rung slack `≤1.13` (empirically the excess does NOT blow up — arity growth is
  *tame*), giving tower loss `n^{0.176}` (poly, inside (V)'s slack);
- but *analytically* the arity growth means the recursion is not a clean same-arity contraction,
  which is why it was never proved loss-free.

**Monodromy reading.** `a↦a²` is the `[2]`-isogeny; `N(α)` is the norm along it; arity growth =
**rank growth of the `[2]`-pushforward `[2]_*𝓕`**. So "loss-free fold" = "the `[2]`-pushforward
of the twist sheaves preserves big monodromy" — a Katz-style isogeny-descent of Layer 2. This is
exactly the (V)/monodromy statement the fold is the shadow of, and the arity/rank growth is the
one thing to control.

## The reformulation of the open core (sharpest yet)

> **(V) at critical density `⟸` [sparse (V), PROVED (MM)] + [the relative-norm fold `α↦N(α)` is
> loss-free, i.e. the arity growth `6→18→…` is tame per rung].**

Equivalently, in monodromy terms: **the `[2]`-pushforward of the twist family preserves the
Layer-2 mixing down the tower.** The excess at critical density is bounded iff this isogeny-descent
is loss-free — and it is MEASURED loss-free (slack `≤1.13`, `n^{0.176}` tower loss), never proved.

## Honest status

- **Genuinely new synthesis:** the fold *reduces density*, connecting the open critical point to
  the proved sparse regime — so the prize is NOT "prove a bound from nothing," it is "propagate the
  proved sparse bound up the fold tower without loss." That reframes the difficulty precisely.
- **The obstruction is one thing, exactly identified:** arity growth in the relative-norm map =
  `[2]`-pushforward rank growth = the per-rung `δ_N`. Measured tame; analytically open.
- **Does not close it:** the arity growth is real, and controlling it rigorously is the same
  content as bounding `δ_N` / the Layer-2 mixing — the open core. But it is now the *cleanest,
  most structural* statement: **one exact isogeny-norm map, one property (loss-free), measured
  true.**
- **The lever the intuition pointed to** (plain-code exact formulas: `R_2`, the antipodal
  split/relative norm, the density collapse) is exactly what powers this synthesis. It reaches the
  sharpest reformulation but not past the arity-growth wall.

## Status

| item | status |
|---|---|
| fold halves `ρ=s/√p`; excess `=f(ρ)` increasing ⟹ fold reduces excess | **[VERIFIED / MEASURED]** |
| sparse regime `R_3~6s³` proved (MM + diagonal dominance) | **[CITED]** |
| critical `⟸` fold-tower `⟸` sparse, per-rung `=` exact relative norm `α↦N(α)` | **[DERIV]** — unifies fold+norm+density |
| sole obstruction `=` arity growth `6→18→…` `=` `[2]`-pushforward rank growth `=` `δ_N` | **[DERIV]** — the monodromy target |
| the fold is loss-free (arity growth tame) | **[MEASURED]** slack `≤1.13`, `n^{0.176}`; **[OPEN]** as theorem |
| (V) at critical density | **[OPEN]** `⟺` loss-free `[2]`-isogeny descent of Layer-2 mixing |
