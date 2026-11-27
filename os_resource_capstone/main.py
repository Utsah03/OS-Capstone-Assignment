#!/usr/bin/env python3
"""Integrated OS Resource Manager Simulator (Python + Bash)."""
from modules.scheduler import run_scheduler_menu
from modules.memory import run_memory_menu
from modules.deadlock import run_deadlock_menu
from modules.disk import run_disk_menu
from modules.analysis import run_analysis
from modules.utils import banner, read_int, pause, append_log
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def system_info():
    script = ROOT / "scripts" / "system_info.sh"
    try:
        result = subprocess.run(["bash", str(script)], capture_output=True, text=True, timeout=5)
        print(result.stdout or result.stderr)
        append_log("Executed Bash system information utility.")
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Bash integration failed: {exc}")
        append_log(f"Bash integration error: {exc}")

def main():
    banner("OS RESOURCE MANAGER SIMULATOR")
    while True:
        print("\nMAIN MENU")
        print("1. CPU Process Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Detection / Banker Safety")
        print("4. Disk Scheduling")
        print("5. Analysis & Algorithm Comparison")
        print("6. System Information (Bash)")
        print("7. Run Test Suite")
        print("0. Exit")
        choice = read_int("Choose an option: ", 0, 7)
        if choice == 1: run_scheduler_menu()
        elif choice == 2: run_memory_menu()
        elif choice == 3: run_deadlock_menu()
        elif choice == 4: run_disk_menu()
        elif choice == 5: run_analysis()
        elif choice == 6: system_info()
        elif choice == 7:
            try:
                result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                                       cwd=ROOT, text=True)
                print(f"\nTest suite exit code: {result.returncode}")
                append_log(f"Test suite completed with exit code {result.returncode}")
            except OSError as exc: print(f"Could not run tests: {exc}")
        else:
            print("Thank you for using the simulator.")
            append_log("Application closed.")
            break
        pause()

if __name__ == "__main__":
    main()
