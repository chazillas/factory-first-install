"""Independent held-out replay. Run only after decision lock. Python 3, no fitting."""
from pathlib import Path
import hashlib,json,csv,heapq,math
EPS=1e-6
for name,h in json.loads(Path('lock.json').read_text())['sha256'].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h
fixed={(int(x['seed']),x['variant']):x for x in csv.DictReader(open('locked.csv'))}
def opens(t,end):
    d=math.floor(t/24)*24
    return d+8 if t<d+8 else d+32 if t>=d+end else t
def service(s,w,end):
    cutoff=math.floor(s/24)*24+end
    return s+w if s+w<=cutoff else cutoff if s+w<=cutoff+.0001 else s+w+32-end
def replay(data):
    key=(data['n'],data['variant'])
    rec=fixed.pop(key)
    r=data['rows']
    t=data['t']
    assert t==int(rec['hour']) and len(r)==600
    end=20 if key[1]=='late' else 18
    priority=6 if key[1]=='p6' else 12
    ix=range(600)
    # rows contain [ready, care start/end, next start/end, urgent, complexity, exceptions]
    order=sorted(ix,key=lambda i:(r[i][0]-priority*r[i][5],r[i][0],i))
    beds=[0.]*20
    for i in order:
        a,b,c,d,e,u,k,ex,ey=r[i]
        s=max(a,beds[0])
        z=s+(25*(.82+.18*k)+4.8*ex)
        assert abs(s-b)<EPS and abs(z-c)<EPS
        heapq.heapreplace(beds,z)
    starts=sorted(order,key=lambda i:r[i][1])
    assert sum(a[1]<=t<a[2] for a in r)==int(rec['occupied'])
    assert not any(a[0]<=t<a[1] for a in r)
    due=sorted((a[0],i) for i,a in enumerate(r) if t<a[0]<=t+1)
    assert len(due)==int(rec['due']) and due[0][0]>=t+.25 and data['targets']==[x[1] for x in due[:2]]
    wt=sum(a[0]<=t+1<a[1] for a in r)
    def onward(finish,baseline=False):
        ready=[c+6 for c in finish]
        queue=sorted(ix,key=lambda i:(ready[i]-12*r[i][5],ready[i],i))
        slots=[0.]*4
        delay=[0.]*600
        later=0
        for i in queue:
            a,b,c,d,e,u,k,ex,ey=r[i]
            s=opens(max(ready[i],slots[0]),end)
            z=service(s,1.4*(.82+.18*k)+3.6*ey,end)
            heapq.heapreplace(slots,z)
            if baseline or min(s,d)<=t:
                assert abs(s-d)<EPS and abs(z-e)<EPS
            delay[i]=(s-ready[i])-(d-(c+6))
            later+=int(z>e+EPS)
        return delay,later
    onward([x[2] for x in r],True)
    def alt(target):
        when,ref=r[target][:2]
        if ref<=when+EPS or sum(x[1]<=when<x[2] for x in r)==20:
            return [0]*9
        # Insert the target behind starts already due at the same time.
        line=[i for i in starts if i!=target]
        line.insert(sum(r[i][1]<=when for i in line),target)
        cap=[0.]*20
        rd=[0.]*600
        finish=[0.]*600
        for i in line:
            a,b,c=r[i][:3]
            s=max(cap[0],when if i==target else b)
            assert s>=a-EPS and (i!=target or abs(s-when)<EPS)
            rd[i]=s-b
            finish[i]=c+rd[i]
            heapq.heapreplace(cap,finish[i])
        assert rd[target]<-EPS
        dw,later=onward(finish)
        uc=[max(0,rd[i])+max(0,dw[i]) for i in ix if r[i][5]]
        net=-sum(rd)-sum(dw)
        slower=sum(v>EPS for v in rd)
        more=sum(v>EPS for v in dw)
        strict=int(net>EPS and not (slower or more or later))
        return [1,net,sum(dw),sum(u>EPS for u in uc),sum(uc),slower,more,later,strict]
    return [*key,t,wt,*alt(due[0][1]),*alt(due[1][1])]
cols='moved gain downstream urgent urgent_hours care_later downstream_later later strict'.split()
with open('outcomes.csv','w') as dest:
    out=csv.writer(dest,lineterminator='\n')
    out.writerow(['seed','variant','hour','waiting']+[c+str(i) for i in [1,2] for c in cols])
    for shard in [4001,5001]:
        for line in open(f'reveal{shard}.ndjson'):
            values=replay(json.loads(line))
            out.writerow([round(x,9) if isinstance(x,float) else x for x in values])
assert not fixed
print('All held-out schedules, targets, onset times, outcomes and lock checks verified.')
