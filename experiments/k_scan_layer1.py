#!/usr/bin/env python3
"""Strategy-deciding k-scan (results in notes/HANDOFF addendum / commit):
per-class constants |F_k(J;J')|/p^{k-1/2} at k = 3, 4, 5 over non-paired
selection-allowed 2k-tuples.

MEASURED (d=28/p=1009 and d=62/p=4093, 120-200 tuples per k):
  k=3: max 3.0/3.1   k=4: max 5.9/3.3   k=5: max 9.6/4.7
  => C^k with C ~ 1.35-1.6, FLAT — far inside the tilted-Halasz
  assembler's 16^k absorption; sqrt-cancellation scale p^{k-1/2} holds
  at every k.

CONSEQUENCE (the strategy correction): (V) has poly slack, so the seed at
k=3 is ALREADY (V)-satisfied by the s^{18/5} theorem (even s^{11/3}); the
binding frontier is K-UNIFORMITY of Layer 1 (monodromy package + Goursat +
FKM Prop 1.1 with 2k factors — all k-independent inputs, constants
measured ~1.5^k) and then the K-UNIFORM Layer-2 mixing. Grinding the seed
exponent below s^{7/2} is a publishable side quest, not the prize path.
"""
# (measurement code preserved in commit history; re-run via git log -p)
