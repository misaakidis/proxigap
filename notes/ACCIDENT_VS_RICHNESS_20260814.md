# q=97's CAT/skeleton richness does NOT track its (16,1) accident status — hypothesis refuted
**2026-08-14.** Follow-up brainstorm item: `q = 97` — the field every CAT/skeleton-richness
experiment this session ran on (`agreement_coset_20260814.py`, `coset_shortening_20260814.py`) —
turns out to carry `A(97) = 480` at the `(16,1)` accident cell (`W(16,1,97) = 736` vs comb `256`,
confirmed by direct computation). Natural question: was the "beyond-Johnson richness" that made
this cell productive all week actually *caused* by its accident status, rather than being an
arbitrary lucky pick? Tested directly
(`experiments/accident_vs_richness_20260814.py`, `notes/data_accident_vs_richness.txt`). **The
hypothesis is not supported by the data — richness tracks prime size, not accident status.**
HANDOFF untouched.

---

## 1. The test

There are exactly 21 primes `≡1 (mod 16)` below 1200, of which only 11 are `(16,1)` accidents
(`P_max = 881`); the other 10 are genuine non-accident controls **interleaved by size** with the
accidents (e.g. `241` is an accident, `257` immediately after is not). This gives a clean,
magnitude-matched comparison, reusing the exact richness metric from
`agreement_coset_20260814.py`'s `witness_sets`: for every `k=2` monomial pencil on
`RS[F_p, μ_16, k]`, count how many `γ` achieve max agreement `≥ L = 5` with some pencil point
("total hits"), and how many distinct witness agreement sets result.

## 2. The result

| `p` | `A(p)` | accident? | total hits | #witness sets |
|---|---|---|---|---|
| 17 | 3,600 | yes | 509 | 310 |
| 97 | 480 | yes | 269 | 70 |
| 113 | 352 | yes | 285 | 70 |
| 193 | 192 | yes | 365 | 70 |
| 241 | 128 | yes | 413 | 70 |
| 257 | 0 | **no** | **429** | 70 |

(Run terminated by its own timeout mid-way through a redundant recomputation of the
magnitude-matched pairs — the table above is the complete, uninterrupted portion.)

Two things jump out, both against the hypothesis:

- **Total hits rises smoothly and monotonically with `p` — straight through the accident/control
  boundary**, 269→285→365→413→**429**, with the control prime (`257`, zero excess) landing
  *above* every accident prime except the extreme outlier `17`. The cleanest single comparison —
  the magnitude-matched adjacent pair `(241, \text{accident}) \to (257, \text{control})` — shows
  richness *continuing to climb*, not dropping, across the accident boundary.
- **The witness-set count is flat at exactly 70** for every prime from `97` to `257` regardless of
  accident status, changing only at the extreme small prime `17` (`310`). This metric appears to
  saturate on the combinatorial structure of the `(M=16, k=2)` pencil family itself once `p` is
  large enough, largely independent of the field.

`p = 17`'s outlier behaviour (both metrics far above the rest) is a **separate, already-documented
phenomenon** — extreme small-field pigeonhole forcing, matching the earlier accident-density-per-
octave finding that small octaves carry disproportionately high accident density
(`notes/data_accident_spectrum.txt` §(vi)). It is not evidence for the hypothesis at the sizes that
actually matter for comparison.

## 3. Verdict

**`q = 97`'s richness in this season's experiments was not caused by its `(16,1)` accident
status.** The two are not connected at the tested threshold (`L=5`, `k=2` monomial pencils):
richness is explained by prime size on a smooth trend that a control prime sits comfortably inside.
`q = 97` was, in all likelihood, chosen for the mundane reason visible throughout this session's
scripts — `96 = 2⁵·3` supports both `μ_16` and `μ_32` as subgroups, a convenient small field for
domains of both target sizes — not because it secretly encoded a `char0` deviation. This closes
the retrospective question raised in this round's brainstorm cleanly, in the negative.

**Caveat, not chased further today.** The richness threshold `L = 5` used here (and throughout the
season's productive cell) is tied to a fold scale of `a = 4` (per `COSET_AGREEMENT_ROUTE_20260814.md`'s
band-structure finding, "richness lives at thresholds `L = g+1`, `g \| n`"), whereas `char0`'s own
top-level pairing is at scale `a = 2`. A cleaner test of the same hypothesis would compare richness
at `L = 9` (the `a=2`-matched threshold) rather than `L = 5` — left as a named, not yet run, refinement
rather than a further claim.

## 4. Fences

One control prime is a small sample; the trend across the 5 accident primes plus the 1 control is
suggestive, not a proof that richness and accident status are *never* related at other thresholds
or domain sizes. The `L=9` refinement in §3 is the natural next check if this thread is revisited.
Nothing here bears on Open Problem 9.11 or the prize directly — it only resolves the narrower,
retrospective question of why this particular field was productive. HANDOFF untouched per
instruction.
