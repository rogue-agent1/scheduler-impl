#!/usr/bin/env python3
"""scheduler_impl - Process scheduler simulations (FCFS, SJF, RR)."""
import sys
from collections import deque
class Process:
    def __init__(s,pid,arrival,burst):s.pid=pid;s.arrival=arrival;s.burst=burst;s.remaining=burst;s.start=-1;s.finish=-1
def fcfs(processes):
    procs=sorted(processes,key=lambda p:p.arrival);time=0;results=[]
    for p in procs:
        if time<p.arrival:time=p.arrival
        p.start=time;p.finish=time+p.burst;time=p.finish
        results.append({"pid":p.pid,"start":p.start,"finish":p.finish,"wait":p.start-p.arrival,"turnaround":p.finish-p.arrival})
    return results
def sjf(processes):
    procs=sorted(processes,key=lambda p:(p.arrival,p.burst));ready=[];time=0;results=[];done=set()
    while len(done)<len(procs):
        for p in procs:
            if p.arrival<=time and p.pid not in done and p not in ready:ready.append(p)
        if not ready:time+=1;continue
        ready.sort(key=lambda p:p.burst);p=ready.pop(0);done.add(p.pid)
        p.start=time;p.finish=time+p.burst;time=p.finish
        results.append({"pid":p.pid,"start":p.start,"finish":p.finish,"wait":p.start-p.arrival,"turnaround":p.finish-p.arrival})
    return results
def round_robin(processes,quantum=2):
    procs=sorted(processes,key=lambda p:p.arrival);q=deque();time=0;results={};idx=0
    for p in procs:p.remaining=p.burst;results[p.pid]={"pid":p.pid,"start":-1,"finish":-1}
    while idx<len(procs) or q:
        while idx<len(procs) and procs[idx].arrival<=time:q.append(procs[idx]);idx+=1
        if not q:time+=1;continue
        p=q.popleft()
        if results[p.pid]["start"]==-1:results[p.pid]["start"]=time
        run=min(quantum,p.remaining);p.remaining-=run;time+=run
        while idx<len(procs) and procs[idx].arrival<=time:q.append(procs[idx]);idx+=1
        if p.remaining>0:q.append(p)
        else:results[p.pid]["finish"]=time;results[p.pid]["wait"]=time-p.arrival-p.burst;results[p.pid]["turnaround"]=time-p.arrival
    return list(results.values())
if __name__=="__main__":
    procs=[(1,0,6),(2,1,8),(3,2,7),(4,3,3)]
    for name,fn in[("FCFS",fcfs),("SJF",sjf),("RR(q=2)",lambda p:round_robin(p,2))]:
        ps=[Process(*p) for p in procs];results=fn(ps)
        avg_wait=sum(r["wait"] for r in results)/len(results)
        print(f"{name}: avg wait={avg_wait:.1f}")
