"""
Day 17/30: Use Context Managers (with open(...)) to Auto-Close Resources.
"""

import time
import tracemalloc
import statistics
from codecarbon import EmissionsTracker
import random


def measure_performance(func, repeats=5):
    """
    Measures execution time and peak memory usage for a function.
    Returns mean execution time, standard deviation, and peak memory in MB.
    """
    times = []
    peak_memories = []
    leak_counts = []

    for _ in range(repeats):
        tracemalloc.start()
        start_time = time.perf_counter()

        # Adding error simulation to test resource leaks
        try:
            if random.random() < 0.3:  # 30% chance of error
                raise Exception("Random error simulation")
            func()
            leak_counts.append(0)  # No leak
        except Exception as e:
            leak_counts.append(1)  # Potential leak

        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        times.append(end_time - start_time)
        peak_memories.append(peak / 1024 / 1024)  # Convert to MB

    mean_time = statistics.mean(times)
    std_time = statistics.stdev(times) if repeats > 1 else 0
    mean_memory = statistics.mean(peak_memories)
    leak_risk = (
        sum(leak_counts) / len(leak_counts)
    ) * 100  # Calculate leak risk percentage

    return mean_time, std_time, mean_memory, leak_risk


def inefficient_approach():
    """
    Inefficient Approach (Higher Carbon Footprint).
    """
    def process_file(filename):
        file = open(filename, "r")
        data = file.read()
        result = data.upper()
        file.close()
        return result

    try:
        result = process_file("tmp/large_file.txt")
    except Exception as e:
        print(f"Error: {e}")


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    def process_file_with_context(filename):
        with open(filename, "r") as file:
            data = file.read()
            result = data.upper()
        return result

    try:
        result = process_file_with_context("tmp/large_file.txt")
    except Exception as e:
        print(f"Error: {e}")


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
    mean_time, std_time, mean_memory, leak_risk = measure_performance(
        inefficient_approach, repeats
    )
    emissions1 = tracker1.stop()
    print("Inefficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Risk of Leaks: {leak_risk:.1f}%")
    print(f"Estimated emissions: {emissions1:.6f} kg CO₂")
    print("-" * 50)

    # Measure efficient approach
    tracker2 = EmissionsTracker(**tracker_config)
    tracker2.start()
    mean_time, std_time, mean_memory, leak_risk = measure_performance(
        efficient_approach, repeats
    )
    emissions2 = tracker2.stop()
    print("Efficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Risk of Leaks: {leak_risk:.1f}%")
    print(f"Estimated emissions: {emissions2:.6f} kg CO₂")
    print("-" * 50)
