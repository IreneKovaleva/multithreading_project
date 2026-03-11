import os
import time
from concurrent.futures import ThreadPoolExecutor
from utils.text_generator import generate_io_test_data


def count_words_in_file(filepath: str) -> int:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return len(f.read().split())
    except Exception:
        return 0


def recursive_search_and_count(path: str, executor: ThreadPoolExecutor = None) -> int:
    total_words = 0
    try:
        entries = os.listdir(path)
    except PermissionError:
        return 0

    files_to_process = []

    for entry in entries:
        full_path = os.path.join(path, entry)

        if os.path.isdir(full_path):
            total_words += recursive_search_and_count(full_path, executor)
        elif os.path.isfile(full_path) and entry.endswith(".txt"):
            if executor:
                files_to_process.append(executor.submit(count_words_in_file, full_path))
            else:
                total_words += count_words_in_file(full_path)

    if executor and files_to_process:
        for future in files_to_process:
            total_words += future.result()

    return total_words


def io_bound_tasks(workers: int):
    root_dir = "temp_files"
    generate_io_test_data(root_dir)

    start_seq = time.perf_counter()
    total_seq = recursive_search_and_count(root_dir)
    duration_seq = time.perf_counter() - start_seq

    print(f"--- Sequential count ---")
    print(f"    Total words counted: {total_seq}")
    print(f"--- Sequential recursive count total time: {duration_seq:.4f} s ---")
    print("-" * 40)

    start_par = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as executor:
        total_par = recursive_search_and_count(root_dir, executor)
    duration_par = time.perf_counter() - start_par

    print(f"--- Multithreaded recursive count ---")
    print(f"    Threads used: {workers}")
    print(f"    Total words counted multithreaded: {total_par}")
    print(f"    Total time: {duration_par:.4f} s")
    print("-" * 40)