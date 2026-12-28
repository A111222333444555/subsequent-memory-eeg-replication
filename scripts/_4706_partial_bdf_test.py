import os,time,requests,numpy as np,pandas as pd,concurrent.futures,io
import mne
from _config import DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL; os.makedirs(OUT,exist_ok=True)
sub='sub-LTP448'; ses='ses-0'; pref=f'ds004706/{sub}/{ses}/eeg/{sub}_{ses}_task-NiclsCourierReadOnly_'; U='https://s3.amazonaws.com/openneuro.org/'+pref+'eeg.bdf'
h=requests.get(U,headers={'Range':'bytes=0-255'},timeout=60).content; hb=int(h[184:192]); ns=int(h[252:256]); total_rec=int(h[236:244]); dur=float(h[244:252]); head=h+requests.get(U,headers={'Range':f'bytes=256-{hb-1}'},timeout=60).content
off=256+216*ns; nsamp=np.array([int(head[off+i*8:off+(i+1)*8]) for i in range(ns)]); recsize=int(nsamp.sum()*3); print('ns',ns,'nrec',total_rec,'recsize',recsize,'head',hb)
ev=pd.read_csv(os.path.join(DS4706_EVENTS, sub+'_'+ses+'.tsv'),sep='\t',low_memory=False); w=ev[ev.trial_type=='WORD'].reset_index(drop=True); s=w['sample'].astype(np.int64).values
sel=set()
for x in s: sel.update(range(int((x-1024)//2048), int((x+3072-1)//2048)+1))
sel=sorted(sel); print('selected records',len(sel),'MB',round(len(sel)*recsize/1e6,1))
runs=[]; a=b=sel[0]
for r in sel[1:]:
 if r==b+1: b=r
 else: runs.append((a,b)); a=b=r
runs.append((a,b)); print('runs',len(runs))
def getrun(ab):
 a,b=ab; st=hb+a*recsize; en=hb+(b+1)*recsize-1; t=time.time()
 for att in range(3):
  try:
   r=requests.get(U,headers={'Range':f'bytes={st}-{en}'},timeout=120); r.raise_for_status(); assert len(r.content)==(b-a+1)*recsize; return a,r.content
  except Exception as e: print('retry',att,a,str(e)[:80],flush=True); time.sleep(1)
 raise RuntimeError('fail '+str(ab))
t0=time.time(); blocks={}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for a,b in ex.map(getrun,runs): blocks[a]=b
print('downloaded',round(time.time()-t0,1),'sec')
out=os.path.join(OUT,f'{sub}_{ses}_ltpFR_placeholder.bdf'); hh=bytearray(head); hh[236:244]=str(len(sel)).ljust(8).encode(); hh[192:236]=b'24BIT   '+hh[196:236] if False else hh[192:236]
# write partial BDF (only selected 1s records, sorted)
with open(out,'wb') as fo:
 fo.write(hh)
 for a,b in runs: fo.write(blocks[a])
print('file',out,os.path.getsize(out))
raw=mne.io.read_raw_bdf(out,preload=True,verbose='ERROR'); print('MNE',len(raw.ch_names),raw.info['sfreq'],raw.n_times,raw.n_times/raw.info['sfreq']); print('types',pd.Series(raw.get_channel_types()).value_counts().to_dict())
ch=pd.read_csv(io.StringIO(requests.get(U.replace('eeg.bdf','channels.tsv'),timeout=60).content.decode('utf-8-sig')),sep='\t'); print('chanmatch',set(ch['name'])==set(raw.ch_names), ch['name'].tolist()[:3]); raw.set_channel_types({n:t.lower() for n,t in zip(ch['name'],ch['type']) if t!='EEG'},verbose='ERROR'); raw.pick('eeg'); print('eeg',len(raw.ch_names))
raw.filter(.5,30,fir_design='firwin',verbose='ERROR'); raw.resample(250,verbose='ERROR'); raw.set_eeg_reference('average',verbose='ERROR')
ridx={r:i for i,r in enumerate(sel)}; new=np.array([ridx[int(x//2048)]*2048+int(x%2048) for x in s]); new250=np.round(new*250/2048).astype(int)
evarr=np.column_stack([new250,np.zeros(len(s),int),np.ones(len(s),int)]); ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=(-.2,0),preload=True,verbose='ERROR'); print('epochs',ep.get_data().shape); x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); print('bad>50%',int((fr>.5).sum()),'bad frac all',round((fr>.5).mean(),3),'top',sorted([(round(float(v),2),ep.ch_names[i]) for i,v in enumerate(fr)],reverse=True)[:10]); good=fr<=.5; drop=(ptp[:,good]>150).mean(1)>.2; print('drop epochs',int(drop.sum()),'of',len(drop),'kept',len(drop)-int(drop.sum())); print('medSD',round(float(np.median(x.std(1))*1e6),1))
np.savez(os.path.join(OUT,f'{sub}_{ses}_qc.npz'),ptp=ptp,fr=fr,drop=drop,ch=np.array(ep.ch_names))