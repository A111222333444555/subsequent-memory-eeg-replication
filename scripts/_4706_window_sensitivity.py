import os,io,json,requests,numpy as np,pandas as pd,mne
from mne.time_frequency import psd_array_welch
from _config import DATA_DIR, DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL
L=[x.split('\t')[:2] for x in open(os.path.join(DATA_DIR,'data_004706_primary32_sessions.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
out=[]
for sub,ses in L:
 bdf=os.path.join(OUT,f'sub-{sub}_{ses}_task-NiclsCourierReadOnly.bdf'); cp=os.path.join(OUT,f'sub-{sub}_{ses}_channels.tsv'); ch=pd.read_csv(cp,sep='\t',encoding='utf-8-sig'); mp={n:t.lower() for n,t in zip(ch['name'],ch['type']) if t!='EEG'}; mp={n:('stim' if t=='trig' else t) for n,t in mp.items()}
 raw=mne.io.read_raw_bdf(bdf,preload=True,verbose='ERROR'); raw.set_channel_types(mp,verbose='ERROR'); raw.pick('eeg'); ev=pd.read_csv(os.path.join(DS4706_EVENTS,f'sub-{sub}_{ses}.tsv'),sep='\t',low_memory=False); w=ev[ev.trial_type=='WORD'].reset_index(drop=True); s=w['sample'].astype(np.int64).values; sel=set()
 for x in s: sel.update(range(int((x-1024)//2048),int((x+3072-1)//2048)+1))
 sel=sorted(sel); ridx={r:i for i,r in enumerate(sel)}; new=np.array([ridx[int(x//2048)]*2048+int(x%2048) for x in s]); evarr=np.column_stack([new,np.zeros(len(s),int),np.ones(len(s),int)])
 ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=None,preload=True,verbose='ERROR'); ep.filter(.5,30,fir_design='firwin',verbose='ERROR'); ep.apply_baseline((-.2,0),verbose='ERROR'); ep.resample(250,verbose='ERROR'); ep.set_eeg_reference('average',verbose='ERROR'); x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); bad=fr>.5; good=~bad
 if bad.mean()>.2: out.append(dict(sub=sub,excluded=True,n_bad=int(bad.sum()))); continue
 drop=(ptp[:,good]>150).mean(1)>.2; xx=x[:,good,:][~drop]; ww=w[~drop].reset_index(drop=True); rec=ev[ev.trial_type=='REC_WORD'].groupby(['phase','trial'])['item'].agg(lambda a:set(a.dropna().astype(str))).to_dict(); y=np.array([int(str(ww.item.iloc[i]) in rec.get((ww.phase.iloc[i],ww.trial.iloc[i]),set())) for i in range(len(ww))])
 # sensitivity window: 0.3-1.3s (t index: 0.3s -> 75 after t=0 index125 =>200; 1.3s->325=>450) total250 samples
 z=dict(sub=sub,n_trials=int(len(y)),n_recalled=int(y.sum()))
 for band,lo,hi in [('theta',4,8),('alpha',8,13),('lowtheta',3,5),('beta',13,30)]:
  pm,fm=psd_array_welch(xx[:,:,200:450],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=100,n_per_seg=200,verbose=False); pb,fb=psd_array_welch(xx[:,:,75:125],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=25,n_per_seg=50,verbose=False); a=np.log10(pm[:,:,(fm>=lo)&(fm<hi)].mean(2))-np.log10(pb[:,:,(fb>=lo)&(fb<hi)].mean(2)); F=a.mean(1); R=F[y==1]; N=F[y==0]; sp=np.sqrt(((len(R)-1)*R.var(ddof=1)+(len(N)-1)*N.var(ddof=1))/(len(R)+len(N)-2)); z['D_'+band]=float((R.mean()-N.mean())/sp)
 out.append(z); print(sub,round(z.get('D_theta',0),3),round(z.get('D_alpha',0),3),flush=True)
json.dump(out,open(os.path.join(DATA_DIR,'004706_window_sensitivity.json'),'w'),ensure_ascii=False)
from scipy import stats; v=[z for z in out if not z.get('excluded')]; print('valid',len(v))
for b,alt in [('theta','greater'),('alpha','less'),('lowtheta','greater'),('beta','greater')]:
 x=np.array([z['D_'+b] for z in v]); print(b,round(x.mean(),4),round(x.std(ddof=1),4),round(x.mean()/x.std(ddof=1),3),stats.ttest_1samp(x,0,alternative=alt).pvalue)
print('all32 window theta',stats.ttest_1samp(np.array([z['D_theta'] for z in out]),0,alternative='greater').pvalue, np.mean([z['D_theta'] for z in out]))