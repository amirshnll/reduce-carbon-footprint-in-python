"""
Day 19/30: Batch API Requests Instead of Making Many Small Calls.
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
    import requests

    def get_user_data_individual(user_ids):
        results = []
        for user_id in user_ids:
            response = requests.get(f"http://127.0.0.1:8000/users/{user_id}")
            if response.status_code == 200:
                results.append(response.json())
        return results

    user_ids = list(range(1, 101))
    user_data = get_user_data_individual(user_ids)


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import requests

    def get_user_data_batched(user_ids, batch_size=25):
        results = []
        for i in range(0, len(user_ids), batch_size):
            batch = user_ids[i : i + batch_size]
            response = requests.get(
                "http://127.0.0.1:8000/users",
                params={"ids": ",".join(str(id) for id in batch)},
            )
            if response.status_code == 200:
                results.extend(response.json())
        return results

    user_ids = list(range(1, 101))
    user_data = get_user_data_batched(user_ids)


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
