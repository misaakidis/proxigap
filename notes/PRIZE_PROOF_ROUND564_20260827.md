# PRIZE ROUND 564 — the `n = 64` template run: the **3-only law confirmed at conductor 32** (43M encodings), and **`j = 3` CLOSED AT CONDUCTOR 64, ALL MASSES**

**2026-08-27. R563's template at the next scale.** Two computations, both decisive. Artifacts:
scratchpad `r564_census.c` (the 4-second filter), `r564_stage2.py` (exact census + join).

---

## 1. The filter — B156(a) as a 43M → 82K screen `[P-backed; 4 seconds]`

Any σ₃-ambiguous ternary encoding at conductor 32 has odd norm support in primes `≤ mass ≤ 16`,
i.e. `\{3,5,7,11,13\}` (the Parseval bound, banked `[P]`). Computing `N` numerically by
incremental embedding evaluation (~100 flops/vector) and testing smoothness screens all
`3^{16} − 1 = 43{,}046{,}720` encodings in **3.9 seconds**, leaving 81,914 survivors — a sound
*necessary* filter (error tolerance `10^{-4}` against integer gaps).

## 2. The exact census — the 3-only law at a second scale `[exhaustive on survivors]`

Exact both-ways divisibility on the survivors:

> ### **65,728 ambiguous encodings = 62,336 circular (pure 2-power norms) + 3,392 auxiliary — and every auxiliary norm has odd support exactly `\{3\}`.** The allowed primes `5, 7, 13` (non-3-covered) *and the Moore-free `11`* never occur. **The 3-only law now holds exhaustively at conductors 16 and 32** — including at a scale where a Moore-free prime was available and unused.

With B165's mod-3 collapse, the cascade again closes: residue sheets at conductor 32 are forced
circular.

## 3. THEOREM — `e_3(U) ≠ 0` for every pair-free `U ⊂ μ_{64}`, every mass `[P + finite certificate]`

| masses | kill |
|---|---|
| `m ≡ 3 (4)` | Lucas `[P]` |
| `m ≡ 0 (4)` | R550's sieve `[P]` |
| `m` odd | R551's parity `[P]` |
| `m = 6` | B148 |
| `m ≡ 2 (4), m ≥ 10` | pure branch ⟹ same cell at conductor 32 ⟹ impossible (**R563's theorem**); small sheets dead (B153(v)); mixed ⟹ both sheets ambiguous (R551 `[P]`) ⟹ in §2's census ⟹ **the `E_3`-join over all masses `\{10,14,18,22,26,30\}` and all splits: ZERO matches** (the divisibility/lookup already empty before the `O_3` check). |

> ### `j = 3` is now closed at two full conductors (32, 64). The certificate sizes tell the story: the machine reduced `~10^{14}` raw configurations at `n = 64` to a 65K census and an empty join — **the rigidity is doing exponential work; the computation only witnesses it.**

## 4. The terminal instance — what stands between here and conductor 256

The sheet census at conductor 128 (`3^{64}` encodings) is not enumerable; the template's terminal
form needs: **(a)** the **3-only law as a theorem** (auxiliary support ⊆ `\{3\}` — now confirmed
at two scales; the Moore-rank certificates for non-covered primes plus a treatment of the
`±3^t` primes `\{11,19,43,59\}` at heavy mass); **(b)** the **circular family parametrized**
instead of enumerated (sine products — L2 telescopes them; the Prouhet structure); then the join
becomes a computation on the parametrized family. Both are structured tasks, not searches.

## 5. Fences

§1's filter is rigorous-necessary (generous tolerance; survivors re-verified exactly); §2
exhaustive on survivors, hence exhaustive absolutely; §3's theorem is unconditional (every
ingredient `[P]` or exhaustive; the pure branch cites R563's closed theorem). §4 is the plan.
**The prize is not proved.**

## 6. Next

**(a)** The 3-only law in general — the one lemma standing before the terminal closure of
`j = 3`; **(b)** parametrize the circular census (the 62K circular vectors should be exactly the
ternary sine-products — verify and extract the generating structure); **(c)** the assembly
write-up.
