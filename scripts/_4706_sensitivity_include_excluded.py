import os,io,json,requests,numpy as np,pandas as pd,mne
from mne.time_frequency import psd_array_welch
from _config import DATA_DIR, DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL
R=[json.loads(x) for x in open(os.path.join(DATA_DIR,'004706_results.jsonl'),encoding='utf-8') if x.strip()]; done={r['sub']:r for r in R if 'D_theta' in r}; exc=[r for r in R if r.get('excluded')]
out=[]
for r0 in exc:
 sub=r0['sub']; ses='ses-1'
 bdf=os.path.join(OUT,f'sub-{sub}_{ses}_task-NiclsCourierReadOnly.bdf'); cp=os.path.join(OUT,f'sub-{sub}_{ses}_channels.tsv')
 ch=pd.read_csv(cp,sep='\t',encoding='utf-8-sig'); mp={n:t.lower() for n,t in zip(ch['name'],ch['type']) if t!='EEG'}; mp={n:('stim' if t=='trig' else t) for n,t in mp.items()}; raw=mne.io.read_raw_bdf(bdf,preload=True,verbose='ERROR'); raw.set_channel_types(mp,verbose='ERROR'); raw.pick('eeg')
 ev=pd.read_csv(os.path.join(DS4706_EVENTS,f'sub-{sub}_{ses}.tsv'),sep='\t',low_memory=False); w=ev[ev.trial_type=='WORD'].reset_index(drop=True); s=w['sample'].astype(np.int64).values; sel=set()
 for x in s: sel.update(range(int((x-1024)//2048),int((x+3072-1)//2048)+1))
 sel=sorted(sel); ridx={r:i for i,r in enumerate(sel)}; new=np.array([ridx[int(x//2048)]*2048+int(x%2048) for x in s]); evarr=np.column_stack([new,np.zeros(len(s),int),np.ones(len(s),int)])
 ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=None,preload=True,verbose='ERROR'); ep.filter(.5,30,fir_design='firwin',verbose='ERROR'); ep.apply_baseline((-.2,0),verbose='ERROR'); ep.resample(250,verbose='ERROR'); ep.set_eeg_reference('average',verbose='ERROR'); x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); good=fr<=.5; drop=(ptp[:,good]>150).mean(1)>.2
 xx=x[:,good,:][~drop]; ww=w[~drop].reset_index(drop=True); rec=ev[ev.trial_type=='REC_WORD'].groupby(['phase','trial'])['item'].agg(lambda a:set(a.dropna().astype(str))).to_dict(); y=np.array([int(str(ww.item.iloc[i]) in rec.get((ww.phase.iloc[i],ww.trial.iloc[i]),set())) for i in range(len(ww))])
 pm,fm=psd_array_welch(xx[:,:,125:],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=128,n_per_seg=256,verbose=False); pb,fb=psd_array_welch(xx[:,:,75:125],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=25,n_per_seg=50,verbose=False)
 z=dict(sub=sub,n_trials=len(y),n_recalled=int(y.sum()),n_good=int(good.sum()),n_drop=int(drop.sum()))
 for band,lo,hi in [('theta',4,8),('alpha',8,13)]:
  a=np.log10(pm[:,:,(fm>=lo)&(fm<hi)].mean(2))-np.log10(pb[:,:,(fb>=lo)&(fb<hi)].mean(2)); F=a.mean(1); Rr=F[y==1]; N=F[y==0]; sp=np.sqrt(((len(Rr)-1)*Rr.var(ddof=1)+(len(N)-1)*N.var(ddof=1))/(len(Rr)+len(N)-2)); z['D_'+band]=float((Rr.mean()-N.mean())/sp)
 out.append(z); print(sub,z,flush=True)
json.dump(out,open(os.path.join(DATA_DIR,'004706_excluded7_sensitivity_D.json'),'w'),ensure_ascii=False,indent=1)
from scipy import stats
Dth=np.array([done[s]['D_theta'] for s in done]+[z['D_theta'] for z in out]); Dal=np.array([done[s]['D_alpha'] for s in done]+[z['D_alpha'] for z in out]); print('all32 n',len(Dth),'theta mean',Dth.mean(),'p',stats.ttest_1samp(Dth,0,alternative='greater').pvalue,'alpha mean',Dal.mean(),'p',stats.ttest_1samp(Dal,0,alternative='less').pvalue)
print('excluded7 means theta',np.mean([z['D_theta'] for z in out]),'alpha',np.mean([z['D_alpha'] for z in out]))