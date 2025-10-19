# Day 17/30: Use Context Managers (with open(...)) to Auto-Close Resources

Context managers in Python ensure that resources are properly acquired and released. Using the `with` statement for file operations and other resources can reduce your code's carbon footprint by ensuring timely resource cleanup and preventing resource leaks.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Manually opening and closing files
def process_file(filename):
    file = open(filename, 'r')
    data = file.read()
    # Process data
    result = data.upper()
    file.close()  # May not be called if an exception occurs
    return result

# Example usage
try:
    result = process_file('large_file.txt')
except Exception as e:
    print(f"Error: {e}")
    # File might remain open if exception occurs
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using context manager with 'with' statement
def process_file_with_context(filename):
    with open(filename, 'r') as file:
        data = file.read()
        # Process data
        result = data.upper()
    # File is automatically closed when exiting the 'with' block, even if an exception occurs
    return result

# Example usage
try:
    result = process_file_with_context('large_file.txt')
except Exception as e:
    print(f"Error: {e}")
    # File is guaranteed to be closed
```

## Key Points

- Context managers ensure resources are properly released, even when exceptions occur.
- Unreleased resources can lead to memory leaks and unnecessary system resource usage.
- Proper resource management reduces the overall system load and energy consumption.
- Context managers make code more robust and less prone to resource leaks.
- They can be used for files, network connections, database connections, and locks.

## How to Implement

1. Identify code that manually acquires and releases resources.
2. Replace it with the `with` statement and appropriate context manager.
3. Remove explicit resource cleanup code (like `close()` calls).
4. For custom resources, implement the context manager protocol (`__enter__` and `__exit__` methods).
5. Use the `contextlib` module for simpler context manager creation.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions | Error Rate* |
|----------|---------------|-------------------|---------------------|--------------|
| Inefficient | 0.0091 s ± 0.0061 s | 29.40 MB | 0.000000 kg CO₂ | 30.0 % |
| Efficient | 0.0103 s ± 0.0080 s | 28.56 MB | 0.000000 kg CO₂ | 32.0 % |

*Important Note: Error Rate indicates the percentage of times an error occurs. In the inefficient approach, any error can lead to resource leakage (30% risk of leakage), whereas in the efficient approach, despite a similar error rate (32%), no resource leakage occurs because the context manager always closes the file.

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

Using context managers with the `with` statement is a simple yet effective way to reduce your code's carbon footprint. By ensuring timely and proper resource cleanup, you prevent resource leaks that can lead to increased system load and energy consumption. Even though both approaches may encounter similar error rates, context managers guarantee proper resource cleanup in all scenarios, making your code more sustainable, robust, and maintainable.