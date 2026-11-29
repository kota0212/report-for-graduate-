"""STEP 3 round 2: aggregate audit and first/last sensitivity. Same CLI as step01_round02.py.
No user identifiers, tool inputs or message text emitted. Seeded sample of event structures.
"""
import collections as co, contextlib, io, json, pathlib, runpy, random
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): a=runpy.run_path(str(pathlib.Path(__file__).with_name('step01_round02.py')))
globals().update({k:a[k] for k in ['data','idx','T','initial','tr','conf','rows','R','match','invalid','F']})
meta={(u,t):(gr,pq,s,e) for u,t,gr,pq,s,e in data}; cats=co.Counter(); outcomes=co.defaultdict(lambda:[0,0]); per_task=co.Counter(); first=co.Counter(); last=co.Counter(); single=co.Counter(); paired=co.Counter(); audit=co.defaultdict(list); structure=co.Counter(); plan=co.defaultdict(lambda:[0,0,0]);
for u,t,gr,pq,s,e in data:
 if gr.startswith('UP'):
  ini=initial[T.index(t)]; pc=('C-C' if pq==5 else 'C-E') if ini==5 else ('E-C' if pq==5 else 'E-E-improve' if pq>ini else 'E-E-same' if pq==ini else 'E-E-worse')
  v=plan[(T.index(t)+1,gr,pc)];v[0]+=1;v[1]+=e;v[2]+=s
print('plan task and condition n,ACC_e,ACC_s',sorted(plan.items()))
def kind(x):return 'finish' if x['tool_name'] in F else 'invalid' if invalid(x) else 'other'
for r in rows:
 u,t=r['user_id'],r['task_id']; gr,pq,s,e=meta[u,t]; i=idx[u]*6+T.index(t); es=json.loads(r['user_feedback']);blocks=[[]]
 for x in es:
  if x['action_event']=='Next Step':blocks.append([])
  else:blocks[-1].append(x)
 blocks=[b for b in blocks if b]; ex=[[x['action_parameters'] for x in b if x['action_event']=='execute_action'] for b in blocks];pos=[j for j,v in enumerate(ex) if v]; positional={j:R[t][k] for k,j in enumerate(pos)} if [ex[j][-1]['tool_name'] for j in pos]==[v[0] for v in R[t]] else {};eligible=[]
 for j,b in enumerate(blocks):
  pp=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='action_prediction'];ee=[(i,x['action_parameters']) for i,x in enumerate(b) if x['action_event']=='execute_action'];ev=[(i,x['action_event']) for i,x in enumerate(b) if x['action_event'] in {'Specify Action','Feedback before execution','Feedback after execution'}]
  if not pp or not ee or pp[0][0]>=ee[-1][0] or not any(pp[0][0]<i<ee[-1][0] for i,v in ev):continue
  f,z=pp[0][1],ee[-1][1];rr=[v for v in R[t] if f['tool_name']==z['tool_name']==v[0]];ref=positional.get(j) if j in positional else rr[0] if len(rr)==1 else None
  cat=('C' if match(f,ref) else 'E')+'-'+('C' if match(z,ref) else 'E') if ref is not None else 'unknown';eligible.append(cat);cats[cat]+=1
  if cat=='unknown' and (invalid(f) or invalid(z)):
   pair=(kind(f),kind(z));o=outcomes[pair];o[0]+=1;o[1]+=e
   # Observe event positions, not inferred intentions. No payload values.
   seq=[]
   for x in b:
    v=x['action_event'];p=x['action_parameters'];seq.append(v+':'+kind(p) if v in ('action_prediction','execute_action') else v)
   before_first_exec=any(pp[0][0]<k<ee[0][0] for k,v in ev);first_exec_before_intervention=any(ee[0][0]<k<ee[-1][0] for k,v in ev)
   struct=(pair, f['tool_name'] if kind(f)=='finish' else '-',z['tool_name'] if kind(z)=='finish' else '-',before_first_exec,first_exec_before_intervention,len(pp)>1,len(ee)>1, j==len(blocks)-1)
   structure[struct]+=1; audit[pair].append((T.index(t)+1,gr,e,seq))
 per_task[len(eligible)]+=1
 f=eligible[0] if eligible else 'no_window';z=eligible[-1] if eligible else 'no_window';first[(f,e,int(tr[i]),int(conf[i]>=4))]+=1;last[(z,e,int(tr[i]),int(conf[i]>=4))]+=1;paired[(f,z)]+=1
 if len(eligible)==1:single[(f,e,int(tr[i]),int(conf[i]>=4))]+=1
assert sum(cats.values())==528 and cats['unknown']==245 and sum(per_task.values())==1488
print('windows/task',sorted(per_task.items())); print('endpoint outcome windows n,success',sorted(outcomes.items()));print('structures',sorted(structure.items())); print('sample seed=20261129')
rng=random.Random(20261129)
for p in [('finish','other'),('finish','invalid'),('other','invalid')]:
 for item in rng.sample(audit[p],min(8,len(audit[p]))):print(p,item)
for label,tab in [('first',first),('last',last),('single',single)]:
 agg=co.defaultdict(lambda:[0,0,0]);
 for (cat,e,trust,conf),n in tab.items():
  v=agg[cat,e];v[0]+=n;v[1]+=n*trust;v[2]+=n*conf
 print(label,'n,trust,highconfidence',sorted(agg.items()))
print('first-last category changes',sum(n for (f,z),n in paired.items() if f!=z),'pairs',sorted(paired.items()))
