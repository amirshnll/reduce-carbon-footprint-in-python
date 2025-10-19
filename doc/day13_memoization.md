# Day 13/30: Avoid Unnecessary Recomputation with Memoization

Memoization is a technique that stores the results of expensive function calls and returns the cached result when the same inputs occur again. Using Python's `functools.lru_cache` decorator can significantly reduce your code's carbon footprint by avoiding redundant computations.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Recursive Fibonacci without memoization
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Calculate Fibonacci numbers
results = [fibonacci(i) for i in range(35)]
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using memoization with functools.lru_cache
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memoized(n):
    if n <= 1:
        return n
    return fibonacci_memoized(n-1) + fibonacci_memoized(n-2)

# Calculate Fibonacci numbers
results = [fibonacci_memoized(i) for i in range(35)]
```

## Key Points

- Memoization eliminates redundant calculations by caching previous results.
- The `lru_cache` decorator provides an easy way to implement memoization.
- Particularly effective for recursive functions or functions with repeated calls.
- Reduces CPU usage and energy consumption by avoiding duplicate work.
- The `maxsize` parameter can be tuned to balance memory usage with performance.

## How to Implement

1. Import `lru_cache` from the `functools` module.
2. Apply the `@lru_cache(maxsize=None)` decorator to functions with repeated calls.
3. Ensure the function's arguments are hashable (immutable).
4. For functions with mutable arguments, consider creating a wrapper with hashable arguments.
5. Set an appropriate `maxsize` value to limit memory usage if needed.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 1.9008 s ± 0.0329 s | 0.04 MB | 0.000001 kg CO₂ |
| Efficient | 0.0000 s ± 0.0001 s | 0.00 MB | 0.000000 kg CO₂ |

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

Memoization is a powerful technique to reduce your code's carbon footprint by eliminating redundant computations. The performance improvements can be dramatic, especially for recursive algorithms or functions that are called repeatedly with the same inputs. By using `functools.lru_cache`, you can easily implement memoization in Python and contribute to more sustainable software development.