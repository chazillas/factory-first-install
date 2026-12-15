import pandas as pd, numpy as np, json, hashlib
from sklearn.metrics import roc_auc_score
from pathlib import Path
assert hashlib.sha256(Path('locked.csv').read_bytes()).hexdigest()==json.loads(Path("lock.json").read_text())['sha256']['locked.csv']
l=pd.read_csv("locked.csv")
o=pd.read_csv("outcomes.csv")
d=l.merge(o,on=['seed','variant','hour'],validate="one_to_one",suffixes=('_forecast',''))
assert len(d)==len(l)==len(o)
eps=1e-6
def results(v,guard=False):
    x=d[d.variant==v].copy()
    n=len(x)
    y=x.waiting.to_numpy()>=2
    flag=x.risk.to_numpy()>=.5
    table={k:x[[k+'1',k+'2']].to_numpy() for k in 'moved gain downstream urgent urgent_hours care_later downstream_later later strict'.split()}
    if guard:
        block=table['care_later']>0
        for arr in table.values():arr[block]=0
    win=table['strict']
    safe=win*table['gain']
    opp=win.any(axis=1)
    def best(arr):return np.where(arr.max(axis=1)>eps,1+arr.argmax(axis=1),0)
    picks={'usual':np.zeros(n,int),'rule':x.rule.to_numpy(),'ai':x.ai.to_numpy(),'positive':x.positive.to_numpy(),'oracle':best(safe),'unrestricted':best(table['gain']),'withheld':np.where(x.ai==-1,x.positive,0)}
    ans={}
    val={}
    for policy,a in picks.items():
        chosen=a>0
        m={k:np.where(chosen,z[np.arange(n),np.maximum(0,a-1)],0) for k,z in table.items()}
        g=m['gain']
        val[policy]=g
        ans[policy]=dict(proposed=chosen.sum(),first=(a==1).sum(),second=(a==2).sum(),abstain=(a==-1).sum(),moved=m['moved'].sum(),noop=(chosen&(m['moved']==0)).sum(),nonpositive=(chosen&(g<=eps)).sum(),positive=(g>eps).sum(),worse=(g< -eps).sum(),strict=m['strict'].sum(),missed=(opp&(m['strict']==0)).sum(),net=g.sum(),mean=g.mean(),recovery=g.sum()+m['downstream'].sum(),downstream=m['downstream'].sum(),urgent_cases=(m['urgent']>0).sum(),urgent_episodes=m['urgent'].sum(),urgent_hours=m['urgent_hours'].sum(),later=m['later'].sum(),displaced_cases=((m['care_later']+m['downstream_later']+m['later'])>0).sum())
    stats={'eligible':n,'at_least_two':y.sum(),'flagged':flag.sum(),'tp':(flag&y).sum(),'auc':roc_auc_score(y,x.risk) if 0<y.sum()<n else None,'precision':y[flag].mean() if flag.any() else None,'recall':flag[y].mean() if y.any() else None,'strict_available':opp.sum(),'policies':ans}
    if v=='base' and not guard:
        rng=np.random.default_rng(184)
        idx=rng.integers(n,size=(5000,n),dtype=np.int32)
        for k in ('usual','rule','positive'):
            diff=val['ai']-val[k]
            stats['ai_minus_'+k]=[diff.mean(),*np.quantile(diff[idx].mean(axis=1),[.025,.975])]
        stats['no_strict_among_ai']=int((x.ai.to_numpy()>0).sum()-ans['ai']['strict'])
        stats['oracle_by_decision']={k:int((opp&(x.ai.to_numpy()==a)).sum()) for a,k in [(-1,'abstain'),(0,'keep'),(1,'first'),(2,'second')]}
    return stats
res={v:results(v) for v in ['base','late','p6']}
res['protected']=results('base',True)
res['matched_with_base']={v:len(d[d.variant=='base'].merge(d[d.variant==v],on=['seed','hour'])) for v in ['late','p6']}
Path('metrics.json').write_text(json.dumps(res,indent=2,default=lambda a:a.item(),allow_nan=False)+'\n')
print(d[d.ai>0].to_string(index=False))
