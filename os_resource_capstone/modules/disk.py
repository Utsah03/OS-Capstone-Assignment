"""Disk head scheduling: FCFS, SSTF, SCAN and LOOK."""
from modules.utils import read_int, read_int_list, append_log, banner

def disk_schedule(requests, head, cylinders, algorithm="FCFS", direction="right"):
    if cylinders<=0 or not 0<=head<cylinders: raise ValueError("Invalid disk geometry/head")
    if any(x<0 or x>=cylinders for x in requests): raise ValueError("Request outside disk range")
    pending=requests[:]; order=[]; current=head
    if algorithm=="FCFS": order=pending
    elif algorithm=="SSTF":
        while pending:
            nxt=min(pending,key=lambda x:(abs(x-current),x)); order.append(nxt); pending.remove(nxt); current=nxt
        current=head
    elif algorithm in ("SCAN","LOOK"):
        left=sorted([x for x in pending if x<head],reverse=True)
        right=sorted([x for x in pending if x>=head])
        if direction=="left":
            order=left+right if algorithm=="LOOK" else left+([0] if (not left or left[-1]!=0) else [])+right
        else:
            order=right+left if algorithm=="LOOK" else right+([cylinders-1] if (not right or right[-1]!=cylinders-1) else [])+left
    else: raise ValueError("Unknown disk algorithm")
    total=0; path=[head]
    for target in order:
        total+=abs(target-current); current=target; path.append(current)
    return {"order":order,"total_movement":total,"path":path,
            "average_movement":total/len(requests) if requests else 0}

def run_disk_menu():
    banner("DISK SCHEDULING")
    cylinders=read_int("Number of cylinders: ",1)
    head=read_int("Initial head position: ",0,cylinders-1)
    requests=read_int_list("Disk request queue: ",minimum=0)
    if any(x>=cylinders for x in requests):
        print("Request position must be below cylinder count."); return
    print("1 FCFS  2 SSTF  3 SCAN  4 LOOK  5 Compare all")
    choice=read_int("Select: ",1,5)
    direction="right"
    if choice in (3,4,5):
        direction=input("Direction (left/right) [right]: ").strip().lower() or "right"
        if direction not in ("left","right"): print("Invalid direction."); return
    algs=["FCFS","SSTF","SCAN","LOOK"] if choice==5 else [["FCFS","SSTF","SCAN","LOOK"][choice-1]]
    for alg in algs:
        result=disk_schedule(requests,head,cylinders,alg,direction)
        print(f"\n{alg}: order={result['order']}, movement={result['total_movement']} cylinders, "
              f"average={result['average_movement']:.2f}")
        print("Head path: "+" -> ".join(map(str,result["path"])))
    append_log("Disk scheduling executed: "+",".join(algs))
