import os,pandas as pd,numpy as np
from _config import DATA_DIR
d=pd.read_csv(os.path.join(DATA_DIR,'data_004706_readonly_behavior202.csv'))
print('sums',int(d.nword.sum()),int(d.correct.sum()),round(d.correct.sum()/d.nword.sum(),3))
print('n_150 subjects',d[d.nword==150]['sub'].nunique()); print('n_150 sessions',len(d[d.nword==150]))
# first full session per subject sorted by ses num
e=d[d.nword==150].sort_values(['sub','ses']).groupby('sub').head(1); print('first150 n',len(e),'words',e.nword.sum(),'correct',e.correct.sum(),'rate',round(e.correct.sum()/e.nword.sum(),3)); print(e.ses.value_counts().sort_index().to_dict()); print(e.groupby('sub').size().value_counts().to_dict())
# first whatever session per subject
f=d.sort_values(['sub','ses']).groupby('sub').head(1); print('first any n',len(f),'nword',f.nword.sum(),'rate',round(f.correct.sum()/f.nword.sum(),3),'nword dist',f.nword.value_counts().to_dict(),'ses',f.ses.value_counts().to_dict())
# all 150 only
a=d[d.nword==150]; print('all150 sessions',len(a),'subjects',a['sub'].nunique(),'words',a.nword.sum(),'correct',a.correct.sum(),'rate',round(a.correct.sum()/a.nword.sum(),3))