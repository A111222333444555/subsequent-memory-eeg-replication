import os,json,numpy as np,pandas as pd
from scipy import stats
from _config import DATA_DIR
R=[json.loads(x) for x in open(os.path.join(DATA_DIR,'004706_results.jsonl'),encoding='utf-8') if x.strip()]; v=pd.DataFrame([r for r in R if 'D_theta' in r]); print(v[['sub','D_theta','D_alpha','n_trials','n_recalled','n_bad','n_drop']].sort_values('D_theta').to_string(index=False))
for b in ['theta','alpha']:
 x=v['D_'+b].values; ps=[]; means=[]
 for i in range(len(x)):
  y=np.delete(x,i); tt=stats.ttest_1samp(y,0,alternative='greater' if b=='theta' else 'less'); ps.append(tt.pvalue); means.append(y.mean())
 print(b,'leave-one-out mean range',round(min(means),4),round(max(means),4),'p range',round(min(ps),4),round(max(ps),4),'any sig<.025?',any(p<.025 for p in ps))
print('theta sign test',stats.binomtest(int((v.D_theta>0).sum()),len(v),.5,alternative='greater').pvalue,'alpha sign',stats.binomtest(int((v.D_alpha<0).sum()),len(v),.5,alternative='greater').pvalue)
print('winsor/' , np.sort(v.D_theta.values).round(3))