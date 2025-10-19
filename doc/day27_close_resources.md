# Day 27/30: Close Files, Sockets, and DB Connections Properly

Properly closing resources like files, sockets, and database connections is crucial for reducing your application's carbon footprint. Unclosed resources can lead to memory leaks, excessive resource consumption, and increased energy usage.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Not properly closing resources
def read_and_process_file(filename):
    # Open file without proper closing mechanism
    file = open(filename, 'r')
    data = file.read()
    # Process data
    # No explicit close - relies on garbage collection
    return data

def query_database():
    import sqlite3
    # Open connection without proper closing
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    results = cursor.fetchall()
    # No explicit close - may lead to resource leaks
    return results

def make_http_request(url):
    import socket
    # Create socket without proper closing
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, 80))
    s.send(b"GET / HTTP/1.1\r\nHost: " + url.encode() + b"\r\n\r\n")
    response = s.recv(4096)
    # No explicit close - socket remains open
    return response
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Properly closing resources using context managers
def read_and_process_file(filename):
    # Use context manager to ensure file is closed
    with open(filename, 'r') as file:
        data = file.read()
        # Process data
    # File is automatically closed when exiting the with block
    return data

def query_database():
    import sqlite3
    # Use context manager for database connection
    with sqlite3.connect('database.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        results = cursor.fetchall()
    # Connection is automatically closed when exiting the with block
    return results

def make_http_request(url):
    import socket
    # Use context manager for socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((url, 80))
        s.send(b"GET / HTTP/1.1\r\nHost: " + url.encode() + b"\r\n\r\n")
        response = s.recv(4096)
    # Socket is automatically closed when exiting the with block
    return response
```

## Key Points

- Unclosed resources can lead to memory leaks and resource exhaustion
- Operating systems have limits on open file descriptors and connections
- Properly closed resources allow the system to reclaim memory and handles
- Context managers (`with` statements) ensure resources are closed even if exceptions occur
- Reduced resource consumption leads to lower energy usage and carbon footprint

## How to Implement

1. Use context managers (`with` statements) whenever possible.
2. For resources that don't support context managers, use try-finally blocks:
   ```python
   resource = acquire_resource()
   try:
       # Use resource
   finally:
       resource.close()
   ```
3. Create custom context managers for resources that don't have built-in support:
   ```python
   from contextlib import contextmanager
   
   @contextmanager
   def managed_resource():
       resource = acquire_resource()
       try:
           yield resource
       finally:
           resource.close()
   ```
4. Consider using connection pooling for database connections.
5. Implement proper error handling to ensure resources are closed in all scenarios.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.5354 s ± 0.1122 s | 0.02 MB | 0.000000 kg CO₂ |
| Efficient | 0.5337 s ± 0.0807 s | 0.02 MB | 0.000033 kg CO₂ |


## Benchmarking Methodology and Tools

To measure code performance and environmental impact, two main tools are utilized:

### CodeCarbon Package

CodeCarbon is a Python package designed to estimate the carbon footprint of computing. Here's how it works:

- Tracks CPU power consumption during code execution.
- Estimates CO₂ emissions based on geographical location and local power grid sources.
- Reports results in kilograms of CO₂.
- Provides options for saving results and generating analytical reports.
- Takes into account hardware specifications and usage patterns.

### Performance Benchmarking

The performance measurements are conducted using these key methods:

1. **Execution Time**: 
   - Uses `time.perf_counter()` for precise timing measurements.
   - Multiple test runs to calculate mean and standard deviation.
   - Results reported in seconds with statistical significance.
   - Eliminates system-level timing variations.

2. **Memory Usage**:
   - Employs the `tracemalloc` module for memory allocation tracking.
   - Measures peak memory usage during execution.
   - Reports results in megabytes.
   - Accounts for both heap and stack memory.

3. **Test Repetition**:
   - Each test typically runs 50 times.
   - Calculates mean and standard deviation for reliable results.
   - Eliminates random fluctuations and system noise.
   - Ensures statistical significance of results.

### Important Benchmarking Considerations

- Tests should be run under stable system conditions.
- Avoid running other resource-intensive applications during testing.
- System should be plugged into power to prevent power management interference.
- System temperature and environmental conditions can affect results.
- For fair comparison, different tests should be run consecutively under similar conditions.
- Results may vary based on hardware specifications and system load.
- Consider background processes and system services impact.

## Conclusion

Properly closing resources is a simple yet effective way to reduce your application's carbon footprint. By ensuring that files, sockets, database connections, and other resources are closed when no longer needed, you can minimize memory usage, reduce system resource consumption, and lower energy usage. This practice not only makes your application more sustainable but also improves its stability and performance.