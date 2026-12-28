import os,sys,time,requests,pandas as pd,concurrent.futures
from _config import DATA_DIR, DS4706_EVENTS
out=DS4706_EVENTS; os.makedirs(out,exist_ok=True)
L=[x.split('\t') for x in open(os.path.join(DATA_DIR,'data_004706_readonly_sessions.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
def get(a):
 su,se=a; f=os.path.join(out,su+'_'+se+'.tsv'); u=f'https://s3.amazonaws.com/openneuro.org/ds004706/{su}/{se}/eeg/{su}_{se}_task-NiclsCourierReadOnly_events.tsv'
 if not os.path.exists(f):
  for at in range(3):
   try: r=requests.get(u,timeout=60); r.raise_for_status(); open(f,'wb').write(r.content); break
   except Exception as e: print('retry',su,se,e)
 return su,se,os.path.getsize(f) if os.path.exists(f) else 0
t=time.time(); ex=concurrent.futures.ThreadPoolExecutor(max_workers=4); r=list(ex.map(get,L)); print('done',len(r),'nonzero',sum(x[2]>0 for x in r),'seconds',round(time.time()-t,1)); print('minMB',min(x[2] for x in r)/1e6,'maxMB',max(x[2] for x in r)/1e6)