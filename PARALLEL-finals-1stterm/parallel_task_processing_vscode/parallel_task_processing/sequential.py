"""Member 2: sequential numerical analysis and number classification."""

import time


def calculate_statistics(numbers: list[int]) -> dict[str, int | float]:
    
    if not numbers:
        raise ValueError("Cannot process an empty dataset.")

    total = 0
    even_count = 0
    odd_count = 0

    for number in numbers:
        total += number
        if number % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    count = len(numbers)
    return {
        "count": count,
        "total": total,
        "average": total / count,
        "minimum": min(numbers),
        "maximum": max(numbers),
        "even_count": even_count,
        "odd_count": odd_count,
    }


def process_sequential(numbers: list[int]) -> tuple[dict[str, int | float], float]:
    """Run the sequential calculation and return its result and elapsed seconds."""
    start = time.perf_counter()
    result = calculate_statistics(numbers)
    elapsed = time.perf_counter() - start
    return result, elapsed
