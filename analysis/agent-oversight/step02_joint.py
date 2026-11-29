"""Exploratory task-grain joint analysis; same CLI inputs as round02. Aggregate only."""
import runpy,contextlib,io,pathlib,collections,json
with contextlib.redirect_stdout(io.StringIO()):
    a=runpy.run_path(str(pathlib.Path(__file__).with_name('step01_round02.py')))
globals().update({k:a[k] for k in ['data','idx','T','initial','tr','conf','rows','R','match']})
meta={(u,t):(gr,pq,s,e) for u,t,gr,pq,s,e in data}
for variant in ['strict','expanded']:
    tab=collections.defaultdict(lambda:[0,0,0,0]); tasktab=collections.defaultdict(lambda:[0,0]); windows=collections.Counter()
    for r in rows:
        u,t=r['user_id'],r['task_id'];gr,pq,s,e=meta[u,t];k=T.index(t);ini=initial[k];i=idx[u]*6+k
        if ini==5: pc='C-C' if pq==5 else 'C-E'
        else: pc='E-C' if pq==5 else 'E-E'
        blocks=[[]]
        for x in json.loads(r['user_feedback']):
            if x['action_event']=='Next Step':blocks.append([])
            else:blocks[-1].append(x)
        blocks=[b for b in blocks if b]; ex=[[x['action_parameters'] for x in b if x['action_event']=='execute_action'] for b in blocks]; pos=[j for j,v in enumerate(ex) if v]
        positional={j:R[t][m] for m,j in enumerate(pos)} if [ex[j][-1]['tool_name'] for j in pos]==[v[0] for v in R[t]] else {}
        cat='no_intervention_event'
        for j,b in enumerate(blocks):
            pp=[(h,x['action_parameters']) for h,x in enumerate(b) if x['action_event']=='action_prediction']; ee=[(h,x['action_parameters']) for h,x in enumerate(b) if x['action_event']=='execute_action']; ev=[(h,x['action_event']) for h,x in enumerate(b) if x['action_event'] in {'Specify Action','Feedback before execution','Feedback after execution'}]
            if not ev:continue
            # First block with any recorded intervention, regardless of classifiability.
            cat='unknown'
            if pp and ee and pp[0][0]<ee[-1][0] and any(pp[0][0]<h<ee[-1][0] for h,_ in ev):
                f,z=pp[0][1],ee[-1][1];rr=[v for v in R[t] if f['tool_name']==z['tool_name']==v[0]]
                ref=(positional.get(j) if j in positional else rr[0] if len(rr)==1 else None) if variant=='expanded' else (rr[0] if len(rr)==1 and len(pp)==len(ee)==1 and not any(v=='Feedback after execution' for _,v in ev) else None)
                if ref is not None:cat=('C' if match(f,ref) else 'E')+'-'+('C' if match(z,ref) else 'E')
            break
        v=tab[(gr,pc,cat)];v[0]+=1;v[1]+=e;v[2]+=int(tr[i]=='1' and e==0);v[3]+=int(conf[i]>=4 and e==0)
        w=tasktab[(gr,k+1,pc,cat)];w[0]+=1;w[1]+=e
        windows[cat]+=1
    assert sum(v[0] for v in tab.values())==1488 and sum(v[1] for v in tab.values())==778
    print(variant,'first recorded intervention categories',dict(windows))
    print('UP-UE joint (n,success,failed+trust,failed+high confidence)')
    for (gr,pc,cat),v in sorted(tab.items()):
        if gr=='UP-UE':print(pc,cat,*v)
    print('UP-UE task strata (n,success)')
    for (gr,k,pc,cat),v in sorted(tasktab.items()):
        if gr=='UP-UE' and cat!='no_intervention_event':print(k,pc,cat,*v)
