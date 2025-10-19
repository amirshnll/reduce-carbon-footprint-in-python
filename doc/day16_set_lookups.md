# Day 16/30: Prefer Set Lookups (O(1)) Over List Lookups (O(n))

Using sets instead of lists for membership testing can dramatically improve performance and reduce your code's carbon footprint. Set lookups have O(1) time complexity (constant time), while list lookups have O(n) time complexity (linear time), making sets much more efficient for large collections.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Using a list for membership testing
def check_items_in_list(items, collection):
    results = []
    for item in items:
        results.append(item in collection)  # O(n) operation for each item
    return results

# Example with large collections
large_collection = list(range(100000))
items_to_check = [i * 500 for i in range(1000)]
results = check_items_in_list(items_to_check, large_collection)
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using a set for membership testing
def check_items_in_set(items, collection_set):
    results = []
    for item in items:
        results.append(item in collection_set)  # O(1) operation for each item
    return results

# Example with large collections
large_collection = list(range(100000))
large_collection_set = set(large_collection)  # Convert to set once
items_to_check = [i * 500 for i in range(1000)]
results = check_items_in_set(items_to_check, large_collection_set)
```

## Key Points

- Set lookups (`item in set`) are O(1) operations, while list lookups (`item in list`) are O(n).
- For large collections, the performance difference can be orders of magnitude.
- The one-time cost of converting a list to a set is quickly amortized with multiple lookups.
- Reduced CPU cycles translate directly to energy savings.
- Sets also automatically eliminate duplicates, which can be beneficial in many scenarios.

## How to Implement

1. Identify code that performs frequent membership testing on lists.
2. Convert the list to a set before performing lookups.
3. Use the set for all membership testing operations.
4. If order matters for other operations, keep both the original list and the set.
5. Test the modified code to ensure it produces the same results.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.4500 s ± 0.0061 s | 3.86 MB | 0.000000 kg CO₂ |
| Efficient | 0.0272 s ± 0.0031 s | 9.81 MB | 0.000000 kg CO₂ |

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

Using sets instead of lists for membership testing is one of the most effective ways to reduce your code's carbon footprint when working with large collections. The dramatic performance improvement directly translates to energy savings, especially in data-intensive applications. While sets use slightly more memory than lists, the reduction in CPU usage and execution time far outweighs this small memory overhead.