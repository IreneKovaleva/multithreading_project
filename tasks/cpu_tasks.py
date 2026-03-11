import os
import random
import time
import math
from concurrent.futures import ProcessPoolExecutor

"""Calculates Pi using the Monte Carlo method."""
def calculate_pi_monte_carlo(iterations: int) -> float:
    count = 0
    for _ in range(iterations):
        x, y = random.random(), random.random()
        if (pow(x, 2) + pow(y, 2)) < 1:
            count += 1
    return 4 * count / iterations

"""Finds prime factors of a large number."""
def factorize_number(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

"""Check if number is prime."""
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

"""Finds all prime numbers in a given range."""
def find_primes_in_range(range_tuple: tuple[int, int]) -> list[int]:
    start, end = range_tuple
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

"""Executes tasks sequentially."""
def run_sequential(func, tasks):
    start = time.perf_counter()
    results = [func(task) for task in tasks]
    duration = time.perf_counter() - start
    print(f"--- Іequential {func.__name__} ---")
    print(f"    Tasks processed: {len(tasks)}")
    print(f"--- Sequential {func.__name__} total time: {duration:.4f} s ---")
    print("-" * 40)

    return results

"""Executes tasks using multiple processes and shows worker count."""
def run_multiprocessed(func, tasks, workers=None):
    num_workers = min(workers, len(tasks))

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=num_workers) as executor:
        results = list(executor.map(func, tasks))

    duration = time.perf_counter() - start

    print(f"--- Multiprocessed {func.__name__} ---")
    print(f"    Workers used: {num_workers}")
    print(f"    Tasks processed: {len(tasks)}")
    print(f"    Total time: {duration:.4f} s")
    print("-" * 40)

    return results


def cpu_bound_tasks(workers: int):
    # Monte Karlo
    pi_tasks = [10**2, 10**4, 10**6, 10**9]

    run_sequential(calculate_pi_monte_carlo, pi_tasks)
    run_multiprocessed(calculate_pi_monte_carlo, pi_tasks, workers)

    # Factorization
    big_digits = [random.randint(10**14, 10**15) for _ in range(8)]

    run_sequential(factorize_number, big_digits)
    run_multiprocessed(factorize_number, big_digits,workers)

    # Primes in range
    prime_ranges = [tuple(sorted((random.randint(1, 500000), random.randint(500001, 1000000)))) for _ in range(4)]

    run_sequential(find_primes_in_range, prime_ranges)
    run_multiprocessed(find_primes_in_range, prime_ranges, workers)



