import requests,pandas as pd,io,os,json,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor,as_completed
from _config import DATA_DIR, PEERS_EVENTS
out=PEERS_EVENTS; os.makedirs(out,exist_ok=True)
lines=open(os.path.join(DATA_DIR,'peers_first_events_list.tsv'),encoding='utf-8').read().splitlines()
items=[x.split('\t') for x in lines]
def get(it):
 sub,k=it; fn=os.path.join(out,sub+'.tsv')
 if os.path.exists(fn): return sub,os.path.getsize(fn),'cache'
 for att in range(3):
  try:
   r=requests.get('https://s3.amazonaws.com/openneuro.org/'+k,timeout=60); r.raise_for_status(); open(fn,'wb').write(r.content); return sub,len(r.content),'ok'
  except Exception as e: last=str(e)[:80]
 return sub,0,last
res=[]; errs=[]
with ThreadPoolExecutor(max_workers=8) as ex:
 for f in as_completed([ex.submit(get,it) for it in items]):
  s,n,st=f.result(); res.append((s,n,st)); errs += [] if st in ('ok','cache') else [(s,st)]
print('done',len(res),'errors',len(errs),errs[:5]); print('MB',round(sum(x[1] for x in res)/1e6,1))
# analyze labels
stats=[]
for sub in sorted(set(x[0] for x in res)):
 fp=os.path.join(out,sub+'.tsv')
 try:
  d=pd.read_csv(fp,sep='\t',low_memory=False); g=d.trial_type.astype(str); w=d[g.eq('WORD')]; r=d[g.eq('REC_WORD')];
  nw=len(w); nr=0
  for tr,gg in d.groupby('trial',dropna=False):
   ww=set(gg.loc[gg.trial_type.astype(str).eq('WORD'),'item_name'].dropna().astype(str)); rr=set(gg.loc[gg.trial_type.astype(str).eq('REC_WORD'),'item_name'].dropna().astype(str)); nr+=len(ww&rr)
  stats.append(dict(sub=sub,nword=nw,correct=nr,rate=nr/nw if nw else np.nan,trials=d.trial.nunique(),ntrial=len(d)))
 except Exception as e: print('parse err',sub,e)
print('parsed',len(stats)); rates=[x['rate'] for x in stats]; print('WORD min/med/max',np.nanmin([x['nword'] for x in stats]),np.nanmedian([x['nword'] for x in stats]),np.nanmax([x['nword'] for x in stats])); print('recall min/med/max',np.nanmin(rates),np.nanmedian(rates),np.nanmax(rates)); print('total words',sum(x['nword'] for x in stats),'correct',sum(x['correct'] for x in stats)); print('n word!=256',sum(x['nword']!=256 for x in stats)); print([x for x in stats if x['nword']!=256][:10]); print('n rate<0.1 or >0.9',sum((x['rate']<.1 or x['rate']>.9) for x in stats)); print('ineligible counts<30 or not<30',sum(x['correct']<30 or x['nword']-x['correct']<30 for x in stats))
json.dump(stats,open(os.path.join(DATA_DIR,'peers_first_stats.json'),'w'),ensure_ascii=False)