# Sequential Processing
import time
import random

# 1. Generate data ( na random numbers)
data = [random.randint(1, 1000) for _ in range(100000)]
print(f" Generating {len(data)} random numbers")

# 2. Sequential Processing 
start = time.time()

# Numerical Analysis 
total = sum(data)
average = total / len(data)
minimum = min(data)
maximum = max(data)

#Number Classification 
even = 0
odd = 0
for num in data:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

end = time.time()

# 3. Display 
print("=== SEQUENTIAL RESULT ===")
print(f"Total: {total}")
print(f"Average: {average}")
print(f"Min: {minimum} Max: {maximum}")
print(f"Even: {even} Odd: {odd}")
print(f"Time: {end - start:.4f} seconds")