"""
Day 20/30: Cache Results Locally to Avoid Repeated Computation/Network.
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

    def get_weather_data(city):
        response = requests.get(f"http://127.0.0.1:8000/weather/{city}")
        if response.status_code == 200:
            return response.json()
        return None

    weather1 = get_weather_data("New York")
    weather2 = get_weather_data("New York")
    weather3 = get_weather_data("New York")


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import requests
    import time

    cache = {}
    CACHE_EXPIRY = 3600

    def get_weather_data_cached(city):
        current_time = time.time()

        if city in cache and current_time - cache[city]["timestamp"] < CACHE_EXPIRY:
            print(f"Using cached data for {city}")
            return cache[city]["data"]

        response = requests.get(f"http://127.0.0.1:8000/weather/{city}")
        if response.status_code == 200:
            data = response.json()
            cache[city] = {"data": data, "timestamp": current_time}
            return data
        return None

    weather1 = get_weather_data_cached("New York")
    weather2 = get_weather_data_cached("New York")
    weather3 = get_weather_data_cached("New York")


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
