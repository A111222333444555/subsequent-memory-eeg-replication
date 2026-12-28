import pandas as pd,requests,io,os,json,numpy as np
from _config import DATA_DIR, PEERS_EVENTS
out=PEERS_EVENTS; os.makedirs(out,exist_ok=True)
old=json.load(open(os.path.join(DATA_DIR,'peers_first_stats.json'))); old={x['sub']:x for x in old}
both=dict(x.split('\t') for x in open(os.path.join(DATA_DIR,'peers_first_both_list.tsv'),encoding='utf-8').read().splitlines())
changed=[s for s,ses in both.items() if s not in old]
print('new needed',changed)
for s in changed:
 k=f'ds004395/{s}/{both[s]}/eeg/{s}_{both[s]}_task-ltpFR_events.tsv'; r=requests.get('https://s3.amazonaws.com/openneuro.org/'+k,timeout=60); r.raise_for_status(); open(os.path.join(out,s+'.tsv'),'wb').write(r.content); print('got',s,both[s],len(r.content))
stats=[]
for s,ses in both.items():
 d=pd.read_csv(os.path.join(out,s+'.tsv'),sep='\t',low_memory=False); w=d[d.trial_type.astype(str)=='WORD']; r=d[d.trial_type.astype(str)=='REC_WORD']; nr=0
 for tr,gg in d.groupby('trial'):
  ww=set(gg.loc[gg.trial_type.astype(str)=='WORD','item_name'].dropna().astype(str)); rr=set(gg.loc[gg.trial_type.astype(str)=='REC_WORD','item_name'].dropna().astype(str)); nr+=len(ww&rr)
 stats.append({'sub':s,'ses':ses,'nword':len(w),'correct':nr,'rate':nr/len(w) if len(w) else np.nan,'trials':d.trial.nunique()})
json.dump(stats,open(os.path.join(DATA_DIR,'peers_first_both_stats.json'),'w'),ensure_ascii=False)
print('n',len(stats),'words',sum(x['nword'] for x in stats),'correct',sum(x['correct'] for x in stats),'rate',sum(x['correct'] for x in stats)/sum(x['nword'] for x in stats))
exc=[x for x in stats if x['correct']<30 or x['nword']-x['correct']<30]; print('excluded<30 per class',exc); print('n after',len(stats)-len(exc)); print('non16 trials',[x for x in stats if x['trials']!=16])
print('subs lost from original 237',sorted(set(old)-set(both))[:30],len(set(old)-set(both)))