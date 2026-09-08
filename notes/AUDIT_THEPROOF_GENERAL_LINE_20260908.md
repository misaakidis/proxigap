# AUDIT — does THE_PROOF's descent cover an arbitrary line?

*2026-09-08. Read-only audit of `THE_PROOF.md` §§2¾, 4–9, 11 and `CHAIN.md` bricks A8–A11, B30–B32,
B126–B130, B136, B138, B140, B147, B149–B152, against `THE_COMPLETE_CHAIN.md` §§0–4 and
`notes/PRIZE_PROOF_NS1003_20260907.md` §35. No new mathematics attempted; every claim is a quotation
or a statement about what the documents do and do not derive. Line numbers as of this date.*

**One-line answer.** No. THE_PROOF's descent is derived for the **coordinate section** — a window of
consecutive coefficients of one record polynomial, the piercing condition of a *monomial / cyclotomic*
line. A general line gives a different codimension-`(a−1)` linear section, and the bridge between them
(B129's extremality clause) was **measured false and retracted** at B130. The chain says so itself
(`CHAIN.md:2237–2239`, `CHAIN.md:2838`).

---

## (a) The piercing condition for a general line, and where monomiality enters

**The exact condition (no smoothness, every pair).** `THE_PROOF.md:64–72` / B128
(`CHAIN.md:2217–2239`): for `RS_k(D)`, radius `δ = 1−ρ−a/n`, `|S| = k+a`, and `L = {f_0 + γ f_1}`,
take the GRS dual `λ_i(f) = Σ_{x∈S} x^i f(x)/V_S'(x)`, `i < a`, and form the `2×a` incidence matrix
`M(S) = [λ(f_0); λ(f_1)]`. Then

> "`rank M(S) = 0` ⟺ `L ⊆ W_S` — **correlated agreement on `S`** (the good event);
> `rank M(S) = 1` (with `λ(f_1) ≠ 0`) ⟺ **exactly one** bad challenge, `γ_S = −λ_i(f_0)/λ_i(f_1)`;
> otherwise none. In syndrome polynomials: **the gap is proportionality `Λ_{f_0} = −γΛ_{f_1}`, the
> certificate is the constant.**" (`THE_PROOF.md:69–72`)

So piercing = the `2×a` matrix drops rank, i.e. the two syndrome vectors are **proportional** — exact
for every pair (`THE_PROOF.md:76`: "no smoothness, no counting, every pair").

**Turning it into a condition on a locator.** A9 (`CHAIN.md:223–229`): "`R_S(f)` = the top `a`
coefficients (degrees `n−1, …, n−a`) of `V_T(x)·f̂(x) mod Z_𝒟(x)`. Certification is one
**convolution of the word with its error locator**." B129(iii) (`CHAIN.md:2246–2247`) makes the
general form explicit:

> "`λ_i(f) = Σ_e c_{k+e}(−1)^{i+e−a+1} e_{i+e−a+1}(T)` — **each dual functional is a linear form in
> the locator coefficients**, the pair entering only as weights `(c_{k+e})`."

Hence for a **general** line, piercing says a nonzero `(1, γ)`-combination of two `c`-weighted linear
forms in `(e_j(T))_j` vanishes on `a−1` of the `a` rows — `T` lies on a **codimension-`(a−1)` linear
section of the locator variety**, the section fixed by the words' coefficient windows. B30, as a class: "by A9 **a general word's rung-2 witness
locus is two consecutive such conditions (`q` = a window of the word)**" where
`ℱ_{q,j} := {T : [z^j](q·E_T) = 0}` (`CHAIN.md:499–502`).

**Where monomiality is used.** Only when `f_1` is a monomial does the weight vector `c` collapse to a
delta, so that the convolution becomes a *shift* and the linear forms become *single coefficients*.
The document says this in as many words:

- `THE_PROOF.md:77–80`: "**specializing to the monomial pair it re-derives the gap
  `e_1=⋯=e_{a−1}=0` with certificate `±e_a(T)`**".
- B129 (`CHAIN.md:2248–2250`): "**B6 derived**: for `(x^{k+a},x^k)`, `Λ_{f_1} = ±z^{a−1}` and
  `Λ_{f_0} = Σ(−1)^{i+1}e_{i+1}(T)z^i`, so proportionality **forces** `e_1 = ⋯ = e_{a−1} = 0` with
  `γ = ±e_a(T)`." B128's verification is likewise monomial (`CHAIN.md:2235–2237`).

§4 then *posits* that form document-wide (`THE_PROOF.md:107–111`): "A rung-`a` failure of correlated
agreement is **exactly** a locator whose window … has its first `a−1` entries vanishing
(`e_1 = ⋯ = e_{a−1} = 0`, **the gap**)". "Exactly" holds only after the monomial specialization; for a
general pair the correct statement is B129's linear section. B128 flags this itself (`CHAIN.md:2237`):

> "**Not closed**: the *general-pair* census (Cauchy-weighted proportionality — the vote dichotomy,
> R412) whose statement §1 makes exact but does not evaluate."

The current chain sits at the same place: `THE_COMPLETE_CHAIN.md:53–55` derives the gap form only
"for a **cyclotomic line** `X^mE_D` at rung `a`", with the gap at an arbitrary offset `g`
(`e_{g+1} = ⋯ = e_{g+L} = 0`, `L = a−1`; four equivalent forms, `NS1003 §35`, lines 378–420) — which
is *why* it needs `(K1)` at every `j`.

---

## (b) What descends in §5, and whether full row rank is general

The descending object (`THE_PROOF.md:115–118`) is the level-0 parity split
`D_U(X) = A_U(X²) + X·B_U(X²)`, "the paired part descend[ing] as the **shared locator**:
`(A_T, B_T) = V_{π𝒫}·(A_U, B_U)`, with the Pell coupling `A_U² − yB_U² = ±V_{Ū}`" — the word never
enters, **`(A_U, B_U)` is built from `T` alone**. The conditions enter only as

> "The gap's `a−1` conditions become the **truncated band stack** of the coprime pair `(A_U, B_U)`
> acting on the shared locator." (`THE_PROOF.md:117–118`)

"Band stack" is load-bearing: the stack is banded/Sylvester-shaped **because the `a−1` conditions are
`a−1` consecutive coefficients of one polynomial**. The rank argument then reads (`:118–120`): "A row
dependency is a pair `(p, q)` of bounded degrees with `pB_U + qA_U = 0`; coprimality (`Res ≠ 0`, §3)
forces `A_U ∣ p` with `deg p < deg A_U`, so `p = q = 0`". Both the *shape* (only two multipliers
`p, q`) and the *degree bound* come from the window being an interval of coefficients of `V_T`.

So the full-row-rank argument is about `V_T` alone and **does silently assume a coordinate window**
(in §5, the bottom one). For a general line the rows are `q`-weighted convolutions; the object needed
is not `Res(A_U,B_U)` but a resultant of the *triple* `(A_U, B_U, q)`, exhibited nowhere. The chain's
own plan for that case is a different machine: B31's **width law**,
`[z^j](qE_T) = Σ_r g_r(P)·[z^{j−2r}](qD_U)`, "the same class one level down, **width
`ω′ = ⌊(ω−1)/2⌋ + t + 1`**" (`CHAIN.md:506–509`) — a descent in which the width, not just the rung,
moves; and B32's parity dichotomy, which "**Replaces the former route to general lines**"
(`CHAIN.md:516–517`). Width `ω = 1` (the binomial pencil = the monomial pair) is exactly the case in
which B31's law reduces to §5's.

A second, narrower gap inside the coordinate case is admitted explicitly: §5–§6 do the **bottom**
window only. B147(i) (`CHAIN.md:2836–2838`): "the measured quantization law is about the
**interior-window fold, which is derived nowhere** (`THE_PROOF` §§4–7 derive offset 1 only)" — and,
`a^* = 2^{s^*−1}+1` being odd, "**the answer rung is interior-only**". That gap was later closed
*within* the coordinate class by B149(i) (`CHAIN.md:2901–2902`) and B151(ii). Offsets are not general
lines: an offset window is still a coordinate section of `V_T`.

---

## (c) §6 "pin or pay": whose coefficients are killed?

§6's identity (`THE_PROOF.md:132–139`) starts from `∏_{t∈T}(1−tz) = A(z)·B(z²)` and the **rung-`a`
condition in the form `A ≡ B(z²)^{−1} mod z^a`** (`:136`). That equation *is* the bottom-gap
condition `V_T(z) ≡ 1 mod z^a`; it presupposes (a)'s monomial normalization. From it: "(i) `A`'s
**odd** coefficients vanish up to order `a`; (ii) `Ā(y)B(y) ≡ 1 mod y^{⌈a/2⌉}`" (`:139`), and then
the dichotomy (`:141–142`): "if `u ≤ a−1` then every odd coefficient of **`A`** is killed, so `A` is
even, so its roots are closed under negation — contradicting pair-freeness."

So in §6 the killed coefficients are those of the **carry `A` itself** — but only because the
condition was `V_T ≡ 1 mod z^a`, unweighted. For a general line the condition is `[z^i](q·V_T) = 0`
on the window, so what is killed is a **convolution `q * (A(z)B(z²))`**, not `A`. Two consequences:
(1) `q` mixes parities, so "the inverse is a series in `z²` — **even**" (`:137`) no longer holds and
the window has no induced odd/even split; (2) even if the odd part of `q·A` were killed, "an even
polynomial has antipodal roots" would apply to `q·A`, whose roots include `q`'s — adversary data,
unconstrained. **The antichain argument does not transfer**: pair-freeness constrains `A`, not `qA`.
Nothing in THE_PROOF or B136 (`CHAIN.md:2437–2459`) addresses a weighted version. §7 (`:160–171`) is
bookkeeping on the same `A(z)B(z²)` factorization and inherits the restriction.

---

## (d) B151(i): what are `C` and `D`?

B151(i) (`CHAIN.md:2976–2980`), verbatim:

> "**(i) Free-branch row rank, two lines** `[P]`: if `ℓ_e ≤ d_o` and `ℓ_o ≤ d_e` (holds throughout
> `u ≥ a`; parity edge resolved by which parity carries the longer half-window), the `a−1` window
> functionals are independent — a vanishing combination gives `A_e^*C = −z^δA_o^*D` with
> degree-honest reversals (`A_e(0)=1`, `A_o(0) = −e_1 ≠ 0` antichain, tops units), coprimality ⟹
> `A_o^* | C`, degree ⟹ `C = D = 0`; mod `𝔭 ∤ 2` by Res-invertibility (B150)."

Read against B149(i) (`CHAIN.md:2901–2906`), which sets the notation — the rung-`a` window at offset
`j` splits by parity into two half-windows on `(A_e·B, A_o·B)`, `A_e, A_o` the parity parts of the
carry `A`:

`ℓ_e, ℓ_o` are the **lengths of the two half-windows**, `d_e = deg A_e`, `d_o = deg A_o`; `C` and `D`
are the **generating polynomials of a hypothetical vanishing linear combination** of the `a−1` window
functionals, one per parity class, `*` the degree-honest reversal and `z^δ` the offset shear between
the half-windows. `C = D = 0` says the combination was trivial, i.e. the functionals are independent.
**None of these is defined in the brick**; the identification is inferred from B149(i) — recorded as
an unstated definition, not an error.

**Is this the general-line case? No.** Every object in the identity — `A_e`, `A_o`, `Res(A_e,A_o) =
±∏(t_i+t_j)` (B150(ii), `CHAIN.md:2952`), `e_1` — is a function of `T` alone. No word weights `c_{k+e}`
/ `q` appear anywhere in B149–B152. The hypothesis it needs is therefore: **the `a−1` conditions are a
coordinate window (an interval of `a−1` consecutive coefficients of `V_T`, at some offset `δ`) and the
carry lies in the free branch `u ≥ a`** — plus `𝔭 ∤ 2` for the modular version. It is the interior-offset
generalization of §5, not a generalization to arbitrary `(f_0, f_1)`.

---

## (e) Verdict

**It covers only the coordinate-section lines** — monomial pairs (and, in the current chain's
language, cyclotomic lines `X^m E_D`), at bottom offset in `THE_PROOF` §§4–7 and at arbitrary offset
after B149/B151.

**The first step that fails for a general line** is `THE_PROOF.md` **§4, lines 107–111** — "a lie is a
gapped locator", the normal form `e_1 = ⋯ = e_{a−1} = 0`. It is derived only via the monomial
specialization (`THE_PROOF.md:78`; B129, `CHAIN.md:2248–2250`). Everything downstream consumes that
normal form: §5's band stack (`:117–118`), §6's `A ≡ B(z²)^{−1} mod z^a` (`:136`), §7's slack law,
§§8–9's window/staircase census.

**The statement needed** is *not* `(K1)`; it is B129(b)/B130's extremality clause:

> "**no codim-`(a−1)` linear section of the locator variety carries more admissible configurations
> than the coordinate one** ⟺ **the deep-hole (monomial) pair is the adversary's optimum**"
> (`CHAIN.md:2257–2261`)

and that is **retracted, on measurement** (B130, `CHAIN.md:2277–2281`): "`(16,4,4)`: winners at
spreads 2 and 6 with count 9 > the spread-4 count; `(32,25,3)`: winner spread 2, count 65 … the
generalization was unsupported." The surviving options are stated identically in both files
(`CHAIN.md:2284–2288`, `THE_PROOF.md:410–414`): **(A)** extremality *with the deployed regime as an
explicit hypothesis* (`a/n → 0` + Lucas alignment), or **(B)** a **section-free** uniform bound — "how
many configurations can satisfy `a−1` independent conditions at all, regardless of which coordinates
express them". Neither is proved anywhere; `THE_PROOF.md:405–417` is open item 3, calling (B) "the
right target".

**Every use of a non-vanishing `e_j`.** "Only `e_1` is used" is true of the descent's *algebra*,
false of its *terminals*:

| use | where | `j` |
|---|---|---|
| `Res(A_U,B_U) = ±∏(u_i+u_j) ≠ 0`, the one determinant | `THE_PROOF.md:92–94`; B150(ii) `CHAIN.md:2952` | pair divisor (`e_1` of 2-subsets) |
| `a = 1` always available, "`e_1` alive at every mass" | `THE_PROOF.md:110` | 1 |
| carry dichotomy: `A` even ⟹ antipodal roots | `THE_PROOF.md:141–142`; B136 `CHAIN.md:2445–2447` | antichain (`j = 1` form) |
| `(A_o)_0 = −e_1(U) ≠ 0` (BM connection polynomial invertible) | B149(i) `CHAIN.md:2902–2903` | 1 |
| `A_o(0) = −e_1 ≠ 0` in the free-branch row rank | B151(i) `CHAIN.md:2979` | 1 |
| base census `3^{N/2}` via Lam–Leung (distinct subset sums) | `THE_PROOF.md:199–207`; §3 of `THE_COMPLETE_CHAIN.md` | 1 |
| **terminal cells: "single `e_j(U) = 0`", pair-free `U ⊂ μ_256`, `m ≤ 128`** | **B151(iii) `CHAIN.md:2989`, (iv) `:2991`** | **all interior `j`** |
| terminal `j = 2` (and `m−2`) proved at every mass and conductor | B152(ii) `CHAIN.md:3007–3011` | 2, `m−2` |
| terminal `j = 3` reduced, not closed | B152(iv) `CHAIN.md:3018–3022`; B153 `CHAIN.md:3028` | 3 |
| residual arena: interior `j ∈ [3, m−3]`, `C(m,j)` even, `m ≥ 8` | B152(vi) `CHAIN.md:3024–3025` | 3 … `m−3` |

So THE_PROOF's stated residue — "horizon-corner rigidity at conductor ≤ 256" (B151(iv),
`CHAIN.md:2991–2992`) — **is** a bounded-conductor instance of `(K1)`: *every* `e_j` of a pair-free
`U ⊂ μ_{256}` with `|U| ≤ 128` is nonzero. That is `(K1)` for `j ∈ [3, m−3]` at conductor ≤ 256, not
merely `e_1`. Bricks B152–B187 are the campaign to prove it. Both chains therefore terminate on the
same keystone; the difference is that the current chain needs it at unbounded conductor (because it
allows the gap anywhere), while THE_PROOF's descent is claimed to bound the conductor to 256.

---

## (f) Marked, measured and skeletal statuses, and whether they sit on the general-line path

| item | mark | on the general-line path? |
|---|---|---|
| §2¾ / B128, the bridge | `[P — R525, B128]`, "verified exhaustively" (`THE_PROOF.md:62`, `CHAIN.md:2226`) | **Yes** — and sound: it is exact for every pair. Its own closing line says the general-pair census is "**Not closed**" (`CHAIN.md:2237`). |
| §8 gate/staircase, §9 answer point | `[P as marked]` (`:173`), `[P given §8's marked residues]` (`:193`); "rides the slack law plus the **measured** entry factors (rung 3 ×≈3; rung 4 ≡ 0)" (`:281–283`) | Yes in principle (safety needs a census for every line) — but only reachable once a general line's census exists, which it does not. |
| free-step value bookkeeping, "boundary constants measured" (`THE_PROOF.md:282–284`) | as marked + `[M]` | Coordinate-section path. |
| B126 (★ collapse, spread numeral) | `[P as marked]`, **qualified by B131** (prime-special radix) | **No** — attack side; B126(iv) itself splits the halves ("safety = staircase, char-free"). |
| B130 | `[M exact; one retraction]` | **Yes** — it is the retraction that removes the bridge to general lines. |
| B138 | "`[P` for the pinned half; free half = the residue]" (`CHAIN.md:2492–2493`) | Coordinate-section path; the free half is the mod-`p` residue. |
| B147 | `[P as marked; M exhaustive n=16, all pair-free m≤8 at n=32]` | Coordinate-section path; contains the admission that §§4–7 derive offset 1 only. |
| B149, B150, B151, B152 | all `[P as marked]`; B151(iii) is `[P skeleton]` with the fence "(iii) is the assembly's skeleton, **not the assembly**" (`CHAIN.md:2994`) | Coordinate-section path only — no word weights appear in any of them. |
| B140 dichotomy | `[P for §§1,5; diagnosis for §3]` | Both paths (the `(K2)`-type input). No brick audited here carries `[C]`. |

**Verdict.** THE_PROOF's descent is a complete and, as far as this audit can tell, correct machine for
one family of piercing conditions: *`a−1` consecutive coefficients of `V_T` vanish*, at the bottom
(§§4–7) or, after B149/B151, at any offset — exactly the piercing condition of a monomial pair /
cyclotomic line, where A9's convolution of word with locator degenerates to a shift and the dual
functionals become single `e_j`'s (`CHAIN.md:2246–2250`). For an arbitrary line
the same (exact) rank-`≤1` condition becomes a `c`-weighted linear section, i.e. B30's banded class
`[z^j](q·E_T) = 0` with width `ω > 1`; §5's band stack, §6's parity identity and B151(i)'s row rank
all lose their hypotheses there, and the one bridge that would have carried the coordinate-section
census to every line — "the monomial pair is the adversary's optimum" — is **measured false** at
`(16,4,4)` and `(32,25,3)` and formally retracted (B130). So the honest reading of B126(iv)'s "safety
= staircase, char-free" is: *safety for the coordinate section is a staircase, char-free*; general-line
safety still needs (A) extremality with the deployed regime as an explicit hypothesis, or (B) a
section-free uniform bound — open item 3, `THE_PROOF.md:405–417`. Independently of the general line,
the coordinate-section path is itself not closed in characteristic zero: its terminal cells require
`e_j(U) ≠ 0` for pair-free `U ⊂ μ_{256}`, `|U| ≤ 128`, at every interior `j` (B151(iii)–(iv)) — `(K1)`
at bounded conductor, proved only for `j ∈ {1, 2, m−2, m−1}` (B152(ii)), `j = 3` reduced but open.

| step | covers general line? | evidence | what it would need |
|---|---|---|---|
| §2¾ / B128 — rank-`≤1` bridge, `Bad(L) = image(S ↦ γ_S)` | **Yes** | `THE_PROOF.md:64–74`; "every pair", `:76` | nothing — it is exact |
| §4 (`THE_PROOF.md:107–111`) — normal form `e_1=⋯=e_{a−1}=0` | **No** | derived only "specializing to the monomial pair" (`:78`); B129 `CHAIN.md:2248–2250` | the general section `[z^i](q·V_T)=0`, B30 `CHAIN.md:499–502` |
| §5 (`:115–128`) — shared locator, truncated band stack, `Res ≠ 0` | **No** | rows are consecutive coefficients of `V_T`; `p, q` degree-bounded by the window | a resultant/rank theory for the triple `(A_U, B_U, q)`; B31's width law is the sketched substitute |
| §6 (`:130–158`) — `A ≡ B(z²)^{−1} mod z^a`, pin-or-pay, `F=(u−a)/2` | **No** | the condition assumes `V_T ≡ 1 mod z^a`; killed coefficients are `A`'s, not `(q*A B)`'s | a weighted parity identity; pair-freeness constrains `A`, not `qA` |
| §7 (`:160–171`) — slack law, corner/overshoot | **No** (inherits §6) | same factorization `A(z)B(z²)` | as §6 |
| §§8–9 — gate, staircase, `a^*` | conditionally | `[P as marked]` + measured entry factors (`:173, 193, 281–288`) | a census for the general section (currently absent) |
| B149(i)/B151(i)–(ii) — interior-offset descent, free-branch row rank | **No** (offsets only) | `A_e, A_o, e_1, Res` are functions of `T` alone (`CHAIN.md:2901–2906, 2976–2982`) | same as §5 |
| B150(iii)–(iv) — good reduction, split-prime dichotomy | inherits | `[P as marked]`; priced by `Res(A_e,A_o)` | the char-0 statement it reduces |
| B129(a) — "general pairs cost only the fibre, no new census" | **No** | conditional on B129(b), retracted by B130 (`CHAIN.md:2277–2281`) | (A) regime-hypothesized extremality or (B) a section-free bound |
| B151(iii)–(iv) — terminal cells, conductor ≤ 256 | n/a (coordinate path) | `[P skeleton]`, fence at `CHAIN.md:2994` | `(K1)` for interior `j` at conductor ≤ 256, mass ≤ 128 |
