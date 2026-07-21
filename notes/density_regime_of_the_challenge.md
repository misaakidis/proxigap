# Which density regime does the ABF 2026/680 list challenge live in?

*2026-07-21. Settles the density question before further investment. Read from `2026-680.pdf`
(challenge statements, verbatim) + `paper_background_pre_session.md §1` + `objects.md` fork 3.
Treated sceptically in both directions. **Verdict: the challenge is DENSE (`n ≫ √q`) for every
deployed field, and — the crux — in EVERY regime the annealed term `A ≪ 1` throughout the interior
band, so the challenge reduces to bounding the max fibre by `poly(n)`, which the char-0 count would
give IF (and only if) the gas is shown bounded, not merely small on average.** Numerics:
`experiments/{large_w_fibre_probe,degree_capacity_check}.py`. This does not by itself prove the
challenge — §4 states precisely what remains — but it relocates the target off critical density.*

---

## 1. What the challenge quantifies over (verbatim reading)

From `2026-680.pdf` (grand MCA and grand list-decoding challenges):

> "We are given a Reed–Solomon code `C := RS[F, L, k]` … `L ⊆ F` is a smooth evaluation domain, a
> multiplicative subgroup of `F` whose size is a power of two … rate `ρ ∈ {1/2,1/4,1/8,1/16}` …
> For `ε* = 2^{−128}` and a constant `m`, determine the largest `δ*` such that
> `|Λ(C^{≡m}, δ*)| ≤ ε*·|F|` … mostly interested in `L ⊆ F` smooth, `k ≤ 2^{40}`, `|F| < 2^{256}`."

**The decisive structural facts, and they resolve the coordinator's caveat directly:**

1. **One field `F`, and `L ⊆ F`.** The code, the domain, the codewords, and the budget are all over
   the *same* `F`. `n=|L|` is a 2-power subgroup **of `F^×`**, so `n | |F|−1` and `n ≤ 2^{v_2(|F|−1)}`.
2. **The budget is `ε*·|F|` with the same `F`.** So the target `Λ_max ≤ ε*·|F|` compares a
   base-field subset count `Λ_max` against `ε*·|F|`.
3. **The extension is NOT the field of the challenge.** Protocols draw *challenges* `γ` from `F` or
   an extension `E ⊇ F` (`objects.md` fork 3: "base-field words and extension-field challenges;
   lines live in `𝒞_𝔽`"), but the list object `Λ(C^{≡m},δ)` and the budget `ε*·|F|` are stated over
   the **code field `F`**, not `E`. So the density comparison is `n` vs `√|F|`, and `|F|` is the
   field the *code* is defined over — for deployed STARKs, the base field.

**Adversarial check of (3).** Could a protocol define the RS *code* over the extension `E`?
Then `L ⊆ E^×` would need `n | |E|−1`; for BabyBear quartic `E=𝔽_{p^4}`, `|E|−1 = p^4−1` has the
same 2-adic valuation `2^{27}` as `p−1` (since `p^4−1=(p−1)(p+1)(p²+1)` and `p+1, p²+1 ≡ 2 mod 4`),
so `n ≤ 2^{27}` still, while `√|E| = 2^{62}` — that WOULD be the sparse regime. **But deployed
FRI/STARK defines the RS code over the base field** (the trace/evaluation vectors are base-field;
only the folding/DEEP challenges are extension-valued), so this is not the operative reading. The
honest statement: *density is base-field density unless a system defines its low-degree-extension
codeword-space over `E`, which none of BabyBear/KoalaBear/Goldilocks does for the committed RS
layer.* I flag it as the one modelling choice that flips the regime (§2 last row).

## 2. Density table (`n=|L|` vs `√|F|`)

`|F|=q`; usable `n` capped by the 2-adic valuation `v_2(q−1)` and by the challenge's `k ≤ 2^{40}`
(so `n ≤ ~2^{41}`); `n = q^{α}`, `α = log n / log q`.

| field | `log₂ q` | max 2-adic `n` | `√q` | `α` | **regime** |
|---|---|---|---|---|---|
| BabyBear `15·2^{27}+1` | 31 | `2^{27}` | `2^{15.5}` | 0.87 | **DENSE** |
| KoalaBear `2^{31}−2^{24}+1` | 31 | `2^{24}` | `2^{15.5}` | 0.77 | **DENSE** |
| Goldilocks `2^{64}−2^{32}+1` | 64 | `2^{32}` | `2^{32}` | 0.50 | **critical** (top domain only) |
| Mersenne-31 (circle) | 31 | `2^{1}` | `2^{15.5}` | — | sparse / no smooth domain |
| `3·2^{30}+1` | 31 | `2^{30}` | `2^{15.5}` | 0.97 | **DENSE** |
| `3·2^{36}+1` | 38 | `2^{36}` | `2^{19}` | 0.95 | **DENSE** |
| `9·2^{33}+1` | 36 | `2^{33}` | `2^{18}` | 0.92 | **DENSE** |
| *(any field, if code defined over quartic `E`)* | `4·31` | `2^{27}` | `2^{62}` | 0.22 | *sparse — modelling-dependent, §1(3)* |

> **The prize regime `n ≈ √q` (critical) is NOT where the challenge lives.** It occurs at exactly
> one point (Goldilocks' *maximal* domain `2^{32}=√q`), and nowhere else. Every deployed field with
> a usable range of domains is **DENSE** (`α ∈ [0.77, 0.97]`), and the smaller domains of any field
> are *more* dense (larger `α`). Critical density `n≈√p` — the entire `R_3`/`max|W|` programme's
> setting — is a boundary case of one field, not the challenge.

This corroborates the coordinator's caveat: the interior-band census at `p=97,n=32` (`α≈0.68`) and
the `n=16,p=17` full-group case were **dense**, not critical, and that is the *correct* regime for
the challenge, not a mistake.

## 3. The crux: `A ≪ 1` throughout the interior band, in EVERY regime

`A = C(n,m)/q^w`, `w=(1−δ−ρ)n`. `A ≪ 1 ⟺ \log_2 C(n,m) < w\log_2 q`. Computed at interior-band `δ`
(`ρ=1/4`, Johnson `0.5`, capacity `0.75`), `n=2^{27}`:

| regime | `q` | `α` | `log₂A` at `δ=0.52` | `δ=0.60` | `δ=0.70` | `δ=0.74` |
|---|---|---|---|---|---|---|
| DENSE (BabyBear) | `2^{31}` | 0.87 | `−8.2·10^8` | `−4.9·10^8` | `−9.0·10^7` | `+6.9·10^7` |
| critical | `2^{54}` | 0.50 | `−1.5·10^9` | `−9.6·10^8` | `−2.4·10^8` | `+3.8·10^7` |
| sparse (`E=𝔽_{p^4}`) | `2^{124}` | 0.22 | `−3.7·10^9` | `−2.4·10^9` | `−7.1·10^8` | `−5.5·10^7` |

> **In all three regimes `A` is astronomically `≪1` across essentially the whole interior band**,
> crossing `A=1` only within `Θ(1/log n)` of capacity — i.e. exactly at the KKH-refuted strip
> (`degree_capacity_dichotomy.md §2`). The denser the field (smaller `q`), the *later* `A` crosses
> `1`, but it is `≪1` everywhere below the strip in every case.

**Consequence.** Where `A ≪ 1`, the annealed/gas prediction contributes nothing: the interior-band
census (`large_w_methods.md §2`) found `Λ_max` collapses to a small structural **floor**
(`Λ_max = 3–30` at `w≥2`, `n=16,20`), which is exactly the char-0 count `Λ_0` (measured identical at
`p≈n²` and `p≈10^9` in 17/23 cases, `large_w_methods.md §2 Result 3`). So the target
`Λ_max ≤ ε*·q` would follow from **`Λ_0 ≤ poly(n)`** (a char-0 statement, arithmetic-free) — *if*
the gas adds nothing beyond `Λ_0`.

**Char-0 classification applies in all regimes — verified.** `CharZeroVacuity.char0_excess_vanishes`
and the vanishing-sum structure are statements about `n`-th roots of unity in a char-0 field; they
have **no `p` and no density in them**, so they hold verbatim whether `n ≪ √q`, `n ≈ √q`, or
`n ≫ √q`. This is the one ingredient that is regime-independent. ✓

## 4. Adversarial (Job 4): what `A ≪ 1` does NOT give, per regime

`Λ_0 ≤ Λ_max` always (char-0 solutions are genuine mod-`p` solutions). `A ≪ 1` bounds the
*expected* gas, not the *worst-case* gas. Precisely, with `Λ_max = Λ_0 + Gas`:

> **What still needs proving in EVERY regime:** `Gas := Λ_max − Λ_0 ≤ poly(n)` in the worst case
> over `z`-fibres (equivalently over words). `A ≪ 1` says `E_z[Gas] ≪ 1`; it does **not** bound
> `max_z Gas`. This is the exact average-to-max gap that has blocked the programme throughout
> (`targetE_excess.md`: mean excess `≍ N_3` but `max_p` excess `= Θ(s^3)`), now in the fibre/word
> variable rather than the prime.

Do not let "`A ≪ 1`" become "gas bounded." The three regimes differ in *how hard* the residual is:

- **DENSE (`α > 1/2`, the deployed case).** `q^w` is smaller (relative to `C(n,m)`) than at
  critical, so `A` is *less* extreme, and the gas has *more* room — the mod-`p` fibre can be larger
  because there are fewer constraints per unit field size. But dense also means the completed-Weil
  budget `(w+1)√q ≪ n`, so mod-`p` cancellation is *available* here (unlike at critical). **This is
  the favourable regime**: the char-0 floor dominates, `A` is small but not razor-thin, and the
  residual gas is a genuine subgroup-sum object at `n ≫ √q` where OSV/BGK *do* save. What remains:
  `max_z Gas ≤ poly(n)` at `n ≫ √q`, `w=Θ(n)` — but §`degree_capacity_dichotomy` shows exp-sum
  methods still fail at `w=Θ(n)` regardless of density (degree `Θ(n)`), so the dense advantage is
  only at *small* `w`, i.e. near capacity, i.e. the refuted strip. **The interior band at `w=Θ(n)`
  is not rescued by density.**
- **CRITICAL (`α=1/2`, Goldilocks top domain only).** The hardest: no completed-Weil saving, `A`
  razor-thin. This is the `R_3` regime; the whole programme's open core. Only relevant to one domain
  of one field.
- **SPARSE (`α<1/2`, only if the code is defined over an extension).** `A` is the smallest, and
  MM-type sparse Vinogradov bounds (`R_3 ≪ n^{4−1/9}`) are available — but those are `w=2` results;
  at `w=Θ(n)` they say nothing either. What remains: same `max_z Gas` statement.

> **The uncomfortable common conclusion:** the density that makes `A ≪ 1` (helpful) is *also* the
> `w=Θ(n)` regime where every method fails (`degree_capacity_dichotomy.md`, `large_w_methods.md`).
> `A ≪ 1` removes the *annealed* obstruction but leaves the *worst-case gas* — and the worst-case
> gas at `w=Θ(n)` is exactly the object no available technology bounds, in any density. Density does
> not change the `w=Θ(n)` degree obstruction; it only changes the (now-irrelevant) annealed term.

## 5. Verdict per regime

| regime | where it occurs | char-0 `Λ_0` applies? | annealed `A` | what would give the challenge | what still needs proof |
|---|---|---|---|---|---|
| **DENSE** `α∈[0.77,0.97]` | **all deployed fields** (BabyBear, KoalaBear, provable-domain candidates) | **YES** (regime-free) | `≪1` across interior band | `Λ_0 ≤ poly(n)` **and** `max_z Gas ≤ poly(n)` | worst-case gas at `w=Θ(n)`; exp-sums fail (degree Θ(n)); char-0 growth-rate of `Λ_0` **unknown** |
| **critical** `α=1/2` | Goldilocks top domain only | YES | `≪1` (thinnest) | same | same, hardest; no Weil saving |
| **sparse** `α<1/2` | only if code over extension `E` | YES | `≪1` (thickest margin) | same | same; MM only helps at `w=O(1)` |

**Overall verdict.**
1. **The challenge is DENSE, not critical.** The `R_3`/`max|W|`/critical-density programme was
   solving the wrong parameter point for the *deployed* challenge (though critical is the genuinely
   hardest single point, at Goldilocks' max domain). The coordinator's caveat is **correct**.
2. **`A ≪ 1` throughout the interior band in all regimes** — the annealed/gas term is genuinely
   negligible in expectation, so the challenge is `Λ_max ≤ poly(n)`, and *would follow from the
   char-0 count* `Λ_0 ≤ poly(n)` if the gas were bounded.
3. **But this is NOT yet the challenge**, because (a) `A ≪ 1` bounds mean gas, not worst-case gas
   (Job 4), and (b) `Λ_0`'s own growth rate in `n` is **unmeasured beyond two points**
   (`large_w_methods.md §3`). The single most valuable next computation is the growth of the char-0
   max fibre `Λ_0(n,m,w)` in the interior band — if `poly(n)`, the challenge reduces to bounding the
   gas; if super-poly, the challenge is false (matching KKH near capacity).

## 6. Status

| item | verdict |
|---|---|
| Challenge is over one field `F` (`L⊆F`, budget `ε*·|F|`); `n` vs `√\|F\|` uses the code field | **[confirmed from 2026-680.pdf verbatim]** |
| Extension `E` is where challenges `γ` live, not where `L`/the code lives | **[confirmed; objects.md fork 3]** — regime flips only under a modelling choice no deployed system makes (§1) |
| Deployed fields are **DENSE** (`α=0.77–0.97`); critical only at Goldilocks max domain | **[computed]** |
| char-0 classification is regime-independent | **[THM, verified — no `p` in it]** |
| `A ≪ 1` throughout interior band in dense/critical/sparse | **[computed, all three]** |
| `A ≪ 1` ⟹ challenge follows | **NO** — only bounds mean gas; worst-case gas at `w=Θ(n)` unbounded (Job 4) |
| density rescues the `w=Θ(n)` obstruction | **NO** — degree-`Θ(n)` obstruction is density-independent |
| the reducible target | `Λ_0 ≤ poly(n)` (char-0) **+** `max_z(Λ_max−Λ_0) ≤ poly(n)` (gas); both open |
| next measurement | growth rate of char-0 max fibre `Λ_0` in the interior band |
