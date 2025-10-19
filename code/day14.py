"""
Day 14/30: Profile Your Code with cProfile to Find Hotspots.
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
    def process_data(data):
        result1 = step1(data)
        result2 = step2(result1)
        result3 = step3(result2)
        return result3

    def step1(data):
        return [item * 2 for item in data]

    def step2(data):
        return [item + 10 for item in data]

    def step3(data):
        return sum(data)

    large_data = list(range(1000000))
    result = process_data(large_data)


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import cProfile
    import pstats
    from pstats import SortKey

    def process_data(data):
        result1 = step1(data)
        result2 = step2(result1)
        result3 = step3(result2)
        return result3

    def step1(data):
        return [item * 2 for item in data]

    def step2(data):
        return [item + 10 for item in data]

    def step3(data):
        return sum(data)

    def profile_code():
        large_data = list(range(1000000))

        profiler = cProfile.Profile()
        profiler.enable()
        result = process_data(large_data)
        profiler.disable()

        stats = pstats.Stats(profiler).sort_stats(SortKey.CUMULATIVE)
        # stats.print_stats(10)

        return result

    result = profile_code()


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
