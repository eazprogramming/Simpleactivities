import platform
import os 
import sys
import shutil

print("=== System Information ===")

print("Operating System :", platform.system(), platform.release())

print("CPU              :", platform.processor(), f"({os.cpu_count()} cores)")

if sys.platform == "ios" or platform.system() == "iOS":
    print("Memory           : (Restricted by iOS security)")
    print("Processes        : (Restricted by iOS security)")
    print("Running Processes: (Restricted by iOS security)")
else:
    import subprocess
    if platform.system() == "Windows":
        try:
            mem_data = subprocess.getoutput("wmic computersystem get TotalPhysicalMemory")
            mem_number = "".join(filter(str.isdigit, mem_data))
            if mem_number:
                print("Memory           :", int(mem_number) // (1024**3), "GB")
            
            tasks = subprocess.getoutput("tasklist")
            print("Processes        :", max(0, len(tasks.splitlines()) - 3))
            
            running = subprocess.getoutput('tasklist /fi "STATUS eq RUNNING"')
            print("Running Processes:", max(0, len(running.splitlines()) - 3))
        except Exception:
            print("Memory/Processes : (Unavailable)")
    else:
        
        try:
            with open("/proc/meminfo", "r") as file:
                mem_kb = "".join(filter(str.isdigit, file.readline()))
                print("Memory           :", int(mem_kb) // (1024**2), "GB")
        except Exception:
            print("Memory           : (Needs Windows or Linux)")
            
        try:
            tasks = subprocess.getoutput("ps -e")
            print("Processes        :", max(0, len(tasks.splitlines()) - 1))
            
            states = subprocess.getoutput("ps -e -o state")
            print("Running Processes:", states.count("R"))
        except Exception:
            print("Processes        : (Restricted or Unavailable)")
            print("Running Processes: (Restricted or Unavailable)")

try:
    drive = "C:\\" if platform.system() == "Windows" else "/"
    storage = shutil.disk_usage(drive)
    print("Storage          :", storage.total // (1024**3), "GB")
except Exception:
    print("Storage          : (Unavailable)")