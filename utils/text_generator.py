import os
import random
import string


def generate_io_test_data(root_dir="temp_files", num_files=1000, max_depth=3):
    if not os.path.exists(root_dir):
        os.makedirs(root_dir)

    directories = [root_dir]

    for i in range(10):
        parent = random.choice(directories)
        if parent.count(os.sep) - root_dir.count(os.sep) < max_depth:
            new_dir = os.path.join(parent, f"subdir_{i}")
            os.makedirs(new_dir, exist_ok=True)
            directories.append(new_dir)

    for i in range(num_files):
        target_dir = random.choice(directories)
        file_path = os.path.join(target_dir, f"file_{i}.txt")

        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                content = " ".join("".join(random.choices(string.ascii_lowercase, k=5)) for _ in range(100))
                f.write(content)

    return root_dir