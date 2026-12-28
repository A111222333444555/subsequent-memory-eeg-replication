import os,sys,time,json,traceback,pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from _config import DATA_DIR
import importlib.util as U; spec=U.spec_from_file_location('apl',os.path.join(HERE,'analysis_peers_pilot.py')); m=U.module_from_spec(spec); spec.loader.exec_module(m)
L=[x.split('\t') for x in open(os.path.join(DATA_DIR,'main230_list.tsv'),encoding='utf-8').read().splitlines()[1:] if x.strip()]
jf=os.path.join(DATA_DIR,'full230_rows.jsonl'); done={}
if os.path.exists(jf):
 for line in open(jf,encoding='utf-8'):
  try:
   r=json.loads(line); done[r['sub']]=r
  except: pass
print('DONE ALREADY',len(done),'of',len(L),flush=True)
fo=open(jf,'a',encoding='utf-8'); t0=time.time()
for i,(sub,ses) in enumerate(L):
 if sub in done: continue
 t=time.time()
 try: r=m.process(sub,ses); ok=True
 except Exception as e: r={'sub':sub,'ses':ses,'error':repr(e)}; ok=False; traceback.print_exc()
 r['elapsed_s']=round(time.time()-t,1); fo.write(json.dumps(r,ensure_ascii=False)+'\n'); fo.flush(); done[sub]=r
 print(i,sub,'OK' if ok else 'ERR',round(r['elapsed_s'],1),round(r.get('D_theta',float('nan')),3),flush=True)
fo.close()
pd.DataFrame(list(done.values())).to_csv(os.path.join(DATA_DIR,'full230_results.csv'),index=False)
print('FINISHED',sum(1 for v in done.values() if 'D_theta' in v),'valid',round(time.time()-t0,1),flush=True)