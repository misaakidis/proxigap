# The films on the universe prime — p* = 3·2^408 + 1

**Status: instrumentation.** Fifth in the suite (heatmap → tomographer → sky → fall → here).
The first four instruments run on the 31- and 64-bit STARK fields; this one repeats the sky
measurements on the banked **universe prime** F(408), ROUTES §R131's least prime with
`v_2(p-1) = 408`, and adds the other reading of the same tower: the **ascent**. Descriptive
only; `corpus/` and `ROUTES.md` untouched, banked results cited descriptively.

## The field

`p* = 3 * 2^408 + 1`, **410 bits**, `log2 p* = 409.585`, two-adicity **408** — headroom for a
tower far deeper than anything the machine-word fields allow. Far beyond 64 bits, so this
instrument is pure-Python bigint arithmetic (standard library only, like the rest of the
suite; the PNG/SVG writers carry over unchanged).

* **Primality: proved, not sampled.** `p*` is a Proth number (`k * 2^m + 1` with `k = 3`
  odd and `3 < 2^408`), so Proth's theorem applies: `p*` is prime **iff** some `a` has
  `a^((p*-1)/2) = -1 (mod p*)`. The instrument finds **a = 11**, which is a deterministic
  primality certificate. As an independent cross-check it also runs Miller–Rabin over the
  first 20 primes as bases (passes). Both take milliseconds.
* **Generator.** `p* - 1 = 3 * 2^408`, so `g` generates `F_p*^x` iff `g^((p*-1)/2) != 1` and
  `g^((p*-1)/3) != 1`. The least such candidate is **g = 11** (2, 3, 5, 6, 7, 10 fail), and
  `omega = g^((p*-1)/n)` is the domain's root of unity (checked: `omega^n = 1`,
  `omega^(n/2) != 1`).

## Parameters chosen, and why

**`n = 2^16` — 16 fold rounds, 17 frames.** The brief asked for `2^14` with `2^16` if the
NTT completed in minutes: measured, one forward NTT at `2^16` over 410-bit ints takes
**0.57 s**, and the entire instrument — primality, generator, two codewords, both towers,
every layer's spectrum and Haar ladder, all metrics and all three figures — runs in **5.7 s**
(2.4 s at `2^14`). So `2^16` was taken without hesitation; it also makes the run directly
comparable to the BabyBear/Goldilocks films, which use the same domain size. Rate `1/8`, one
honest codeword (random polynomial of degree `< n/8`, evaluated by NTT) and one melt (uniform
random vector). The tower is the **plain corpus fold** `c(y) + c(y + m/2)` throughout — the
one along which the Haar ladder shifts bit-exactly (the fall-film finding), so no FRI
challenges are involved and the frame relation is an identity.

Because the plain fold runs all the way down, the tower has 17 frames, `m = 2^16 … 2^0`: the
last frame is literally **one cell**.

## Reproduce

```bash
cd experiments
python3 stark_cmb_pstar.py         # n = 2^16 (default);  "python3 stark_cmb_pstar.py 14" for 2^14
```

Pure standard library, no Rust involved. Outputs: `stark_cmb_pstar_metrics.csv`,
`stark_cmb_pstar_haar.csv`, and the three figures below. (Field values are not dumped: at
410 bits per cell a leaf-field CSV would be tens of megabytes, and every number in the note
is reproducible from the script in seconds.)

## Images

* `experiments/stark_cmb_pstar_fall_film.png` / `.svg` — **THE FALL**: 17 frames toward the
  singularity, crystal above and melt below; each frame is the disk built from the remaining
  tower, losing one annulus per step.
* `experiments/stark_cmb_pstar_ascent_film.png` / `.svg` — **THE ASCENT**: the same frames
  read from the singularity upward, gaining an annulus per step.
* `experiments/stark_cmb_pstar_waterfall.png` / `.svg` — per-frame angular power against
  depth, crystal and melt.

## The headline question: does the phenomenology persist at the cosmological prime?

**Yes — every feature, unchanged.** Measured at `p*`, `n = 2^16`, rate `1/8`:

| | crystal | melt |
|---|---|---|
| extinct multipoles per frame | **3, at frames 0–13** (then 2, 1, 0 as the sky runs out of scales) | **0, at every frame** |
| lit multipoles per frame | 13, 12, 11, …, 1, 0 — exactly one lost per step | 16, 15, …, 1, 0 |
| band edge | 8192 → 4096 → … → 1, halving exactly | `= m` at every frame (fully lit) |
| dT/T at frame 0 | 0.8970 | 0.8983 |
| dT/T at the end | **0 from frame 13 onward** | 0 only at `m = 1` |

So the three-dark-multipole signature (`3 = log2(1/rate)`) holds at every frame that has
three scales to hold it, the extinctions are exact zeros (not small numbers), the band edge
halves exactly, and the melt is lit everywhere. The sky is thermal in both cases at frame 0
(`dT/T ≈ 0.90`, per-cell power at the `1/12` level), exactly as on BabyBear and Goldilocks.
**Field-independence confirmed**: a 410-bit prime with two-adicity 408 gives the same picture
as a 31-bit prime with two-adicity 27.

**One sharpening the deeper tower makes visible.** Because the plain fold runs to a single
cell, the *last* frame is a uniform disk for **both** codewords — at `m = 1` every
configuration is a number, which is R138 item 1 being universal rather than crystalline. The
crystal's distinction is that it gets there **early**: its sky becomes exactly constant
(`dT/T = 0`, every shell one value) at frame **13 = log2(n) - 3**, three frames before the
schedule forces it, and `3 = log2(1/rate)` again. On the filmstrip this is unmistakable —
every crystal frame has a smooth concentric core (the already-constant inner layers appear
in *every* frame, since frame `k` contains layers `k` and below), while the melt's core stays
sectored down to the final cell. The melt reaches uniformity only by running out of cells.

**The horizon ledger is astronomically larger, exactly by the field's width.** The cells
behind the observer at depth `k` are `n - m_k` as before, but each is now
`log2 p* = 409.585` bits: by the bottom, **65 535 cells = 2.684 × 10^7 bits ≈ 26.8 Mbit**
erased, against 2.03 Mbit for the same fall on BabyBear — a factor 13.25, which is exactly
`409.585 / 30.906`, the ratio of the fields' widths. The ledger scales with the field and
not with the geometry; the geometry (one layer per step, `n - m` cells behind) is identical.

**The multiplier-3 look (one paragraph, as asked).** `p* - 1 = 3 · 2^408` has an odd part,
so one could ask whether frequencies divisible by 3 behave specially. Measured on the leaf
spectrum: the crystal's zero fraction is **0.874989** on `{r : 3 | r}` against **0.875006**
on the rest (both are `7/8`, the band-limit's own value), with mean intensities 0.0103 and
0.0104; the melt has **no** zeros in either class and means 0.0830 and 0.0831. No structure —
and structurally there should not be: the evaluation domain is `mu_n` with `n = 2^16`, a
subgroup of the 2-power part, so the frequency index lives in `Z/2^16` where 3 is a unit and
"divisible by 3" is not a subgroup condition. The multiplier is what buys the two-adicity; it
does not reach the sky. Reported once, not pursued.

## The two perspectives

The same 17 frames carry two readings, and the films are deliberately identical data in
opposite order.

**The fall — arrow: fold / thermodynamic.** Reading left to right, each step erases the
peeled layer into the traced-out register: the sky coarsens by exactly one scale, the ledger
behind grows by `m/2` cells (`m/2 · 409.585` bits), and the lit region shrinks by one
multipole per step until the crystal's sky is entirely extinct. Infall is universal and
scheduled (R153): 17 frames, no choice, no spread, and both codewords arrive together.

**The ascent — arrow: unfold / genesis-retrodiction.** Reading the same strip from the
singularity outward, each step *refines* the sky by one scale, `dT/T` rises from exactly 0
into the thermal band, and each step requires the peeled layer to be supplied: information is
**created** at `m/2 · 409.585` bits per step, the exact quantity the fall erased. R152's
type-ascent counting is the vocabulary — the ascent is a branching from the one-point bottom,
and here each branch step is priced in bits. The crystal ascends through three frames of
already-constant shells before any structure appears at all; the melt has structure from its
first step up.

Two arrows, one strip, and the asymmetry between them is not in the pictures but in what each
direction *needs*: the fall needs nothing, the ascent needs the register back.

**Scope.** One honest codeword and one melt at these parameters, on the plain corpus fold.
Power statistics use the suite's normalized centered lift; the support statements (exactly
zero versus nonzero), the band edges and the shift are integer facts independent of it.
Nothing here is a claim about physics, cosmology, or soundness — the prime is called the
universe prime because the corpus banked it under that name, and the sky is called a sky
because the tree has a boundary.
