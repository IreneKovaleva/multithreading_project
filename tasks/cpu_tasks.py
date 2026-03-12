import random
import time
import math
from concurrent.futures import ProcessPoolExecutor

"""
Calculates an approximate value of Pi using the Monte Carlo method.
Args:
    iterations (int): The number of random points to generate for the estimation.
Returns:
    float: The estimated value of Pi.
"""
def calculate_pi_monte_carlo(iterations: int) -> float:
    count = 0
    for _ in range(iterations):
        x, y = random.random(), random.random()
        if (pow(x, 2) + pow(y, 2)) < 1:
            count += 1
    return 4 * count / iterations

"""
Computes the prime factors of a given integer.
Args:
    n (int): The number to factorize.
Returns:
    list[int]: A list of prime factors of the number n.
"""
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

"""
Determines whether a given integer is a prime number.
Args:
    n (int): The number to check for primality.
Returns:
    bool: True if the number is prime, False otherwise.
"""
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

"""
Identifies all prime numbers within a specified numerical range.
Args:
    range_tuple (tuple[int, int]): A tuple containing the start and end values of the range.
Returns:
    list[int]: A list of prime numbers found within the range.
"""
def find_primes_in_range(range_tuple: tuple[int, int]) -> list[int]:
    start, end = range_tuple
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

"""
Runs a collection of tasks one after another in a single process.
Args:
    func: The function to be executed for each task.
    tasks: An iterable of arguments to be passed to the function.
Returns:
    list: A list containing the results of each task execution.
"""
def run_sequential(func, tasks):
    start = time.perf_counter()
    results = [func(task) for task in tasks]
    duration = time.perf_counter() - start
    print(f"--- Sequential {func.__name__} ---")
    print(f"    Tasks {tasks}")
    print(f"    Tasks processed: {len(tasks)}")
    print(f"--- Sequential {func.__name__} total time: {duration:.4f} s ---")
    print("-" * 40)

    return results

"""
Runs a collection of tasks in parallel using a pool of worker processes.
Args:
    func: The function to be executed for each task.
    tasks: An iterable of arguments to be passed to the function.
    workers (int, optional): The number of worker processes to use. Defaults to None.
Returns:
    list: A list containing the results of each task execution.
"""
def run_multiprocessed(func, tasks, workers=None):
    num_workers = min(workers, len(tasks))

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=num_workers) as executor:
        results = list(executor.map(func, tasks))

    duration = time.perf_counter() - start

    print(f"--- Multiprocessed {func.__name__} ---")
    print(f"    Tasks {tasks}")
    print(f"    Workers used: {num_workers}")
    print(f"    Tasks processed: {len(tasks)}")
    print(f"    Total time: {duration:.4f} s")
    print("-" * 40)

    return results

"""
Orchestrates the execution and performance evaluation of various CPU-bound tasks.
Args:
    workers (int): The number of workers to use for multiprocessed execution.
"""
def cpu_bound_tasks(workers: int):
    # Monte Karlo
    pi_tasks = [10**9, 10**9, 10**9, 10**9]

    run_sequential(calculate_pi_monte_carlo, pi_tasks)
    run_multiprocessed(calculate_pi_monte_carlo, pi_tasks, workers)

    # Factorization
    big_digits = [random.randint(10**14, 10**15) for _ in range(8)]
    fixed_digits = [304576991137792, 658386204005483, 986965265517902, 471561100132453, 799582378559402, 113274922219200, 834079916792396, 858672783766912]

    run_sequential(factorize_number, fixed_digits)
    run_multiprocessed(factorize_number, fixed_digits,workers)

    # Primes in range
    prime_ranges = [tuple(sorted((random.randint(1, 500000), random.randint(500001, 1000000)))) for _ in range(4)]

    run_sequential(find_primes_in_range, prime_ranges)
    run_multiprocessed(find_primes_in_range, prime_ranges, workers)



