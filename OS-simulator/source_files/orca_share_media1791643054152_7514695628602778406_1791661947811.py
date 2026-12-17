# ========================================================
#  PROCESS MANAGEMENT 
# ========================================================
def process_management():
    processes = [] 
    next_pid = 101
    while True:
        print("--Process Management--")
        print("\n1. Create a process")
        print("2. Terminate a process")
        print("3. Display processes")
        print("4. Change process state")
        print("5. Back to Main Menu")
        choice = input("Enter choice: ")
        if choice == "1":
            name = input("Enter process name: ").strip()
            if not name:
                print("Invalid process name!")
                continue
            # Process -> Ready
            print(f"Process {name} created with PID {next_pid} [State: New]")
            proc = {"pid": next_pid, "name": name, "state": "Ready"}
            processes.append(proc)
            print(f"New -> Ready: Process {next_pid} is now in Ready state")
            next_pid += 1
        #Terminate
        elif choice == "2":
            try:
                pid = int(input("Enter PID to terminate: "))
            except:
                print("Invalid PID! Must be a number.")
                continue
            found = False
            for p in processes:
                if p["pid"] == pid:
                    print(f"Terminating {p['name']} [{p['state']} -> Terminated]")
                    processes.remove(p)
                    found = True
                    print(f"Process {pid} Terminated.")
                    break
            if not found:
                print(f"PID {pid} not found!")
        #Display
        elif choice == "3":
            if not processes:
                print("\nNo processes.")
            else:
                print("\nPID Process State")
                print("----------------------------------------")
                for p in processes:
                    print(f"{p['pid']} {p['name']:<15} {p['state']}")
        #Change
        elif choice == "4":
            try:
                pid = int(input("Enter PID to change state: "))
            except:
                print("Invalid PID!")
                continue
            target = None
            for p in processes:
                if p["pid"] == pid:
                    target = p
                    break
            if not target:
                print(f"PID {pid} not found!")
                continue
            print("Valid states: New, Ready, Running, Waiting, Terminated")
            new_state = input("Enter new state: ").strip().capitalize()
            if new_state not in ["New", "Ready", "Running", "Waiting", "Terminated"]:
                print("Invalid state!")
                continue
            old_state = target["state"]
            print(f"{old_state} -> {new_state}")
            if new_state == "Terminated":
                processes.remove(target)
                print(f"Process {pid} moved to Terminated and removed.")
            else:
                target["state"] = new_state
        elif choice == "5":
            break
        else:
            print("Invalid choice!")
# ========================================================
#  PROCESS MANAGEMENT 
# ========================================================

if __name__ == "__main__":
    process_management()