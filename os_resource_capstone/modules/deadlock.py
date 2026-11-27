"""Banker's safety algorithm and deadlock detection."""
from modules.utils import read_int, read_int_list, append_log, banner

def banker_safety(available, allocation, maximum):
    if len(allocation)!=len(maximum): raise ValueError("Allocation and Max rows must match")
    if any(len(row)!=len(available) for row in allocation+maximum): raise ValueError("Matrix columns must match resource count")
    if any(available[j]<0 for j in range(len(available))): raise ValueError("Available values cannot be negative")
    need=[]
    for a,m in zip(allocation,maximum):
        if any(a[j]>m[j] for j in range(len(available))): raise ValueError("Allocation cannot exceed Max")
        need.append([m[j]-a[j] for j in range(len(available))])
    work=available[:]; finish=[False]*len(allocation); sequence=[]
    while True:
        found=False
        for i in range(len(allocation)):
            if not finish[i] and all(need[i][j]<=work[j] for j in range(len(work))):
                work=[work[j]+allocation[i][j] for j in range(len(work))]
                finish[i]=True; sequence.append(i); found=True
        if not found: break
    return {"safe":all(finish),"sequence":sequence,"need":need,"work":work,
            "unfinished":[i for i,f in enumerate(finish) if not f]}

def run_deadlock_menu():
    banner("DEADLOCK DETECTION / BANKER SAFETY")
    p=read_int("Number of processes: ",1,10)
    r=read_int("Number of resource types: ",1,10)
    available=read_int_list(f"Available vector ({r} values): ",expected=r)
    allocation=[]; maximum=[]
    for i in range(p):
        allocation.append(read_int_list(f"P{i} Allocation ({r} values): ",expected=r))
    for i in range(p):
        maximum.append(read_int_list(f"P{i} Max demand ({r} values): ",expected=r))
    result=banker_safety(available,allocation,maximum)
    print("\nNeed matrix:")
    for i,row in enumerate(result["need"]): print(f"P{i}: {row}")
    if result["safe"]:
        print("SYSTEM IS IN A SAFE STATE")
        print("Safe sequence: " + " -> ".join(f"P{i}" for i in result["sequence"]))
    else:
        print("UNSAFE STATE: no complete safe sequence exists.")
        print("Processes unable to finish: " + ", ".join(f"P{i}" for i in result["unfinished"]))
    append_log("Banker safety analysis completed: "+("safe" if result["safe"] else "unsafe"))
