"""Member 1: menu, system integration, and program entry point."""

from data_generator import generate_data
from parallel_adapter import process_parallel
from performance import compare_methods, display_results, display_statistics, save_result
from sequential import process_sequential


def read_positive_integer(prompt: str, default: int | None = None) -> int:
    """Read a positive integer, optionally using a default when input is blank."""
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        try:
            number = int(value)
            if number > 0:
                return number
        except ValueError:
            pass
        print("Please enter a whole number greater than zero.")


def main() -> None:
    data: list[int] = []
    sequential_result: dict | None = None
    parallel_result: dict | None = None
    latest_comparison: dict | None = None

    while True:
        print("\n" + "=" * 48)
        print("       PARALLEL TASK PROCESSING SYSTEM")
        print("=" * 48)
        print("[1] Generate data")
        print("[2] Sequential processing")
        print("[3] Parallel processing")
        print("[4] Compare performance (runs both methods)")
        print("[5] Display latest results")
        print("[6] Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            size = read_positive_integer(
                "How many numbers should be generated? [100000]: ", default=100_000
            )
            data = generate_data(size)
            sequential_result = None
            parallel_result = None
            latest_comparison = None
            print(f"\nGenerated {len(data):,} random numbers (values from 1 to 1,000).")

        elif choice == "2":
            if not data:
                print("\nGenerate data first using menu option 1.")
                continue
            sequential_result, elapsed = process_sequential(data)
            print("\n=== SEQUENTIAL PROCESSING ===")
            display_statistics(sequential_result)
            print(f"Execution time: {elapsed:.6f} seconds")

        elif choice == "3":
            if not data:
                print("\nGenerate data first using menu option 1.")
                continue
            parallel_result, elapsed, workers = process_parallel(data)
            print("\n=== PARALLEL PROCESSING ===")
            print(f"Worker processes: {workers}")
            display_statistics(parallel_result)
            print(f"Execution time: {elapsed:.6f} seconds")

        elif choice == "4":
            if not data:
                print("\nGenerate data first using menu option 1.")
                continue
            print(f"\nComparing both methods using the same {len(data):,} numbers...")
            latest_comparison = compare_methods(data)
            sequential_result = latest_comparison["sequential_result"]
            parallel_result = latest_comparison["parallel_result"]
            workers = latest_comparison["workers"]
            save_result(latest_comparison)
            print("\n=== SEQUENTIAL RESULT ===")
            display_results(sequential_result)
            print(f"Execution time: {latest_comparison['sequential_time']:.6f} seconds")
            print("\n=== PARALLEL RESULT ===")
            print(f"Worker processes: {workers}")
            display_results(parallel_result)
            print(f"Execution time: {latest_comparison['parallel_time']:.6f} seconds")
            print("\n=== PERFORMANCE COMPARISON ===")
            print(f"Sequential time: {latest_comparison['sequential_time']:.6f} seconds")
            print(f"Parallel time:   {latest_comparison['parallel_time']:.6f} seconds")
            print(f"Speedup:         {latest_comparison['speedup']:.2f}x")
            print(latest_comparison["conclusion"])
            print("This test was added to results/performance_results.csv.")

        elif choice == "5":
            display_results(sequential_result, parallel_result, latest_comparison)

        elif choice == "6":
            print("\nProgram completed. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select a number from 1 to 6.")

if __name__ == "__main__":
    # Required for safe multiprocessing startup, especially on Windows/VS Code.
    from multiprocessing import freeze_support

    freeze_support()
    main()
