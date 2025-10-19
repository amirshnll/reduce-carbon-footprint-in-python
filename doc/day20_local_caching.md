# Day 20/30: Cache Results Locally to Avoid Repeated Computation/Network

Caching results locally can significantly reduce your code's carbon footprint by avoiding redundant computations and network requests. By storing previously computed or retrieved data, you can reuse it when needed instead of recalculating or re-fetching it.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Repeatedly computing or fetching the same data
import requests

def get_weather_data(city):
    # Make an API call every time the function is called
    response = requests.get(f"https://api.example.com/weather/{city}")
    if response.status_code == 200:
        return response.json()
    return None

# Multiple calls for the same city
weather1 = get_weather_data("New York")
# ... some other code
weather2 = get_weather_data("New York")  # Redundant API call
# ... more code
weather3 = get_weather_data("New York")  # Another redundant API call
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using a simple in-memory cache
import requests
import time

# Cache with expiration
cache = {}
CACHE_EXPIRY = 3600  # 1 hour in seconds

def get_weather_data_cached(city):
    current_time = time.time()
    
    # Check if data is in cache and not expired
    if city in cache and current_time - cache[city]['timestamp'] < CACHE_EXPIRY:
        print(f"Using cached data for {city}")
        return cache[city]['data']
    
    # If not in cache or expired, make the API call
    print(f"Fetching fresh data for {city}")
    response = requests.get(f"https://api.example.com/weather/{city}")
    if response.status_code == 200:
        data = response.json()
        # Store in cache with timestamp
        cache[city] = {
            'data': data,
            'timestamp': current_time
        }
        return data
    return None

# Multiple calls for the same city
weather1 = get_weather_data_cached("New York")
# ... some other code
weather2 = get_weather_data_cached("New York")  # Uses cached data
# ... more code
weather3 = get_weather_data_cached("New York")  # Uses cached data
```

## Key Points

- Caching eliminates redundant computations and network requests.
- Local caches reduce latency and improve response times.
- Implementing expiration prevents using stale data.
- Reduced network traffic and server load decrease energy consumption.
- Caching is particularly effective for expensive operations or frequently accessed data.

## How to Implement

1. Identify functions that perform expensive computations or network requests.
2. Create a cache data structure (dictionary, database, or file-based).
3. Before performing the operation, check if the result is already in the cache.
4. If found and valid, return the cached result; otherwise, perform the operation.
5. Store new results in the cache for future use.
6. Consider implementing cache expiration for data that changes over time.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient | 0.0049 s ± 0.0009 s | 0.03 MB | 0.000000 kg CO₂ |
| Efficient | 0.0051 s ± 0.0019 s | 0.03 MB | 0.000000 kg CO₂ |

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

Local caching is a powerful technique to reduce your code's carbon footprint by eliminating redundant operations. The energy savings can be substantial, especially for applications that perform frequent computations or network requests. By implementing an appropriate caching strategy, you not only make your code more sustainable but also improve its performance and user experience.