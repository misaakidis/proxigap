"""Resume test for star_count.c: a mid-size toy lattice (dimension 40) is enumerated once without interruption and once with
repeated SIGTERM + restart; the total node and leaf counts must be identical.  Usage: python3 star_resumetest.py   (~2-4 min)
"""
import subprocess, random, os, time, tempfile, shutil, signal
FPLLL="/nix/store/xxxrfv3339lxi0dysnfrm3fhdy1xr5hd-fplll-5.5.0/bin/fplll"; S=FPLLL.rsplit('/bin',1)[0]+"/share/fplll/strategies/default.json"
n=40; here=os.path.dirname(os.path.abspath(__file__)); exe="/tmp/star_count_r"
subprocess.check_call(["gcc","-O3","-march=native","-fopenmp","-DN=%d"%n,"-o",exe,os.path.join(here,"star_count.c"),"-lm"],stderr=subprocess.DEVNULL)
from math import gcd
import re
random.seed(7); d=tempfile.mkdtemp()
for bits in range(112,60,-3):                      # shrink the modulus until the tree is large enough to be interrupted
    q=random.getrandbits(bits)|1; w=[random.randrange(1,q) for _ in range(n)]
    while gcd(w[0],q)!=1: w[0]+=1
    inv=pow(w[0],-1,q); rows=[[q]+[0]*(n-1)]+[[(-w[i]*inv)%q]+[1 if j==i else 0 for j in range(1,n)] for i in range(1,n)]
    open(d+"/b.txt","w").write('['+'\n'.join('['+' '.join(map(str,v))+']' for v in rows)+']\n')
    open(d+"/r.txt","w").write(subprocess.check_output([FPLLL,"-a","bkz","-b","20","-s",S,d+"/b.txt"]).decode())
    line=subprocess.check_output([exe,"est",d+"/r.txt","200000"]).decode().splitlines()[1]
    lg=float(re.search(r"2\^([0-9.]+)",line).group(1))
    if lg>=29.0: print("modulus bits %d: %s"%(bits,line)); break
def totals(out):
    nd=lv=0; jobs=0
    for line in open(out+"/done.log"):
        if line.startswith("J"): p=line.split(); nd+=int(p[2]); lv+=int(p[3]); jobs+=1
    return jobs,nd,lv
t0=time.time(); subprocess.check_call([exe,"run",d+"/r.txt",d+"/A","3","200"]); ta=time.time()-t0; A=totals(d+"/A")
print("uninterrupted: %d jobs, %d nodes, %d leaves, %.0f s"%(A+(ta,)))
stops=0
while True:
    p=subprocess.Popen([exe,"run",d+"/r.txt",d+"/B","3","200"])
    try: p.wait(timeout=max(2.0,ta/6)); break
    except subprocess.TimeoutExpired: p.send_signal(signal.SIGTERM); p.wait(); stops+=1
B=totals(d+"/B"); left=[f for f in os.listdir(d+"/B") if f.startswith("inflight")]
print("interrupted %d times: %d jobs, %d nodes, %d leaves; leftover checkpoint files: %d"%((stops,)+B+(len(left),)))
print("RESUMETEST", "PASSED" if (A==B and not left and stops>=2) else "FAILED"); shutil.rmtree(d)
