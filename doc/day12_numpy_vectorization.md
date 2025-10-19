# Day 12/30: Vectorize Operations with NumPy Instead of Python Loops

NumPy provides vectorized operations that can process entire arrays at once, which is significantly more efficient than using Python loops. By vectorizing your code with NumPy, you can dramatically reduce execution time and energy consumption, leading to a smaller carbon footprint.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Using Python loops for element-wise operations
def calculate_with_loops(array1, array2):
    result = []
    for i in range(len(array1)):
        result.append(array1[i] * array2[i] + array1[i])
    return result

# Example with large arrays
import random
array1 = [random.random() for _ in range(1000000)]
array2 = [random.random() for _ in range(1000000)]
result = calculate_with_loops(array1, array2)
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using NumPy for vectorized operations
import numpy as np

def calculate_with_numpy(array1, array2):
    # Convert to NumPy arrays if they aren't already
    arr1 = np.array(array1)
    arr2 = np.array(array2)
    # Perform vectorized operations
    return arr1 * arr2 + arr1

# Example with large arrays
import random
array1 = [random.random() for _ in range(1000000)]
array2 = [random.random() for _ in range(1000000)]
result = calculate_with_numpy(array1, array2)
```

## Key Points

- NumPy operations are implemented in C and optimized for performance.
- Vectorized operations process entire arrays at once, avoiding Python's loop overhead.
- NumPy uses SIMD (Single Instruction, Multiple Data) instructions when available.
- Memory usage is more efficient with specialized NumPy data types.
- Reduced CPU cycles translate directly to lower energy consumption.

## How to Implement

1. Import NumPy and convert Python lists to NumPy arrays.
2. Identify loops that perform element-wise operations on arrays.
3. Replace them with equivalent NumPy vectorized operations.
4. Use NumPy's built-in functions for common operations (mean, sum, etc.).
5. Test the modified code to ensure it produces the same results.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 1.6594 s ± 0.0282 s | 92.84 MB | 0.000001 kg CO₂ |
| Efficient | 1.2030 s ± 0.0195 s | 84.79 MB | 0.000001 kg CO₂ |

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

Vectorizing operations with NumPy instead of using Python loops is one of the most effective ways to reduce your code's carbon footprint when working with numerical data. The dramatic improvements in both execution time and memory usage directly translate to significant energy savings. This approach is particularly beneficial for data science applications, scientific computing, and any scenario involving large arrays or matrices.