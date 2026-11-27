# OS Resource Manager Simulator
**Integrated Python + Bash Operating Systems Capstone**

## 1. Overview
This menu-driven simulator demonstrates core OS resource-management ideas using reproducible inputs and clear metrics. It is an educational simulator; it does not change the host operating system's process scheduler, memory, or disk.

## 2. Modules
| Module | Algorithms / functionality | Output |
|---|---|---|
| CPU scheduling | FCFS, non-preemptive SJF, non-preemptive Priority, Round Robin | Completion, turnaround, waiting, response, timeline |
| Memory | First Fit, Best Fit, Worst Fit | Allocation map, remaining holes, free memory |
| Deadlock | Banker's safety algorithm | Need matrix, safe/unsafe state, safe sequence |
| Disk | FCFS, SSTF, SCAN, LOOK | Request order, head path, total/average movement |
| Analysis | Fixed benchmark workloads | CSV comparisons, text report, optional charts |
| Bash integration | Host/kernel/filesystem information | Safe read-only system information |

## 3. Requirements
- Python 3.9+
- Bash (Linux/macOS, or Git Bash/WSL on Windows)
- Optional: `matplotlib` for charts

Install optional dependency:
```bash
python3 -m pip install -r requirements.txt
```

## 4. Run
Linux/macOS/WSL/Git Bash:
```bash
chmod +x scripts/*.sh
./scripts/run.sh
```
Or run directly:
```bash
python3 main.py
```
Windows: use WSL or Git Bash for the Bash scripts. The Python menu can be launched with `py main.py`, but the system-info option requires Bash.

## 5. Run tests
```bash
./scripts/test.sh
```
Or:
```bash
python3 -m unittest discover -s tests -v
```

## 6. Generate analysis/report
Select **5** in the menu, or run:
```bash
./scripts/generate_report.sh
```
Files are written to `data/`:
- `scheduling_comparison.csv`
- `memory_comparison.csv`
- `disk_comparison.csv`
- `analysis_report.txt`
- `cpu_waiting_comparison.png` and `disk_movement_comparison.png` when matplotlib is installed

Interactive module outputs:
- `scheduling_results.csv`
- `memory_results.csv`
- `activity.log`

## 7. Sample input
### CPU
```text
Processes: 3
P1: arrival=0 burst=5 priority=2
P2: arrival=1 burst=3 priority=1
P3: arrival=2 burst=1 priority=3
Algorithm: Compare all
Round Robin quantum: 2
```
### Memory
```text
Blocks: 100 500 200 300
Requests: 212 417 112 426
Compare all
```
### Banker safety
```text
Processes=5, resource types=3
Available: 3 3 2
Allocation:
0 1 0
2 0 0
3 0 2
2 1 1
0 0 2
Max:
7 5 3
3 2 2
9 0 2
2 2 2
4 3 3
```
### Disk
```text
Cylinders=200
Head=53
Queue: 98 183 37 122 14 124 65 67
Compare all; direction right
```

## 8. Performance metrics
- Turnaround time = Completion Time − Arrival Time
- Waiting time = Turnaround Time − CPU Burst Time
- Response time = First CPU Start − Arrival Time
- Disk head movement = sum of absolute differences between consecutive head positions
- Memory utilization/fragmentation is represented by remaining free space and the largest free block; a large total free space split into small holes can still fail a request.

## 9. Testing and reliability
The test suite covers valid allocation, failed allocation, CPU scheduling metrics, invalid burst values, Banker safe/unsafe states, disk movement and out-of-range requests. Interactive functions validate integer input and dimensions. Module functions raise `ValueError` for invalid data, which makes them testable and reusable.

## 10. Suggested demonstration
1. Show the main menu and Bash system-information output.
2. Run CPU comparison and explain waiting/turnaround/response.
3. Run memory comparison with the same block/request dataset.
4. Enter the classic Banker dataset and show its safe sequence.
5. Run disk comparison and explain movement.
6. Generate the analysis report and open the CSV/chart files.
7. Run the test suite and show all tests passing.

## 11. Limitations / future improvements
This is a discrete simulation, not a kernel-level implementation. CPU SJF and Priority are non-preemptive. Memory is represented as a list of contiguous free blocks; compaction and paging are not modeled. Banker is a safety check, not a live resource manager. Disk SCAN/LOOK use a single selected direction. Future work could add preemptive scheduling, paging/TLB, resource-request simulation, and a GUI.

## 12. Repository structure
```text
os_resource_capstone/
├── main.py
├── modules/
│   ├── scheduler.py
│   ├── memory.py
│   ├── deadlock.py
│   ├── disk.py
│   ├── analysis.py
│   └── utils.py
├── scripts/
│   ├── run.sh
│   ├── test.sh
│   ├── generate_report.sh
│   └── system_info.sh
├── tests/
├── data/
├── requirements.txt
└── README.md
```
