"""
Day 24/30: Avoid Unnecessary Logging/Printing in Production.
"""

import time
import tracemalloc
import statistics
import os
import psutil
from codecarbon import EmissionsTracker


def measure_performance(func, repeats=5):
    """
    Measures execution time, peak memory usage, and disk I/O for a function.
    Returns mean execution time, standard deviation, peak memory in MB, and total disk I/O in MB.
    """
    times = []
    peak_memories = []
    disk_ios = []
    log_sizes = []

    for _ in range(repeats):
        tracemalloc.start()
        start_time = time.perf_counter()

        # Get initial file size
        log_file = "tmp/application.log"
        initial_size = os.path.getsize(log_file) if os.path.exists(log_file) else 0

        func()

        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Calculate disk I/O and final log size based on file size changes
        final_size = os.path.getsize(log_file) if os.path.exists(log_file) else 0
        total_disk_io = (final_size - initial_size) / 1024 / 1024  # Convert to MB
        log_size = final_size / 1024  # Convert to KB

        # Delete files
        if os.path.exists(log_file):
            os.remove(log_file)

        times.append(end_time - start_time)
        peak_memories.append(peak / 1024 / 1024)  # Convert to MB
        disk_ios.append(total_disk_io)
        log_sizes.append(log_size)

    mean_time = statistics.mean(times)
    std_time = statistics.stdev(times) if repeats > 1 else 0
    mean_memory = statistics.mean(peak_memories)
    mean_disk_io = statistics.mean(disk_ios)
    mean_log_size = statistics.mean(log_sizes)

    return mean_time, std_time, mean_memory, mean_disk_io, mean_log_size


def inefficient_approach():
    """
    Inefficient Approach (Higher Carbon Footprint).
    """
    import logging

    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        filename="tmp/application.log",
    )

    def process_user_request(user_id, request_data):
        logging.debug(f"Processing request for user {user_id}")
        logging.debug(f"Request data: {request_data}")

        result = {}
        for key, value in request_data.items():
            logging.debug(f"Processing {key}: {value}")
            result[key] = value * 2
            logging.debug(f"Result for {key}: {result[key]}")

        logging.info(f"Completed request for user {user_id}")
        return result

    for i in range(100):
        process_user_request(i, {"a": i, "b": i + 1, "c": i + 2})


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    import logging
    import os

    if os.environ.get("ENVIRONMENT") == "production":
        log_level = logging.WARNING
    else:
        log_level = logging.DEBUG

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        filename="tmp/application.log",
    )

    def process_user_request(user_id, request_data):
        if log_level <= logging.DEBUG:
            logging.debug(f"Processing request for user {user_id}")

        result = {}
        for key, value in request_data.items():
            result[key] = value * 2

        logging.info(f"Completed request for user {user_id}")
        return result

    for i in range(100):
        process_user_request(i, {"a": i, "b": i + 1, "c": i + 2})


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
    mean_time, std_time, mean_memory, mean_disk_io, mean_log_size = measure_performance(
        inefficient_approach, repeats
    )
    emissions1 = tracker1.stop()
    print("Inefficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Mean Disk I/O: {mean_disk_io:.2f} MB")
    print(f"Mean Log File Size: {mean_log_size:.2f} KB")
    print(f"Estimated emissions: {emissions1:.6f} kg CO₂")
    print("-" * 50)

    # Measure efficient approach
    tracker2 = EmissionsTracker(**tracker_config)
    tracker2.start()
    mean_time, std_time, mean_memory, mean_disk_io, mean_log_size = measure_performance(
        efficient_approach, repeats
    )
    emissions2 = tracker2.stop()
    print("Efficient Approach:")
    print(f"Mean Execution Time: {mean_time:.4f} s ± {std_time:.4f} s")
    print(f"Mean Peak Memory Usage: {mean_memory:.2f} MB")
    print(f"Mean Disk I/O: {mean_disk_io:.2f} MB")
    print(f"Mean Log File Size: {mean_log_size:.2f} KB")
    print(f"Estimated emissions: {emissions2:.6f} kg CO₂")
    print("-" * 50)
