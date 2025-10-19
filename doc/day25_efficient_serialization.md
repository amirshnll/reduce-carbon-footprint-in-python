# Day 25/30: Use Efficient Serialization (parquet, feather) Instead of CSV

Using efficient serialization formats like Parquet and Feather instead of CSV can significantly reduce your code's carbon footprint. These formats are optimized for both storage space and processing speed, leading to lower energy consumption during data operations.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Using CSV for data storage and retrieval
import pandas as pd
import time

def save_and_load_csv(df, filename):
    # Save data to CSV
    start = time.time()
    df.to_csv(filename, index=False)
    save_time = time.time() - start
    
    # Load data from CSV
    start = time.time()
    loaded_df = pd.read_csv(filename)
    load_time = time.time() - start
    
    return save_time, load_time

# Example with a large dataframe
import numpy as np
large_df = pd.DataFrame(np.random.rand(1000000, 10))
save_time, load_time = save_and_load_csv(large_df, 'large_data.csv')
print(f"CSV - Save: {save_time:.2f}s, Load: {load_time:.2f}s")
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using Parquet for data storage and retrieval
import pandas as pd
import time

def save_and_load_parquet(df, filename):
    # Save data to Parquet
    start = time.time()
    df.to_parquet(filename)
    save_time = time.time() - start
    
    # Load data from Parquet
    start = time.time()
    loaded_df = pd.read_parquet(filename)
    load_time = time.time() - start
    
    return save_time, load_time

# Example with a large dataframe
import numpy as np
large_df = pd.DataFrame(np.random.rand(1000000, 10))
save_time, load_time = save_and_load_parquet(large_df, 'large_data.parquet')
print(f"Parquet - Save: {save_time:.2f}s, Load: {load_time:.2f}s")
```

## Key Points

- Parquet and Feather are columnar formats optimized for analytics
- They typically reduce file sizes by 40-90% compared to CSV
- Columnar formats allow reading only the needed columns, reducing I/O
- They preserve data types, eliminating the need for type inference
- Parquet supports compression, further reducing storage requirements
- Feather is optimized for fast reading and writing in memory

## How to Implement

1. Install the necessary packages: `pip install pyarrow pandas`
2. Replace `to_csv()` and `read_csv()` with `to_parquet()` and `read_parquet()`
3. For even faster in-memory operations, consider `to_feather()` and `read_feather()`
4. When using Parquet, specify compression: `df.to_parquet(path, compression='snappy')`
5. For large files, consider reading only needed columns: `pd.read_parquet(path, columns=['col1', 'col2'])`

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 45.8461 s ± 1.8598 s | 228.94 MB | 0.002223 kg CO₂ |
| Efficient | 0.2039 s ± 0.0228 s  | 155.31 MB | 0.000008 kg CO₂ |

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

Using efficient serialization formats like Parquet and Feather instead of CSV is a highly effective way to reduce your code's carbon footprint. The significant improvements in file size, read/write performance, and memory usage directly translate to energy savings, especially in data-intensive applications. By adopting these modern formats, you not only make your code more sustainable but also improve its performance and scalability.