"""
Day 29/30: Use Stream Processing for Large Data.
"""

import time
import tracemalloc
import statistics
from codecarbon import EmissionsTracker


def measure_performance(func, repeats=5):
    """
    Measures execution time and peak memory usage for a function.
    Returns mean execution time, standard deviation, and peak memory in MB.
    """
    times = []
    peak_memories = []

    for _ in range(repeats):
        tracemalloc.start()
        start_time = time.perf_counter()

        func()

        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        times.append(end_time - start_time)
        peak_memories.append(peak / 1024 / 1024)  # Convert to MB

    mean_time = statistics.mean(times)
    std_time = statistics.stdev(times) if repeats > 1 else 0
    mean_memory = statistics.mean(peak_memories)

    return mean_time, std_time, mean_memory


def inefficient_approach():
    """
    Inefficient Approach (Higher Carbon Footprint).
    """
    def process_large_file(filename):
        with open(filename, "r") as file:
            data = file.readlines()

        results = []
        for line in data:
            processed_line = line.strip().upper()
            results.append(processed_line)

        with open("output.txt", "w") as out_file:
            out_file.writelines(results)

    process_large_file("tmp/large_file.txt")


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    def stream_process_large_file(filename):
        with open(filename, "r") as in_file, open("output.txt", "w") as out_file:
            for line in in_file:
                processed_line = line.strip().upper()
                out_file.write(processed_line + "\n")

    stream_process_large_file("tmp/large_file.txt")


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
    mean_time, std_time, mean_memory = measure_performance(
        inefficient_approach, repeats
    )
    emissions1 = tracker1.stop()
    print("Inefficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Estimated emissions: {emissions1:.6f} kg CO₂")
    print("-" * 50)

    # Measure efficient approach
    tracker2 = EmissionsTracker(**tracker_config)
    tracker2.start()
    mean_time, std_time, mean_memory = measure_performance(efficient_approach, repeats)
    emissions2 = tracker2.stop()
    print("Efficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Estimated emissions: {emissions2:.6f} kg CO₂")
    print("-" * 50)
