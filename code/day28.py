"""
Day 28/30: Implement Lazy Loading for Resources.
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
    class DataProcessor:
        def __init__(self):
            self.user_data = self._load_user_data()
            self.product_data = self._load_product_data()
            self.analytics_data = self._load_analytics_data()
            self.recommendation_engine = self._initialize_recommendation_engine()

        def _load_user_data(self):
            return {"users": [f"user_{i}" for i in range(10000)]}

        def _load_product_data(self):
            return {"products": [f"product_{i}" for i in range(5000)]}

        def _load_analytics_data(self):
            return {"analytics": [f"metric_{i}" for i in range(8000)]}

        def _initialize_recommendation_engine(self):
            return {"engine": "initialized"}

        def get_user_info(self, user_id):
            return self.user_data["users"][user_id]

    processor = DataProcessor()
    user = processor.get_user_info(42)


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    class LazyDataProcessor:
        def __init__(self):
            self._user_data = None
            self._product_data = None
            self._analytics_data = None
            self._recommendation_engine = None

        @property
        def user_data(self):
            if self._user_data is None:
                self._user_data = {"users": [f"user_{i}" for i in range(10000)]}
            return self._user_data

        @property
        def product_data(self):
            if self._product_data is None:
                self._product_data = {"products": [f"product_{i}" for i in range(5000)]}
            return self._product_data

        @property
        def analytics_data(self):
            if self._analytics_data is None:
                self._analytics_data = {
                    "analytics": [f"metric_{i}" for i in range(8000)]
                }
            return self._analytics_data

        @property
        def recommendation_engine(self):
            if self._recommendation_engine is None:
                self._recommendation_engine = {"engine": "initialized"}
            return self._recommendation_engine

        def get_user_info(self, user_id):
            return self.user_data["users"][user_id]

    processor = LazyDataProcessor()
    user = processor.get_user_info(42)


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
