# Day 19/30: Batch API Requests Instead of Making Many Small Calls

Making many small API requests can be inefficient and energy-intensive. Batching multiple requests into a single call can significantly reduce your code's carbon footprint by decreasing network overhead, server load, and overall energy consumption.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Making individual API requests for each item
import requests

def get_user_data_individual(user_ids):
    results = []
    for user_id in user_ids:
        # Make a separate API call for each user
        response = requests.get(f"https://api.example.com/users/{user_id}")
        if response.status_code == 200:
            results.append(response.json())
    return results

# Example with multiple users
user_ids = list(range(1, 101))
user_data = get_user_data_individual(user_ids)
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Batching multiple requests into a single API call
import requests

def get_user_data_batched(user_ids, batch_size=25):
    results = []
    # Process users in batches
    for i in range(0, len(user_ids), batch_size):
        batch = user_ids[i:i + batch_size]
        # Make a single API call for multiple users
        response = requests.get(
            "https://api.example.com/users",
            params={"ids": ",".join(str(id) for id in batch)}
        )
        if response.status_code == 200:
            results.extend(response.json())
    return results

# Example with multiple users
user_ids = list(range(1, 101))
user_data = get_user_data_batched(user_ids)
```

## Key Points

- Each API request has overhead (connection setup, headers, authentication).
- Batching reduces the total number of HTTP requests and TCP connections.
- Fewer requests mean less network traffic and lower server load.
- Reduced latency leads to faster overall execution time.
- Server-side processing is often more efficient with batched requests.

## How to Implement

1. Identify code that makes multiple similar API requests.
2. Check if the API supports batch operations (many modern APIs do).
3. Group similar requests into batches of appropriate size.
4. Make a single request for each batch using query parameters or request body.
5. Process the batched response to extract individual results.
6. Test to ensure the behavior remains the same.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.1601 s ± 0.0129 s | 100 | 0.000000 kg CO₂ |
| Efficient | 0.0159 s ± 0.0020 s | 4 | 0.000000 kg CO₂ |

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

Batching API requests is a highly effective way to reduce your code's carbon footprint, especially for applications that make frequent API calls. By reducing network overhead and server load, you directly decrease energy consumption on both the client and server sides. This approach not only makes your code more sustainable but also improves its performance and responsiveness.