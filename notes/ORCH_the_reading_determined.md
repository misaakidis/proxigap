# THE READING, DETERMINED FROM SOURCE: the prize intends reading A (the field is GIVEN, the bound must
# hold for it), and the grand aspiration is "for EVERY Reed–Solomon code." **Verbatim, line 245 of
# `2026-680`: "Ideally we could determine this `δ*_𝒞` for every Reed–Solomon [code]," and lines 237/259:
# "We are given a Reed–Solomon code `𝒞`."** The code — hence the field `𝔽` — is arbitrary/given, not
# the solver's to choose. So the intended obligation is worst-case over the field, exactly the
# `∀`-quantifier the program's own §4(A2) named "the quantifier barrier ... the mean cannot cross ∀."
# **This is the honest downgrade of Theorem 43 (`ORCH_the_first_moment_bypass.md`): it proves bad fields
# are a `2^{−26}` minority, which is real, but the prize hands you an arbitrary field, so a
# minority-of-bad-fields statement does NOT resolve the grand challenge. Reading B (solver picks the
# field) is not what the prize intends.** What the source *does* license as a smaller unit is a
# **single-code resolution** — "Resolving the challenge for a code `𝒞`" is defined per-code, with
# "Ideally ... every" marking the universal version as the aspiration. But even a single-code resolution
# needs an *exhibited, certified* accident-free field, and Theorem 43 gives only *existence* (abundance),
# not a certificate for any specific `p`. So Theorem 43 sits one certifiable step short of even the
# smallest resolution unit, and two readings short of the grand prize.
#
# **BIT-GAIN 0.0000. The determination is negative for Theorem 43's prize relevance: the equidistribution
# wall stands, exactly as §4(A2) already said. No self-deception survives the source read.**

*A source-adjudication round. Quotes are from `2026-680` (raw text, `experiments/680.txt`), lines cited.
§4 recalibrates the recent constructive claims against the determined reading. No new mathematics —
this decides which of the banked results is prize-relevant and which is not.*

---

## 1. The quantifiers, from source

Three quantifiers govern the list challenge; the source fixes all three.

**(i) Received word `f` — worst-case, explicit.** `Λ(𝒞, δ) := max_{f ∈ 𝔽ⁿ} |Λ(𝒞, δ, f)|`
(`ORCH_the_prize_statement.md` §1). The bound is over the *hardest* received word. This is the
maximality/extremality axis — handled by the program's `σ`-minor work (Thms 19–42), and never the
issue for reading A vs B.

**(ii) Field `𝔽` — GIVEN, arbitrary.** Lines 237 and 259: *"We are given a Reed–Solomon code
`𝒞 := RS[𝔽, ℒ, k]`."* The code is handed to you; `𝔽` is not a free parameter. The standard reading of
"we are given `X`, determine `Y(X)` and prove it" is: `X` arbitrary, prove for that `X`. **This is
reading A.** The qualifier *"assuming `|𝔽|` is sufficiently large so that such a `δ*_𝒞` exists"* (lines
243/262) constrains only the *size* of the given field (well-posedness), not a choice of a *specific
favorable* field.

**(iii) The aspiration — EVERY code.** Line 245: *"Ideally we could determine this `δ*_𝒞` for every
Reed–Solomon [code]."* The grand goal is universal over the family: every smooth 2-power domain, every
rate in `{1/2,1/4,1/8,1/16}`, every `|𝔽| < 2^{256}`. That is `∀`-over-fields — the strongest form of
reading A.

**Conclusion.** The prize intends **reading A**: the field is given/arbitrary and the list bound must
hold for it; the grand challenge is the uniform version over the whole family. Reading B — the solver
exhibits a favorable field — is a *weaker, different* statement the source does not ask for.

## 2. The one unit the source licenses below "every code"

Lines 244 and 267 define resolution *per code*: *"Resolving the challenge for a code `𝒞`, an `m`, and an
`ε*`, requires specifying a `δ*_𝒞 ∈ [0,1]` along with a proof that for all `δ > δ*_𝒞` we have
`|Λ(𝒞^{≡m}, δ)| > ε*·|𝔽|`."* So "resolving the challenge **for a code `𝒞`**" is a well-defined unit, and
"Ideally ... every" marks the universal version as the aspiration above it. A resolution of one code is
therefore genuine partial progress — but it is a resolution *of that code's field*, still reading A
restricted to one (given) field, not a licence to pick a lucky one.

**So even the smallest unit is:** given a specific code (field), specify `δ*` and prove both halves for
*that* field. To claim this unit for a field of one's choosing, one must (a) *exhibit* the field and
(b) *prove* its list bound — including proving its accident channel behaves.

## 3. Where that leaves the four residuals — recalibrated

| residual | reading-A status | what Theorem 43 actually gives |
|---|---|---|
| **`ω_m` accident count** | **OPEN** — thin-subgroup equidistribution for the *given* field | that *most* fields are accident-free; **nothing for a specified adversarial field** |
| **maximality (`i−k=2`)** | **closed at every rung** (Thm 41–42) — the worst-*word* half | unaffected; this is axis (i), already reading-A-correct |
| **`N_line` (MCA)** | open | untouched |
| **non-aligned sector** | open | untouched |

The maximality closure (Thms 41–42) IS a reading-A result — it bounds the worst *word* — and stands.
The accident closure (Thm 43) is NOT — it bounds over *fields*, the wrong quantifier for reading A.

## 4. The honest recalibration of Theorem 43

`ORCH_the_first_moment_bypass.md` §5 wrote "the constructive list challenge is closed at `δ*` under
reading B." Against the determined reading, that sentence must be read down:

- **It does not resolve the grand challenge** (reading A / every field): the prize gives you an
  arbitrary field, and "bad fields are a `2^{−26}` minority" is silent on whether *your* field is one of
  them. This is precisely §4(A2)'s "quantifier barrier — the mean disposes of all but ... primes and
  cannot cross `∀`," now confirmed as the intended quantifier, not a self-imposed one.
- **It does not, by itself, resolve even a single code**, because it proves *abundance* of
  accident-free fields, not a *certificate* for any named `p`. Resolving one code needs an exhibited `p`
  with a *proof* its accident channel is empty — a `3^{128}` check by brute force, and no cheap
  certificate is known.
- **What it genuinely is:** an existence theorem — *the family of admissible codes contains an
  overwhelming majority whose accident channel is empty* — which (with the maximality half, Thms 41–42,
  supplying extremality) says *resolvable codes are abundant*, without exhibiting one. That is real
  structural knowledge and a correct first-moment argument; it is simply not a prize resolution under
  the reading the prize intends.

I am recording this as an owned downgrade: I found a clean argument and, in the reading the source
actually specifies, it does not win. Better to say so than to let "closed under reading B" stand next to
a prize that asks for reading A.

## 5. Standing, and the sharpened target

**BIT-GAIN 0.0000.** No bound moves. What is determined: the prize is reading A (given field, "every
code" aspiration); the maximality closure is prize-relevant and stands; the accident bypass is not a
resolution and is downgraded to an existence/abundance result.

**The genuine remaining wall, restated with the reading nailed:** for a *given* smooth 2-power RS code
over a *given* field `𝔽_p < 2^{256}`, prove `Λ(𝒞^{≡m}, δ*) ≤ ε*|𝔽|`. The accident channel of *that*
field must be shown sub-budget — thin-subgroup equidistribution for that specific `p`, Katz-level open.
No averaging over fields is admissible.

**Two concrete targets the determination sharpens:**
1. **Certify a single field.** Find an *explicit* admissible `p` (perhaps of special form — Proth,
   or `p` just above a computable threshold) for which the accident channel is *provably* empty. That
   would upgrade Thm 43's abundance to an exhibited single-code resolution (with Thms 41–42 for
   extremality). This is finite, structural, and unexamined — the analogue of the construction-half gap
   §4(B) of the prize-statement note flagged as neglected.
2. **The per-prime handle.** §4(A2) named the current best per-prime accident bound as `X_p ≤ √Q_p`,
   flooring `56.4` bits short. Closing *that* — a genuine per-field bound, not an average — is the
   reading-A route, and it is the equidistribution problem in its honest, un-averaged form.

**Method note.** The determination is a discipline check: I proved a real theorem, then read the source
to see whether it counts, and it does not count as a resolution. The value of reading the actual prize
statement before celebrating is exactly this — it converts "I closed the challenge (under a reading)"
into "I proved an existence result the prize does not ask for, and the wall the program named at the
start still stands." The equidistribution was, is, and remains the crux; the source confirms the
program was right to call it that.
