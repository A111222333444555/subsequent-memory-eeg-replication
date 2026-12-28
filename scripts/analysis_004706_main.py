# 004706 ReadOnly main analysis, per locked prereg v1.0 (2026-12-27)
import os,io,json,time,requests,numpy as np,pandas as pd,mne
from mne.time_frequency import psd_array_welch
from _config import DATA_DIR, DS4706_EVENTS, DS4706_PARTIAL
OUT=DS4706_PARTIAL
def process(sub,ses):
    bdf=os.path.join(OUT,f'sub-{sub}_{ses}_task-NiclsCourierReadOnly.bdf')
    pref=f'ds004706/sub-{sub}/{ses}/eeg/sub-{sub}_{ses}_task-NiclsCourierReadOnly_'
    cp=os.path.join(OUT,f'sub-{sub}_{ses}_channels.tsv')
    if not os.path.exists(cp): open(cp,'wb').write(requests.get('https://s3.amazonaws.com/openneuro.org/'+pref+'channels.tsv',timeout=60).content)
    ch=pd.read_csv(cp,sep='\t',encoding='utf-8-sig'); mp={n:t.lower() for n,t in zip(ch['name'],ch['type']) if t!='EEG'}; mp={n:('stim' if t=='trig' else t) for n,t in mp.items()}
    raw=mne.io.read_raw_bdf(bdf,preload=True,verbose='ERROR'); raw.set_channel_types(mp,verbose='ERROR'); raw.pick('eeg')
    ev=pd.read_csv(os.path.join(DS4706_EVENTS,f'sub-{sub}_{ses}.tsv'),sep='\t',low_memory=False); w=ev[ev.trial_type=='WORD'].reset_index(drop=True); s=w['sample'].astype(np.int64).values
    sel=set()
    for x in s: sel.update(range(int((x-1024)//2048),int((x+3072-1)//2048)+1))
    sel=sorted(sel); ridx={r:i for i,r in enumerate(sel)}; new=np.array([ridx[int(x//2048)]*2048+int(x%2048) for x in s]); evarr=np.column_stack([new,np.zeros(len(s),int),np.ones(len(s),int)])
    ep=mne.Epochs(raw,events=evarr,tmin=-.5,tmax=1.5,baseline=None,preload=True,verbose='ERROR'); ep.filter(.5,30,fir_design='firwin',verbose='ERROR'); ep.apply_baseline((-.2,0),verbose='ERROR'); ep.resample(250,verbose='ERROR'); ep.set_eeg_reference('average',verbose='ERROR')
    x=ep.get_data()*1e6; ptp=x.max(2)-x.min(2); fr=(ptp>150).mean(0); bad=fr>.5; nbad=int(bad.sum()); badnames=','.join(np.array(ep.ch_names)[bad])
    if bad.mean()>.2: return dict(sub=sub,ses=ses,excluded=True,reason='bad_channels>20%',n_bad=nbad,bad_names=badnames)
    good=~bad; drop=(ptp[:,good]>150).mean(1)>.2; ndrop=int(drop.sum())
    if drop.mean()>.5: return dict(sub=sub,ses=ses,excluded=True,reason='epochs_dropped>50%',n_bad=nbad,n_drop=ndrop,bad_names=badnames)
    x=x[:,good,:][~drop]; ww=w[~drop].reset_index(drop=True)
    rec=ev[ev.trial_type=='REC_WORD'].groupby(['phase','trial'])['item'].agg(lambda a:set(a.dropna().astype(str))).to_dict()
    y=np.array([int(str(ww.item.iloc[i]) in rec.get((ww.phase.iloc[i],ww.trial.iloc[i]),set())) for i in range(len(ww))])
    times=ep.times; main=times>=0; base=(times>=-.2)&(times<0); print(sub,ses,'mainpts',int(main.sum()),'basepts',int(base.sum()),flush=True)
    pm,fm=psd_array_welch(x[:,:,main],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=128,n_per_seg=256,verbose=False); pb,fb=psd_array_welch(x[:,:,base],sfreq=250,fmin=1,fmax=30,n_fft=512,n_overlap=25,n_per_seg=50,verbose=False)
    out=dict(sub=sub,ses=ses,n_trials=int(len(y)),n_recalled=int(y.sum()),n_bad=nbad,n_drop=ndrop,bad_names=badnames)
    for band,lo,hi in [('theta',4,8),('alpha',8,13)]:
        a=np.log10(pm[:,:,(fm>=lo)&(fm<hi)].mean(2))-np.log10(pb[:,:,(fb>=lo)&(fb<hi)].mean(2)); F=a.mean(1); R=F[y==1]; N=F[y==0]; sp=np.sqrt(((len(R)-1)*R.var(ddof=1)+(len(N)-1)*N.var(ddof=1))/(len(R)+len(N)-2))
        out['D_'+band]=float((R.mean()-N.mean())/sp); out['meanR_'+band]=float(R.mean()); out['meanN_'+band]=float(N.mean())
    return out
if __name__=='__main__':
    L=[x.split('\t')[:2] for x in open(os.path.join(DATA_DIR,'data_004706_primary32_sessions.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
    jf=os.path.join(DATA_DIR,'004706_results.jsonl'); rows={}
    if os.path.exists(jf):
        for line in open(jf,encoding='utf-8'):
            r=json.loads(line); rows[r['sub']]=r
    print('already',len(rows),'of',len(L),flush=True)
    for sub,ses in L:
        if sub in rows: continue
        bdf=os.path.join(OUT,f'sub-{sub}_{ses}_task-NiclsCourierReadOnly.bdf')
        if not os.path.exists(bdf): print('MISSING_BDF',sub,flush=True); continue
        try: r=process(sub,ses); print('OK',sub,round(r.get('D_theta',0),3),round(r.get('D_alpha',0),3),'ntr',r.get('n_trials'),flush=True)
        except Exception as e: print('ERR',sub,repr(e),flush=True); continue
        with open(jf,'a',encoding='utf-8') as f: f.write(json.dumps(r)+'\n')
        rows[sub]=r
    if len(rows)==len(L): print('ALL DONE',len(rows),flush=True)