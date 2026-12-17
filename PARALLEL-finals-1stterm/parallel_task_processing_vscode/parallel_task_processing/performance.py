"""Member 4: benchmark both methods, compare results, and save test records."""

import csv
from pathlib import Path

from parallel_adapter import process_parallel
from sequential import process_sequential

RESULTS_FILE = Path(__file__).resolve().parent / "results" / "performance_results.csv"


def compare_methods(numbers: list[int]) -> dict:
    """Run both methods on the same data and return timings and comparison."""
    sequential_result, sequential_time = process_sequential(numbers)
    parallel_result, parallel_time, actual_workers = process_parallel(numbers)

    if sequential_result != parallel_result:
        raise RuntimeError("Sequential and parallel results do not match.")

    if parallel_time > 0:
        speedup = sequential_time / parallel_time
    else:
        speedup = 0.0

    if sequential_time < parallel_time:
        conclusion = "Sequential processing was faster for this workload."
    elif parallel_time < sequential_time:
        conclusion = "Parallel processing was faster for this workload."
    else:
        conclusion = "Both methods took approximately the same time."

    return {
        "dataset_size": len(numbers),
        "workers": actual_workers,
        "sequential_result": sequential_result,
        "parallel_result": parallel_result,
        "sequential_time": sequential_time,
        "parallel_time": parallel_time,
        "speedup": speedup,
        "conclusion": conclusion,
    }


def save_result(comparison: dict) -> None:
    """Append a benchmark row to results/performance_results.csv."""
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    file_exists = RESULTS_FILE.exists() and RESULTS_FILE.stat().st_size > 0

    with RESULTS_FILE.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=[
                "dataset_size",
                "workers",
                "sequential_time_seconds",
                "parallel_time_seconds",
                "speedup",
                "faster_method",
            ],
        )
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "dataset_size": comparison["dataset_size"],
                "workers": comparison["workers"],
                "sequential_time_seconds": f"{comparison['sequential_time']:.6f}",
                "parallel_time_seconds": f"{comparison['parallel_time']:.6f}",
                "speedup": f"{comparison['speedup']:.4f}",
                "faster_method": comparison["conclusion"],
            }
        )


def display_results(
    sequential_result: dict | None = None,
    parallel_result: dict | None = None,
    comparison: dict | None = None,
) -> None:
    """Print whichever results have been calculated so far."""
    if sequential_result is None and parallel_result is None:
        print("\nNo processing results yet. Run sequential, parallel, or comparison first.")
        return

    if sequential_result is not None:
        print("\nLatest sequential result:")
        display_statistics(sequential_result)
    if parallel_result is not None:
        print("\nLatest parallel result:")
        display_statistics(parallel_result)
    if comparison is not None:
        print(
            f"\nLatest comparison: sequential={comparison['sequential_time']:.6f}s, "
            f"parallel={comparison['parallel_time']:.6f}s, "
            f"speedup={comparison['speedup']:.2f}x"
        )


def display_statistics(result: dict) -> None:
    """Print the shared statistics fields for one processing result."""
    print(f"  Count: {result['count']:,}")
    print(f"  Total: {result['total']:,}")
    print(f"  Average: {result['average']:.2f}")
    print(f"  Minimum: {result['minimum']}")
    print(f"  Maximum: {result['maximum']}")
    print(f"  Even numbers: {result['even_count']:,}")
    print(f"  Odd numbers: {result['odd_count']:,}")
