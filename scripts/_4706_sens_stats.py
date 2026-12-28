import os,json,numpy as np,pandas as pd
from scipy import stats
from _config import DATA_DIR
R=[json.loads(x) for x in open(os.path.join(DATA_DIR,'004706_results.jsonl'),encoding='utf-8') if x.strip()]; v=pd.DataFrame([r for r in R if 'D_theta' in r]); e=json.load(open(os.path.join(DATA_DIR,'004706_excluded7_sensitivity_D.json'))); a=pd.concat([v,pd.DataFrame(e)],ignore_index=True); print('n',len(a))
for b,alt in [('theta','greater'),('alpha','less')]:
 x=a['D_'+b].values; n=len(x); sd=x.std(ddof=1); se=sd/np.sqrt(n); ci=stats.t.interval(.95,n-1,loc=x.mean(),scale=se); tt=stats.ttest_1samp(x,0,alternative=alt); print(b,'mean',round(x.mean(),4),'sd',round(sd,4),'dz',round(x.mean()/sd,4),'CI',tuple(round(q,4) for q in ci),'p',round(tt.pvalue,4))
print(a[['sub','n_bad','D_theta','D_alpha']].tail(7).round(4).to_string(index=False))
# leave one out on all32 theta p
ps_=[]; ms=[]
for i in range(len(a)):
 y=np.delete(a['D_theta'].values,i); ps_.append(stats.ttest_1samp(y,0,alternative='greater').pvalue); ms.append(y.mean())
print('all32 theta LOO p range',round(min(ps_),4),round(max(ps_),4),'any>0.025',sum(q>=.025 for q in ps_))