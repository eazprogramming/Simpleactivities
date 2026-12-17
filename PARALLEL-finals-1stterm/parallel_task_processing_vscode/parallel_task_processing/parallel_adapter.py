

from parallel import parallel_processing


def process_parallel(numbers: list[int]) -> tuple[dict[str, int | float], float, int]:

    results, elapsed = parallel_processing(numbers)
    count = len(numbers)
    actual_workers = min(4, count) if count else 0

    shared_result: dict[str, int | float] = {
        "count": count,
        "total": int(results["total"]),
        "average": float(results["average"]),
        "minimum": int(results["minimum"]) if results["minimum"] is not None else 0,
        "maximum": int(results["maximum"]) if results["maximum"] is not None else 0,
        "even_count": int(results["even"]),
        "odd_count": int(results["odd"]),
    }
    return shared_result, elapsed, actual_workers
