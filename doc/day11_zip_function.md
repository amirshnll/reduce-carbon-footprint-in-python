# Day 11/30: Use zip() to Loop Multiple Lists at Once

Python's `zip()` function allows you to iterate through multiple lists simultaneously. Using `zip()` instead of accessing elements by index can reduce your code's carbon footprint by improving performance and making your code more efficient.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Looping through multiple lists using indices
names = ["Alice", "Bob", "Charlie", "David"] * 25000
ages = [25, 30, 35, 40] * 25000
cities = ["New York", "London", "Paris", "Tokyo"] * 25000

result = []
for i in range(len(names)):
    result.append(f"{names[i]} is {ages[i]} years old and lives in {cities[i]}")
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using zip() to loop through multiple lists at once
names = ["Alice", "Bob", "Charlie", "David"] * 25000
ages = [25, 30, 35, 40] * 25000
cities = ["New York", "London", "Paris", "Tokyo"] * 25000

result = []
for name, age, city in zip(names, ages, cities):
    result.append(f"{name} is {age} years old and lives in {city}")
```

## Key Points

- `zip()` is implemented in C, making it more efficient than manual indexing.
- It reduces the number of list lookups, which can be expensive for large lists.
- Fewer operations lead to less CPU usage and lower energy consumption.
- The code is more readable and expresses intent more clearly.
- Eliminates the risk of index errors when lists have different lengths.

## How to Implement

1. Identify loops that iterate through multiple lists using indices.
2. Replace them with `zip()` and unpack the values directly in the loop header.
3. Remove any index variables and list access operations.
4. If you need the index as well, combine `zip()` with `enumerate()`.
5. Test the modified code to ensure it produces the same results.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.1331 s ± 0.0062 s | 10.87 MB | 0.000000 kg CO₂ |
| Efficient | 0.1055 s ± 0.0056 s | 10.87 MB | 0.000000 kg CO₂ |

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

Using `zip()` to iterate through multiple lists simultaneously is a simple yet effective way to reduce your code's carbon footprint. By reducing the number of operations and making your code more efficient, you directly contribute to lower energy consumption. This approach also leads to cleaner, more readable code that is less prone to errors, making it a win-win for both sustainability and code quality.