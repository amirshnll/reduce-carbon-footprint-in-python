"""
Day 25/30: Use Efficient Serialization (parquet, feather) Instead of CSV.
"""

import os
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

        # Delete file
        if os.path.exists("tmp/large_data.csv"):
            size = os.path.getsize("tmp/large_data.csv")
            os.remove("tmp/large_data.csv")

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
    import pandas as pd
    import numpy as np
    import time

    def save_and_load_csv(df, filename):
        start = time.time()
        df.to_csv(filename, index=False)
        save_time = time.time() - start

        start = time.time()
        loaded_df = pd.read_csv(filename)
        load_time = time.time() - start

        return save_time, load_time

    large_df = pd.DataFrame(np.random.rand(1000000, 10))
    save_time, load_time = save_and_load_csv(large_df, "tmp/large_data.csv")
    return save_time, load_time


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import pandas as pd
    import time

    def save_and_load_parquet(df, filename):
        start = time.time()
        df.to_parquet(filename)
        save_time = time.time() - start

        start = time.time()
        loaded_df = pd.read_parquet(filename)
        load_time = time.time() - start

        return save_time, load_time

    import numpy as np

    large_df = pd.DataFrame(np.random.rand(1000000, 10))
    save_time, load_time = save_and_load_parquet(large_df, "tmp/large_data.parquet")
    return save_time, load_time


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
        lambda: inefficient_approach(), repeats
    )
    emissions1 = tracker1.stop()
    csv_save_time, csv_load_time = inefficient_approach()
    print("Inefficient Approach (CSV):")
    print(f"Save Time: {csv_save_time:.2f}s, Load Time: {csv_load_time:.2f}s")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Estimated emissions: {emissions1:.6f} kg CO₂")
    print("-" * 50)

    # Measure efficient approach
    tracker2 = EmissionsTracker(**tracker_config)
    tracker2.start()
    mean_time, std_time, mean_memory = measure_performance(
        lambda: efficient_approach(), repeats
    )
    emissions2 = tracker2.stop()
    parquet_save_time, parquet_load_time = efficient_approach()
    print("Efficient Approach (Parquet):")
    print(f"Save Time: {parquet_save_time:.2f}s, Load Time: {parquet_load_time:.2f}s")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Estimated emissions: {emissions2:.6f} kg CO₂")
    print("-" * 50)
