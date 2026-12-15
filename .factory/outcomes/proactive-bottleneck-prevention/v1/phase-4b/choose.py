"""Predict from frozen decision snapshots. No outcome file is read."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[k]='1'
import hashlib,json
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier as Classifier, HistGradientBoostingRegressor as Regressor
from pathlib import Path
def read(prefix,shards):
    return [json.loads(line) for i in shards for line in Path(f'{prefix}{i}.ndjson').read_text().splitlines()]
a=read('train',[1,2001])
b=read('blind',[4001,5001])
assert max(x['n'] for x in a)<=4000<min(x['n'] for x in b)
assert all(set(x)=={'n','variant','t','f'} for x in b)
names=list(a[0]['f'])
assert all(list(x['f'])==names for x in a+b)
def inputs(rows):
    common=np.array([list(x['f'].values()) for x in rows])
    options=np.array([list(x['f'].values())+[j]+[x['f'][s+str(j)] for s in ('eta','urgent','medical')] for x in rows for j in range(2)])
    return common,options
X,Z=inputs(a)
T,V=inputs(b)
args=dict(max_iter=100,max_leaf_nodes=9,learning_rate=.06,min_samples_leaf=30,l2_regularization=2,random_state=184,early_stopping=False)
risk=Classifier(**args).fit(X,[x['y'] for x in a]).predict_proba(T)[:,1]
labels=np.array([x['labels'] for x in a]).reshape(-1,3)
gain=Regressor(**args).fit(Z,labels[:,0]).predict(V).reshape(-1,2)
win,bad=[Classifier(**args).fit(Z,labels[:,i]).predict_proba(V)[:,1].reshape(-1,2) for i in (1,2)]
decisions=[]
for i,x in enumerate(b):
    f=x['f']
    j=int(gain[i].argmax())
    positive=j+1 if gain[i,j]>0 else 0
    reason='keep' if not positive else ('verify-displacement' if bad[i,j]>.10 else 'verify-low-win' if win[i,j]<.10 else 'advance')
    action=-1 if reason.startswith('verify') else positive
    rule=int(f['occ']+f['arrivals']>20)
    decisions.append([x['n'],x['variant'],x['t'],f['occ'],f['arrivals'],risk[i],*gain[i],*win[i],*bad[i],rule,positive,action,reason,'excess-demand' if rule else 'check-hidden-constraints'])
df=pd.DataFrame(decisions,columns='seed variant hour occupied due risk gain1 gain2 win1 win2 harm1 harm2 rule positive ai rationale pressure'.split())
assert not df.duplicated(['seed','variant']).any()
df.to_csv('locked.csv',index=False,float_format='%.9g')
def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
lock={'training_cases':len(a),'training_by_option':{'count':len(labels),'strict':int(labels[:,1].sum()),'displaced':int(labels[:,2].sum())},'eligible':df.variant.value_counts().to_dict(),'features':names,'sha256':{p:digest(p) for p in ['hospital-sim.ts','generate.mjs','choose.py','train1.ndjson','train2001.ndjson','blind4001.ndjson','blind5001.ndjson','locked.csv']}}
Path('lock.json').write_text(json.dumps(lock,indent=2)+'\n')
print(df.groupby(['variant','rationale']).size())
print(lock)
