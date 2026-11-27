"""Contiguous memory allocation: First Fit, Best Fit and Worst Fit."""
from modules.utils import read_int, read_int_list, append_log, banner
from pathlib import Path
import csv

def allocate(blocks, requests, strategy):
    if strategy not in ("FIRST","BEST","WORST"): raise ValueError("Unknown strategy")
    if any(x < 0 for x in blocks+requests): raise ValueError("Sizes cannot be negative")
    free=list(blocks); results=[]
    for i,size in enumerate(requests,1):
        candidates=[j for j,b in enumerate(free) if b>=size]
        if not candidates:
            results.append({"request":i,"size":size,"block":None,"remaining":None})
            continue
        if strategy=="FIRST": j=candidates[0]
        elif strategy=="BEST": j=min(candidates,key=lambda x:free[x])
        else: j=max(candidates,key=lambda x:free[x])
        free[j]-=size
        results.append({"request":i,"size":size,"block":j+1,"remaining":free[j]})
    return {"results":results,"free_blocks":free,"total_free":sum(free),
            "largest_free":max(free) if free else 0}

def run_memory_menu():
    banner("MEMORY MANAGEMENT")
    blocks=read_int_list("Enter memory block sizes (space separated): ",minimum=1)
    requests=read_int_list("Enter process memory requests: ",minimum=1)
    print("1 First Fit  2 Best Fit  3 Worst Fit  4 Compare all")
    choice=read_int("Select: ",1,4)
    strategies=["FIRST","BEST","WORST"] if choice==4 else [["FIRST","BEST","WORST"][choice-1]]
    path=Path(__file__).resolve().parents[1]/"data"/"memory_results.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["strategy","process","request","block","remaining"])
        for strategy in strategies:
            result=allocate(blocks,requests,strategy)
            print(f"\n{strategy} FIT")
            for r in result["results"]:
                status=f"Block {r['block']} (remaining {r['remaining']})" if r["block"] else "Not allocated"
                print(f"Process {r['request']} size {r['size']}: {status}")
                writer.writerow([strategy,r["request"],r["size"],r["block"],r["remaining"]])
            print(f"Free memory: {result['total_free']} | Largest free block: {result['largest_free']}")
    append_log(f"Memory allocation compared: {','.join(strategies)}")
    print(f"Saved results to {path}")
