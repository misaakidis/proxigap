import json, math
from fractions import Fraction
d=json.load(open('/tmp/claude-0/-home-user-proxigap/6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/pte_pair_census_CHECKPOINT.json'))
C=math.comb

rows=[]
for key,c in sorted(d.items()):
    n,q,t,D,B = c['n'],c['q'],c['t'],c['D'],c['n']//c['D']
    npairs = C(n,t)*C(n-t,t)                     # ORDERED disjoint (A,B) candidate pairs
    for ps,val in c['per_prime'].items():
        p=int(ps); r=val.get('r12',{})
        sp=r.get('n_sporadic_pairs'); bl=r.get('n_block_pairs')
        if sp is None: continue
        A = Fraction(npairs, p**q)               # the one-line model
        frac_pred = float(A/(A+bl)) if (A+bl)>0 else 0.0
        rows.append(dict(cell=key,n=n,q=q,t=t,D=D,B=B,p=p,sp=sp,bl=bl,
            A=float(A), lgA=float(math.log2(A)) if A>0 else -999,
            ratio=(sp/float(A) if A>0 else float('inf')),
            frac_obs=r.get('sporadic_fraction_float'), frac_pred=frac_pred,
            lam=r.get('lambda_max'), pred=r.get('predicted_lambda_max'),
            qtm1 = (q==t-1)))

print("MODEL:  E[#sporadic ordered pairs]  =  C(n,t)*C(n-t,t) / p^q      (row-simultaneity, one factor 1/p per syndrome row)")
print()
hdr=f"{'cell':14s} {'p':>6s} {'q':>3s} {'t':>3s} {'B':>3s} | {'model A':>12s} {'log2 A':>8s} | {'obs sporadic':>13s} {'obs/A':>8s} | {'frac obs':>8s} {'frac pred':>9s} | q=t-1"
print(hdr); print('-'*len(hdr))
for r in rows:
    print(f"{r['cell']:14s} {r['p']:6d} {r['q']:3d} {r['t']:3d} {r['B']:3d} | {r['A']:12.4g} {r['lgA']:8.2f} |"
          f" {r['sp']:13d} {r['ratio']:8.3f} | {r['frac_obs']:8.4f} {r['frac_pred']:9.4f} | {'YES' if r['qtm1'] else ''}")

print()
print("=== COLLAPSE CRITERION:  sporadics vanish  <=>  A = C(n,t)C(n-t,t)/p^q  < 1 ===")
bad=0
for r in rows:
    pred_zero = r['A']<1
    obs_zero  = r['sp']==0
    if pred_zero!=obs_zero:
        bad+=1
        print(f"   MISMATCH {r['cell']} p={r['p']}: A={r['A']:.4g} sp={r['sp']}")
print(f"   agreement: {len(rows)-bad}/{len(rows)} cells")
print()
print("=== the FRENKEL puzzle cells (q = t-1) ===")
for r in rows:
    if r['qtm1']:
        print(f"   {r['cell']:12s} p={r['p']:5d}  n={r['n']:3d} t={r['t']:2d} q={r['q']:2d} :"
              f"  A = 2^{r['lgA']:8.2f} = {r['A']:.4g}   observed sporadic = {r['sp']:8d}"
              f"   frac {r['frac_obs']:.4f} (pred {r['frac_pred']:.4f})")
print()
print("=== prize point ===")
n=2**20; q=4096; lgp=256
for t in [8192, 262128, 520192]:
    lgN = (math.lgamma(n+1)-math.lgamma(t+1)-math.lgamma(n-t+1))/math.log(2)
    lgN2= (math.lgamma(n-t+1)-math.lgamma(t+1)-math.lgamma(n-2*t+1))/math.log(2)
    print(f"   t={t:7d}: log2[C(n,t)C(n-t,t)] = {lgN+lgN2:12.1f} ;  q*log2 p = {q*lgp} ;  log2 A = {lgN+lgN2-q*lgp:12.1f}")
