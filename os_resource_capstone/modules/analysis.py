"""Reproducible algorithm comparison and report/chart generation."""
from modules.scheduler import schedule
from modules.memory import allocate
from modules.disk import disk_schedule
from modules.utils import append_log, banner
from pathlib import Path
import csv, random

def run_analysis():
    banner("ANALYSIS & ALGORITHM COMPARISON")
    root=Path(__file__).resolve().parents[1]; data=root/"data"; data.mkdir(exist_ok=True)
    # Fixed dataset means every run produces repeatable comparisons.
    processes=[
        {"pid":"P1","arrival":0,"burst":7,"priority":2},
        {"pid":"P2","arrival":2,"burst":4,"priority":1},
        {"pid":"P3","arrival":4,"burst":1,"priority":3},
        {"pid":"P4","arrival":5,"burst":4,"priority":2},
        {"pid":"P5","arrival":6,"burst":6,"priority":0},
    ]
    sched=[]
    for alg in ("FCFS","SJF","PRIORITY","RR"):
        r=schedule(processes,alg,quantum=3)
        sched.append({"algorithm":alg,**r["averages"]})
    with (data/"scheduling_comparison.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=sched[0].keys());w.writeheader();w.writerows(sched)
    blocks=[100,500,200,300,600]; requests=[212,417,112,426,95,300,250]
    mem=[]
    for alg in ("FIRST","BEST","WORST"):
        r=allocate(blocks,requests,alg)
        mem.append({"algorithm":alg,"total_free":r["total_free"],"largest_free":r["largest_free"],
                    "allocated":sum(x["block"] is not None for x in r["results"])})
    with (data/"memory_comparison.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=mem[0].keys());w.writeheader();w.writerows(mem)
    queue=[98,183,37,122,14,124,65,67]; head=53; cylinders=200
    disk=[]
    for alg in ("FCFS","SSTF","SCAN","LOOK"):
        r=disk_schedule(queue,head,cylinders,alg,"right")
        disk.append({"algorithm":alg,"movement":r["total_movement"],"average":r["average_movement"]})
    with (data/"disk_comparison.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=disk[0].keys());w.writeheader();w.writerows(disk)
    print("CPU scheduling (lower is better):")
    for r in sched: print(f"  {r['algorithm']:<9} waiting={r['waiting']:.2f}, turnaround={r['turnaround']:.2f}, response={r['response']:.2f}")
    print("\nMemory allocation (higher allocated count is better):")
    for r in mem: print(f"  {r['algorithm']:<6} allocated={r['allocated']}/{len(requests)}, free={r['total_free']}, largest hole={r['largest_free']}")
    print("\nDisk scheduling (lower movement is better):")
    for r in disk: print(f"  {r['algorithm']:<6} movement={r['movement']}, average={r['average']:.2f}")
    report=["OS RESOURCE MANAGER SIMULATOR — ANALYSIS REPORT","",
            "Dataset: fixed sample dataset embedded in modules/analysis.py.",
            "CPU: FCFS, SJF, Priority and Round Robin are compared using average waiting, turnaround and response time.",
            "Memory: First Fit, Best Fit and Worst Fit are compared by successful allocations, remaining free memory and largest free block.",
            "Disk: FCFS, SSTF, SCAN and LOOK are compared by total and average head movement.",
            "Interpretation: No single algorithm is best for every workload. CPU results depend on burst/arrival/priority; memory fit depends on request/block order; disk movement depends on request geometry and direction.",
            "CSV files are saved in data/ for reproducible inspection.",
            ""]
    report += ["CPU results:"]+[str(r) for r in sched]+["","Memory results:"]+[str(r) for r in mem]+["","Disk results:"]+[str(r) for r in disk]
    (data/"analysis_report.txt").write_text("\n".join(report),encoding="utf-8")
    try:
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots()
        ax.bar([r["algorithm"] for r in sched],[r["waiting"] for r in sched])
        ax.set_title("CPU Algorithms: Average Waiting Time");ax.set_ylabel("Time units");ax.set_xlabel("Algorithm")
        fig.tight_layout();fig.savefig(data/"cpu_waiting_comparison.png",dpi=150);plt.close(fig)
        fig,ax=plt.subplots()
        ax.bar([r["algorithm"] for r in disk],[r["movement"] for r in disk])
        ax.set_title("Disk Algorithms: Total Head Movement");ax.set_ylabel("Cylinders");ax.set_xlabel("Algorithm")
        fig.tight_layout();fig.savefig(data/"disk_movement_comparison.png",dpi=150);plt.close(fig)
        print("\nCharts saved (matplotlib).")
    except ImportError:
        print("\nmatplotlib not installed; CSV and text report are still generated.")
    append_log("Analysis comparison/report generated.")
    print(f"CSV files and report saved in {data}")
