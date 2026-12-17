

import random


def generate_data(size: int, low: int = 1, high: int = 1_000) -> list[int]:
   
    if size <= 0:
        raise ValueError("Dataset size must be greater than zero.")
    if low > high:
        raise ValueError("The lowest value cannot be greater than the highest value.")

    generator = random.Random()
    return [generator.randint(low, high) for _ in range(size)]
