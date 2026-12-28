import os,pandas as pd,numpy as np
from scipy import stats
from _config import DATA_DIR
d=pd.read_csv(os.path.join(DATA_DIR,'full230_results.csv')); v=d[d.D_theta.notna()].copy(); print('valid',len(v),'all',len(d)); print(v[['n_trials','n_recalled','n_bad','n_drop']].describe().round(2).to_string())
for b in ['theta','alpha']:
 x=v['D_'+b].dropna().values; n=len(x); se=x.std(ddof=1)/np.sqrt(n); ci=stats.t.interval(.95,n-1,loc=x.mean(),scale=se); tt=stats.ttest_1samp(x,0); alt=stats.ttest_1samp(x,0,alternative='greater' if b=='theta' else 'less'); print('\n'+b, 'n',n,'mean',round(x.mean(),4),'SD',round(x.std(ddof=1),4),'SE',round(se,4),'dz',round(x.mean()/x.std(ddof=1),4),'CI',tuple(round(float(q),4) for q in ci)); print('pos',int((x>0).sum()),'neg',int((x<0).sum()),'two-sided t,p',tt.statistic,tt.pvalue,'one-sided directional p',alt.pvalue)
print('\nexcluded',d[d.get('excluded',False)==True][['sub','nbad','ndrop','bt']].to_dict('records')); print('errors',d[d.get('error').notna()==True][['sub','error']].to_dict('records'))