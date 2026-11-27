"""CPU scheduling algorithms: FCFS, SJF, Priority and Round Robin."""
from modules.utils import read_int, append_log, banner, save_text
import csv
from pathlib import Path

def schedule(processes, algorithm="FCFS", quantum=2):
    """Return process metric rows and aggregate averages.
    Each process: {'pid':str,'arrival':int,'burst':int,'priority':int}.
    Lower priority number means higher priority.
    """
    if not processes: raise ValueError("At least one process is required.")
    if any(p["burst"] <= 0 or p["arrival"] < 0 for p in processes):
        raise ValueError("Burst must be positive and arrival must be non-negative.")
    if algorithm == "RR" and quantum <= 0: raise ValueError("Quantum must be positive.")
    remaining = {p["pid"]: p["burst"] for p in processes}
    by_pid = {p["pid"]: dict(p) for p in processes}
    first_start, completion = {}, {}
    timeline, time = [], 0
    ready = []
    arrived = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    idx = 0
    if algorithm in ("FCFS", "SJF", "PRIORITY"):
        pending = list(arrived)
        while pending:
            available = [p for p in pending if p["arrival"] <= time]
            if not available:
                time = pending[0]["arrival"]
                available = [p for p in pending if p["arrival"] <= time]
            if algorithm == "FCFS": chosen = min(available, key=lambda p: (p["arrival"], p["pid"]))
            elif algorithm == "SJF": chosen = min(available, key=lambda p: (p["burst"], p["arrival"], p["pid"]))
            else: chosen = min(available, key=lambda p: (p["priority"], p["arrival"], p["pid"]))
            pending.remove(chosen)
            start = time
            first_start.setdefault(chosen["pid"], start)
            time += chosen["burst"]
            completion[chosen["pid"]] = time
            timeline.append((chosen["pid"], start, time))
    elif algorithm == "RR":
        while idx < len(arrived) or ready:
            if not ready and idx < len(arrived) and time < arrived[idx]["arrival"]:
                time = arrived[idx]["arrival"]
            while idx < len(arrived) and arrived[idx]["arrival"] <= time:
                ready.append(arrived[idx]); idx += 1
            p = ready.pop(0)
            pid = p["pid"]
            first_start.setdefault(pid, time)
            run = min(quantum, remaining[pid])
            start = time; time += run; remaining[pid] -= run
            timeline.append((pid, start, time))
            while idx < len(arrived) and arrived[idx]["arrival"] <= time:
                ready.append(arrived[idx]); idx += 1
            if remaining[pid] > 0: ready.append(p)
            else: completion[pid] = time
    else:
        raise ValueError("Unknown algorithm.")
    rows=[]
    for p in processes:
        pid=p["pid"]; ct=completion[pid]
        tat=ct-p["arrival"]; wt=tat-p["burst"]
        response=first_start[pid]-p["arrival"]
        rows.append({"pid":pid,"arrival":p["arrival"],"burst":p["burst"],
                     "priority":p["priority"],"start":first_start[pid],
                     "completion":ct,"turnaround":tat,"waiting":wt,"response":response})
    n=len(rows)
    averages={k:sum(r[k] for r in rows)/n for k in ("turnaround","waiting","response")}
    return {"rows":rows,"averages":averages,"timeline":timeline}

def print_result(result, algorithm):
    print(f"\n{algorithm} RESULTS")
    print(f"{'PID':<8}{'AT':>5}{'BT':>5}{'CT':>6}{'TAT':>6}{'WT':>6}{'RT':>6}")
    for r in result["rows"]:
        print(f"{r['pid']:<8}{r['arrival']:>5}{r['burst']:>5}{r['completion']:>6}{r['turnaround']:>6}{r['waiting']:>6}{r['response']:>6}")
    a=result["averages"]
    print(f"Average turnaround: {a['turnaround']:.2f}")
    print(f"Average waiting:    {a['waiting']:.2f}")
    print(f"Average response:   {a['response']:.2f}")
    print("Timeline: " + " | ".join(f"{pid}[{s}-{e}]" for pid,s,e in result["timeline"]))

def run_scheduler_menu():
    banner("CPU PROCESS SCHEDULING")
    n=read_int("Number of processes (1-20): ",1,20)
    processes=[]
    for i in range(n):
        print(f"Process P{i+1}")
        arrival=read_int("  Arrival time: ",0)
        burst=read_int("  Burst time: ",1)
        priority=read_int("  Priority (lower = higher): ",0)
        processes.append({"pid":f"P{i+1}","arrival":arrival,"burst":burst,"priority":priority})
    print("Algorithms: 1 FCFS  2 SJF  3 Priority  4 Round Robin  5 Compare all")
    choice=read_int("Select: ",1,5)
    algs=["FCFS","SJF","PRIORITY","RR"] if choice==5 else [["FCFS","SJF","PRIORITY","RR"][choice-1]]
    output=[]
    for alg in algs:
        q=read_int("Round Robin quantum: ",1) if alg=="RR" else 2
        result=schedule(processes,alg,q)
        print_result(result,alg)
        output.append((alg,result))
    path=Path(__file__).resolve().parents[1]/"data"/"scheduling_results.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["algorithm","pid","arrival","burst","completion","turnaround","waiting","response"])
        for alg,res in output:
            for r in res["rows"]:
                writer.writerow([alg,r["pid"],r["arrival"],r["burst"],r["completion"],r["turnaround"],r["waiting"],r["response"]])
    append_log(f"Scheduling executed: {','.join(algs)}; results saved to {path.name}")
    print(f"Saved detailed results to {path}")
