import os
from tasks.cpu_tasks import cpu_bound_tasks
from tasks.memory_tasks import memory_bound_tasks
from tasks.io_tasks import io_bound_tasks

if __name__ == "__main__":
    max_cores = os.cpu_count() or 4
    print(f"System logical cores: {max_cores}")

    worker_options = [2, 4, max_cores, 32]

    for worker_qty in worker_options:
        print(f"\n{'=' * 25} TESTING WITH {worker_qty} WORKERS/THREADS {'=' * 25}")

        print("CPU BOUND TASKS")
        cpu_bound_tasks(worker_qty)

        print("MEMORY BOUND TASKS")
        memory_bound_tasks(worker_qty)

        print("I/O BOUND TASKS")
        io_bound_tasks(worker_qty)