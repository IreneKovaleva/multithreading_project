import numpy as np
import time
from concurrent.futures import ProcessPoolExecutor

"""
Creates a square matrix of a given size and performs its physical transposition.
This is a memory-bound task limited by RAM access speed.
Args:
    size (int): The size of the square matrix (number of rows and columns).
Returns:
    bool: True upon successful completion.
"""
def transpose_matrix_task(size: int) -> bool:
    matrix = np.random.rand(size, size).astype(np.float32)
    _ = matrix.transpose().copy()
    return True

"""
Performs memory-bound task analysis by comparing sequential and multiprocessed execution.
Args:
    workers (int): The number of worker processes to use for parallel execution.
"""
def memory_bound_tasks(workers: int):
    matrix_size = 10000
    num_tasks = 8
    tasks = [matrix_size] * num_tasks
    actual_workers = min(workers, num_tasks)

    start_seq = time.perf_counter()
    for _ in range(num_tasks):
        transpose_matrix_task(matrix_size)
    duration_seq = time.perf_counter() - start_seq
    print(f"--- Sequential transpose_matrix ---")
    print(f"    Tasks processed: {num_tasks}")
    print(f"--- Sequential transpose_matrix total time: {duration_seq:.4f} s ---")
    print("-" * 40)

    start_mp = time.perf_counter()
    with ProcessPoolExecutor(max_workers=actual_workers) as executor:
        list(executor.map(transpose_matrix_task, tasks))
    duration_mp = time.perf_counter() - start_mp

    print(f"--- Multiprocessed transpose_matrix ---")
    print(f"    Workers used: {actual_workers}")
    print(f"    Tasks processed: {num_tasks}")
    print(f"    Total time: {duration_mp:.4f} s")
    print("-" * 40)

