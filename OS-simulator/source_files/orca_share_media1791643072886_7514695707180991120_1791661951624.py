# ========================================================
# CPU SCHEDULING 
# ========================================================
def cpu_scheduling():
    def get_input():
        try:
            n = int(input("Enter number of processes: "))
            if n <= 0:
                print("Number must be > 0")
                return None
        except:
            print("Invalid input! Please enter a number.")
            return None
        procs = []
        for i in range(n):
            print(f"\nProcess P{i+1}:")
            try:
                arrival = int(input(" Arrival: "))
                burst = int(input(" Burst: "))
                priority = int(input(" Priority: "))
                if burst <= 0:
                    print("Burst must be > 0")
                    return None
            except:
                print("Invalid input! Please enter numbers only.")
                return None
            procs.append({"id": f"P{i+1}", "arrival": arrival, "burst": burst, "priority": priority, "remaining": burst})
        return procs

    def display_results(procs, gantt, calc_type="non-preemptive"):
        # gantt = [(id, start, end),...]
        # Calculate CT, TAT, WT, RT
        ct = {}
        first_start = {}
        for pid, start, end in gantt:
            if pid not in first_start:
                first_start[pid] = start
            ct[pid] = end
        print("\nGANTT CHART")
        gantt_str = ""
        time_str = ""
        #| P1 | P2 | P3 | P1 | / 0 8 12 18 20
        line1 = "|"
        times = []
        if gantt:
            times.append(gantt[0][1])
        for pid, s, e in gantt:
            line1 += f" {pid} |"
            times.append(e)
        print(line1)
        # print times under
        time_line = ""
        for t in times:
            time_line += f"{t} "
        print(" ".join(map(str, times)))
        print("\nAnd calculate:")
        total_wt = 0
        total_tat = 0
        print(f"{'Process':<10}{'Arrival':<10}{'Burst':<10}{'Priority':<10}{'WT':<10}{'TAT':<10}{'RT':<10}")
        for p in procs:
            pid = p["id"]
            tat = ct[pid] - p["arrival"]
            wt = tat - p["burst"]
            rt = first_start[pid] - p["arrival"]
            total_wt += wt
            total_tat += tat
            print(f"{pid:<10}{p['arrival']:<10}{p['burst']:<10}{p['priority']:<10}{wt:<10}{tat:<10}{rt:<10}")
        print(f"\nAverage Waiting Time: {total_wt/len(procs):.2f}")
        print(f"Average Turnaround Time: {total_tat/len(procs):.2f}")

    while True:
        print("\n2. CPU Scheduling")
        print("\n--- CPU Scheduling Menu ---")
        print("1. FCFS")
        print("2. SJF")
        print("3. Round Robin")
        print("4. Priority Scheduling")
        print("5. Back to Main Menu")
        choice = input("Enter choice: ")
        #1. FCFS
        if choice == "1":
            procs = get_input()
            if not procs:
                continue
            procs.sort(key=lambda x: x["arrival"])
            time = 0
            gantt = []
            for p in procs:
                if time < p["arrival"]:
                    time = p["arrival"]
                gantt.append((p["id"], time, time + p["burst"]))
                time += p["burst"]
            display_results(procs, gantt)
            #SJf
        elif choice == "2":
            procs = get_input()
            if not procs:
                continue
            import copy
            remaining = copy.deepcopy(procs)
            remaining.sort(key=lambda x: x["arrival"])
            time = 0
            gantt = []
            done = []
            while remaining:
                avail = [p for p in remaining if p["arrival"] <= time]
                if not avail:
                    time = min(p["arrival"] for p in remaining)
                    continue
                avail.sort(key=lambda x: x["burst"])
                curr = avail[0]
                gantt.append((curr["id"], time, time + curr["burst"]))
                time += curr["burst"]
                remaining.remove(curr)
                done.append(curr)
            display_results(procs, gantt)
            #round robin
        elif choice == "3":
            procs = get_input()
            if not procs:
                continue
            try:
                quantum = int(input("Enter Time Quantum: "))
                if quantum <= 0:
                    print("Quantum must be > 0")
                    continue
            except:
                print("Invalid quantum!")
                continue
            import copy
            remaining = copy.deepcopy(procs)
            remaining.sort(key=lambda x: x["arrival"])
            queue = []
            time = 0
            gantt = []
            idx = 0
            while idx < len(remaining) and remaining[idx]["arrival"] <= time:
                queue.append(remaining[idx])
                idx += 1
            while queue or idx < len(remaining):
                if not queue:
                    time = remaining[idx]["arrival"]
                    while idx < len(remaining) and remaining[idx]["arrival"] <= time:
                        queue.append(remaining[idx])
                        idx += 1
                    continue
                curr = queue.pop(0)
                exec_t = min(quantum, curr["remaining"])
                gantt.append((curr["id"], time, time + exec_t))
                time += exec_t
                curr["remaining"] -= exec_t
                while idx < len(remaining) and remaining[idx]["arrival"] <= time:
                    queue.append(remaining[idx])
                    idx += 1
                if curr["remaining"] > 0:
                    queue.append(curr)
            display_results(procs, gantt)
            #priority Scheduling
        elif choice == "4":
            procs = get_input()
            if not procs:
                continue
            import copy
            remaining = copy.deepcopy(procs)
            remaining.sort(key=lambda x: x["arrival"])
            time = 0
            gantt = []
            while remaining:
                avail = [p for p in remaining if p["arrival"] <= time]
                if not avail:
                    time = min(p["arrival"] for p in remaining)
                    continue
                avail.sort(key=lambda x: x["priority"])
                curr = avail[0]
                gantt.append((curr["id"], time, time + curr["burst"]))
                time += curr["burst"]
                remaining.remove(curr)
            display_results(procs, gantt)
        elif choice == "5":
            break
        else:
            print("Invalid choice! Please enter 1-5.")

# ========================================================
# PART 2: CPU SCHEDULING - END
# ========================================================

if __name__ == "__main__":
    cpu_scheduling()