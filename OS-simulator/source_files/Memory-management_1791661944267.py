
def memory_management(blocks, processes, method):
    allocation = [-1] * len(processes)
    used = [False] * len(blocks)
    
    for i, process in enumerate(processes):
        available = []

        for j, block in enumerate(blocks):
            if not used[j] and block >= process:
                available.append(j)

        if not available:
            continue

        if method == "First Fit":
            chosen = available[0]

        elif method == "Best Fit":
            chosen = min(available, key=lambda j: blocks[j])

        elif method == "Worst Fit":
            chosen = max(available, key=lambda j: blocks[j])

        allocation[i] = chosen
        used[chosen] = True

    # DISPLAY  TABLE
    print("\n" + "=" * 75)
    print(f"          {method.upper()} MEMORY MANAGEMENT ")
    print("=" * 75)

    print(f"{'Process':<12}{'Process Size':<16}"
          f"{'Memory Block':<17}{'Block Size':<14}"
          f"{'Unused Space':<14}{'Status'}")
    print("-" * 75)

    for i, process in enumerate(processes):
        if allocation[i] != -1:
            block_index = allocation[i]
            unused = blocks[block_index] - process

            print(
                f"P{i + 1:<11}"
                f"{process:<16}"
                f"{'Block ' + str(block_index + 1):<17}"
                f"{blocks[block_index]:<14}"
                f"{unused:<14}"
                f"Allocated"
            )
        else:
            print(
                f"P{i + 1:<11}"
                f"{process:<16}"
                f"{'None':<17}"
                f"{'-':<14}"
                f"{'-':<14}"
                f"Not Allocated"
            )

    # DISPLAY ALLOCATION
    print("\n ALLOCATION DETAILS")
    print("-" * 45)

    for j, block in enumerate(blocks):
        process_found = False

        for i, allocated_block in enumerate(allocation):
            if allocated_block == j:
                print(
                    f"Block {j + 1} ({block} KB) --> "
                    f"P{i + 1} ({processes[i]} KB)"
                )
                print(f"  Unused space: {block - processes[i]} KB")
                process_found = True
                break

        if not process_found:
            print(f"Block {j + 1} ({block} KB) --> EMPTY")

    print("=" * 75)


def main():
    print("=" * 40)
    print("    MEMORY MANAGEMENT")
    print("=" * 40)

    blocks = []
    processes = []

    try:
        n = int(input("Enter number of memory blocks: "))

        if n <= 0:
            print("Enter a number greater than zero.")
            return

        for i in range(n):
            size = int(input(f"Enter size of Block {i + 1} (KB): "))
            if size <= 0:
                print("Block size must be greater than zero.")
                return
            blocks.append(size)

        p = int(input("\nEnter number of processes: "))

        if p <= 0:
            print("Enter a number greater than zero.")
            return

        for i in range(p):
            size = int(input(f"Enter size of P{i + 1} (KB): "))
            if size <= 0:
                print("Process size must be greater than zero.")
                return
            processes.append(size)

        while True:
            print("\n========== MENU ==========")
            print("1. First Fit")
            print("2. Best Fit")
            print("3. Worst Fit")
            print("4. Exit")

            choice = input("Choose an option (1-5): ").strip()

            if choice == "1":
                memory_management(blocks, processes, "First Fit")

            elif choice == "2":
                memory_management(blocks, processes, "Best Fit")

            elif choice == "3":
                memory_management(blocks, processes, "Worst Fit")

            elif choice == "4":
                break

            else:
                print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

    except ValueError:
        print("Invalid input. Please enter whole numbers only.")


if __name__ == "__main__":
    main()
