# Day 29/30: Use Stream Processing for Large Data

Stream processing allows you to work with data incrementally, one chunk at a time, rather than loading entire datasets into memory. This approach can significantly reduce your application's carbon footprint by minimizing memory usage and improving processing efficiency.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Loading entire dataset into memory before processing
def process_large_file(filename):
    # Read the entire file into memory
    with open(filename, 'r') as file:
        data = file.readlines()
    
    # Process all lines in memory
    results = []
    for line in data:
        # Simulate some processing
        processed_line = line.strip().upper()
        results.append(processed_line)
    
    # Write all results at once
    with open('output.txt', 'w') as out_file:
        out_file.writelines(results)

# This could cause memory issues with very large files
process_large_file('very_large_file.txt')  # Could be gigabytes in size
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Stream processing one line at a time
def stream_process_large_file(filename):
    # Process the file line by line without loading it all into memory
    with open(filename, 'r') as in_file, open('output.txt', 'w') as out_file:
        for line in in_file:
            # Process each line individually
            processed_line = line.strip().upper()
            # Write each result immediately
            out_file.write(processed_line + '\n')

# Works efficiently even with extremely large files
stream_process_large_file('very_large_file.txt')
```

## Key Points

- Stream processing works with data incrementally, one piece at a time.
- Memory usage remains constant regardless of input data size.
- Particularly beneficial for large datasets that exceed available RAM.
- Enables processing of theoretically infinite data streams.
- Reduces CPU cache misses and improves processor efficiency.
- Allows for earlier output generation and parallel processing.

## How to Implement

1. Use generators and iterators instead of building large lists.
2. Process data in reasonably sized chunks (e.g., 8KB to 64KB).
3. Leverage built-in file iteration in Python for line-by-line processing.
4. Use libraries designed for stream processing:
   - `itertools` for iterator operations.
   - `csv.reader` for streaming CSV files.
   - `ijson` for streaming JSON parsing.
   - `pandas.read_csv` with `chunksize` parameter.
5. Consider using dedicated stream processing frameworks for complex workflows:
   - Apache Kafka.
   - Apache Flink.
   - Python's `asyncio` with streams.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.3297 s ± 0.0090 s | 65.72 MB | 0.000041 kg CO₂ |
| Efficient | 0.3703 s ± 0.0088 s | 0.04 MB  | 0.000025 kg CO₂ |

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

Stream processing is a powerful technique to reduce your application's carbon footprint when working with large datasets. By processing data incrementally rather than loading everything into memory, you can dramatically reduce RAM usage, improve CPU efficiency, and lower energy consumption. This approach not only makes your code more sustainable but also enables it to handle datasets of virtually any size, improving scalability and performance.