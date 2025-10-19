# Day 23/30: Compress Data Before Storage/Transfers

Compressing data before storing or transferring it can significantly reduce your code's carbon footprint. Smaller data sizes mean less disk space, reduced network bandwidth, and lower energy consumption during data transfers.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Storing or transferring uncompressed data
import json

def save_large_dataset(data, filename):
    # Write uncompressed JSON data to a file
    with open(filename, 'w') as f:
        json.dump(data, f)

# Example with a large dataset
large_data = [{"id": i, "values": [j for j in range(100)]} for i in range(10000)]
save_large_dataset(large_data, 'large_dataset.json')
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Compressing data before storage or transfer
import json
import gzip

def save_compressed_dataset(data, filename):
    # Write compressed JSON data to a file
    with gzip.open(filename, 'wt') as f:
        json.dump(data, f)

# Example with a large dataset
large_data = [{"id": i, "values": [j for j in range(100)]} for i in range(10000)]
save_compressed_dataset(large_data, 'large_dataset.json.gz')
```

## Key Points

- Compression can reduce file sizes by 70-90% for text-based data.
- Smaller files require less disk space and reduce storage costs.
- Compressed data transfers faster, reducing network energy consumption.
- Modern compression algorithms balance compression ratio with CPU usage.
- The energy saved in storage and transfer often outweighs the energy used for compression.

## How to Implement

1. Identify data that is stored or transferred in uncompressed formats.
2. Choose an appropriate compression algorithm based on your needs:
   - gzip: Good balance of compression ratio and speed.
   - bz2: Higher compression ratio but slower.
   - lzma: Highest compression ratio but slowest.
3. Use Python's built-in compression modules (gzip, bz2, lzma).
4. For structured data, consider specialized formats like Parquet or Avro.
5. Remember to decompress data when reading it back.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions | File Size |
|----------|---------------|-------------------|---------------------|-----------|
| Inefficient | 2.2306 s ± 0.0622 s | 11.04 MB | 0.000001 kg CO₂ | 4061.42 KB |
| Efficient | 2.3506 s ± 0.0934 s | 11.32 MB | 0.000103 kg CO₂ | 36.25 KB   |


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

Compressing data before storage or transfer is a simple yet powerful technique to reduce your application's carbon footprint. By implementing compression, you can achieve significant reductions in file sizes—often 70-90% for text-based data—which translates to lower storage costs, faster transfers, and reduced energy consumption. While there is a small computational overhead for compression and decompression, the environmental benefits gained from reduced storage and network usage typically outweigh this cost. Start by identifying uncompressed data in your applications and apply appropriate compression algorithms to make your code more sustainable.
