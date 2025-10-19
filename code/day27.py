"""
Day 27/30: Close Files, Sockets, and DB Connections Properly.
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

    def read_and_process_file():
        file = open("tmp/test_file.txt", "r")
        data = file.read()
        words = data.split()
        word_count = len(words)
        return word_count

    def query_database():
        import sqlite3

        conn = sqlite3.connect("tmp/database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        results = cursor.fetchall()
        user_count = len(results)
        return user_count

    def make_http_request():
        import socket

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(("example.com", 80))
        s.send(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")
        response = s.recv(4096)
        response_size = len(response)
        return response_size

    try:
        file_result = read_and_process_file()
        db_result = query_database()
        http_result = make_http_request()
        return file_result + db_result + http_result
    except Exception as e:
        print(f"Error in inefficient approach: {e}")
        return 0


def efficient_approach():
    """
    Efficient Approach (Lower Carbon Footprint).
    """
    def read_and_process_file():
        with open("tmp/test_file.txt", "r") as file:
            data = file.read()
            words = data.split()
            word_count = len(words)
        return word_count

    def query_database():
        import sqlite3

        with sqlite3.connect("tmp/database.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users")
            results = cursor.fetchall()
            user_count = len(results)
        return user_count

    def make_http_request():
        import socket

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(("example.com", 80))
            s.send(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")
            response = s.recv(4096)
            response_size = len(response)
        return response_size

    try:
        file_result = read_and_process_file()
        db_result = query_database()
        http_result = make_http_request()
        return file_result + db_result + http_result
    except Exception as e:
        print(f"Error in efficient approach: {e}")
        return 0


if __name__ == "__main__":
    repeats = 50

    # Suppress codecarbon warnings by configuring the tracker
    tracker_config = {
        "save_to_file": False,
        "logging_logger": None,
        "log_level": "error",
        "allow_multiple_runs": True,
    }

    print("-" * 50)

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
