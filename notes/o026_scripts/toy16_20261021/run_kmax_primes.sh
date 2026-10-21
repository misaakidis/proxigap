#!/bin/bash -e
# triple bound at several primes: sum over the 560 triples of kmax(tau)
for P in 17 97 113 193 257 65537 202001 262337; do
  G=$(python3 -c "
p=$P
for h in range(2,p):
    g=pow(h,(p-1)//16,p)
    if pow(g,8,p)!=1: print(g); break")
  while read a b c n; do ./toy16_triple_bound $P $G $a $b $c | sed "s/$/ orbit $n/"; done < orbits.txt > kmax_$P.txt
  python3 -c "
tot=0;h={}
for l in open('kmax_$P.txt'):
    w=l.split();k=int(w[w.index('kmax')+1]);n=int(w[-1]);tot+=k*n;h[k]=h.get(k,0)+n
print($P,'sum',tot,'bound',tot/10,'sqrt',round($P**0.5,2),h)" >> kmax_primes_summary.txt
done
echo done >> kmax_primes_summary.txt
