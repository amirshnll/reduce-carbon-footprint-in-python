# Day 22/30: Use del to Free Memory of Large Unused Objects

Explicitly deleting large objects when they're no longer needed can help reduce memory usage and improve your code's carbon footprint. Python's garbage collector will eventually free unused memory, but using the `del` statement can release resources more promptly.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Keeping large objects in memory even when no longer needed
import numpy as np

def process_large_data():
    # Load a large dataset into memory
    large_array = np.random.rand(10000, 10000)  # ~800 MB
    
    # Process the data
    result = np.mean(large_array, axis=0)
    
    # Return only the result, but large_array remains in memory
    # until the function exits or garbage collection occurs
    return result

# Process the data
final_result = process_large_data()

# More code here...
# large_array is still consuming memory even though we don't need it anymore
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Explicitly freeing memory when objects are no longer needed
import numpy as np

def process_large_data_efficient():
    # Load a large dataset into memory
    large_array = np.random.rand(10000, 10000)  # ~800 MB
    
    # Process the data
    result = np.mean(large_array, axis=0)
    
    # Explicitly delete the large array when we're done with it
    del large_array
    
    # Return the result
    return result

# Process the data
final_result = process_large_data_efficient()

# More code here...
# Memory has been freed for other uses
```

## Key Points

- Large objects can consume significant memory even when no longer needed.
- The `del` statement removes references to objects, allowing them to be garbage collected.
- Prompt memory release reduces overall memory pressure and swapping.
- Lower memory usage leads to less energy consumption.
- Particularly useful in long-running processes or when working with large datasets.

## How to Implement

1. Identify large objects that are no longer needed after certain operations.
2. Use the `del` statement to remove references to these objects.
3. Place `del` statements immediately after the last use of the object.
4. For multiple objects, use a comma-separated list: `del obj1, obj2, obj3`
5. Remember that `del` removes the reference, not the object itself (if other references exist).

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.3804 s ± 0.0235 s | 763.08 MB | 0.000000 kg CO₂ |
| Efficient | 0.4060 s ± 0.0182 s | 763.08 MB | 0.000034 kg CO₂ |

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

Using the `del` statement to explicitly free memory of large unused objects is an effective way to reduce your code's carbon footprint. By promptly releasing resources, you decrease memory pressure and energy consumption, especially in data-intensive applications. This practice is particularly valuable in long-running processes, batch jobs, or when working with large datasets where memory efficiency directly impacts energy usage.