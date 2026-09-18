r"""
NS1007k -- THE INFORMATION-THEORETIC OPTIMUM OF THE DATA-AVAILABILITY PROTOCOL, in the three worlds in which
           the question has an answer.

Runtime under 1 s.  Stdlib only.  Parameters of ns1007i: n = 2^20, rate 1/4 (kappa = 2^18), 64-bit symbols,
lambda = 128, the rung a* = 8193 (an input).  STANDING ASSUMPTION: the program is proved.

"Information-theoretic" = against an unbounded producer.  What is achievable depends on ONE modelling question:
is the word FIXED before the client's coins exist?

WORLD 1 -- NOTHING IS ASSUMED.  An unbounded producer equivocates on anything it has not been made to reveal, and a
    header shorter than the data binds nothing (pigeonhole; fence F3, P + C >= H).  Sampling is meaningless: the
    optimum is to READ THE DATA, H = kappa * 64 bits, and it is attained bit for bit by the crystalline opening
    (CRYSTALLINE_IT_LIMIT, (L) with equality).  Zero coins, zero error.  This is the full-data role, and it is
    the only information-theoretically optimal protocol that needs no model.

WORLD 2 -- THE WORD IS A FIXED ORACLE (the network cannot equivocate; every hash below is REPLACED by this
    assumption).  Then the whole of ns1007i is information-theoretic:
      samples        s >= lambda / log2(1/rho) = 64 [P, any scheme];  the protocol: 66  (the rung).
      bits / sample  only SYMBOLS are read: (k / tau) * 2^tau * 64.  The best arity is tau = 1 or 2 -- 2 560 bits -- and
                     NOT the tau = 4 that is best once hashes are paid for (5 120 here, 15 360 with them).
      client total   66 * 2 560 bits = 21.1 kB.
      coins          the challenges must come AFTER the oracle is fixed: k / tau rounds of public coins.
      lower bound on bits / sample: one symbol (64 bits) is trivial; nothing better is known to me, and
                     constant-query proximity proofs exist asymptotically.  The log-factor -- 40 symbols against 1 --
                     is the open part of the optimum, and it belongs to the proximity test, not to this program.

WORLD 2', NON-INTERACTIVE AND STILL INFORMATION-THEORETIC.  Possible only if the producer writes down the answer
    to EVERY challenge in advance and the client picks beta privately (a proximity proof in the PCP sense;
    ns1007j N1 is the degenerate case |B| = 2).  Per round the oracle grows by |B| / 2^tau and the error is
    |Bad| / |B|.  AT THE RUNG THE BAD SET IS NOT SMALL: delta* is DEFINED by |Bad| <= 2^-128 |F|, which for a 256-bit
    field allows 2^128 bad challenges -- no enumerable B dominates it.  So:
        [D]  the rung and information-theoretic non-interaction are INCOMPATIBLE.  Sitting at capacity needs a
             challenge space too large to write down; writing the challenges down forces a retreat to a radius
             where |Bad| = poly(n), i.e. toward Johnson and its 2x in samples.
    With |B| = 2^10 n and one enumerated round the oracle is already 2^28 times the word.

WORLD 3 -- THE ORACLE IS REALISED COMPUTATIONALLY (ns1007i/j as built).  Hash paths are added to every symbol:
    tau = 4, 15 360 bits / sample, 126.7 kB; non-interaction by Fiat-Shamir or the digest of ns1007j ([C]).

THE ANSWER IN ONE TABLE (asserted):
        world                     client reads        coins            assumption
        1  nothing assumed        2 097 152 bytes     none             none                 OPTIMAL, zero gap
        2  fixed oracle              21 120 bytes     k/tau rounds     non-equivocation     samples within 3; bits/sample open
        3  computational            126 720 bytes     derived          hash or Ring-SIS     6.0x world 2: the price of the oracle
"""
from math import log2, ceil

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

k, L, lam, a_star, rate_log = 20, 64, 128, 8193, 2
n = 1 << k; kappa = n >> rate_log; rho = 2.0 ** -rate_log
H = kappa * L
s_floor = ceil(lam / rate_log); s_rung = ceil(lam / -log2(rho + a_star / n))
sym = lambda tau: (k // tau) * (1 << tau) * L
full = lambda tau, h=256: sum(max(0, k - (j + 1) * tau) * h + (1 << tau) * L for j in range(k // tau))

print("world 1")
check("read the data: H = kappa * 64 bits = 2 097 152 bytes", H // 8 == 2097152)
print("world 2")
check("samples: floor 64, protocol 66", (s_floor, s_rung) == (64, 66))
check("symbols only: tau = 1 and 2 cost 2 560 bits, tau = 4 costs 5 120 -- the best arity CHANGES when hashes are dropped",
      (sym(1), sym(2), sym(4)) == (2560, 2560, 5120) and min((1, 2, 4), key=full) == 4 and min((1, 2, 4), key=sym) in (1, 2))
w2 = s_rung * sym(2) // 8
check("client total 21 120 bytes", w2 == 21120)
check("the open factor: 40 symbols per sample against a trivial bound of 1", sym(2) // L == 40)
print("world 2'")
check("at the rung a 256-bit field admits 2^128 bad challenges; one enumerated round at |B| = 2^10 n is 2^28 words",
      256 - 128 == 128 and (10 + k) - 2 == 28)
print("world 3")
w3 = s_rung * full(4) // 8
check("126 720 bytes, 6.0x world 2", w3 == 126720 and abs(w3 / w2 - 6.0) < 0.01, f"{w3 / w2:.2f}x")
check("and world 1 is 99x world 2: sampling buys two orders of magnitude, the oracle costs most of one",
      round(H / 8 / w2) == 99)

print()
print("PASS" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
