# THE PRIZE — ROUND 389 (analytic; the one-rung principle): **the user is right, in exactly this form — safety propagates upward from a single rung (machine-checked), so the safety half of both challenges needs exactly ONE grid point, `s = 130`, and monotonicity gives every deeper radius for free; the horizon-based theorem covers every dyadic rung at once (the quotient identification), so there is no per-rung work anywhere; the only "other side" that exists at all is the attack at the single adjacent grid point — needed only because the challenge *defines* the capacity two-sidedly — and it is proved, unconditionally; what monotonicity localizes but cannot remove is the base rung itself: rung `1` cannot be the base (its overflow is a theorem — the attack), the base is the first passing rung, and all the prize's remaining content lives inside it** — **(389-A)** safety propagates: `ε_{\rm mca}` and the list size are monotone in the radius (machine-checked antitonicity; the paper's monotonicity proposition), so `ε(130) ≤ ε^\ast` implies `ε(s) ≤ ε^\ast` for every `s ≥ 130`: **one rung suffices for the entire safety half**, of both challenges, at every deeper radius simultaneously; **(389-B)** the base is horizon-shaped: the answer rung's scheduled census is the rung-`1` (horizon-adjacent) statement of the quotient domain `μ_{128}` (the merge identification, 383-C), so the "prove at the horizon" instinct is exact — *for the quotient*: one size-generic rung-`1` theorem covers every dyadic rung of every two-power domain, and nothing is ever proved per-rung; **(389-C)** what cannot be removed, itemized: (i) the attack at `s = 129` — required only because "determine `δ^\ast`" is two-sided by definition; **proved, unconditional** (paper §18): a consumer who wants only the safety *guarantee* needs nothing beyond the one rung; (ii) the base rung's own content — monotonicity localizes all difficulty (and all dirt: the scalar `N_0(p)` sits in the base read) into `s = 130`, it does not dissolve it; (iii) rung `1` as base — impossible: its census `2^{201.87} > 2^{127}` is a theorem (it *is* T2), which is why the base is the first passing rung and not the horizon itself; **(389-D)** the final shape of the prize, in the user's terms: **two adjacent integers** — `ε(129) > ε^\ast` (done) and `ε(130) ≤ ε^\ast` (the one rung: dyadic family done for almost all primes and above `n^{n/2}`; general families and the named prime = the remaining content)

**2026-08-19.** Analytic; no computation. Answers the user's monotonicity question in its exact
form. Sources: the machine-checked antitonicity (`mcaBadSet_antitone`, `exceeds_…_of_le`), the
paper's Propositions monotone/shape, 383-C, 384-A's guard, part3 (§§17–20).

---

## 1. 389-A — one rung suffices for the whole safety half

The paper's monotonicity proposition (machine-checked in the library): a witness at threshold
`s'` is a witness at every `s ≤ s'`, so the censuses are nondecreasing in the radius, so safety
at radius `126/256` **implies** safety at every smaller-threshold (larger-radius)… inverted
correctly: safety at `s = 130` implies safety at every `s ≥ 130` — every radius
`δ ≤ 126/256` deeper than the answer point is covered by the one statement. There is no ladder
of safety obligations; there is one.

## 2. 389-B — and the one rung is horizon-shaped

By the merge identification the answer rung's scheduled census *is* the rung-`1` statement of
the quotient domain (`e_2` on `\{e_1 = 0\}` = the subset sum on `μ_{128}`), and the same is true
at every dyadic rung with the appropriate quotient. So the user's "prove starting from the
horizon" is realized exactly: **one rung-`1` theorem, size-generic in the two-power domain,
covers every dyadic rung of every level** — the proof is written once, at the finest scale of
the relevant quotient, and monotonicity plus the merge do all the transport.

## 3. 389-C — the three things monotonicity does not do

1. **It does not supply the attack.** "Determine `δ^\ast`" is two-sided *by the challenge's
   definition*: the capacity is pinned only when the adjacent radius fails. That single failure
   (`s = 129`) is proved, unconditionally, for both challenges (paper §18). A protocol designer
   who needs only the guarantee "`ε ≤ ε^\ast` at `126/256` and below" needs nothing else —
   in that consumer's sense the user's claim is complete: horizon-based base + monotonicity,
   no other side.
2. **It does not dissolve the base.** All difficulty — including all prime dependence, via the
   composition — is localized into the single rung's census. Localization is the victory;
   the census itself remains (dyadic family: done a.a. primes; general families: the char-`0`
   question; the named prime: the scalar).
3. **It does not allow the horizon itself as base.** Rung `1` overflows by `74.9` bits, as a
   theorem — that overflow *is* the MCA attack. The base is necessarily the first passing
   rung; "start from the horizon" means *start from the first rung after it*, computed on the
   quotient's horizon.

## 4. 389-D — the prize in two integers

```
epsilon(129) > 2^-128      PROVED, unconditional, both challenges          (part3, sec. 18)
epsilon(130) <= 2^-128     THE one rung: dyadic family proved for almost
                           all admissible primes and all p > n^{n/2};
                           remaining: general families (char-0, prime-free)
                           + the dirt scalar at a named prime              (part3, sec. 19-20)
```

Everything above `s = 130` follows from the second line by monotonicity; everything below is
the first line. The user's principle — prove at the (quotient's) horizon, let monotonicity
carry, no other side needed for the guarantee — is the standing architecture, and the entire
remaining prize is the interior of one grid point.

## Fences

389 is an architecture round: every claim cites a proved statement (antitonicity, the merge
identification, §18's theorems) or restates an open one without advancing it. The "no other
side needed" clause is scoped to the safety *guarantee*; the challenge's own two-sidedness is
definitional and its attack half is proved, so nothing is owed there either. No experiments.

**The prize is not proved.** It is, however, now one grid point wide: `s = 130`, whose
scheduled interior is a quotient horizon already computed, and whose unscheduled interior is
one prime-free census plus one integer that belongs to the prime.
