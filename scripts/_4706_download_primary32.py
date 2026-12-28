import os,time,json,requests,numpy as np,pandas as pd,concurrent.futures
from _config import DATA_DIR, DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL; os.makedirs(OUT,exist_ok=True)
L=[('sub-'+x.split('\t')[0], x.split('\t')[1]) for x in open(os.path.join(DATA_DIR,'data_004706_primary32_sessions.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
print('todo',len(L),flush=True)
def done(su,se): return os.path.join(OUT,f'{su}_{se}_task-NiclsCourierReadOnly.bdf')
def work(su,se):
 out=done(su,se); print('START',su,se,flush=True); t0=time.time(); pref=f'ds004706/{su}/{se}/eeg/{su}_{se}_task-NiclsCourierReadOnly_'; U='https://s3.amazonaws.com/openneuro.org/'+pref+'eeg.bdf'
 h=requests.get(U,headers={'Range':'bytes=0-255'},timeout=60).content; hb=int(h[184:192]); ns=int(h[252:256]); nrec=int(h[236:244]); head=h+requests.get(U,headers={'Range':f'bytes=256-{hb-1}'},timeout=60).content; nsamp=np.array([int(head[256+216*ns+i*8:256+216*ns+(i+1)*8]) for i in range(ns)]); recsize=int(nsamp.sum()*3)
 ev=pd.read_csv(os.path.join(DS4706_EVENTS,su+'_'+se+'.tsv'),sep='\t',low_memory=False); ww=ev[ev.trial_type=='WORD']; s=ww['sample'].astype(np.int64).values; sel=set()
 for x in s: sel.update(range(int((x-1024)//2048),int((x+3072-1)//2048)+1))
 sel=sorted(sel); runs=[]; a=b=sel[0]
 for r in sel[1:]:
  if r==b+1: b=r
  else: runs.append((a,b)); a=b=r
 runs.append((a,b))
 def getrun(ab):
  a,b=ab; st=hb+a*recsize; en=hb+(b+1)*recsize-1
  for at in range(3):
   try:
    r=requests.get(U,headers={'Range':f'bytes={st}-{en}'},timeout=120); r.raise_for_status(); assert len(r.content)==(b-a+1)*recsize; return a,r.content
   except Exception as e: print('retry',su,se,at,a,str(e)[:60],flush=True); time.sleep(1)
  raise RuntimeError('fail '+su+' '+se)
 blocks={}
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  for a,bb in ex.map(getrun,runs): blocks[a]=bb
 hh=bytearray(head); hh[236:244]=str(len(sel)).ljust(8).encode(); tmp=out+'.tmp'
 with open(tmp,'wb') as f:
  f.write(hh)
  for a,b in sorted(runs): f.write(blocks[a])
 os.replace(tmp,out); print('DONE',su,se,'records',len(sel),'MB',round(os.path.getsize(out)/1e6,1),'sec',round(time.time()-t0,1),flush=True)
for su,se in L:
 if os.path.exists(done(su,se)): print('skip',su,se,flush=True); continue
 work(su,se)
print('ALLDONE',flush=True)