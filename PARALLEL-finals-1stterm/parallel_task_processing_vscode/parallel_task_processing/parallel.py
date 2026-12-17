
import multiprocessing
import random
import time
import traceback


def process_chunk(numbers):
    return {
        "total": sum(numbers),
        "even": sum(1 for n in numbers if n % 2 == 0),
        "odd": sum(1 for n in numbers if n % 2 != 0),
        "minimum": min(numbers) if numbers else None,
        "maximum": max(numbers) if numbers else None
    }


def parallel_processing(data):
    start = time.perf_counter()

    if not data:
        return {
            "total": 0,
            "average": 0,
            "even": 0,
            "odd": 0,
            "minimum": None,
            "maximum": None
        }, 0.0

    process_count = min(4, len(data))

    chunk_size = (
        len(data) + process_count - 1
    ) // process_count

    chunks = [
        data[i:i + chunk_size]
        for i in range(0, len(data), chunk_size)
    ]

    print("Number of processes:", process_count, flush=True)
    print("Number of chunks:", len(chunks), flush=True)

    # Use Windows-compatible multiprocessing
    context = multiprocessing.get_context("spawn")

    with context.Pool(processes=process_count) as pool:
        partial_results = pool.map(process_chunk, chunks)

    total = sum(r["total"] for r in partial_results)
    even = sum(r["even"] for r in partial_results)
    odd = sum(r["odd"] for r in partial_results)

    minimum = min(r["minimum"] for r in partial_results)
    maximum = max(r["maximum"] for r in partial_results)

    results = {
        "total": total,
        "average": total / len(data),
        "even": even,
        "odd": odd,
        "minimum": minimum,
        "maximum": maximum
    }

    elapsed = time.perf_counter() - start

    return results, elapsed


def main():
    print("=" * 40)
    print("   PARALLEL PROCESSING SYSTEM")
    print("=" * 40)

    try:
        size = int(input("Enter number of data values: "))

        if size <= 0:
            print("Enter a number greater than zero.")
            return

        print("\nGenerating data...", flush=True)

        data = [
            random.randint(1, 100)
            for _ in range(size)
        ]

        print("Data generated:", len(data))
        print("Sample data:", data[:10])
        print("\nStarting parallel processing...", flush=True)

        results, elapsed = parallel_processing(data)

        print("\n=== PARALLEL RESULTS ===")

        for key, value in results.items():
            if key == "average":
                value = round(value, 2)

            print(f"{key.capitalize()}: {value}")

        print(
            "\nExecution time:",
            round(elapsed, 6),
            "seconds"
        )

        print("\nProcessing completed successfully!")

    except Exception:
        print("\nAn error occurred:")
        traceback.print_exc()

    finally:
        input("\nPress ENTER to close the program...")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
