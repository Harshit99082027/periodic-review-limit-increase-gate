import random, statistics, json, pathlib
base=pathlib.Path.home()/"workspace/goals/finance-analytics-job-hunt-20l-in-hand-target/hidden_files/johnson-controls-credit-projects-2026-12-26"
# P1
rng=random.Random(42); rows=[]
for i in range(300):
    lev=rng.uniform(.2,3.2); cur=rng.uniform(.5,2.8); margin=rng.uniform(-.05,.22); cfo=rng.uniform(-.1,.25); req=rng.uniform(2,80) # lakh
    score=(lev>1.8)+(cur<1)+(margin<.03)+(cfo<0)
    cat='High' if score>=3 else 'Medium' if score==2 else 'Low'
    cap={'High':.35,'Medium':.7,'Low':1.0}[cat]*req
    rows.append(dict(cat=cat,req=req,cap=cap,score=score))
high=[r for r in rows if r['cat']=='High']; med=[r for r in rows if r['cat']=='Medium']
p1=dict(n=300,high=len(high),high_pct=round(len(high)/3,1),med=len(med),req_total=round(sum(r['req'] for r in rows),1),cap_total=round(sum(r['cap'] for r in rows),1),exposure_cut_pct=round(100*(1-sum(r['cap'] for r in rows)/sum(r['req'] for r in rows)),1),high_req_share=round(100*sum(r['req'] for r in high)/sum(r['req'] for r in rows),1))
# P2
rng=random.Random(7); rows=[]
for i in range(420):
    overdue=rng.choice([0,0,0,15,35,65,95]); util=rng.uniform(.1,1.15); trend=rng.uniform(-.2,.25); req_inc=rng.random()<.38
    deteriorating = overdue>60 or (util>.9 and trend<0)
    action='suspend' if overdue>90 else 'hold increase' if deteriorating else 'approve/review'
    rows.append(dict(overdue=overdue,util=util,trend=trend,req=req_inc,det=deteriorating,action=action))
req=[r for r in rows if r['req']]; badreq=[r for r in req if r['det']]
p2=dict(n=420,requests=len(req),bad_requests=len(badreq),bad_pct=round(100*len(badreq)/len(req),1),suspend=sum(r['action']=='suspend' for r in rows),overdue60=sum(r['overdue']>60 for r in rows),overdue_pct=round(100*sum(r['overdue']>60 for r in rows)/420,1))
# P3
rng=random.Random(11); rows=[]
for i in range(960):
    bu=rng.choice(['HVAC','Controls','Fire','Security']); closing=rng.random()<.35
    days=rng.uniform(.5,6)+(2.0 if closing else 0); doc_gap=rng.random()<(.28 if closing else .14); doa_gap=rng.random()<.09
    rows.append(dict(bu=bu,closing=closing,days=days,doc=doc_gap,doa=doa_gap))
sla=5
breach=[r for r in rows if r['days']>sla]; closing=[r for r in rows if r['closing']]
# triage: closing queue prioritised, checklist cuts doc gaps 60%, days -30% for closing
after_breach=sum((r['days']*.7 if r['closing'] else r['days'])>sla for r in rows)
p3=dict(n=960,breach=len(breach),breach_pct=round(100*len(breach)/960,1),closing_breach_pct=round(100*sum(r['days']>sla for r in closing)/len(closing),1),doc_gap_pct=round(100*sum(r['doc'] for r in rows)/960,1),doa_gap=sum(r['doa'] for r in rows),after_breach_pct=round(100*after_breach/960,1))
print(json.dumps({'p1':p1,'p2':p2,'p3':p3},indent=1))
(base/'metrics.json').write_text(json.dumps({'p1':p1,'p2':p2,'p3':p3},indent=1))
