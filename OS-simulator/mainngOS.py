

from pathlib import Path
import runpy

#importing pathlib again para sa loc 
#tool din to run a python file para sa isa pang python file

#__file__ yung file na to which is mainngOS.py
#get the file sa source file to the current file
SOURCE = Path(__file__).resolve().parent / "source_files"
#ipapakita ano yung kukunin sa loob ng folder ng sourcefile 
LAMAN = {
    "1": ("Process Management", "orca_share_media1791643054152_7514695628602778406_1791661947811.py"),
    "2": ("CPU Scheduling", "orca_share_media1791643072886_7514695707180991120_1791661951624.py"),
    "3": ("Memory Management", "Memory-management_1791661944267.py"),
    "4": ("File Management", "File-management_1791661956463.py"),
    "5": ("System Information", "SYSINFO_1791661940204.py"),
}
#ayan yung laman parang dictionary may num narin para sa key

"""def display_menu():
    print("\n" + "=" * 44)
    print("       OPERATING SYSTEM SIMULATOR")
    print("=" * 44)
    print("1. Process Management")
    print("2. CPU Scheduling")
    print("3. Memory Management")
    print("4. File Management")
    print("5. System Information")
    print("6. Exit")"""

#dito irurunn yung mga asa menu
def run_component(title, filename):
    component_path = SOURCE / filename #bubuksan sourcefile
    if not component_path.is_file(): #if hindi available
        print(f"Cannot start {title}: source file not found: {component_path}")
        return

    print(f"\nOpening {title}...")
    try: #ggamitin yung runpy to run afile
        runpy.run_path(str(component_path), run_name="__main__")
    except Exception as error:
        print(f"\n{title} stopped because of an error: {error}")

    input("\nPress Enter to return to the main menu...")


def main():
    while True: #ilalagay yung function na display_menu
        display_menu()
        choice = input("Enter choice: ").strip()
        #tas if 6 exit na
        if choice == "6":
            print("Exiting Operating System Simulator.")
            break #stop naang lop

        component = LAMAN.get(choice)
        if component is None: #if wala ang key which is numberkanina
            print(" Please enter a number from 1 to 6 only.")
            continue #continue the loop

        run_component(*component) #running the component adress 


def display_menu():
    print("\n" + "=" * 44)
    print("       OPERATING SYSTEM SIMULATOR")
    print("=" * 44)
    print("1. Process Management")
    print("2. CPU Scheduling")
    print("3. Memory Management")
    print("4. File Management")
    print("5. System Information")
    print("6. Exit")

if __name__ == "__main__":
    main()
