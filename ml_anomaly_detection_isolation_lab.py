"""Detect anomalies with z-scores, IQR fences and a simple isolation-depth score."""
import random,statistics
def zscore_flags(data,thr=2.5):
    m,s=statistics.mean(data),statistics.pstdev(data) or 1
    return [(x,(x-m)/s) for x in data if abs((x-m)/s)>thr]
def iqr_flags(data):
    q=statistics.quantiles(data,n=4); iqr=q[2]-q[0]; lo,hi=q[0]-1.5*iqr,q[2]+1.5*iqr
    return [x for x in data if x<lo or x>hi],(lo,hi)
def isolation_depth(point,data,rng,depth=0):
    if len(data)<=1 or depth>12: return depth
    lo,hi=min(data),max(data)
    if lo==hi: return depth
    split=rng.uniform(lo,hi); side=[x for x in data if (x<=split)==(point<=split)]
    return isolation_depth(point,side,rng,depth+1)
def isolation_scores(data,trees=60):
    rng=random.Random(11); scores={}
    for x in data: scores[x]=sum(isolation_depth(x,data,rng) for _ in range(trees))/trees
    return sorted(scores.items(),key=lambda kv:kv[1])
def main():
    rng=random.Random(1); data=[round(rng.gauss(50,5),1) for _ in range(40)]+[95.0,8.0,88.5]
    print("Data points:",len(data))
    print("Z-score anomalies:",[(x,round(z,2)) for x,z in zscore_flags(data)])
    flags,fences=iqr_flags(data); print("IQR fences:",tuple(round(f,1) for f in fences),"anomalies:",flags)
    print("Most isolated (lowest depth):",[(x,round(s,2)) for x,s in isolation_scores(data)[:5]])
if __name__=="__main__": main()
