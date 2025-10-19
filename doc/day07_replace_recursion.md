# Day 7/30: Replace Recursion with Iteration When Possible

Recursion is an elegant programming technique, but it often comes with higher memory usage and performance overhead compared to iterative solutions. Replacing recursion with iteration when possible can significantly reduce your code's carbon footprint by decreasing memory usage and execution time.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Recursive approach to calculate Fibonacci numbers
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

# Calculate the 30th Fibonacci number
result = fibonacci_recursive(30)
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Iterative approach to calculate Fibonacci numbers
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Calculate the 30th Fibonacci number
result = fibonacci_iterative(30)
```

## Key Points

- Recursion creates multiple stack frames, consuming more memory.
- Each recursive call adds overhead for function setup and teardown.
- Iterative solutions typically use constant memory regardless of input size.
- Deep recursion can cause stack overflow errors in Python (default limit is 1000).
- Reduced memory usage and fewer function calls translate directly to energy savings.

## How to Implement

1. Identify recursive functions that could be rewritten iteratively.
2. Convert the recursive logic to use loops and variables to track state.
3. Pay special attention to base cases and how they translate to loop conditions.
4. For complex recursion, consider using a stack or queue data structure to simulate the call stack.
5. Test thoroughly to ensure the iterative version produces identical results.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.1042 s ± 0.0013 s | 0.00 MB | 0.000000 kg CO₂ |
| Efficient | 0.0000 s ± 0.0000 s | 0.00 MB | 0.000000 kg CO₂ |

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

Replacing recursion with iteration when possible is an effective strategy to reduce your code's carbon footprint. The performance improvements can be dramatic, especially for algorithms with exponential recursive complexity like the naive Fibonacci implementation. While recursion may sometimes be the clearer or more natural approach, considering iterative alternatives can lead to more sustainable software that consumes less energy and resources.