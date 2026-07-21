# Correction 19: the "modest milestone" is not modest — but it is the right filter

*2026-07-21. Stress-test of the milestone proposed one turn earlier in `window_both_ends.md` §3
("beat Johnson unconditionally by any margin"). **It is not a modest exercise — it would be the
first unconditional improvement on Johnson for any specific Reed–Solomon evaluation set.** Its
value is as a *filter* for candidate mechanisms, not as an achievable near-term win. Also records
the block structure across the window, which is sharp and useful.*

---

## 1. Calibrating the milestone against the state of the art

| result | reaches | but |
|---|---|---|
| Folded RS / Parvaresh–Vardy (Guruswami–Rudra) | capacity | a **different code** — the PV relation `f_i = f^{h^i}` is adjoined structure RS lacks |
| Generic / random RS (Brakensiek–Gopi–Makam; Guo–Zhang; Alrabiah–Guruswami–Li) | capacity w.h.p. | **not a specific evaluation set** — wrong quantifier, and our object is provably in the excluded bad locus |
| **Any specific RS evaluation set, unconditionally past Johnson** | — | **NOT KNOWN** |

> **Beating Johnson for `μ_n` unconditionally would be the first such result for any specific RS
> evaluation set.** My framing of it as "far more modest than the residue" was true only in the
> relative sense — it is more modest than (R★) and still a major open problem.

The reason is the one already proved here: **GV = Johnson**, so distance-only arguments cap
exactly at `√ρ − ρ`. Beating it *requires* consuming the arithmetic of the evaluation set — the
same requirement as the residue, just less of it.

## 2. What the milestone is still good for

Not as a target to attempt directly, but as a **cheap, decisive filter**:

> Any candidate mechanism should be tested at `γ` just below `√ρ − ρ` first. If it cannot beat
> Johnson in the **easiest** part of the open window — where `B = 4` and monotonicity is maximally
> favourable — it will not reach `γ ≈ 0.032`, where `B = 16`.

That is worth more than it sounds: it converts "does this idea work?" from an open-ended
investigation into a bounded check at the most favourable parameters available.

## 3. The block structure across the window — sharp and worth having

`B = n/d₀` with `d₀` the least power of two exceeding `w = γn`, so `B` is a *step function* of `γ`:

| `γ` | `B` | status |
|---|---|---|
| `> 1/4` | **2** | proved (above Johnson at `ρ=1/2`) |
| `0.2071` (Johnson, `ρ=1/2`) | **4** | the frontier |
| `(0.125, 0.207)` | **4** | **the milestone strip — unconditionally open** |
| `0.125` | **4** | corpus wrongly believed proved |
| `0.0323` (residue) | **16** | the hard end |

Two observations:

- **The milestone strip is entirely `B = 4`.** So it is a *four-fold* sumset representation
  question — the smallest non-trivial case in the open region, and the natural first target for
  any block-product argument.
- **`B = 2` sits entirely above Johnson**, i.e. in already-proved territory. The two-block case
  (which would be a single intersection `max_z |Y_0 ∩ (z − D_g Y_0)|`, very concrete) is therefore
  *not* available as a stepping stone — it is already covered and tells us nothing new. This kills
  the "start with `B = 2`" suggestion I made in `block_product_encoding.md` §5, for the second
  time and now for a different reason.

## 4. Net

- **[Correction 19]** the milestone is *not* modest: no unconditional improvement on Johnson is
  known for **any** specific RS evaluation set. It is more modest than (R★) and still major.
- Its real value is as a **filter** — test candidates at `γ` just below `√ρ − ρ`, the most
  favourable point in the open window.
- **The milestone strip is `B = 4`**; the smallest open case is a four-fold sumset question.
- **`B = 2` is above Johnson**, so the concrete two-set intersection is in proved territory and is
  not a usable stepping stone.
