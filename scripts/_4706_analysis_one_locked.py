import os,io,requests,numpy as np,pandas as pd,mne
from mne.time_frequency import psd_array_welch
from _config import DATA_DIR, DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL; sub='sub-LTP448'; ses='ses-0'; pref=f'ds004706/{sub}/{ses}/eeg/{sub}_{ses}_task-NiclsCourierReadOnly_'; U='https://s3.amazonaws.com/openneuro.org/'+pref
raw=mne.io.read_raw_bdf(os.path.join(OUT,f'{sub}_{ses}_task-NiclsCourierReadOnly.bdf'),preload=True,verbose='ERROR'); ch=pd.read_csv(io.StringIO(requests.get(U+'channels.tsv',timeout=60).content.decode('utf-8-sig')),sep='\t'); mp={n:t.lower() for n,t in zip(ch['name'],ch['type']) if t!='EEG'}; mp={n:('stim' if t=='trig' else t) for n,t in mp.items()}; raw.set_channel_types(mp,verbose='ERROR'); raw.pick('eeg')
ev=pd.read_csv(os.path.join(DS4706_EVENTS, sub+'_'+ses+'.tsv'),sep='\t',low_memory=False); w=ev[ev.trial_type=='WORD'].reset_index(drop=True); s=w['sample'].astype(np.int64).values; sel=set()
for x in s: sel.update(range(int((x-1024)//2048),int((x+3072-1)//2048)+1))
sel=sorted(sel); ridx={r:i for i,r in enumerate(sel)}; new=np.array([ridx[int(x//2048)]*2048+int(x%2048) for x in s]); evarr=np.column_stack([new,np.zeros(len(s),int),np.ones(len(s),int)])
ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=None,preload=True,verbose='ERROR'); ep.filter(.5,30,fir_design='firwin',verbose='ERROR'); ep.apply_baseline((-.2,0),verbose='ERROR'); ep.resample(250,verbose='ERROR'); ep.set_eeg_reference('average',verbose='ERROR')
x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); good=fr<=.5; print('bad',int((~good).sum()),'good',int(good.sum())); drop=(ptp[:,good]>150).mean(1)>.2; print('drop',int(drop.sum())); x=x[:,good,:][~drop]; w=w[~drop].reset_index(drop=True); print('x',x.shape)
tr=w['trial'].astype(int).values; y=np.zeros(len(w),dtype=int)
for i in range(len(w)):
 rr=ev[(ev.trial_type=='REC_WORD')&(ev.phase.astype(str)==str(w.phase.iloc[i]))&(ev.trial==w.trial.iloc[i])]; y[i]=int(str(w.item.iloc[i]) in set(rr['item'].dropna().astype(str)))
print('recall',y.sum(),len(y),'expected 127/150')
pm,fm=psd_array_welch(x[:,:,125:],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=128,n_per_seg=256,verbose=False); pb,fb=psd_array_welch(x[:,:,75:125],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=25,n_per_seg=50,verbose=False)
for b,lo,hi in [('theta',4,8),('alpha',8,13)]:
 a=np.log10(pm[:,:,(fm>=lo)&(fm<hi)].mean(2))-np.log10(pb[:,:,(fb>=lo)&(fb<hi)].mean(2)); F=a.mean(1); R=F[y==1]; N=F[y==0]; sp=np.sqrt(((len(R)-1)*R.var(ddof=1)+(len(N)-1)*N.var(ddof=1))/(len(R)+len(N)-2)); print(b,'D',round(float((R.mean()-N.mean())/sp),4),'R',round(float(R.mean()),4),'N',round(float(N.mean()),4))