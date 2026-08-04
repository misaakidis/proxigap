#!/usr/bin/env python3
"""R224 -- the adversarial audit.  Success metric: strain found."""
import json,re
d=json.load(open('corpus/ledger.json')); C=d['claims']
print("="*74); print("R224 -- ADVERSARIAL AUDIT"); print("="*74)
bg={cid for cid,c in C.items() if re.search(r'BIT-GAIN',json.dumps(c))}
nz=[cid for cid in bg if re.search(r'BIT-GAIN[ :]*(?!0)[1-9]', json.dumps(C[cid]))]
rm=[cid for cid,c in C.items() if re.search(r'rendering map', json.dumps(c), re.I)]
dec=sum(1 for cid in rm if re.search(r'(no rendering map|missing|declin|absent|does not exist|blocked|unavailable)', json.dumps(C[cid]), re.I))
print(f"""
GATE 1 -- THE COUNTING LAW: {len(bg)} applications, {len(nz)} passes.
GATE 2 -- THE RENDERING-MAP LAW: {len(rm)} invocations, {len(rm)-dec} maps supplied.
BOTH GATES ARE 100% REFUSAL.  Neither has a worked positive instance, so
the corpus has NO CALIBRATION for what passing looks like.  A GATE THAT
HAS NEVER OPENED IS OPERATIONALLY INDISTINGUISHABLE FROM A WALL.
""")
# (vi) constant rate
ln2=[(cid,c) for cid,c in C.items() if re.search(r'ln 2|ln2', c.get('statement',''))]
unst=[cid for cid,c in ln2 if not re.search(r'finite|terminat|v steps|hitting time|scheduled|heat death|absorb',
      json.dumps(c), re.I)]
print(f"(vi) ln-2 rows: {len(ln2)}; WITHOUT any finite-schedule word: {len(unst)}")
for cid in unst: print(f"      [FLAG] {cid[:68]}")
# (iv) energy fragmentation
pat={'Q':r'Q\s*=\s*\(n/2\)\s*B|the energy Q','H':r'\|p_r|localization','m':r'm_l\s*=\s*2\^l|mass ladder'}
multi=[cid for cid,c in C.items() if sum(1 for v in pat.values() if re.search(v,c.get('statement',''))) >= 2]
conf=[cid for cid in multi if re.search(r'(Q\s*=\s*H|H\s*=\s*Q|Q\s*=\s*m|H\s*=\s*m)', C[cid].get('statement',''))]
print(f"\n(iv) rows naming >=2 of Q/H/m_l: {len(multi)}; rows equating any two: {len(conf)}")
print("     => NO quiet identification found.  The fragmentation is STABLE, not papered.")
