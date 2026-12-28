import json, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
d=Path(__file__).parent/'data'
p=pd.read_csv(d/'full230_results.csv'); v=p[p.D_theta.notna()]; print('PEERS n=',len(v)); print('theta',v.D_theta.mean(),stats.ttest_1samp(v.D_theta,0,alternative='greater').pvalue); print('alpha',v.D_alpha.mean(),stats.ttest_1samp(v.D_alpha,0,alternative='less').pvalue)
r=[json.loads(x) for x in open(d/'004706_results.jsonl') if x.strip()]; v=[x for x in r if 'D_theta' in x]; print('004706 n=',len(v)); x=np.array([q['D_theta'] for q in v]); y=np.array([q['D_alpha'] for q in v]); print('theta',x.mean(),stats.ttest_1samp(x,0,alternative='greater').pvalue); print('alpha',y.mean(),stats.ttest_1samp(y,0,alternative='less').pvalue)