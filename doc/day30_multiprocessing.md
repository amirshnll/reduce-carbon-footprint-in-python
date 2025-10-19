# Day 30/30: Use Multiprocessing for CPU-Intensive Tasks

Using multiprocessing for CPU-intensive tasks can significantly reduce your application's carbon footprint by making more efficient use of available hardware resources. By distributing work across multiple CPU cores, you can complete tasks faster and with better energy efficiency.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Single-process approach for CPU-intensive tasks
def process_data(data_chunk):
    # Simulate CPU-intensive work
    result = []
    for item in data_chunk:
        # Complex calculation
        processed = sum(i * i for i in range(item))
        result.append(processed)
    return result

def main():
    # Large dataset to process
    data = list(range(1, 10001))
    
    # Process everything in a single thread/process
    results = process_data(data)
    
    print(f"Processed {len(results)} items")

if __name__ == "__main__":
    import time
    start = time.time()
    main()
    print(f"Time taken: {time.time() - start:.2f} seconds")
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Multiprocessing approach for CPU-intensive tasks
import multiprocessing as mp

def process_data(data_chunk):
    # Same CPU-intensive work
    result = []
    for item in data_chunk:
        # Complex calculation
        processed = sum(i * i for i in range(item))
        result.append(processed)
    return result

def main():
    # Large dataset to process
    data = list(range(1, 10001))
    
    # Determine optimal chunk size based on CPU count
    cpu_count = mp.cpu_count()
    chunk_size = len(data) // cpu_count
    
    # Split data into chunks for parallel processing
    data_chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]
    
    # Process chunks in parallel
    with mp.Pool(processes=cpu_count) as pool:
        results = pool.map(process_data, data_chunks)
    
    # Flatten results
    all_results = [item for sublist in results for item in sublist]
    
    print(f"Processed {len(all_results)} items")

if __name__ == "__main__":
    import time
    start = time.time()
    main()
    print(f"Time taken: {time.time() - start:.2f} seconds")
```

## Key Points

- Multiprocessing utilizes multiple CPU cores for parallel execution.
- CPU-intensive tasks benefit most from multiprocessing.
- Optimal performance is achieved when tasks are independent and require minimal communication.
- The number of processes should typically match the number of available CPU cores.
- Proper workload distribution is crucial for maximum efficiency.
- Reduced execution time often translates to lower overall energy consumption.

## How to Implement

1. Identify CPU-bound tasks that can be parallelized.
2. Use Python's `multiprocessing` module for true parallel execution.
3. Divide work into roughly equal chunks to ensure balanced load.
4. Consider the overhead of process creation and communication.
5. Use process pools to manage worker processes efficiently.
6. For tasks with shared data, use appropriate synchronization mechanisms.
7. Consider using higher-level libraries for specific use cases:
   - `concurrent.futures` for a simpler interface.
   - `joblib` for scientific computing.
   - `dask` for larger-than-memory computations.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 22.4729 s ± 0.2114 s | 0.83 MB | 0.001165 kg CO₂ |
| Efficient | 0.9824 s ± 0.0645 s  | 0.96 MB | 0.000136 kg CO₂ |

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

Using multiprocessing for CPU-intensive tasks is an effective way to reduce your application's carbon footprint. By distributing work across multiple CPU cores, you can complete tasks faster and with better energy efficiency. While the instantaneous power consumption may be higher when using all cores, the reduced execution time typically results in lower overall energy usage. This approach is particularly beneficial for data processing, scientific computing, and other computationally intensive applications.