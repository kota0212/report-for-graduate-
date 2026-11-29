"""STEP 1 round 2: descriptive feasibility analysis, not causal inference.
Usage: python step01_round02.py <feedback.csv> <folder of userinfo.csv,user_plan_quality.csv,usertask.csv> <ground_truth.json>
No raw values or IDs printed. Original source: He et al. (2025), util.py and calc_measure_action_seq.py; this is a port, not the original notebook.
"""
import csv,json,hashlib,collections,pathlib,statistics as st,sys
p=pathlib.Path(sys.argv[1]); d=pathlib.Path(sys.argv[2]); b=p.read_bytes(); blob=lambda x:hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
print('input',len(b),hashlib.sha256(b).hexdigest(),blob(b),'CRLF',b.count(b'\r\n'),'LF',b.count(b'\n'),'BOM',b.startswith(b'\xef\xbb\xbf'),'final LF',b.endswith(b'\n'))
T=['test-149','test-200','test-859','test-388','test-497','test-675']; initial=[2,3,3,5,5,5]; G=['AP-AE','AP-UE','UP-AE','UP-UE']
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
csv.field_size_limit(50_000_000)
info=read(d/'userinfo.csv'); quality=read(d/'user_plan_quality.csv'); answers=read(d/'usertask.csv')
ids=sorted({x['user_id'] for x in info}); im={x['user_id']:x['user_group'] for x in info}; qm={(x['user_id'],x['task_id']):x['plan_quality'] for x in quality}; am={(x['user_id'],x['task_id'],x['answer_type']):x['choice'] for x in answers}
assert len(info)==len(im)==248 and len(qm)==len(quality)==1488 and len(am)==len(answers)
g=''.join(str(G.index(im[u])) for u in ids); q=''.join(qm[u,t] for u in ids for t in T); tr=''.join({'Yes':'1','No':'0'}[am[u,t,'trust_execution']] for u in ids for t in T); cm={'unconfident':1,'somewhat unconfident':2,'neutral':3,'somewhat confident':4,'confident':5}; conf=[cm[am[u,t,'confidence_execution']] for u in ids for t in T]
R={x['task_id']:[(a['tool_name'],a['tool_input']) for a in x['ground_truth']] for x in json.loads(pathlib.Path(sys.argv[3]).read_text()) if x['task_id'] in T}
O=[['bank_account_login','check_balance'],['search_card','bank_account_login','check_credit_card_bills'],['obtain_user_info','search_service_provider','select_service_provider'],[],['search_flight'],['travel_itinerary_planner']]
F={'Agent Finish','Final Answer'}
def match(a,r):
    if a.get('tool_name')!=r[0]:return False
    v=a.get('tool_input');
    if not isinstance(v,dict):return False
    return all(k in v and (v[k] in z if isinstance(z,list) else str(v[k])==str(z)) for k,z in r[1].items())
def invalid(a):
    return a['tool_name'] in F or any(k!='user_id' and (v=='' or isinstance(v,dict) and 'description' in v) for k,v in a['tool_input'].items())
def score(seq,t):
    ref=R[t]; j=0; ok=True; clean=[a for a in seq if a['tool_name'] not in F]; strict=len(clean)==len(ref) and all(match(a,r) for a,r in zip(clean,ref))
    for a in seq:
        if j<len(ref) and match(a,ref[j]):j+=1
        elif a['tool_name'] in O[T.index(t)] or invalid(a):continue
        else:ok=False;break
    return int(strict),int(ok and j==len(ref))
def parse(es):
    seq=[]; pred=[]; e=p=None; proceed=False
    for x in es:
        k=x['action_event']; a=x['action_parameters']
        if k=='execute_action':e=a
        elif k=='action_prediction':p=a
        elif k=='Proceed':proceed=True
        elif k=='Next Step' and e is not None:
            seq.append(e);e=None;proceed=False
            if p is not None:pred.append(p);p=None
    if e is not None:
        seq.append(e)
        if p is not None:pred.append(p)
    elif p is not None:
        pred.append(p)
        if proceed:seq.append(p)
    return seq,pred
rows=[r for r in read(p) if r['task_id'] in T and r['feedback_type']=='action']
assert len(rows)==1488 and len({(r['user_id'],r['task_id']) for r in rows})==1488 and {r['user_id'] for r in rows}==set(ids)
idx={u:i for i,u in enumerate(ids)}
print('group',collections.Counter(g),'quality count',collections.Counter(q)); data=[]; segments=collections.Counter(); by=collections.defaultdict(collections.Counter); intervention=collections.defaultdict(collections.Counter); task_cover=collections.Counter(); complete_failure=0
for r in rows:
    u,t=r['user_id'],r['task_id']; i=idx[u]; k=T.index(t); gr=G[int(g[i])]; quality=int(q[i*6+k]); es=json.loads(r['user_feedback']); seq,pred=parse(es); s,e=score(seq,t); data.append((u,t,gr,quality,s,e));
    # Partition all nonempty event blocks at Next Step. Strict match: unique reference tool, same first proposal/final explicit execution, one execution. No forced labeling for ambiguous or unknown blocks.
    blocks=[[]]
    for x in es:
        if x['action_event']=='Next Step':blocks.append([])
        else:blocks[-1].append(x)
    matched=0
    for bl in blocks:
        if not bl:continue
        pp=[x['action_parameters'] for x in bl if x['action_event']=='action_prediction']; ee=[x['action_parameters'] for x in bl if x['action_event']=='execute_action']; acts={x['action_event'] for x in bl}; has=bool(acts&{'Specify Action','Feedback before execution','Feedback after execution'}); mode='intervention_event' if has else 'no_recorded_intervention'
        # Use only single explicit proposal/execution and no post-execution feedback; chronological, unique ground truth tool.
        if not pp and not ee: cat='no_action_records'
        elif len(pp)!=1 or len(ee)!=1: cat='missing_or_multiple'
        elif 'Feedback after execution' in acts:cat='post_feedback_timing'
        elif pp[0]['tool_name']!=ee[0]['tool_name']:cat='tool_changed'
        else:
            ref=[a for a in R[t] if a[0]==pp[0]['tool_name']]
            if len(ref)!=1:cat='reference_missing_or_ambiguous'
            elif next(j for j,x in enumerate(bl) if x['action_event']=='action_prediction')>=next(j for j,x in enumerate(bl) if x['action_event']=='execute_action'):cat='order_ambiguous'
            else:
                cat=('C' if match(pp[0],ref[0]) else 'E')+'->'+('C' if match(ee[0],ref[0]) else 'E'); matched+=1;intervention[(gr,mode)][cat]+=1
        segments[cat]+=1;by[(t,gr)][cat]+=1
    task_cover['all']+=1;task_cover['any_classified']+=bool(matched);task_cover['none_classified']+=not matched
for gr in G:
    d=[x for x in data if x[2]==gr]; print('Table3',gr,[round(st.mean(x[3] for x in d if x[1]==t),1) for t in T],round(st.mean(x[3] for x in d),1));print('Table4',gr,[(t,sum(x[4] for x in d if x[1]==t),sum(x[5] for x in d if x[1]==t)) for t in T],len(d),sum(x[4] for x in d),sum(x[5] for x in d)); d2=[x for x in d if x[3]>=initial[T.index(x[1])]];print('Table5',gr,len(d2),[round(st.mean([x[j] for x in d2 if x[0]==u]),8) for j in [4,5] for u in []],*[round(st.mean(st.mean(x[j] for x in d2 if x[0]==u) for u in {x[0] for x in d2}),4) for j in [4,5]])
print('complete plan',sum(x[3]==5 for x in data),'failed',sum(x[3]==5 and x[5]==0 for x in data));print('blocks',sum(segments.values()),dict(segments),'coverage',dict(task_cover));print('transitions_by_group',[(k,dict(v)) for k,v in sorted(intervention.items())]); print('by_task',[(t,dict(sum((v for (tt,gr),v in by.items() if tt==t),collections.Counter()))) for t in T])
plans=collections.defaultdict(list)
for u,t,gr,pq,s,e in data:
    i=idx[u]*6+T.index(t); x=initial[T.index(t)]; cat=('C-C' if pq==5 else 'C-E') if x==5 else ('E-C' if pq==5 else 'E-E-improve' if pq>x else 'E-E-same' if pq==x else 'E-E-worse'); plans[(gr[:2],cat)].append((e,int(tr[i]),conf[i]))
for key,vs in sorted(plans.items()): print('plan',key,len(vs),sum(x[0] for x in vs),sum(x[1] for x in vs),sum(x[0]==0 and x[1]==1 for x in vs),sum(x[0]==0 and x[2]>=4 for x in vs))
print('trust confidence joins',len(tr),len(conf),'trust_yes_and_failure',sum(e==0 and tr[idx[u]*6+T.index(t)]=='1' for u,t,gr,pq,s,e in data),'conf_high_and_failure',sum(e==0 and conf[idx[u]*6+T.index(t)]>=4 for u,t,gr,pq,s,e in data))
print('--- sensitivity ---')
trans=collections.defaultdict(collections.Counter); by_task2=collections.defaultdict(collections.Counter); cover2=collections.Counter(); risk2=collections.defaultdict(collections.Counter); task_patterns=collections.defaultdict(collections.Counter); path_counts=collections.defaultdict(collections.Counter); paired=[]
for r in rows:
    u,t=r['user_id'],r['task_id']; i=idx[u]; k=T.index(t); gr=G[int(g[i])]; quality=int(q[i*6+k]); es=json.loads(r['user_feedback']); seq,pred=parse(es); s,e=score(seq,t)
    blocks=[[]]
    for x in es:
        if x['action_event']=='Next Step':blocks.append([])
        else:blocks[-1].append(x)
    blocks=[bl for bl in blocks if bl]
    bl_exec=[[x['action_parameters'] for x in bl if x['action_event']=='execute_action'] for bl in blocks]
    # Sensitivity only: complete final explicit tool sequence matching reference order allows ordinal reference alignment, even if tool repeated. No inferred executions used.
    nonempty=[j for j,aa in enumerate(bl_exec) if aa]
    final_names=[bl_exec[j][-1]['tool_name'] for j in nonempty]
    positional={j:R[t][m] for m,j in enumerate(nonempty)} if final_names==[a[0] for a in R[t]] else {}
    cats=[]
    for j,bl in enumerate(blocks):
        pp=[(i,x['action_parameters']) for i,x in enumerate(bl) if x['action_event']=='action_prediction']; ee=[(i,x['action_parameters']) for i,x in enumerate(bl) if x['action_event']=='execute_action']; relevant=[(i,x['action_event']) for i,x in enumerate(bl) if x['action_event'] in {'Specify Action','Feedback before execution','Feedback after execution'}]
        if not pp or not ee: cat='missing_prediction_or_execution'; mode='unknown'
        elif pp[0][0]>=ee[-1][0]:cat='order_ambiguous';mode='unknown'
        else:
            a,z=pp[0][1],ee[-1][1]
            in_window={ev for i,ev in relevant if pp[0][0]<i<ee[-1][0]}
            mode='both' if 'Specify Action' in in_window and bool(in_window&{'Feedback before execution','Feedback after execution'}) else 'specify' if 'Specify Action' in in_window else 'feedback' if in_window else 'no_recorded_intervention'
            # Interventions outside comparison window: don't count as intervention-free.
            if relevant and not in_window:mode='intervention_outside_window'
            rr=[v for v in R[t] if a['tool_name']==z['tool_name']==v[0]]
            ref=positional.get(j) if j in positional else rr[0] if len(rr)==1 else None
            if ref is None:cat='reference_unresolved'
            else:cat=('C' if match(a,ref) else 'E')+'->'+('C' if match(z,ref) else 'E')
        cats.append(cat);trans[(gr,mode)][cat]+=1;by_task2[t][cat]+=1;risk2[(gr,quality==5)][cat]+=1
    valid=[x for x in cats if '->' in x];cover2['tasks']+=1;cover2['with_any']+=bool(valid);cover2['all_observed_blocks_classified']+=len(valid)==len(cats)
    task_patterns[(gr,t)][('any_classified' if valid else 'none_classified')]+=1
    if t=='test-675':
        vals=collections.defaultdict(list)
        for x in es:
            if x['action_event']=='execute_action':
                a=x['action_parameters']; name=a.get('tool_name');v=a.get('tool_input',{}).get('selection');
                if name in {'select_itinerary','hotel_suggestion'}:vals[name].append(v)
        aa,zz=vals['select_itinerary'],vals['hotel_suggestion'];
        if len(aa)==0 or len(zz)==0:cat='missing'
        elif len(aa)>1 or len(zz)>1:cat='multiple'
        elif aa[0] not in ['route-1','route-2','route-3'] or zz[0] not in ['route-1','route-2','route-3']:cat='invalid_value'
        elif aa[0]==zz[0]=='route-2':cat='both_correct'
        elif aa[0]==zz[0]:cat='same_wrong'
        elif aa[0]=='route-2':cat='C-E'
        elif zz[0]=='route-2':cat='E-C'
        else:cat='different_wrong'
        path_counts[gr][cat]+=1
print('coverage',dict(cover2));print('by_task',[(t,dict(v)) for t,v in by_task2.items()]);print('by group-mode',[(k,dict(v)) for k,v in sorted(trans.items())]);print('Task6 full categories no chronology test',[(k,dict(v)) for k,v in sorted(path_counts.items())]);print('task patterns',[(k,dict(v)) for k,v in sorted(task_patterns.items())])
