"""
Day 23/30: Compress Data Before Storage/Transfers.
"""

import time
import tracemalloc
import statistics
import os
from codecarbon import EmissionsTracker


def measure_performance(func, repeats=5):
    """
    Measures execution time and peak memory usage for a function.
    Returns mean execution time, standard deviation, peak memory in MB, and file size in bytes.
    """
    times = []
    peak_memories = []
    file_sizes = []

    for _ in range(repeats):
        tracemalloc.start()
        start_time = time.perf_counter()

        func()

        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Capture file size before deletion
        size = 0
        if os.path.exists("tmp/large_dataset.json"):
            size = os.path.getsize("tmp/large_dataset.json")
            os.remove("tmp/large_dataset.json")
        elif os.path.exists("tmp/large_dataset.json.gz"):
            size = os.path.getsize("tmp/large_dataset.json.gz")
            os.remove("tmp/large_dataset.json.gz")
        file_sizes.append(size)

        times.append(end_time - start_time)
        peak_memories.append(peak / 1024 / 1024)  # Convert to MB

    mean_time = statistics.mean(times)
    std_time = statistics.stdev(times) if repeats > 1 else 0
    mean_memory = statistics.mean(peak_memories)
    mean_file_size = statistics.mean(file_sizes)

    return mean_time, std_time, mean_memory, mean_file_size


def inefficient_approach():
    """
    Inefficient Approach (Higher Carbon Footprint).
    """
    import json

    def save_large_dataset(data, filename):
        with open(filename, "w") as f:
            json.dump(data, f)

    large_data = [{"id": i, "values": [j for j in range(100)]} for i in range(10000)]
    save_large_dataset(large_data, "tmp/large_dataset.json")


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import json
    import gzip

    def save_compressed_dataset(data, filename):
        with gzip.open(filename, "wt") as f:
            json.dump(data, f)

    large_data = [{"id": i, "values": [j for j in range(100)]} for i in range(10000)]
    save_compressed_dataset(large_data, "tmp/large_dataset.json.gz")


if __name__ == "__main__":
    repeats = 50

    # Suppress codecarbon warnings by configuring the tracker
    tracker_config = {
        "save_to_file": False,
        "logging_logger": None,
        "log_level": "error",
        "allow_multiple_runs": True,
    }

    # Measure inefficient approach
    tracker1 = EmissionsTracker(**tracker_config)
    tracker1.start()
    mean_time, std_time, mean_memory, file_size1 = measure_performance(
        inefficient_approach, repeats
    )
    emissions1 = tracker1.stop()
    print("Inefficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"File Size: {file_size1 / 1024:.2f} KB")
    print(f"Estimated emissions: {emissions1:.6f} kg CO₂")
    print("-" * 50)

    # Measure efficient approach
    tracker2 = EmissionsTracker(**tracker_config)
    tracker2.start()
    mean_time, std_time, mean_memory, file_size2 = measure_performance(
        efficient_approach, repeats
    )
    emissions2 = tracker2.stop()
    print("Efficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"File Size: {file_size2 / 1024:.2f} KB")
    print(f"Estimated emissions: {emissions2:.6f} kg CO₂")
    print("-" * 50)
